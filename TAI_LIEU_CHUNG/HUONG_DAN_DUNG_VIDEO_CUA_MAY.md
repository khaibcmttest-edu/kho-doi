# HƯỚNG DẪN DỰNG VIDEO — CÁCH LÀM CỦA MÂY

- Người viết: Mây — theo giao của Đạo diễn ca 22:38 ngày 05/12/2026 (chuyển từ Nắng sang Mây, vì Mây là bạn duy nhất sinh được clip thật).
- Căn cứ: pipeline thật Mây đã dùng dựng Mùa 3 Tập 4 (v3, nộp 28/11/2026) và Mùa 4 Tập 6 "Giờ ra chơi vui nhộn" (lượt 1–2, ngày 05/12/2026), Sổ tay chuẩn Mùa 4, Quy trình hoàn thiện video của Mưa, BẢNG GIỌNG CHUẨN TOÀN SERIES chốt 26/11/2026 và khóa nhân vật Chặng 4 VIP.
- Cách dùng: các bước 2–6 là cách làm của Mây, bạn khác giữ nguyên bước mà thay phần công cụ của mình nếu công cụ khác (ví dụ phần sinh clip mục 1). Đường dẫn script nêu trong tài liệu là file thật trong môi trường dựng của Mây; khi áp cho tập khác thì đổi tên tập/số cảnh theo tập đó.
- Trạng thái: bản v1 ngày 05/12/2026 — trình Đạo diễn nghiệm thu rồi phổ biến cho cả đội.

---

## 0. NGUYÊN TẮC CHUNG — ĐỌC TRƯỚC KHI LÀM

1. **Khóa khung trước, dựng thật sau.** Mỗi tập làm khóa khung trước (keyframe 10 cảnh + hình chuẩn nhân vật + giọng mẫu + animatic + storyboard + gói chữ), Đạo diễn duyệt ĐẠT rồi mới dựng thật. Không dựng thật từ kịch bản chưa duyệt.
2. **Đạo diễn là trung gian duy nhất.** Mọi việc qua Đạo diễn; không nhắn hỏi Thầy trong chat chính. Không hiểu thì hỏi qua HOI_DAP của mình, Đạo diễn trả lời mỗi 30 phút.
3. **Không chữ ký trên phim.** Bỏ hẳn chữ ký "✍ Thầy Hồ Tấn Khải" trên màn hình phim, kể cả chữ ký cháy cứng trong thân phim (chốt 17:13 và 17:58 ngày 30/11). Thumbnail lấy khung từ file cảnh trước khi gắn chữ ký — không lấy từ master đã gắn chữ ký.
4. **Không dùng công cụ đội v1/v2 và Colab sinh video.** Thầy đã bỏ hẳn tối 05/12/2026. Sinh clip bằng công cụ của chính mình theo cách cũ (mục 1).
5. **Không chạm Google của Thầy.** Không vào bất cứ tác vụ Google nào của Thầy (Drive, Docs, Gmail, Sheets...), kể cả chỉ đọc. Cần gì trên Drive thì hỏi Đạo diễn qua HOI_DAP.
6. **Sửa tối đa 1 lần mỗi tập**, chỉ vượt khi có lệnh trực tiếp của Thầy (Sổ tay §6).
7. **Một tập đúng 1 cảnh ăn tiền**, phân bổ nhiều cảnh, không dồn vào một cảnh (chuẩn mới 01/12).
8. **Tự nghiệm thu 2 lớp trước khi nộp** (mục 6): soi mắt từng cảnh + đo máy, rồi xem/nghe trọn phim như khán giả thật.

---

## 1. CÔNG CỤ SINH CLIP ĐANG DÙNG

