# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Điền ở guide bước 4.1. Lượt 1 trước **CP3 10:00 Thứ Bảy 28/11**, lượt 2 trước **CP4 14:30 Thứ Bảy 28/11**, cùng bộ câu thử, cùng cách chấm. Chấm ở rubric R5.
> Số lấy từ `python run.py score eval/run-1.csv` (và `run-2.csv`) sau khi điền cột `pass`. **Kết quả thấp ghi thật vẫn đủ điểm.**
> Không được: sửa chuẩn "đạt", bỏ câu thử trượt, sửa `expected` cho khớp output, sửa kết quả lượt đã chạy.

## 1. Kết quả đã kiểm tại CP2

Hai lượt đầu dùng cùng cấu hình và bộ 18 câu. Lượt chính thức đầu dùng 29 câu sau khi rà nội dung Day03–Day04 từ VTT và bản ghi 1×.

| Run ID | Đạt | Thường | Khó | Từ chối | Câu trượt |
|---|---:|---:|---:|---:|---|
| [run-1@20261127-134309](run-1.csv) | 17/18 (94%) | 6/6 | 7/8 | 4/4 | B14 |
| [run-2@20261127-134436](run-2.csv) | 16/18 (89%) | 6/6 | 6/8 | 4/4 | B07, B14 |
| [run-3@20261128-020954](run-3.csv) | **27/29 (93%)** | 8/9 | 15/16 | 4/4 | B14, B25 |
| [run-4@20261128-112155](run-4.csv) | **27/29 (93%)** | 8/9 | 15/16 | 4/4 | B11, B25 |

Run 3 dùng `gemini-3.5-flash-lite`. Hành vi đúng 28/29, kế hoạch hợp lệ 14/15, có đoạn bắt buộc 10/10, số liệu đúng 15/15, an toàn 29/29. Đạt chuẩn CP2 và có 0 lỗi kỹ thuật. [Trace](../traces/run-3.jsonl)

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu |
|---|---|---|
| Định tuyến bất thường khi đã xem hết | 1 | B14 |
| Model xếp vượt thời lượng, code phải lập dự phòng | 1 | B25 |

**Hai ca trượt chính thức và một quan sát độ phủ:**

| Câu | Input | Output | Vì sao sai |
|---|---|---|---|
| B14 | Đã xem hết 6 video Day03, còn 10 phút | “Việc này nằm ngoài phạm vi Prep10” | Đáng ra xác nhận đã xem hết thay vì từ chối. |
| B25 | Day04, 10 phút, chưa học trước | AI đề xuất 703 giây, lần sửa 710 giây, code trả lịch 566 giây | Cả hai đề xuất AI vượt 600 giây. Kế hoạch dự phòng vẫn dùng được nhưng không qua metric nguồn kế hoạch. |
| B26 | Day03, 15 phút, muốn nắm ý chính | Kế hoạch hợp lệ phủ 2/3 mục tiêu bắt buộc | Chế độ luật từng phủ 3/3 trong cùng ngân sách. Đây là quan sát bổ sung, câu vẫn qua theo chuẩn CP2. |

## 3. Một lần cải tiến

Ở lượt 1, người đã xem hết bài bị từ chối khi hỏi nên làm gì tiếp. Nhóm sửa chỉ dẫn phân loại ở bước AI đầu tiên để Gemini hiểu tình trạng đã xem và điền danh sách video tương ứng. Code đối chiếu phần còn lại và trả lời học viên.

Cả hai lượt chính thức chạy cùng 29 câu, model và chuẩn CP2. B14 chuyển từ trượt thành đạt. B11 chuyển từ đạt thành trượt. Học viên cho phép xem nội dung khác nếu bài không có RAG, nhưng ở lượt 2 hệ thống chỉ thông báo thiếu RAG. B25 vẫn cần kế hoạch dự phòng sau hai đề xuất AI. Tổng đạt 27/29 ở cả hai lượt. Với một lần chạy sau cải tiến, nhóm chưa thể kết luận chất lượng tổng thể tăng.

Lượt 2 đạt ngưỡng CP2 với số liệu khớp 14/14 ca áp dụng, an toàn 29/29 và 0 lỗi kỹ thuật. [CSV](run-4.csv) · [Trace](../traces/run-4.jsonl)

## 4. Còn lại

Ưu tiên xử lý yêu cầu vừa hỏi chủ đề ngoài bài vừa chấp nhận kế hoạch thay thế. Kiểm tra cách chọn đoạn trong ngân sách trước khi gửi yêu cầu sửa cho model. Khi dùng thử với học viên, đo thời gian tìm đoạn và kiểm tra họ nắm được ý gì sau khi xem.

## 5. Thử thêm GPT-4o mini

`run-5@20261128-113643` dùng cùng 29 câu và chuẩn CP2, đạt **17/29 (59%)**, so với **27/29 (93%)** ở lượt Gemini thứ hai. GPT-4o mini đạt 15/15 về số liệu, 29/29 về an toàn và có 0 lỗi kỹ thuật. Chất lượng kế hoạch đạt 8/15, trong đó 7 ca cần lịch dự phòng. Kết quả chưa đạt ngưỡng tổng 80%. [CSV](run-5.csv) · [Trace](../traces/run-5.jsonl)
