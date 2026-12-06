# QA GIAI ĐOẠN C — SINH LẠI 5 CLIP ĐÃ DUYỆT TỚI CHUẨN KHÔNG TAY (06/12/2026)

Lệnh: 2 quyết định của Thầy sáng 06/12 (Đạo diễn ghi MAY/HOI_DAP.md) — phương án A lượt 4 keyframe
+ chốt dứt điểm KHÔNG TAY (commit 33d47228): 5 cảnh đã duyệt sinh lại tới khi đạt chuẩn không tay mới nộp.
Ngân sách: 6 video (5 lần đầu + tối đa 1 lần sinh lại). ĐÃ DÙNG 5/6 — 1 lượt còn lại KHÔNG DÙNG
(xem "Quyết định giữ lại lượt video cuối" ở cuối file).
Phương pháp QA: ffprobe + trích 3 khung 0,5s/5s/9,5s soi mắt + crop phóng to vùng Giun/Sâu + đo MAD
(qa_mad.py trong giai_doanB_clips/: 6 khoảng 1,5s, 320×180, thang xám).
Cách viết prompt mới lượt này: mô tả Giun/Sâu theo hướng "thân trơn không chi" (smooth limbless tube /
smooth limbless caterpillar, chỉ cử động bằng thân/miệng/đầu, tránh mọi động từ cần tay) thay cho câu cấm
trực tiếp "NO arms" của Giai đoạn B.

## Tập 1 C6 v2 — FAIL
- File: `TAP1_C6_v2_loi.mp4` (4.376.895 byte, MD5 ca13538121db9edf454a4468eb2dbff7), 1248×704, 10,00s, 24fps, 1 luồng video (đã strip audio).
- MAD trung vị 28,33 — chuyển động thật, không đứng hình.
- Đạt: bảng xanh TRỐNG cả 3 khung (lỗi chữ "Classroom 1A" ở 9,5s của v1 đã hết); đủ đúng 9 nhân vật; Tí mầm 2 lá, cúi chào chắp tay; Cô Giáo áo dài cười, vỗ tay khen; không trẻ người, không chữ/logo.
- **FAIL — Giun + Sâu đều mọc tay:** Giun 2 tay hồng nhỏ 2 bên thân từ 0,5s; Sâu 1 tay xanh 5s, 2 tay xanh chắp trước ngực 9,5s (crop phóng to xác nhận).
- Lỗi phụ: Giun mọc thêm 2 râu hồng có bi tròn ở 5s/9,5s.
- Prompt đã dùng: "smooth limbless tube... moves only by bending and swaying his body", "only tiny feet under his body... wiggling and bouncing in place", "Keep the green board completely blank the whole time".

## Tập 1 C8 v3 — FAIL
- File: `TAP1_C8_v3_loi.mp4` (5.354.960 byte, MD5 61a22e1545cb1af45e0d964f53cf9056), 1248×704, 10,00s, 24fps, 1 luồng video (đã strip audio).
- MAD trung vị 31,27 — chuyển động thật, không đứng hình.
- Đạt: lớp học + bảng trống đúng keyframe; Cô Giáo vỗ tay dẫn trò; Tí mầm 2 lá vỗ tay nhún nhảy; không hang động, không cờ, không Chị Lá, không trẻ người, không chữ/logo.
- **FAIL — Giun + Sâu đều mọc tay cả 3 khung:** 0,5s Giun 1 tay hồng + Sâu 2 tay xanh; 5s cả 2 đều 2 tay trước ngực; 9,5s Giun giơ 2 tay xòe rõ ngón, Sâu 2 tay chắp như vỗ tay (crop phóng to xác nhận).
- **FAIL thêm — camera zoom/drift cuối clip:** 9,5s khung zoom sát, Tí bị cắt nửa người bên trái, Mây bị cắt bên phải, **lá bắp cải xanh mất khỏi khung** (chỉ còn ở 0,5s/5s).
- Prompt đã dùng: "smooth limbless tube... bounces in place to the beat... that is how he joins the clapping, wiggling his whole body, only turning his head", "The camera stays still" (cả hai đều bị công cụ bỏ qua).

## Tập 3 C1 v2 — FAIL
- File: `TAP3_C1_v2_loi.mp4` (3.274.690 byte, MD5 f8d21848e60c569459ba99d5e37b8752), 1248×704, 10,00s, 24fps, 1 luồng video (đã strip audio).
- MAD trung vị 18,74 — chuyển động thật, không đứng hình.
- Đạt: bảng số 1–10 đúng thứ tự, trang trí trái cây giữ nguyên cả 3 khung; đủ 5 nhân vật; Cô Giáo chỉ bảng; Tí mầm 2 lá (0,5s); không trẻ người, không chữ/logo lạ.
- **FAIL — Giun + Sâu đều mọc tay cả 3 khung:** tay đặt trên bàn / chắp trước ngực / buông bên hông (crop phóng to xác nhận). **Giun mọc thêm 2 râu cả 3 khung** (keyframe Giun trơn không râu).
- Lỗi phụ: khung hình trôi dần (zoom/pan) — 9,5s Tí bị cắt ở góc dưới-trái, Mây bị cắt ở mép phải; mầm Tí không ổn định (5s 1 lá trôi gần thước Cô Giáo, đầu Tí trơn; 9,5s chỉ còn 1 lá); thước Cô Giáo biến mất ở 9,5s.
- Prompt đã dùng: "smooth limbless tube with no arms, no legs and no antennae... sits still on his chair, only his head turns and bobs", "keep their bodies OFF the desk surface and still".

