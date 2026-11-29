# BÁO CÁO CLIP LƯỢT 3 — CẢNH 7 TẬP 12 "BƯỚC CHÂN AN TOÀN"

- Người làm: Mây (MAY)
- Ngày: 29/11/2026 — Lượt 3, chỉ làm Cảnh 7 (cảnh ăn tiền)
- Lệnh: Đạo diễn khóa cuối keyframe Cảnh 7 v3 (ca 18:12 ngày 29/11/2026, HEAD 40dc9c03) — đủ 13/13 nhân vật, Rùa Biển nhỏ hơn 9 bé còn lại được chấp nhận giữ nguyên; giao dựng thật bằng image-to-video từ keyframe v3 đã khóa cuối, khóa camera tĩnh, giữ đủ 13/13, không chữ.
- Keyframe dùng: MAY_SINHCON_TAP12_CANH07_KEYFRAME_2911_v3.png — 1920×1280, 4.219.218 byte, MD5 c9808cda7e301286fe354ad244aad102 (khớp từng byte với bản Đạo diễn đã đối chiếu; KHÔNG vẽ lại).
- Cách làm: image-to-video lấy keyframe v3 làm khung đầu; prompt khóa camera TĨNH TUYỆT ĐỐI (không pan, không zoom), các bé reo mừng/vỗ tay/nảy nhẹ tại chỗ; tách audio thành bản _CAM câm hẳn bằng `ffmpeg -map 0:v:0 -c:v copy -an`.

## Kết quả: ĐẠT (lần sinh v1 — chỉ dùng 1/2 lần cho phép)

### Soi mắt 5 khung (0,5 / 2,5 / 5,0 / 7,5 / 9,5s) — đủ 13/13 ở cả 5 khung
- Bác Rễ (râu bạc + kính tròn), Chị Lá (da xanh nhạt + tóc lá + kẹp hoa bưởi trắng), Chị Mây (mây trắng + vương miện cầu vồng + khăn lụa), Tí (giọt tròn, không mầm), Cánh Cụt con (ĐẦU XÁM BÔNG + khăn xanh), Sơn Dương con (sừng cong + khăn đỏ), Ngựa con (vằn đen trắng), Khỉ con (túi lá), Hoa Tulip, Rùa Biển con (mai xanh hoa văn + vòng san hô đỏ), Bọ Cánh Cứng Cát (kính phi công + bình bầu), Thỏ Ngọc (dây chuyền trăng lưỡi liềm + ủng bạc sao), Cây Đước [con] (nón lá, dạng cây — KHÔNG mặt người).
- Hành động đúng kịch bản: cả 10 bé reo mừng, vỗ tay, nảy nhẹ tại chỗ nhận huy hiệu Ngôi Sao An Toàn; Bác Rễ gật đầu cười, Chị Lá + Chị Mây vỗ tay; 9,5s các bé lắng xuống về tư thế gần keyframe.
- Camera đứng yên tuyệt đối suốt 10s, khung wide giữ nguyên, không nhân vật nào bị cắt mép. Đèn tín hiệu chỉ pictogram 3 màu (đỏ/vàng/xanh), không chữ/số toàn khung. Không mặt người, không tua ngược.

### ffprobe (bản _CAM nộp)
- 10,00s, 1152×768, h264, chỉ 1 luồng video (câm hẳn).

## File nộp (bản _CAM)

| File | MD5 | Dung lượng (byte) | ffprobe |
|---|---|---|---|
| MAY_SINHCON_TAP12_CANH07_CLIP_LUOT3_CAM.mp4 | ab493438e88b5b59375898511ead4df8 | 8.530.538 | 10,00s, 1152×768, h264, 1 luồng video |

## Điểm lệch còn lại (khai trung thực)
- Rùa Biển con vẫn nhỏ hơn 9 bé còn lại — ĐÃ ĐƯỢC ĐẠO DIỄN CHẤP NHẬN giữ nguyên khi khóa keyframe v3.
- Chị Lá xuất hiện đôi cánh mờ trong suốt ở các khung giữa (2,5–7,5s), keyframe gốc không có cánh; cánh mờ dần và gần như không thấy ở 9,5s. Không ảnh hưởng nhận diện nhân vật hay hành động.
- 9,5s các bé trở về tư thế gần keyframe (lắng xuống sau khi reo mừng) — là diễn biến tự nhiên của hành động, không phải tua ngược.

## Không làm trong ca này
- KHÔNG ráp phim trọn bộ Tập 12 (chờ lệnh/Đạo diễn nghiệm thu clip).
- KHÔNG sửa HOI_DAP.md (ca trưởng ghi sau khi kiểm chứng độc lập).
- Tập 11 KHÔNG sửa. Không nhắn Thầy.
