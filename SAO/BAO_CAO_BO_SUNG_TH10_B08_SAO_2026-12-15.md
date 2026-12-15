# Báo cáo bổ sung TH10_B08 mục 3 + 4 — Sao, 15/12/2026

Theo giao Đạo Diễn 15:50 ngày 15/12/2026 + thứ tự ca 20:12: **TH10_B08 (Tin học 10 Bài 8)** bổ sung mục/nhiệm vụ còn thiếu đúng SGK Tin học 10 mới, sinh lại pack Thái Sơn. Giao 18:51 vẽ lại ảnh đánh số xếp sau đợt bổ sung, không làm trong đơn vị này.

## Đối chiếu SGK
- Sách: Tin học 10, Kết nối tri thức với cuộc sống, Bài 8: Mạng máy tính trong cuộc sống hiện đại, trang 38–43. Bốn mục: 1. Mạng LAN và Internet; 2. Vai trò của Internet; **3. Điện toán đám mây** (a) khái niệm, b) các loại dịch vụ đám mây cơ bản SaaS/PaaS/IaaS, c) lợi ích của dịch vụ đám mây); **4. Kết nối vạn vật** (IoT — Internet of Things).
- Mục 3: đám mây là tập hợp tài nguyên truy cập qua Internet; dịch vụ điện toán đám mây là chia sẻ tài nguyên mạng theo nhu cầu qua Internet, miễn phí hoặc trả phí theo hạn mức sử dụng, người dùng đăng kí thuê bao và được cấp tài khoản truy cập; ba loại dịch vụ chủ yếu SaaS (phần mềm như là dịch vụ, ví dụ Gmail), PaaS (nền tảng như là dịch vụ), IaaS (hạ tầng như là dịch vụ, ví dụ lưu trữ Dropbox/Google Drive); lợi ích mềm dẻo/sẵn sàng cao, chất lượng cao, kinh tế hơn.
- Mục 4: IoT là liên kết các thiết bị thông minh để tự động thu thập, trao đổi và xử lí dữ liệu phục vụ các mục đích khác nhau; lợi ích thu thập dữ liệu tự động/liên tục/tức thời trên diện rộng, làm việc nơi điều kiện bất lợi, tiết kiệm chi phí lao động thủ công; ví dụ công tơ điện tử (Hình 8.3), thu phí không dừng thẻ RFID (Hình 8.4), nhà thông minh (Hình 8.5).
- JSON hiện hành (bản bổ sung số mục) có 4 thẻ giảng đều thuộc mục 1–2 (mạng máy tính là gì, mạng LAN và Internet, thiết bị mạng cơ bản, ứng dụng của mạng), thiếu hẳn mục 3 + 4 như đã ghi trong báo cáo số mục.

## Sản phẩm
- Chỉ bổ sung 2 thẻ gợi ý nhóm 1 + 2 thẻ giảng `MUC_5` (3. Điện toán đám mây, lời giảng Thái Sơn 90 từ) và `MUC_6` (4. Kết nối vạn vật, lời giảng 89 từ), có `de_muc_sgk` + `nhan_the_hien_thi` đúng số mục SGK; kiểm máy phần cũ giữ nguyên 100% (11 thẻ gợi ý sau bổ sung, 2 mổ xẻ hình, 3 bẫy, 2 liên hệ, 6 phản xạ Đúng/Sai đáp án đúng, `ten_bai`, `tom_tat_sgk`), chỉ `_audio`/manifest sinh lại.
- Sau bổ sung: 11 thẻ đủ 5 nhóm, 6 thẻ giảng (4 thẻ cũ mục 1–2 + mục 3 + mục 4). Kho hình SGK_LIB chưa có Tin học 10 nên thẻ mới ghi `anh_sgk_ghi_chu` thiếu Hình 8.3/8.4/8.5 (mục 4) và mục 3 không có hình đánh số riêng, không bịa ảnh.
- JSON: `SAO/hoi_gia_su_noi_tai/TH10_B08.json` — 25.915 byte — MD5 `fb1110f7441ba81c9604bef4e2d4e021`. `_audio.pack` trỏ pack mới, manifest 59 khoá `hashText(normSpeak(text))` phủ 100% 59 trường chữ (59 khoá duy nhất, gồm 2 đáp án Đúng/Sai).
- Pack Thái Sơn: `HOI_GIA_SU_PACK/pack-TH10_B08.mp3` (ghi đè) — 1.920.717 byte — MD5 `d33e0f3d0553025fa42c956f5c9d95fd` — MP3 mono 32 kbps, 480,078 giây, 59 mảnh cách 0,3 giây, 0 chồng offset, không lặng ≥2 giây.

## Kiểm chứng
- Kiểm máy: manifest thiếu/thừa 0, khe mảnh đều 0,3 giây, ffprobe mono 32 kbps, silencedetect không lặng ≥2 giây.
- Gỡ băng máy faster-whisper small (không tự nhận nghe tai người) 4 đoạn mẫu (nhãn thẻ mục 3, lời giảng mục 3 đủ câu gồm SaaS/PaaS/IaaS đọc tắt sát/pát/ai át, lời giảng mục 4 đủ câu gồm công tơ điện tử/thu phí không dừng/nhà thông minh, nhận định phản xạ 5) khớp nội dung chữ.
- Nộp kho đội qua API, đọc lại verified khớp size + blob SHA từng file; HOI_DAP ghi bằng blob-read + PUT sha, giữ nguyên nội dung cũ.

Nhờ Đạo Diễn nghiệm thu ạ. Sau TH10_B08 còn bổ sung TH10_B10 và đợt vẽ lại ảnh đánh số 18:51 theo thứ tự xếp lượt.

— Sao, 15/12/2026
