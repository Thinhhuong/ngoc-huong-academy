---
name: cham-soc-hoc-vien
description: >-
  Chăm sóc học viên trong suốt khóa học (lớp luyện giọng hoặc lớp kỹ năng khác): tin nhắn chào mừng, nhắc lịch, thông báo đổi lịch, giao và nhắc bài tập về nhà, nhận xét bài nộp, tổng kết tuần, cập nhật file "Theo dõi bài tập" (tab Tổng hợp / Theo dõi nộp bài / Check-in hằng ngày), sắp xếp video bài nộp vào folder Drive từng học viên, chuẩn bị buổi cuối và xin cảm nhận. Dùng skill này khi người dùng nói "cập nhật sheet theo dõi bài tập", "ai đã nộp bài", "lưu video vào folder từng người", "nhắc cả lớp", "soạn tin nhắn nhóm lớp", "nhận xét bài tập của X", "tổng kết tuần" — kể cả khi không nói "chăm sóc học viên".
---

# Chăm sóc học viên

Mục tiêu: học viên luôn biết rõ lịch học, hạn nộp, được nhận xét kịp thời và cảm thấy được quan tâm; người dùng (giảng viên) nắm được ngay ai đã nộp, ai còn thiếu. Đọc `references/ho-so-thuong-hieu.md` (hệ thống Drive, file theo dõi, kênh Zalo). Mẫu tin nhắn ở `references/mau-tin-nhan.md`.

## Giới hạn cần biết trước (nói rõ với người dùng, đừng hứa làm)
- **Không truy cập được Zalo** (không có connector, mạng chặn, Zalo cần đăng nhập QR trên thiết bị của người dùng). Khi người dùng yêu cầu "tải video trong nhóm Zalo": giải thích ngắn gọn 1 lần, rồi đưa 2 cách: (1) họ tải video từ Zalo PC (Kho lưu trữ → Video → tải về) và kéo vào Drive, mỗi người một folder con; (2) bật Remote Control trên máy tính có Zalo và chia sẻ thư mục `Zalo Received Files`. Làm ngay phần việc có thể làm được (ví dụ cập nhật sheet theo dữ liệu Drive) thay vì dừng lại.
- File do người dùng tự tải lên Drive thì connector **không đổi tên/di chuyển được** (`canEdit:false`) — chỉ báo lại danh sách file cần họ tự xử lý.
- File `.xlsx` trên Drive **không ghi đè được nội dung** qua connector → tải bản cập nhật lên làm file mới cạnh file gốc (tên thêm `(cap nhat dd-mm)`), báo người dùng; gợi ý chuyển thành Google Sheet để lần sau sửa trực tiếp bằng Google Sheets MCP.

## 1. Cấu trúc Drive của một lớp

```
01. Giọng nói tự tin 01/
├── Lớp offline/
│   ├── Theo doi bai tap - Lop Giong noi tu tin.xlsx
│   ├── 01. Chị Quân/
│   │   ├── B1 - Nhận diện giọng nói - Luyện hơi/   ← video bài buổi 1
│   │   ├── Buổi 2. Tròn vành - Ngữ điệu/          ← video bài buổi 2
│   │   └── <Tên>_Lộ trình cải thiện giọng nói.pdf
│   └── 02. Việt Hùng/ …
└── Lớp online/ (cấu trúc tương tự + file theo dõi riêng)
```
Đặt tên video: `B<buổi> - <tên bài đọc>.mp4` (ví dụ `B1 - Tiếng gọi về ăn cơm.mp4`). Khi phân loại video, chỉ xếp vào người khi **chắc chắn** (tên file, folder con theo tên người gửi, người dùng xác nhận). File tên số (`1796…mp4`, `IMG_6517.MOV`) → liệt kê cho người dùng xác nhận, không đoán.

## 2. Cập nhật file theo dõi bài tập

