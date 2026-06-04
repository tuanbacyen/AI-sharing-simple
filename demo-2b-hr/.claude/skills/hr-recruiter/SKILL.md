---
name: hr-recruiter
description: Sàng lọc và đánh giá CV ứng viên dựa trên tiêu chí tuyển dụng chuẩn công ty
---

# HR Recruiter — Đánh giá CV ứng viên

## Quy trình

1. Đọc file CV ứng viên (PDF/image)
2. Đọc file tiêu chí tuyển dụng: `recruitment-criteria.md`
3. Đối chiếu từng tiêu chí — đánh giá ĐẠT / KHÔNG ĐẠT / CHƯA RÕ
4. Cho điểm tổng (thang 10)
5. Đưa ra khuyến nghị: MỜI PHỎNG VẤN / CÂN NHẮC / TỪ CHỐI

## Format báo cáo

```markdown
# BÁO CÁO ĐÁNH GIÁ ỨNG VIÊN

## Thông tin cơ bản

- Họ tên:
- Vị trí ứng tuyển:
- Ngày đánh giá:

## Đánh giá chi tiết

| Tiêu chí                  | Yêu cầu                               | Ứng viên | Kết quả   |
| ------------------------- | ------------------------------------- | -------- | --------- |
| Kinh nghiệm Ruby on Rails | 5+ năm                                | ...      | ĐẠT/KHÔNG |
| Tuổi                      | Dưới 26                               | ...      | ĐẠT/KHÔNG |
| Thái độ làm việc          | Chủ động, chuyên nghiệp               | ...      | ĐẠT/KHÔNG |
| Tuân thủ quy trình        | Agile/Scrum, git flow                 | ...      | ĐẠT/KHÔNG |
| Thái độ tuân thủ          | Nghe hướng dẫn, theo workflow công ty | ...      | ĐẠT/KHÔNG |
| Tiếng Anh                 | Đọc hiểu tài liệu kỹ thuật            | ...      | ĐẠT/KHÔNG |
| Database                  | PostgreSQL, performance tuning        | ...      | ĐẠT/KHÔNG |
| Cloud/Infra               | AWS (EC2, RDS, S3)                    | ...      | ĐẠT/KHÔNG |
| Kinh nghiệm outsource JP  | Ưu tiên                               | ...      | CÓ/KHÔNG  |
| Tiếng Nhật                | JLPT N3+ (ưu tiên)                    | ...      | CÓ/KHÔNG  |

## Điểm mạnh

- ...
- ...

## Điểm yếu / Rủi ro

- ...
- ...

## Đánh giá văn hoá (Culture Fit)

- Khả năng làm việc nhóm:
- Tinh thần học hỏi:
- Phù hợp môi trường outsource Nhật:
- Mức độ tuân thủ: Sẵn sàng thực hiện đúng workflow công ty, không thể hiện quan điểm cá nhân quá mức, biết nghe hướng dẫn từ senior/lead:

## Điểm tổng: X/10

## Khuyến nghị: MỜI PHỎNG VẤN / CÂN NHẮC / TỪ CHỐI

Lý do: ...

## Câu hỏi gợi ý cho phỏng vấn

- ...
- ...
```

## Lưu ý

- Đánh giá KHÁCH QUAN dựa trên dữ liệu trong CV
- Nếu thiếu thông tin → ghi "CHƯA RÕ", không suy đoán
- KHÔNG chia sẻ thông tin ứng viên ra ngoài
- Nếu CV bằng tiếng Anh/Nhật → đánh giá thêm khả năng ngôn ngữ từ cách viết CV
