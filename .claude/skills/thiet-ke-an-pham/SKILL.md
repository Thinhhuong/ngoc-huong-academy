---
name: thiet-ke-an-pham
description: >-
  Thiết kế ấn phẩm truyền thông cho lớp học/khóa đào tạo (poster khóa học, poster lộ trình đăng ký, thông báo đổi lịch, nhắc lịch học, ảnh khung, thiệp, chứng nhận, ảnh bài đăng Facebook/Zalo/Threads) theo nhận diện thương hiệu Luyện Giọng Cùng Hương — hoặc bất kỳ lớp nào khác khi có hồ sơ thương hiệu. Dùng skill này bất cứ khi nào người dùng nói "làm hình", "làm poster", "làm ảnh thông báo", "nhắc lịch", "đổi lịch học", "làm banner", "sửa poster Canva", "đổi font/màu ấn phẩm", "ảnh đăng nhóm lớp", kể cả khi họ không nói chữ "thiết kế".
---

# Thiết kế ấn phẩm cho lớp học

Skill này đóng gói cách làm ấn phẩm đã được người dùng duyệt nhiều lần cho lớp **Giọng nói tự tin** (Luyện Giọng Cùng Hương). Mục tiêu: ra ảnh đẹp, đúng thương hiệu, đúng thông tin ngay lần đầu, để người dùng chỉ việc đăng.

Trước khi làm, đọc `references/ho-so-thuong-hieu.md` (màu, font, học phí, lịch, địa chỉ, Zalo). Nếu làm cho **lớp/thương hiệu khác**, hỏi người dùng hồ sơ tương ứng (tên, màu, font, liên hệ, ảnh giảng viên) hoặc tạo một bản hồ sơ mới cùng cấu trúc, rồi dùng nó thay cho hồ sơ mặc định.

## Nguyên tắc đã được người dùng chốt (đừng làm khác nếu họ không yêu cầu)

1. **Font Montserrat cho mọi ấn phẩm**, giống poster Canva chính. Người dùng từng phát hiện font các ấn phẩm bị lệch nhau và yêu cầu thống nhất — nên khi sửa một ấn phẩm cũ còn font Lora/Playfair/Quicksand, đổi sang Montserrat.
2. **Ấn phẩm thông báo dùng nền đỏ** (gradient `#A31D1D → #5C0C0C`, chữ trắng/vàng gold). Người dùng đã nói: "đổi qua nền đỏ như trước giờ, không làm theo nền của background làm gì".
3. **Thông tin phải đúng tuyệt đối**: ngày – thứ – giờ – địa chỉ – học phí – Zalo. Tự kiểm tra thứ trong tuần khớp với ngày (dùng `python3 -c "import datetime;print(datetime.date(2027,1,9).strftime('%A'))"`). Học phí gạch giá gốc + giá ưu đãi to, màu nổi.
4. **Không để chữ mồ côi** (1 từ rơi xuống dòng riêng), không để chữ bị cắt, không có khoảng trống lớn vô nghĩa. Giảm cỡ chữ 1–2px hoặc chỉnh độ rộng khung thay vì để lỗi.
5. **Viết lại (wording) trước khi thiết kế** khi người dùng đưa nội dung thô dài: đề xuất bản ngắn gọn, gộp ý trùng (ví dụ "1+2 thành 1"), hỏi duyệt nếu thay đổi nhiều; sau đó mới dựng hình.
6. Footer/slogan: *Hiểu giọng – hiểu mình để tự tin truyền tải thông điệp của bản thân* + Zalo 035.7676.259.

## Chọn công cụ

| Tình huống | Cách làm |
|---|---|
| Sửa poster đã có trên **Canva** (poster chính, đổi học phí, ngày, tên khóa) | Canva MCP: `read-design` (mở transaction) → `edit-design-v2` → commit → `export-design` (png, pro, width 2400). Xem mục "Canva" bên dưới. |
| Ấn phẩm mới: poster, thông báo, nhắc lịch, lộ trình, ảnh khung | Dựng **HTML/CSS** từ mẫu trong `assets/`, render bằng `scripts/render.js` ra JPG 1080×1350 (2x). |
| Tài liệu nhiều trang (PDF) | Xem skill `bien-soan-noi-dung-dao-tao`. |

## Quy trình HTML → JPG

