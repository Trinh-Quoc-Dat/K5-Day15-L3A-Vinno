# Chi phí khi dùng Prep10

Ba nhóm dùng ít, vừa và nhiều chiếm 50%, 38% và 12%. Tần suất giả định là 2, 6 và 12 phiên/người/tháng, suy từ log 436 học viên trong 21 ngày. Ba kịch bản dùng 300, 700 và 1.000 người. [Nguồn, giả định và đơn giá nhóm đã cấu hình](personas.yaml)

## Kết quả

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 22 | 1 | 2456 | 250 | 1.6 | 3.4 |
| dung_vua | 22 | 1 | 2974 | 320 | 1.7 | 3.7 |
| dung_nhieu | 4 | 2 | 5165 | 552 | 3.2 | 6.8 |

Tỉ lệ đạt dùng để tính: 27/29 (93%) — lượt run-4@20261128-112155

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-4.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (300 người) | Chi phí / tháng — cơ sở (700 người) | Chi phí / tháng — cao (1.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.0012 | $0.0013 | $0.0012 | $2.05 | $4.78 | $6.83 | $0.0068 |
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0016 | $0.0018 | $0.0016 | $2.83 | $6.61 | $9.44 | $0.0094 |
| gemini-3.8-flash (từ 01/01/2027) (vào 1.5 · ra 7.5 $/1M) | $0.0067 | $0.0072 | $0.0066 | $11.49 | $26.82 | $38.31 | $0.0383 |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0067 | $0.0072 | $0.0066 | $11.49 | $26.82 | $38.31 | $0.0383 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.1) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-3.5-flash-lite. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 2/50.

Seed 42. [CSV từng phiên](simulate-1.csv) · [Tóm tắt do script sinh](simulate-1-summary.md) · [Lượt đánh giá dùng để tính](../eval/run-4.csv)

## Quyết định

Ở kịch bản 700 học viên, chi phí model dự kiến là $6.61/tháng, tương đương $0.0094/người/tháng. Chi phí mỗi tác vụ thành công là $0.0018 với gemini-3.5-flash-lite. Mục tiêu tiết kiệm 10 phút/người/tháng ở §2 là giả định cần đo. Nhóm đề xuất thử với học viên để quyết định có mở rộng.

## So sánh với GPT-4o mini

Lượt mô phỏng `simulate-2` dùng 50 phiên, seed 42 và có 0 phiên lỗi. Tỷ lệ đạt dùng để tính chi phí trên mỗi tác vụ thành công là 17/29 từ lượt `run-5@20261128-113643`. [CSV mô phỏng](simulate-2.csv) · [Tóm tắt](simulate-2-summary.md) · [Kết quả benchmark](../eval/run-5.csv)

| Model đo token | Benchmark đạt | Chi phí / tác vụ thành công | 300 người / tháng | 700 người / tháng | 1.000 người / tháng |
|---|---:|---:|---:|---:|---:|
| Gemini 3.5 Flash-Lite | 27/29 | $0.0018 | $2.83 | $6.61 | $9.44 |
| GPT-4o mini | 17/29 | $0.0011 | $0.98 | $2.30 | $3.28 |

Tính theo đơn giá Standard chưa áp giảm giá cache, 29 câu benchmark GPT-4o mini tốn khoảng $0.0175 và 50 phiên mô phỏng tốn $0.0311. Tổng khoảng $0.0510 khi tính cả lần thử kết nối 3 câu. Đây là ước tính từ token đo được. [Đơn giá OpenAI](https://developers.openai.com/api/docs/models/gpt-4o-mini)
