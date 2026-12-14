---
name: bien-soan-noi-dung-dao-tao
description: >-
  Biên soạn nội dung đào tạo cho lớp học kỹ năng (luyện giọng, MC, thuyết trình… hoặc lớp khác): giáo trình, lộ trình khóa học, giáo án từng buổi, bài đọc luyện tập, bài tập về nhà, phiếu "Kết quả khám giọng" / đánh giá đầu vào, phiếu "Định hướng lộ trình luyện giọng" cá nhân hóa, phiếu tự đánh giá, bài kiểm tra cuối khóa. Dùng skill này khi người dùng nói "làm file khám giọng cho bạn X", "nhận xét giọng", "làm lộ trình cho học viên", "soạn giáo trình", "soạn bài tập buổi N", "tài liệu bài đọc", "rút gọn lộ trình còn 8 buổi", hay đưa nhận xét thô về một học viên — kể cả khi không nói chữ "biên soạn".
---

# Biên soạn nội dung đào tạo

Skill này đóng gói cách soạn tài liệu học tập đã được Ms. Ngọc Hương duyệt cho lớp **Giọng nói tự tin**. Đọc `references/ho-so-thuong-hieu.md` trước (lộ trình chuẩn, số buổi, thời lượng, giọng văn). Với lớp/môn khác, giữ nguyên **cấu trúc** tài liệu nhưng thay nội dung chuyên môn và hồ sơ thương hiệu.

## Các loại tài liệu và mẫu có sẵn

| Tài liệu | Mẫu | Khi nào dùng |
|---|---|---|
| **Kết quả khám giọng** (phiếu đánh giá đầu vào, 2 trang A4) | `assets/ket-qua-kham-giong.html` | Người dùng gửi nhận xét thô về giọng một học viên/khách tiềm năng ("làm file khám giọng của bạn Dung: …"). Đây là **mẫu mặc định** khi nói "file khám giọng". |
| **Định hướng lộ trình luyện giọng** (1 trang A4) | `assets/dinh-huong-lo-trinh.html` | Chỉ khi người dùng nói rõ "định hướng lộ trình" — bản ngắn gọn gồm checklist + lộ trình. Người dùng từng phải nhắc "làm theo format file khám giọng chứ không phải định hướng lộ trình", nên đừng nhầm hai mẫu. |
| **Giáo trình** khóa học (nhiều trang) | `assets/giao-trinh.html` + nội dung `references/giao-trinh-mau.md` | Soạn/ cập nhật giáo trình. Mẫu này theo thể thức Nghị định 30/2020 (Times New Roman 14, lề 20-15-20-30mm) theo yêu cầu trước đây — giữ thể thức này cho giáo trình in. |
| **Tài liệu bài đọc luyện tập** | `assets/tai-lieu-bai-doc.html` | Tuyển tập bài đọc theo phong cách (truyền cảm, logic, thơ, radio, TVC, bản tin). |
| **Bài tập về nhà** (ảnh 1080px gửi nhóm lớp) | `assets/bai-tap-ve-nha.html` | Tổng hợp BTVN theo buổi; render bằng `render.js` của skill `thiet-ke-an-pham` (1080×1560). |

Xuất PDF: `node scripts/html2pdf.js <file.html> <Ten-file.pdf>`, rồi xem trước bằng `pdftoppm -r 55 -png <pdf> preview` và **mở ảnh ra xem** trước khi gửi. Font mặc định cho phiếu học viên: Montserrat.

## Phiếu "Kết quả khám giọng" — cấu trúc cố định

1. Header: `LUYỆN GIỌNG CÙNG HƯƠNG` · tiêu đề **KẾT QUẢ KHÁM GIỌNG** · slogan.
2. Bảng thông tin: Họ tên (· quê · nghề nếu có), Ngày khám giọng (ngày hôm nay nếu người dùng không nói).
3. Lời chào 1–2 câu: "Chào {tên}, Hương đã nghe bài ghi âm của bạn rồi nè…"
4. **1. Checklist khám giọng** — bảng Tiêu chí | Đánh giá (✅ Tốt · ⚠️ Cần chỉnh · ❗ Cần tập nhiều) | Nhận xét. Chỉ đưa tiêu chí người dùng nhắc tới; ví dụ trích từ chữ trong bài ghi âm in **đậm** trong ngoặc.
5. **2. Điểm mạnh của bạn** — 1–3 gạch đầu dòng, lấy từ nhận xét "Tốt".
6. **3. Cần cải thiện thêm** — bảng ①②③: Điều cần cải thiện | Biểu hiện trong bài ghi âm.
7. **4. Đề xuất cho bạn** — "Bài tập thử ngay (5–10 phút mỗi ngày)" 2–3 bài cụ thể, sát lỗi; sau đó bảng lộ trình **"Lộ trình N buổi dành cho {tên} nếu tham gia khoá học Giọng nói tự tin cùng Hương"**, dòng phụ thời lượng: *Học online: 2 giờ/buổi, tối thứ 2 – 4 – 6 · Học offline: 3 giờ/buổi tại Đà Nẵng.* Cột: Buổi | Nội dung | Bạn tập trung vào (cá nhân hóa theo lỗi).
8. **Lời nhắn từ Hương** (khung nền hồng, viền trái đỏ): động viên, ghi nhận điểm riêng, kết "Hương tin là bạn làm được!".
9. Footer liên hệ.

