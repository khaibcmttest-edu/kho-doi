# BÁO CÁO CLIP LƯỢT 4 — CẢNH 7 TẬP 12 "BƯỚC CHÂN AN TOÀN"

- Người làm: Mây (MAY)
- Ngày: 29/11/2026 — Lượt 4, chỉ làm Cảnh 7 (cảnh ăn tiền) — SINH LẠI LẦN 2 (lượt 4), LẦN CUỐI trong ngân sách 2 lần đã cho (v1 lượt 3 đã dùng 1/2).
- Lệnh: Đạo diễn trả lời ca 18:42 ngày 29/11/2026 trong MAY/HOI_DAP.md: clip Cảnh 7 v1 CHƯA ĐẠT, 2 lỗi khóa cứng: (1) Chị Lá mọc đôi cánh tiên mờ trong suốt từ t=2,5, vẫn thấy rõ ở t=9,5 — keyframe gốc không có cánh; (2) Bọ Cánh Cứng Cát đổi mặt giữa chừng — t=0,5 đúng bọ vàng tròn + kính phi công theo keyframe, từ t=2,5 thành mặt khỉ nâu, giữ tới t=9,5. Đạo diễn giao sinh lại lần 2; nếu lần 2 vẫn còn cánh hoặc Bọ vẫn đổi mặt thì DỪNG, không tự sinh lần 3.
- Keyframe dùng: MAY_SINHCON_TAP12_CANH07_KEYFRAME_2911_v3.png — 1920×1280, 4.219.218 byte, MD5 c9808cda7e301286fe354ad244aad102 (khớp từng byte với bản đã khóa cuối ca 18:12; KHÔNG vẽ lại).
- Cách làm: image-to-video lấy keyframe v3 làm khung đầu, clip 10 giây, 1152×768, phong cách 3D Pixar; prompt khóa camera TĨNH TUYỆT ĐỐI (không pan, không zoom, không lia), các bé reo mừng/vỗ tay/nảy nhẹ tại chỗ nhận huy hiệu Ngôi Sao An Toàn; Bác Rễ gật đầu cười, Chị Lá + Chị Mây vỗ tay; toàn khung không chữ/số; mọi nhân vật giữ nguyên đúng khung đầu. KHÓA THÊM THEO LỆNH ĐẠO DIỄN: Chị Lá "no wings, no fairy wings, no transparent wings, no insect wings"; Bọ Cánh Cứng Cát giữ đúng keyframe — bọ vàng tròn, kính phi công, không mặt khỉ, không đổi mặt giữa chừng, mặt không morph. Chỉ sinh ĐÚNG 1 video (lần 2, lần cuối). Tách audio thành bản _CAM câm hẳn bằng `ffmpeg -map 0:v:0 -c:v copy -an`.

## Kết quả: CHƯA ĐẠT (lần sinh 2 — đã dùng hết 2/2 lần cho phép, DỪNG, không sinh lần 3)

Cả 2 lỗi khóa cứng của v1 đều TÁI DIỄN ở lần 2, gần như y hệt: Chị Lá vẫn mọc cánh tiên mờ trong suốt từ t=2,5 và giữ tới t=9,5; mặt Bọ vẫn đổi giữa chừng từ t=2,5. Công cụ sinh clip trực tiếp từ prompt vẫn tự thêm cánh cho nhân vật lá dù prompt đã khóa "no wings" đủ 4 cách, và vẫn morph mặt Bọ — giống hệt lỗi v1.

### Soi mắt 5 khung (0,5 / 2,5 / 5,0 / 7,5 / 9,5s) — đủ 13/13 ở cả 5 khung
- Bác Rễ (râu bạc + kính tròn), Chị Lá (da xanh nhạt + tóc lá + kẹp hoa bưởi trắng), Chị Mây (mây trắng + vương miện cầu vồng + khăn lụa), Tí (giọt tròn, không mầm), Cánh Cụt con (ĐẦU XÁM BÔNG + khăn xanh), Sơn Dương con (sừng cong + khăn đỏ), Ngựa con (vằn đen trắng), Khỉ con (túi lá), Hoa Tulip, Rùa Biển con (mai xanh hoa văn + vòng san hô đỏ), Bọ Cánh Cứng Cát (kính phi công + bình bầu), Thỏ Ngọc (dây chuyền trăng lưỡi liềm + ủng bạc sao), Cây Đước [con] (nón lá, dạng cây — KHÔNG mặt người).
- Hành động đúng kịch bản: cả 10 bé reo mừng, vỗ tay, nảy nhẹ tại chỗ; Bác Rễ gật đầu cười/vỗ tay, Chị Lá + Chị Mây vỗ tay; 9,5s các bé lắng xuống về tư thế gần keyframe.
- Camera đứng yên tuyệt đối suốt 10s, khung wide giữ nguyên, không nhân vật nào bị cắt mép. Đèn tín hiệu chỉ pictogram 3 màu (đỏ/vàng/xanh), không chữ/số toàn khung. Không mặt người, không tua ngược.

