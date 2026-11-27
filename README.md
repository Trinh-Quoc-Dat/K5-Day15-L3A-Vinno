# Vinno — Prep10: "10 phút trước buổi"

**Thành viên, lớp, track:** xem [TEAMS.md](TEAMS.md) · Track A (EdTech) · lớp L3A · AI20K khoá 5.

**Lát cắt:** *Một học viên L3 đi làm · tối trước buổi chỉ có vài phút cho pre-class · AI quyết định xem những đoạn video nào, theo thứ tự nào (mã đoạn + mốc giây, lý do lấy từ tín hiệu thật của lớp); thiếu thông tin thì hỏi lại; không đủ thời gian hoặc không có trong bài thì nói thẳng · học viên xem đúng đoạn cốt lõi trong số phút mình có và trả lời được 1 câu tự kiểm.*

**Vì sao:** pre-class mỗi ngày dài khoảng 22 phút video. Trong 150 học viên thật sự xem video Day01 (≥30 giây), chỉ 24 người (16%) còn xem video Day09. Chỉ 31,4% lượt (học viên, ngày) xem ≥80% bài của ngày. Chi tiết: [evidence/](evidence/), script `evidence/scripts/preclass_funnel.py`.

## Chạy trong 3 phút

Python 3.10+. Bản chạy thử **không cần `pip install`**. `pandas` chỉ cần nếu dựng lại data từ file BTC (`scripts/`).

```bash
python run.py                 # gõ câu hỏi, vd: Mai học Day 4, mình có 10 phút, phần system prompt hơi lú
python run.py check           # kiểm bộ câu thử, metric, TEAMS.md
copy .env.example .env        # macOS/Linux: cp .env.example .env — rồi điền API_KEY (Gemini)
python run.py eval --try      # thử nối model: 3 câu đầu
python run.py eval            # chạy cả bộ → eval/run-N.csv + traces/run-N.jsonl
python eval/grade.py eval/run-1.csv   # chấm tự động bằng code theo eval/metric_spec.yaml → điền cột pass
python run.py score eval/run-1.csv    # % đạt
python run.py simulate        # mô phỏng chi phí 50 phiên → cost/simulate-N.csv
python codebase/web.py        # giao diện web → mở http://127.0.0.1:8010 (cùng luồng answer() với eval)
```

API của giao diện web (`codebase/web.py`): `GET /api/days` · `GET /api/health` · `POST /api/plan {"text", "overrides"}`. `overrides` dùng cho các nút "+5 phút", "Đã xem video N", "Bỏ đoạn này". Kết quả trả về gồm kế hoạch có cấu trúc, tín hiệu lớp của từng đoạn, và trace các bước AI / công cụ / code kiểm.

Chưa có key thì `python run.py` chạy **chế độ giả**: kế hoạch dựng bằng luật đơn giản, không gọi AI, output ghi rõ `[CHẾ ĐỘ GIẢ]`. Chế độ này cũng là **mốc so sánh "không có AI"**.

Dựng lại data từ file BTC (chỉ khi cần): đặt `data/preclass` của repo đề vào `data-btc/preclass` (đã gitignore), `python -m pip install pandas`, rồi `python scripts/build_data.py`.

## Hình dạng: workflow cố định, AI làm 2 bước, code kiểm

```
tin nhắn → [AI 1] hiểu yêu cầu (JSON: hành vi, ngày, số phút, đã xem, chỗ lo)
         → [code] định tuyến: thiếu ngày/phút → hỏi lại · ngày không có → "không có" · phần bị từ chối
         → [công cụ, chỉ đọc] get_lesson_map · class_signals · search_segments
         → [code] đủ giờ xem hết → xếp hết · không đủ cho đoạn cốt lõi nào → hỏi lại
         → [AI 2] chọn đoạn + lý do có số + câu tự kiểm (JSON)
         → [code] validate_plan → lỗi thì AI sửa 1 lần → vẫn lỗi thì code dựng kế hoạch dự phòng
         → kế hoạch + dòng tóm tắt máy đọc được (eval/grade.py chấm dòng này)
```

| File | Nội dung |
|---|---|
| `codebase/agent.py` | Luồng chính, prompt 2 bước, định tuyến, trình bày |
| `codebase/tools.py` | `list_days` · `get_lesson_map` · `class_signals` · `search_segments` · `get_check_question` · `validate_plan` (code). Tất cả chỉ đọc |
| `codebase/ai.py` | Gọi model: Gemini (mặc định) · OpenAI · Claude · chế độ giả; tự thử lại khi bị giới hạn lượt (429) |
| `data/` | `lesson_structure.json` + `class_signals.json` (tổng hợp từ data thật, không có mã học viên) · `lesson_content.json` (nhóm viết) · [DATA_CARD](data/DATA_CARD.md) |
| `eval/` | `benchmark.csv` · `metric_spec.yaml` · `grade.py` (chấm bằng code) |
| `scripts/build_data.py` | Dựng `data/*.json` từ `data/preclass` |

## Phần nào thật, phần nào giả

| Thành phần | Thật / Giả | Ghi chú |
|---|---|---|
| Lời gọi AI ở 2 bước quyết định | **Thật** khi `.env` có key | Model: Gemini (`MODEL_NAME` trong `.env`) |
| Cấu trúc bài, mốc giây, tín hiệu lớp | **Thật** (tổng hợp) | Từ `data/preclass`, chỉ số cấp lớp |
| Tóm tắt đoạn, nhãn cốt lõi, câu tự kiểm | Nhóm viết | Bản nháp, đang đối chiếu với video (`da_kiem` trong `data/lesson_content.json`) |
| Kết nối trang pre-class thật | **Không có** | Bản chạy thử chạy riêng, không nối hệ thống thật |

## Dùng AI vào việc gì

Xem [docs/ai-usage.md](docs/ai-usage.md).