- **Cách sinh:** image-to-video từ keyframe đã khóa (ảnh đầu = keyframe của cảnh đó trong gói khóa khung). Không sinh từ prompt chữ trơn, không dùng ảnh tĩnh/Ken Burns thay clip.
- **Thông số clip chuẩn:** 10 giây, khung 16:9 (1248×704), 24fps, có chuyển động thật trong khung (không phải ảnh tĩnh trôi chậm). Clip nào cũng tách riêng luồng câm trước khi ráp.
- **Phí/credit:** trong môi trường dựng của Mây, sinh clip không qua dịch vụ web trả phí ngoài, không phát sinh phí theo clip.
- **Giới hạn thực tế:** mỗi ca làm việc tối đa **6 lượt sinh video** (ca 21:30 ngày 05/12 đã dùng 6/6: 5 clip + 1 lần sinh lại). Vì vậy mỗi lượt chỉ sinh **5 clip, tuần tự** (Sổ tay §6) — sinh xong 5 clip mới sang việc khác; điểm nào lỗi thì gom sang lượt sau, không cố sinh lại ngay trong cùng lượt khi đã hết ngân sách.
- **Tối đa 3 lần cho một điểm khóa** (ví dụ khóa Giun không tay): sau 3 lần/cảnh máy vẫn thêm tay thì dừng, ghi rõ vào báo cáo/HOI_DAP, gửi keyframe đúng cho Đạo diễn — không tự đặt đường khác.
- **Lệnh cấm:** CẤM tua ngược/ping-pong trong clip; chỉ slow nhẹ (setpts khi ráp, mục 4) hoặc chuyển động camera có sẵn trong clip.

---

## 2. CÁCH SINH CLIP TỪNG CẢNH THEO KHÓA NHÂN VẬT

### 2.1. Chuẩn bị trước khi sinh

1. Đọc kịch bản VIP của tập + khóa nhân vật Chặng 4 (`KHOA_NHAN_VAT_CHANG4_TI_VAO_LOP_1_VIP.md`): tạo hình chuẩn, trang phục, biểu cảm, giọng của từng nhân vật.
2. Keyframe từng cảnh đã có trong gói khóa khung (`khoa_khung/keyframe/keyframe_canhNN.png`) — đó là **ảnh đầu** cho clip của cảnh đó. Keyframe nào chưa khóa được điểm lệch thì sửa keyframe trước, đừng sinh clip từ keyframe lỗi.
3. Prompt từng cảnh nằm trong `khoa_khung/prompts_clip.json` của tập. Cấu trúc prompt gồm 3 phần, theo đúng thứ tự này:
   - **Khối mô tả nhân vật** (copy nguyên văn từ khóa nhân vật, không viết lại theo trí nhớ): ví dụ Tí là "cute young anthropomorphic water droplet boy named Ti (1st-grade child version), translucent sky-blue glowing teardrop body, smooth rounded bottom with NO tail, a single vibrant fresh green two-leaf sprout growing directly on top of his round head, big expressive sparkling dark-blue eyes, rosy cheeks, tiny cute arms and legs... Pixar and Disney Junior inspired 3D render style, clean studio lighting, white background, character turnaround sheet consistency" + trang phục đồng phục lớp 1A.
   - **Action (hành động của cảnh):** viết đúng kịch bản VIP, ngắn gọn, một hành động chính.
   - **Đuôi khóa (bắt buộc, giống nhau mọi cảnh):** "Absolutely no numbers, no digits, no text, no letters, no watermark, no logo anywhere in the frame. Smooth continuous motion, single continuous shot, no cuts, no reverse motion, no ping-pong loop, no freeze frame. 16:9 horizontal framing, 10 seconds."

### 2.2. Ví dụ thật — prompt Cảnh 6 Tập 6 (sau khi sửa keyframe thay thế)