Tên file: `Ket-qua-kham-giong_<Ten-Khong-Dau>.pdf`.

### Cách chuyển nhận xét thô → phiếu
- Người dùng thường nhắn nhanh, có lỗi gõ/nhận dạng giọng nói: "chú ý âm: o: mọi chuyện; â: nhận ra; uỵen: chuyện; oăc: hoặc". Chuẩn hóa chính tả (uỵen → **uyên**), gom ví dụ theo đúng âm (chữ "vẫn, thậm, lần" thuộc âm **â**). Nếu xếp khác cách người dùng viết, nói rõ trong câu trả lời để họ duyệt.
- Không bịa lỗi người dùng không nêu. Phần do mình tự viết (điểm mạnh, bài tập, lời nhắn) phải bám sát nhận xét và **báo cho người dùng biết là tự viết** để họ chỉnh.
- Mức đánh giá: "rõ, dễ nghe" → ✅; "còn…, chưa…" → ❗ nếu là vấn đề cốt lõi (đều đều, không cảm xúc, hụt hơi), ⚠️ nếu chỉ vài âm/vài chữ.
- Giọng địa phương: nhận xét tôn trọng, nhấn mạnh "không thay đổi hoàn toàn giọng của bạn".

### Cá nhân hóa lộ trình
- Lộ trình chuẩn 10 đơn vị nằm trong hồ sơ. Khi người dùng yêu cầu rút gọn ("lộ trình xuống 8 buổi; ghép 5,6; ghép 8,9"), ghép đúng theo chỉ định và đánh số lại liên tục.
- Đặt tên buổi đúng chữ người dùng dùng ("Phát âm", không thêm "& ngữ điệu" nếu họ bỏ). Hai buổi ghép chung một nội dung thì ghi `Buổi 5 – 6`.
- Không ghi câu giải thích kiểu "lộ trình đã được rút gọn" — học viên không cần biết (người dùng đã yêu cầu bỏ).
- Thời lượng ghi chính xác, không "khoảng".

## Giáo án / giáo trình từng buổi
Mỗi buổi gồm: **Mục tiêu** (2–3 gạch) · **Tiến trình** theo mốc phút (0–30' …) · **Nội dung/bài luyện** (khởi động giọng 5–10 phút đầu buổi, lý thuyết ngắn, thực hành đọc–ghi âm–nhận xét chéo) · **Bài tập về nhà** (mã bài `B<buổi>.<số>`, hình thức: quay video / ghi âm / văn bản, hạn nộp). Mã bài phải khớp tab `Bài tập` của file theo dõi (xem skill `cham-soc-hoc-vien`).
Nguyên lý khóa học: "xây nền – phát triển – ứng dụng"; luyện tập 10–15 phút mỗi ngày; giữ ghi âm buổi 1 để so sánh trước–sau.

Tiêu chí đánh giá giọng nói chuẩn (dùng cho khám giọng, phiếu tự đánh giá): Phụ âm đầu · Dấu thanh · Nguyên âm, vần · Độ rõ chữ, khẩu hình · Hơi thở · Tốc độ · Âm lượng, độ vang · Ngắt nghỉ, nhấn nhá · Biểu cảm · Sự tự tin khi nói tự do.

## Giao file
- Gửi PDF cho người dùng (SendUserFile) kèm tóm tắt ngắn nội dung và các điểm cần họ duyệt.
- Nếu có folder học viên trên Drive (`Lớp offline/NN. Tên`), hỏi/tải PDF vào đó bằng `create_file` (`disableConversionToGoogleType: true`).
- Sửa theo phản hồi: chỉ sửa đúng chỗ được yêu cầu, xuất lại, gửi lại; tóm tắt thay đổi trong 1–3 dòng.
