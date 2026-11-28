# Tóm tắt mô phỏng simulate-1@20261128-112422

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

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
