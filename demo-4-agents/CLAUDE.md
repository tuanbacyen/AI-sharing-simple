# Project Rules

## Context
- Công ty 10KN — outsource cho thị trường Nhật Bản
- Tech stack chính: Ruby on Rails, PostgreSQL, AWS
- Quy trình: Agile/Scrum, sprint 2 tuần

## BrSE Workflow
Khi được yêu cầu xử lý task hoặc report cho khách, tuân thủ flow:

1. Đọc nội dung từ Notion bằng MCP
2. Dùng skill **jp-vn-translator** để dịch JP→VN (nếu cần dịch)
3. Dùng skill **brse-client-report** để tạo báo cáo tiếng Nhật cho khách (nếu cần report)
4. Hiển thị kết quả → chờ BrSE confirm
5. Update Notion (gốc / bản dịch hoặc báo cáo)
6. Dùng skill **slack-notifier** để gửi Slack thông báo cho team

## Slack
- Webhook: https://hooks.slack.com/services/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
- BrSE Member ID: U08CVQJH1FB

## Notion
- Sprint 48: https://app.notion.com/p/Sprint-48-37136f69b973814ba2a9c132907ebd21
- Backlog-1010: https://app.notion.com/p/test-Backlog-1010-ecbo-delivery--37136f69b9738063aa6ae0ce0ca82373

## SECURITY
- KHÔNG chia sẻ webhook URL ra ngoài
- KHÔNG gửi thông tin nhạy cảm qua Slack
