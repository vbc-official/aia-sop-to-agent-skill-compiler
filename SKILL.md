---
name: aia-sop-to-agent-skill-compiler
description: >-
  Kích hoạt khi: Doanh nghiệp đã có hàng chục tài liệu SOP viết trong Word/Notion/PDF nhưng khi đưa thẳng cho AI Agent đọc thì AI hay bỏ sót bước, làm sai thứ tự hoặc tự suy diễn. Biên dịch các tài liệu quy trình vận hành chuẩn (SOP) dạng văn bản dài dòng dành cho con người thành AI Agent Skill có cấu trúc rõ ràng: điều kiện kích hoạt, đầu vào bắt buộc, các bước thực thi tuần tự, quy tắc kiểm soát và checklist nghiệm thu. Đầu ra: Bảng kiểm toán lỗ hổng SOP gốc (danh sách các điểm mơ hồ đã được định lượng hóa).
---

# Chuyển đổi tài liệu SOP vận hành truyền thống thành AI Agent Skill chuẩn

> **Nhóm chuyên môn:** AI Agent, Tự động hóa & BI Dữ liệu | **Repository:** `vbc-official/aia-sop-to-agent-skill-compiler`

## 1. Khi nào kích hoạt
- Doanh nghiệp đã có hàng chục tài liệu SOP viết trong Word/Notion/PDF nhưng khi đưa thẳng cho AI Agent đọc thì AI hay bỏ sót bước, làm sai thứ tự hoặc tự suy diễn.
- Đội ngũ AI/Automation muốn chuẩn hóa tri thức nghiệp vụ từ các chuyên gia (HR, Kế toán, Pháp chế, CSKH) thành thư viện Skill tái sử dụng được.
- Cần kiểm tra lại các SOP cũ xem có chỗ nào mơ hồ ('xử lý linh hoạt', 'tùy trường hợp') trước khi giao cho AI thực thi tự động.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Nguyên tắc thiết kế Agent Skill chuẩn (Progressive Disclosure & Deterministic Guardrails): tách bạch điều kiện kích hoạt, đầu vào, quy trình từng bước và tiêu chí nghiệm thu.
- Phương pháp phân tích lỗ hổng quy trình (SOP Ambiguity Audit): phát hiện các chỉ dẫn cảm tính không thể máy hóa nếu thiếu ngưỡng định lượng.
- Chuẩn hóa cấu trúc `SKILL.md` (YAML frontmatter + Markdown sections) tương thích với các nền tảng AI Agent hiện đại.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Tài liệu SOP gốc** | File DOCX, PDF, Notion hoặc bản ghi hướng dẫn công việc thực tế từ trưởng bộ phận. |
| **Phạm vi tự động hóa (Autonomy Level)** | AI chỉ tư vấn/soạn thảo (Copilot) hay được phép gọi tool/API thực thi trực tiếp (Autonomous Agent). |
| **Công cụ & Quyền hạn sẵn có** | Danh sách API/MCP/Tool mà Agent được phép dùng khi chạy Skill này. |
| **Các trường hợp ngoại lệ thực tế** | Những tình huống hay gặp ngoài quy trình chuẩn và cách chuyên gia thường xử lý. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Kiểm toán SOP gốc và bóc tách lỗ hổng mơ hồ
  - Đọc toàn bộ SOP gốc và đánh dấu mọi cụm từ mơ hồ không có ngưỡng đo (ví dụ: 'nếu đơn lớn', 'kiểm tra kỹ', 'báo sếp khi cần').
  - Phỏng vấn nhanh hoặc liệt kê câu hỏi làm rõ để chuyển đổi thành quy tắc định lượng (ví dụ: 'đơn lớn' -> 'giá trị >= 50 triệu VND').

### Bước 2: Xác định ranh giới Trigger, Inputs và Guardrails
  - Viết phần Trigger (`whenToUse`) rõ ràng gồm các tình huống nên kích hoạt và tình huống KHÔNG nên kích hoạt để tránh Agent gọi nhầm skill.
  - Liệt kê đầy đủ `inputsRequired` kèm hành động bắt buộc: nếu thiếu đầu vào quan trọng thì Agent phải hỏi lại người dùng chứ không tự bịa.

### Bước 3: Biên dịch các bước thực hiện thành chuỗi hành động xác định
  - Chuyển văn xuôi thành các bước tuần tự (Step 1..N), mỗi bước nêu rõ động từ hành động, công cụ sử dụng và điều kiện rẽ nhánh If/Else.
  - Đánh dấu rõ các điểm kiểm duyệt của con người (Human Approval Gate) trước các hành động không thể hoàn tác (gửi email hàng loạt, xóa dữ liệu, chuyển tiền).

### Bước 4: Đóng gói Công thức, Lỗi thường gặp và Checklist nghiệm thu
  - Tách riêng các công thức tính toán, ngưỡng phê duyệt và quy định pháp lý/nội bộ thành mục Rules bất biến.
  - Chuyển hóa kinh nghiệm xương máu của nhân sự cũ thành mục Common Pitfalls và tạo Checklist đầu ra để Agent tự kiểm tra trước khi trả kết quả.

### Bước 5: Chạy thử nghiệm (Dry-run) với 3 kịch bản thực tế
  - Nạp file Skill vừa biên dịch vào Agent và chạy thử 3 tình huống: 1 ca chuẩn, 1 ca thiếu dữ liệu đầu vào, 1 ca ngoại lệ rủi ro cao.
  - Tinh chỉnh lại câu chữ ở những bước Agent hiểu sai hoặc bỏ sót cho đến khi kết quả ổn định.

## 5. Công thức & Quy tắc kiểm soát
- Quy tắc không mơ hồ (Zero-Ambiguity Rule): Mọi điều kiện rẽ nhánh trong Agent Skill phải có ngưỡng số học, danh sách giá trị cụ thể hoặc câu hỏi xác nhận.
- Nguyên tắc Fail-Safe: Mọi bước có tác động bên ngoài (External Side Effect) phải đứng sau bước kiểm tra điều kiện và/hoặc xác nhận của con người.
- Kích thước chuẩn: Giữ mỗi Skill tập trung vào 1 quy trình đơn nhất (Single Responsibility), không nhồi nhét nhiều phòng ban vào 1 file.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Copy nguyên văn tài liệu SOP dài 20 trang vào System Prompt khiến AI bị quá tải ngữ cảnh và quên mất các bước ở giữa.
- [!] Quên quy định hành vi khi thiếu thông tin đầu vào khiến AI tự chế số liệu để điền cho đủ mẫu.
- [!] Không tách riêng điều kiện không kích hoạt dẫn đến Agent áp dụng nhầm quy trình.

### Checklist đầu ra bắt buộc
- [ ] Bảng kiểm toán lỗ hổng SOP gốc (danh sách các điểm mơ hồ đã được định lượng hóa).
- [ ] File AI Agent Skill hoàn chỉnh (YAML frontmatter + các mục chuẩn hóa).
- [ ] Sơ đồ các điểm Human Approval Gate và danh sách Tool được phép gọi.
- [ ] Kết quả chạy thử 3 kịch bản (Chuẩn - Thiếu input - Ngoại lệ).
