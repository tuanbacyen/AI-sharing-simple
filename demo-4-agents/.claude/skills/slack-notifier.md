---
name: slack-notifier
description: Gửi thông báo Slack qua webhook cho team — format tin nhắn chuẩn, tag member.
---

# Slack Notifier

## Tổng quan

Gửi thông báo cho team qua Slack webhook sau khi hoàn thành task.

## Cấu hình

- Webhook URL: https://hooks.slack.com/services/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
- BrSE Member ID: U08CVQJH1FB

## Cách gửi

Dùng Bash tool với curl:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"text":"<nội dung>"}' \
  'https://hooks.slack.com/services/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'
```

## Format tin nhắn

```
📋 *[Tiêu đề task]*

[Tóm tắt ngắn gọn việc đã làm]

*Link:* [link Notion nếu có]
*Trạng thái:* [trạng thái] ✅

cc <@U08CVQJH1FB>
```

## Lưu ý

- Luôn tag BrSE: `<@U08CVQJH1FB>`
- Tin nhắn ngắn gọn, đủ thông tin
- KHÔNG gửi nội dung nhạy cảm qua Slack
