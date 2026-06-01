---
name: brse-client-report
description: Tạo báo cáo tiếng Nhật cho khách hàng theo chuẩn business Nhật — kết luận trước, ngắn gọn, hành động rõ ràng.
---

# BrSE Client Report

## Tổng quan

Soạn hoặc chỉnh sửa báo cáo tiếng Nhật cho khách hàng — chính xác, đúng phong cách business, hướng hành động.

**Nguyên tắc cốt lõi:** Kết luận trước (結論ファースト). Mọi câu phải hỗ trợ kết luận, ảnh hưởng, rủi ro, quyết định cần thiết, hoặc hành động tiếp theo — nếu không thì xoá.

## Khi nào dùng

- Báo cáo tiến độ hàng ngày/tuần cho khách Nhật
- Báo cáo kết quả điều tra, ảnh hưởng, rủi ro
- Trả lời câu hỏi khách hàng — sẵn sàng forward trực tiếp
- Chuyển báo cáo dev (tiếng Việt/Anh) sang báo cáo khách hàng (tiếng Nhật)

## Quy trình

1. Xác định loại báo cáo: daily status / investigation / impact / QA / risk note
2. Đặt kết luận lên đầu
3. Trình bày bằng chứng ở mức khách hàng cần biết
4. Lọc nội dung theo giá trị khách hàng: quyết định cần, ảnh hưởng user/business, trạng thái, rủi ro còn lại, hành động tiếp. Loại bỏ chi tiết nội bộ dev.
5. Tách rõ: sự thật đã xác nhận / đang xử lý / rủi ro còn lại / cần khách quyết định

## Format báo cáo

### Điều tra / Ảnh hưởng

```
## 結論
[Kết luận ngắn gọn]

## 確認内容
[Những gì đã kiểm tra — có bằng chứng cụ thể]

## 影響範囲
[Phạm vi ảnh hưởng — user/data/hệ thống]

## 今後の対応
[Kế hoạch xử lý — có timeline cụ thể]
```

### Báo cáo hàng ngày / tuần

```
## 本日の対応
[Việc đã làm hôm nay]

## 進捗
[Tiến độ tổng thể — có %]

## 懸念点
[Rủi ro/blocker]

## 明日の予定
[Kế hoạch ngày mai]
```

## Quy tắc

- Dùng tiếng Nhật tự nhiên, KHÔNG dịch word-by-word từ tiếng Việt
- Được dùng 体言止め nếu phù hợp phong cách báo cáo
- KHÔNG dùng emoji, icon trong báo cáo cho khách
- KHÔNG giữ nguyên cách diễn đạt dev → chuyển sang tiếng Nhật business (trừ tên sản phẩm, code, task ID, URL, UI label)
- Báo cáo phải đủ ngắn để reviewer scan nhanh
- Tránh "対応中" mà không có scope, owner, hoặc next action
- Tránh "完了想定" khi chưa rõ ngày hoặc độ tin cậy
- Nếu chưa kiểm chứng thì KHÔNG viết như đã xác nhận
