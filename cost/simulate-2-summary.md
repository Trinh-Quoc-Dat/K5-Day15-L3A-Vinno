# Tóm tắt mô phỏng simulate-2@20261128-113934

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 23 | 1 | 2763 | 197 | 1.7 | 3.4 |
| dung_vua | 23 | 1 | 3453 | 254 | 2.0 | 4.1 |
| dung_nhieu | 4 | 2 | 4278 | 342 | 3.0 | 6.8 |

Tỉ lệ đạt dùng để tính: 17/29 (59%) — lượt run-5@20261128-113643

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-5.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (300 người) | Chi phí / tháng — cơ sở (700 người) | Chi phí / tháng — cao (1.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gpt-4o-mini (vào 0.15 · ra 0.6 $/1M) | $0.00062 | $0.0011 | $0.00098 | $0.9842 | $2.30 | $3.28 | $0.0033 |
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.0012 | $0.0020 | $0.0018 | $1.83 | $4.27 | $6.10 | $0.0061 |
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0015 | $0.0026 | $0.0024 | $2.46 | $5.75 | $8.21 | $0.0082 |
| gemini-3.8-flash (từ 01/01/2027) (vào 1.5 · ra 7.5 $/1M) | $0.0066 | $0.0112 | $0.0104 | $10.41 | $24.30 | $34.71 | $0.0347 |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0066 | $0.0112 | $0.0104 | $10.41 | $24.30 | $34.71 | $0.0347 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.1) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gpt-4o-mini. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