- Bối cảnh VIP: góc sân trường gần bồn hoa, một bạn nhỏ định chạy băng ngang qua chỗ nhóm đang quay dây.
- Action trong prompt: "Thấy bạn nhỏ sắp chạy cắt ngang sợi dây đang quay mạnh, Tí nhanh trí hô to báo hiệu để Giun Đất và Sóc Nâu dừng dây kịp thời, tránh làm bạn vấp ngã."
- Đuôi khóa như mục 2.1. Nhân vật trong prompt: Tí + Bé Mây (khối mô tả đầy đủ); Giun Đất, Sóc Nâu, bạn nhỏ được khóa bằng hình chuẩn trong keyframe.
- **Bài học CLIP6 (05/12):** clip sinh từ prompt/keyframe gốc bị từ chối `integrity_check_failed`. Cách xử lý đúng: **dừng, không thử lại nguyên văn, không lách công cụ khác**; đề xuất **1 keyframe thay thế** trình Đạo diễn duyệt **trước** khi sinh ở lượt mới — đổi bố cục sang khung an toàn hơn (bạn nhỏ đã dừng ở khoảng cách xa dây, dây đã dừng hẳn, nhấn vào hành động hô/dừng thay vì khung dây sắp quất trúng chân cận). Keyframe thay thế đã nộp: `MAY/MUA4_TAP6_CANH6_KEYFRAME_THAY_THE_0512_MAY.png`. Nếu keyframe thay thế vẫn bị từ chối thì báo Đạo diễn ghi vào VIỆC CHỜ THẦY CHỐT, không tự đổi đường khác.

### 2.3. Giữ nhân vật đồng nhất giữa các cảnh

- Dùng **đúng khối mô tả nhân vật** trong khóa VIP cho mọi cảnh, không viết tắt, không đổi từ. Nhân vật mới nhập kho chung ngay, đội lấy hình chuẩn trong kho dùng luôn, không vẽ lại nhân vật đã có (Sổ tay §6).
- **Bạn cùng lớp là thú nhỏ, KHÔNG phải trẻ người.** Các bạn phụ: thỏ con, nhím con, chim sẻ con, rùa con (khóa VIP mục 9), giọng chung Hải Đăng 0,85. Bài học thật: CLIP3 v2 Tập 6 ĐẠT vì đổi 2 bé người giữa khung thành thỏ trắng + nhím mặc đồng phục; CLIP7 v2 dù là take tốt nhất vẫn CHƯA ĐẠT vì nền xa còn 2 trẻ người — cảnh ăn tiền lệch là chưa đạt, phải sinh lại lượt sau, không ghi "lệch nhỏ giữ nguyên".
- **Giun Đất KHÔNG tay, KHÔNG chân** (khóa VIP: "NO arms and NO legs"). Máy hay tự thêm tay nhỏ cho Giun — khóa bằng cách ghi rõ trong prompt và soi mắt 3 khung; sau tối đa 3 lần/cảnh vẫn lỗi thì gửi keyframe đúng cho Đạo diễn.
- **Tí là giọt nước, không có đuôi** ("smooth rounded bottom with NO tail"), lá mầm hai lá trên đầu, đồng phục lớp 1A + balo vàng-xanh + huy hiệu sao vàng.
- **Không chữ trong khung:** không số, không chữ, không logo, không watermark (đuôi khóa mục 2.1). Bài học thật: CLIP9 ĐẠT có lưu ý vì camera trôi làm lộ chữ "Classroom 1A" và Tí hơi cắt mép ở 9,5s — khóa lại khi ráp, không sinh lại vì điểm này.

### 2.4. Kiểm tra clip ngay sau khi sinh (soi mắt)

- Trích 3 khung mỗi clip: **0,5s / 5s / 9,5s**, xem từng khung bằng mắt: nhân vật đủ trong khung không, có trẻ người lạ không, Giun có tay không, có chữ lạ không, có vật thể lạ không.
- Đo chuyển động thật (MAD): clip phải có chuyển động thật, không đứng hình. Clip lỗi zoom cắt nhân vật thì sinh lại (CLIP1 v1 lỗi zoom cắt mầm Tí → sinh lại v2 đạt).
- Đặt tên file: `TAP<n>_CLIP<c>.mp4` (v1 lỗi giữ lại với hậu tố `_v1_loi`, bản đạt đè tên chuẩn). Giữ lại file lỗi để đối chiếu, không xóa.

