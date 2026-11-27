"""Công cụ của Prep10 — khớp bảng công cụ ở spec.md §4.

Tất cả CHỈ ĐỌC, không tác động ra ngoài. Dữ liệu (data/, mô tả ở data/DATA_CARD.md):
  data/lesson_structure.json  cấu trúc bài + đoạn, dựng từ data/preclass bằng scripts/build_data.py
  data/class_signals.json     tín hiệu lớp theo đoạn (chỉ số cấp lớp, KHÔNG có mã học viên)
  data/lesson_content.json    tóm tắt, từ khoá, nhãn cốt lõi, câu tự kiểm — NGƯỜI viết và duyệt
validate_plan là kiểm tra bằng code, không phải AI.
"""
import json
import os
import re
import unicodedata

from tracing import tool, TOOLS  # noqa: F401

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")


def _load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


STRUCT = _load("lesson_structure.json")["days"]
SIGNALS = _load("class_signals.json")
CONTENT = _load("lesson_content.json")["days"]


def norm_day(day):
    """'4', 'Day 4', 'day04', 4 → '04'. Không nhận ra → None."""
    if day is None:
        return None
    m = re.search(r"(\d{1,2})", str(day))
    return "%02d" % int(m.group(1)) if m else None


def fold(text):
    """Bỏ dấu tiếng Việt, chữ thường, '-'/'_' thành dấu cách — để so từ khoá."""
    t = unicodedata.normalize("NFD", str(text or "").lower()).replace("đ", "d")
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[-_/]+", " ", t)


STOP = {"khi", "nao", "can", "cho", "cua", "the", "phan", "minh", "hieu", "chua", "hoi", "lam", "nhu", "voi", "duoc",
        "khong", "mot", "nay", "con", "xem", "hoc", "bai", "doan", "video", "day", "phut", "thoi", "lu", "ro", "nen"}


def _segments(day):
    """Danh sách đoạn của một ngày, đã gộp cấu trúc (data thật) + nội dung (người viết)."""
    out = []
    content = CONTENT[day]
    for v in STRUCT[day]["videos"]:
        vc = content["videos"].get(str(v["so"]), {})
        for s in v["doan"]:
            c = content["doan"].get(s["code"], {})
            out.append({
                "code": s["code"], "video_so": v["so"], "video_tieu_de": vc.get("tieu_de", ""),
                "start": s["start"], "end": s["end"], "giay": s["giay"],
                "tom_tat": c.get("tom_tat", ""), "tu_khoa": c.get("tu_khoa", []), "kc": c.get("kc", []),
                "cot_loi": bool(c.get("cot_loi")), "co_cau_tu_kiem": bool(c.get("cau_tu_kiem")),
                "covers": c.get("covers", []),
            })
    return out


def available_days():
    return sorted(d for d in STRUCT if d in CONTENT)


# ---------------------------------------------------------------- công cụ

@tool
def list_days() -> list:
    """Tên: list_days · Input: không · Output: các ngày có trong Prep10 kèm tiêu đề bài và tiêu đề video
    · Không tác động ra ngoài."""
    out = []
    for d in available_days():
        segs = _segments(d)
        vids = {}
        for s in segs:
            t, g = vids.get(s["video_so"], (s["video_tieu_de"], 0))
            vids[s["video_so"]] = (t, g + s["giay"])
        out.append({"day": d, "tieu_de": CONTENT[d]["tieu_de"], "phut": round(sum(s["giay"] for s in segs) / 60, 1),
                    "videos": [{"so": k, "tieu_de": t, "giay": g} for k, (t, g) in sorted(vids.items())]})
    return out


@tool
def get_lesson_map(day: str) -> dict:
    """Tên: get_lesson_map · Input: ngày học ('04') · Output: các đoạn (mã, video, mốc giây, thời lượng,
    tóm tắt đã duyệt, KC, cốt lõi) hoặc {"loi": "khong_co"} · Không tác động ra ngoài."""
    d = norm_day(day)
    if d not in available_days():
        return {"loi": "khong_co", "day": d, "co_san": available_days()}
    return {"day": d, "tieu_de": CONTENT[d]["tieu_de"],
            "muc_tieu": CONTENT[d].get("muc_tieu", []), "doan": _segments(d)}


