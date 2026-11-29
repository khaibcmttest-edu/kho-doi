# BÁO CÁO RÁP PHIM TRỌN BỘ — TẬP 11 SINH CON "GIẤC NGỦ TRƯA NGOAN NGOÃN – BÉ NGỦ ĐÚNG GIỜ"

Ngày ráp: 29/11/2026. Theo lệnh Đạo diễn ca 14:12 ngày 29/11/2026 (KHÓA CUỐI keyframe Cảnh 10 v2).

## 1. Tình trạng trước khi ráp

- Lần ráp ca 14:49 đã chạy xong tới hết bước loudnorm (bản master v1) nhưng bị hủy do hết hạn cron khi đang nối film_full lần 2 — file `film_full.mp4` còn lại HỎNG (không có moov atom). Đã kiểm chứng: toàn bộ 10 `scene*_av.mp4` + `film_raw` + `film_sig` + `endcard` từ lần đó còn nguyên và đúng thời lượng, nên chỉ làm lại từ bước nối film_full.
- 2 điểm bản master v1 chưa đạt nên đã sửa trong script `build_tap11.py` trước khi ráp lại:
  1. **TP −1,19** (vượt trần −1,5) → đổi đích loudnorm pass 2 thành TP=−1,8 để trừ hao vượt đỉnh khi mã AAC.
  2. **Audio master 96 kHz** (loudnorm đẩy lên 192 kHz, AAC giữ 96 kHz) → thêm `aresample=48000` sau loudnorm.
  3. **Thumbnail lấy khung từ MASTER** (dính chữ ký góc phải trên) → đổi sang lấy khung giữa Cảnh 7 từ `scene07_av.mp4` (trước chữ ký), theo bài học tập mẫu: thumbnail của tập mẫu KHÔNG có chữ ký.

## 2. Thành phần phim (10/10)

- 8 clip sạch: Cảnh 2, 3, 4, 5, 6, 7, 8, 9 (Đạo diễn xác nhận 3 clip lượt 4 là clip sạch ca 13:42).
- Cảnh 1: keyframe v2 đã khóa cuối ca 12:42 (MD5 `6bfe491c56ad8d9198590921e533a93a`) → dựng đoạn bằng zoompan.
- Cảnh 10: keyframe v2 KHÓA CUỐI ca 14:12 (MD5 `70f4dfdf0493f277e45d1b91d0c5160b`) → dựng đoạn bằng zoompan.
- KHÔNG sinh thêm clip nào. Thoại: 27 line giọng mẫu bước (b), 2.428 ký tự. Nhạc nền chung 0.42 + ducking. Chữ ký góc phải trên suốt phim. Thẻ kết 10s đủ 4 dòng đúng mẫu.

## 3. File nộp

| File | Dung lượng | MD5 |
|---|---|---|
| Master `MUA3_TAP11_GIAC_NGU_TRUA_NGOAN_NGOAN_BE_NGU_DUNG_GIO_HOAN_CHINH_1080p_MAY_MASTER.mp4` | 87.496.559 byte | `414abf01f2f256ad505b9fba6d562ec0` |
| Phim ZIP `MUA3_TAP11_GIAC_NGU_TRUA_NGOAN_NGOAN_BE_NGU_DUNG_GIO_HOAN_CHINH_1080p_MAY.mp4` (1200k, trong ZIP) | 34.827.929 byte | `4a751804d30d574b7385e09730a2e3db` |
| Thumbnail `MUA3_TAP11_GIAC_NGU_TRUA_NGOAN_NGOAN_BE_NGU_DUNG_GIO_THUMBNAIL_MAY.jpg` | 238.954 byte | `c0d33880f7b4a02e0d6786d62c269482` |
| ZIP `MUA3_TAP11_GIAC_NGU_TRUA_NGOAN_NGOAN_BE_NGU_DUNG_GIO_2911_MAY.zip` (phim 1200k + thumbnail + animatic) | 34.934.015 byte | `021f109d06c78510187ed240d3672d06` |

- Release kho đội, tag `may-sinhcon-tap11-v1` (master + ZIP).
- Thời lượng phim: 216,014 giây (205,91s 10 cảnh + 10s thẻ kết), 1920×1080, 30fps.

## 4. Tự nghiệm thu 2 lớp — ĐẠT

### Lớp máy (trên master mới)
- Luồng: h264 1920×1080 30fps; audio AAC **48.000 Hz mono** (đã sửa xong lỗi 96 kHz).
- Loudnorm đo lại: **I = −15,66** (đích −15,5), **TP = −1,68** (≤ trần −1,5 — đã sửa xong lỗi −1,19), LRA = 13,30.
- freezedetect: chỉ 1 điểm đứng hình tại t = 205,833s = thẻ kết (ảnh tĩnh 10s, đúng mẫu). Không đứng hình ở 10 cảnh chính.
- silencedetect (noise −50dB, d = 2,5s): KHÔNG có khoảng lặng nào.
- volumedetect từng cảnh: cả 10 cảnh đều có tiếng, mean −15,4…−16,9 dB, max ≈ −1,8 dB — đồng đều.
- line_14 (C5, 91,35–100,01s): mean −15,1 dB — có tiếng. line_20 (C7, 133,40–143,40s): mean −14,3 dB — có tiếng.

### Lớp mắt
- Soi 10/10 khung giữa cảnh trên film_sig (t = 10/30/51/72/94/116/136/156/176/196s): nhân vật đúng khóa (đầu Cánh Cụt con XÁM ở C1/C7/C8/C9; Tí [con] tròn nhẵn không mầm ở C3/C7/C10; Chị Lá da xanh + mắt xanh lá; cô Mây mây trắng + vương miện cầu vồng), chữ ký góc phải trên suốt phim, không chữ lạ, không vạch xanh mép phải (chỉ số xanh ở C6 là lá cây trong cảnh).
- Cảnh 7 ăn tiền: đủ 12 nhân vật trong cùng 1 khung (10 bé gấp chăn + Chị Lá + cô Mây).
- Soi lại trên master: khung C7 giữa (t = 136s) + thẻ kết (t = 210s, đủ 4 dòng) — đạt.
- Thumbnail: 1280×720, đủ 3 dòng chữ (series + tên tập lớn + "Bé ngủ đúng giờ"), khung Cảnh 7 đủ 12 nhân vật, KHÔNG có chữ ký (đã sửa theo bài học tập mẫu).
- Ghi chú trung thực: phần nghe trọn phim thực hiện bằng đo máy từng cảnh (volumedetect + silencedetect + loudnorm) và soi khung từng cảnh, không phải nghe lại 216s bằng tai theo thời gian thực.

## 5. Còn chờ

Đạo diễn nghiệm thu bản này rồi trình Thầy duyệt đăng. Tập 12, 13 làm tiếp theo thứ tự sau khi Tập 11 xong; đến lượt Đạo diễn giao cụ thể từng tập.

— Mây, 29/11/2026
