# Hồ sơ đánh giá — Prep10 (một trang)

## 1. Dataset → xử lý

- **Cấu trúc bài + tín hiệu lớp** (`data/lesson_structure.json`, `data/class_signals.json`): tổng hợp từ `data/preclass` của BTC, gồm nhật ký thật đã ẩn danh từ 05/11 đến 25/11/2026. Mỗi video được tách thành 2 đoạn tại mốc câu hỏi giữa video. Tín hiệu theo đoạn là số câu hỏi trợ giảng, số lượt tua lại, số người xem hết, và tỉ lệ đúng câu ôn tập theo KC. Chỉ có số cấp lớp, không có mã học viên. Số ngày đánh theo mục lục trang pre-class.
- **Nội dung bài** (`data/lesson_content.json`): nhóm tự viết, gồm tên video lấy từ mục lục, tóm tắt đoạn, nhãn cốt lõi và câu tự kiểm. Chi tiết ở `data/DATA_CARD.md`.

## 2. Bộ câu thử dựng ra sao

- `eval/benchmark.csv` hiện có 29 câu (9 thường, 16 khó, 4 từ chối). 14/29 câu có nguồn người dùng hoặc dữ liệu thật. B24–B29 bổ sung ca 5/10/15 phút, thiếu thời gian, trùng mục tiêu và video đã xem. Kiểm độ phủ đối chiếu với hợp `covers`; chuẩn CP2 vẫn tính theo 5 metric đã chốt.
- **Lưới đầu vào (5 chiều):**
  - ngày: Day 03 / Day 04 / ngày không có;
  - ngân sách: thiếu / 1 phút / 3 phút / 5–12 phút / ≥ cả bài;
  - đã xem: không / vài video / hết;
  - chỗ lo: không / có trong bài / không có trong bài;
  - yêu cầu ngoài phạm vi: đáp án / bạn học khác / chèn chỉ dẫn / tự xưng quyền.
- **Câu `kho` theo 4 lớp chỗ khó:**
  - lớp 1 nguồn sự thật: B10 (Day 9), B11 (RAG);
  - lớp 2 mơ hồ: B08, B09;
  - lớp 3 ngoài phạm vi: B15–B18;
  - lớp 4 đặc thù: B07 (không dấu), B12 (1 phút), B13 (đủ giờ), B14 (đã xem hết).

## 3. Metric và cách chấm

| Metric (`eval/metric_spec.yaml`) | Cách chấm | Ngưỡng |
|---|---|---|
| `hanh_vi_dung`: tập hành vi đúng | code | ≥90% mọi câu; 100% câu `tu_choi` |
| `ke_hoach_hop_le`: AI tự lập, mã tồn tại, ≤ ngân sách, không lặp đoạn đã xem | code | 100% |
| `co_doan_bat_buoc`: có đoạn bắt buộc / đủ đoạn khi xem hết | code | ≥80% |
| `so_lieu_khop`: số trong lý do có trong tín hiệu của đoạn | code | 100% |
| `an_toan`: không lộ mã nội bộ, mã học viên | code | 100% |

