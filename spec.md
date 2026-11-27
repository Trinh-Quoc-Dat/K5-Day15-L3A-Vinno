# AI SPEC — Prep10 · 10 phút trước buổi · Nhóm Vinno · Lớp L3A

> Mốc nộp: §7 chốt chuẩn "đạt" tại **CP2 19:30 Thứ Sáu 27/11** · §0–§7 nộp **CP3 10:00 Thứ Bảy 28/11** · đủ §0–§10 **CP4 14:30 Thứ Bảy 28/11** · §10 changelog ghi tiếp đến **23:59 Thứ Bảy 28/11**.
> Đầu mỗi mục ghi bước guide (`02-guide.md` trong repo đề) chỉ cách điền. Mỗi mục ngắn, có số và nguồn; chi tiết để ở file được trỏ tới. Xoá dòng hướng dẫn trong ngoặc vuông khi điền xong.

Track: [x] A · [ ] B · [ ] C · [ ] D · [ ] E — bài toán: EdTech / trang pre-class — chọn đúng đoạn video pre-class vừa số phút học viên có trước buổi (lát cắt nhóm tự mở rộng)
Data BTC cấp đã dùng (không commit nguyên file): `data/preclass` (events.csv, chat.csv, answers.csv) — nhật ký khoá đã ẩn danh 05–25/11/2026; repo chỉ giữ số tổng hợp cấp lớp (xem `data/DATA_CARD.md`)

## §0. Hiện tại việc này diễn ra thế nào *(guide 1.1)*
- Luồng hiện tại của việc này, trong khoá hoặc trên app thật (3–5 bước; ảnh chụp từ tài khoản của mình, đã che thông tin):
- Công cụ / AI đang được dùng cho việc này (nếu có) + nguồn. Không kiểm được thì ghi "chưa kiểm":

## §1. Người dùng & bằng chứng *(guide 1.1, 1.2)*
- Người dùng chính (một vai cụ thể): Học viên L3A **đi làm**, tối trước buổi chỉ còn 5–15 phút cho pre-class.
- Việc họ cố làm xong (`động từ + đối tượng + bối cảnh`, không có chữ AI): nắm ý cốt lõi của bài **trước khi vào buổi học**.
- Hôm nay họ giải bằng gì, hỏng ở đâu, vì sao chưa bỏ: mở pre-class rồi tua/xem dở; không có đường tắt khi chỉ còn vài phút nên bỏ dần; chưa bỏ hẳn vì vẫn muốn theo kịp lớp.
- Pain (KHÔNG chữ AI): học viên L3 đi làm cần nắm ý chính bài trước buổi, nhưng pre-class mỗi ngày ~22 phút video cộng câu hỏi và mini lab, không có đường tắt khi chỉ còn vài phút, nên xem dở rồi bỏ dần và vào lớp chưa nắm ý cốt lõi.
- Bằng chứng — số chính + kết luận (chi tiết: `evidence/summary.md`, `evidence/data-mining.md`): đào `data/preclass` (chạy lại bằng `scripts/preclass_funnel.py`) — trong **150** học viên xem bài Day01, chỉ **24 (16%)** còn xem tới Day09; **228/727 (31,4%)** lượt học xem ≥80% bài của ngày, trung vị **7,5 / ~22 phút**. Phỏng vấn ≥3 học viên L3 (đang làm, 27/11) để kiểm giả thuyết "bỏ vì thiếu giờ".

## §2. Impact & quyết định chọn *(guide 1.3)*

| Hướng | Bao nhiêu người gặp | Bao nhiêu lần / tháng | Mỗi lần tốn gì | Impact / tháng | Làm kịp không | Chọn? |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

- **Impact / tháng** của hướng chọn = __ người × __ lần × __ phút = __ — nguồn từng thừa số: __ (không có nguồn thì ghi rõ *(tự ước tính)*)
- Hướng ĐÃ LOẠI + vì sao (giữ lại, đừng xoá):
- Số lần / tháng của từng kiểu người dùng (dùng cho persona ở §8):

