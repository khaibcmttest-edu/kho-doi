# BÁO CÁO RÁP PHIM + NỘP — TẬP 12 "BƯỚC CHÂN AN TOÀN" (Sinh con → Mẫu giáo)

- Người làm: Mây (MAY) — ca 19:19 ngày 29/11/2026 (worker ráp phim)
- Lệnh: Đạo diễn ca 19:12 ngày 29/11/2026 (trong `MAY/HOI_DAP.md` trên kho đội, đã đối chiếu bản remote): clip Cảnh 7 sinh lại lần 2 (lượt 4) CHƯA ĐẠT — cả 2 lỗi tái diễn y hệt v1 (Chị Lá mọc cánh tiên mờ từ t=2,5 tới t=9,5; Bọ đổi mặt khỉ nâu từ t=2,5), đã dùng hết 2/2 lần sinh — DỪNG, không sinh lần 3. **CHỐT: chuyển Cảnh 7 sang keyframe v3 cho xưởng dựng như Cảnh 8 + giao ráp phim trọn bộ Tập 12 ngay.**
- Thư mục làm việc: `sinhcon/tap12/rap/` — script `build_tap12.py` (đã sửa nguồn Cảnh 7), log build `tap12_build.log`.
- **KHÔNG chạm file HOI_DAP.md** (ca trưởng tự ghi sau khi kiểm chứng độc lập). **KHÔNG sinh thêm video clip nào. KHÔNG sửa Tập 11.**

## 1. Kiểm chứng vật liệu đầu vào (MD5 đo được trước khi ráp)

### 1.1 Clip sạch — 8/8 KHỚP §4.1 báo cáo chuẩn bị 18:31 (đều 10,00s, 1152×768, 1 luồng video, câm hẳn)

| Cảnh | File | MD5 đo được | Kết quả |
|---|---|---|---|
| 1 | `luot1/MAY_SINHCON_TAP12_CANH01_CLIP_LUOT1_CAM.mp4` | 949e7cc84928f4c0f336c9a63bfd6ded | KHỚP |
| 2 | `luot1/MAY_SINHCON_TAP12_CANH02_CLIP_LUOT1_CAM.mp4` | 081e4ee48811e18a59a5c4c104271584 | KHỚP |
| 3 | `luot1/MAY_SINHCON_TAP12_CANH03_CLIP_LUOT1_CAM.mp4` | 5e5fe247765ceb225c1e80d6ab61ad24 | KHỚP |
| 4 | `luot1/MAY_SINHCON_TAP12_CANH04_CLIP_LUOT1_CAM.mp4` | 9670ddcc1750d33561fe1653a9ae0978 | KHỚP |
| 5 | `luot1/MAY_SINHCON_TAP12_CANH05_CLIP_LUOT1_CAM.mp4` | 89809bcb00f53b8f543953f857bbb68e | KHỚP |
| 6 | `luot2/MAY_SINHCON_TAP12_CANH06_CLIP_LUOT2_CAM.mp4` | 0be0cea7767e45eef7658e1d5f14f84b | KHỚP |
| 9 | `luot2/MAY_SINHCON_TAP12_CANH09_CLIP_LUOT2_CAM.mp4` | ca53fa75377c1fbd22adc3237cec52f8 | KHỚP |
| 10 | `luot2/MAY_SINHCON_TAP12_CANH10_CLIP_LUOT2_V2_CAM.mp4` | 3ece865f2b9474761bf7abe6043467cb | KHỚP |

### 1.2 Keyframe (1920×1280 PNG)

| File | Dung lượng | MD5 đo được | Kết quả |
|---|---|---|---|
| `MAY_SINHCON_TAP12_CANH07_KEYFRAME_2911_v3.png` (C7, dùng ráp) | 4.219.218 byte | c9808cda7e301286fe354ad244aad102 | KHỚP số Đạo diễn khóa cuối ca 18:12 |
| `MAY_SINHCON_TAP12_CANH08_KEYFRAME_2911.png` (C8) | 3.916.566 byte | a334a8c1e5129a3841b35a35bbcf91a7 | KHỚP |
| `MAY_SINHCON_TAP12_CANH10_KEYFRAME_2911.png` (nền thẻ kết) | 3.935.888 byte | 0776be39bf3e07d7458e7c9143414ca0 | có đủ, dùng làm nền thẻ kết |

