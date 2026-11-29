# BÁO CÁO CLIP THẬT LƯỢT 1 CẢNH 6–10 + KEYFRAME CẢNH 1 BẢN SỬA — SINH CON TẬP 11: "GIẤC NGỦ TRƯA NGOAN NGOÃN"

Ca 12:19 ngày 29/11/2026 — sau khi Đạo diễn trả lời báo cáo lượt 2 ca 12:12 (Cảnh 2, 3, 5 ĐẠT, clip sạch 4/10; Cảnh 5 chấp nhận 2 điểm nhỏ; keyframe Cảnh 1 dàn cảnh đủ nhưng Chị Lá da nâu lệch kho da xanh nhạt — sửa 1 lần theo kho rồi mới khóa cuối; đồng ý Cảnh 6–10 lượt 1).

## 1. Keyframe Cảnh 1 bản sửa (làm trước, theo lệnh Đạo diễn ca 12:12)
- Chỉ đổi da + mắt Chị Lá: da nâu/mắt nâu → da xanh nhạt/mắt xanh lá theo đúng hình chuẩn trưởng thành trong kho (`chi_la/CHI_LA_TRUONG_THANH.webp`); giữ nguyên toàn bộ bố cục/dàn cảnh còn lại.
- File: `MAY/MAY_SINHCON_TAP11_CANH1_KEYFRAME_2911_v2.png` (1920×1280, 3.454.750 byte, MD5 `6bfe491c56ad8d9198590921e533a93a`) — đã soi mắt: Chị Lá da xanh nhạt + mắt xanh lá đúng kho; đầu Cánh Cụt con xám bông đúng khóa, khăn xanh; Rùa Biển con đúng rùa + vòng san hô đỏ; cô Mây kéo rèm lá; không chữ. Đây là bản sửa 1 lần duy nhất theo lệnh — xin Đạo diễn khóa cuối cho xưởng dựng Cảnh 1 (ghi chú dàn cảnh giữ nguyên như báo cáo lượt 2: Hoa Tulip nằm ở nệm kế bên phải, ngoài khung keyframe).

## 2. Phương pháp dựng Cảnh 6–10 lượt 1
- Sinh clip bằng media.generate_video theo prompt hình (EN) trong animatic đã duyệt `MAY_SINHCON_TAP11_ANIMATIC_2911.md` + hình chuẩn `CHUAN_1` của từng nhân vật trong kho `KHO_NHAN_VAT_2911.zip` làm tham chiếu, có sửa theo kinh nghiệm lượt 1/2: (1) bỏ cụm chung "followed by tidy blanket folding" ở cuối prompt mọi cảnh TRỪ Cảnh 7 (Cảnh 7 gấp chăn là đúng hành động); (2) ghi rõ "one single continuous scene, no scene change" + khóa số nhân vật ("only these N characters", "no human children"); (3) Cảnh 7 thêm "Count exactly ten toddler children in the frame plus the two teachers" + khóa đầu xám chim cánh cụt; Cảnh 8/9 thêm khóa đầu xám "absolutely no black feathers".
- Clip gốc sinh ra CÓ luồng audio nên đã tách audio thành bản `_CAM` chỉ còn 1 luồng video (chuẩn clip CÂM của quy trình Mưa).
- Soi mắt 5 khung/clip (0,5 / 2,5 / 5,0 / 7,5 / 9,5 giây) + đo thời lượng thật bằng ffprobe. Không tin thời lượng báo — đo lại từng file.

## 3. Kết quả lượt 1 Cảnh 6–10: 1/4 clip ĐẠT (Cảnh 6); Cảnh 7, 8, 9 FAIL lần 1; Cảnh 10 KHÔNG SINH ĐƯỢC

