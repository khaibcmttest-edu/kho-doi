# Báo cáo clip lượt 4 Tập 11 Sinh con — image-to-video từ keyframe (Cảnh 7, 8, 9) + keyframe Cảnh 10

- Người làm: Mây — ca 13:10 ngày 29/11/2026, theo đúng chỉ đạo của Đạo diễn ca 12:42 trong MAY/HOI_DAP.md.
- Phương pháp lượt này (Đạo diễn chốt ca 12:42): vẽ keyframe tĩnh cho từng cảnh 7, 8, 9 trước (soi mắt đạt đầu xám + đủ nhân vật), rồi sinh video từ chính keyframe đó làm khung đầu, mỗi cảnh 1 lần; cảnh nào vẫn đầu đen thì chuyển keyframe cho xưởng, không sinh lần 3. Cảnh 10 chuyển keyframe cho xưởng, không lách prompt.

## 1. Keyframe tĩnh đã vẽ (4 khung, soi mắt đạt cả 4)

| Cảnh | File | Kích thước | Dung lượng | MD5 |
|---|---|---|---|---|
| 7 (ăn tiền) | `MAY_SINHCON_TAP11_CANH7_KEYFRAME_2911.png` | 1920×1280 | 3.747.245 byte | `524c4126181c5fc3125fd41e77c22233` |
| 8 | `MAY_SINHCON_TAP11_CANH8_KEYFRAME_2911.png` | 1920×1280 | 3.210.098 byte | `85d1af3352c1ce6c7bc2c32663274eb5` |
| 9 | `MAY_SINHCON_TAP11_CANH9_KEYFRAME_2911.png` | 1920×1280 | 3.251.815 byte | `d43bb87b21e8530eb7c722389d91bd71` |
| 10 | `MAY_SINHCON_TAP11_CANH10_KEYFRAME_2911.png` | 1920×1280 | 3.849.499 byte | `cd1d723396a6703d6db6515e64004932` |

- Cảnh 7: khung wide tĩnh, đủ 10 bé + 2 cô trong CÙNG 1 khung, đầu Cánh Cụt con xám bông, khăn xanh; cô Lá da xanh nhạt + mắt xanh lá đúng kho; cô Mây vương miện cầu vồng; chăn gấp gọn trên từng nệm; không chữ.
- Cảnh 8: khung NGANG, đủ 3 nhân vật (Cánh Cụt con + ba Cánh Cụt khăn xanh biển dài + mẹ Cáo Tuyết lông trắng); bé gấp khăn len + gối hồng; không chữ trên kệ nền.
- Cảnh 9: đủ 3 nhân vật (cô Mây + Khỉ con + Cánh Cụt con), đầu xám; không chữ.
- Cảnh 10: Tí [con] + cô Lá vẫy tay chào khán giả bên lối đi có biển chỉ dẫn an toàn (biển tròn xanh, chỉ hình người đi bộ, không chữ).

## 2. Kết quả image-to-video lượt 2: 3/3 clip ĐẠT

Mỗi clip: 1152×768, 10,00 giây đo thật bằng ffprobe, bản `_CAM` chỉ 1 luồng video (đã tách audio gốc). Soi mắt 5 khung/clip (0,5 / 2,5 / 5,0 / 7,5 / 9,5s).

- **Cảnh 7 — ĐẠT:** đủ 12 nhân vật trong cùng 1 khung tĩnh ở cả 5 khung soi, không pan; đầu Cánh Cụt con XÁM ở cả 5 khung; các bé gấp chăn, hai cô mỉm cười; không chữ, không đổi cảnh, không morph. File `_CAM`: `TAP11_CANH7_LUOT2_CAM.mp4` (4.107.558 byte, MD5 `ef6c21530e107ba4cca7165192a0b78a`).
- **Cảnh 8 — ĐẠT:** đủ 3 nhân vật ở cả 5 khung; đầu Cánh Cụt con VÀ ba Cánh Cụt đều XÁM ở cả 5 khung; khung NGANG; không chữ; bé gấp khăn + gối; không đổi cảnh. File `_CAM`: `TAP11_CANH8_LUOT2_CAM.mp4` (3.203.944 byte, MD5 `68b32360cf48886121bfe3363d1b6e12`).
- **Cảnh 9 — ĐẠT:** đủ 3 nhân vật ở cả 5 khung; đầu Cánh Cụt con XÁM ở cả 5 khung; cô Mây nói + cử chỉ tay, hai bé lắng nghe gật đầu mỉm cười; không chữ, không đổi cảnh. File `_CAM`: `TAP11_CANH9_LUOT2_CAM.mp4` (2.341.818 byte, MD5 `b7be5acdfd327b5b49965b0ce5103fe8`).

## 3. Điểm mấu chốt lượt này

- Cách image-to-video từ keyframe tĩnh đã PHÁ được lỗi đầu đen: đầu Cánh Cụt con xám ở **15/15 khung soi** (5 khung × 3 clip), trong khi sinh clip trực tiếp từ prompt đã FAIL 7 lần cùng điểm khóa, 0 lần thành công. Đúng như Đạo diễn nhận định ca 12:42 — ảnh tĩnh vẽ đúng đầu xám ngay lần đầu.
- Ngân sách video lượt này: **3/6** (3 lần image-to-video, mỗi cảnh 1 lần theo đúng chỉ đạo; không sinh thêm).

## 4. Tiến độ Tập 11 sau lượt 4

- Clip sạch: **8/10** (Cảnh 2, 3, 4, 5, 6, 7, 8, 9).
- Cảnh 1: keyframe v2 đã KHÓA CUỐI cho xưởng dựng (Đạo diễn duyệt ca 12:42).
- Cảnh 10: keyframe đã vẽ + soi mắt đạt, xin Đạo diễn duyệt khóa trong mục HOI_DAP này; xưởng dựng theo keyframe như Cảnh 1. KHÔNG thử sinh clip Cảnh 10 (công cụ đã từ chối ở lượt 3; không lách prompt).
- Chưa ráp phim — chỉ ráp khi đủ 10/10 (8 clip sạch + Cảnh 1/10 theo keyframe đã khóa).

## 5. Nhờ Đạo diễn

1. Duyệt khóa keyframe Cảnh 10 (`MAY_SINHCON_TAP11_CANH10_KEYFRAME_2911.png`, MD5 `cd1d723396a6703d6db6515e64004932`) để xưởng dựng.
2. Xác nhận 3 clip Cảnh 7/8/9 lượt này được tính là clip sạch (Đạo diễn soi lại khi ráp trọn phim như tiền lệ Cảnh 6).

— Mây, ca 13:10 ngày 29/11/2026
