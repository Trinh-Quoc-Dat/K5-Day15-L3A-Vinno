"""Dựng dữ liệu cho bản chạy thử Prep10 từ data/preclass (data thật, đã ẩn danh) — chỉ ra SỐ TỔNG HỢP CẤP LỚP.

Ra 2 file (commit được, không có mã học viên):
  data/lesson_structure.json  cấu trúc bài: video, thời lượng, mốc câu hỏi giữa video, đoạn (segment)
  data/class_signals.json     tín hiệu lớp theo đoạn + tỉ lệ đúng câu ôn tập cuối ngày theo ý kiến thức (KC)

CÁCH DỰNG (ghi trước khi chạy):
  Ngày       : DAYS bên dưới (Day 03, Day 04).
  Video      : mã video dNN-..., thời lượng = max(duration) trong video_ended.
  Câu hỏi giữa video: quiz_item_opened.data.question_id dạng "...:mMM:sXXX" → video thứ MM của ngày
               (mỗi module ↔ một video: kc_code module-N chỉ đi cùng video vN). Mốc = trung vị at_video_seconds.
  Đoạn       : mỗi video tách tại mốc câu hỏi: đoạn 1 = [0, mốc] (phần câu hỏi kiểm tra), đoạn 2 = [mốc, hết video].
  Tín hiệu theo đoạn (chỉ actor = learner):
    nguoi_xem_het     số học viên khác nhau đã xem ≥80% đoạn (hợp các khoảng segments trong video_segments_flushed)
    cau_hoi_tro_giang số lượt nhắn trợ giảng có video_seconds rơi trong đoạn (chat_sent + chat.csv.transcript → video)
    tua_lai           số lượt tua lùi (to < from) đáp xuống trong đoạn, BỎ lượt đáp vào 15 giây đầu video (xem lại từ đầu)
    gap_cau_hoi_giua  (đoạn 1) số học viên khác nhau đã gặp câu hỏi giữa video (quiz_item_dismissed)
  Câu ôn tập cuối ngày theo KC: answers.csv, nguon = pre_post_post, lan_thu = 1 → đúng / tổng.

Chạy: python scripts/build_data.py [thư mục data/preclass]   (mặc định data-btc/preclass)
"""
import json
import os
import sys

import pandas as pd

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "data-btc", "preclass")
with open(os.path.join(ROOT, "data", "lesson_content.json"), encoding="utf-8") as f:
    CONTENT = json.load(f)["days"]
# Số ngày THEO MỤC LỤC trang pre-class (học viên thấy và gọi như vậy) → mã ngày trong data (program-dayNN, video dNN-…).
# Hai số này lệch nhau ở D03/D04: mục lục D03 "Prompt Engineering & Tool Calling" = data program-day04;
# mục lục D04 "Từ chatbot đến agentic agent" = data program-day03 (đối chiếu tên + thời lượng 6 bài giảng
# và tên mini lab trên mục lục, xem 27/11/2026). Mã đoạn dùng số ngày theo mục lục.
COURSE_TO_DATA = {"03": "04", "04": "03"}
DAYS = sorted(COURSE_TO_DATA)
FULL = 0.8          # "xem hết đoạn" = phủ ≥80% đoạn
SKIP_HEAD = 15      # bỏ lượt tua lùi đáp vào 15 giây đầu video


def js(s):
    try:
        return json.loads(s)
    except Exception:
        return {}