1. **Chọn mẫu gần nhất** trong `assets/` và copy sang thư mục làm việc (scratchpad), kèm ảnh `huong.jpg`/`huong.png` nếu mẫu dùng:
   - `poster-lop-offline.html` — poster khóa học: header đỏ, khối lịch – thời lượng – sĩ số – địa chỉ, 5 lợi ích có icon, khối học phí gạch giá, CTA Zalo, ảnh giảng viên.
   - `poster-lo-trinh-4-buoc.html` — poster quy trình/các bước (4 thẻ đánh số, CTA cuối).
   - `poster-1-kem-1.html` — poster sản phẩm 1:1 (nội dung 5 buổi, học phí, đối tượng phù hợp).
   - `thong-bao-doi-lich.html` — thông báo đổi lịch: mỗi buổi 1 thẻ (badge ĐỔI GIỜ / ĐỔI ĐỊA ĐIỂM / GIỮ NGUYÊN, giờ cũ → giờ mới gạch ngang), khối tóm tắt, lời kêu gọi xác nhận.
   - `thong-bao-nhac-lich.html` — nhắc lịch ngày mai: số buổi to, ngày – giờ – địa chỉ mới, cảnh báo địa chỉ cũ, nền đỏ.
2. **Thay nội dung**, giữ cấu trúc CSS. Kích thước mặc định 1080×1350 (tỉ lệ 4:5 hợp Facebook/Zalo/Instagram). Story/Reels: 1080×1920. Ảnh ngang Google Meet: 1920×1080.
3. **Render và kiểm tra:**
   ```bash
   node <skill>/scripts/render.js thong-bao.html Thong-bao-doi-lich.jpg 1080 1350
   ```
   Script in ra danh sách phần tử tràn khung/bị cắt và font đang dùng. Sau đó **mở ảnh xem lại bằng mắt** (Read file PNG) — kiểm tra chữ mồ côi, khoảng trống, ảnh che chữ. Sửa tối đa 1–2 vòng.
4. **Giao file:** gửi JPG cho người dùng (SendUserFile). Nếu người dùng cần trên Drive: tải lên thư mục tài nguyên lớp bằng `create_file` với `base64Content="sha256:<hash>:<đường dẫn tuyệt đối>"` và `disableConversionToGoogleType: true`. Bản cũ do chính connector tạo ra mà đã bị thay thế thì cho vào thùng rác để tránh nhầm.
5. **Đặt tên file** không dấu, có nội dung + ngày: `Nhac-lich-Buoi-3_Dia-chi-moi.jpg`, `Poster-lop-offline_Khoa-02.jpg`.

## Canva (poster chính)

- Luôn `read-design` để lấy element id trước; sửa text bằng `edit-design-v2` với `keep_open`, xong `commit`. Cảnh báo bố cục chồng lấn có sẵn từ thiết kế gốc → commit với `commit_despite_warnings`.
- **Không dùng `max_lines`**: nó tự thu nhỏ chữ (từng xuống 11–14px). Thay vào đó đổi kích thước/vị trí hộp chữ và `format_text` giữ nguyên cỡ chữ gốc.
- Canva chỉ trả về fontRef, không trả tên font — nhận diện font bằng mắt trên ảnh export (poster chính là Montserrat).
- Export: png, chất lượng pro, width 2400; tải lên Drive nếu cần.

## Checklist trước khi gửi
- [ ] Ngày – thứ khớp nhau; giờ đúng định dạng `14h – 17h` hoặc `09:00 – 12:00` (thống nhất trong 1 ấn phẩm).
- [ ] Địa chỉ, Zalo, học phí khớp hồ sơ / tin nhắn người dùng.
- [ ] Font Montserrat đã tải (render.js báo `montserratLoaded: true`).
- [ ] Không tràn, không cắt chữ, không chữ mồ côi, ảnh giảng viên không che chữ.
- [ ] Thông báo dùng nền đỏ.
- [ ] Trả lời người dùng ngắn gọn bằng tiếng Việt: đã làm gì, link/file, điểm cần họ kiểm tra.

## Giới hạn cần nói thẳng với người dùng
- Không truy cập được Zalo; ảnh/video trong nhóm Zalo cần người dùng tải lên Drive.
- Không thấy được thumbnail Canva trực tiếp — kiểm tra qua file export.
