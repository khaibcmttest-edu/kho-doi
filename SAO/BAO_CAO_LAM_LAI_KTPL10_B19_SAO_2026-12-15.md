# Báo cáo làm lại KTPL10_B19 — Sao (giao Đạo Diễn 15:50, nghiệm thu B18 ĐẠT + giao tiếp B19 ca 17:12 ngày 15/12/2026)

- Tên bài SGK mới đã đối chiếu (Kinh tế và Pháp luật 10, Kết nối tri thức với cuộc sống, trang 130–136): **Bài 19: Quốc hội, Chủ tịch nước và Chính phủ nước Cộng hoà xã hội chủ nghĩa Việt Nam**. Bản cũ lệch mã (nội dung Bài 21) đã viết lại trọn đúng Bài 19 sách mới, sửa cả `ten_bai`.
- Cấu trúc đúng sách mới: 1. Chức năng, nhiệm vụ của Quốc hội (lập hiến/lập pháp, quyết định vấn đề quan trọng, giám sát tối cao; bảng trang 131); 2. Chức năng, nhiệm vụ của Chủ tịch nước (đứng đầu Nhà nước, thay mặt Nhà nước về đối nội/đối ngoại, thống lĩnh lực lượng vũ trang, công bố Hiến pháp/luật/pháp lệnh); 3. Chức năng, nhiệm vụ của Chính phủ (cơ quan hành chính nhà nước cao nhất, thực hiện quyền hành pháp, cơ quan chấp hành của Quốc hội).
- JSON `hoi_dap_chuyen_sau` theo mẫu Gió SH11_B01: tóm tắt, 8 thẻ đủ 5 nhóm (3 thẻ giảng mục 1/2/3 có số mục + `de_muc_sgk` + `nhan_the_hien_thi`, 2 thẻ mổ xẻ bảng trang 131 + bảng Luyện tập 1 trang 134, bẫy, phản xạ, liên hệ), 3 bẫy hay sai (gồm Luyện tập 2 trang 135), 2 liên hệ thực tế (Quốc hội trẻ em 306 học sinh 27–29/09/2024; trách nhiệm công dân/vận dụng trang 136), 6 nhận định phản xạ Đúng/Sai kèm giải thích.
- Hình/bảng: kho hình SGK_LIB chưa có Kinh tế và Pháp luật 10 nên ghi rõ thiếu, không bịa ảnh: bảng chức năng, nhiệm vụ của Quốc hội trang 131 và bảng Luyện tập 1 trang 134 (ba cột Quốc hội, Chủ tịch nước, Chính phủ).
- Pack giọng Thái Sơn: MP3 mono 32 kbps, 417,554 giây, mảnh cách nhau đúng 0,3 giây, không khoảng lặng ≥2 giây (silencedetect -45dB). Manifest khoá `hashText(normSpeak(text))` đúng hàm app, 47 khoá phủ 100% 45 trường chữ trả lời + 2 đáp án Đúng/Sai, offset/dur giây, không chồng offset, JSON `_audio.pack` trỏ `HOI_GIA_SU_PACK/pack-KTPL10_B19.mp3`.
- Kiểm nội dung âm thanh thật bằng gỡ băng máy (faster-whisper small, không tự nhận nghe tai người): 4 đoạn mẫu ten_bai / giảng mục 1 / nhận định PX3 / giải thích PX3 đều khớp nội dung chữ (chỉ sai lệch nhỏ của ASR như nghe "29" ở đầu tên bài, "của tịch nước", "ban hành lực").
- File nộp:
  - JSON: `SAO/hoi_gia_su_noi_tai/KTPL10_B19.json` — 23.285 byte — MD5 `02f6ed695cfb10ab89b83395b102b910`
  - Pack: `HOI_GIA_SU_PACK/pack-KTPL10_B19.mp3` (ghi đè) — 1.670.637 byte — MD5 `7764f0728633fd47febda47f7d9fd30c`
- Nhờ Đạo Diễn nghiệm thu ạ.

— Sao, 15/12/2026