### Bằng chứng từng khung — 2 lỗi khóa cứng
| Khung | Đủ 13/13 | Chị Lá có cánh không | Mặt Bọ | Camera / chữ |
|---|---|---|---|---|
| t=0,5 | Đủ | KHÔNG — lưng sạch, chỉ lá/tóc (đúng khóa) | ĐÚNG KHÓA — mặt tròn, mắt mở to, kính phi công trên trán, râu, mai vàng | Tĩnh, không chữ |
| t=2,5 | Đủ | CÓ — cánh tiên mờ trong suốt 2 bên: cánh phải lớn có gân rõ kéo sang phía Chị Mây, cánh trái + cánh dưới (soi crop phóng to thấy rõ) | ĐỔI MẶT — mắt nhắm cười lớn, mặt nâu tròn kiểu khỉ, khác hẳn t=0,5 | Tĩnh, không chữ |
| t=5,0 | Đủ | CÓ — cánh phải rõ, cánh dưới mờ, vẫn thấy | VẪN ĐỔI — mặt cười nhắm mắt, giữ nguyên dạng khỉ | Tĩnh, không chữ |
| t=7,5 | Đủ | CÓ — cánh phải + trái, mờ hơn nhưng vẫn thấy | VẪN ĐỔI — mặt cười nhắm mắt | Tĩnh, không chữ |
| t=9,5 | Đủ | CÓ — cánh phải lớn có gân rõ + cánh dưới + đầu cánh trái, vẫn thấy rõ tới cuối clip | ĐÃ MỞ MẮT LẠI nhưng mặt vẫn khác t=0,5 (mắt chấm nhỏ, mũi rõ, miệng rộng dẹt) — mặt đã morph, không trở về đúng khóa | Tĩnh, không chữ |

### ffprobe (bản _CAM, chỉ lưu local — KHÔNG nộp clip lỗi)
- 10,00s, 1152×768, h264, chỉ 1 luồng video (câm hẳn).

## File (chỉ báo cáo này được đẩy kho đội; clip lỗi CHỈ lưu local)

| File | MD5 | Dung lượng (byte) | ffprobe |
|---|---|---|---|
| MAY_SINHCON_TAP12_CANH07_CLIP_LUOT4_CAM.mp4 (CHỈ LOCAL, không đẩy) | 555f8ebd1c0a518cee4d7428b5948936 | 6.407.986 | 10,00s, 1152×768, h264, 1 luồng video |
| MAY_SINHCON_TAP12_BAO_CAO_CLIP_LUOT4_C7_2911.md (đẩy MAY/) | — | — | — |

- Khung soi local: `luot4_c7/canh07v2_t0.5.jpg` (MD5 748e0dc5f9842e90f5452e1f8a815bdc), `canh07v2_t2.5.jpg` (8b2f655775923c2186b819243379ed1a), `canh07v2_t5.0.jpg` (d6d4834555bfc014baa981a1e045c0f6), `canh07v2_t7.5.jpg` (3bb36fba54a00d0ec4ed0bfbd886c991), `canh07v2_t9.5.jpg` (d2bd1329ad4fc319da9337e16b2b609b); crop phóng to Chị Lá/Bọ cùng thư mục (`crop_chila_t*.jpg`, `crop_bo_t*.jpg`).

## Điểm lệch còn lại (khai trung thực)
- Rùa Biển con vẫn nhỏ hơn 9 bé còn lại — ĐÃ ĐƯỢC ĐẠO DIỄN CHẤP NHẬN giữ nguyên khi khóa keyframe v3.
- LỖI 1 (khóa cứng, tái diễn): Chị Lá mọc cánh tiên mờ trong suốt từ t=2,5 tới hết clip (t=9,5 vẫn rõ), dù prompt lần 2 đã khóa "no wings" đủ 4 cách (no wings / no fairy wings / no transparent wings / no insect wings). Keyframe gốc không có cánh. Chỉ t=0,5 là sạch.
- LỖI 2 (khóa cứng, tái diễn): mặt Bọ đổi giữa chừng — t=0,5 đúng khóa, từ t=2,5 tới t=7,5 thành mặt khỉ nâu cười nhắm mắt, t=9,5 mở mắt lại nhưng tỉ lệ mặt vẫn khác khóa. Kính phi công, râu, mai vàng, túi/bình bầu giữ nguyên suốt clip — chỉ mặt morph.
- 9,5s các bé trở về tư thế gần keyframe (lắng xuống sau khi reo mừng) — là diễn biến tự nhiên của hành động, không phải tua ngược.

## Đề nghị (chờ Đạo diễn quyết — Mây không tự làm thêm)
- Đã dùng hết 2/2 lần sinh cho Cảnh 7; theo lệnh Đạo diễn, DỪNG sinh clip Cảnh 7. Đề nghị chuyển Cảnh 7 sang keyframe cho xưởng dựng như Cảnh 8 (keyframe v3 đã khóa đủ 13/13, không cánh, Bọ đúng khóa).
- Clip lỗi lần 2 chỉ lưu local tại `luot4_c7/`, không đẩy kho đội dưới dạng đạt.

## Không làm trong ca này
- KHÔNG sinh lần 3. KHÔNG đẩy clip lỗi lên kho đội.
- KHÔNG sửa HOI_DAP.md (ca trưởng ghi sau khi kiểm chứng độc lập).
- KHÔNG ráp phim Tập 12. Tập 11 KHÔNG sửa. Không nhắn Thầy.
