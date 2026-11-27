# Đào data — học viên bỏ dần pre-class

> Nguồn: `data/preclass` của bộ đề (BTC cấp, nhật ký hành vi thật, đã ẩn danh), 05/11 → 25/11/2026, 721 tài khoản, 436 có hoạt động.
> Script: `evidence/scripts/preclass_funnel.py` (số chính) · `evidence/scripts/examples.py` (ví dụ). Chạy lại: `python evidence/scripts/preclass_funnel.py data-btc/preclass`.

## 1. Cách đếm (ghi trước khi chạy)

| # | Đếm gì | Trên tập nào, lọc gì | Mẫu số |
|---|---|---|---|
| M1b | Số học viên **thật sự xem** video của DayNN | (học viên, ngày) có tổng thời gian đã xem ≥30 giây. Thời gian đã xem = hợp các khoảng `[từ giây, tới giây]` trong `video_segments_flushed.segments`, gộp đoạn trùng | Cohort = học viên xem ≥30 giây video Day01 |
| M1 | Số học viên **mở** ≥1 video của DayNN (định nghĩa lỏng, chỉ ghi kèm) | `video_opened`, mã video `dNN-` | Cohort mở Day01 |
| M2 | Phút video mỗi ngày | max `duration` trong `video_ended`, cộng theo ngày | — |
| M3b | Xem được bao nhiêu phần bài của ngày | (học viên, ngày) có xem ≥30 giây; tỉ lệ = phút đã xem / M2 | Số (học viên, ngày) có xem ≥30 giây |
| M4 | Giờ hỏi trợ giảng AI | `chat.csv.asked_at` + 7 giờ, khoảng 21:00–05:59 | Mọi lượt nhắn AI |
| M5 | Số ngày có hoạt động / học viên | Ngày lịch (UTC+7) có ≥1 sự kiện learner | 436 học viên có hoạt động |

**Vì sao dùng định nghĩa chặt ≥30 giây:** 461/1.283 (học viên, ngày) xem dưới 5 giây, tức mở rồi rời đi. Chỉ 1.034/7.254 (14,3%) lượt `video_opened` rơi vào 2 giây sau đăng nhập, nên phần lớn không phải sự kiện tự bắn. Nhưng "mở" vẫn không có nghĩa là "xem".

## 2. Kết quả

| # | Kết quả |
|---|---|
| **M1b** | Học viên xem ≥30 giây video Day01 / 02 / 03 / 05 / 09 / 12: **150 / 93 / 81 / 53 / 46 / 8**. Cohort Day01 có 150 người: Day02 **57 (38,0%)** · Day05 27 (18,0%) · Day09 **24 (16,0%)** · Day13 9 (6,0%) |
| M1 | Mở video: 416 → 180 (Day02) → 134 (Day05) → 75 (Day09). Cohort 416 → 75 ở Day09 (18,0%). Cùng xu hướng với M1b |
| M2 | Mỗi ngày **19–24 phút video**, 5–6 video |
| **M3b** | Trong 727 (học viên, ngày) có xem ≥30 giây: chỉ **228 (31,4%) xem ≥80%** video của ngày; 273 (37,6%) xem ≤20%; trung vị **7,5 phút** trên khoảng 22 phút |
| M4 | **424/1.260 (33,7%)** lượt hỏi AI rơi vào 21:00–05:59 |
| M5 | Trung vị **3 ngày** có hoạt động / 21 ngày · 216 người chỉ 1–2 ngày · 165 người 3–6 ngày · 55 người ≥7 ngày |

## 3. Ví dụ cụ thể (≥5, không có mã học viên)

Chọn ngẫu nhiên có seed 7 trong các (học viên, ngày) Day 03/04 có ≥1 lượt mở video (`evidence/scripts/examples.py`):

- Một học viên, Day 03: mở 1/6 video, thật sự xem 0,5 / 19,1 phút (2%)
- Một học viên, Day 04: mở 1/6 video, thật sự xem 0,6 / 18,9 phút (3%)
- Một học viên, Day 04: mở 5/6 video, thật sự xem 11,8 / 18,9 phút (63%)
- Một học viên, Day 03: mở 4/6 video, thật sự xem 0,6 / 19,1 phút (3%)
- Một học viên, Day 03: mở 2/6 video, thật sự xem 1,2 / 19,1 phút (6%)

Ví dụ cấp đoạn (`data/class_signals.json`): đoạn D03-V2-2 (chain-of-thought, mã theo mục lục) có 29 lượt hỏi trợ giảng và 25 lượt tua lại; câu ôn tập cuối ngày về ý này chỉ 16/27 người làm đúng.

## 4. Giới hạn

- Data chỉ thấy **trang pre-class**. Học viên xem bài trên LMS thì data không thấy, nên phỏng vấn phải hỏi thẳng "xem ở đâu".
- Ngày học muộn có ít thời gian tích luỹ hơn trong cửa sổ dữ liệu, nên chỉ so tới Day09.
- Data không có lịch lớp thật, nên **không** kết luận "xem trước hay sau buổi".
- **Đã bỏ:** "sai câu ôn tập mà không làm lại" (trang gần như không cho làm lại: 2/1.970 câu có `lan_thu` = 2) và tốc độ xem (`last_rate` luôn bằng 1).
- "DayNN" trong file này là **mã ngày trong data** (`program-dayNN`, video `dNN-`). Mã này có thể khác số thứ tự trên mục lục trang pre-class: data day03/day04 là mục lục D04/D03. Phễu so theo mã data; Day01 trùng nhau.
- Data cho biết học viên **làm gì**. Còn **vì sao** thì phải hỏi người dùng (`evidence/interviews/`).