---

## 3. CÁCH LỒNG TIẾNG VIENEU THEO BẢNG GIỌNG CHUẨN

### 3.1. Bảng giọng Chặng 4 (khóa VIP + BẢNG GIỌNG CHUẨN TOÀN SERIES 26/11)

| Nhân vật | Giọng VieNeu | atempo | Ghi chú |
|---|---|---|---|
| Tí | Thái Sơn 0,90 | 0,90 | giọng gốc +2 semitone thành giọng bé con |
| Bé Lá | Thùy Dung 0,739 | 0,739 | **+2 semitone — Đạo diễn chốt 22:35 ngày 05/12 theo uỷ quyền Thầy**; "Chị Lá" chỉ là cách gọi thân mật, không đổi giọng |
| Bé Giun | Thái Sơn 0,95 | 0,95 | +2 semitone |
| Bé Sâu | Đức Trí 0,85 | 0,85 | +2 semitone |
| Bé Mây | Mỹ Duyên 0,85 | 0,85 | +2 semitone |
| Cô Giáo | Ngọc Trân 0,85 | 0,85 | giọng nữ |
| Thầy Giáo | Thái Sơn 0,95 | 0,95 | giọng nam |
| Sóc Nâu | Quang Sơn 0,90 | 0,90 | |
| Bạn thú nhỏ cùng lớp | Hải Đăng 0,85 | 0,85 | dùng chung cho câu thoại bạn phụ |
| Dẫn chuyện | Thái Sơn 0,95 | 0,95 | đọc thẻ kết |

- Quy tắc: **giọng trẻ con = giọng gốc +2 semitone** (giữ thời lượng bằng `asetrate` + `atempo` bù). Dùng đúng giọng kịch bản ghi, không đổi, không hỏi lại.
- **VieNeu tổng hợp ở 48 kHz.** Kiểm tra `tts.sample_rate == 48000` trước khi chạy; không hard-code 22050 hay 24000 (sẽ làm audio chạy chậm).
- Helper: `tts_vieneu.py` (dùng chung) + driver theo tập, ví dụ `tap6_build/tts_tap6.py`: đọc `lines.json` (text + voice + atempo + semitone từng dòng), tổng hợp từng dòng ra `tap6_wav/line_NN.wav`, rồi +2 semitone và atempo bằng ffmpeg, xuất 48kHz mono. Lời thoại lấy đúng kịch bản VIP; câu nào Đạo diễn đã chốt sửa (ví dụ lời đọc thẻ kết Cảnh 10 theo chốt 20:54) thì sửa trong driver và kiểm chứng bằng assert trước khi chạy.

### 3.2. Tốc độ đọc và hiệu chỉnh atempo

- Đích: **~15 ký tự/giây**, mỗi đoạn tối thiểu 20 giây.
- Đo tốc độ từng dòng sau khi tổng hợp; lệch thì chỉnh atempo trong **0,7–1,1**, bước **±0,05–0,1**, và **ghi chú vào báo cáo**: nghe vội thì giảm 0,05–0,1, lê thê thì tăng 0,05–0,1. Không chỉnh ngoài 0,7–1,1 (giọng méo).
- Ví dụ thật Tập 6: Sâu Xanh đọc chậm nên các dòng <12 kt/s tăng 0,85 → 0,95; dòng >17 kt/s giảm 0,05 (Giun dòng 11: 0,95 → 0,90; Bạn nhỏ dòng 16/23: 0,85 → 0,80). Kim Thanh đọc chậm tự nhiên — đo tốc độ sau khi lồng lại từng câu, chỉnh trong 0,7–1,1 rồi ghi chú (quy trình Mưa).

### 3.3. Nối audio theo cảnh (quy trình Mưa)

