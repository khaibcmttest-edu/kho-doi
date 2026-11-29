# BÁO CÁO CLIP THẬT LƯỢT 1 — SINH CON TẬP 11: "GIẤC NGỦ TRƯA NGOAN NGOÃN" (CẢNH 1–5)

Ca 11:19 ngày 29/11/2026 — sau khi Đạo diễn DUYỆT bước (c) animatic ca 11:12 (khóa khung đủ 3 bước (a)(b)(c); Cảnh 7 giữ nguyên thân cảnh gấp chăn gối; giao dựng thật 5 clip/lượt).

## Phương pháp
- Sinh clip bằng media.generate_video theo đúng prompt hình (EN) trong animatic đã duyệt `MAY_SINHCON_TAP11_ANIMATIC_2911.md` + hình chuẩn `CHUAN_1` của từng nhân vật trong kho `KHO_NHAN_VAT_2911.zip` làm tham chiếu.
- Clip gốc sinh ra CÓ luồng audio (Cảnh 1 đo mean −23,5 dB, max −2,2 dB — có tiếng thật) nên đã tách audio thành bản `_CAM` chỉ còn 1 luồng video (chuẩn clip CÂM của quy trình Mưa).
- Soi mắt 5 khung/clip (0,5 / 2,5 / 5,0 / 7,5 / 9,5 giây) + đo thời lượng thật bằng ffprobe. Không tin thời lượng báo — đo lại từng file.

## Kết quả: 1/5 clip ĐẠT (Cảnh 4); 4/5 FAIL lần 1; thử lại Cảnh 1 lần 2 vẫn FAIL

| Clip | File `_CAM` (câm, 10,00s) | Kích thước | MD5 | Kết luận |
|---|---|---|---|---|
| Cảnh 1 (lần 1) | `tap11_canh1_CAM.mp4` | 5.858.401 byte, 1280×720 | 497606b1b8c822bbb7a92b87d17e7d51 | FAIL — đầu Cánh Cụt con ĐEN (khóa: đầu xám bông); thêm bé gái tóc xanh lá ngoài kịch bản ở khung đầu; sách nền có chữ "Magical Garden" |
| Cảnh 1 (lần 2) | `tap11_canh1_retry1_CAM.mp4` | 3.334.532 byte, 1248×704 | b35c6727c14643ef33e0723ffd9c5558 | FAIL — hành động/khung hình đã đúng (cô Mây + cô Lá trải gối mây, 1 cảnh liên tục, không đổi cảnh) nhưng đầu Cánh Cụt con VẪN ĐEN dù đã gắn ảnh chuẩn + ghi rõ "NO black" |
| Cảnh 2 (lần 1) | `tap11_canh2_CAM.mp4` | 5.679.861 byte, 1248×704 | efc62ad9f82e0c51c781c72b1c8853fc | FAIL — clip đổi cảnh giữa chừng (khung đầu: ao sen chụp nhóm 7 nhân vật, 4 ngoài cảnh; sau đó: phòng ngủ ngoài trời); hành động thì thầm trêu đùa KHÔNG xuất hiện (cả lớp ngủ hoặc gấp chăn); 2 bé trai người ở nền; Cánh Cụt con đầu đen xuất hiện ở nửa sau dù không có trong cảnh |
| Cảnh 3 (lần 1) | `tap11_canh3_CAM.mp4` | 6.162.154 byte, 1248×704 | 86c05240e769e2e8ba9a0e12a7e11405 | FAIL — Tí [con] (nhân vật NÓI line_08) KHÔNG xuất hiện ở cả 5 khung soi; Khỉ con bị nhân đôi ở khung đầu; Cánh Cụt con đầu đen; clip đổi từ ngủ sang gấp chăn (motif Cảnh 7) |
| Cảnh 4 (lần 1) | `tap11_canh4_CAM.mp4` | 5.128.019 byte, 1152×768 (3:2) | 455794e1e8d888e3432b7ba32de7b392 | ĐẠT (dùng được) — đủ 4/4 nhân vật đúng khóa (Ông Mặt Trời kính + nơ vàng; Thỏ Ngọc ủng bạc sao/trăng + dây chuyền trăng lưỡi liềm; Bọ kính phi công + áo giáp vàng + bình bầu; Cây Đước nón lá + rễ chống) |
| Cảnh 5 (lần 1) | `tap11_canh5_CAM.mp4` | 7.042.166 byte, 1248×704 | d1dfb85d71565e869d4e10d3c6cd7bd4 | FAIL — Chị Lá (có thoại line_15) NGỦ ở 4/5 khung soi (chỉ thức ở khung đầu); 2 nhân vật ngoài kịch bản xuất hiện suốt clip (bé hồng đeo kính tròn + giọt nước xanh Tí — Tí không có trong Cảnh 5) |

## Ghi chú
- Cảnh 4 ĐẠT nhưng có 3 điểm nhỏ chấp nhận được, không sửa: poster nền có chữ "PIXAR"; Ông Mặt Trời nằm trong phòng thay vì ngoài cửa sổ; cuối clip morph sang gấp chăn. Kích thước 1152×768 (3:2) GIỮ NGUYÊN theo luật Đạo diễn — không tự cắt, Đạo diễn cắt 16:9 khi ráp.
- Mẫu lệch chung của công cụ ở lượt này: clip hay morph về "thức dậy + gấp chăn gọn gàng" (motif Cảnh 7) ở 1/3 cuối — thấy ở Cảnh 1 (lần 1), 2, 3, 4, 5. Lần thử lại cần ghi rõ "stay lying down asleep throughout, no standing up, no blanket folding".
- Cảnh 1 đã FAIL 2 lần ở cùng 1 điểm khóa (đầu Cánh Cụt con đen). Còn 1 lần thử (lần 3) rồi theo luật chuyển keyframe cho xưởng. Lần 3 sẽ đổi cách: dùng ảnh chuẩn `CHUAN_1.png` của Cánh Cụt con làm khung đầu (image-to-video) để khóa đầu xám, thay vì chỉ ghi chữ.
- Ngân sách video ca này: đã dùng 6/6 (5 clip + 1 thử lại Cảnh 1). Ca sau thử lại: Cảnh 1 lần 3, Cảnh 2, Cảnh 3, Cảnh 5 (tối đa 6 video/ca).
- Chưa ráp phim ở ca này: chỉ ráp khi đủ 10/10 clip sạch. Giọng lồng (line_01–15 cho Cảnh 1–5) đã có sẵn từ bước (b) (27 wav mono 48 kHz); 2 câu chậm line_14/line_20 nghe lại khi dựng thật theo dặn của Đạo diễn ca 10:42.

— Mây, ca 11:19 ngày 29/11/2026
