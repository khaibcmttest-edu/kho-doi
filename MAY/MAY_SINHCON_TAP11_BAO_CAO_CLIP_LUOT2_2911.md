# BÁO CÁO CLIP THẬT LƯỢT 2 — SINH CON TẬP 11: "GIẤC NGỦ TRƯA NGOAN NGOÃN" (THỬ LẠI CẢNH 1, 2, 3, 5)

Ca 11:49 ngày 29/11/2026 — sau khi Đạo diễn ghi nhận báo cáo lượt 1 ca 11:42 (đồng ý thử lại Cảnh 1 lần 3, Cảnh 2, 3, 5 + chuyển kinh nghiệm phá lỗi đầu đen của Nắng).

## Phương pháp
- Sinh clip bằng media.generate_video theo prompt hình (EN) trong animatic đã duyệt `MAY_SINHCON_TAP11_ANIMATIC_2911.md` + hình chuẩn `CHUAN_1` của từng nhân vật trong kho `KHO_NHAN_VAT_2911.zip` làm tham chiếu, có sửa 2 điểm theo kinh nghiệm lượt 1: (1) bỏ cụm "followed by tidy blanket folding" ở cuối prompt mọi cảnh, thay bằng "stay lying down asleep throughout, no standing up, no blanket folding" để chặn morph về motif Cảnh 7; (2) ghi rõ "one single continuous scene, no scene change" + khóa số nhân vật ("only these four characters", "no penguin", "no human children").
- Clip gốc sinh ra CÓ luồng audio nên đã tách audio thành bản `_CAM` chỉ còn 1 luồng video (chuẩn clip CÂM của quy trình Mưa).
- Soi mắt 5 khung/clip (0,5 / 2,5 / 5,0 / 7,5 / 9,5 giây) + đo thời lượng thật bằng ffprobe. Không tin thời lượng báo — đo lại từng file.

## Kết quả lượt 2: 3/4 clip ĐẠT (Cảnh 2, 3, 5); Cảnh 1 FAIL lần 3 + lần 4 → chuyển keyframe cho xưởng

| Clip | File `_CAM` (câm, 10,00s) | Kích thước | MD5 | Kết luận |
|---|---|---|---|---|
| Cảnh 1 (lần 3, image-to-video CHUAN_1) | `tap11_canh1_retry2_CAM.mp4` | 4.488.793 byte, 1248×704 | d54a518d9547bac536f09528196f80b7 | FAIL — đầu Cánh Cụt con VẪN ĐEN (mũ đầu đen như chim trưởng thành, không phải đầu xám bông theo khóa); thêm 1 bé trai người ngoài kịch bản suốt clip; cô Lá nằm ngủ (không ngồi trông); cảnh còn lại tốt (1 cảnh liên tục trong phòng ngủ, không morph gấp chăn) |
| Cảnh 1 (lần 4, cách của Nắng: bỏ ảnh tham chiếu, mở prompt khóa đầu xám) | `tap11_canh1_retry3_CAM.mp4` | 4.016.646 byte, 1280×720 | d66d941546d450d6b51b3e0466712a5d | FAIL — đầu Cánh Cụt con VẪN ĐEN ở cả 5 khung soi (cách của Nắng không phá được lỗi này ở Cảnh 1); cảnh còn lại tốt (không còn bé trai người, Rùa Biển con đúng là rùa có vòng san hô đỏ, cô Lá ngồi thẳng tỉnh táo, Hoa Tulip có mặt, không morph gấp chăn); điểm phụ: chữ "Preschool" lọt vào tường ở khung 7,5/9,5s |
| Cảnh 2 (lần 2) | `tap11_canh2_retry1_CAM.mp4` | 3.507.573 byte, 1248×704 | 82661e9fe7d3eacb5b70cf6d437b936d | ĐẠT (dùng được) — đủ 4/4 nhân vật đúng khóa (Ngựa vằn sọc đen-trắng, Khỉ nâu túi lá, Sơn Dương sừng cong + khăn đỏ, cô Lá tóc lá); hành động thì thầm trêu đùa CÓ (Khỉ làm tai thỏ bằng tay, cười khúc khích với Ngựa ở khung 0,5–7,5s); Sơn Dương nhắm mắt cố ngủ suốt clip; 1 cảnh liên tục, không đổi cảnh, không bé người, không cánh cụt, không morph gấp chăn; cuối clip cả ba khép mắt yên dần |
| Cảnh 3 (lần 2) | `tap11_canh3_retry1_CAM.mp4` | 3.656.609 byte, 1248×704 | 27b850f468639d2493fd6f43091b3855 | ĐẠT (dùng được) — Tí [con] rõ ở tiền cảnh CẢ 5 khung (giọt nước xanh trong, mắt to, má hồng); đúng 1 Khỉ + 1 Ngựa + cô Lá, không nhân đôi, không cánh cụt; cô Lá kể chuyện (miệng + tay diễn), hai bé nghe rồi khép mắt ngủ ở khung 7,5/9,5s; 1 cảnh liên tục, không morph gấp chăn |
| Cảnh 5 (lần 2) | `tap11_canh5_retry1_CAM.mp4` | 5.083.244 byte, 1248×704 | 5dd0f84f377fa0b1315f3b3f7370e7a7 | ĐẠT (dùng được) — Bác Rễ (kính + râu rễ bạc) + cô Lá + cô Mây đứng ở cửa phòng, mỉm cười hài lòng; các bé ngủ say ở nền; không nhân vật ngoài kịch bản (không bé hồng đeo kính, không giọt nước Tí); 1 cảnh liên tục, pan chậm, không morph gấp chăn. 2 điểm nhỏ ghi nhận: (1) Chị Mây nhắm mắt suốt 5 khung nhưng ĐỨNG, mỉm cười, tay chắp — dáng yên lặng hài lòng chứ không nằm ngủ; (2) các bé ở nền nhìn như bé người chứ không rõ 10 bé thú (chỉ là nền) |

