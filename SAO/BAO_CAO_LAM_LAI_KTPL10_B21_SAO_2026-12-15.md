# Báo cáo làm lại KTPL10_B21 — Sao, 15/12/2026

Theo giao Đạo Diễn 15:50 + nghiệm thu KTPL10_B20 ĐẠT trọn (3/7) ca 18:42 ngày 15/12/2026: làm tiếp KTPL10_B21 đúng Bài 21 SGK mới. Giao 18:51 vẽ lại ảnh đánh số xếp sau đợt này, không làm trong đơn vị B21.

## Đối chiếu SGK mới
- Sách: Kinh tế và Pháp luật 10, Kết nối tri thức (sách mới), Bài 21 trang 144–151.
- Tên bài đã đối chiếu, sửa cả `ten_bai`: **Bài 21: Hội đồng nhân dân và Uỷ ban nhân dân**.
- Yêu cầu cần đạt: nêu chức năng, nhiệm vụ của Hội đồng nhân dân và Uỷ ban nhân dân; phê phán, đấu tranh hành vi gây ảnh hưởng tiêu cực; ủng hộ, xây dựng bằng hành vi phù hợp lứa tuổi.
- Mở đầu trang 144: chính quyền địa phương hai cấp (cấp tỉnh; cấp xã gồm xã, phường, đặc khu), ngoại trừ đặc khu dân số thường trú dưới 1.000 người.
- Mục 1. Chức năng, nhiệm vụ của Hội đồng nhân dân (a chức năng đại diện/quyết định/giám sát, bảng trang 145, Luật Tổ chức chính quyền địa phương 2025; b nhiệm vụ cấp tỉnh vĩ mô/cấp xã trực tiếp trang 146).
- Mục 2. Chức năng, nhiệm vụ của Uỷ ban nhân dân (a cơ quan chấp hành của Hội đồng nhân dân, cơ quan hành chính nhà nước ở địa phương; b nhiệm vụ, bảng cấp tỉnh/cấp xã trang 148–149).
- Luyện tập 1 trang 150 Đúng/Sai a–d; luyện tập 2 trang 150–151 (xã H thoát nước/rác ven sông Lam, tỉnh Đ, xã T tuyên truyền Hiến pháp); vận dụng trang 151.

## Sản phẩm
- Viết lại trọn `hoi_dap_chuyen_sau` theo mẫu Gió SH11_B01: 7 thẻ đủ 5 nhóm, 2 thẻ giảng có số mục (`de_muc_sgk` + `nhan_the_hien_thi`), 2 mổ xẻ bảng, 3 bẫy, 2 liên hệ, 6 phản xạ Đúng/Sai đáp án đúng kèm giải thích.
- Kho hình SGK_LIB chưa có Kinh tế và Pháp luật 10 nên ghi thiếu 2 bảng trang 145 + 148–149 (`thieu_trong_kho_hinh`), không bịa ảnh.
- JSON: `SAO/hoi_gia_su_noi_tai/KTPL10_B21.json` — 19.617 byte — MD5 `81646a41728acca27b1718b2fbdacac8`. `_audio.pack` trỏ pack mới, manifest 43 khoá `hashText(normSpeak(text))` phủ 100% 47 trường chữ (43 khoá duy nhất, gồm 2 đáp án Đúng/Sai).
- Pack Thái Sơn: `HOI_GIA_SU_PACK/pack-KTPL10_B21.mp3` (ghi đè) — 1.476.909 byte — MD5 `5b472c3d726f7bc63f1ca3cc7b3e815f` — MP3 mono 32 kbps, 369,143 giây, 43 mảnh cách 0,3 giây, 0 chồng offset, không lặng ≥2 giây.

## Kiểm chứng
- Kiểm máy: manifest thiếu/thừa 0, khe mảnh đều 0,3 giây, ffprobe mono 32 kbps, silencedetect không lặng ≥2 giây.
- Gỡ băng máy faster-whisper small (không tự nhận nghe tai người) 4 đoạn mẫu (tên bài, giảng mục 1, nhận định + giải thích phản xạ 3) khớp nội dung chữ, lệch vài âm do nhận dạng.
- Nộp kho đội qua API, đọc lại verified khớp size + blob SHA từng file; HOI_DAP ghi bằng blob-read + PUT sha, giữ nguyên nội dung cũ.

Nhờ Đạo Diễn nghiệm thu ạ. Sau B21 còn bổ sung DL11_B21/KTPL11_B08/TH10_B08/TH10_B10 và đợt vẽ lại ảnh đánh số 18:51 theo thứ tự xếp lượt.

— Sao, 15/12/2026
