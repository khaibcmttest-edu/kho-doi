# BÁO CÁO RÀ SOÁT KIẾN THỨC TỪNG HÀNG MÀU + HƯỚNG DẪN SỬ DỤNG — PHẦN MÂY (16/12/2026)

Giao việc: Đạo diễn 09:40 ngày 16/12/2026, chuẩn `TAI_LIEU_CHUNG/CHUAN_HANG_MAU_HUONG_DAN_1612.md`.
Phần Mây: Tin học 11–12 (46 + 37) + Tiếng Anh 11–12 (10 + 10) + Công nghệ công nghiệp 10–11–12 (22 + 25 + 26) = **176 bài**.
Không tự sửa DATA/đáp án/giọng đọc; mọi lỗi dưới đây ghi chờ Đạo diễn nghiệm thu, gộp sửa theo đợt.

## Cách kiểm

1. **Quét máy toàn phần 176/176 bài** trên đúng dữ liệu app live Bản V1.19 (09:35 ngày 16/12/2026, kiểm bằng `?v=hangmau1612`): mô phỏng đúng logic `buildQueue` + `renderKnowledge` của app cho cả 3 mức — 1.052 câu trắc nghiệm (4.208 hàng ý), 352 tình huống Đúng/Sai (tf + tf2, 1.408 nhận định), kiểm số hàng/số tròn/màu kề, độ dài ý, trùng/rỗng, lộ đáp án qua màu/số/tô từ khoá/độ dài, hình kèm và đường ảnh.
2. **Kiểm live như học sinh thật**: vào câu 1 của đủ 3 mức ở 7 bài đại diện (Tin 11 Bài 1, Tin 12 Bài 25, Anh 11 Unit 1, Anh 12 Unit 1, CNCN 10 Bài 9, CNCN 11 Bài 21, CNCN 12 Bài 9) + câu 2 ở CNCN 10 Bài 9 Cơ bản và CNCN 12 Bài 9 Luyện thi; xem trang chủ, Hướng dẫn sử dụng, bấm micro, gõ trả lời thử 2 câu. Màn hình kiểm là desktop; chưa kiểm điện thoại thật và chưa cấp quyền micro thật.

## Kết luận đạt

