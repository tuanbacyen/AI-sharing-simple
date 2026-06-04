# PRESENTER GUIDE — AI & Năng Suất Làm Việc

> Mở slide: `open ai-sharing/index.html` trên browser
> Điều hướng: phím mũi tên ← →

---

## CHUẨN BỊ

```bash
claude --version
cd ai-sharing/demo-5-hooks && npm install && cd ../..
# Test Notion MCP: claude → "list pages trên Notion"
```

---

## GHI CHÚ SLIDE

### Slide 5: Rule-based AI là gì?

**Rule-based AI** = hệ thống AI chạy theo luật **"Nếu... thì..."** do con người viết sẵn.

Ví dụ:
- Nếu nhiệt độ > 38°C → Cảnh báo "Sốt"
- Nếu email chứa "viagra" → Spam
- Nếu khách nợ > 90 ngày → Chặn đơn hàng

**Ưu:** Chính xác 100% trong phạm vi cài đặt, dễ hiểu, dễ debug.
**Nhược:** Kém linh hoạt, gặp tình huống mới → không biết làm gì, càng nhiều rule càng khó bảo trì.

| | Rule-based AI | LLM (ChatGPT, Claude...) |
|---|---|---|
| Cách hoạt động | Luật cứng do người viết | Học từ dữ liệu, suy luận |
| Linh hoạt | Thấp | Cao |
| Tình huống mới | Không xử lý được | Có thể suy luận |
| Ví dụ | Chatbot ngân hàng cũ, bộ lọc spam đời đầu | Claude, ChatGPT |

> Tóm lại: Rule-based AI giống **cuốn sổ tay hướng dẫn cứng** — đúng nếu tình huống nằm trong sách, vô dụng nếu ngoài sách. LLM thì biết "ứng biến".

---

## PROMPTS CHO TỪNG DEMO

### Demo 2A: Comtor Translator

```bash
cd demo-2a-comtor && claude
```

```
Sử dụng skill comtor-translator và Notion MCP, đọc nội dung task "Backlog-1010" https://app.notion.com/p/test-Backlog-1010-ecbo-delivery--37136f69b9738063aa6ae0ce0ca82373 trên Notion, dịch từng phần JP→VN và update lại format "tiếng Nhật gốc / bản dịch tiếng Việt"
```

### Demo 2B: HR Recruiter

```bash
cd demo-2b-hr && claude
```

```
Đánh giá ứng viên từ file Pham-Anh-Tuan.pdf cho vị trí Backend Developer Ruby on Rails
```

### Demo 3: MCP Notion

```bash
claude
```

```
Sử dụng notion mcp đọc giúp mình các task trong page này chỉ cần title thôi: https://app.notion.com/p/Sprint-48-37136f69b973814ba2a9c132907ebd21 cho mình list các task cần thiết làm trước 5 task và tổng quan sprint nhé
```

### Demo 4: Agent BrSE

```bash
cd demo-4-agents && claude
```

```
Sử dụng agent brse-task-handler đọc list task https://app.notion.com/p/Sprint-48-37136f69b973814ba2a9c132907ebd21 trên Notion, và báo cáo cho client qua slack những task chúng ta đang làm, những task có độ ưu tiên cao
```

### Demo 5: Hooks

```bash
cd demo-5-hooks && claude
```

```
Thêm 1 section "Team Members" vào index.html với danh sách 3 người
```

### Bonus: Superpowers

```bash
cd demo-bonus-superpowers && claude
```

```
Tìm hiểu về công ty 10KN trên internet trước. Xây dựng 1 trang web trắc nghiệm kiểu Kahoot cho team IC công ty 10KN. Nội dung câu hỏi lấy từ file: policy-10kn.md. Yêu cầu: giao diện vui, animation, màu 10KN, timer đếm ngược mỗi câu, giải thích đáp án đúng/sai, responsive, 1 file HTML duy nhất. Tôi đồng ý mọi đề xuất tốt, hãy tiến hành không cần hỏi lại.
```

---

## NOTION PAGES

| Page         | URL                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------ |
| Backlog-1010 | https://app.notion.com/p/test-Backlog-1010-ecbo-delivery--37136f69b9738063aa6ae0ce0ca82373 |
| Sprint 48    | https://app.notion.com/p/Sprint-48-37136f69b973814ba2a9c132907ebd21                        |
