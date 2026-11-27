"""5 ví dụ cụ thể (học viên, ngày) cho evidence/data-mining.md — KHÔNG in mã học viên.
Chọn ngẫu nhiên có seed 7 trong các (học viên, ngày) Day 03/04 có ≥1 lượt mở video. Chạy: python evidence/scripts/examples.py [data-btc/preclass]"""
import json, sys, random
import pandas as pd
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
D = sys.argv[1] if len(sys.argv) > 1 else "data-btc/preclass"
def js(s):
    try: return json.loads(s)
    except Exception: return {}
ev = pd.read_csv(f"{D}/events.csv", low_memory=False)
L = ev[ev.actor == "learner"].copy()
L["vday"] = L.video.str.extract(r"^d(\d\d)-")[0]
dur = L[L.type == "video_ended"].assign(d=lambda x: x.data.map(lambda s: js(s).get("duration"))).groupby("video").d.max()
vs = L[L.type == "video_segments_flushed"].copy(); vs["segs"] = vs.data.map(lambda s: js(s).get("segments") or [])
def watched(g):
    iv = sorted(tuple(x) for sl in g.segs for x in sl if len(x) == 2 and None not in x); tot, cur = 0, None
    for a, b in iv:
        if cur is None: cur = [a, b]
        elif a <= cur[1]: cur[1] = max(cur[1], b)
        else: tot += cur[1] - cur[0]; cur = [a, b]
    return tot + (cur[1] - cur[0] if cur else 0)
w = vs.groupby(["hv", "video"]).apply(watched, include_groups=False).rename("sec").reset_index(); w["vday"] = w.video.str[1:3]
vo = L[(L.type == "video_opened") & L.vday.isin(["03", "04"])]
pairs = sorted(set(zip(vo.hv, vo.vday)))
random.seed(7)
for hv, d in random.sample(pairs, 5):
    opened = vo[(vo.hv == hv) & (vo.vday == d)].video.nunique()
    sec = w[(w.hv == hv) & (w.vday == d)].sec.sum()
    total = dur[[v for v in dur.index if v.startswith(f"d{d}-")]].sum()
    print(f"- Một học viên, Day {d}: mở {opened}/6 video, thật sự xem {sec/60:.1f}/{total/60:.1f} phút ({sec/total:.0%})")