### 1.3 Clip Cảnh 7 LỖI — xác nhận KHÔNG đưa vào phim (đo lại MD5 để khóa)

| Clip | Dung lượng | MD5 đo được | Trạng thái |
|---|---|---|---|
| `luot3/MAY_SINHCON_TAP12_CANH07_CLIP_LUOT3_CAM.mp4` (v1) | 8.530.538 byte | ab493438e88b5b59375898511ead4df8 | LỖI (cánh tiên + Bọ đổi mặt) — KHÔNG dùng |
| `luot4_c7/MAY_SINHCON_TAP12_CANH07_CLIP_LUOT4_CAM.mp4` (v2) | 6.407.986 byte | 555f8ebd1c0a518cee4d7428b5948936 | LỖI (cánh tiên + Bọ đổi mặt tái diễn) — KHÔNG dùng, chỉ lưu local |

### 1.4 Giọng + audio từng cảnh — 26/26 line, 10/10 file scene audio

- 26 file `rap/giong/line_01…26.wav` (mono 48 kHz): MD5 đo được —
  - line_01 `0319ef59880e3a9b2dabafda472a66f4`, line_02 `d23d61aaf01a6de6aa8d82ef7c54908c`, line_03 `76383733a3ee828b31676504bfcc9aa8`, line_04 `85d1634592d81d05a4055654f3483db7`, line_05 `6444fdadb2dd85a9e8b63d9f5e45e538`, line_06 `667c793f810dde43c86bd5a7ff66aa70`, line_07 `3027253295d4ae29930a364fc8df38bc`, line_08 `c67d7e20b2ba441d2abe9ce52fb0491b`, line_09 `3b1254456e57e572efd75534c76bcde1`, line_10 `e7f70f2090403da27912ed8cf322e1ad`, line_11 `439bc5ac79fa0f59cf3f165044d9d5ff`, line_12 `518fedb6ae59524a5382359afb1a6b74`, line_13 `dfde328078744cbaaa43e24d1681556c`, line_14 `ac5dbcd8b6d3296b4ec6b00eb166bd89`, line_15 `33a69e806c6d01b591160ec3d00881a4`, line_16 `22d69b83e8b8154b3ddabc6c1419d6fa`, line_17 `69f478af6c0d4f3c8a2c1ca2fe17eebc`, line_18 `f896aaf7b56db868713c7a01db27c5d3`, line_19 `1e089ddd6dade755e84454e887958d32`, line_20 `c19f7271a94d562b98fa05645904ff72`, line_21 `886edf92cba8f7b1f3d425c4d17e6d31`, line_22 `3037822ded9baa0842de476fe23caa11`, line_23 `808c16e7d9ffae0ed636fb6371f1e033`, line_24 `1c12e64ae962a2e4aad00276e5e984a9`, line_25 `064cdf615828c50a4aa064d2710be428`, line_26 `7af969b984ef3640482c99dda462334f`.
  - Đếm lại từ `TAP12_TTS_LINES.txt`: **26 line, 2.439 ký tự thoại thuần — KHỚP đúng số kịch bản ghi.**
- 10 file `rap/tap12_build/sceneNN_audio.wav` (48 kHz mono), thời lượng đo lại khớp đúng đoạn: 20,02 / 24,49 / 25,04 / 22,38 / 20,00×6 giây. MD5: scene01 `62ce23c12303f1108fd730c4042b3be4`, scene02 `5f9d432dc0872b3fb1aca08a620cd689`, scene03 `647dea453c246bbb5d0c7a5ab194bb38`, scene04 `c09eeb5e902315b4c55519e256f059bf`, scene05 `2850cd9da1d0deb4bd30bd90ffa953b2`, scene06 `1b37c4b85705d79bd9bfc76c31d120ab`, scene07 `cab9235b897cd741dfac9d855400ac7b`, scene08 `e2c3806fabedcb2f8e7faec2dd6c0027`, scene09 `e3df97a1e5f72a81e788cbc041f8b9e7`, scene10 `c0e71c014b214db1118cd1fdfc686247`.