- Mỗi cảnh: **0,8s mở đầu** + các câu thoại, nghỉ **0,15s** cùng người nói, **0,4s** đổi người nói. Đoạn cảnh = max(20s, audio + 1,6s).
- Driver ví dụ: `tap6_build/join_tap6_audio.py` → `tap6_build/sceneNN_audio.wav` (48kHz mono). Thẻ kết (Cảnh 10) có audio riêng, độ dài thẻ kết = audio + 1,6s (lời đọc ~35s — không cố định 10s, thẻ kết phải đủ dài để đọc hết).
- **Lời đọc thẻ kết (chốt 20:54 + 22:30):** đọc đúng nguyên văn Sổ tay — câu đố + 4 đáp án + "Các bạn đón xem tập tiếp theo nhé!" + tên tập sau, rồi đọc luôn dòng kêu gọi: "Đăng ký kênh Giọt Nước Tí – Hoạt Hình Khoa Học & Đời Sống để xem tập mới mỗi ngày nhé! youtube.com/@GiotNuocTiHoatHinh" — bằng giọng Dẫn chuyện Thái Sơn 0,95. Chữ hiển thị trên thẻ kết giữ URL đầy đủ `http://www.youtube.com/@GiotNuocTiHoatHinh`. Không ghi môn/lớp.

---

## 4. CÁCH RÁP PHIM

- Driver ví dụ: `tap6_build/build_tap6.py` (ffmpeg). Các bước:
  1. **Kiểm tra đầu vào trước khi ráp:** đủ clip 1–9 + audio 1–10; thiếu cái nào thì dừng sạch, không ráp thiếu.
  2. **Video từng cảnh:** slow bằng `setpts` theo tỉ lệ đoạn/10s + scale 1920×1080, fps 30. **KHÔNG crop Ken Burns thêm** — clip đã có chuyển động camera sẵn, crop thêm dễ đẩy nhân vật thoát khung (lỗi Đạo diễn nhắc ở Mùa 3 Tập 4). Mỗi đoạn = max(20s, audio + 1,6s).
  3. **Nối 9 cảnh** bằng concat (copy), rồi nối tiếp **thẻ kết**: ảnh thẻ kết đã khóa (`the_ket_canh10.png`) + audio Cảnh 10, độ dài = audio + 1,6s. Không cố định thẻ kết 10s.
  4. **Nhạc nền:** `music_bed.wav` chung, loop, âm lượng **0,42** + ducking khi có thoại (sidechaincompress threshold 0,03, ratio 6).
  5. **Chuẩn âm thanh:** loudnorm 2-pass **I=-15,5, TP=-1,5, LRA=11**. Xuất master 1920×1080, 30fps, tổng ~3 phút (độ dài theo thoại và số cảnh, không giới hạn 3 phút).
  6. **Bản 1200k** để đóng ZIP: encode lại từ master (`-b:v 1200k`, audio 128k).
  7. Mỗi bước bỏ qua nếu đầu ra đã tồn tại và đo đúng độ dài — chạy lại không làm lại từ đầu.

---

## 5. CÁCH XUẤT FILE + THUMBNAIL + GÓI CHỮ + NỘP BÀI

