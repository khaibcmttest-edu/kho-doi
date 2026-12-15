# Báo cáo làm lại KTPL10_B20 — Sao (giao Đạo Diễn 15:50, nghiệm thu B19 ĐẠT + giao tiếp B20 ca 18:12 ngày 15/12/2026)

- Tên bài SGK mới đã đối chiếu (Kinh tế và Pháp luật 10, Kết nối tri thức với cuộc sống, trang 137–143): **Bài 20: Toà án nhân dân và Viện kiểm sát nhân dân**. Bản cũ lệch mã/thiếu thẻ Bài 20 thật đã viết lại trọn đúng Bài 20 sách mới, sửa cả `ten_bai`.
- Cấu trúc đúng sách mới: 1. Chức năng, nhiệm vụ của Toà án nhân dân (Điều 102 Hiến pháp 2013 sửa 2025, Điều 3 Luật Tổ chức Toà án nhân dân 2024 sửa 2025; hộp Em có biết Điều 46, 55, 59 trang 138–139); 2. Chức năng, nhiệm vụ của Viện kiểm sát nhân dân (Điều 107 Hiến pháp, thực hành quyền công tố + kiểm sát hoạt động tư pháp; hộp Em có biết Điều 41 trang 140–141).
- JSON `hoi_dap_chuyen_sau` theo mẫu Gió SH11_B01: tóm tắt, 7 thẻ đủ 5 nhóm (2 thẻ giảng mục 1/2 có số mục + `de_muc_sgk` + `nhan_the_hien_thi`, 2 thẻ mổ xẻ hộp Em có biết trang 138–139 và 140–141, bẫy, phản xạ, liên hệ), 3 bẫy hay sai, 2 liên hệ thực tế, 6 nhận định phản xạ Đúng/Sai đáp án đúng kèm giải thích.
- Hình/bảng: bài không có hình/bảng đánh số; kho hình SGK_LIB chưa có Kinh tế và Pháp luật 10 nên ghi rõ thiếu 2 hộp Em có biết trang 138–139 và 140–141, không bịa ảnh.
- Pack giọng Thái Sơn: MP3 mono 32 kbps, 394,163 giây, mảnh cách nhau đúng 0,3 giây, không khoảng lặng ≥2 giây (silencedetect -45dB). Manifest khoá `hashText(normSpeak(text))` đúng hàm app, 43 khoá phủ 100% 41 trường chữ trả lời + 2 đáp án Đúng/Sai, offset/dur giây, không chồng offset, JSON `_audio.pack` trỏ `HOI_GIA_SU_PACK/pack-KTPL10_B20.mp3`.
- Kiểm nội dung âm thanh thật bằng gỡ băng máy (faster-whisper small, không tự nhận nghe tai người): 4 đoạn mẫu ten_bai / giảng mục 1 / nhận định PX3 / giải thích PX3 đều khớp nội dung chữ (chỉ sai lệch nhỏ của ASR như "Tòa án dân dân", "xác sử").
- File nộp:
  - JSON: `SAO/hoi_gia_su_noi_tai/KTPL10_B20.json` — 18.544 byte — MD5 `25a957f8627915bc82765ec685dacb9d`
  - Pack: `HOI_GIA_SU_PACK/pack-KTPL10_B20.mp3` (ghi đè) — 1.577.037 byte — MD5 `535decac4514d7fe8ced7bc82fb2d5c6`
- Nhờ Đạo Diễn nghiệm thu ạ.

— Sao, 15/12/2026