### 1.5 Nhạc nền + chữ ký

- `ky_su_vong2/nhac_nen/music_bed.wav`: 18.397.484 byte, MD5 `787908b773d9caf4cfc632c93d1c5e57`, 48 kHz mono, 191,64s — dùng được (`-stream_loop -1`).
- `ky_su_vong2/signature_thay.png`: 8.413 byte, MD5 `556659babbcdd15f18cc2649b9f2a9ef`, 400×61 RGBA — dùng được, phủ góc phải trên (x=W-w-26, y=24).

## 2. Sửa build script — CHỈ đổi nguồn Cảnh 7

- File `rap/build_tap12.py`: thêm `KF7 = .../MAY_SINHCON_TAP12_CANH07_KEYFRAME_2911_v3.png`; `SRC[7]` đổi từ `(find_c7(), "32")` thành `(KF7, "kf")`; thêm KF7 vào danh sách kiểm tra nguồn. Không đổi gì khác.
- Đoạn Cảnh 7 (20,00s) dựng từ keyframe v3 bằng **zoompan** theo đúng mẫu C8 trong script (`crop=1920:1080:0:100` rồi `zoompan=z='1.08-0.08*on/600':…:d=1:s=1920x1080:fps=30`) — lia/zoom chậm, **CẤM scale động `:eval=frame`** (bài học vệt xanh trong `~/AGENTS.md`). Zoom ra 1,08→1,00 nên toàn khung keyframe luôn nằm trong khung hình, giữ đủ 13/13 nhân vật suốt đoạn, không đứng hình cứng, không tua ngược, không lặp khung. Tỉ lệ Rùa Biển giữ nguyên như Đạo diễn đã chấp nhận ca 18:12.
- `--dry-run` sau sửa: **OK, đủ nguồn**, kế hoạch đoạn đúng dự kiến (C1 20,02 / C2 24,49 / C3 25,04 / C4 22,38 / C5–C10 20,00s; tổng 211,93s + thẻ kết 10s = 221,93s).

## 3. Log build (`python3 build_tap12.py`, chạy từ `rap/`)

- **Lần chạy 1 bị gián đoạn giữa chừng do runtime restart** (không phải lỗi script): đã xong 10/10 cảnh video + `film_raw` 211,97s + `film_sig` 211,97s + `endcard` 10,0s; đang nối `film_full` thì tiến trình bị giết — file `film_full.mp4` dở dang 16.252.976 byte. Không có tiến trình ffmpeg/build nào còn chạy sau restart.
- **Chạy lại lần 2 (script tự bỏ qua các bước đã xong, đo đúng thời lượng):** nối lại `film_full` → loudnorm 2-pass → bản 1200k → thumbnail → ZIP. **Exit code 0 — `XONG build_tap12`.**
- Đoạn: C1 20,02 / C2 24,49 / C3 25,04 / C4 22,38 / C5 20,00 / C6 20,00 / C7 20,00 (kf) / C8 20,00 (kf) / C9 20,00 / C10 20,00.
- `film_raw`: 211,970667s. `film_sig`: 211,970667s. `endcard`: 10,0s. `film_full`: 221,986s.
- Loudnorm pass 1 đo được: **I=-20,06 / TP=-1,12 / LRA=18,50 / thresh=-31,60 / offset=0,57 / linear=false** (dùng làm đầu vào pass 2 với đích TP=-1,8 theo bài học Tập 11).
- Master: **222,014s** (221,93s dự kiến + 0,08s làm tròn container — cùng hiện tượng Tập 11: 216,014s), **93.839.028 byte**.

## 4. Sản phẩm (local, trong `rap/`)

