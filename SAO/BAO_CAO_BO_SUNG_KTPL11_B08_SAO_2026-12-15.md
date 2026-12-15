# Báo cáo bổ sung KTPL11_B08 mục 4 — Sao, 15/12/2026

Theo giao Đạo Diễn 15:50 ngày 15/12/2026 + thứ tự ca 19:42: **KTPL11_B08 (KTPL 11 Bài 8: Văn hoá tiêu dùng)** bổ sung thẻ mục 4 còn thiếu, đúng SGK mới, sinh lại pack Thái Sơn. Giao 18:51 vẽ lại ảnh đánh số xếp sau đợt bổ sung, không làm trong đơn vị này.

## Đối chiếu SGK
- Sách: Kinh tế và Pháp luật 11, Kết nối tri thức, Bài 8 trang 45–51. Bốn mục: 1. Vai trò của tiêu dùng đối với sự phát triển kinh tế; 2. Khái niệm và vai trò của văn hoá tiêu dùng; 3. Đặc điểm văn hoá tiêu dùng Việt Nam và biện pháp xây dựng văn hoá tiêu dùng; **4. Thực hiện hành vi tiêu dùng có văn hoá** (trang 50–51).
- Mục 4: người tiêu dùng cần kế hoạch chi tiêu, tiêu dùng hợp lí phù hợp điều kiện cá nhân và xã hội; tiêu dùng thông minh, xanh và sạch, số, có trách nhiệm, định hướng nhà sản xuất tạo sản phẩm phù hợp truyền thống văn hoá dân tộc, bảo vệ sức khỏe và môi trường sống; mỗi người Việt hưởng ứng cuộc vận động "Người Việt Nam ưu tiên dùng hàng Việt Nam", bảo vệ bản sắc văn hoá dân tộc, đồng thời mở rộng giao lưu, quảng bá, tiếp thu tinh hoa văn hoá nhân loại. Thông tin trong mục: chị H lập kế hoạch chi tiêu, ưu tiên hàng Việt Nam chất lượng cao; anh C du lịch, quảng bá bản sắc. Hộp kết luận trang 49 chốt bốn đặc điểm văn hoá tiêu dùng Việt Nam.

## Sản phẩm
- Chỉ bổ sung 1 thẻ gợi ý nhóm 1 + 1 thẻ giảng `MUC_4` (`de_muc_sgk` + `nhan_the_hien_thi` = 4. Thực hiện hành vi tiêu dùng có văn hoá, lời giảng Thái Sơn 88 từ) vào JSON hiện hành bản bổ sung số mục; kiểm máy phần cũ giữ nguyên 100% (thẻ/giảng mục 1–3, mổ xẻ hộp kết luận trang 49, 3 bẫy, 2 liên hệ, 6 phản xạ Đúng/Sai đáp án đúng, `ten_bai`, `tom_tat_sgk`), chỉ `_audio`/manifest sinh lại.
- Sau bổ sung: 8 thẻ đủ 5 nhóm, 4 thẻ giảng mục 1/2/3/4. Kho hình SGK_LIB chưa có Kinh tế và Pháp luật 11 nên thẻ mới ghi `anh_sgk_ghi_chu` thiếu hộp kết luận trang 49 như các thẻ cũ, không bịa ảnh.
- JSON: `SAO/hoi_gia_su_noi_tai/KTPL11_B08.json` — 22.919 byte — MD5 `a20eb469ba9a46921b9b2c1793fe6f04`. `_audio.pack` trỏ pack mới, manifest 47 khoá `hashText(normSpeak(text))` phủ 100% 51 trường chữ (47 khoá duy nhất, gồm 2 đáp án Đúng/Sai).
- Pack Thái Sơn: `HOI_GIA_SU_PACK/pack-KTPL11_B08.mp3` (ghi đè) — 1.651.149 byte — MD5 `56e674bcd9779f5819e1c95564445667` — MP3 mono 32 kbps, 412,684 giây, 47 mảnh cách 0,3 giây, 0 chồng offset, không lặng ≥2 giây.

## Kiểm chứng
- Kiểm máy: manifest thiếu/thừa 0, khe mảnh đều 0,3 giây, ffprobe mono 32 kbps, silencedetect không lặng ≥2 giây.
- Gỡ băng máy faster-whisper small (không tự nhận nghe tai người) 4 đoạn mẫu (nhãn thẻ mục 4, lời giảng mục 4 đủ câu, lời giảng mục 3, nhận định phản xạ 6) khớp nội dung chữ.
- Nộp kho đội qua API, đọc lại verified khớp size + blob SHA từng file; HOI_DAP ghi bằng blob-read + PUT sha, giữ nguyên nội dung cũ.

Nhờ Đạo Diễn nghiệm thu ạ. Sau KTPL11_B08 còn bổ sung TH10_B08/TH10_B10 và đợt vẽ lại ảnh đánh số 18:51 theo thứ tự xếp lượt.

— Sao, 15/12/2026
