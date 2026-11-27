"""Đào data/preclass — bằng chứng pain "học viên bỏ dần pre-class" (nhóm Vinno, track A).

CÁCH ĐẾM (ghi trước khi chạy — guide 1.2):
  Tập dữ liệu : data/preclass của bộ đề, 05/11 → 25/11/2026, 721 tài khoản. Chỉ dòng actor = learner.
  M1 · Phễu theo ngày học
      Đếm   : số học viên (hv khác nhau) có ≥1 sự kiện video_opened với video thuộc DayNN (mã video bắt đầu "dNN-").
      Mẫu số: cohort Day01 = học viên đã mở ≥1 video Day01. Tỉ lệ giữ = |cohort ∩ mở DayNN| / |cohort|.
  M2 · Thời lượng pre-class mỗi ngày
      Độ dài video = max(duration) trong video_ended của video đó; cộng theo DayNN. Chỉ video có video_ended.
  M3 · Xem được bao nhiêu trong ngày đó
      Đơn vị: một (học viên, DayNN) có ≥1 bản video_segments_flushed.
      Phút đã xem = hợp các đoạn [từ giây, tới giây] trong `segments` (gộp đoạn trùng) theo từng video, cộng theo ngày.
      Tỉ lệ = phút đã xem / thời lượng M2 của ngày đó. Báo: % đơn vị ≤ 20 %, % đơn vị ≥ 80 %, trung vị phút.
  M1b, M3b · Định nghĩa CHẶT (dùng số này trên Canvas / slide): "xem một ngày" = tổng phút đã xem (hợp đoạn,
      như M3) của các video DayNN ≥ 30 giây. Lý do: video_opened có thể ghi khi chỉ mở trang rồi rời đi
      (461/1.283 (học viên, ngày) xem < 5 giây). Báo kèm % video_opened trong 2 giây sau logged_in/session_started.
  M4 · Giờ hỏi trợ giảng: % lượt trong chat.csv có asked_at (UTC+7) từ 21:00 đến 05:59.
  M5 · Số ngày có hoạt động / học viên (dùng cho persona chi phí): số ngày lịch (UTC+7) khác nhau có ≥1 sự kiện learner.
  M6 · (ghi chú hướng bị loại A4) lời bạn học AI tự xen vào đã hiện (agent_message_shown) và số lượt học viên trả lời lại (chat.kind = reply).
GIỚI HẠN: chỉ đo trên trang pre-class (học viên có thể xem trên LMS, data không thấy); ngày học muộn có ít thời gian
tích luỹ hơn trong cửa sổ dữ liệu; data không có lịch lớp thật nên KHÔNG kết luận "xem trước hay sau buổi".
Không dùng: lan_thu (trang gần như không cho làm lại: 2/1.970 câu ôn tập) và last_rate (luôn = 1).

Chạy: python preclass_funnel.py <thư mục chứa events.csv, chat.csv, learners.csv>
Chỉ in số tổng hợp, không in mã học viên.
"""
import json
import sys

import pandas as pd

D = sys.argv[1] if len(sys.argv) > 1 else "data-btc/preclass"
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows console
except Exception:
    pass


def js(s):
    try:
        return json.loads(s)
    except Exception:
        return {}


ev = pd.read_csv(f"{D}/events.csv", low_memory=False)
ch = pd.read_csv(f"{D}/chat.csv")
ln = pd.read_csv(f"{D}/learners.csv")
ev["t"] = pd.to_datetime(ev.occurred_at, utc=True, format="ISO8601")
ev["vday"] = ev.video.str.extract(r"^d(\d\d)-")[0]
L = ev[ev.actor == "learner"]
print(f"Tài khoản: {len(ln)} · có hoạt động: {L.hv.nunique()}")

# M1
vo = L[L.type == "video_opened"].dropna(subset=["vday"])
by_day = vo.groupby("vday").hv.nunique()
print("\nM1 · học viên mở ≥1 video của ngày:", by_day.to_dict())
cohort = set(vo[vo.vday == "01"].hv)
for d in ["02", "03", "05", "07", "09", "11", "13"]:
    k = len(cohort & set(vo[vo.vday == d].hv))
    print(f"   cohort Day01 {len(cohort)} → mở Day{d}: {k} ({k / len(cohort):.1%})")

# M2
ve = L[L.type == "video_ended"].copy()
ve["dur"] = ve.data.map(lambda s: js(s).get("duration"))
dur = ve.groupby("video").dur.max().dropna()
day_min = (dur.groupby(dur.index.str[1:3]).sum() / 60).round(1)
print("\nM2 · phút video / ngày:", day_min.to_dict())