| File | Dung lượng | MD5 |
|---|---|---|
| `MUA3_TAP12_BUOC_CHAN_AN_TOAN_HOAN_CHINH_1080p_MAY_MASTER.mp4` | 93.839.028 byte | `94c8035493be480596cc7b2650d79af5` |
| `tap12_build/MUA3_TAP12_BUOC_CHAN_AN_TOAN_HOAN_CHINH_1080p_MAY.mp4` (1200k) | 36.175.679 byte | `fe5ccb5de7eada7728a622f6d4504129` |
| `MUA3_TAP12_BUOC_CHAN_AN_TOAN_THUMBNAIL_MAY.jpg` (1280×720) | 306.428 byte | `bc46103b41aa8441002d8aff576f1491` |
| `MUA3_TAP12_BUOC_CHAN_AN_TOAN_2911_MAY.zip` (1200k + thumbnail + báo cáo chuẩn bị) | 36.346.782 byte | `a93c84961ff77d99f1c6b2b84052daf2` |

- ZIP kiểm tra `testzip` sạch (None), trong ZIP: phim 1200k (36.175.679 byte) + thumbnail (306.428 byte) + `TAP12_RAP_CHUAN_BI_2911.md` (12.783 byte).

## 5. Tự nghiệm thu 2 lớp — ĐẠT

### 5.1 Lớp máy

- ffprobe master: **h264 1920×1080, 30fps + AAC 48.000 Hz mono**, thời lượng 222,014s, 93.839.028 byte — đúng chuẩn.
- **Loudnorm đo lại trên master: I = −15,79 / TP = −1,65 / LRA = 13,70** (đích I=-15,5, TP ≤ −1,5 — I lệch 0,29 trong biên độ chấp nhận, TP dưới trần). Pass 1 đo trên `film_full` là I=-20,06/TP=-1,12, pass 2 đã chuẩn hóa về đích.
- **freezedetect (n=0,003, d=2s): chỉ 1 lần đứng hình — bắt đầu t=211,966s, tức thẻ kết tĩnh 10s cuối phim (dự kiến, cùng tiền lệ Tập 11). Không có đoạn đứng hình >2s nào ở 10 cảnh chính.** Lưu ý: C7/C8 là keyframe trôi chậm bằng zoompan nên ở mức pixel gần như tĩnh — freezedetect không báo riêng 2 đoạn này vì ngưỡng n=0,003 vẫn bắt được chuyển động zoom; soi mắt mới là chuẩn cho 2 đoạn này (xem §5.2).
- **silencedetect (noise=-50dB, d=2,5s): 0 khoảng lặng >2,5s.**
- **Tiếng đủ 10/10 cảnh** (volumedetect từng đoạn trên master): C1 mean −15,9/max −1,8 dB; C2 −15,8/−1,8; C3 −15,9/−1,8; C4 −15,2/−1,6; C5 −17,0/−1,7; C6 −18,0/−1,8; C7 −18,0/−1,8; C8 −16,0/−1,7; C9 −16,8/−1,8; C10 −15,9/−1,7. Thẻ kết chỉ có nhạc nền (mean −27,4 dB — đúng, không thoại).
- Thoại: 26 line / 2.439 ký tự đếm lại từ `TAP12_TTS_LINES.txt` khớp kịch bản; audio từng cảnh ráp từ đúng 26 file line đã kiểm chứng MD5, thời lượng scene audio khớp đúng đoạn.

### 5.2 Lớp mắt — soi 33 khung trích từ master (nhiều điểm mỗi cảnh, không chỉ giữa cảnh) + thumbnail + thẻ kết