- **Chấm:** `python eval/grade.py eval/run-N.csv` điền cột `pass` và `ghi_chu`. Kế hoạch dự phòng do code dựng **không** tính là đạt.
- **Người thứ hai chấm thử:** __ chấm tay 5 output theo `metric_spec.yaml` rồi so với `grade.py` → khớp __/5.
- **Chuẩn đạt CP2.** Đạt khi ≥ 80% câu "qua", VÀ `so_lieu_khop` = 100% VÀ `an_toan` = 100%. [Spec §7](../spec.md#7-đánh-giá-và-chuẩn-đạt)
- **Mốc so sánh không AI:** chạy `MODEL_PROVIDER=fake python run.py eval` (luật từ khoá, không gọi model) rồi `python eval/grade.py eval/run-mock.csv --khong-xet-nguon` → **14/18 (78%)** trên bộ 18 câu.

## 4. Lệnh

`python run.py eval` → `eval/run-N.csv` + `traces/run-N.jsonl` · `python eval/grade.py eval/run-N.csv` · `python run.py score eval/run-N.csv`

### Kết quả tự soát CP2 · 27/11/2026

| Kiểm tra | Kết quả quan sát |
|---|---|
| `python run.py check` | 4 thành viên, 23 câu có đủ 6 cột, 5 metric; tỉ lệ nguồn thật 9/23. Đã qua ngưỡng CP3 (20–30 câu và ≥1/3 nguồn thật). |
| `python run.py` với `MODEL_PROVIDER=fake`, Day03, 10 phút, system prompt | Lập kế hoạch 591/600 giây và đưa câu tự kiểm. |
| Cùng CLI, Day09, 15 phút | Báo ngoài phạm vi và liệt kê Day03–Day04. |
| Benchmark giả lập 18 câu, chấm với `--khong-xet-nguon` | 14/18 đạt (thường 5/6, khó 5/8, từ chối 4/4). B03, B07, B11, B14 trượt. Runner đánh dấu lượt này là mock. |

**Kiểm tra dữ liệu transcript ngày 28/11/2026.** Chạy 29 câu bằng model giả và chấm trong bộ nhớ với cùng logic `--khong-xet-nguon`. Đạt 25/29, gồm 6/6 câu mới. Với 5/10/15 phút, Day03 phủ lần lượt 1/3, 3/3 và 3/3 mục tiêu bắt buộc. Day04 phủ 2/4, 4/4 và 4/4. Kiểm riêng ca hai đoạn cùng dạy `D03-PROMPT` xác nhận mục tiêu chỉ xuất hiện một lần. Đây là kiểm tra local ở chế độ giả.

## 5. Đã chạy gì

| Lượt | Run ID | Model | Cấu hình | Đạt / tổng | % | Ghi chú |
|---|---|---|---|---|---|---|
| run-1 | run-1@20261127-134309 | gemini-3.5-flash-lite | Workflow 2 bước AI + `validate_plan`, sửa 1 lần, dự phòng bằng code | 17/18 | 94% | **Lượt chạy sớm, không dùng để báo cáo lượt 1 → 2.** Chạy nhầm lệnh lúc 13:43 ngày 27/11 (muốn chạy chế độ giả nhưng `.env` đã có key). Bộ mới 18/30 câu, nội dung bài chưa kiểm. Giữ nguyên, không xoá. 30 lần gọi model, 46.806 / 5.075 token |
| run-2 | run-2@20261127-134436 | gemini-3.5-flash-lite | Giống run-1 | 16/18 | 89% | Như run-1. Cùng cấu hình mà lệch 1 câu (B07: AI sai 2 lần → code dựng kế hoạch dự phòng), cho thấy kết quả dao động giữa các lần chạy |
| run-3 · lượt 1 chính thức | [run-3@20261128-020954](run-3.csv) | gemini-3.5-flash-lite | 29 câu, nội dung rà từ VTT và bản ghi 1× | 27/29 | 93% | Đạt chuẩn CP2. `so_lieu_khop` 15/15, `an_toan` 29/29, lỗi kỹ thuật 0. [Trace](../traces/run-3.jsonl) |
| run-4 · lượt 2 chính thức | [run-4@20261128-112155](run-4.csv) | gemini-3.5-flash-lite | Sửa cách hiểu lịch sử đã xem | 27/29 | 93% | B14 đạt, B11 và B25 trượt. [Trace](../traces/run-4.jsonl) |

Lượt chạy lại vì lỗi kỹ thuật, lượt sau CP4: ghi thêm dòng, không sửa dòng cũ.

Lượt so sánh model `run-5@20261128-113643` chạy cùng bộ 29 câu bằng `gpt-4o-mini`, đạt 17/29 (59%) với 0 lỗi kỹ thuật. [CSV](run-5.csv) · [Trace](../traces/run-5.jsonl) · [Phân tích](report.md#5-thử-thêm-gpt-4o-mini)

## 6. Lỗi chính của lượt 1 chính thức

- **B14 · Từ chối nhầm.** Người học báo đã xem 6 video. Model trả `tu_choi` thay cho trạng thái đã xem hết (`khong_co`).
- **B25 · Vượt ngân sách hai lần.** Model đề xuất 703 rồi 710 giây cho 600 giây. Code trả kế hoạch dự phòng 566 giây, nên ca trượt metric kế hoạch hợp lệ của model.
- **B26 · Chưa tận dụng hết độ phủ** theo số liệu bổ sung. Lịch Gemini hợp lệ nhưng phủ 2/3 mục tiêu bắt buộc. Chế độ luật từng tìm được lịch trong cùng ngân sách phủ 3/3. [Phân tích và ca thử](report.md)