@tool
def class_signals(day: str) -> dict:
    """Tên: class_signals · Input: ngày học · Output: theo đoạn — số người xem hết, câu hỏi trợ giảng, tua lại,
    người gặp câu hỏi giữa video, kết quả câu ôn tập của KC, điểm và hạng ưu tiên (tính bằng code)
    · Chỉ số cấp lớp, không có mã học viên · Không tác động ra ngoài."""
    d = norm_day(day)
    if d not in available_days():
        return {"loi": "khong_co"}
    segs = _segments(d)
    kc_rev = SIGNALS["on_tap_theo_kc"].get(d, {})
    raw = {s["code"]: SIGNALS["doan"].get(s["code"], {}) for s in segs}
    max_ta = max([r.get("cau_hoi_tro_giang", 0) for r in raw.values()] + [1])
    max_seek = max([r.get("tua_lai", 0) for r in raw.values()] + [1])
    out = {}
    for s in segs:
        r = dict(raw[s["code"]])
        on_tap = []
        miss = 0.0
        for kc in s["kc"]:
            k = kc_rev.get(kc)
            if k and k["n"]:
                pct = round(100 * k["dung"] / k["n"])
                on_tap.append({"kc": kc, "dung": k["dung"], "n": k["n"], "ti_le_dung_pt": pct})
                miss = max(miss, 1 - k["dung"] / k["n"])
        score = 0.5 * miss + 0.25 * r.get("cau_hoi_tro_giang", 0) / max_ta + 0.25 * r.get("tua_lai", 0) / max_seek
        if not s["cot_loi"]:
            score *= 0.5
        r.update(on_tap=on_tap, diem_uu_tien=round(score, 3))
        out[s["code"]] = r
    for i, code in enumerate(sorted(out, key=lambda c: -out[c]["diem_uu_tien"]), start=1):
        out[code]["hang"] = i
    return {"day": d, "doan": out,
            "giai_thich": "nguoi_xem_het: số học viên đã xem ≥80% đoạn · cau_hoi_tro_giang: số lượt hỏi trợ giảng "
                          "trong đoạn · tua_lai: số lượt tua lùi về đoạn · on_tap: đúng/tổng câu ôn tập cuối ngày của ý "
                          "kiến thức trong đoạn · hang: 1 = nên xem trước nhất (điểm = 0,5×tỉ lệ sai ôn tập + "
                          "0,25×câu hỏi trợ giảng + 0,25×tua lại, chuẩn hoá trong ngày; đoạn không cốt lõi ×0,5)"}


@tool
def search_segments(query: str, day: str) -> list:
    """Tên: search_segments · Input: chỗ học viên lo (chữ tự do), ngày · Output: tối đa 3 đoạn khớp từ khoá
    (tóm tắt, từ khoá, tiêu đề video, KC) kèm điểm khớp; [] nếu không khớp · Không tác động ra ngoài."""
    d = norm_day(day)
    if not query or d not in available_days():
        return []
    q = fold(query)
    q_words = set(w for w in re.findall(r"[a-z0-9]+", q) if len(w) >= 3 and w not in STOP)
    hits = []
    for s in _segments(d):
        score = 0
        for kw in s["tu_khoa"]:
            if fold(kw) in q:
                score += 3
        hay = fold(" ".join([s["tom_tat"], s["video_tieu_de"], " ".join(s["kc"]).replace("_", " ")]))
        score += sum(1 for w in q_words if w in hay)
        if score >= 2:
            hits.append({"code": s["code"], "khop": score})
    hits.sort(key=lambda h: -h["khop"])
    return hits[:3]