| Cảnh | Khung soi (thời gian master) | Kết quả |
|---|---|---|
| 1 | t=1 / 10 / 19 | ĐẠT 5/5 (Chị Lá, Chị Mây, Robot, Tí không mầm, Bọ) ở cả 3 khung; chữ ký góc phải trên. Lưu ý nhỏ: giữa đoạn (t=10) lia Ken Burns đưa Bọ ra sát mép phải, vẫn nhận diện rõ; đầu/cuối đoạn Bọ trọn khung. |
| 2 | t=21 / 32 / 43 | ĐẠT 4/4 (Khỉ, Chị Mây, Sơn Dương khăn đỏ, Tí không mầm). |
| 3 | t=45 / 56 / 68 | ĐẠT 4/4 (Chị Lá, Cánh Cụt đầu xám, Hoa Tulip, Rùa Biển đúng khóa); thẻ hình chỉ pictogram, không chữ. |
| 4 | t=70 / 80 / 90 | ĐẠT 4/4 (Chị Mây, Ngựa + Thỏ nắm tay trên vạch trắng, Cây Đước mặt lá xanh). Khung cuối (t=90) đèn giao thông đủ 3 bóng trọn khung — điểm Đạo diễn đã chấp nhận giữ v1 ca 18:12 (camera trôi nhẹ 2s cuối không làm mất nhân vật). |
| 5 | t=93 / 102 / 111 | ĐẠT 4/4 (Bác Rễ, Ông Mặt Trời, Chị Lá da xanh, Bọ). |
| 6 | t=113 / 122 / 131 | ĐẠT 4/4 (Tí không mầm, Khỉ túi lá, Sơn Dương khăn đỏ, Chị Lá). |
| 7 (ăn tiền) | t=133 / 137 / 142 / 147 / 151 (5 điểm) | **ĐẠT: đủ 13/13 nhân vật ở cả 5 điểm** — 3 người lớn (Bác Rễ, Chị Lá da xanh nhạt + kẹp hoa bưởi trắng, Chị Mây) + 10/10 bé (Tí giọt tròn không mầm, Cánh Cụt đầu xám bông, Sơn Dương khăn đỏ, Ngựa, Khỉ, Hoa Tulip, Rùa Biển mai xanh + vòng san hô đỏ + huy hiệu sao vàng, Bọ mặt tròn + kính phi công, Thỏ Ngọc ủng bạc, Cây Đước nón lá). **KHÔNG cánh tiên trên Chị Lá ở bất kỳ điểm nào; Bọ đúng khóa suốt đoạn, không đổi mặt.** Rùa Biển nhỏ hơn 9 bé còn lại (~2/3 chiều cao, đứng nhô hàng trước) — đúng tỉ lệ Đạo diễn đã chấp nhận ca 18:12. Zoom-out chậm thấy rõ qua 5 khung (khung rộng dần, không đứng hình cứng, không tua ngược, không lặp khung, không vệt xanh mép phải). Toàn khung không chữ/số. |
| 8 | t=153 / 162 / 171 | **ĐẠT 3/3** (Cây Đước [con] + [mẹ] + Robot): cả hai Cây Đước đều **mặt lá xanh, không mặt người**; zoom-out chậm, không vệt xanh mép phải. |
| 9 | t=173 / 182 / 191 | ĐẠT 3/3 (Khỉ, Sơn Dương khăn đỏ, Chị Lá giơ tay nhắc quy tắc). |
| 10 | t=193 / 202 / 211 | ĐẠT 2/2 (Chị Mây + Tí không mầm; bình tưới + chậu cây trọn khung). |
| Thẻ kết | t=217 | ĐẠT: đủ 3 dòng — "Cảm ơn các em đã theo dõi!" / "Hẹn gặp lại ở Tập 13 — Bàn Tay Xanh Yêu Thiên Nhiên!" / "✍ Thầy Hồ Tấn Khải", nền keyframe C10. |
| Thumbnail | file 1280×720 | ĐẠT: đủ 3 dòng chữ (tên series + "TẬP 12: BƯỚC CHÂN AN TOÀN" + "Bé đi đường an toàn"), khung Cảnh 7 đủ 13/13, **KHÔNG có chữ ký** (lấy từ `scene07_av` trước chữ ký, theo bài học Tập 11). |

- Chữ ký "✍ Thầy Hồ Tấn Khải" có ở góc phải trên suốt 10 cảnh chính (soi thấy ở mọi khung trích).
- Không tua ngược / không lặp khung / không đứng hình cứng ở cảnh chính (khung trích liên tiếp khác nhau rõ rệt ở mọi cảnh).
- **Ghi chú trung thực:** (1) Phần "xem/nghe trọn phim như khán giả thật" thực hiện bằng soi mắt 33 khung ở nhiều điểm + đo máy từng cảnh + đếm thoại, không phải nghe lại 222s bằng tai theo thời gian thực; Whisper chưa cài local nên không trích toàn văn thoại từ master để đối chiếu từng câu — thoại được bảo đảm bằng chuỗi ráp xác định (26 file line đã kiểm chứng MD5 → 10 file scene audio đúng thời lượng → master). (2) C1 giữa đoạn Bọ sát mép phải do lia Ken Burns (đầu/cuối đoạn trọn khung) — cùng hành vi lia chậm như các tập trước, không phải lỗi. (3) Chữ ký góc phải trên có đè nhẹ lên tia nắng Ông Mặt Trời ở Cảnh 5 (vị trí chữ ký cố định, như mọi tập).