Cấu trúc file (5 tab) — chỉ nhập dữ liệu ở ô cho phép, các tab khác tự tính:
- `Cài đặt`: lịch học (cột D ngày giờ học → hạn tự tính = ngày học + 1 ngày, 22:00), danh sách học viên B25…
- `Bài tập`: mã bài (B1.1, B1.2, B1.3, B2.1, …), buổi, nội dung, hình thức.
- `Theo dõi nộp bài`: mỗi dòng = học viên × mã bài. **Chỉ nhập** G Thời gian nộp, H Link bài nộp, K Điểm (1–5), L Nhận xét. Cột I Trạng thái tự tính: Đúng hạn / Nộp trễ / Quá hạn – chưa nộp / Chưa nộp.
- `Tổng hợp`: đếm Đã nộp / Đúng hạn / Nộp trễ / Quá hạn theo học viên + bảng ✔/Trễ/✘ theo từng bài.
- `Check-in hằng ngày`: tick TRUE/FALSE theo ngày (bài đọc 5 phút ngoài giờ, nộp qua Zalo).

Quy trình:
1. Tải file về (`download_file_content`), đọc bằng openpyxl để biết dòng nào đã có/chưa có.
2. Liệt kê bằng chứng nộp bài trên Drive: `search_files` với `'<id folder lớp>' in ancestors and mimeType != 'application/vnd.google-apps.folder'`, lấy `createdTime`/`modifiedTime`, folder cha → học viên & buổi. Ghép tên video với nội dung bài trong tab `Bài tập`.
3. Soạn `cap_nhat.json` và chạy:
   ```bash
   python3 -I <skill>/scripts/cap_nhat_theo_doi.py goc.xlsx cap_nhat.json moi.xlsx
   ```
   Script sửa thẳng XML nên **giữ nguyên công thức, định dạng, validation** và ép tính lại khi mở. (Đừng lưu lại bằng openpyxl — dễ mất định dạng có điều kiện/array formula.)
4. Kiểm tra link: link folder phải đúng **người** (từng có lỗi link của Việt Hùng trỏ sang folder Chiêu Quân). Kiểm tra ID folder bằng `get_file_metadata` trước khi ghi.
5. Ngày giờ nộp lấy từ Drive chỉ là giờ **file lên Drive**, không phải giờ học viên gửi Zalo → ghi chú ở cột L "Ngày giờ lấy theo file trên Drive – cô kiểm tra lại giờ nộp trên Zalo", và nói rõ với người dùng các bài sẽ bị tính "Nộp trễ" vì lý do này.
6. Tải file mới lên cùng folder, báo cáo cho người dùng: bảng ai nộp gì, đã sửa gì, file nào còn mơ hồ.

## 3. Tin nhắn & ấn phẩm theo vòng đời khóa học

| Thời điểm | Việc cần làm |
|---|---|
| Khi chốt học viên | Tin chào mừng, xin ghi âm khám giọng → phiếu khám giọng (skill `bien-soan-noi-dung-dao-tao`), tạo folder học viên, thêm tên vào tab `Cài đặt`. |
| Trước mỗi buổi 1 ngày | Tin nhắc lịch + ảnh nhắc lịch nền đỏ (skill `thiet-ke-an-pham`). |
| Khi đổi lịch/địa điểm | Ảnh thông báo đổi lịch + tin nhắn + bình chọn xác nhận. Nhấn mạnh địa chỉ cũ/mới để không ai đi nhầm. |
| Sau mỗi buổi | Ảnh + tin bài tập về nhà (mã bài khớp tab `Bài tập`), nhập lịch học vào `Cài đặt` để hạn tự tính. |
| Hạn nộp + 1 ngày | Cập nhật file theo dõi; nhắn riêng bạn chưa nộp (nhẹ nhàng, không bêu tên trong nhóm). |
| Cuối tuần | Tổng kết tuần: khen bạn nộp đủ, đúng hạn. |
| Buổi cuối | Nhắc ghi âm lại bài buổi 1 để so sánh; lớp offline có video "trước – sau". |
| Sau khóa | Cảm ơn, xin cảm nhận (có đồng ý mới đăng), hỏi thăm sau 2–4 tuần, giới thiệu khóa tiếp/1 kèm 1. |

Mỗi tin nhắn: soạn sẵn để người dùng copy (đặt trong khối trích dẫn), đúng thông tin, không quá 8 dòng.

## Báo cáo cho người dùng
Trả lời tiếng Việt, gọn: (1) việc đã làm + link file; (2) bảng tình trạng nộp theo học viên; (3) những điểm cần người dùng kiểm tra/ quyết định; (4) việc chưa làm được và lý do.