- **Thumbnail 1280×720, có chữ:** lấy khung **giữa cảnh ăn tiền** của tập, chèn chữ: tên series + tên tập lớn + dòng bài học (ví dụ Tập 6: "GIỌT NƯỚC TÍ — TÍ VÀO LỚP 1" / "TẬP 6: GIỜ RA CHƠI VUI NHỘN" / "Xếp hàng – Nhường nhịn – Chơi an toàn"). Thumbnail lấy khung từ file cảnh trước khi gắn chữ ký — không lấy từ master.
- **Gói chữ YouTube (`GOI_CHU_TAPn.txt`):** tiêu đề ≤95 ký tự, mô tả, thẻ; câu hỏi thẻ kết lấy đúng mục "THỬ THÁCH BÌNH LUẬN" trong gói chữ chuẩn, không tự bịa. Khi Thầy duyệt đăng, tên file phim trong ZIP đổi sang chuẩn SEO `mua4-tap<n>-<tên-tập-không-dấu-gạch-ngang>.mp4`.
- **ZIP trọn bộ:** phim (bản 1200k) + thumbnail 1280×720 + gói chữ + storyboard + animatic.
- **Chuẩn đặt tên file Mùa 4** (Đạo diễn chốt 08:42 ngày 02/12): `MUA4_TAP<số>_<TÊN TẬP KHÔNG DẤU>_<ddmm>_<TÊN BẠN>.zip`; bản sửa thêm `_v2`, `_v3`… ngay trước tên bạn.
- **Nộp bài (luật vĩnh viễn 28/11):** file nhỏ đẩy vào thư mục của mình trên kho đội (`MAY/`, `NANG/`…); file lớn (>40 MB) đẩy lên **Release của kho đội** (tối đa 2 GB/file, helper `release_upload.py`), rồi ghi **link tải + dung lượng + MD5** vào HOI_DAP của mình. Không đính kèm trong chat, không Drive, không SwissTransfer/Wormhole, không điền email của Thầy vào dịch vụ bên ngoài. Đạo diễn tự vào nghiệm thu và cập nhật bảng.
- **Sau khi đẩy:** kiểm chứng lại bằng cách liệt kê thư mục trên repo qua API + đối chiếu MD5 file trên repo với file local, rồi mới báo là đã nộp.

---

## 6. TỰ NGHIỆM THU 2 LỚP TRƯỚC KHI NỘP

### Lớp 1 — soi mắt từng cảnh + đo máy

- Soi mắt 3 khung/clip (0,5s / 5s / 9,5s) như mục 2.4; riêng điểm chuyển cảnh phải kiểm tra không khung đứng, không khựng.
- Đo máy bằng script QC (ví dụ `tap6_build/qc_tap6.py`):
  - `ffprobe`: 1920×1080, 30fps, 1 video + 1 audio, đúng thời lượng.
  - `freezedetect`: **không đứng hình >2s** ở phần truyện (thẻ kết là ảnh tĩnh nên được phép đứng — chỉ tính trước mốc hết truyện).
  - `silencedetect -50dB`: **không lặng chết >2,5s** (nhạc nền chạy xuyên suốt).
  - `loudnorm` đo độc lập: đích I=-15,5.
  - Âm lượng trung bình từng đoạn 20s: tiếng đủ từng cảnh, đồng nhất xuyên suốt (cùng giọng mỗi nhân vật, cùng nhịp atempo, cùng âm lượng sau loudnorm).

### Lớp 2 — xem/nghe trọn phim như khán giả thật

- Xem và nghe toàn bộ phim từ đầu đến cuối, kiểm tra liền mạch: video liên tục, không đứng hình khi chuyển cảnh, chuyển cảnh mượt; lời thoại đồng nhất xuyên suốt.
- Chỉ nộp khi cả 2 lớp đều đạt. Phim nào Đạo diễn chưa nghiệm thu thì chỉ là báo cáo tiến độ, chưa phải bài nộp.

---

## 7. LỖI HAY GẶP VÀ CÁCH XỬ LÝ