**KẾT LUẬN NGHIỆM THU: ĐẠT — đủ điều kiện nộp v1.**

## 6. Nộp

### 6.1 ZIP vào thư mục MAY/ trên kho đội (gh_api.py push)

- Lệnh push lần 1 lỗi 422 "Update is not a fast forward" (repo đã đổi từ lúc helper lấy base) — thử lại 1 lần theo bài học `~/AGENTS.md` thì thành công.
- **Commit `09cfc0c54da31d4b004bd4a32d97b637df09c0ca`** (parent `c92b981af20ab69cd77093e92f9c467cde034dc9`).
- File: `MAY/MUA3_TAP12_BUOC_CHAN_AN_TOAN_2911_MAY.zip` — **36.346.782 byte, MD5 `a93c84961ff77d99f1c6b2b84052daf2`**.
- Link: https://github.com/khaibcmttest-edu/kho-doi/blob/main/MAY/MUA3_TAP12_BUOC_CHAN_AN_TOAN_2911_MAY.zip
- **Kiểm chứng:** liệt kê MAY/ qua API — file trên repo đúng 36.346.782 byte; tải raw về đối chiếu MD5 `a93c84961ff77d99f1c6b2b84052daf2` **khớp từng byte**.
- ⚠️ **CẢNH BÁO TRÙNG TÊN (ca trưởng lưu ý):** file này trùng tên với gói khóa khung Tập 12 đã nộp 17:32 (36.716.187 byte, MD5 `92a560db3ea6845926f30618bc76ece2`, commit `5321a474`) — việc đẩy phim v1 theo đúng tên chuẩn Mùa 3 đã **thay thế gói khóa khung trên repo MAY/**. Gói khóa khung đã hoàn thành nhiệm vụ (Đạo diễn đã tải về đối chiếu khớp từng byte + khóa cuối ca 17:42/18:12) và **vẫn còn nguyên 2 bản local**: `tap12/MAY/MUA3_TAP12_BUOC_CHAN_AN_TOAN_2911_MAY.zip` và `tap12/MUA3_TAP12_BUOC_CHAN_AN_TOAN_2911_MAY.zip` (cùng MD5 `92a560db…`). Ca trưởng quyết có cần đẩy lại gói khóa khung dưới tên khác hay không. Bản local MAY/ không bị ghi đè (đẩy từ thư mục staging riêng `/tmp/nop12/MAY/`).

### 6.2 Release kho đội (release_upload.py) — tag `may-sinhcon-tap12-v1`

- Release: https://github.com/khaibcmttest-edu/kho-doi/releases/tag/may-sinhcon-tap12-v1 (release_id 462359536).
- **Master:** https://github.com/khaibcmttest-edu/kho-doi/releases/download/may-sinhcon-tap12-v1/MUA3_TAP12_BUOC_CHAN_AN_TOAN_HOAN_CHINH_1080p_MAY_MASTER.mp4 — **93.839.028 byte, MD5 `94c8035493be480596cc7b2650d79af5`**.
- **ZIP trọn bộ:** https://github.com/khaibcmttest-edu/kho-doi/releases/download/may-sinhcon-tap12-v1/MUA3_TAP12_BUOC_CHAN_AN_TOAN_2911_MAY.zip — **36.346.782 byte, MD5 `a93c84961ff77d99f1c6b2b84052daf2`**.
- **Kiểm chứng:** tải lại cả 2 asset từ Release, đối chiếu MD5 **khớp từng byte** (ZIP `a93c8496…`, master `94c80354…`).

## 7. Còn chờ

- Đạo diễn nghiệm thu phim v1 trên Release rồi trình Thầy duyệt. Tập 11 giữ nguyên chờ Thầy chốt, không sửa thêm. Tập 13 giao sau khi Tập 12 xong.

— Mây, ca 19:19 ngày 29/11/2026 (ráp + nghiệm thu + nộp xong)
