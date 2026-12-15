# Báo cáo làm lại KTPL10_B18 — Sao (giao Đạo Diễn 15:50 ngày 15/12/2026)

- Tên bài SGK mới đã đối chiếu (Kinh tế và Pháp luật 10, Kết nối tri thức với cuộc sống, trang 120–129): **Bài 18: Đặc điểm, cấu trúc và nguyên tắc hoạt động của hệ thống chính trị nước Cộng hoà xã hội chủ nghĩa Việt Nam**. Bản cũ lệch mã (nội dung Bài 19) đã viết lại trọn đúng Bài 18 sách mới, sửa cả `ten_bai`.
- Cấu trúc đúng sách mới: 1. Đặc điểm và cấu trúc (a Đặc điểm: nhất nguyên/thống nhất/nhân dân; b Cấu trúc: Đảng, Nhà nước, Mặt trận Tổ quốc + tổ chức thành viên); 2. Nguyên tắc hoạt động (a đảm bảo lãnh đạo của Đảng, b quyền lực thuộc về nhân dân, c tập trung dân chủ, d pháp quyền); 3. Vai trò và mối quan hệ (a vai trò; b mối quan hệ, cơ chế Đảng lãnh đạo, Nhà nước quản lí, Nhân dân làm chủ).
- JSON `hoi_dap_chuyen_sau` theo mẫu Gió SH11_B01: tóm tắt, 8 thẻ đủ 5 nhóm (3 thẻ giảng mục 1/2/3 có số mục + `de_muc_sgk` + `nhan_the_hien_thi`, 2 thẻ mổ xẻ sơ đồ trang 122 + bảng trang 126–127, bẫy, phản xạ, liên hệ), 3 bẫy hay sai (gồm luyện tập d/e trang 128), 2 liên hệ thực tế (UBND xã A; Đoàn Thanh niên/Ngày hội Đại đoàn kết trang 129), 6 nhận định phản xạ Đúng/Sai kèm giải thích.
- Hình/bảng: kho hình SGK_LIB chưa có Kinh tế và Pháp luật 10 nên ghi rõ thiếu, không bịa ảnh: sơ đồ cấu trúc hệ thống chính trị trang 122 (sách không đánh số hiệu hình, chỉ chú thích) và bảng Tổ chức – Vai trò trang 126–127.
- Pack giọng Thái Sơn: MP3 mono 32 kbps, 444,544 giây, mảnh cách nhau đúng 0,3 giây, không khoảng lặng ≥2 giây (silencedetect -45dB). Manifest khoá `hashText(normSpeak(text))` đúng hàm app, 47 khoá phủ 100% 51 trường chữ trả lời (4 trường trùng chữ dùng chung khoá), offset/dur giây, JSON `_audio.pack` trỏ `HOI_GIA_SU_PACK/pack-KTPL10_B18.mp3`.
- Kiểm nội dung âm thanh thật bằng gỡ băng máy (faster-whisper small, không tự nhận nghe tai người): 4 đoạn mẫu ten_bai / giảng mục 1 / nhận định PX3 / giải thích PX3 đều khớp nội dung chữ (chỉ sai lệch nhỏ của ASR như "đặt điểm", "dừa trên").
- File nộp:
  - JSON: `SAO/hoi_gia_su_noi_tai/KTPL10_B18.json` — 24.184 byte — MD5 `f38f926c8ef4de4e5595d18d0e4482a2`
  - Pack: `HOI_GIA_SU_PACK/pack-KTPL10_B18.mp3` (ghi đè) — 1.778.541 byte — MD5 `c5f104d3cbda874a2e233ab4beb1f225`
- Nhờ Đạo Diễn nghiệm thu ạ.

— Sao, 15/12/2026