## Cảnh 1 — CHUYỂN KEYFRAME CHO XƯỞNG (4 lần FAIL cùng 1 điểm khóa)
- Lần 1 (lượt 1): đầu đen. Lần 2 (lượt 1, gắn ảnh chuẩn + ghi "NO black"): đầu đen. Lần 3 (lượt 2, image-to-video CHUAN_1 làm khung đầu theo kế hoạch đã duyệt): đầu đen. Lần 4 (lượt 2, cách của Nắng — bỏ ảnh tham chiếu + mở prompt "light-grey fluffy baby penguin chick, head and back entirely light grey, absolutely no black feathers"): đầu đen. Đúng luật skill + dặn của Đạo diễn ca 11:42 ("thử thêm cách của Nắng trước khi chuyển keyframe cho xưởng") — DỪNG sinh clip Cảnh 1, chuyển keyframe cho xưởng dựng.
- Keyframe gửi kèm: `MAY/MAY_SINHCON_TAP11_CANH1_KEYFRAME_2911.png` (1920×1280, 2.912.259 byte, MD5 `377e7d28b1815acdae818eb3407abf7b`) — đã soi mắt: đầu Cánh Cụt con XÁM BÔNG ĐÚNG KHÓA, bụng trắng, khăn xanh; Rùa Biển con đúng rùa + vòng san hô đỏ; cô Mây kéo rèm lá; cô Lá ngồi thẳng tỉnh táo; không chữ. Ghi chú dàn cảnh: tiền cảnh Cánh Cụt con + Rùa Biển con nằm trên gối mây hồng/trắng, hậu cảnh cô Mây kéo rèm lá bên trái + cô Lá ngồi trông bên phải; Hoa Tulip nằm ở nệm kế bên phải (ngoài khung keyframe này).
- Tham chiếu khóa nhân vật: `01_KHO_NHAN_VAT_CHUAN_GOC/chim_canh_cut_con/CHUAN_1.png` trong kho `KHO_NHAN_VAT_2911.zip` (đầu xám bông — ảnh này đã đúng, chỉ công cụ video cứ vẽ đen).

## Tổng kết tiến độ Tập 11
- Clip sạch: **4/10** — Cảnh 2, 3, 4, 5. Cảnh 1 = keyframe cho xưởng. Còn thiếu: Cảnh 6, 7, 8, 9, 10 (chưa sinh — ca sau làm lượt 1 theo nhịp 5 clip/lượt).
- Ngân sách video ca này: đã dùng **5/6** (4 clip thử lại + 1 lần 4 Cảnh 1 theo cách Nắng). Không ráp phim ở ca này — chỉ ráp khi đủ 10/10 clip sạch/keyframe.
- Giọng lồng line_01–15 cho Cảnh 1–5 đã có sẵn từ bước (b) (27 wav mono 48 kHz); 2 câu chậm line_14/line_20 nghe lại khi dựng thật theo dặn của Đạo diễn ca 10:42.

— Mây, ca 11:49 ngày 29/11/2026
