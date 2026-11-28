"""Giao diện web của Prep10 — server chỉ dùng thư viện chuẩn.

Chạy:  python codebase/web.py            → mở http://127.0.0.1:8010
       python codebase/web.py --port 8080

API (giao diện trong web/ gọi; mẫu giao diện khác chỉ cần gọi đúng các API này):
  GET  /api/days    → các ngày có trong Prep10 (cho nút chọn nhanh)
  GET  /api/health  → nhà cung cấp, model đang dùng
  POST /api/plan    {"text": "...", "overrides": {"budget_min": 15, "watched_videos": [1], "exclude": ["D04-V1-2"]}}
                    → {"output": chữ như dòng lệnh, "ket_qua": kết quả có cấu trúc, "signals": tín hiệu lớp của từng đoạn
                       trong kế hoạch, "trace": các bước AI / công cụ / code kiểm của lượt này}
Mỗi lượt gọi chạy đúng answer() của agent.py (cùng luồng với eval), nên kết quả trên web = kết quả được đo.
"""
import json
import mimetypes
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WEB = os.path.join(ROOT, "web")
sys.path.insert(0, HERE)

import ai        # noqa: E402
import tracing   # noqa: E402
from agent import answer                 # noqa: E402
from tools import class_signals, list_days  # noqa: E402

MAX_BODY = 20_000


def _raw(fn):
    return getattr(fn, "__wrapped__", fn)   # gọi công cụ ngoài trace (chỉ để lấy số cho giao diện)


def trace_steps(events):
    steps = []
    for e in events:
        k = e.get("kind")
        if k == "model":
            steps.append({"kind": "ai", "name": "gọi model", "tokens_in": e.get("tokens_in"), "tokens_out": e.get("tokens_out"),
                          "latency_s": e.get("latency_s"), "error": e.get("error")})
        elif k == "tool":
            steps.append({"kind": "code" if e.get("name") == "validate_plan" else "tool", "name": e.get("name"),
                          "detail": e.get("output", "")[:200], "latency_s": e.get("latency_s"), "error": e.get("error")})
        elif k == "note":
            steps.append({"kind": "note", "name": "ghi chú", "detail": e.get("text")})
    return steps


def plan(payload):
    text = str(payload.get("text") or "").strip()[:1000]
    if not text:
        return 400, {"error": "Thiếu nội dung tin nhắn."}
    overrides = payload.get("overrides") if isinstance(payload.get("overrides"), dict) else None
    previous = payload.get("previous_turns")
    previous = [turn.strip()[:1000] for turn in previous[-4:]
                if isinstance(turn, str) and turn.strip()] if isinstance(previous, list) else []
    tracing.begin("web")
    try:
        res = answer(text, overrides, previous_turns=previous)
    except Exception as e:  # lỗi gọi model (hết lượt, mạng…)
        tracing.end()
        return 502, {"error": "%s: %s" % (type(e).__name__, e)}
    summary, events = tracing.end()
    kq = res.get("ket_qua", {})
    sig = {}
    if kq.get("plan") and kq.get("day"):
        all_sig = _raw(class_signals)(kq["day"])["doan"]
        sig = {it["code"]: {k: v for k, v in all_sig.get(it["code"], {}).items() if k != "diem_uu_tien"}
               for it in kq["plan"]["items"]}
    return 200, {"output": res["output"], "ket_qua": kq, "signals": sig,
                 "trace": dict(summary, latency_s=round(sum(e.get("latency_s") or 0 for e in events), 2),
                               steps=trace_steps(events))}


class Handler(BaseHTTPRequestHandler):
    server_version = "Prep10"

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/api/days":
            return self._send(200, _raw(list_days)())
        if path == "/api/health":
            return self._send(200, {"provider": ai.MODEL_PROVIDER, "model": ai.MODEL_NAME or "fake"})
        rel = "index.html" if path in ("", "/") else path.lstrip("/")
        full = os.path.realpath(os.path.join(WEB, rel))
        if not full.startswith(os.path.realpath(WEB) + os.sep) or not os.path.isfile(full):
            return self._send(404, {"error": "không có"})
        with open(full, "rb") as f:
            return self._send(200, f.read(), (mimetypes.guess_type(full)[0] or "application/octet-stream") + "; charset=utf-8")

    def do_POST(self):
        if self.path.split("?", 1)[0] != "/api/plan":
            return self._send(404, {"error": "không có"})
        n = int(self.headers.get("Content-Length") or 0)
        if n <= 0 or n > MAX_BODY:
            return self._send(400, {"error": "Nội dung rỗng hoặc quá dài."})
        try:
            payload = json.loads(self.rfile.read(n).decode("utf-8"))
        except Exception:
            return self._send(400, {"error": "JSON không hợp lệ."})
        code, body = plan(payload if isinstance(payload, dict) else {})
        return self._send(code, body)

    def log_message(self, fmt, *args):
        sys.stderr.write("[web] %s\n" % (fmt % args))


def main():
    port = 8010
    if "--port" in sys.argv:
        port = int(sys.argv[sys.argv.index("--port") + 1])
    srv = HTTPServer(("127.0.0.1", port), Handler)   # một luồng: trace của khung là biến toàn cục
    print("Prep10 web: http://127.0.0.1:%d  (model: %s / %s) — Ctrl+C để dừng"
          % (port, ai.MODEL_PROVIDER, ai.MODEL_NAME or "fake"))
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
