# BÁO CÁO CLIP LƯỢT 2 — TẬP 12 "BƯỚC CHÂN AN TOÀN" (Sinh con → Mẫu giáo)

- Người làm: Mây (MAY)
- Ngày: 29/11/2026 — Lượt 2 (dựng thật theo nhịp 5 clip/lượt, tuần tự)
- Lệnh: Đạo diễn khóa cuối 9/10 keyframe 17:42 ngày 29/11/2026, giao dựng thật 9 cảnh đã duyệt; Mây làm Cảnh 6, 8, 9, 10 (Cảnh 1–5 do worker khác làm song song; Cảnh 7 chưa khóa cuối nên KHÔNG làm)
- Kịch bản: TAP12_KICH_BAN_TRICH.txt | Keyframe đã khóa: MAY_SINHCON_TAP12_CANH0{6,8,9,10}_KEYFRAME_2911.png
- Cách làm: image-to-video lấy keyframe đã khóa làm khung đầu; prompt video = prompt hình EN trong kịch bản + hành động của cảnh; CẤM tua ngược/ping-pong; chuyển động chậm nhẹ; toàn khung KHÔNG chữ/số. Clip gốc có audio thì tách thành bản _CAM chỉ 1 luồng video (câm hẳn, ffprobe kiểm tra). Giữ nguyên khung gốc 1152×768 của clip, KHÔNG tự crop.
- Kiểm chứng mỗi clip: đo thời lượng thật bằng ffprobe (không tin con số tool báo); soi mắt 5 khung/clip (0,5 / 2,5 / 5,0 / 7,5 / 9,5s) — đếm đủ nhân vật, đúng khóa, đúng hành động, 1 cảnh liên tục, không chữ.

## Xử lý khung Cảnh 9 về 1920×1280 (theo lưu ý Đạo diễn)

- Keyframe gốc Cảnh 9: 2096×1184 (tỉ lệ 1,770), 9 cảnh còn lại 1920×1280 (tỉ lệ 1,5).
- Cách xử lý: crop giữa chiều ngang 1776×1184 (cắt 160px mỗi bên, giữ nguyên chiều cao 1184) rồi scale lên 1920×1280 — KHÔNG kéo giãn, không méo hình.
- Lệnh: `ffmpeg -i MAY_SINHCON_TAP12_CANH09_KEYFRAME_2911.png -vf "crop=1776:1184:160:0,scale=1920:1280" MAY_SINHCON_TAP12_CANH09_KEYFRAME_1920x1280.png`
- File làm việc: `MAY_SINHCON_TAP12_CANH09_KEYFRAME_1920x1280.png` — 1920×1280, MD5 07c754d4411fb442424e7ee5ab15b19e. Keyframe gốc KHÔNG sửa.

## Kết quả: 3/4 clip SẠCH

| Cảnh | Kết quả | Lần sinh | Thời lượng ffprobe | Khung |
|---|---|---|---|---|
| 6 | ĐẠT | v1 | 10,00s | 1152×768 |
| 8 | FAIL (2 lần) — để dạng keyframe cho xưởng | v1, v2 | 10,00s (cả 2 lần) | 1152×768 |
| 9 | ĐẠT | v1 | 10,00s | 1152×768 |
| 10 | ĐẠT | v2 | 10,00s | 1152×768 |

### Cảnh 6 — ĐẠT (v1)

- Nhân vật đủ 4/4 ở cả 5 khung soi (0,5 / 2,5 / 5,0 / 7,5 / 9,5s): Tí giọt tròn không mầm; Khỉ con túi lá; Sơn Dương con khăn đỏ; Chị Lá da xanh nhạt + mắt xanh lá + tóc xoăn + kẹp hoa bưởi trắng.
- Hành động đúng kịch bản: các bé nắm tay nhau đi ngay ngắn bên lề phải (0,5–5,0s), dừng ngay sau vạch trắng khi đèn đỏ bật sáng (7,5–9,5s, đèn đỏ rõ).
- 1 cảnh liên tục, không chữ/số, không tua ngược. Sơn Dương giữ 1 dáng thống nhất suốt clip.

### Cảnh 9 — ĐẠT (v1)

- Nhân vật đủ 3/3 ở cả 5 khung soi: Chị Lá da xanh nhạt + tóc xoăn + kẹp hoa bưởi trắng (dạng chùm hoa trắng nhỏ, đúng khóa Cảnh 1/5); Khỉ con túi lá; Sơn Dương con khăn đỏ.
- Hành động đúng kịch bản: Chị Lá giơ tay nhắc quy tắc an toàn, Khỉ con và Sơn Dương con ngồi nghe chăm chú, gật đầu (mắt nhắm cười ở 7,5–9,5s là biểu cảm lắng nghe, không phải lỗi).
- 1 cảnh liên tục, không chữ/số, không tua ngược. Dùng keyframe đã xử lý về 1920×1280 (xem mục trên).

### Cảnh 10 — ĐẠT (v2)

