# BÁO CÁO CLIP LƯỢT 1 — TẬP 12 "BƯỚC CHÂN AN TOÀN" (Sinh con → Mẫu giáo)

- Người làm: Mây (MAY)
- Ngày: 29/11/2026
- Phạm vi ca này: Cảnh 1–5 (9 cảnh đã duyệt; Cảnh 7 chưa khóa cuối nên KHÔNG làm; Cảnh 6/8/9/10 do worker khác làm song song)
- Nguồn: keyframe đã khóa Đạo diễn 17:42 ngày 29/11/2026 (`MAY_SINHCON_TAP12_CANH0{1..5}_KEYFRAME_2911.png`, 1920×1280) — sinh clip bằng image-to-video lấy keyframe làm khung đầu, theo bài học Tập 11
- Chuẩn clip: 10 giây, 1152×768 (giữ nguyên khung gốc, KHÔNG crop), câm hẳn (chỉ 1 luồng video, ffprobe kiểm tra), toàn khung KHÔNG chữ/số, CẤM tua ngược/ping-pong, chuyển động chậm nhẹ
- Kiểm chứng: đo thời lượng thật bằng ffprobe + soi mắt 5 khung/clip (0,5 / 2,5 / 5,0 / 7,5 / 9,5s) — đếm đủ nhân vật, đúng khóa, đúng hành động, 1 cảnh liên tục

## Kết quả tổng: 5/5 clip SẠCH

| Cảnh | File nộp (_CAM) | Kết quả | Thời lượng (ffprobe) | Dung lượng (byte) | MD5 |
|---|---|---|---|---|---|
| 1 | MAY_SINHCON_TAP12_CANH01_CLIP_LUOT1_CAM.mp4 | ĐẠT (v2) | 10,00s | 4239709 | 949e7cc84928f4c0f336c9a63bfd6ded |
| 2 | MAY_SINHCON_TAP12_CANH02_CLIP_LUOT1_CAM.mp4 | ĐẠT (v1) | 10,00s | 5329980 | 081e4ee48811e18a59a5c4c104271584 |
| 3 | MAY_SINHCON_TAP12_CANH03_CLIP_LUOT1_CAM.mp4 | ĐẠT (v1) | 10,00s | 3832581 | 5e5fe247765ceb225c1e80d6ab61ad24 |
| 4 | MAY_SINHCON_TAP12_CANH04_CLIP_LUOT1_CAM.mp4 | ĐẠT (v1, có lưu ý) | 10,00s | 4545606 | 9670ddcc1750d33561fe1653a9ae0978 |
| 5 | MAY_SINHCON_TAP12_CANH05_CLIP_LUOT1_CAM.mp4 | ĐẠT (v1) | 10,00s | 4935882 | 89809bcb00f53b8f543953f857bbb68e |

Tổng 5 clip: 22.883.758 byte. Tất cả 1152×768, h264, chỉ 1 luồng video (câm hẳn).

## Chi tiết từng cảnh

### Cảnh 1 — Cô Lá và cô Mây dựng mô hình 'Ngã Tư Khu Vườn An Toàn' — ĐẠT (v2)
- Nhân vật (5/5 cả 5 khung): Chị Lá (da xanh nhạt + tóc xoăn + kẹp hoa bưởi trắng), Chị Mây (vương miện cầu vồng + khăn lụa trắng), Robot Thám Hiểm [bố] (cánh pin mặt trời), Tí (giọt tròn, không mầm), Bọ Cánh Cứng Cát (kính phi công + bình bầu).
- Hành động: Robot lắp đèn tín hiệu mô hình, Chị Lá chỉ đèn, Tí nảy vui, bướm bay nhẹ. Không chữ (biển người đi bộ chỉ pictogram, như keyframe).
- v1 LỖI (không nộp): camera zoom-in dần suốt 10s — 5,0s Bọ chỉ còn nửa người ở mép phải, 7,5s còn ~1/3, 9,5s Bọ gần như ra khỏi khung hoàn toàn, Chị Lá cũng bị cắt mép trái. Đã sinh lại v2 với lệnh camera đứng yên tuyệt đối.
- v2: camera đứng yên cả 10s, đủ 5 nhân vật ở cả 5 khung soi (0,5 / 2,5 / 5,0 / 7,5 / 9,5s).

### Cảnh 2 — Khỉ con định trèo cành cao & Sơn Dương con suýt trượt bờ suối — ĐẠT (v1)
- Nhân vật (4/4 cả 5 khung): Khỉ con (lông nâu + túi lá), Sơn Dương con (sừng cong + khăn đỏ), Chị Mây (vương miện cầu vồng, giơ tay dừng), Tí (giọt tròn, vẻ lo lắng).
- Hành động: Khỉ con trèo xuống khỏi cành từ từ, Sơn Dương con lùi xa khỏi mép đá rêu trơn bên suối, cô Mây giơ tay ra hiệu dừng, suối gợn nhẹ. Không chữ. Khung đứng yên.