# M3
vs = L[L.type == "video_segments_flushed"].copy()
vs["segs"] = vs.data.map(lambda s: js(s).get("segments") or [])
rows = []
for (hv, vid), g in vs.groupby(["hv", "video"]):
    iv = sorted(tuple(s) for sl in g.segs for s in sl
                if len(s) == 2 and s[0] is not None and s[1] is not None)
    tot, cur = 0.0, None
    for a, b in iv:
        if cur is None:
            cur = [a, b]
        elif a <= cur[1]:
            cur[1] = max(cur[1], b)
        else:
            tot += cur[1] - cur[0]
            cur = [a, b]
    if cur:
        tot += cur[1] - cur[0]
    rows.append((hv, vid, tot))
w = pd.DataFrame(rows, columns=["hv", "video", "sec"])
w["vday"] = w.video.str[1:3]
ld = w.groupby(["hv", "vday"]).sec.sum().div(60).reset_index()
ld["frac"] = ld.sec / ld.vday.map(day_min)
n = len(ld)
print(f"\nM3 · (học viên, ngày) có log xem: {n}")
print(f"   xem ≤20% thời lượng ngày: {(ld.frac <= 0.2).sum()}/{n} ({(ld.frac <= 0.2).mean():.1%})")
print(f"   xem ≥80% thời lượng ngày: {(ld.frac >= 0.8).sum()}/{n} ({(ld.frac >= 0.8).mean():.1%})")
print(f"   trung vị phút đã xem: {ld.sec.median():.1f}")

# Kiểm "tự bắn": video_opened trong 2 giây sau logged_in / session_started
st = L[L.type.isin(["logged_in", "session_started"])][["hv", "t"]].rename(columns={"t": "ts"}).sort_values("ts")
x = pd.merge_asof(vo[["hv", "t"]].sort_values("t"), st, left_on="t", right_on="ts", by="hv", direction="backward")
auto = ((x.t - x.ts).dt.total_seconds() <= 2)
print(f"\nKiểm: video_opened trong 2 giây sau đăng nhập / mở phiên: {auto.sum()}/{len(x)} ({auto.mean():.1%})")
print(f"   (học viên, ngày) xem < 5 giây: {(ld.sec * 60 < 5).sum()}/{n}")

# M1b, M3b · định nghĩa chặt: xem ≥ 30 giây trong ngày
s = ld[ld.sec * 60 >= 30]
print("\nM1b · học viên xem ≥30 giây video của ngày:", s.groupby("vday").hv.nunique().to_dict())
coh = set(s[s.vday == "01"].hv)
for d in ["02", "03", "05", "07", "09", "11", "13"]:
    k = len(coh & set(s[s.vday == d].hv))
    print(f"   cohort chặt Day01 {len(coh)} → xem Day{d}: {k} ({k / len(coh):.1%})")
m = len(s)
print(f"M3b · (học viên, ngày) xem ≥30 giây: {m} · xem ≤20% ngày: {(s.frac <= 0.2).sum()}/{m} "
      f"({(s.frac <= 0.2).mean():.1%}) · xem ≥80%: {(s.frac >= 0.8).sum()}/{m} ({(s.frac >= 0.8).mean():.1%}) "
      f"· trung vị {s.sec.median():.1f} phút")

# M4
h =(pd.to_datetime(ch.asked_at, utc=True, format="ISO8601") + pd.Timedelta(hours=7)).dt.hour
late = ((h >= 21) | (h < 6))
print(f"\nM4 · lượt hỏi AI lúc 21:00–05:59: {late.sum()}/{len(ch)} ({late.mean():.1%})")

# M5
days = L.assign(d=(L.t + pd.Timedelta(hours=7)).dt.date).groupby("hv").d.nunique()
b = pd.cut(days, [0, 2, 6, 99], labels=["1-2 ngày", "3-6 ngày", "≥7 ngày"]).value_counts().sort_index()
print(f"\nM5 · số ngày có hoạt động / học viên (21 ngày): trung vị {days.median():.0f} · phân nhóm {b.to_dict()}")

# M6
am = L[L.type == "agent_message_shown"]
rep = ch[ch.kind == "reply"]
print(f"\nM6 · lời bạn học AI xen vào đã hiện: {len(am)} (cho {am.hv.nunique()} học viên) · "
      f"lượt trả lời lại: {len(rep)} ({len(rep) / len(am):.1%}) từ {rep.hv.nunique()} học viên")
