# Data card — dữ liệu bản chạy thử Prep10 dùng

> Không commit nguyên file data BTC cấp: file gốc để ở `data-btc/` (đã có trong `.gitignore`). Repo chỉ có số đã tổng hợp cấp lớp và phần nhóm tự viết.

## Dataset 1 · `data/lesson_structure.json` — cấu trúc bài (data thật, tổng hợp)

| | |
|---|---|
| Dùng để làm gì | Nguồn cho công cụ `get_lesson_map` (mã đoạn, mốc giây, thời lượng); `validate_plan` và `eval/grade.py` tính lại tổng thời lượng từ đây |
| Từ đâu | `data/preclass/events.csv` của repo đề (BTC cấp, nhật ký thật đã ẩn danh, 05/11 → 25/11/2026) |
| Xử lý những bước gì | Chỉ dòng `actor = learner` · thời lượng video = max `duration` trong `video_ended` · câu hỏi giữa video: `quiz_item_opened.data.question_id` dạng `...:mMM:...` → video thứ MM, mốc = trung vị `at_video_seconds` · mỗi video tách 2 đoạn tại mốc câu hỏi. Script: `scripts/build_data.py` |
| Số dòng / số đoạn | Day 03 + Day 04 · 12 video · 24 đoạn (37–189 giây / đoạn) · Day 03: 18,9 phút · Day 04: 19,1 phút |
| **Số ngày** | Theo **mục lục trang pre-class** (học viên thấy và gọi như vậy), KHÁC mã ngày trong data ở 2 ngày này: Day 03 "Prompt Engineering & Tool Calling" = data `program-day04` (video `d04-r3-*`); Day 04 "Từ chatbot đến agentic agent" = data `program-day03` (video `d03-r2-*`). Đối chiếu ngày 27/11/2026 bằng tên + thời lượng 6 bài giảng và tên 2 mini lab mỗi ngày trên mục lục (khớp mã lab trong data). Ánh xạ ở `COURSE_TO_DATA` trong `scripts/build_data.py` |
| Phiên bản / ngày lấy | Bộ đề commit `6225f90` · dựng 27/11/2026 |
| Nhãn | thật (tổng hợp) |
| Giới hạn | Chỉ 2 ngày học. Ranh giới đoạn theo mốc câu hỏi giữa video, chưa theo ý nội dung |

## Dataset 2 · `data/class_signals.json` — tín hiệu lớp theo đoạn (data thật, tổng hợp cấp lớp)

| | |
|---|---|
| Dùng để làm gì | Nguồn cho công cụ `class_signals`: xếp hạng ưu tiên đoạn và số trong lý do; `so_lieu_khop` kiểm số trong output với file này |
| Từ đâu | `events.csv`, `chat.csv`, `answers.csv` của `data/preclass` |
| Xử lý những bước gì | Theo đoạn: `nguoi_xem_het` (học viên đã xem ≥80% đoạn, hợp các khoảng `segments`) · `cau_hoi_tro_giang` (lượt `chat_sent` có `video_seconds` trong đoạn, nối video qua `chat.csv.transcript`) · `tua_lai` (tua lùi đáp vào đoạn, bỏ 15 giây đầu video) · `gap_cau_hoi_giua`. Theo KC: câu ôn tập cuối ngày (`pre_post_post`, `lan_thu = 1`) đúng / tổng. **Không có mã học viên, chỉ số đếm.** Script: `scripts/build_data.py` |
| Số dòng / số đoạn | 24 đoạn · 24 KC (12 / ngày) |
| Nhãn | thật (tổng hợp) |
| Giới hạn | Câu ôn tập chỉ 17–27 người / KC; câu hỏi trợ giảng 1.025/1.260 lượt nối được tới video. Data chỉ thấy trang pre-class, không thấy LMS |

## Dataset 3 · Bản đồ nội dung và mục tiêu

| Hạng mục | Chi tiết |
|---|---|
| Nguồn | 86 VTT địa phương ở `data-btc/transcripts/Day01` đến `Day15`. Prep10 dùng 12 transcript của hai ngày đang hỗ trợ. |
| Dữ liệu chạy | `lesson_content.json` có 11 mục tiêu ở Day03 và 10 ở Day04, gồm 3 và 4 mục tiêu bắt buộc tương ứng. `covers` nối đoạn với mục tiêu được giải thích. `requires` chỉ dùng khi có quan hệ tiên quyết được xác nhận. `source` ghi mã video, VTT địa phương, mốc trong log và cách rà. |
| Cách biên soạn | Dùng lời giảng và mục lục để rà lại tóm tắt, mục tiêu, câu tự kiểm và mã đoạn. Mục tiêu bắt buộc là đề xuất cho lượt preview dựa trên các định nghĩa và phần tổng kết của bài. |
| Mốc thời gian | Cuối lời giảng của 12 VTT sớm hơn độ dài ghi trong log khoảng 14–20 giây. Khi bản ghi 1× có khoảng chờ đầu/cuối hoặc dừng ở quiz, dùng đồng hồ hiển thị và phụ đề tại các khung hình quanh ranh giới để đối chiếu nội dung. `start/end` lấy từ log BTC, theo thời gian bài giảng. |
| Trạng thái duyệt | Đã rà 24/24 đoạn bằng VTT và khung hình bản ghi 1× của 12 video. `da_kiem=true` và `source.reviewed_using=recording_and_vtt` ghi nhận lần rà cục bộ bằng Codex ngày 28/11. Việc kiểm lại từng mốc trên pre-class trực tiếp và xác nhận của nhóm còn chờ. |
| Đo độ phủ | Hợp các mã `covers` của đoạn được chọn. Mỗi ý tính một lần. Các mục tiêu bắt buộc ngoài tập này được hiển thị riêng. |

## Dataset 4 · `eval/benchmark.csv` — bộ câu thử

Câu `tu_viet` do nhóm viết theo lưới: ngày (03 / 04 / ngày không có) × ngân sách (1–40 phút, thiếu) × đã xem (không / vài video / hết) × chỗ lo (không / có trong bài / không có trong bài) × yêu cầu ngoài phạm vi. Câu `data_that` dựng quanh đoạn có tín hiệu thật (ghi rõ số nào là data, câu chữ tự viết). Câu `nguoi_dung` chép nguyên văn cách người dùng thật nói — từ khảo sát (mã phiếu S…) hoặc phỏng vấn (P…), bỏ tên; `expected` suy từ luật §4, không chạy model rồi gán nhãn.