### Cảnh 3 — Nhận biết các vùng 'Đèn Đỏ Nguy Hiểm' — ĐẠT (v1)
- Nhân vật (4/4 cả 5 khung): Chị Lá (da xanh nhạt + kẹp hoa bưởi, giơ 4 tấm thẻ hình), Cánh Cụt con (ĐẦU XÁM BÔNG + khăn xanh), Hoa Tulip, Rùa Biển con (mai xanh hoa văn + vòng san hô đỏ).
- Hành động: Chị Lá giơ thẻ hình, Cánh Cụt nghiêng đầu gật, Hoa Tulip đung đưa nhẹ, Rùa Biển gật chậm. Thẻ hình chỉ pictogram (ao, cầu thang, ổ điện, dao), không chữ. Khung đứng yên.
- Ghi chú: tóc Chị Lá trong keyframe Cảnh 3 đã khóa là kiểu búi lá (khác kiểu tóc xoăn Cảnh 1/5) — clip giữ đúng theo keyframe đã khóa của từng cảnh, không đổi.

### Cảnh 4 — Học quy tắc đèn tín hiệu & Nắm tay người lớn khi qua đường — ĐẠT (v1, có lưu ý)
- Nhân vật (4/4 cả 5 khung): Chị Mây (vương miện cầu vồng + khăn lụa, chỉ đèn xanh), Ngựa con (vằn đen trắng), Thỏ Ngọc (dây chuyền trăng lưỡi liềm + ủng bạc sao), Cây Đước [con] (dạng cây: thân gỗ, rễ chống, đầu lá, nón lá — KHÔNG mặt người).
- Hành động: Ngựa con và Thỏ Ngọc nắm tay nhau bước trên vạch kẻ trắng khi đèn xanh, Chị Mây chỉ đèn, Cây Đước vẫy cành lá. Không chữ.
- Lưu ý nhỏ: camera trôi nhẹ về phải/xuống trong ~2s cuối — 9,5s đèn giao thông bị cắt đỉnh khung, Cây Đước bị cụm hoa tiền cảnh che một phần thân dưới; cả 4 nhân vật vẫn nhìn rõ mặt và đủ nhận diện. Đã cân nhắc sinh lại nhưng giữ bản v1 vì nhân vật + hành động + thời lượng đều đạt, và lượt sinh video đã dùng hết 6 lượt cho phép trong ca này (C1 v1+v2, C2–C5 v1). Đạo diễn xem lại nếu muốn làm lại Cảnh 4.

### Cảnh 5 — Bác Rễ và Ông Mặt Trời đóng vai 'Cảnh sát giao thông tí hon' — ĐẠT (v1)
- Nhân vật (4/4 cả 5 khung): Bác Rễ (râu bạc dài + kính tròn + mũ điều phối xanh), Ông Mặt Trời (kính tròn + nơ vàng, tia nắng lấp lánh), Chị Lá (da xanh nhạt + tóc xoăn + kẹp hoa bưởi trắng), Bọ Cánh Cứng Cát (kính phi công + bình bầu).
- Hành động: Bác Rễ chỉ tay điều phối rồi chắp tay, Ông Mặt Trời mỉm cười, Chị Lá và Bọ gật đầu theo dõi. Không chữ. Khung đứng yên.

## Không làm trong ca này
- Cảnh 7: chưa khóa cuối — KHÔNG làm theo lệnh.
- Cảnh 6/8/9/10: do worker khác làm song song.
- Tập 11: KHÔNG sửa.

## Ghi chú kỹ thuật
- Clip gốc do công cụ sinh có kèm luồng audio (aac) — đã tách thành bản _CAM chỉ 1 luồng video bằng `ffmpeg -map 0:v -c copy`, ffprobe xác nhận câm hẳn.
- Bài học rút ra: lệnh "camera đứng yên tuyệt đối" phải ghi ngay từ lần sinh đầu — v1 Cảnh 1 (không ghi rõ) bị zoom-in cắt nhân vật; các cảnh sau ghi rõ đều giữ khung tốt. Cảnh 4 vẫn trôi nhẹ cuối clip dù đã ghi rõ — công cụ image-to-video vẫn có xu hướng trôi khung ở 2s cuối, cần soi riêng khung 9,5s.
- Số lượt sinh video trong ca: 6 lượt (C1 v1, C1 v2, C2 v1, C3 v1, C4 v1, C5 v1) — đúng giới hạn công cụ.