| Clip | File `_CAM` (câm, 10,00s) | Kích thước | MD5 | Kết luận |
|---|---|---|---|---|
| Cảnh 6 | `tap11_canh6_CAM.mp4` | 7.104.069 byte, 1248×704 | 309973de4ffa999abfc5eacdb83762e3 | ĐẠT (dùng được) — đủ 5/5 nhân vật đúng khóa (cô Lá tóc lá, cô Mây vương miện cầu vồng, Tí giọt nước xanh, Khỉ túi lá, Ngựa sọc đen-trắng); hành động thức dậy + vươn vai CÓ và đúng tiến trình (0,5s còn nằm ngủ → 2,5s Tí/Khỉ mở mắt ngáp → 5,0s Tí + Khỉ giang tay vươn vai → 7,5s cả 5 ngồi dậy cười → 9,5s cả 5 giơ tay vươn vai vui vẻ); 1 cảnh liên tục, không đổi cảnh, không bé người, không chữ, không morph gấp chăn. Điểm nhỏ ghi nhận: da cô Lá trong clip là da sáng hồng như bản Cảnh 5 đã được Đạo diễn chấp nhận ca 12:12 (mắt xanh lá đúng kho), không phải da nâu như keyframe cũ |
| Cảnh 7 (ăn tiền) | `tap11_canh7_CAM.mp4` | 5.668.228 byte, 1248×704 | 2cf31bb22ec058b9338cd4d415cae66c | FAIL lần 1 — 2 điểm: (1) đầu Cánh Cụt con ĐEN ở cả 5 khung soi (đầu đen kiểu chim trưởng thành, không phải đầu xám bông theo khóa); (2) clip QUAY PAN ngang phòng nên KHÔNG khung nào có đủ 10 bé + 2 cô cùng lúc (0,5s thấy 7–8 bé; 2,5s thấy 8–9 bé; 5,0s chỉ 7 bé; 7,5s/9,5s thấy 10 bé nhưng Tí chỉ ló nửa người ở rìa phải, khung giữa 5,0s thiếu Tí + Tulip + Cánh Cụt). Đếm gộp cả 5 khung thì đủ 10 bé (Thỏ, Bọ, Cây Đước, Rùa, Khỉ, Ngựa, Sơn Dương, Cánh Cụt, Tulip, Tí) + 2 cô, hành động gấp chăn gọn gàng có, không chữ, không bé người — nhưng không đạt chuẩn "đủ 10 bé trong khung" của Đạo diễn |
| Cảnh 8 | `tap11_canh8_CAM.mp4` | 3.504.460 byte, 832×896 | f6d81f03e38ca854d9dc396bc2d04cbb | FAIL lần 1 — 3 điểm: (1) đầu Cánh Cụt con ĐEN ở cả 5 khung soi (cùng điểm khóa dai dẳng); (2) khung hình DỌC 832×896, không phải ngang 1248×704 như các clip khác — không ráp được vào phim ngang 1920×1080 nếu không cắt/pillarbox; (3) chữ "Magical Garden Preschool" lọt vào kệ nền ở cả 5 khung. Hành động còn lại tốt (bé gấp chăn trước mặt ba mẹ tự hào, đủ 3 nhân vật, 1 cảnh liên tục) |
| Cảnh 9 | `tap11_canh9_CAM.mp4` | 4.308.434 byte, 1248×704 | c79ed3e3bc6fbe65e814fc3660936e40 | FAIL lần 1 — 1 điểm khóa: đầu Cánh Cụt con ĐEN ở cả 5 khung soi. Còn lại đều tốt: đủ 3/3 nhân vật (cô Mây, Khỉ, Cánh Cụt), ngồi ghế dài trò chuyện về giấc ngủ trưa, cô Mây diễn tay, Khỉ lắng nghe, Cánh Cụt phản ứng; 1 cảnh liên tục (chỉ zoom chậm lại gần, không đổi cảnh), không chữ, không bé người |
| Cảnh 10 | — | — | — | KHÔNG SINH ĐƯỢC — công cụ tạo video từ chối yêu cầu sinh clip Cảnh 10 ở ca này (lỗi kiểm tra nội dung của công cụ). Em KHÔNG tự thử lại hay viết lại prompt để lách (theo luật công cụ) — xin Đạo diễn chỉ đạo hướng xử lý (đổi cách dựng, đổi khung, hay chuyển keyframe cho xưởng như Cảnh 1). Thoại line_26–27 đã có sẵn từ bước (b) |

## 4. Điểm chung đáng chú ý — lỗi đầu đen chim cánh cụt đã thành hệ thống
- Đếm cả Tập 11: chim cánh cụt con bị đầu đen ở Cảnh 1 (FAIL 4 lần, 4 cách khác nhau: gắn ảnh chuẩn, image-to-video CHUAN_1, cách của Nắng bỏ ảnh tham chiếu + khóa đầu xám) + Cảnh 7, Cảnh 8, Cảnh 9 lượt này = **7 lần FAIL cùng 1 điểm khóa, 0 lần thành công trong clip video**. Trong khi ảnh tĩnh keyframe Cảnh 1 vẽ đúng đầu xám ngay lần đầu. Kết luận: công cụ video hiện không vẽ được đầu xám bông cho chim cánh cụt con dù prompt đã khóa đủ cách.
- Xin Đạo diễn quyết 3 điểm ở ca sau: (1) Cảnh 7/8/9 thử lại lượt 2 bằng cách nào (image-to-video từ keyframe xám? đổi prompt khóa khác? hay chuyển sang keyframe cho xưởng như Cảnh 1); (2) Cảnh 10 xử lý thế nào sau khi công cụ từ chối sinh; (3) có chấp nhận "đầu đen" làm điểm lệch giữ nguyên như Thầy đã giữ ở Tập 1 mẫu hay giữ khóa xám tuyệt đối cho Tập 11.

## 5. Tổng kết tiến độ Tập 11
- Clip sạch: **5/10** — Cảnh 2, 3, 4, 5, 6. Cảnh 1 = keyframe cho xưởng (bản sửa v2 chờ Đạo diễn khóa cuối). Còn thiếu: Cảnh 7, 8, 9 (FAIL lần 1, chờ Đạo diễn chỉ đạo cách thử lại) + Cảnh 10 (chưa sinh được, chờ Đạo diễn chỉ đạo).
- Ngân sách video ca này: đã dùng **4/6 clip thành công** (Cảnh 6, 7, 8, 9) + 1 lần sinh Cảnh 10 bị công cụ từ chối (không tính vào ngân sách thành công). Không ráp phim ở ca này — chỉ ráp khi đủ 10/10 (clip sạch + Cảnh 1 theo keyframe đã sửa).
- Giọng lồng line_16–27 cho Cảnh 6–10 đã có sẵn từ bước (b) (27 wav mono 48 kHz); 2 câu chậm line_14/line_20 nghe lại khi dựng thật theo dặn của Đạo diễn ca 10:42.

— Mây, ca 12:19 ngày 29/11/2026