def merge(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def covered(intervals, s, e):
    return sum(max(0.0, min(b, e) - max(a, s)) for a, b in intervals)


ev = pd.read_csv(os.path.join(SRC, "events.csv"), low_memory=False)
ch = pd.read_csv(os.path.join(SRC, "chat.csv"))
an = pd.read_csv(os.path.join(SRC, "answers.csv"))
L = ev[ev.actor == "learner"].copy()
L["vday"] = L.video.str.extract(r"^d(\d\d)-")[0]

# thời lượng video
ve = L[L.type == "video_ended"].copy()
ve["dur"] = ve.data.map(lambda s: js(s).get("duration"))
DUR = ve.groupby("video").dur.max().dropna()

# câu hỏi giữa video
qo = L[L.type == "quiz_item_opened"].copy()
qo["d"] = qo.data.map(js)
qo["q"] = qo.d.map(lambda x: x.get("question_id") or "")
qo["at_s"] = qo.d.map(lambda x: x.get("at_video_seconds"))
qd = L[L.type == "quiz_item_dismissed"].copy()
qd["q"] = qd.data.map(lambda s: js(s).get("question_id") or "")

# khoảng đã xem theo (hv, video)
vs = L[L.type == "video_segments_flushed"].copy()
vs["segs"] = vs.data.map(lambda s: js(s).get("segments") or [])
watched = {}
for (hv, vid), g in vs.groupby(["hv", "video"]):
    iv = [tuple(x) for sl in g.segs for x in sl if len(x) == 2 and x[0] is not None and x[1] is not None]
    watched.setdefault(vid, []).append(merge(iv))

# câu hỏi trợ giảng → video + giây
ch["cvideo"] = ch.transcript.str.extract(r"/(d\d\d-[^.]+)\.txt")[0]
cs = L[L.type == "chat_sent"].copy()
cs["vs"] = cs.data.map(lambda s: js(s).get("video_seconds"))
cs = cs.merge(ch[["id", "cvideo"]].rename(columns={"id": "ref_id"}), on="ref_id", how="left").dropna(subset=["vs", "cvideo"])

# tua lùi
sk = L[L.type == "video_seeked"].copy()
sk["d"] = sk.data.map(js)
sk["fr"] = sk.d.map(lambda q: q.get("from"))
sk["to"] = sk.d.map(lambda q: q.get("to"))
back = sk[(sk.to < sk.fr) & (sk.to >= SKIP_HEAD)]

structure = {"nguon": "data/preclass (BTC, ẩn danh) — dựng bằng scripts/build_data.py", "days": {}}
signals = {"nguon": "data/preclass (BTC, ẩn danh) — dựng bằng scripts/build_data.py; chỉ số cấp lớp",
           "doan": {}, "on_tap_theo_kc": {}}

for day in DAYS:
    dday = COURSE_TO_DATA[day]          # day: số theo mục lục · dday: mã ngày trong data
    vids = sorted(v for v in DUR.index if v.startswith("d%s-" % dday))
    lesson = L[L.vday == dday].lesson_id.dropna().mode()
    dstruct = {"lesson_id": lesson.iloc[0] if len(lesson) else "", "ma_ngay_data": dday, "videos": []}
    for vid in vids:
        n = int(vid.rsplit("-v", 1)[1])
        dur = float(DUR[vid])
        q = qo[qo.q.str.match(r"day%s-.*:m%02d:" % (dday, n))]
        quiz = None
        if len(q):
            qid = q.q.mode().iloc[0]
            at = float(q[q.q == qid]["at_s"].median())
            quiz = {"question_id": qid, "at": round(at)}
        cut = quiz["at"] if quiz and 20 < quiz["at"] < dur - 5 else round(dur / 2)
        segs = [{"code": "D%s-V%d-1" % (day, n), "start": 0, "end": cut, "co_cau_hoi_giua": bool(quiz)},
                {"code": "D%s-V%d-2" % (day, n), "start": cut, "end": round(dur), "co_cau_hoi_giua": False}]
        for s in segs:
            s["giay"] = s["end"] - s["start"]
            a, b = s["start"], s["end"]
            full = sum(1 for iv in watched.get(vid, []) if covered(iv, a, b) >= FULL * (b - a))
            sig = {
                "nguoi_xem_het": int(full),
                "cau_hoi_tro_giang": int(((cs.cvideo == vid) & (cs.vs >= a) & (cs.vs < b)).sum()),
                "tua_lai": int(((back.video == vid) & (back.to >= a) & (back.to < b)).sum()),
            }
            if s["co_cau_hoi_giua"]:
                sig["gap_cau_hoi_giua"] = int(qd[qd.q == quiz["question_id"]].hv.nunique())
            signals["doan"][s["code"]] = sig
        title = CONTENT.get(day, {}).get("videos", {}).get(str(n), {}).get("tieu_de", "")
        dstruct["videos"].append({"video": vid, "so": n, "tieu_de": title, "giay": round(dur), "cau_hoi_giua": quiz,
                                  "nguoi_mo": int(L[(L.type == "video_opened") & (L.video == vid)].hv.nunique()),
                                  "doan": segs})
    structure["days"][day] = dstruct
    pp = an[(an.nguon == "pre_post_post") & (an.lan_thu == 1) & an.lesson_id.fillna("").str.contains("day%s" % dday)]
    signals["on_tap_theo_kc"][day] = {
        kc: {"dung": int((g.was_correct.astype(str) == "True").sum()), "n": int(len(g))}
        for kc, g in pp.groupby("kc_code")}

os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
with open(os.path.join(ROOT, "data", "lesson_structure.json"), "w", encoding="utf-8") as f:
    json.dump(structure, f, ensure_ascii=False, indent=1)
with open(os.path.join(ROOT, "data", "class_signals.json"), "w", encoding="utf-8") as f:
    json.dump(signals, f, ensure_ascii=False, indent=1)

for day, d in structure["days"].items():
    print("Day %s (mục lục) ← data %s · %s · %d video · %.1f phút" % (day, d["ma_ngay_data"], d["lesson_id"], len(d["videos"]),
                                                 sum(v["giay"] for v in d["videos"]) / 60))
    for v in d["videos"]:
        for s in v["doan"]:
            print("  %-9s %4d–%4ds (%3ds) %s" % (s["code"], s["start"], s["end"], s["giay"], signals["doan"][s["code"]]))
    print("  ôn tập theo KC:", signals["on_tap_theo_kc"][day])