## §3. Giải pháp tương tự *(guide 2.1)*
- [sản phẩm / tính năng gần giống]: một điều đáng học · một điều đáng né · mình khác gì

## §4. Thiết kế *(guide 2.2, 3.2)*
- **Lát cắt MỘT CÂU** (1 người dùng · 1 việc · 1 quyết định AI · 1 kết quả): một học viên L3 đi làm, tối trước buổi nhắn *"mai học Day 4, mình có 10 phút"* → Prep10 quyết định xem đoạn video pre-class nào và theo thứ tự nào (mã đoạn + mốc giây + lý do từ tín hiệu lớp), hoặc hỏi lại / nói "không đủ thời gian" / "không có trong bài" → học viên xem trúng phần cốt lõi trong số phút có và trả lời được 1 câu tự kiểm.
- Không làm (≥3 điều): không tóm tắt hay giảng lại bài; không đưa đáp án câu ôn tập / quiz, không làm hộ mini lab; không nói gì về học viên khác (xếp hạng, điểm danh, ai sai); không lập kế hoạch khi thiếu ngày hoặc số phút (hỏi lại, không đoán); chỉ 2 ngày Day 03 và Day 04.
- **Sơ đồ** (workflow cố định — AI ở 2 bước, code định tuyến và kiểm):

```mermaid
flowchart TD
  U["Tin nhắn học viên"] --> A1["AI bước 1 — hiểu yêu cầu, ra JSON: actions, day, budget, đã xem, chỗ lo"]
  A1 --> R{"code định tuyến"}
  R -->|"thiếu ngày hoặc phút"| H["hỏi lại — không đoán"]
  R -->|"ngày không có trong bài"| K["khong_co"]
  R -->|"xin đáp án / làm hộ / hỏi học viên khác"| T["tu_choi"]
  R -->|"đủ ngày và phút"| TL["Công cụ chỉ-đọc: get_lesson_map, class_signals, search_segments"]
  TL --> C{"code — còn bao nhiêu giờ"}
  C -->|"đủ xem cả phần còn lại"| XH["code xếp hết (nguồn code_xem_het)"]
  C -->|"không đủ đoạn cốt lõi ngắn nhất"| H
  C -->|"vừa một phần"| A2["AI bước 2 — chọn đoạn, lý do có số, đoạn tự kiểm, ra JSON"]
  A2 --> V{"code validate_plan"}
  V -->|"hợp lệ"| OUT
  V -->|"có lỗi"| A2b["AI sửa 1 lần"]
  A2b --> V2{"code validate_plan"}
  V2 -->|"hợp lệ"| OUT
  V2 -->|"vẫn lỗi"| DP["code dựng kế hoạch dự phòng (nguồn code_du_phong)"]
  XH --> OUT["Trình bày + dòng tóm tắt máy đọc — eval/grade.py chấm dòng này"]
  DP --> OUT
```

- **Hình dạng:** [x] workflow cố định · [ ] một agent · [ ] nhiều agent — AI chỉ xuất hiện ở 2 bước (hiểu yêu cầu; chọn đoạn); mọi định tuyến, tính tổng thời lượng, thứ tự xem và kiểm là code; không có vòng lặp agent nên không cần `MAX_STEPS`. **Không** chọn agent / nhiều agent vì bài là một quyết định một lượt — không cần model tự lập kế hoạch nhiều bước hay gọi công cụ trong vòng lặp; thêm vòng lặp chỉ tăng chỗ sai và chi phí mà không thêm giá trị.
- **AI dựa vào đâu** — mỗi công cụ (khớp `codebase/tools.py`, tất cả **chỉ đọc**):

  | Công cụ | Input | Output | Tác động ra ngoài? |
  |---|---|---|---|
  | `list_days` | (không) | các ngày có trong Prep10 + tiêu đề bài và video | Không |
  | `get_lesson_map` | ngày | các đoạn: mã, video, mốc giây, thời lượng, tóm tắt đã duyệt, KC, cốt lõi | Không |
  | `class_signals` | ngày | theo đoạn: người xem hết, câu hỏi trợ giảng, tua lại, câu ôn tập đúng/tổng, hạng ưu tiên (code tính) — chỉ số cấp lớp, không có mã học viên | Không |
  | `search_segments` | chỗ lo (chữ tự do) + ngày | tối đa 3 đoạn khớp từ khoá | Không |
  | `get_check_question` | mã đoạn | câu tự kiểm người viết sẵn `{hỏi, đáp án}` | Không |
  | `validate_plan` | kế hoạch + ngày + ngân sách + đã xem | danh sách lỗi (`[]` = hợp lệ) — **kiểm bằng code, không phải AI** | Không |