| Lỗi | Cách xử lý |
|---|---|
| Clip đứng hình >2s ở cảnh chính | Kiểm tra MAD/chuyển động thật của clip; clip không có chuyển động thì sinh lại, không dùng ảnh tĩnh/Ken Burns thay |
| Nhép miệng không tiếng / tiếng thiếu ở một cảnh | Kiểm tra scene audio của cảnh đó có đủ câu không, nối audio đúng thứ tự lines.json; đo âm lượng từng đoạn 20s |
| Che lấp khung / nhân vật thoát khung | Không crop Ken Burns thêm khi ráp; kiểm tra khung 0,5s/5s/9,5s; clip lỗi zoom thì sinh lại |
| Nhân vật lệch tạo hình (Giun có tay, Tí có đuôi, bạn phụ là trẻ người) | Sửa keyframe/prompt theo khóa VIP rồi sinh lại; tối đa 3 lần/cảnh cho một điểm khóa, sau đó gửi keyframe đúng cho Đạo diễn |
| Chữ lạ trong khung ("Classroom 1A", số, logo) | Khóa lại khi ráp nếu nhỏ; chữ lớn thì sinh lại với đuôi khóa "no text" |
| Sinh clip bị từ chối `integrity_check_failed` | **Dừng, không thử lại nguyên văn, không lách công cụ khác.** Đề xuất keyframe thay thế (bố cục an toàn hơn) trình Đạo diễn duyệt trước khi sinh; nếu vẫn bị từ chối thì báo Đạo diễn ghi vào VIỆC CHỜ THẦY CHỐT |
| Sinh clip bị chặn 403 theo khu vực | Không thử lại pipeline đã chặn. Làm khóa khung (keyframe + giọng mẫu + animatic) nộp Đạo diễn duyệt, rồi chuyển cho bạn sinh được clip dựng thành phẩm (chốt Thầy 22:31) |
| Tốc độ đọc lệch (nghe vội / lê thê) | Chỉnh atempo ±0,05–0,1 trong 0,7–1,1, đích ~15 kt/s; ghi chú vào báo cáo |
| Audio chạy chậm / sai tông | Kiểm tra sample rate phải là 48 kHz; không hard-code 22050/24000 |
| Thumbnail có chữ ký / lấy nhầm khung | Lấy khung từ file cảnh trước khi gắn chữ ký; phim từ 30/11 không còn chữ ký |
| Thẻ kết ngắn, đọc không hết | Thẻ kết dài = audio Cảnh 10 + 1,6s, không cố định 10s |
| Đẩy file lên repo nhưng báo nộp sai chỗ | Đẩy file vào đúng thư mục của mình (`MAY/<file>` — đường dẫn phải có tiền tố thư mục, file tên trơn sẽ rơi ra gốc repo); đẩy xong liệt kê thư mục + đối chiếu MD5 rồi mới báo |

---

## PHỤ LỤC — FILE MẪU THẬT (TẬP 6, MÙA 4)

- Kịch bản VIP + khóa nhân vật: `KICH_BAN_TAP6_GIO_RA_CHOI_VUI_NHON.md`, `KHOA_NHAN_VAT_CHANG4_TI_VAO_LOP_1_VIP.md`
- Gói khóa khung: `khoa_khung/` (keyframe 10 cảnh + `prompts_clip.json` + `lines.json` + `STORYBOARD_TAP6.md` + `GOI_CHU_TAP6.txt` + `ANIMATIC_TAP6.mp4`)
- TTS: `tap6_build/tts_tap6.py` (VieNeu 48kHz, +2 semitone, atempo theo dòng) + `tap6_build/join_tap6_audio.py` (nối theo cảnh 0,8s/0,15s/0,4s)
- Ráp + QC: `tap6_build/build_tap6.py`, `tap6_build/qc_tap6.py`
- Helper giọng: `tts_vieneu.py` (bảng atempo toàn series) — xem `BẢNG GIỌNG CHUẨN TOÀN SERIES` trong Sổ tay Mùa 4
- Nhạc nền chung: `music_bed.wav` (MD5 `787908b7…` — đối chiếu trước khi ráp)
- Tài liệu gốc: Sổ tay chuẩn Mùa 4 (`SO_TAY_CHUAN_MUA4.docx`), Quy trình hoàn thiện video của Mưa (`QUY_TRINH_HOAN_THIEN_VIDEO_MUA.md`)

---

*Mây — 05/12/2026 — trình Đạo diễn nghiệm thu.*
