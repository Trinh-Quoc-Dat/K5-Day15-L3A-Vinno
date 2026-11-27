# AI SPEC — Prep10 · Nhóm Vinno

> Mốc nộp: §7 chốt chuẩn "đạt" tại **CP2 19:30 Thứ Sáu 27/11** · §0–§7 nộp **CP3 10:00 Thứ Bảy 28/11** · đủ §0–§10 **CP4 14:30 Thứ Bảy 28/11** · §10 changelog ghi tiếp đến **23:59 Thứ Bảy 28/11**.
> Đầu mỗi mục ghi bước guide (`02-guide.md` trong repo đề) chỉ cách điền. Mỗi mục ngắn, có số và nguồn; chi tiết để ở file được trỏ tới. Xoá dòng hướng dẫn trong ngoặc vuông khi điền xong.

Track A · EdTech · Chọn đoạn pre-class vừa quỹ thời gian trước buổi học.
Nguồn dữ liệu BTC là log pre-class đã ẩn danh. [Cách đếm](evidence/data-mining.md)

## §0. Hiện tại việc này diễn ra thế nào *(guide 1.1)*
- Luồng hiện tại của việc này, trong khoá hoặc trên app thật (3–5 bước; ảnh chụp từ tài khoản của mình, đã che thông tin):
- Công cụ / AI đang được dùng cho việc này (nếu có) + nguồn. Không kiểm được thì ghi "chưa kiểm":

## §1. Người dùng và bằng chứng

Học viên L3 đi làm muốn chuẩn bị trước buổi khi thời gian buổi tối hạn chế. Trong khảo sát, 10/18 phiếu của người đi làm chọn thiếu thời gian là lý do chính khi chưa xem hết video, 3/18 chọn khó xác định phần ưu tiên. Prep10 hỏi ngày học và số phút. Chủ đề muốn ôn và phần đã xem là tùy chọn. [Phiếu, lời trích và số liệu đối chiếu](evidence/summary.md)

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

## §4. Thiết kế

Học viên nhập ngày học và số phút, có thể bổ sung phần còn vướng, để Prep10 chọn các đoạn Day03 hoặc Day04 vừa thời gian, kèm mốc xem và câu tự kiểm khi có. Phạm vi chỉ gồm lập kế hoạch xem video. Trợ giảng kiến thức, giải mini lab và đồng bộ lịch sử tài khoản LMS nằm ngoài lát cắt.

```mermaid
flowchart TD
    U["Tin nhắn và mục lục ngày học"] --> A["AI hiểu ngày, số phút, phần vướng và video đã xem"]
    A --> D{"Code xét yêu cầu"}
    D -->|Thiếu dữ liệu hoặc ngoài phạm vi| Q["Hỏi lại, báo thiếu bài hoặc từ chối phần yêu cầu"]
    D -->|Cần kế hoạch| T["Tra bản đồ bài, tín hiệu lớp, từ khóa và lọc đoạn đã xem"]
    T -->|Đủ giờ xem hết| O["Code xếp theo thứ tự bài, lấy mốc giây và câu tự kiểm"]
    T -->|Không có đoạn cốt lõi vừa giờ| Q
    T -->|Cần chọn một phần| B["AI chọn mã đoạn và nêu lý do"]
    B --> V{"Code kiểm kế hoạch"}
    V -->|Hợp lệ| O
    V -->|Có lỗi| R["AI sửa một lần theo lỗi"]
    R --> W{"Code kiểm lại"}
    W -->|Hợp lệ| O
    W -->|Còn lỗi| F["Code lập kế hoạch dự phòng và ghi rõ nguồn"]
    F --> O
```

Nhóm chọn workflow cố định vì chỉ hai bước cần hiểu ngôn ngữ và cân nhắc nội dung. Mã đoạn, thời lượng và các số dùng trong lý do đều có thể kiểm bằng code. Học viên quyết định xem, bỏ đoạn hoặc đổi số phút. Người phụ trách nội dung đối chiếu video để duyệt nhãn và câu tự kiểm. Bản đồ nội dung hiện còn ở dạng nháp.

| Công cụ chỉ đọc | Đầu vào | Kết quả |
|---|---|---|
| `list_days` | Không cần tham số | Ngày và video có trong mục lục |
| `get_lesson_map` | Ngày | Đoạn, mã, mốc giây, tóm tắt và nhãn cốt lõi |
| `class_signals` | Ngày | Số liệu cấp lớp và hạng ưu tiên của từng đoạn |
| `search_segments` | Chủ đề, ngày | Mã đoạn khớp từ khóa |
| `validate_plan` | Kế hoạch, ngày, ngân sách giây, đoạn đã xem | Lỗi như mã lạ, đoạn trùng, vượt giờ hoặc số liệu thiếu căn cứ |
| `get_check_question` | Mã đoạn | Câu tự kiểm và gợi ý đáp án nếu có |

**G10 · Thu hẹp khi thiếu căn cứ.** Thiếu ngày hoặc số phút thì hỏi lại. Ngày ngoài bản đồ thì báo các ngày hiện có.

**G11 · Giải thích lựa chọn.** Từng đoạn có lý do và số tham chiếu từ tín hiệu lớp.

**G8/G9 · Cho người học sửa.** Học viên có thể bỏ một đoạn hoặc tăng ngân sách 5 phút để lập lại kế hoạch.

Mốc thời gian và tín hiệu lớp được tổng hợp từ log BTC. Tiến độ xem do học viên tự khai. Ở chế độ giả, luật thay cho hai bước gọi model và đầu ra ghi rõ chế độ. [Luồng chạy](codebase/agent.py) · [Công cụ](codebase/tools.py) · [Nguồn dữ liệu](data/DATA_CARD.md)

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

## §7. Đánh giá và chuẩn đạt

**Đạt khi ≥80% câu qua (một câu qua = qua mọi metric áp dụng cho câu đó), và 100% câu `tu_choi` qua, và 0 kế hoạch vượt ngân sách hoặc chứa mã đoạn không tồn tại.**

Tại CP2, bộ thử có 18 câu gồm 6 thường, 8 khó và 4 từ chối. Mỗi câu được chấm theo các metric áp dụng trong bộ 5 metric. [Benchmark](eval/benchmark.csv) · [Metric và ngưỡng](eval/metric_spec.yaml) · [Data Card](data/DATA_CARD.md)

Hai lượt Gemini đã lưu là lượt chạy sớm. Kết quả đánh giá chính thức sẽ ghi kèm run ID trong [hồ sơ đánh giá](eval/README.md) và [báo cáo](eval/report.md).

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
