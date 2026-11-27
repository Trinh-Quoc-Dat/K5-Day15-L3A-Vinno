"""Nối model — chỗ DUY NHẤT trong bản chạy thử gọi model AI.

Hợp đồng (giữ nguyên để khung đo được token):
    call_model(system: str, user: str, json_mode: bool = False) -> dict với 4 khoá
        "text", "model", "tokens_in", "tokens_out"   (token lấy từ trường usage của API, không ước lượng;
        tokens_out gồm cả token suy nghĩ nếu API tính riêng)
Nhà cung cấp: MODEL_PROVIDER trong .env = gemini (mặc định của nhóm) · openai · anthropic · fake.
Chế độ giả (fake): trả câu giả, token 0 — agent.py nhận ra và dùng bộ giả lập luật (ghi rõ "[CHẾ ĐỘ GIẢ]").
Gói miễn phí hay bị giới hạn lượt: lỗi 429 / 5xx được thử lại tối đa RETRIES lần, chờ tăng dần.
"""
import json
import os
import re
import time
import urllib.error
import urllib.request

from tracing import model_call

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env(path=os.path.join(ROOT, ".env")):
    """Đọc file .env (KEY=VALUE mỗi dòng) vào biến môi trường, không ghi đè biến đã có."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env()
MODEL_PROVIDER = (os.environ.get("MODEL_PROVIDER") or "fake").strip().lower()
MODEL_NAME = (os.environ.get("MODEL_NAME") or "").strip()
API_KEY = (os.environ.get("API_KEY") or "").strip()
RETRIES = int(os.environ.get("MODEL_RETRIES") or 4)
TEMPERATURE = float(os.environ.get("MODEL_TEMPERATURE") or 0)
SHOW_RAW = False   # True: in nguyên phản hồi API (tìm tên trường khi đổi nhà cung cấp)


class RetryableError(RuntimeError):
    def __init__(self, msg, wait=None):
        super().__init__(msg)
        self.wait = wait


def post_json(url, headers, body, timeout=90):
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), method="POST",
                                 headers=dict({"Content-Type": "application/json"}, **headers))
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:400]
        if e.code == 429 or e.code >= 500:
            m = re.search(r'"retryDelay":\s*"(\d+)', detail)
            raise RetryableError("HTTP %d: %s" % (e.code, detail), wait=int(m.group(1)) if m else None)
        raise RuntimeError("HTTP %d: %s" % (e.code, detail))
    except (urllib.error.URLError, TimeoutError) as e:
        raise RetryableError("mạng: %s" % e)
    if SHOW_RAW:
        print(json.dumps(data, ensure_ascii=False, indent=2)[:3000])
    return data


def with_retry(fn, *args):
    for attempt in range(RETRIES + 1):
        try:
            return fn(*args)
        except RetryableError as e:
            if attempt == RETRIES:
                raise RuntimeError("hết %d lần thử lại — %s" % (RETRIES, e))
            time.sleep(min(60, e.wait or 2 * 2 ** attempt))


# ---------------------------------------------------------------- nhà cung cấp

def call_gemini(system, user, json_mode):
    url = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % MODEL_NAME
    cfg = {"temperature": TEMPERATURE}
    if json_mode:
        cfg["responseMimeType"] = "application/json"
    body = {"contents": [{"role": "user", "parts": [{"text": user}]}], "generationConfig": cfg}
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    data = post_json(url, {"x-goog-api-key": API_KEY}, body)
    cands = data.get("candidates") or []
    if not cands:
        raise RuntimeError("Gemini không trả câu trả lời: %s" % json.dumps(data.get("promptFeedback", data))[:300])
    text = "".join(p.get("text", "") for p in cands[0].get("content", {}).get("parts", []) if not p.get("thought"))
    u = data.get("usageMetadata", {})
    out = (u.get("candidatesTokenCount") or 0) + (u.get("thoughtsTokenCount") or 0)
    return {"text": text, "tokens_in": u.get("promptTokenCount") or 0, "tokens_out": out}


def call_openai(system, user, json_mode):
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
    body = {"model": MODEL_NAME, "messages": messages}
    if json_mode:
        body["response_format"] = {"type": "json_object"}
    data = post_json("https://api.openai.com/v1/chat/completions", {"Authorization": "Bearer " + API_KEY}, body)
    u = data["usage"]
    return {"text": data["choices"][0]["message"]["content"],
            "tokens_in": u["prompt_tokens"], "tokens_out": u["completion_tokens"]}


def call_claude(system, user, json_mode):
    data = post_json("https://api.anthropic.com/v1/messages",
                     {"x-api-key": API_KEY, "anthropic-version": "2023-06-01"},
                     {"model": MODEL_NAME, "max_tokens": 2048, "temperature": TEMPERATURE, "system": system or "",
                      "messages": [{"role": "user", "content": user}]})
    text = "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")
    u = data["usage"]
    return {"text": text, "tokens_in": u["input_tokens"], "tokens_out": u["output_tokens"]}


PROVIDERS = {"gemini": call_gemini, "google": call_gemini, "openai": call_openai,
             "anthropic": call_claude, "claude": call_claude}


@model_call
def call_model(system: str, user: str, json_mode: bool = False) -> dict:
    if MODEL_PROVIDER == "fake":
        last = (user.strip().splitlines() or [""])[-1]
        return {"text": "[câu trả lời giả — chưa nối model] " + last[:60], "model": "fake", "tokens_in": 0, "tokens_out": 0}
    if MODEL_PROVIDER not in PROVIDERS:
        raise NotImplementedError("MODEL_PROVIDER=%s chưa hỗ trợ — dùng gemini / openai / anthropic" % MODEL_PROVIDER)
    if not API_KEY or not MODEL_NAME:
        raise NotImplementedError("Thiếu API_KEY hoặc MODEL_NAME trong .env")
    r = with_retry(PROVIDERS[MODEL_PROVIDER], system, user, json_mode)
    return {"text": r["text"], "model": MODEL_NAME, "tokens_in": int(r["tokens_in"]), "tokens_out": int(r["tokens_out"])}