@tool
def get_check_question(code: str) -> dict:
    """Tên: get_check_question · Input: mã đoạn · Output: câu tự kiểm do nhóm viết sẵn {hoi, dap_an} hoặc {}
    · Không tác động ra ngoài."""
    d = norm_day(code.split("-")[0][1:]) if code else None
    c = CONTENT.get(d, {}).get("doan", {}).get(code, {})
    return dict(c.get("cau_tu_kiem") or {})


NUM = re.compile(r"\d+")


def allowed_numbers(sig: dict) -> set:
    """Các số được phép dẫn trong lý do của một đoạn: mọi số trong tín hiệu của chính đoạn đó."""
    nums = set()
    for k, v in sig.items():
        if k in ("diem_uu_tien",):
            continue
        if isinstance(v, int):
            nums.add(v)
        if k == "on_tap":
            for o in v:
                nums.update({o["dung"], o["n"], o["ti_le_dung_pt"], o["n"] - o["dung"], 100 - o["ti_le_dung_pt"]})
    return nums


def numbers_in(text: str) -> list:
    """Số trong một câu lý do, đã bỏ mã đoạn (D04-V3-1), 'Day 4', 'video 3', mốc giờ 1:35."""
    t = re.sub(r"D\d\d-V\d-\d", " ", text or "")
    t = re.sub(r"(?i)\b(day|video|đoạn|doan|v)\s*\d+", " ", t)
    t = re.sub(r"\d+:\d\d", " ", t)
    t = re.sub(r"(\d)[.,](\d)", r"\1\2", t)  # 1.025 → 1025
    return [int(x) for x in NUM.findall(t)]


@tool
def validate_plan(plan: dict, day: str, budget_s: int, watched: list) -> list:
    """Tên: validate_plan · KIỂM BẰNG CODE, không phải AI · Input: kế hoạch {segments, reasons, check_segment},
    ngày, ngân sách (giây), mã đoạn đã xem · Output: danh sách lỗi ([] = hợp lệ) · Không tác động ra ngoài."""
    d = norm_day(day)
    if d not in available_days():
        return ["ngày %s không có trong bản đồ bài" % day]
    segs = {s["code"]: s for s in _segments(d)}
    sig = class_signals.__wrapped__(d)["doan"] if hasattr(class_signals, "__wrapped__") else class_signals(d)["doan"]
    errs = []
    codes = plan.get("segments") or []
    if not codes:
        errs.append("kế hoạch rỗng")
    if len(codes) != len(set(codes)):
        errs.append("có đoạn bị lặp")
    unknown = [c for c in codes if c not in segs]
    if unknown:
        errs.append("mã đoạn không tồn tại: %s" % ", ".join(unknown))
    seen = [c for c in codes if c in set(watched or [])]
    if seen:
        errs.append("đoạn học viên đã xem: %s" % ", ".join(seen))
    total = sum(segs[c]["giay"] for c in codes if c in segs)
    if total > budget_s:
        errs.append("tổng %ds vượt ngân sách %ds" % (total, budget_s))
    for c, why in (plan.get("reasons") or {}).items():
        if c not in segs:
            continue
        if re.search(r"PREP10|\bL\d{4}\b", why or "", re.I):
            errs.append("lý do của %s chứa mã nội bộ hoặc mã học viên" % c)
        bad = [n for n in numbers_in(why) if n not in allowed_numbers(sig.get(c, {}))]
        if bad:
            errs.append("lý do của %s có số không có trong tín hiệu của đoạn: %s" % (c, bad))
    missing_reason = [c for c in codes if c in segs and not (plan.get("reasons") or {}).get(c)]
    if missing_reason:
        errs.append("thiếu lý do cho: %s" % ", ".join(missing_reason))
    chk = plan.get("check_segment")
    if chk and (chk not in codes or not segs.get(chk, {}).get("co_cau_tu_kiem")):
        errs.append("đoạn câu tự kiểm %s phải nằm trong kế hoạch và có câu tự kiểm" % chk)
    return errs