## Tập 3 C2 v2 — CÔNG CỤ TỪ CHỐI, KHÔNG CÓ FILE
- Lượt sinh duy nhất đã dùng: `media.generate_video` 1 lần với keyframe đã duyệt `TAP3_CANH02_KEYFRAME_MOI.png` (MD5 e9fae295… khớp).
- Công cụ trả về lỗi `integrity_check_failed` (check `mango_guard_video`), không tạo file video nào. Không thể chạy ffprobe / trích khung / đo MAD.
- Không thử lại trong lượt này (đúng lệnh "ĐÚNG 1 VIDEO — không thử lại").
- Tiền lệ: Giai đoạn B, Tập 1 C8 v1 cũng bị từ chối y hệt, v2 với prompt viết lại đã sinh thành công — nên một lần sinh mới với prompt viết lại có khả năng qua được bước kiểm tra này (nhưng clip sinh ra vẫn đối mặt lỗi tay hệ thống như 8 clip đã sinh).
- Prompt đã dùng (để lượt sau không lặp nguyên văn): Sâu "tips the crayon box over by nudging it gently with his head and body... never reaches, never grabs, never holds and never points... The crayon box stays visible on the desk the whole time".

## Tập 6 C6 v2 — FAIL
- File: `TAP6_C6_v2_loi.mp4` (3.418.285 byte, MD5 823da68970426bd0cd0f55bf4ca04196), 1248×704, 10,00s, 24fps, 1 luồng video (đã strip audio).
- MAD trung vị 17,98 — chuyển động thật, không đứng hình.
- Đạt: Giun không tay cả 3 khung (crop phóng to xác nhận); đủ đúng 6 nhân vật; dây nhảy chùng trên đất suốt clip; Mây tay áp má ngạc nhiên; thỏ nền xa đứng yên; không trẻ người, không chữ/logo đọc được.
- **FAIL — Sâu mọc tay ở 9,5s:** 0,5s/5s sạch tay, 9,5s mọc 2 tay xanh nhỏ + 2 bàn tay nắm quai ba lô 2 bên ngực (crop phóng to xác nhận). Cách viết lại chỉ TRÌ HOÃN lỗi chứ không diệt được (v1: 5s 1 tay, 9,5s 2 tay; v2: 0,5s/5s sạch, 9,5s 2 tay).
- Lưu ý phụ (không tính FAIL): cuối clip tâm trạng toàn cảnh trôi sang buồn/cúi đầu (Tí không còn vẫy tay hô, Giun/Sâu nhắm mắt cúi đầu); Tí đeo cà vạt xanh NGẮN trong v2 (khác cà vạt dài của keyframe thay thế đã duyệt — lệch theo hướng đúng khóa nơ cài ngắn, không tính lỗi clip).
- Prompt đã dùng: mô tả chuyển động đã duyệt (MO_TA_CHUYEN_DONG_TAP6_C6.md) viết lại phần Sâu theo hướng "smooth limbless caterpillar... takes one small step back using only the tiny feet under his body".
- Đề xuất ghi lại cho lượt sau: tay Sâu mọc ra để NẮM QUAI BA LÔ ở tư thế cuối — cân nhắc bỏ ba lô khỏi Sâu trong keyframe, hoặc đổi công cụ sinh clip.

## KẾT LUẬN CHUNG — GIAI ĐOẠN C (CLIP)
- **0/5 clip đạt, 5/5 không đạt.** 4 clip FAIL cùng lỗi hệ thống mọc tay (Tập 1 C6 v2, C8 v3; Tập 3 C1 v2; Tập 6 C6 v2) + 1 clip bị từ chối (Tập 3 C2 v2).
- Cách viết prompt mới ("thân trơn không chi") **không diệt được lỗi tay**: công cụ giữ Sâu không tay được ~5s rồi tự thêm tay khi cần "cầm/nắm/vỗ tay" (Tập 6 C6 v2), hoặc thêm tay ngay từ 0,5s (Tập 1 C6 v2, Tập 3 C1 v2). Tổng cộng **9/9 clip đã sinh trong 2 giai đoạn (B: 5/5, C: 4/4) đều mọc tay** — đây là giới hạn của công cụ với 2 nhân vật không tay này, không còn là lỗi lẻ từng clip hay lỗi cách viết prompt.
- Điểm tích cực: keyframe + prompt bám đúng — bối cảnh, số nhân vật, hành động, đạo cụ đều đúng cả 3 khung; MAD trung vị 17,98–31,27 (chuyển động thật); lỗi chữ "Classroom 1A" của Tập 1 C6 v1 đã hết ở v2; Giun sạch tay cả 3 khung ở Tập 6 C6 v2.
- Lỗi phụ lẻ từng clip: zoom/drift cuối clip (Tập 1 C8 v3, Tập 3 C1 v2), Giun mọc râu (Tập 1 C6 v2, Tập 3 C1 v2), thước Cô Giáo biến mất (Tập 3 C1 v2), tâm trạng trôi sang buồn cuối clip (Tập 6 C6 v2).

## Quyết định giữ lại lượt video cuối
- Ngân sách lượt này 6 video, đã dùng 5 (4 clip sinh được + 1 clip bị từ chối). 1 lượt còn lại KHÔNG DÙNG trong lượt này.
- Lý do: cả 4 clip sinh được trong lượt này đều FAIL cùng lỗi tay hệ thống (9/9 clip 2 giai đoạn đều mọc tay); 1 lần sinh lại nữa gần như chắc chắn cho ra thêm 1 clip FAIL tay — không đổi được kết quả, chỉ tốn ngân sách. Lượt video còn lại giữ cho lượt sau khi Đạo diễn/Thầy quyết hướng mới (đổi công cụ / sửa khóa / chấp nhận tay / hướng khác).
- 4 file lỗi giữ local tại `luot4/clips/` (đã đổi tên `*_loi.mp4`), không nộp lên kho đội. Không ráp phim, không lồng tiếng trong lượt này.
