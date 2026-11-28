# Prep10 · Kịch bản demo CP4

[Bốn slide trình chiếu](../demo-slides.pdf)

| Trang | Nội dung nói | Người trình bày đề xuất |
|---|---|---|
| 1 · Nhóm Vinno | Giới thiệu Prep10 và lát cắt chuẩn bị trước buổi của học viên L3A. | Đạt |
| 2 · Bài toán | 12/21 phiếu nêu thiếu thời gian. Đọc lời S04 trong [khảo sát](../evidence/summary.md). | Huy |
| 3 · Cách giải quyết | Demo Day03 với 10 phút, chỉ mốc xem, tổng thời gian và ý còn thiếu. Dùng ca đã xem hết video nếu cần thử thêm. | Phát |
| 4 · Kết thúc | So sánh [hai lượt đánh giá](../eval/report.md), nêu [chi phí](../cost/cost-estimate.md) và đề xuất đo thời gian chọn đoạn với học viên. | Việt |

Trước khi nộp, đội trưởng mở link video dự phòng bằng cửa sổ ẩn danh và thử một yêu cầu mới trên máy demo.

[Video dự phòng CP4, 1 phút 09 giây, có phụ đề](demo-backup.mp4)

## Lời thoại Vòng 1 · 5 phút

**0:00–0:30 · Slide 1.** Chào ban giám khảo, tụi em là nhóm Vinno, lớp L3A. Prep10 giúp học viên còn khoảng 10 phút trước buổi học biết nên xem đoạn nào để nắm ý chính.

**0:30–1:05 · Slide 2.** Trong 21 phiếu khảo sát nhóm dùng để phân tích, 12 bạn nêu thiếu thời gian là lý do chính khi chưa xem hết bài gần nhất. Một bạn viết “Không biết phải chuẩn bị gì trước”. Nhóm chọn giải quyết bước ưu tiên đoạn video khi thời gian có hạn.

**1:05–1:45 · Slide 3.** Học viên nhập ngày và quỹ thời gian. Gemini đọc nhu cầu và chọn đoạn từ bản đồ bài học và tín hiệu tổng hợp của lớp. Code kiểm tra mã đoạn và thời lượng. Kết quả cho biết mốc xem, mục tiêu đã được bao phủ và mục tiêu còn lại.

**1:45–3:50 · Demo trực tiếp.** Mở Prep10. Nhập “Day 3, mình có 10 phút. Mình nên xem những đoạn nào để nắm ý chính?” và bấm gửi. Khi có kết quả, chỉ tổng thời lượng so với 10 phút, rồi đọc tên video, mốc bắt đầu–kết thúc và ý cần nắm của một đoạn có trên màn hình. Chỉ phần độ phủ mục tiêu và câu tự kiểm nếu có. Mở tab dấu vết để chỉ tên model và số token. Nếu API gặp lỗi, mở video dự phòng. Giữ câu “Day 3 mình xem hết 6 video rồi, còn 10 phút thì xem gì?” cho phần thử ca khó nếu giám khảo muốn.

**3:50–5:00 · Slide 4.** Hai lượt Gemini trên cùng bộ 29 câu đều đạt 27 câu. B14 đã sửa, B11 trượt mới, B25 vẫn dùng lịch dự phòng. Nhóm dùng Free Tier để đo token, rồi áp đơn giá Paid Tier để ước tính khoảng 0,0018 USD mỗi tác vụ thành công. Tiếp theo nhóm muốn đo với học viên xem họ tìm được đoạn nhanh hơn bao lâu và nắm được ý gì sau khi xem. Cảm ơn ban giám khảo.

## Câu hỏi giám khảo có thể hỏi

| Câu hỏi | Ý trả lời |
|---|---|
| Prep10 khác trang pre-class hiện có thế nào? | Mục lục cho biết có những video nào. Prep10 lập lịch theo số phút, chỉ mốc trong video và cho biết mục tiêu nào còn thiếu. |
| Chưa học thì sao biết mình vướng ở đâu? | Chỉ cần ngày và số phút. Chủ đề đang vướng là thông tin tùy chọn. |
| Mốc bắt đầu và kết thúc do AI đặt à? | Model chọn mã đoạn có sẵn. Code tra mốc từ bản đồ bài học và tính tổng số giây. |
| Làm sao biết lịch bao phủ ý quan trọng? | Đo độ phủ bằng mục tiêu gắn với từng đoạn, hiển thị phần còn thiếu. Phép đo này được báo riêng trong đánh giá. |
| Vì sao chỉ có Day03–04? | Hai ngày đã có bản đồ và nội dung được rà cho lát cắt demo. Mở rộng cần kiểm nguồn và mốc trước khi đưa vào. |
| Tại sao sửa rồi vẫn 27/29? | B14 từ trượt thành đạt. B11 trượt mới vì thiếu gợi ý thay thế khi không có RAG. B25 vẫn phải dùng lịch dự phòng. |
| B25 có làm người học xem quá 10 phút? | Bộ kiểm phát hiện lịch quá giờ. Người học nhận lịch dự phòng vừa giờ. Chuẩn CP2 chấm trượt ca này vì lịch hợp lệ do code dựng. |
| Free Tier sao lại có chi phí? | API vẫn trả số token. Nhóm dùng đơn giá trả phí để dự toán, ra 0,0018 USD/tác vụ thành công và 6,61 USD/tháng cho kịch bản 700 học viên. Hai phiên 429 đã được ghi riêng. |
| Vì sao chọn Gemini? | Trên cùng benchmark Gemini đạt 27/29, GPT‑4o mini đạt 17/29. Nhóm chọn Gemini theo kết quả hiện tại. |
| AI có nhìn được log từng học viên không? | Luồng demo chỉ dùng bản đồ bài và tín hiệu tổng hợp cấp lớp. Log gốc lưu local. |
| Đã chứng minh tiết kiệm 5 phút chưa? | Đây là mục tiêu cần đo. Nhóm sẽ so thời gian chọn đoạn và khả năng trả lời câu tự kiểm với cách dùng mục lục. |