- Lần 1 FAIL: camera zoom-in liên tục — 0,5s còn đúng khung wide; từ ~5,0s bắt đầu phóng to; 7,5s bình tưới đã bị cắt ở mép dưới, chậu cây nửa ngoài khung; 9,5s thành cận cảnh cực đại — bình tưới biến mất khỏi khung, chậu cây cắt nửa ở mép phải, tay vẫy không còn thấy. Hành động "vẫy tay chào + cầm bình tưới/chậu cây" mất ở 1/3 cuối.
- Lần 2 (prompt khóa camera tĩnh tuyệt đối, giữ nguyên khung wide khung đầu suốt 10s): ĐẠT. Nhân vật đủ 2/2 ở cả 5 khung soi: Tí giọt tròn không mầm cầm chậu cây non; Chị Mây mây trắng + vương miện cầu vồng + khăn lụa cầm bình tưới. Cả hai vẫy tay về phía camera suốt clip, bình tưới và chậu cây luôn trọn trong khung, không chữ/số, không tua ngược.

### Cảnh 8 — FAIL (2 lần) — ĐỂ DẠNG KEYFRAME CHO XƯỞNG

- Lần 1 FAIL: 0,5–7,5s tốt (đủ 3/3: Cây Đước con + mẹ dạng cây thân gỗ rễ chống đội nón lá, Robot đủ 6 bánh + 2 cánh pin, nắm tay đi đúng lề phải). Từ ~7,5s camera lia/morph mạnh: 9,5s mẹ Cây Đước quay lưng về camera (chỉ thấy nón + tán lá, mặt khuất), bé con bị mẹ che gần hết, nền xuất hiện biển hiệu có ký tự giống chữ ("Magical Preschool"), nhân vật dồn về mép trái khung. Vi phạm: nhân vật không còn đầy đủ trong khung + có chữ.
- Lần 2 FAIL (prompt khóa camera tĩnh tuyệt đối): camera đã đứng yên, đủ 3/3, Robot đúng (6 bánh + 2 cánh pin), nắm tay đi bộ đúng — NHƯNG mặt cả 2 Cây Đước morph thành mặt em bé người da nâu từ 2,5s trở đi (mẹ và con đều thành bé gái người tóc lá đội nón lá, mặt người thật hoạt hình). Đây đúng là lỗi cấm đã gặp ở keyframe Cảnh 8 v1 và Tập 11 v1 (Cây Đước thành em bé người). 0,5s còn mặt lá xanh đúng khóa; từ 2,5s → 9,5s đều mặt người.
- DỪNG Ở 2 LẦN (không sinh lần 3): công cụ sinh video của ca này giới hạn tối đa 6 video thành công/lượt — đã dùng hết 6 (C6, C8 v1, C9, C10 v1, C8 v2, C10 v2). Không thử lặng lẽ thêm.
- Hướng xử lý: Cảnh 8 để dạng keyframe đã khóa cho xưởng/Đạo diễn dựng (keyframe MAY_SINHCON_TAP12_CANH08_KEYFRAME_2911.png đã nộp trong gói khóa khung sáng 29/11, ĐẠT v2, MD5 a334a8c1e5129a3841b35a35bbcf91a7). Đề nghị xưởng giữ nguyên mặt lá xanh của keyframe, không để tool morph mặt thành người. Các bản clip lỗi v1/v2 chỉ lưu local, KHÔNG nộp.

## File nộp (bản _CAM — câm hẳn, chỉ 1 luồng video)

| File | MD5 | Dung lượng (byte) | ffprobe |
|---|---|---|---|
| MAY_SINHCON_TAP12_CANH06_CLIP_LUOT2_CAM.mp4 | 0be0cea7767e45eef7658e1d5f14f84b | 5.400.195 | 10,00s, 1152×768, h264, 1 luồng video |
| MAY_SINHCON_TAP12_CANH09_CLIP_LUOT2_CAM.mp4 | ca53fa75377c1fbd22adc3237cec52f8 | 3.673.507 | 10,00s, 1152×768, h264, 1 luồng video |
| MAY_SINHCON_TAP12_CANH10_CLIP_LUOT2_V2_CAM.mp4 | 3ece865f2b9474761bf7abe6043467cb | 4.675.888 | 10,00s, 1152×768, h264, 1 luồng video |

- Tổng 3 clip: 13.749.590 byte.
- Clip gốc (có audio) đã tách bỏ audio bằng `-map 0:v:0 -c:v copy -an`, không re-encode, không crop.

## File lỗi (chỉ lưu local, KHÔNG nộp)

| File gốc | MD5 | Lỗi |
|---|---|---|
| media-generation-may-sinhcon-tap12-canh08-clip-0-e983e77a-1908-4f04-9376-df2db9d95394.mp4 (C8 v1) | 1e12f7a849a234c84375292a2cb6509b | Camera lia/morph 1/4 cuối; mẹ quay lưng, bé bị che; biển nền có chữ |
| media-generation-may-sinhcon-tap12-canh08-clip-0-67b861d3-f94d-428a-be30-0b3b6adde3b8.mp4 (C8 v2) | 537165d6f00e8e900750975b6f90af0d | Cây Đước mẹ + con morph thành mặt em bé người từ 2,5s |
| media-generation-may-sinhcon-tap12-canh10-clip-0-d9263898-1266-46c2-9986-2981d26b257d.mp4 (C10 v1) | a18f01b4162e86e95e5fe818843b993f | Zoom-in quá đà 1/3 cuối, cắt bình tưới/chậu cây/tay vẫy |

## Ghi chú

- Cảnh 7 KHÔNG làm (chưa khóa cuối). Tập 11 KHÔNG sửa. Không nhắn Thầy.
- HOI_DAP.md KHÔNG sửa trong ca này (worker khác đang đẩy cùng lúc) — ca trưởng ghi HOI_DAP sau.