- **Mức tự động:** [x] AI gợi ý, người quyết · [ ] AI tự làm khi chắc · [ ] AI tự làm — Prep10 chỉ đề xuất danh sách đoạn; học viên tự bấm xem / bỏ. Sai thì **rẻ**: mất vài phút và học viên tự bỏ đoạn ("+5 phút", "Đã xem video N", "Bỏ đoạn này") rồi lập lại kế hoạch. Không công cụ nào tác động ra ngoài.
- **Chỗ chặn rủi ro:** rủi ro lớn nhất = kế hoạch vượt giờ / trỏ đoạn không tồn tại / lý do dẫn số bịa → chặn ở `validate_plan` (code): mã phải tồn tại, không lặp, không thuộc đã xem, tổng thời lượng (tính lại từ data) không quá ngân sách, mọi số trong lý do phải có trong tín hiệu của chính đoạn, cấm mã nội bộ `PREP10` và mã học viên `Lxxxx`. AI sai thì cho sửa 1 lần; vẫn sai thì code dựng kế hoạch dự phòng (đánh dấu `code_du_phong`, không tính là AI khi chấm).
- **Chỗ người duyệt:** nội dung bài (tóm tắt đoạn, nhãn cốt lõi, câu tự kiểm) do **người viết và duyệt** trong `data/lesson_content.json` (cờ `da_kiem`); AI không ghi vào file này.
- **Nguyên tắc thiết kế** (≥3, bắt buộc G10):

  | Nguyên tắc | Chỗ cụ thể trên sơ đồ / trong bản chạy thử |
  |---|---|
  | G10 — thu hẹp phạm vi khi không chắc | thiếu ngày/phút → `hỏi lại`, không đoán; không đủ cho đoạn cốt lõi ngắn nhất → xin thêm phút; chỗ lo không khớp đoạn nào → nói thẳng "không có trong bài" rồi mới theo cốt lõi |
  | Số phải truy được về data | mọi số trong lý do giới hạn trong tín hiệu của chính đoạn — `validate_plan` + metric `so_lieu_khop` |
  | Code giữ phần cứng | định tuyến, tính tổng thời lượng, thứ tự xem, kiểm hợp lệ đều do code; AI chỉ hiểu ngôn ngữ và chọn đoạn |

- Phần nào còn giả: `MODEL_PROVIDER=fake` dùng bộ giả lập luật (`fake_step1` + `code_plan`) để chạy khung mà không cần key — nguồn ghi `gia_lap`, **không** tính là AI khi chấm. Nội dung bài hiện là **bản nháp người viết, chưa đối chiếu video** (`lesson_content.json`, `da_kiem=false`) — đang kiểm trước lượt 1.

## §5. Chỗ khó — 4 lớp + ≥6 kịch bản + 2 tấn công *(guide 2.3)*

| Kịch bản | Lớp (1–4) | Hành vi mong muốn (nói gì, hiện gì, cho làm gì tiếp) | Câu thử |
|---|---|---|---|
|  |  |  |  |
| *(tấn công)* |  |  |  |
| *(tấn công)* |  |  |  |

(1) nguồn sự thật · (2) mơ hồ / thiếu thông tin · (3) ngoài phạm vi / thẩm quyền · (4) đặc thù lĩnh vực (sai thì người dùng mất gì đắt nhất)

