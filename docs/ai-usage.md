# Khai báo dùng AI

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | Claude Code (Claude Opus 5.5) | Viết `codebase/` (agent, tools, ai), `eval/grade.py`, `scripts/build_data.py` theo thiết kế của nhóm | Chạy thử từng luồng, đọc lại code; mỗi người giải thích được phần có tên mình | Nguyễn Quốc Việt |
| Prompt / thiết kế lời gọi mô hình | Claude Code | Viết nháp prompt 2 bước | Sửa theo câu thử trượt ở lượt 1 | Nguyễn Quốc Việt |
| Đào data | Claude Code | Viết script đếm (`evidence/scripts/`), đề xuất định nghĩa chặt ≥30 giây sau khi kiểm lỗi "mở mà không xem" | Chạy lại script, đối chiếu số với `evidence/data-mining.md` | Phạm Hồng Khánh Huy |
| Nội dung bài (`data/lesson_content.json`) | Claude Code | Viết **bản nháp** tóm tắt đoạn, câu tự kiểm từ tên ý kiến thức | Người xem video sửa lại từng đoạn, đổi `da_kiem` = true | Trần Hoàng Phát |
| Viết câu thử (benchmark) | Claude Code | Viết câu `tu_viet` / `data_that` theo lưới; chọn + gán nhãn 5 câu `nguoi_dung` (B19–B23) từ khảo sát | Câu chữ `nguoi_dung` là nguyên văn phiếu khảo sát (không bịa); `expected` suy từ luật §4, không chạy model rồi gán | Trần Hoàng Phát |
| Chấm cột `pass` | Không dùng LLM | `eval/grade.py` chấm bằng code theo `metric_spec.yaml` | Người thứ hai chấm tay 5 output để đối chiếu | Trịnh Quốc Đạt |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