- **Bốn ý thành bốn hàng thẻ màu khác nhau**: 1.052/1.052 câu trắc nghiệm đủ đúng 4 ý, không ý rỗng, không ý trùng trong cùng câu, đáp án nằm trong 4 ý. Màu xoay theo chỉ số câu trong bảng 8 màu nên **hai hàng kề nhau không bao giờ trùng màu**; màu của hàng đáp án đúng thay đổi theo câu, không cố định một màu — không lộ đáp án qua màu/số tròn. Live 21 lượt câu 1 (7 bài × 3 mức) khớp kết luận máy: số tròn rõ, chữ không tràn/cắt, ý dài tự xuống dòng đọc được (kể cả ý dài nhất phần Mây 232 ký tự, CNCN11 Bài 17 mc[3]; CSS có `overflow-wrap:anywhere`).
- **Mức 3 Đúng/Sai**: 352/352 tình huống đủ 4 nhận định, không nhận định nào ghi sẵn chữ Đúng/Sai lộ đáp án (chữ "Đúng hay Sai" chỉ ở câu hỏi/tình huống chung). Tình huống dài >150 ký tự (54/352) được tách thành 2–3 hàng, tối đa 3 hàng, rồi đến 4 hàng nhận định.
- **Tô từ khoá/Hình/Bảng/số liệu** (`richHTML`) áp dụng như nhau cho mọi hàng, không tô riêng hàng đúng: chỉ 14/1.052 câu có đúng một hàng được tô nổi (số liệu/trích dẫn) và chỉ 2 câu hàng đó trùng đáp án đúng — không thành quy luật lộ đáp án. Ví dụ live: Tin 11 Bài 1 Luyện thi, số "95" trong "Windows 95…" được tô đỏ-cam là điểm nổi duy nhất trong 4 ý; đây là tô số liệu theo quy tắc chung, ghi để Đạo diễn biết, không phải lỗi lộ đáp án.
- **Hình kèm**: phần Mây có 18 ảnh qimg ở 16 bài CNCN, kiểm HTTP sống 18/18 (200), gắn đúng câu qua dấu `%%HLIMG%%` ở 18 câu mc + 2 tình huống tf/tf2 (CNCN12 Bài 1, Bài 15). CNCN12 Bài 9 mc[1] ảnh công tơ Hình 9.2 gắn đúng câu công tơ; câu ổ cắm mc[4] hiện chưa có ảnh — đúng điểm đã chốt ca 19:42 ngày 15/12, chờ luồng chính gắn ảnh ổ cắm Hình 9.5 khi gộp.
- **Tên app 2 màu**: trang chủ hiện "Gia sư dò bài" xanh dương (#0b5cad) – "Học cùng gia sư" xanh lá (#0e8a5f) đúng chuẩn 09:35.
- **Hướng dẫn sử dụng**: đủ 10 thẻ màu đánh số tròn 1–10 (Bắt đầu học; Hai cách học tại nhà; Gia sư dò bài — 3 mức độ; Đọc kiến thức từng hàng màu; Trả lời bằng giọng nói; Chấm điểm và sửa chỗ hổng; Học cùng gia sư từng mục; Hỏi gia sư chỗ chưa hiểu; Tiến trình tự học mỗi tối; Tính năng và lưu ý), chữ không tràn/cắt. Mục mở bằng nút "Hướng dẫn sử dụng", đóng bằng nút "Trở về trang chủ"; 10 thẻ bên trong là thẻ tĩnh luôn mở, bấm tiêu đề thẻ không đóng/mở từng thẻ (không có accordion) — nếu chủ đích là mở/đóng từng thẻ thì phần này chưa có, xin Đạo diễn chốt.
- **Micro + chấm điểm**: nút micro tròn đỏ hiện và bấm được; khi bị chặn quyền, app hiện hướng dẫn cấp quyền rõ ràng (chưa kiểm nhận diện giọng nói thật vì không cấp quyền trong ca kiểm). Gõ trả lời thử chạy đúng: Tin 11 Bài 1 "Soạn thảo văn bản" → "Đúng rồi!" kèm nhận xét; Anh 11 Unit 1 "balanced" → "Đúng rồi!" kèm nhận xét.

## Lỗi / điểm cần Đạo diễn quyết (kèm mã bài + câu)

### 1. Số tròn mức 3 không đánh lại 1–4 cho bốn nhận định (toàn bộ 176 bài)
Số tròn chạy liên tục từ phần tình huống sang bốn nhận định: tình huống 1 hàng thì nhận định là 2-3-4-5, tình huống 2 hàng là 3-4-5-6 (vd Tin 11 Bài 1), tình huống 3 hàng là 4-5-6-7 (vd Anh 11 Unit 1). Chuẩn ghi "tình huống từng hàng + bốn nhận định bốn hàng màu, số tròn 1-2-3-4" — nếu số 1-2-3-4 là của riêng bốn ý thì cần đánh lại số khi sang nhóm nhận định (hoặc dùng a/b/c/d khớp "Nhận định a/b/c/d" trong câu hỏi). Đề xuất: đánh lại 1–4 cho bốn nhận định, tình huống giữ số riêng hoặc không đánh số.

### 2. Câu hỏi nhắc Hình/Bảng SGK nhưng không có hình kèm (29 câu mc + 4 tình huống)
Thẻ hàng màu hiện đủ 4 ý nhưng học sinh không có hình để đối chiếu, trái ý "hình kèm đúng" và dặn dò số trên hình. Toàn bộ ở Tin học (kho hình Tin chưa có — cùng điểm thiếu ảnh đã ghi các đợt trước), gồm:
TH11: B03 mc[2] Bảng 3.2; B08 mc[4] Hình 8.2; B09 mc[3] Hình 9.1; B10 mc[3] Hình 10.1, mc[4] Bảng 10.3; B11 mc[1], mc[4] Hình 11.1; B13 mc[3], mc[4] Hình 13.1; B14 mc[2] Bảng 14.4, mc[4] bảng bannhac; B20 mc[0] bảng bannhac; B22 mc[0], mc[1] Hình 24.2 + tf2 Hình 24.2; B23 mc[2] Hình 23.1; B28 mc[2] Hình 28.3; B29 mc[3] Hình 29.9.
TH12: B04 mc[3] Bảng 4.1; B17 mc[1] Bảng 17.3, mc[3] Bảng 17.5; B23 mc[2], mc[4] Bảng 23.1; B28 mc[1] bảng màu Google Sites, mc[2] Hình 28.8, mc[3] Hình 28.9; B29 mc[3] Hình 29.3; B30 mc[5] Hình 30.8.
CNCN: CNCN12 B10 mc[4] sơ đồ nguyên lí mạch điện điều khiển; CNCN12 B12 mc[1] Bảng 12.1.
Tình huống: TH11 B22 tf2 Hình 24.2; CNCN12 B07 tf2 sơ đồ mạng điện; CNCN12 B08 tf + tf2 sơ đồ hệ thống điện gia đình.
Đề xuất: bổ sung kho hình Tin học/CNCN rồi gắn ảnh đúng số hiệu như đợt ảnh đánh số 15/12; câu nào số liệu đã nằm trọn trong 4 ý thì ghi rõ "không cần hình" để khỏi rà lại.

### 3. Tiếng Anh: thẻ hàng màu còn chữ tiếng Việt (20/20 Unit Anh 11–12)
Nhãn nhóm đã dịch "Knowledge points — compare each row" / "Situation — read each row", nhưng đầu thẻ vẫn hiện "Bài 1. A Long and Healthy Life" và cuối thẻ luôn thêm ghi chú tiếng Việt "Thuật ngữ hoặc tên riêng viết theo tên gọi trong sách; em hiểu theo ý tiếng Việt của câu hỏi và tư liệu." (ghi chú tự thêm khi có từ tiếng Anh ≥4 chữ cái nên Unit nào cũng dính). Trái chốt "môn Tiếng Anh học hoàn toàn bằng tiếng Anh". Đề xuất: với môn Tiếng Anh, đầu thẻ ghi "Unit 1. …" và bỏ/ dịch ghi chú thuật ngữ sang tiếng Anh.

### 4. Đầu thẻ Tin học lặp "Bài N. Bài N", không có tên bài (83/83 bài Tin 11–12)
Trường tên bài của Tin 11–12 đang là "Bài 1", "Bài 2"… nên thẻ hiện "📖 Bài 1. Bài 1", học sinh không thấy tên bài thật (CNCN và Tiếng Anh có tên đầy đủ). Kèm theo: Tin 11 Bài 17–31 và Tin 12 Bài 22–28 có hai dãy trùng số (hai định hướng) mà tên hiển thị giống hệt nhau, học sinh dễ chọn nhầm bài. Đề xuất: bổ sung tên bài thật + ghi định hướng (Ứng dụng/Khoa học máy tính) vào tên hiển thị.

### 5. Ý đúng dài nhất quá thường xuyên — lộ đáp án qua độ dài (không phải lỗi màu)
452/1.052 câu (43,0%) đáp án đúng là ý dài nhất duy nhất, trong khi ý đúng ngắn nhất duy nhất chỉ 104 câu; vị trí đáp án phân bố A 247 / B 306 / C 278 / D 221. Hàng màu làm độ dài chênh nhau càng dễ nhìn. 30 câu chênh lệch rõ (ý dài nhất >60 ký tự và gấp >4 lần ý ngắn nhất), vd CNCN10 B05 mc[0] (208 so với 39/57/48), CNCN10 B07 mc[3] (162 so với 17/23/23), CNCN11 B17 mc[3] (232 so với 58/51/60), TH11 B25 mc[3], TH12 B02 mc[5]. Đề xuất: khi gộp sửa theo đợt, cân độ dài 4 ý ở các câu chênh rõ; Mây không tự sửa DATA theo giao việc.

### 6. CNCN10 Bài 11 chỉ có 3 câu mc
Mức Cơ bản app phải lặp lại câu ("Nhắc lại kiến thức trọng tâm: …") để đủ 5 câu, mức Hiểu bài lấy thêm nhận định Đúng/Sai. Hàng màu vẫn đủ 4 ý, nhưng nên bổ sung mc cho đủ 5–6 câu như các bài khác.

### 7. Điểm nhỏ khác
- Mức Hiểu bài dùng lại nguyên 4 hàng của Cơ bản (chỉ đổi câu hỏi thành "Giải thích cơ chế…") ở cả 7 bài đại diện — đúng cơ chế hiện hành, ghi để Đạo diễn biết khi cân nhắc nâng chất mức 2.
- Ý chứa thẻ HTML/SQL (TH11 B14, TH12 B07–B13, B18…) hiển thị đúng dạng chữ nhờ escape, không vỡ thẻ — đã kiểm máy + live không tràn.

## Tổng kết phần Mây

Đã kiểm **176/176 bài** (quét máy toàn phần 3 mức + live đại diện 7 bài × 3 mức). Cơ chế hàng màu đạt chuẩn: bốn ý bốn màu khác nhau, không trùng màu kề, không tô riêng đáp án đúng, chữ không tràn, hình kèm sống 18/18, hướng dẫn đủ 10 thẻ, tên app đúng 2 màu, micro/chấm điểm chạy. Việc chờ Đạo diễn gộp sửa theo đợt: đánh lại số tròn mức 3 (mục 1), bổ sung hình Tin/CNCN cho 33 câu/tình huống nhắc hình (mục 2), gỡ chữ tiếng Việt khỏi thẻ Tiếng Anh (mục 3), tên bài Tin học (mục 4), cân độ dài ý (mục 5), bổ sung mc CNCN10 Bài 11 (mục 6).

— Mây, 16/12/2026

## Bổ sung ca 10:19 ngày 16/12/2026 — kiểm lại câu hỏi hình đánh số (chốt 10:00, giao bổ sung 10:12)

Kiểm trên bản live mới nhất lúc kiểm: **Bản V1.24 · 10:03** (chân trang app). Cách kiểm: quét máy toàn phần 176 bài (1.052 câu mc + 352 tình huống Đúng/Sai) tìm mọi dạng "hình/tranh/ảnh số N", "được đánh số ①②③", "tranh số N", "được đánh số mấy", số chú thích trong ngoặc, nhãn số 1–4 trong phương án; các câu ứng viên vào live như học sinh thật ghi số hàng của ý đúng.

Kết quả quét: phần Mây **không có** câu dạng "được đánh số ①②③", "tranh số N" hay "được đánh số mấy"; "đánh số" chỉ xuất hiện ở khái niệm đánh số gói TCP (TH12_B04 mc[5] + tf), không phải số chú thích trên hình.

**Câu còn trùng số hàng với số trong hình/nhãn (1 câu):**

- **CNCN12_B12 mc[2]** — "Để tiết kiệm điện năng, em sẽ lựa chọn loại tủ lạnh có dán nhãn năng lượng nào ở Hình 12.2? Vì sao?" Số tủ lạnh đúng trong hình là **1** ("Tủ lạnh 1 vì có nhiều sao hơn trên nhãn năng lượng nên tiết kiệm điện hơn"), ý đúng đang nằm ở **hàng số 1** trên Bản V1.24 (kiểm live 2 lần vào bài, thứ tự 4 hàng giống hệt: hàng 1 Tủ lạnh 1 đúng, hàng 2–3 Tủ lạnh 2, hàng 4 Tủ lạnh 1 giá cao). Cơ chế xáo chưa bắt dạng này vì số nằm trong tên vật ở phương án ("Tủ lạnh 1") chứ không phải mẫu "hình số 1". Đề xuất Đạo diễn mở rộng mẫu nhận diện sang nhãn số của vật trong hình ở phương án, hoặc xáo tay câu này khi gộp sửa. Mây không tự sửa DATA/đáp án/giọng theo giao việc.

**Các câu ứng viên đã kiểm live, không trùng:**

- CNCN11_B20 mc[1] (Hình 20.2): ý đúng "Lọc dầu (6)" ở hàng 4 — số chú thích 6 khác hàng 4.
- CNCN11_B20 mc[2] (Hình 20.3): quạt gió (7), ý đúng "Gió được hút vào" ở hàng 1 — khác số chú thích 7.
- TH11_B30 mc[0]: ảnh số 5 trong phim, ý đúng ở hàng 2 — khác số 5.
- TH11_B15 mc[0]: ý đúng "Nhóm 1" ở hàng 2; TH12_B04 mc[3]: ý đúng "Cổng 2" ở hàng 4; CNCN12_B10 mc[2]: ý đúng vị trí (1-1 hoặc 2-2) ở hàng 4 — đều không trùng nhãn số.

— Mây, ca 10:19 ngày 16/12/2026

## Bổ sung ca 10:49 ngày 16/12/2026 — kiểm lại trên Bản V1.25 (giao kiểm lại 10:42)

Kiểm trên bản live mới nhất: **Bản V1.25 · 10:24** (chân trang app, kiểm live 10:53–10:56). Cách kiểm: quét máy toàn phần 176 bài trên đúng dữ liệu + mã xáo hàng của bản live (1.052 câu mc, 352 tình huống Đúng/Sai), mô phỏng đúng `figNumsOf`/`shuffleAvoidFig` mức 1–2 và mức 3 (vị trí tương đối trong 4 nhận định); quét thêm dạng **nhãn số của vật/bước/chương trình trong phương án** (Tủ lạnh 1, Bước 3, Nhóm 1, Cổng 2, Chương trình 1/2, chân IC… — không tính số lượng/giá trị đáp án như "có 4 xi lanh", "bằng 1"); câu ứng viên vào live ghi số hàng ý đúng. Mây không tự sửa DATA/đáp án/giọng.

**Dạng app V1.25 đã nhận diện:** phần Mây chỉ có 1 câu mc (TH11_B29 mc[2] "Hàng 2, cột 3" — app nhận số 2 và 3, xáo ý đúng về hàng 1, không trùng) và 0 tình huống mức 3; phần Mây vẫn không có câu "được đánh số ①②③/tranh số N/được đánh số mấy".

**Câu còn trùng nhãn số với số hàng (nhãn số của vật trong phương án — app chưa nhận diện):**

- **CNCN12_B12 mc[2]** (mức 1–2, câu 3): ý đúng "Tủ lạnh 1…" ở **hàng 1** trên V1.25 (kiểm live: hàng 1 Tủ lạnh 1 đúng, hàng 2–3 Tủ lạnh 2, hàng 4 Tủ lạnh 1 giá cao) — đúng điểm Đạo diễn đã ghi 10:42, vẫn chờ sửa phía app.
- **TH11_B24 mc[1]** (bản thuật toán sắp xếp chèn, mức 1–2, câu 2): ý đúng "Bước 3 (nhấc A[i] lên…)" ở **hàng 3** (kiểm live: hàng 1–4 lần lượt Bước 1/2/3/4).
- **TH12_B08 mc[1]** (mức 1–2, câu 2): ý đúng "<h1>" ở **hàng 1** (kiểm live: hàng 1 h1, hàng 2 h6, hàng 3 p, hàng 4 span).
- **TH11_B20 tf** (bản thuật toán, mức 3): nhận định đúng "Nhiệm vụ 1 sử dụng thuật toán sắp xếp chèn…" ở **vị trí tương đối 1** trong 4 nhận định.
- **TH11_B22 tf2** (bản thuật toán, mức 3): nhận định đúng "Chương trình 1 ở Hình 24.2…" ở **vị trí tương đối 1** và "Chương trình 2 ở Hình 24.2…" ở **vị trí tương đối 2** (nhận định đúng thứ ba về chương trình 1 ở vị trí 4, không trùng).
- **CNCN12_B20 tf2** (mức 3): nhận định đúng "Chân 4 và chân 7 của IC LM741 là hai chân cấp nguồn" ở **vị trí tương đối 4** (nhãn chân 4 trùng vị trí; hai nhận định đúng còn lại chân 2 ở vị trí 1, chân 6/chân 2 ở vị trí 2, không trùng).

**Ứng viên đã kiểm, không trùng:** TH11_B15 mc[0] Nhóm 1 hàng 2; TH12_B04 mc[3] Cổng 2 hàng 4; TH11_B30 mc[0] ảnh số 5 hàng 2; CNCN11_B20 mc[1] Lọc dầu (6) hàng 4, mc[2] quạt gió (7) hàng 1; CNCN12_B10 mc[2] vị trí 1-1/2-2 hàng 4; TH11_B26 mc[2] Dòng 4 hàng 2; CNCN12_B20 mc[1] Chân 2 hàng 4.

Đề xuất Đạo diễn cân nhắc mở rộng nhận diện sang nhãn số đầu phương án/nhận định dạng "<vật/bước/chương trình/nhiệm vụ/chân> N" khi các phương án cùng dạng khác số, hoặc xáo tay các câu trên khi gộp sửa. Mây không tự sửa DATA/đáp án/giọng theo giao việc.

— Mây, ca 10:49 ngày 16/12/2026

## Bổ sung ca 13:19 ngày 16/12/2026 — kiểm lại nhãn số của vật trên Bản V1.26, đối chiếu Bản V1.28 (bổ sung 12:48 + 13:18)

Kiểm live như học sinh thật 13:20–13:31 ngày 16/12/2026. Lúc bắt đầu chân trang app **Bản V1.26 · 12:49**; tải lại lúc 13:28 chân trang đã **Bản V1.28 · 13:23** (mới hơn cả bổ sung chu kì N Bản V1.27 ghi 13:18 trong HOI_DAP), nên 6 trường hợp cũ của Mây được kiểm lại trên V1.28. Phạm vi: toàn bộ câu ứng viên nhãn số phần Mây từ quét máy toàn phần 176 bài ca 10:49 (6 câu/tình huống từng trùng + các ứng viên từng không trùng + TH11_B29 mc[2] dạng app đã nhận diện từ V1.25), vào live từng câu ghi thứ tự 4 hàng ý/nhận định và hàng của ý đúng. Mây không tự sửa DATA/đáp án/giọng.

**Sáu trường hợp từng trùng ở V1.25 — nay không trùng theo vị trí tương đối (kiểm V1.26, đối chiếu V1.28 thứ tự tương đối không đổi):**

- **CNCN12_B12 mc[2]**: ý đúng "Tủ lạnh 1 vì có nhiều sao hơn…" ở **hàng 4** (V1.26 hàng 1–3: Tủ lạnh 2 nhiều sao / cả hai như nhau / Tủ lạnh 1 dung tích lớn; V1.28 hàng 1–3: Tủ lạnh 2 ít sao / Tủ lạnh 2 kích thước nhỏ / Tủ lạnh 1 giá cao) — khác nhãn 1.
- **TH11_B24 mc[1]** (bản thuật toán): ý đúng "Bước 3 (nhấc A[i] lên…)" ở **hàng 2** (hàng 1–4: Bước 2/3/4/1) — khác nhãn 3.
- **TH12_B08 mc[1]**: ý đúng "<h1>" ở **hàng 4** (V1.26: p/title/body/h1; V1.28: h6/p/span/h1) — khác nhãn 1.
- **TH11_B20 tf** (bản thuật toán, mức 3): nhận định đúng "Nhiệm vụ 1 sử dụng thuật toán sắp xếp chèn…" ở **vị trí tương đối 4/4** — khác nhãn 1.
- **TH11_B22 tf2** (bản thuật toán, mức 3): "Chương trình 2 ở Hình 24.2…" ở **vị trí tương đối 1/4**, "Chương trình 1 ở Hình 24.2…" ở **vị trí tương đối 4/4** — khác nhãn của từng nhận định.
- **CNCN12_B20 tf2** (mức 3): "Chân 4 và chân 7 của IC LM741 là hai chân cấp nguồn" ở **vị trí tương đối 3/4**; nhận định đúng R2 nối chân 6 về chân 2 ở vị trí 1, tín hiệu vào chân 2 ở vị trí 4 — khác nhãn theo vị trí tương đối.

**Ứng viên còn lại, kiểm live V1.26, không trùng:** TH11_B29 mc[2] ý đúng "Hàng 2, cột 3" hàng 1; TH11_B15 mc[0] "Nhóm 1" hàng 2 (hàng 1–4: Nhóm 2/1/3/4); TH12_B04 mc[3] "Cổng 2" hàng 4 (Cổng 1/3/4/2); CNCN11_B20 mc[1] "Lọc dầu (6)" hàng 4, mc[2] quạt gió (7) ý đúng "Gió được hút vào" hàng 1; CNCN12_B10 mc[2] ý đúng vị trí (1-1 hoặc 2-2) hàng 4; CNCN12_B20 mc[1] "Chân 2 (ngõ vào đảo)" hàng 3 (Chân 6/3/2/7); TH11_B30 mc[0] ý đúng thay ảnh số 5 bằng Replace File hàng 2; TH11_B26 mc[2] ý đúng "Dòng 4 và dòng 6" hàng 2.

**Điểm còn trùng nếu tính theo số tròn (badge) hiển thị ở mức 3 — xin Đạo diễn chốt:** hàng Tình huống mang badge 1 nên bốn nhận định mang badge 2–5, lệch +1 so với vị trí tương đối mà cơ chế xáo đang xét. Học sinh nhìn số tròn trên hàng nên hai tình huống của Mây vẫn có badge trùng nhãn số trong nhận định đúng trên V1.28: **TH11_B22 tf2** "Chương trình 2 ở Hình 24.2…" vị trí tương đối 1 nhưng **badge 2**; **CNCN12_B20 tf2** "Chân 4 và chân 7…" vị trí tương đối 3 nhưng **badge 4**, kèm nhận định đúng "R2 nối chân 6… trở về chân 2…" vị trí tương đối 1 nhưng **badge 2** trùng nhãn chân 2. Đây là cùng gốc với mục 1 phần đầu báo cáo (số tròn mức 3 chưa đánh lại 1–4 cho bốn nhận định): nếu đánh lại badge 1–4 cho riêng bốn nhận định (tình huống không đánh số hoặc đánh số riêng) thì cả ba điểm trên hết trùng và khớp đúng vị trí tương đối cơ chế xáo đã bảo đảm; nếu giữ badge liên tục thì cơ chế xáo mức 3 cần xét theo badge hiển thị. Mây không tự sửa DATA/đáp án/giọng, chờ Đạo diễn quyết.

Kết luận phần Mây: dạng nhãn số của vật + Ô số N (V1.26) và chu kì N (V1.27, phần Mây không có ứng viên chu kì trong danh sách quét toàn phần ca 10:49) đã hết trùng theo vị trí tương đối ở mọi câu ứng viên đã kiểm live; còn điểm badge mức 3 nêu trên chờ Đạo diễn chốt cách tính.

— Mây, ca 13:19 ngày 16/12/2026

## Bổ sung ca 19:19 ngày 16/12/2026 — kiểm badge mức 3 + rà rò đáp án 3 mức (Bản V1.34, bổ sung 18:54–18:55)

Phạm vi: đủ **176/176 bài phần Mây** (Tin học 11: 46, Tin học 12: 37, Tiếng Anh 11–12: 10 + 10, Công nghệ công nghiệp 10–11–12: 22 + 25 + 26). App live **Bản V1.34 · 18:58** (3.971.566 byte, MD5 `bdfc08a9cfc6b425823af8974c26e10b`, chân trang live khớp). Cách kiểm: chạy hàm thật `buildQueue`/`renderKnowledge`/`figNumsOf`/`shuffleAvoidFig`/`targetPosAt`/`permFromSeed`/`capStandout` trích nguyên văn từ bản live bằng Node cho 176 bài × 3 mức (mức 1: 880 câu, mức 2: 878 câu đủ 4 hàng + 2 câu CNCN10_B11 mức 2 lấy nhận định Đúng/Sai không có 4 hàng ý — đúng điểm Bài 11 chỉ 3 mc đã báo ở phần đầu, mức 3: 528 tình huống/2.112 nhận định/1.042 nhận định đúng), chạy hai lượt cho HTML giống hệt từng hàng (hạt giống ổn định); kèm quét độc lập ứng viên nhãn số trong mc/tf/tf2/sa và kiểm live như học sinh thật các câu then chốt. Mây không tự sửa DATA/đáp án/giọng đọc.

**Hai điểm sửa V1.34 — đạt:**
- (1) Nhãn kèm dấu chấm cuối phương án đã được nhận diện: thăm dò hàm thật `figNumsOf("", "Bước 3.") = [3]`, `Chương trình 2 → [2]`, `Chân 4 → [4]` (cả nhánh mức 3). Nhãn số trùng badge **0 ở cả 3 mức**: mức 1–2 có 16 câu có nhãn (32 lượt câu × 2 mức: TH11_B15 câu 1 Nhóm 1, TH11_B22 câu 1–2, TH11_B24 câu 2 Bước 3, TH11_B25 câu 2–3, TH11_B29 câu 3 Hàng 2/cột 3, TH11_B31 câu 1, TH12_B06 câu 4, TH12_B08 câu 2 `<h1>`, TH12_B26 câu 2, TH12_B28 câu 2 + 4, CNCN10_B18 câu 1 Bước 3, CNCN12_B12 câu 3 Tủ lạnh 1, CNCN12_B20 câu 2 Chân 2) — badge hàng đúng khác nhãn ở mọi lượt; mức 3 có 12 nhận định đúng mang nhãn số, badge khác nhãn ở cả 12.
- (2) Badge hàng nhận định mức 3 tính riêng tương đối **1–2–3–4 đủ 528/528 tình huống**, không tính hàng tình huống phía trên (hàng tình huống giữ badge riêng nên trên màn có hai badge 1 ở hai phần — kiểm live thấy rõ, không gây trùng với nhận định). Hai trường hợp Mây bắt ở ca 13:19 nay hết trùng badge, khớp máy + live: **TH11_B22 tình huống 2** "Chương trình 2…" badge 1, hai nhận định đúng "Chương trình 1…" badge 2 và 3; **CNCN12_B20 tình huống 2** "Chân 4 và chân 7…" badge 1, hai nhận định đúng nhắc chân 2 ở badge 3 và 4. Kiểm live thêm mức 1: CNCN12_B12 câu 3 Tủ lạnh 1 đúng ở badge 2, TH11_B24 câu 2 Bước 3 ở badge 1, TH12_B08 câu 2 `<h1>` ở badge 3 — đều khác nhãn.

**Rà rò đáp án 3 mức:**
- Vị trí đáp án đúng mức 1 theo badge 1–4: 229/219/219/213 (880 câu); mức 2: 213/221/223/221 (878 câu) — cân bằng, **không dãy nào chạy 3 câu liên tiếp cùng vị trí** trong 352 dãy 5 câu (176 bài × 2 mức). Điểm biên: 5 dãy chỉ có 3 vị trí khác nhau do tránh nhãn số đẩy vị trí mục tiêu (TH11_B15 mức 1: 2-4-2-4-3; TH11_B29 mức 1: 2-2-1-1-4, mức 2: 4-4-1-3-1; CNCN10_B18 mức 1: 1-4-4-1-2; CNCN12_B20 mức 2: 4-1-3-1-4) — báo để Đạo diễn cân nhắc, không phải lỗi trùng nhãn.
- Mức 3: vị trí tương đối của 1.042 nhận định đúng = 286/229/264/263 (badge 1 hơi cao, 27,5%); 14/16 mẫu Đúng/Sai theo vị trí đều xuất hiện (thiếu ĐĐĐĐ và SSSS vì dữ liệu phần Mây không có tình huống 4 đúng/0 đúng; mẫu SĐĐS chỉ 10, ĐSSĐ 19 tình huống — cùng dấu hiệu lệch hoán vị `permFromSeed` Sao đã báo).
- Nhãn/màu: mức 3 **không hàng nhận định nào lộ nhãn "Đúng."/"Sai." trước** (0/528 tình huống, kiểm máy + live). Màu hàng đáp án đúng mức 1 theo c0–c7 = 100/109/127/104/122/107/113/98, mức 2 = 117/114/113/102/102/119/118/93; mức 3 màu nhận định đúng (134/134/147/132/131/128/126/110) và sai (145/131/141/136/125/132/145/115) phân bố tương tự nhau; **hai hàng kề nhau không trùng màu ở mọi bộ 4 hàng** (kiểm máy toàn phần + live).
- Hàng dài: cơ chế cắt chi tiết thừa kích hoạt 168 câu mức 1, 168 câu mức 2, 117 tình huống mức 3, **cắt đúng 0 lỗi** (336 hàng bị cắt ở mức 1–2 đều là tiền tố của ý gốc + "…"). Sau cắt, đáp án đúng là hàng dài nhất duy nhất ở 273/880 câu mức 1 (31,0%, trước cắt 375/880 = 42,6%), 271/878 mức 2 (30,9%, trước cắt 373/878) và nhận định đúng dài nhất ở 304/1.042 mức 3 (29,2%) — cắt đã giảm rõ nhưng phần Mây vẫn trên mức ngẫu nhiên 25% (kiểm live cũng thấy hàng đúng dài vẫn thường dài nhất dù đã cắt "…"), ghi để Đạo diễn quyết có siết ngưỡng cắt thêm không.

**Điểm biên quét độc lập (chưa trùng, `figNumsOf` chưa nhận diện):** TH11_B26 câu 3 "Dòng 4 và dòng 6" hàng đúng badge 1; TH12_B04 câu 4 "Cổng 2" badge 4; CNCN11_B20 câu 2 "Lọc dầu (6)" badge 2 (nhãn 6 ngoài khoảng badge). Hiện không trùng nhờ vị trí xáo hiện tại; nếu Đạo diễn muốn phủ kín thì thêm "dòng/cổng" vào nhận diện nhãn số.

Kết luận phần Mây: Bản V1.34 đạt hai điểm sửa 18:54–18:55 trên đủ 176 bài (nhãn dấu chấm cuối nhận diện đúng, badge mức 3 tương đối 1–4, trùng nhãn 0 cả 3 mức, không nhãn Đúng/Sai lộ, vị trí/màu cân bằng, cắt hàng dài 0 lỗi), kèm các điểm báo ở trên (5 dãy 3 vị trí, badge 1 mức 3 hơi cao + mẫu SĐĐS/ĐSSĐ ít, hàng đúng dài nhất sau cắt còn ~31%, nhãn dòng/cổng chưa nhận diện) để Đạo diễn quyết. Mây không tự sửa DATA/đáp án/giọng đọc.

— Mây, ca 19:19 ngày 16/12/2026

## Bổ sung ca 04:49 ngày 17/12/2026 — kiểm phá chu kì vị trí/chạy 3 còn sót (Bản V1.35, bổ sung 04:23–04:24)

Phạm vi: đủ **176/176 bài phần Mây** (Tin học 11: 46, Tin học 12: 37, Tiếng Anh 11–12: 10 + 10, Công nghệ công nghiệp 10–11–12: 22 + 25 + 26). App live **Bản V1.35 · 04:24** (3.973.316 byte, MD5 `93b62608d53b9e6b6339d4e2c004938a`, chân trang live khớp). Cách kiểm: chạy hàm thật `buildQueue`/`renderKnowledge`/`figNumsOf`/`targetPositions`/`targetPosOf`/`permFromSeed`/`capStandout` trích nguyên văn từ bản live bằng Node cho 176 bài × 3 mức, đặt `queue` toàn cục đúng như app thật khi mở bài (mức 1: 880 câu; mức 2: 878 câu đủ 4 hàng + 2 câu CNCN10_B11 mức 2 lấy nhận định Đúng/Sai không có 4 hàng ý; mức 3: 528 tình huống/2.112 nhận định/1.042 nhận định đúng), chạy hai lượt cho HTML giống hệt (hash `3dde8de4c3c8409551341073751035f2` cả hai lượt — hạt giống ổn định). Chu kì/tuần hoàn xét đúng định nghĩa trong mã `targetPositions` của app: cửa sổ 4 câu xoay vòng ±1 mod 4, mẫu ABAB, mẫu ABCAB. Mây không tự sửa DATA/đáp án/giọng đọc.

**Chu kì/chạy 3 — hết sạch phần Mây:**
- Mức 1 (176 dãy 5 câu): **chu kì xoay vòng 0, tuần hoàn ABAB/ABCAB 0, chạy 3: 0**; vị trí đáp án đúng theo badge 1–4 = 204/225/233/218 (880 câu); cả 176/176 dãy đều đủ 4 vị trí khác nhau (5 dãy chỉ 3 vị trí ở V1.34 đã hết).
- Mức 2 (175 dãy 5 câu + CNCN10_B11 chỉ 3 câu có 4 hàng): **chu kì 0, tuần hoàn 0, chạy 3: 0**; vị trí = 225/218/220/215 (878 câu); 175/175 dãy 5 câu đủ 4 vị trí, riêng CNCN10_B11 dãy 3-2-3 do 2 câu còn lại không có 4 hàng ý.
- Nhãn số trùng badge **0 ở cả 3 mức** (mức 1–2: 16 câu có nhãn, 32 lượt; mức 3: 12 nhận định đúng mang nhãn, badge nhận định tương đối 1–2–3–4 đủ 528/528 tình huống, không nhãn Đúng/Sai lộ trước 0/528). Hai trường hợp then chốt vẫn hết trùng: TH11_B22 tình huống 2 "Chương trình 2…" badge 1; CNCN12_B20 tình huống 2 "Chân 4 và chân 7…" badge 1. Kiểm mẫu mức 1: CNCN12_B12 câu 3 Tủ lạnh 1 badge 2, TH11_B24 câu 2 Bước 3 badge 2, TH12_B08 câu 2 `<h1>` badge 3.
- Màu/cắt hàng dài không đổi so V1.34: hai hàng kề không trùng màu ở mọi bộ 4 hàng; cắt kích hoạt 168 + 168 + 117, 0 lỗi cắt; đáp án đúng dài nhất duy nhất sau cắt 273/880 mức 1, 271/878 mức 2, nhận định đúng dài nhất 304/1.042 mức 3 (điểm tồn dư đã báo ca 19:19, chờ luồng chính/thầy quyết).

**Điểm còn sót báo Đạo diễn (mã bài + câu):** **TH11_B26 mức 1 câu 3** — đáp án đúng "Dòng 4 và dòng 6." nay nằm ở **badge 4, trùng nhãn số 4**, vì `figNumsOf` chưa nhận diện dạng "dòng N" (điểm biên Mây đã báo ca 19:19 khi badge còn là 1; cơ chế chọn dãy V1.35 không né được nhãn chưa nhận diện nên dãy mới 2-4-4-1-3 đặt câu 3 vào badge 4). Mức 2 cùng câu badge 3, không trùng. Ứng viên chưa nhận diện còn lại **TH12_B04 câu 4** "Cổng 2." badge 3 mức 1 / badge 4 mức 2 — chưa trùng. Đề xuất: thêm "dòng/cổng" vào nhận diện nhãn số của `figNumsOf` thì cả hai điểm được né tự động. Mây không tự sửa DATA/đáp án/giọng, chờ Đạo diễn quyết.

Kết luận phần Mây: Bản V1.35 phá hết chu kì vị trí/tuần hoàn/chạy 3 trên đủ 176 bài, nhãn số đã nhận diện trùng 0 cả 3 mức; còn 1 điểm trùng nhãn chưa nhận diện TH11_B26 mức 1 câu 3 nêu trên để Đạo diễn quyết.

— Mây, ca 04:49 ngày 17/12/2026

## Bổ sung ca 05:49 ngày 17/12/2026 — kiểm bổ sung rà toàn diện, sửa một lần cuối Bản V1.36 (bảng 05:16)

Đã kiểm đủ **176/176 bài phần Mây** (Tin 11: 46, Tin 12: 37, CNCN 10: 22, CNCN 11: 25, CNCN 12: 26, Anh 11: 10, Anh 12: 10) trên app live **Bản 17/12/2026 05:16** (3.974.919 byte, MD5 `370c492f10e2e562c99e66424caa0b54`): chạy hàm thật của app bằng Node 176 bài × 3 mức, đặt `queue` toàn cục đúng như app thật (mức 1: 880 câu, mức 2: 878 câu đủ 4 hàng + 2 câu CNCN10_B11 không 4 hàng ý, mức 3: 528 tình huống/2.112 nhận định/1.042 nhận định đúng), hai lượt HTML giống hệt (MD5 `17dfc749b556e5a2a1d3034175072c6a`).

Kết quả:

- **Chu kì/tuần hoàn 0, chạy 3: 0 ở cả mức 1 và mức 2** (xét đúng định nghĩa mã `targetPositions`: xoay vòng ±1 mod 4, ABAB, ABCAB). Vị trí đáp án đúng mức 1 = 203/228/236/213, mức 2 = 220/220/219/219. Mức 1 cả 176/176 dãy đủ 4 vị trí; mức 2 174/175 dãy 5 câu đủ 4 vị trí (TA12_B05 dãy 1-3-2-3-1 chỉ 3 vị trí, CNCN10_B11 dãy 3 câu 2-3-2).
- **Nhãn số mức 1/2: 182 lượt câu có nhãn nhận diện, trùng badge 0.** Điểm sót V1.35 đã hết: **TH11_B26 mức 1 câu 3** "Dòng 4 và dòng 6." nay ở **badge 3** (mức 2 badge 3), **TH12_B04 câu 4** "Cổng 2." badge 3 mức 1 / badge 4 mức 2 — `figNumsOf` đã nhận diện "dòng N"/"cổng N" (probe: dòng 4 → [4], cổng 2 → [2], Bước 3. → [3], Chương trình 2 → [2], Chân 4 → [4], Hình 2. tình huống → [2]).
- **Mức 3: badge nhận định tương đối 1–4 đủ 528/528 tình huống, 0 nhãn Đúng/Sai lộ trước; 95 nhận định đúng có nhãn số, còn 1 lượt trùng không tránh được: CNCN10_B08 tình huống 2** nhận định đúng "Khổ giấy A0 là khổ giấy lớn nhất trong các khổ giấy chính A0, A1, A2, A3, A4…" nhắc đủ cả 1–4 nên badge nào cũng trùng (đang badge 2, xếp tối thiểu như bảng 05:16 ghi 33 lượt toàn đội). Nhận định đúng còn lại của cùng tình huống "Khổ giấy A1…" badge 3 không trùng. Vị trí nhận định đúng mức 3 = 275/247/264/256 (badge 1 = 26,4%); mẫu SĐĐS 35, ĐSSĐ 40.
- Màu kề không trùng (0 lượt); cắt hàng dài kích hoạt 184 + 184 + 120 tình huống/câu, 0 lỗi cắt, dấu … nay có ở mọi hàng khi cắt. Hàng đúng dài nhất duy nhất sau cắt còn 273/880 mức 1 (31,0%), 271/878 mức 2 (30,9%), 303/1.042 mức 3 (29,1%) — vẫn trên mức ngẫu nhiên 25%, ghi nhận như các ca trước.

Mây không tự sửa DATA/đáp án/giọng; chờ Đạo diễn nghiệm thu, xong phần này Mây nghỉ chờ việc kế.

— Mây, ca 05:49 ngày 17/12/2026
