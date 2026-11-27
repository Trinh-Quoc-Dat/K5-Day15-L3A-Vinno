# Bằng chứng cho Prep10 · CP2

## Ai gặp khó khăn và trong hoàn cảnh nào?

Bản xuất khảo sát ngày 27/11/2026 có **31 phiếu**. Số liệu dưới đây chỉ dùng **21 phiếu nộp rải từ 17:29 đến 18:10** (S01–S21, đều lớp L3A). **10 phiếu còn lại (S22–S31) nộp thành một cụm lúc 18:24 — 10 phiếu trong 35 giây**; theo nhóm, đây là phiếu điền trong phòng hackathon và không chắc được điền độc lập, nên chỉ để lại cuối [responses.csv](survey/responses.csv) (10 dòng S22–S31) và **không tính** vào các số dưới đây. Trong 21 phiếu dùng được có 8 phiếu của học viên đi làm (3 toàn thời gian, 5 bán thời gian) và 13 phiếu chỉ đi học. Mỗi dòng là một phiếu; để tính lại, lọc theo câu 2 rồi đếm câu 5 và 6.

| Câu hỏi | 21 phiếu dùng được | Trong đó 8 phiếu đi làm |
|---|---:|---:|
| Thiếu thời gian là lý do chính khi chưa xem hết bài gần nhất (câu 5) | 12 | 5 |
| Video dài hoặc khó tập trung (câu 5) | 5 | 2 |
| Không biết ưu tiên phần nào để xem (câu 5) | 2 | 1 |
| Thường còn từ 5 đến dưới 15 phút trước buổi (câu 6) | 7 | 4 |

Mẫu số câu 5 gồm cả các phiếu chọn lý do khác hoặc "Không áp dụng". Các số trên chỉ dùng câu 2, 5 và 6. Cột 8 phiếu đi làm là số đếm thô (n nhỏ, không quy ra phần trăm). Một số câu trả lời về nơi xem chọn cả nền tảng và "Không xem" nên chưa dùng cột đó để ước lượng mức dùng LMS.

## Người trả lời mô tả khó khăn thế nào?

Trích nguyên văn câu hỏi mở về điều khó chịu nhất, theo mã phiếu (đều trong nhóm S01–S21):

- S04 — "Không biết phải chuẩn bị gì trước"
- S06 — "Khó tập trung"
- S14 — "Khó hiểu bài giảng khi không có ứng dụng thực tế"
- S18 — "Chưa học nên chưa biết cái gì là quan trọng nhất của bài"
- S19 — "Mệt và lười - nội dung k biết cái nào chính"

## Đối chiếu với log pre-class

Trong 727 lượt học viên–ngày xem ít nhất 30 giây, 228 lượt (31,4%) xem ≥80% video của ngày. Trung vị thời lượng xem là 7,5 phút. Log quan sát riêng trang pre-class. Khảo sát hỏi cả pre-class lẫn LMS. Hai nguồn có đơn vị quan sát khác nhau. [Nguồn, script và năm ví dụ từ log](data-mining.md)

Kết quả ủng hộ việc cho học viên nhập ngày học và thời gian còn lại ngay khi mở Prep10. Khó chọn trọng tâm là lý do chính của 2/21 phiếu (1 trong 8 phiếu đi làm). Việc Prep10 giúp học viên chọn nhanh hơn và học được bao nhiêu còn cần đo bằng dùng thử.

**Giới hạn ở CP2.** Dùng 21/31 phiếu; 10 phiếu cụm 18:24 bị loại như trên. Chưa xác minh từng người hay số người duy nhất. Mẫu nghiêng về học viên chỉ đi học (13/21); nhóm mục tiêu đi làm chỉ có 8 phiếu nên cột đó đọc theo số đếm thô. Dùng khảo sát để kiểm lại nguồn log, không thay cho log. Câu "tưởng tượng còn 10 phút" chỉ cho ví dụ cách diễn đạt — đã đưa 5 câu vào [eval/benchmark.csv](../eval/benchmark.csv) với nguồn `nguoi_dung`. Chưa có ghi chép phỏng vấn cá nhân trong repo.