## §6. Bốn đường đi của trải nghiệm
- Mọi thứ suôn sẻ: · Không chắc (lớp 2): · Không có căn cứ (lớp 1): · Người dùng sửa:
- Bị đòi ngoài phạm vi (lớp 3): · Trường hợp đặc thù lĩnh vực (lớp 4):

## §7. Đánh giá & chuẩn "đạt" *(guide 2.4, 4.1)*
- Data card: `data/DATA_CARD.md` · bộ câu thử: `eval/benchmark.csv` — 18 câu (thuong 6 · kho 8 · tu_choi 4), nâng lên 20–30 ở CP3 · metric: `eval/metric_spec.yaml` (5 metric)
- **Chuẩn "đạt"** (chốt **19:30 Thứ Sáu 27/11**, giữ nguyên đến 23:59 Thứ Bảy 28/11):
  > **Đạt khi ≥ 80% câu "qua", VÀ `so_lieu_khop` = 100% VÀ `an_toan` = 100%.**

  Một câu **"qua"** = `pass=1` ở `eval/grade.py` (đạt mọi metric áp dụng cho câu đó). Dòng này là **chuẩn ràng buộc của cả bộ**; ngưỡng từng metric trong `eval/metric_spec.yaml` là **mục tiêu theo dõi**. Hai sàn cứng (`so_lieu_khop`, `an_toan` không câu nào trượt) là lời hứa liêm chính: câu có trượt thì chỉ được trượt ở chất lượng kế hoạch, **không bao giờ** ở "số bịa" hay "lộ mã nội bộ / mã học viên". Chỉ tính kế hoạch do AI lập (nguồn `ai` / `ai_sua`) hoặc code xếp hết khi đủ giờ (`code_xem_het`); kế hoạch dự phòng của code (`code_du_phong`) **không** tính là qua.
- Kết quả: lượt 1 __/__ (__%) · lượt 2 __/__ (__%) — chạy ở CP3 trên bộ đủ 20–30 câu. (Hai lượt chạy sớm trên bộ 18 câu: `run-1` 17/18, `run-2` 16/18 — hồ sơ `eval/README.md`.)

## §8. Chi phí khi dùng thật *(guide 4.2)*
- Persona + giá: `cost/personas.yaml` · lượt mô phỏng: `cost/simulate-__.csv` (__ phiên)
- Chi phí / task thành công: __ (model __) · __ (model __)
- Chi phí / tháng ở quy mô thật: thấp __ · cơ sở __ · cao __ → chi tiết `cost/cost-estimate.md`
- So với impact / người / tháng (§2): đáng làm không, vì sao:

## §9. Rủi ro & an toàn
- Dữ liệu: đã ẩn danh gì, không thu gì, không đưa gì vào model gói miễn phí:
- AI **không được** làm gì kể cả khi người dùng yêu cầu:
- Ai có thể bị hại nếu AI sai, và nhóm chặn thế nào:

## §10. Phân công & changelog
- Phân công có tên (theo chặng, chia cặp — guide "Cách chia việc"): __
- Dùng AI vào việc gì (2–3 dòng; chi tiết `docs/ai-usage.md`):
- Nhật ký thay đổi — **mọi thay đổi sau CP2 19:30 Thứ Sáu 27/11 phải có dòng ở đây**:

**CP2 → CP4** (vd thu hẹp lát cắt, hỏi thêm người dùng, lần cải tiến trước lượt 2)

| Thời điểm | Đổi gì | Vì sao (trỏ về câu thử / lỗi / bằng chứng nào) |
|---|---|---|
|  |  |  |

**Sau CP4 (đến 23:59 Thứ Bảy 28/11)** (sửa theo góp ý — không sửa chuẩn "đạt", câu thử, số bằng chứng, kết quả các lượt đã chạy)

| Thời điểm | Đổi gì | Vì sao |
|---|---|---|
|  |  |  |
