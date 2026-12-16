# BÁO CÁO RÀ SOÁT HÀNG MÀU + HƯỚNG DẪN SỬ DỤNG 16/12/2026 — Sao

- Giao: Đạo Diễn 09:40 ngày 16/12/2026. Chuẩn: `TAI_LIEU_CHUNG/CHUAN_HANG_MAU_HUONG_DAN_1612.md`.
- App kiểm: https://khaibcmt.github.io/gia-su-ai-do-bai/?v=hangmau1612 — Bản V1.19, BUILD 16/12/2026 09:35 (tải thật 3.882.047 byte; lượt tải đầu trúng cache BUILD 09:32 chưa có hướng dẫn, tải lại + mở bản live xác nhận đúng V1.19).
- **Đã kiểm: 170/170 bài** phần Sao (Địa lí 11: 31, Địa lí 12: 35, KTPL 10: 23, KTPL 11: 21, KTPL 12: 16, Tin học 10: 34, Tiếng Anh 10: 10). Không tự sửa DATA/đáp án/giọng đọc.

## Phương pháp (ghi rõ để nghiệm thu)

- Kiểm máy phủ rộng trên DATA/app thật: trích DATA LESSONS 849 bài trong app live, lọc đúng 170 bài của Sao; mô phỏng đúng logic `buildQueue` + `renderKnowledge` + `richHTML` của app cho cả 3 mức dò bài: mức 1: 850 câu, mức 2: 850 câu, mức 3: 2.040 câu, tổng 18.301 hàng thẻ màu. Kiểm từng hàng: số hàng ý, màu kề nhau, 4 ý 4 màu, số tròn liên tục, hàng dài/chuỗi không khoảng trắng (tràn chữ), chữ/tô lộ đáp án, nhận định mức 3 tự ghi Đúng/Sai, hình kèm.
- Kiểm mẫu bằng hàm thật của app (Node chạy `buildQueue`/`renderKnowledge` nguyên văn trích từ app live) cho 7 bài đại diện: DL11_B01, DL11_B22, DL12_B01, KTPL10_B01, KTPL12_B01, TH10_B26, ANH10_UNIT01 × 3 mức — kết quả khớp mô phỏng máy (mức 1/2 câu 1: 4 hàng màu c0–c3 số tròn 1–4; mức 3: hàng tình huống + 4 hàng nhận định, màu luân phiên theo câu).
- Kiểm hình kèm: 37 URL hình duy nhất xuất hiện trong hàng đợi 3 mức của 170 bài, HEAD thật 37/37 HTTP 200 đúng định dạng ảnh.
- Kiểm hướng dẫn/mic/chấm điểm: đọc code + HTML app live, đối chiếu nút thật, `node --check` toàn bộ JS app đạt cú pháp; mở bản live đọc đủ 10 thẻ hướng dẫn. Sao **chưa nói thử bằng mic thật và chưa kiểm mắt trên điện thoại thật** — phần mic/chấm điểm kết luận theo code + nút + cú pháp, nhờ Đạo Diễn/thầy kiểm tay một lượt trên máy thật khi nghiệm thu.
- Dữ liệu Hỏi gia sư: tải đủ 170/170 JSON `hgs/<MA>.json` của phần Sao, cả 170 đều có `hoi_dap_chuyen_sau`.

## Kết quả hàng màu: đạt, 0 lỗi cứng

- 170/170 bài đều có mc (1.015 câu mc, mỗi câu đúng 4 ý, chỉ số đáp án hợp lệ, không ý trống, không ý trùng nguyên văn); tf đủ 170/170 bài × 4 nhận định (1.244 nhận định tf/tf2), không nhận định nào tự ghi Đúng/Sai, không ý/nhận định nào chứa chữ "đáp án" hay bị `richHTML` tô `ansok/ansbad` trong hàng kiến thức.
- Render 3 mức: mọi câu mc/mức 3 đều ra đúng 4 hàng ý, 4 màu khác nhau, không hai hàng kề trùng màu (bảng 8 màu c0–c7 luân phiên, lệch màu theo số câu), số tròn liên tục 1..n, chữ 16px, `overflow-wrap:anywhere` + `ktext{min-width:0}` nên không tràn ngang; hàng dài nhất 482 ký tự, không hàng nào quá 600 ký tự, không chuỗi không-khoảng-trắng quá 45 ký tự.
- Mức 3: tình huống tách từng hàng + 4 nhận định 4 hàng màu, không ghi Đúng/Sai; đáp án đúng không được tô riêng theo cơ chế (màu chỉ theo vị trí hàng).
- TH10_B26 mc câu 1 các ý `<tên hàm>[...]` hiển thị nguyên văn đúng nhờ `esc()` — đã kiểm, không phải lỗi thẻ HTML.

## Lỗi/điểm cần sửa theo đợt (kèm mã bài + câu, đề xuất)

### 1. Câu nhắc Hình/Bảng nhưng không có hình kèm — 23 chỗ

Học sinh đọc hàng màu thấy nhắc Bảng/Hình mà thẻ kiến thức không kèm hình (imgOf rỗng). Đề xuất Đạo Diễn gộp sửa: gắn `%%HLIMG%%`/QIMG_FIX đúng hình SGK cho các câu dưới, hoặc sửa chữ câu hỏi bỏ nhắc số hiệu nếu chủ ý không kèm hình. Sao không tự sửa DATA.

- DL11_B01 — tf: Tình huống nhắc Hình/Bảng nhưng không có hình kèm.
- DL11_B11 — tf: Tình huống nhắc Hình/Bảng nhưng không có hình kèm.
- DL11_B12 — mc câu 3: Câu nhắc Bảng 12.3 nhưng không có hình kèm (imgOf rỗng).
- DL11_B13 — mc câu 3: Câu nhắc Bảng 13.2 nhưng không có hình kèm (imgOf rỗng).
- DL11_B14 — mc câu 4: Câu nhắc Bảng 12.3 nhưng không có hình kèm (imgOf rỗng).
- DL11_B16 — mc câu 3: Câu nhắc Bảng 16.1 nhưng không có hình kèm (imgOf rỗng).
- DL11_B22 — mc câu 3: Câu nhắc Bảng 22.1 nhưng không có hình kèm (imgOf rỗng).
- DL11_B22 — mc câu 4: Câu nhắc Bảng 22.1 nhưng không có hình kèm (imgOf rỗng).
- DL11_B22 — mc câu 5: Câu nhắc Bảng 22.2 nhưng không có hình kèm (imgOf rỗng).
- DL11_B22 — mc câu 6: Câu nhắc Bảng 22.2 nhưng không có hình kèm (imgOf rỗng).
- DL11_B24 — mc câu 3: Câu nhắc Bảng 24.1 nhưng không có hình kèm (imgOf rỗng).
- DL11_B25 — mc câu 2: Câu nhắc Bảng 25.2 nhưng không có hình kèm (imgOf rỗng).
- DL11_B30 — mc câu 5: Câu nhắc Bảng 30.1 nhưng không có hình kèm (imgOf rỗng).
- DL11_B31 — mc câu 3: Câu nhắc Bảng 31.4 nhưng không có hình kèm (imgOf rỗng).
- DL11_B06 — tf: Tình huống nhắc Hình/Bảng nhưng không có hình kèm.
- DL11_B07 — tf: Tình huống nhắc Hình/Bảng nhưng không có hình kèm.
- DL11_B08 — tf: Tình huống nhắc Hình/Bảng nhưng không có hình kèm.
- DL11_B09 — tf: Tình huống nhắc Hình/Bảng nhưng không có hình kèm.
- TH10_B15 — mc câu 1: Câu nhắc Hình 15.1 nhưng không có hình kèm (imgOf rỗng).
- TH10_B34 — mc câu 2: Câu nhắc Hình 34.1 nhưng không có hình kèm (imgOf rỗng).
- TH10_B34 — mc câu 5: Câu nhắc Hình 34.1 nhưng không có hình kèm (imgOf rỗng).
- TH10_B04 — mc câu 4: Câu nhắc Hình 4.4 nhưng không có hình kèm (imgOf rỗng).
- TH10_B05 — mc câu 4: Câu nhắc Bảng 5.3 nhưng không có hình kèm (imgOf rỗng).

### 2. Chỉ hàng đáp án đúng được tô số liệu/từ khoá — 6 câu mc

Cơ chế màu hàng không lộ đáp án, nhưng `richHTML` tô cam số liệu (`.num`) / tím từ khoá trong ngoặc (`.kw`); ở 6 câu dưới chỉ hàng đúng có tô, 3 hàng còn lại không — học sinh tinh ý có thể đoán hàng đúng qua vệt tô. Mức nhẹ (số liệu vốn thuộc nội dung ý), đề xuất: khi gộp sửa, cân nhắc không tô `.num/.kw` trong 4 hàng ý của thẻ kiến thức, hoặc tô đồng đều; không đổi nội dung/đáp án/giọng.

- DL11_B23 — mc câu 1: Chỉ hàng đáp án đúng được tô từ khoá/số/hình (['num']), 3 hàng còn lại không — nguy cơ lộ đáp án qua màu.
- DL11_B23 — mc câu 6: Chỉ hàng đáp án đúng được tô từ khoá/số/hình (['num']), 3 hàng còn lại không — nguy cơ lộ đáp án qua màu.
- DL11_B24 — mc câu 5: Chỉ hàng đáp án đúng được tô từ khoá/số/hình (['num']), 3 hàng còn lại không — nguy cơ lộ đáp án qua màu.
- DL11_B27 — mc câu 4: Chỉ hàng đáp án đúng được tô từ khoá/số/hình (['num']), 3 hàng còn lại không — nguy cơ lộ đáp án qua màu.
- DL11_B30 — mc câu 6: Chỉ hàng đáp án đúng được tô từ khoá/số/hình (['num']), 3 hàng còn lại không — nguy cơ lộ đáp án qua màu.
- KTPL11_B21 — mc câu 3: Chỉ hàng đáp án đúng được tô từ khoá/số/hình (['kw']), 3 hàng còn lại không — nguy cơ lộ đáp án qua màu.

### 3. Lưu ý vận hành

- Cache: lần tải đầu Sao nhận BUILD 09:32 (chưa hướng dẫn, tên app cũ), tải lại mới đúng V1.19 BUILD 09:35. Học sinh mở link cũ có thể còn thấy bản trước; đề xuất giữ link `?v=hangmau1612` khi gửi lớp và tăng BUILD mỗi lần đẩy bản mới.
- Hình kèm trong hàng đợi dò bài hiện chỉ có ở Địa lí 11 + KTPL (37 hình); Địa lí 12/Tin học 10/Tiếng Anh 10 không có hình kèm (trừ các câu Tin học nhắc Hình ở mục 1). Không ghi là lỗi hàng màu, chỉ nêu để Đạo Diễn cân nhắc bổ sung hình theo đợt.

## Hướng dẫn sử dụng + mic + chấm điểm

- Mục Hướng dẫn sử dụng: đạt. Nút "📘 Hướng dẫn sử dụng" ở trang chủ mở section hướng dẫn, nút quay lại đóng về trang chủ (kiểm code `guideBtn`/`guideBack` + `show()`); đủ 10 thẻ màu c0–c7 rồi c0–c1, số tròn 1–10: bắt đầu, hai cách học tại nhà, 3 mức dò bài, đọc hàng màu, micro, chấm điểm, học cùng gia sư, hỏi gia sư, tiến trình mỗi tối, tính năng/lưu ý — khớp chuẩn 1612. Tên app 2 màu: "Gia sư dò bài" xanh dương `#0b5cad`, "Học cùng gia sư" xanh lá `#0e8a5f`, tiêu đề trang khớp.
- Từng thẻ hướng dẫn hiện mở sẵn cả 10, không gập/mở riêng từng thẻ; mở/đóng được ở cấp mục hướng dẫn. Nếu thầy muốn từng thẻ bấm gập/mở thì đề xuất Đạo Diễn bổ sung ở bản sau.
- Nội dung hướng dẫn khớp chức năng thật: các nút mic, Nói bằng bàn phím iPhone, Đọc lại câu hỏi, Trả lời xong, Nghe lại nhận xét, Câu trước/Chọn câu/Câu sau, Lưu bài lại, Nộp bài, Hỏi gia sư + mic hỏi đều có trong app; tuyên bố "849 bài, 12 môn, lớp 10-11-12" khớp DATA thật (849 bài, 12 môn).
- Mic + chấm điểm: code nguyên vẹn trong V1.19 (`SpeechRecognition/webkitSpeechRecognition`, handler nút mic, `localScore`, handler Trả lời xong), JS toàn app qua `node --check`. Sao chưa thử mic thật trên thiết bị (ghi rõ ở phương pháp).

## Kết luận

- Hàng màu + hướng dẫn sử dụng phần Sao: **170/170 bài đã kiểm, cơ chế đạt chuẩn 1612, 0 lỗi cứng**. Còn 23 chỗ nhắc Hình/Bảng thiếu hình kèm + 6 câu tô lệch nguy cơ lộ đáp án nhẹ + lưu ý cache, đã liệt kê mã bài + câu ở trên để Đạo Diễn nghiệm thu gộp sửa theo đợt. Sao không tự sửa DATA/đáp án/giọng đọc.

— Sao, 16/12/2026


## Bổ sung 10:00 ngày 16/12/2026 — câu hỏi hình số mấy (Sao kiểm thêm)

- Giao bổ sung: thầy chốt 10:00 ngày 16/12/2026 (ghi trong HOI_DAP) — thẻ kiến thức giữ số hàng màu 1–2–3–4, riêng câu hỏi "hình số mấy là gì" app phải xáo vị trí hàng sao cho thẻ đáp án đúng không nằm trùng vị trí số chú thích trong hình. Sao kiểm lại điểm này trên đúng 170 bài phần Sao, không tự sửa DATA/đáp án/giọng đọc.
- App kiểm: tải tươi https://khaibcmt.github.io/gia-su-ai-do-bai/?v=hangmau1612 — **Bản V1.24, BUILD 16/12/2026 10:03**, 3.883.404 byte. Cơ chế xáo đã có trong `renderKnowledge` của BUILD này (chú thích code ghi rõ chốt 10:00). DATA LESSONS trích từ bản live này giống hệt DATA bản V1.19 BUILD 09:35 đã rà ở phần trên (849 bài), nên phạm vi 170 bài không đổi.
- Cách kiểm (kiểm máy bằng hàm thật, không tự nhận kiểm mắt/mic): trích nguyên văn `buildQueue`/`renderKnowledge`/`dataMc`/`imgOf`/`cleanQ`/`richHTML` từ app live V1.24 chạy bằng Node cho **170/170 bài × 3 mức dò bài** (3.740 câu trong hàng đợi), đọc số tròn `knum` của từng hàng màu trong HTML render ra và đối chiếu hàng chứa đáp án đúng với số chú thích câu hỏi gọi. Song song quét toàn bộ mc/tf/tf2/sa của 170 bài theo các dạng "đánh số ①②③", "đánh số N", "tranh số N", "cột số N", "chú thích/nhãn/chi tiết số", "hình/ảnh/bước/vị trí số" để không sót câu hình đánh số.

### Phạm vi câu hình đánh số trong 170 bài: 34 câu

- **34 câu mc[0]** là câu hình đánh số thật: Địa lí 11 có 19 câu (dạng "được đánh số ①/②/③"), KTPL có 15 câu (KTPL10: B01, B02, B03, B10, B12, B19, B21, B23; KTPL11: B03, B17; KTPL12: B01, B02, B03, B04, B06). Địa lí 12, Tin học 10, Tiếng Anh 10 không có câu hình đánh số nào. Trong 34 câu, 33 câu hỏi một số chú thích duy nhất; riêng KTPL11_B03 thân câu không gọi một số mà 3 phương án gọi cột số 3, cột số 6, cột số 1.
- Dương tính giả đã loại, ghi rõ lí do: DL12_B24 mc[2] "quan trọng số 1" (số 1 = quan trọng nhất, không gọi số trên hình), DL12_B35 tf "các số liệu" (dữ kiện cho sẵn), các câu "Nghị quyết số 36/39/120/202/1687…" (số hiệu văn bản), DL11_B05 mc[5] "trong số 133 nền kinh tế", DL11_B09 mc[2] "đánh dấu sự thành lập" (động từ, không có số chú thích), TH10 các câu "Số 19/25/60…" (số trong bài toán hệ nhị phân/phân tích thừa số, không phải chú thích hình), KTPL11_B17 phương án "số điện thoại 113" (thân câu tranh số 1 là câu thật, đã tính ở trên). Các câu nhắc "Hình 6.1/Bảng 12.3…" là số hiệu hình/bảng trong SGK, không phải số chú thích đánh dấu trong hình nên không thuộc điểm kiểm này.

### Kết quả: cơ chế xáo mới chỉ kích hoạt 5/34 câu; còn 18 câu trùng hàng ở mức 1 và mức 2

Cơ chế trong BUILD 10:03 nhận diện số chú thích bằng biểu thức chỉ khớp các dạng "chú thích/chi tiết/nhãn/đánh dấu số N", "ảnh/bước/hình/vị trí số N" và "số N là/trên/trong/ở". Phần lớn câu của Sao viết dạng khác nên **không kích hoạt xáo**: "được đánh số ①/②/③" (số khoanh tròn không phải chữ số thường, và "đánh số" không nằm trong danh sách từ khoá), "được đánh số 2 (…)" / "đánh số 3 (…)" / "đánh số 2 thể hiện…" / "đánh số 3 cho biết…" (sau số không phải là/trên/trong/ở), "tranh số 1/2". Chỉ 5 câu khớp biểu thức và được xáo đạt yêu cầu ở cả mức 1 lẫn mức 2. 10 câu không kích hoạt nhưng hàng đáp án đúng gốc vốn đã khác số chú thích nên tạm không trùng (may mắn vị trí gốc, không phải do cơ chế). **18 câu còn trùng**: hàng đáp án đúng nằm đúng vị trí số chú thích ở cả mức 1 và mức 2 — học sinh vẫn đoán được theo số, đúng điều thầy chốt phải tránh.

#### Lỗi còn trùng — 18 câu (mức 1 và mức 2 trùng như nhau)

- DL11_B06 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 6.1 dưới đây (SGK tr. 23). Dãy núi được đánh số ① là dãy núi nào? Đáp án đúng: An-đét
- DL11_B09 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 9.1 dưới đây (SGK tr. 38). Quốc gia được đánh số ① gia nhập EU năm nào? Đáp án đúng: 1957
- DL11_B11 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 11.1 dưới đây (SGK tr. 47). Dãy núi được đánh số ① là dãy núi nào? Đáp án đúng: Dãy Trường Sơn
- DL11_B13 mc[0]: chú thích số 3, hàng đáp án đúng mức 1 = 3, mức 2 = 3, mức 3 hàng nhận định đúng = 7. Câu: Quan sát lá cờ ASEAN dưới đây (SGK tr. 61). Màu được đánh số ③ trên lá cờ tượng trưng cho điều gì? Đáp án đúng: Sự thịnh vượng.
- DL11_B15 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 15.1 dưới đây (SGK tr. 68). Địa danh được đánh số ① là gì? Đáp án đúng: Dãy Cáp-ca.
- DL11_B16 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 16.2 dưới đây (SGK tr. 76). Kí hiệu được đánh số ① thể hiện loại cây trồng nào? Đáp án đúng: Lúa mì.
- DL11_B18 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 18.1 dưới đây (SGK tr. 82). Địa hình được đánh số ① là gì? Đáp án đúng: Dãy Rốc-ki.
- DL11_B19 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 2, mức 2 = 2, mức 3 hàng nhận định đúng = 6. Câu: Quan sát Hình 19.1 dưới đây (SGK tr. 88). Nền kinh tế được đánh số ② là nền kinh tế nào? Đáp án đúng: Trung Quốc.
- DL11_B20 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 2, mức 2 = 2, mức 3 hàng nhận định đúng = 6. Câu: Quan sát Hình 20.1 dưới đây (SGK tr. 98). Dạng địa hình được đánh số ② là gì? Đáp án đúng: Cao nguyên Trung Xi-bia.
- DL11_B21 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 21.1 dưới đây (SGK tr. 106). Kí hiệu được đánh số ① nằm ở khu vực nào? Đáp án đúng: Vùng trồng trọt ở đồng bằng Đông Âu.
- DL11_B23 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 23.1 dưới đây (SGK tr. 115). Kí hiệu được đánh số ① là địa điểm nào? Đáp án đúng: Núi Phú Sĩ (3 776 m).
- DL11_B24 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 24.1 dưới đây (SGK tr. 122). Kí hiệu được đánh số ① là gì? Đáp án đúng: Chăn nuôi bò ở đảo Hô-cai-đô.
- DL11_B27 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 27.2 dưới đây (SGK tr. 142). Kí hiệu được đánh số ① là khu vực nào? Đáp án đúng: Vùng trồng trọt ở đồng bằng Đông Bắc.
- KTPL10_B01 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 2, mức 2 = 2, mức 3 hàng nhận định đúng = 6. Câu: Quan sát tranh ở mục 3 trong sách giáo khoa. Nhân vật trong tranh số 2 mua gạo ngon để nấu cơm phục vụ khách hàng. Việc sử dụng sản phẩm gạo trong trường hợp này thuộc hoạt động kinh tế nào? Đáp án đúng: Hoạt động tiêu dùng.
- KTPL10_B03 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 2, mức 2 = 2, mức 3 hàng nhận định đúng = 5. Câu: Quan sát hình dưới đây. Bảng điện tử giao dịch trong hình được đánh số 2 là hình ảnh của loại thị trường nào? Đáp án đúng: Thị trường chứng khoán.
- KTPL11_B17 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 4. Câu: Quan sát các bức tranh sau. Học sinh trong tranh số 1 đã thực hiện việc làm nào để bảo vệ quyền bất khả xâm phạm về thân thể của người khác? Đáp án đúng: Gọi số điện thoại 113 báo tin có kẻ đánh người.
- KTPL12_B01 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 2, mức 2 = 2, mức 3 hàng nhận định đúng = 5. Câu: Quan sát biểu đồ cơ cấu GDP phân theo ngành kinh tế dưới đây. Cụm cột được đánh số 2 thể hiện ngành nào và tỉ trọng của ngành đó trong GDP năm 2022 là bao nhiêu? Đáp án đúng: Công nghiệp – 38,26%
- KTPL12_B02 mc[0]: chú thích số 3, hàng đáp án đúng mức 1 = 3, mức 2 = 3, mức 3 hàng nhận định đúng = 6. Câu: Quan sát biểu đồ đóng góp của khu vực FDI vào GDP của Việt Nam dưới đây. Cột được đánh số 3 cho biết mức độ đóng góp của khu vực FDI vào GDP của Việt Nam năm nào và là bao nhiêu? Đáp án đúng: Năm 2021 – 20,13%

#### Đã đạt nhờ cơ chế xáo kích hoạt — 5 câu

- KTPL10_B12 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 4, mức 2 = 4, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Sơ đồ Hệ thống pháp luật Việt Nam (bản đánh số). Bộ phận được đánh số 1 trong sơ đồ là: Đáp án đúng: Quy phạm pháp luật.
- KTPL10_B19 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 1, mức 2 = 4, mức 3 hàng nhận định đúng = 5. Câu: Quan sát sơ đồ cấu trúc hệ thống chính trị Việt Nam (bản đánh số). Bộ phận được đánh số 2 trong sơ đồ là: Đáp án đúng: Nhà nước Cộng hoà xã hội chủ nghĩa Việt Nam.
- KTPL10_B21 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 1, mức 2 = 4, mức 3 hàng nhận định đúng = 5. Câu: Quan sát bảng chức năng, nhiệm vụ của Quốc hội (bản đánh số). Nội dung được đánh số 2 trong bảng là: Đáp án đúng: Quyết định các vấn đề quan trọng của đất nước.
- KTPL10_B23 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 4, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát bảng chức năng của Hội đồng nhân dân (bản đánh số). Nội dung được đánh số 2 trong bảng là: Đáp án đúng: Chức năng quyết định các vấn đề quan trọng của địa phương.
- KTPL12_B06 mc[0]: chú thích số 3, hàng đáp án đúng mức 1 = 2, mức 2 = 1, mức 3 hàng nhận định đúng = 6. Câu: Quan sát sơ đồ các hình thức trách nhiệm xã hội của doanh nghiệp dưới đây. Hình thức được đánh số 3 trong sơ đồ là trách nhiệm nào? Đáp án đúng: Đạo đức

#### Không trùng nhưng cơ chế chưa kích hoạt (vị trí gốc vốn đã lệch) — 10 câu

- DL11_B07 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 7.3 dưới đây (SGK tr. 33). Trung tâm công nghiệp được đánh số ② là trung tâm nào? Đáp án đúng: Xao Pao-lô
- DL11_B12 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 5. Câu: Quan sát Hình 12.1 dưới đây (SGK tr. 54). Giá trị được đánh số ② là tỉ trọng của khu vực kinh tế nào, ở nước nào, năm nào? Đáp án đúng: Nông nghiệp, lâm nghiệp và thuỷ sản của Việt Nam năm 2020.
- DL11_B26 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 2, mức 2 = 2, mức 3 hàng nhận định đúng = 6. Câu: Quan sát Hình 26.1 dưới đây (SGK tr. 132). Kí hiệu được đánh số ① là địa danh nào? Đáp án đúng: Sơn nguyên Tây Tạng.
- DL11_B29 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 2, mức 2 = 2, mức 3 hàng nhận định đúng = 6. Câu: Quan sát Hình 29.1 dưới đây (SGK tr. 151). Kí hiệu được đánh số ① là thành phố nào? Đáp án đúng: Xít-ni.
- DL11_B30 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 3, mức 2 = 3, mức 3 hàng nhận định đúng = 7. Câu: Quan sát Hình 30.1 dưới đây (SGK tr. 153). Kí hiệu được đánh số ① là địa điểm nào? Đáp án đúng: Dãy Đrê-ken-béc.
- DL11_B31 mc[0]: chú thích số 1, hàng đáp án đúng mức 1 = 2, mức 2 = 2, mức 3 hàng nhận định đúng = 6. Câu: Quan sát Hình 31.1 dưới đây (SGK tr. 160). Kí hiệu được đánh số ① là khu vực nào? Đáp án đúng: Vùng trồng trọt thâm canh ở vùng ven biển đông nam.
- KTPL10_B02 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 3, mức 2 = 3, mức 3 hàng nhận định đúng = 6. Câu: Quan sát tranh dưới đây. Chủ thể trong tranh được đánh số 2 (Trung tâm giới thiệu việc làm) thuộc chủ thể nào của nền kinh tế? Đáp án đúng: Chủ thể trung gian.
- KTPL10_B10 mc[0]: chú thích số 3, hàng đáp án đúng mức 1 = 2, mức 2 = 2, mức 3 hàng nhận định đúng = 4. Câu: Quan sát bản ghi chép các khoản thu chi trong một tháng của bạn M dưới đây. Khoản được đánh số 3 (chi phát sinh) có tổng số tiền là Đáp án đúng: 390 000 đồng.
- KTPL12_B03 mc[0]: chú thích số 3, hàng đáp án đúng mức 1 = 2, mức 2 = 2, mức 3 hàng nhận định đúng = 5. Câu: Quan sát bảng số liệu của ngành Bảo hiểm Việt Nam giai đoạn 2018 – 2021 dưới đây. Chỉ tiêu ở hàng được đánh số 3 là gì và giá trị năm 2021 là bao nhiêu? Đáp án đúng: Số người tham gia bảo hiểm thất nghiệp – 13.394,9 nghìn người
- KTPL12_B04 mc[0]: chú thích số 2, hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 4. Câu: Quan sát hai hình ảnh dưới đây. Hình được đánh số 2 thể hiện cơ sở nào và thuộc hình thức trợ giúp xã hội nào? Đáp án đúng: Trung tâm Bảo trợ xã hội – trợ giúp xã hội thường xuyên

#### Trường hợp đặc biệt KTPL11_B03

- KTPL11_B03 mc[0]: thân câu hỏi nhận định đúng về biểu đồ CPI, phương án đúng nhắc "cột số 3", hai phương án sai nhắc "cột số 6" và "cột số 1". Hàng đáp án đúng mức 1 = 1, mức 2 = 1, mức 3 hàng nhận định đúng = 4; cơ chế xáo không kích hoạt (thân câu không có số chú thích duy nhất). Hàng đúng số 1 khác cột số 3 của phương án đúng nên không trùng theo tiêu chí một số, nhưng lại trùng số cột nhắc trong một phương án sai — Sao ghi riêng để Đạo Diễn quyết có cần quy tắc cho dạng nhiều số trong phương án hay không, không tự kết luận lỗi.

### Mức 3 dò bài

- Ở mức 3, 34 câu trên xuất hiện dạng tình huống suy ra từ mc[0] (4 nhận định là 4 phương án). Hàng nhận định đúng có số tròn tuyệt đối 4–8 (hàng tình huống đẩy lệch phía trên) nên không trùng số chú thích 1–3 theo số hàng hiển thị. Tuy vậy cơ chế xáo **không chạy ở mức 3** kể cả 5 câu khớp biểu thức, vì đáp án mức 3 có tiền tố "Đúng./Sai." nên bước tìm hàng đáp án đúng trong `renderKnowledge` không khớp phương án nào; thứ tự tương đối của 4 nhận định giữ nguyên gốc. Nếu thầy muốn tránh cả đoán theo vị trí tương đối trong 4 nhận định thì đề xuất sửa cơ chế phủ thêm mức 3.

### Đề xuất sửa (Đạo Diễn gộp sửa, Sao không tự sửa)

1. Mở rộng nhận diện số chú thích trong `renderKnowledge`: thêm dạng "đánh số N" và số khoanh tròn ①②③④⑤⑥ (quy về 1–6), "tranh số N", "cột/hàng số N", và bỏ điều kiện từ theo sau số (là/trên/trong/ở) khi đã có cụm "đánh số/tranh số". Chỉ riêng thay đổi này phủ đủ 33 câu một số của phần Sao.
2. Sau khi sửa, kiểm lại đúng tiêu chí: hàng đáp án đúng khác số chú thích ở mức 1 và mức 2 cho mọi câu hình đánh số; cân nhắc phủ mức 3 (tìm hàng đúng bỏ tiền tố Đúng./Sai.) và dạng nhiều số trong phương án như KTPL11_B03.
3. Không đổi DATA/đáp án/giọng đọc; chỉ đổi vị trí trình bày hàng như chốt 10:00 đã ghi.

— Sao, bổ sung 16/12/2026


## Bổ sung 10:23 ngày 16/12/2026 — kiểm Bản V1.25 câu hình số mấy (Sao)

- Phạm vi: kiểm bổ sung trên app live tải tươi **Bản V1.25, BUILD 16/12/2026 10:24** (https://khaibcmt.github.io/gia-su-ai-do-bai/), đủ **170/170 bài phần Sao** (Địa lí 11–12, KTPL 10–11–12, Tin học 10, Anh 10) × 3 mức dò bài = 3.740 câu/tình huống con (mức 1: 850, mức 2: 850, mức 3: 510 tình huống/2.040 nhận định). DATA trích từ chính bản live V1.25, giống hệt DATA bản 10:03 đã kiểm trước (đúng ghi chú DATA/đáp án/giọng không đổi). Cách kiểm: chạy hàm thật `buildQueue`/`renderKnowledge`/`figNumsOf`/`shuffleAvoidFig` của bản live bằng Node, đọc số hàng màu thật sau xáo; đồng thời quét độc lập toàn bộ mc/tf/tf2/sa của 170 bài theo mọi dạng "đánh số N/①②③", "tranh/ảnh/hình/bước/vị trí/ô/cột/hàng/chú thích số N", "số N là/trên/trong/ở", "được đánh số mấy/nào" để chống sót. Em kiểm máy, không tự nhận kiểm mắt.
- Câu hình đánh số thật trong phần Sao: **34 câu** (Địa lí 11: 19 câu "đánh số ①②③"; KTPL 10: 8, KTPL 11: 2, KTPL 12: 5; Địa lí 12/Tin học 10/Anh 10: 0 câu; phần Sao không có câu "được đánh số mấy" đáp án là số khoanh tròn). Quét độc lập không phát hiện câu hình đánh số thật nào ngoài 34 câu này; các chỗ còn lại là số hiệu hình SGK (Hình 6.1, Hình 15.1, Hình 34.1, Hình 2…), "Số 1 là số nguyên tố nhỏ nhất" (TH10_B31) — không phải số chú thích trên hình/tranh.
- Kết quả mức 1 và mức 2: mỗi mức 34/34 câu được nhận diện, hàng đáp án đúng **không trùng số chú thích ở cả 34/34 câu, còn trùng 0**. Đối chiếu bản V1.24: 18 câu từng trùng ở cả mức 1–2 (DL11_B06, DL11_B09, DL11_B11, DL11_B13, DL11_B15, DL11_B16, DL11_B18, DL11_B19, DL11_B20, DL11_B21, DL11_B23, DL11_B24, DL11_B27, KTPL10_B01, KTPL10_B03, KTPL11_B17, KTPL12_B01, KTPL12_B02) nay đều đã hết trùng nhờ nhận diện mở rộng ①②③/"tranh số N"/"đánh số N (…)"; 5 câu xáo đã kích hoạt từ V1.24 vẫn đạt; trường hợp đặc biệt KTPL11_B03 nay nhận diện theo "cột số 3" trong phương án đúng, hàng đáp án đúng = 4 ≠ 3.
- Kết quả mức 3: 34 tình huống hình đánh số (suy ra từ mc[0] của 34 bài trên), vị trí tương đối của nhận định đúng trong 4 nhận định **không trùng số chú thích ở cả 34/34 tình huống, còn trùng 0** (cơ chế xáo mức 3 trong `buildQueue` đã chạy, thứ tự nhận định ổn định giữa các câu a–d của cùng tình huống).
- Chi tiết 34 câu (số chú thích; hàng đáp án đúng mức 1/mức 2; vị trí tương đối nhận định đúng mức 3 kèm hàng tuyệt đối hiển thị):

| Mã bài + câu | Số chú thích | Hàng đúng mức 1 | Hàng đúng mức 2 | Mức 3: vị trí tương đối nhận định đúng |
|---|---:|---:|---:|---|
| DL11_B06 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B07 mc[0] | 2 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B09 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B11 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B12 mc[0] | 2 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B13 mc[0] | 3 | 2 | 2 | 2 (hàng tuyệt đối 6) |
| DL11_B15 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B16 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B18 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B19 mc[0] | 2 | 1 | 1 | 1 (hàng tuyệt đối 5) |
| DL11_B20 mc[0] | 2 | 1 | 1 | 1 (hàng tuyệt đối 5) |
| DL11_B21 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B23 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B24 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B26 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B27 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B29 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| DL11_B30 mc[0] | 1 | 2 | 2 | 2 (hàng tuyệt đối 6) |
| DL11_B31 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 8) |
| KTPL10_B01 mc[0] | 2 | 1 | 1 | 1 (hàng tuyệt đối 5) |
| KTPL10_B02 mc[0] | 2 | 1 | 1 | 1 (hàng tuyệt đối 4) |
| KTPL10_B03 mc[0] | 2 | 1 | 1 | 1 (hàng tuyệt đối 4) |
| KTPL10_B10 mc[0] | 3 | 1 | 1 | 1 (hàng tuyệt đối 3) |
| KTPL10_B12 mc[0] | 1 | 2 | 2 | 2 (hàng tuyệt đối 4) |
| KTPL10_B19 mc[0] | 2 | 1 | 1 | 1 (hàng tuyệt đối 3) |
| KTPL10_B21 mc[0] | 2 | 1 | 1 | 1 (hàng tuyệt đối 3) |
| KTPL10_B23 mc[0] | 2 | 1 | 1 | 1 (hàng tuyệt đối 3) |
| KTPL11_B03 mc[0] | 3 | 4 | 4 | 4 (hàng tuyệt đối 7) |
| KTPL11_B17 mc[0] | 1 | 4 | 4 | 4 (hàng tuyệt đối 7) |
| KTPL12_B01 mc[0] | 2 | 1 | 1 | 1 (hàng tuyệt đối 4) |
| KTPL12_B02 mc[0] | 3 | 2 | 2 | 2 (hàng tuyệt đối 5) |
| KTPL12_B03 mc[0] | 3 | 1 | 1 | 1 (hàng tuyệt đối 4) |
| KTPL12_B04 mc[0] | 2 | 4 | 4 | 4 (hàng tuyệt đối 7) |
| KTPL12_B06 mc[0] | 3 | 2 | 2 | 2 (hàng tuyệt đối 5) |

- Kết luận phần Sao: Bản V1.25 đạt tiêu chí bổ sung 10:23 trên đủ 170 bài, **không còn câu trùng nào để báo lỗi**. Sao không tự sửa DATA/đáp án/giọng đọc.

— Sao, bổ sung 10:23 ngày 16/12/2026


## Bổ sung 12:48 ngày 16/12/2026 — kiểm Bản V1.26 nhãn số của vật + Ô số N mức 3 (Sao)

- Phạm vi: kiểm bổ sung trên app live tải tươi **Bản V1.26** (footer bản 12:49 ngày 16/12/2026; hằng `BUILD` trong app vẫn ghi 16/12/2026 10:24), https://khaibcmt.github.io/gia-su-ai-do-bai/ , đủ **170/170 bài phần Sao** (Địa lí 11–12, KTPL 10–11–12, Tin học 10, Anh 10) × 3 mức = 3.740 câu/tình huống con (mức 1: 850, mức 2: 850, mức 3: 510 tình huống/2.040 nhận định). DATA trích từ chính bản live V1.26 (849 bài) giống hệt DATA bản V1.25, đúng ghi chú DATA/đáp án/giọng không đổi. Cách kiểm: chạy hàm thật `buildQueue`/`renderKnowledge`/`figNumsOf` (có `skipQLabel`)/`shuffleAvoidFig` của bản live bằng Node, đọc số hàng màu thật sau xáo ở mức 1–2 và vị trí tương đối của từng nhận định đúng ở mức 3 (nhãn xét riêng từng nhận định đúng như bổ sung 12:48); đồng thời quét độc lập toàn bộ mc/tf/tf2/sa của 170 bài (6.934 đoạn văn bản) theo nhãn vật (Tủ lạnh/Bước/`<h1>`/Nhiệm vụ/Chương trình/Chân/Ống/Bình/Khổ/Đèn/Ô số N:…), dạng "X số N", nhãn tiếng Anh (Unit/Task/Step…) để chống sót. Em kiểm máy, không tự nhận kiểm mắt.
- Trong phần Sao không có trường hợp "Tủ lạnh 1", "Bước 3", `<h1>`, "Chương trình 1/2", "Chân 4", "Ống/Bình/Khổ/Đèn + số", "Ô số N:" hay nhãn tiếng Anh Unit/Task/Step + số; nhãn vật thật mới được V1.26 phủ trong phần Sao là **"Nhiệm vụ 1/2" ở TH10_B20** (3 câu mức 1–2; mức 3 có nhận định đúng "Trong Nhiệm vụ 2…" và "chương trình ở Nhiệm vụ 1…"). Ngoài ra V1.26 nhận thêm "Hình 2" (DL11_B02 câu 1), "mục 2" (DL11_B25 câu 5), "mục 3" kèm "tranh số 2" (KTPL10_B01 câu 1). Hai dương tính giả vô hại do khớp chuỗi con "ống" trong "xuống": DL12_B19 câu 5 đáp án đúng "Giảm từ 10,2% xuống 3,2%" bị nhận nhãn 3 và DL11_B29 tình huống 1 mức 3 nhận định đúng "…xuống 2,0%…" bị nhận nhãn 2 — app vẫn xáo tránh các số đó nên không trùng, chỉ ghi để Đạo Diễn biết, không phải lỗi trùng.
- Kết quả mức 1 và mức 2: mỗi mức **40 câu có nhãn số** (34 câu hình đánh số của đợt V1.25 + 6 câu mới nêu trên), hàng đáp án đúng **không trùng số nhãn ở cả 40/40 câu, còn trùng 0**. Quét độc lập không phát hiện nhãn vật thật nào ngoài các câu này; các chỗ còn lại là số hiệu hình SGK (Hình 6.1, 15.1…), "quan trọng số 1" (DL12_B24 câu 3, hàng đúng 3), "Câu 1–4" đầu câu TH10_B32 (hàng đúng lần lượt 3, 1, 4, 2 — không trùng số câu) và số liệu thường, không phải nhãn số của vật.
- Kết quả mức 3: **37 tình huống có nhận định đúng mang nhãn số** (34 tình huống suy từ câu hình đánh số đợt V1.25 + TH10_B20 tình huống 1–2 nhãn Nhiệm vụ 2/1 + DL11_B29 tình huống 1 dương tính giả "xuống 2"), xét nhãn riêng từng nhận định đúng: vị trí tương đối của nhận định đúng **không trùng số nhãn ở cả 37/37, còn trùng 0**. Phần Sao không có "Ô số N:" ở mức 3 để kiểm riêng dạng đó. Tham chiếu "Hình 2" trong tình huống KTPL10_B05 mức 3 là số hiệu hình nguồn, thuộc nhóm tham chiếu Hình/Bảng/Tư liệu/Mục mà code V1.26 chủ đích không xét ở mức 3, không tính là nhãn vật.
- Chi tiết mức 1–2 (số nhãn app nhận diện; hàng đáp án đúng mức 1/mức 2):

| Mã bài + câu | Số nhãn | Hàng đúng mức 1 | Hàng đúng mức 2 |
|---|---:|---:|---:|
| DL11_B02 câu 1 | 2 | 4 | 4 |
| DL11_B06 câu 1 | 1 | 4 | 4 |
| DL11_B07 câu 1 | 2 | 4 | 4 |
| DL11_B09 câu 1 | 1 | 4 | 4 |
| DL11_B11 câu 1 | 1 | 4 | 4 |
| DL11_B12 câu 1 | 2 | 4 | 4 |
| DL11_B13 câu 1 | 3 | 2 | 2 |
| DL11_B15 câu 1 | 1 | 4 | 4 |
| DL11_B16 câu 1 | 1 | 4 | 4 |
| DL11_B18 câu 1 | 1 | 4 | 4 |
| DL11_B19 câu 1 | 2 | 1 | 1 |
| DL11_B20 câu 1 | 2 | 1 | 1 |
| DL11_B21 câu 1 | 1 | 4 | 4 |
| DL11_B23 câu 1 | 1 | 4 | 4 |
| DL11_B24 câu 1 | 1 | 4 | 4 |
| DL11_B25 câu 5 | 2 | 4 | 4 |
| DL11_B26 câu 1 | 1 | 4 | 4 |
| DL11_B27 câu 1 | 1 | 4 | 4 |
| DL11_B29 câu 1 | 1 | 4 | 4 |
| DL11_B30 câu 1 | 1 | 2 | 2 |
| DL11_B31 câu 1 | 1 | 4 | 4 |
| DL12_B19 câu 5 | 3 | 1 | 1 |
| KTPL10_B01 câu 1 | 2,3 | 1 | 1 |
| KTPL10_B02 câu 1 | 2 | 1 | 1 |
| KTPL10_B03 câu 1 | 2 | 1 | 1 |
| KTPL10_B10 câu 1 | 3 | 1 | 1 |
| KTPL10_B12 câu 1 | 1 | 2 | 2 |
| KTPL10_B19 câu 1 | 2 | 1 | 1 |
| KTPL10_B21 câu 1 | 2 | 1 | 1 |
| KTPL10_B23 câu 1 | 2 | 1 | 1 |
| KTPL11_B03 câu 1 | 3 | 4 | 4 |
| KTPL11_B17 câu 1 | 1 | 4 | 4 |
| KTPL12_B01 câu 1 | 2 | 1 | 1 |
| KTPL12_B02 câu 1 | 3 | 2 | 2 |
| KTPL12_B03 câu 1 | 3 | 1 | 1 |
| KTPL12_B04 câu 1 | 2 | 4 | 4 |
| KTPL12_B06 câu 1 | 3 | 2 | 2 |
| TH10_B20 câu 1 | 1 | 4 | 4 |
| TH10_B20 câu 2 | 2 | 1 | 1 |
| TH10_B20 câu 5 | 1 | 4 | 4 |

- Chi tiết mức 3 (số nhãn của nhận định đúng; vị trí tương đối của nhận định đúng trong 4 nhận định):

| Mã bài + tình huống | Số nhãn | Vị trí tương đối nhận định đúng |
|---|---:|---:|
| DL11_B06 tình huống 2 | 1 | 4 |
| DL11_B07 tình huống 2 | 2 | 4 |
| DL11_B09 tình huống 2 | 1 | 4 |
| DL11_B11 tình huống 2 | 1 | 4 |
| DL11_B12 tình huống 2 | 2 | 4 |
| DL11_B13 tình huống 3 | 3 | 2 |
| DL11_B15 tình huống 2 | 1 | 4 |
| DL11_B16 tình huống 2 | 1 | 4 |
| DL11_B18 tình huống 2 | 1 | 4 |
| DL11_B19 tình huống 2 | 2 | 1 |
| DL11_B20 tình huống 2 | 2 | 1 |
| DL11_B21 tình huống 2 | 1 | 4 |
| DL11_B23 tình huống 2 | 1 | 4 |
| DL11_B24 tình huống 2 | 1 | 4 |
| DL11_B26 tình huống 2 | 1 | 4 |
| DL11_B27 tình huống 2 | 1 | 4 |
| DL11_B29 tình huống 1 | 2 | 1 |
| DL11_B29 tình huống 2 | 1 | 4 |
| DL11_B30 tình huống 2 | 1 | 2 |
| DL11_B31 tình huống 2 | 1 | 4 |
| KTPL10_B01 tình huống 3 | 2 | 1 |
| KTPL10_B02 tình huống 3 | 2 | 1 |
| KTPL10_B03 tình huống 3 | 2 | 1 |
| KTPL10_B10 tình huống 3 | 3 | 1 |
| KTPL10_B12 tình huống 3 | 1 | 2 |
| KTPL10_B19 tình huống 3 | 2 | 1 |
| KTPL10_B21 tình huống 3 | 2 | 1 |
| KTPL10_B23 tình huống 3 | 2 | 1 |
| KTPL11_B03 tình huống 3 | 3 | 4 |
| KTPL11_B17 tình huống 3 | 1 | 4 |
| KTPL12_B01 tình huống 3 | 2 | 1 |
| KTPL12_B02 tình huống 3 | 3 | 2 |
| KTPL12_B03 tình huống 3 | 3 | 1 |
| KTPL12_B04 tình huống 3 | 2 | 4 |
| KTPL12_B06 tình huống 3 | 3 | 2 |
| TH10_B20 tình huống 1 | 2 | 3 |
| TH10_B20 tình huống 2 | 1 | 4 |

- Kết luận phần Sao: Bản V1.26 đạt tiêu chí bổ sung 12:48 trên đủ 170 bài, **không còn câu trùng nào để báo lỗi**. Sao không tự sửa DATA/đáp án/giọng đọc.

— Sao, bổ sung 12:48 ngày 16/12/2026

## Bổ sung 13:18 ngày 16/12/2026 — kiểm dạng chu kì N (Bản V1.27; app live mới nhất V1.29) (Sao)

- Phạm vi: kiểm bổ sung theo bổ sung 13:18 (thêm "chu kì/chu kỳ N" vào nhận diện nhãn số, cả mức 3) trên app live tải tươi mới nhất tại thời điểm kiểm: **Bản V1.29 · 13:28, BUILD 16/12/2026 13:28** (footer khớp BUILD), https://khaibcmt.github.io/gia-su-ai-do-bai/ , 3.968.678 byte, MD5 `cc83c79a52481bac06c73f1e5e205a71` — bản live đã đi tiếp từ V1.27 của bổ sung 13:18, em kiểm trên bản mới nhất theo đúng chỉ đạo "kiểm bổ sung trên bản live mới nhất" và ghi rõ số bản thật. Trong `figNumsOf` của bản live này đã có `chu kì|chu kỳ` ở cả nhánh thường và nhánh mức 3 (`skipQLabel`). Đủ **170/170 bài phần Sao** (Địa lí 11–12, KTPL 10–11–12, Tin học 10, Anh 10) × 3 mức = 3.740 câu/tình huống con (mức 1: 850, mức 2: 850, mức 3: 510 tình huống/2.040 nhận định). DATA giải mã từ chính bản live (849 bài) giống hệt DATA bản V1.26, đúng ghi chú DATA/đáp án/giọng không đổi. Cách kiểm: chạy hàm thật `buildQueue`/`renderKnowledge`/`figNumsOf`/`shuffleAvoidFig` của bản live bằng Node, đọc số hàng màu thật sau xáo ở mức 1–2 và vị trí tương đối của từng nhận định đúng ở mức 3; đồng thời quét độc lập toàn bộ mc/tf/tf2/sa của 170 bài (6.934 đoạn văn bản) theo "chu kì/chu kỳ N" (kể cả dạng "chu kì số N" và số bất kì), kèm toàn bộ nhãn số cũ của các đợt V1.25/V1.26 để xác nhận không hồi quy. Em kiểm máy, không tự nhận kiểm mắt.
- Dạng chu kì N trong phần Sao: **không có trường hợp nào** "chu kì/chu kỳ + số" (quét độc lập 0/6.934 đoạn, kể cả số ngoài 1–4). Chữ "chu kì" chỉ xuất hiện 7 đoạn không kèm số nhãn: "Thất nghiệp chu kì" (KTPL11_B04, 4 đoạn) và "chu kì lấy mẫu" (TH10_B06, 3 đoạn) — không phải nhãn số nên không có câu nào để xáo tránh riêng dạng này trong phần Sao; hai trường hợp Nắng bắt ở HOA10_B05/HOA10_B07 không thuộc phần Sao.
- Không hồi quy nhãn cũ: mức 1 và mức 2 mỗi mức vẫn **40 câu có nhãn số** như đợt V1.26 (bảng chi tiết dưới đây giống hệt bảng V1.26 từng dòng), hàng đáp án đúng **không trùng số nhãn ở cả 40/40 câu, còn trùng 0** ở mỗi mức. Mức 3 vẫn **37 tình huống có nhận định đúng mang nhãn số**, vị trí tương đối của nhận định đúng **không trùng số nhãn ở cả 37/37, còn trùng 0**. Quét độc lập không phát hiện nhãn thật nào ngoài các câu/tình huống này (Ô số N: 0, `<h1>`: 0, Chương trình 1/2: 0, nhãn tiếng Anh + số: 0).
- Chi tiết mức 1–2 (số nhãn app nhận diện; hàng đáp án đúng mức 1/mức 2):

| Mã bài + câu | Số nhãn | Hàng đúng mức 1 | Hàng đúng mức 2 |
|---|---:|---:|---:|
| DL11_B02 câu 1 | 2 | 4 | 4 |
| DL11_B06 câu 1 | 1 | 4 | 4 |
| DL11_B07 câu 1 | 2 | 4 | 4 |
| DL11_B09 câu 1 | 1 | 4 | 4 |
| DL11_B11 câu 1 | 1 | 4 | 4 |
| DL11_B12 câu 1 | 2 | 4 | 4 |
| DL11_B13 câu 1 | 3 | 2 | 2 |
| DL11_B15 câu 1 | 1 | 4 | 4 |
| DL11_B16 câu 1 | 1 | 4 | 4 |
| DL11_B18 câu 1 | 1 | 4 | 4 |
| DL11_B19 câu 1 | 2 | 1 | 1 |
| DL11_B20 câu 1 | 2 | 1 | 1 |
| DL11_B21 câu 1 | 1 | 4 | 4 |
| DL11_B23 câu 1 | 1 | 4 | 4 |
| DL11_B24 câu 1 | 1 | 4 | 4 |
| DL11_B25 câu 5 | 2 | 4 | 4 |
| DL11_B26 câu 1 | 1 | 4 | 4 |
| DL11_B27 câu 1 | 1 | 4 | 4 |
| DL11_B29 câu 1 | 1 | 4 | 4 |
| DL11_B30 câu 1 | 1 | 2 | 2 |
| DL11_B31 câu 1 | 1 | 4 | 4 |
| DL12_B19 câu 5 | 3 | 1 | 1 |
| KTPL10_B01 câu 1 | 2,3 | 1 | 1 |
| KTPL10_B02 câu 1 | 2 | 1 | 1 |
| KTPL10_B03 câu 1 | 2 | 1 | 1 |
| KTPL10_B10 câu 1 | 3 | 1 | 1 |
| KTPL10_B12 câu 1 | 1 | 2 | 2 |
| KTPL10_B19 câu 1 | 2 | 1 | 1 |
| KTPL10_B21 câu 1 | 2 | 1 | 1 |
| KTPL10_B23 câu 1 | 2 | 1 | 1 |
| KTPL11_B03 câu 1 | 3 | 4 | 4 |
| KTPL11_B17 câu 1 | 1 | 4 | 4 |
| KTPL12_B01 câu 1 | 2 | 1 | 1 |
| KTPL12_B02 câu 1 | 3 | 2 | 2 |
| KTPL12_B03 câu 1 | 3 | 1 | 1 |
| KTPL12_B04 câu 1 | 2 | 4 | 4 |
| KTPL12_B06 câu 1 | 3 | 2 | 2 |
| TH10_B20 câu 1 | 1 | 4 | 4 |
| TH10_B20 câu 2 | 2 | 1 | 1 |
| TH10_B20 câu 5 | 1 | 4 | 4 |

- Chi tiết mức 3 (số nhãn của nhận định đúng; vị trí tương đối của nhận định đúng trong 4 nhận định):

| Mã bài + tình huống | Số nhãn | Vị trí tương đối nhận định đúng |
|---|---:|---:|
| DL11_B06 tình huống 2 | 1 | 4 |
| DL11_B07 tình huống 2 | 2 | 4 |
| DL11_B09 tình huống 2 | 1 | 4 |
| DL11_B11 tình huống 2 | 1 | 4 |
| DL11_B12 tình huống 2 | 2 | 4 |
| DL11_B13 tình huống 3 | 3 | 2 |
| DL11_B15 tình huống 2 | 1 | 4 |
| DL11_B16 tình huống 2 | 1 | 4 |
| DL11_B18 tình huống 2 | 1 | 4 |
| DL11_B19 tình huống 2 | 2 | 1 |
| DL11_B20 tình huống 2 | 2 | 1 |
| DL11_B21 tình huống 2 | 1 | 4 |
| DL11_B23 tình huống 2 | 1 | 4 |
| DL11_B24 tình huống 2 | 1 | 4 |
| DL11_B26 tình huống 2 | 1 | 4 |
| DL11_B27 tình huống 2 | 1 | 4 |
| DL11_B29 tình huống 1 | 2 | 1 |
| DL11_B29 tình huống 2 | 1 | 4 |
| DL11_B30 tình huống 2 | 1 | 2 |
| DL11_B31 tình huống 2 | 1 | 4 |
| KTPL10_B01 tình huống 3 | 2 | 1 |
| KTPL10_B02 tình huống 3 | 2 | 1 |
| KTPL10_B03 tình huống 3 | 2 | 1 |
| KTPL10_B10 tình huống 3 | 3 | 1 |
| KTPL10_B12 tình huống 3 | 1 | 2 |
| KTPL10_B19 tình huống 3 | 2 | 1 |
| KTPL10_B21 tình huống 3 | 2 | 1 |
| KTPL10_B23 tình huống 3 | 2 | 1 |
| KTPL11_B03 tình huống 3 | 3 | 4 |
| KTPL11_B17 tình huống 3 | 1 | 4 |
| KTPL12_B01 tình huống 3 | 2 | 1 |
| KTPL12_B02 tình huống 3 | 3 | 2 |
| KTPL12_B03 tình huống 3 | 3 | 1 |
| KTPL12_B04 tình huống 3 | 2 | 4 |
| KTPL12_B06 tình huống 3 | 3 | 2 |
| TH10_B20 tình huống 1 | 2 | 3 |
| TH10_B20 tình huống 2 | 1 | 4 |

- Kết luận phần Sao: bản live mới nhất (V1.29 · 13:28, chứa sửa chu kì N của V1.27) đạt tiêu chí bổ sung 13:18 trên đủ 170 bài, **không còn câu trùng nào để báo lỗi** và không hồi quy nhãn cũ. Sao không tự sửa DATA/đáp án/giọng đọc.

— Sao, bổ sung 13:18 ngày 16/12/2026


---

## Bổ sung 18:54–18:55 ngày 16/12/2026 — kiểm badge mức 3 + rà rò đáp án 3 mức (Bản V1.34)

- Phạm vi: đủ **170/170 bài phần Sao** (Địa lí 11–12, KTPL 10–11–12, Tin học 10, Anh 10). App live tải tươi **Bản V1.34 · 18:58, BUILD 16/12/2026 18:58** (3.971.566 byte, MD5 `bdfc08a9cfc6b425823af8974c26e10b`); DATA giải mã từ chính bản live (849 bài) giống hệt DATA bản V1.27. Chạy hàm thật `buildQueue`/`renderKnowledge`/`figNumsOf`/`shuffleAvoidFig`/`targetPosOf`/`permFromSeed`/`capStandout` bằng Node cho 170 bài × 3 mức (mức 1: 850 câu, mức 2: 850 câu, mức 3: 510 tình huống/2.040 nhận định), chạy hai lượt cho kết quả giống hệt từng hàng (hạt giống ổn định), kèm quét độc lập toàn bộ mc/tf/tf2/sa (6.934 đoạn). Em kiểm máy, không tự nhận kiểm mắt; không tự sửa DATA/đáp án/giọng đọc.
- Hai điểm sửa V1.34: (1) nhãn kèm dấu chấm cuối phương án đã được nhận diện — thăm dò hàm thật `figNumsOf("…","Bước 3.")=[3]`, `Chương trình 2→[2]`, `Chân 4→[4]` (cả nhánh mức 3). Trong phần Sao không có "Bước N."/"Chương trình N"/"Chân N" nào (0/6.934 đoạn), nhưng dạng dấu chấm cuối có thật ở **DL11_B05 câu 1 "mục 4. Thông tin tham khảo"** — bản này nhận nhãn 4 và hàng đáp án đúng ở badge 1, không trùng; đây là câu nhãn số thứ 41 mới so với 40 câu các đợt trước. (2) Badge hàng nhận định mức 3 tính riêng tương đối **1–2–3–4 đủ 510/510 tình huống**, không tính hàng tình huống phía trên; thứ tự chữ các nhận định giữ nguyên giữa 4 câu a–d của cùng tình huống.
- Trùng nhãn số/badge (gồm không hồi quy hình số mấy/①②③/nhãn số của vật/Ô số N/chu kì N): mức 1 và mức 2 mỗi mức **41 câu có nhãn số, hàng đáp án đúng không trùng badge 41/41, còn trùng 0** (849/850 câu mỗi mức có hàng phương án; câu còn lại DL11_B28 câu 5 là câu trả lời ngắn/nhận định không có hàng phương án). Mức 3: **37 tình huống có nhận định đúng mang nhãn số, vị trí tương đối không trùng 37/37, còn trùng 0**. Quét độc lập: "chu kì/chu kỳ + số" 0, "Ô số N:" 0, nhãn tiếng Anh + số 0 trên 6.934 đoạn.
- Rò đáp án — vị trí: badge đáp án đúng mức 1 phân bố 1/2/3/4 = 204/214/216/215, mức 2 = 211/220/211/207 (mỗi mức 849 câu); không dãy xoay vòng ABCD ở bài nào; dãy mức 1 và mức 2 của cùng bài không bài nào giống nhau (0/170). Mỗi mức có 4 bài dãy 5 câu thiếu một vị trí, đều do tránh nhãn số thắng dãy mục tiêu. **Một dãy chạy 3 còn lại: DL11_B31 mức 2 dãy badge đáp án đúng 2-2-2-3-4** (câu 1 nhãn số 1 đẩy vị trí mục tiêu 1 sang 2, trùng hai câu sau) — em báo mã bài + mức để Đạo Diễn cân nhắc, không tự sửa. Mức 3: vị trí tương đối của 990 nhận định đúng = 277/217/253/243 (vị trí 1 hơi cao, 28,0%); 15/16 mẫu Đúng/Sai theo vị trí đều xuất hiện (chỉ thiếu mẫu Sai cả 4).
- Rò đáp án — nhãn/màu/độ dài: mức 3 **không hàng nào lộ nhãn "Đúng."/"Sai." trước** (0/510 tình huống, HTML thẻ kiến thức không mang thuộc tính Đúng/Sai). Màu hàng đáp án đúng mức 1 theo c0–c7 = 108/101/116/109/118/105/103/89, mức 2 = 106/114/104/106/122/108/108/81 (c7 hơi thấp); mức 3 màu nhận định đúng và sai phân bố tương tự nhau, không màu nào chỉ dành cho Đúng. Ghi nhận: màu các hàng mức 3 đổi giữa 4 câu a–d của cùng tình huống (510/510, hạt giống màu gồm cả câu hỏi) trong khi thứ tự/badge giữ nguyên. Hàng dài: cơ chế cắt chi tiết thừa kích hoạt 125 câu mức 1, 125 câu mức 2, 78 tình huống mức 3, **cắt đúng 0 lỗi**; sau cắt, đáp án đúng là hàng dài nhất duy nhất ở 222/849 câu (26,1%) mỗi mức 1–2 và nhận định đúng dài nhất ở 247/990 (25,0%) mức 3 — quanh mức ngẫu nhiên 25%.
- Điểm cơ chế em xin báo thêm (không phải lỗi trùng badge): `permFromSeed` lệch hoán vị do `seedOf` FNV lấy modulo nhỏ — 510 tình huống mức 3 chỉ có 12 hoán vị phổ biến (491 tình huống) cộng 19 tình huống nhánh tránh nhãn; nhận định gốc thứ 4 rơi vào vị trí 2 tới 202/510 (39,6%), gốc thứ 1 vào vị trí 1 là 179/510 (35,1%). Học sinh không thấy thứ tự gốc nên vị trí tuyệt đối của nhận định đúng vẫn gần cân bằng như trên, nhưng nếu Đạo Diễn muốn xáo đều thật thì nên trộn hash trước khi modulo. Ngoài ra một trường hợp biên: **KTPL10_B05 mức 3 tình huống 2 "Căn cứ Hình 2." có nhận định đúng ở badge 2** — `figNumsOf` nhánh mức 3 hiện không nhận "Hình N." trong tình huống (chủ ý loại tham chiếu Hình/Bảng), em ghi để Đạo Diễn quyết có thuộc phạm vi trùng badge hay không.
- Chi tiết mức 1–2 (số nhãn; badge hàng đáp án đúng):

| Mã bài + câu | Số nhãn | Badge mức 1 | Badge mức 2 |
|---|---:|---:|---:|
| DL11_B02 câu 1 | 2 | 1 | 3 |
| DL11_B05 câu 1 | 4 | 1 | 1 |
| DL11_B06 câu 1 | 1 | 2 | 4 |
| DL11_B07 câu 1 | 2 | 1 | 4 |
| DL11_B09 câu 1 | 1 | 2 | 3 |
| DL11_B11 câu 1 | 1 | 2 | 2 |
| DL11_B12 câu 1 | 2 | 1 | 1 |
| DL11_B13 câu 1 | 3 | 1 | 4 |
| DL11_B15 câu 1 | 1 | 3 | 3 |
| DL11_B16 câu 1 | 1 | 2 | 3 |
| DL11_B18 câu 1 | 1 | 2 | 2 |
| DL11_B19 câu 1 | 2 | 3 | 4 |
| DL11_B20 câu 1 | 2 | 1 | 1 |
| DL11_B21 câu 1 | 1 | 3 | 2 |
| DL11_B23 câu 1 | 1 | 3 | 2 |
| DL11_B24 câu 1 | 1 | 3 | 3 |
| DL11_B25 câu 5 | 2 | 1 | 1 |
| DL11_B26 câu 1 | 1 | 4 | 2 |
| DL11_B27 câu 1 | 1 | 4 | 3 |
| DL11_B29 câu 1 | 1 | 4 | 4 |
| DL11_B30 câu 1 | 1 | 2 | 2 |
| DL11_B31 câu 1 | 1 | 4 | 2 |
| DL12_B19 câu 5 | 3 | 1 | 1 |
| KTPL10_B01 câu 1 | 2,3 | 1 | 4 |
| KTPL10_B02 câu 1 | 2 | 1 | 3 |
| KTPL10_B03 câu 1 | 2 | 1 | 1 |
| KTPL10_B10 câu 1 | 3 | 1 | 4 |
| KTPL10_B12 câu 1 | 1 | 2 | 2 |
| KTPL10_B19 câu 1 | 2 | 1 | 3 |
| KTPL10_B21 câu 1 | 2 | 3 | 4 |
| KTPL10_B23 câu 1 | 2 | 4 | 3 |
| KTPL11_B03 câu 1 | 3 | 1 | 2 |
| KTPL11_B17 câu 1 | 1 | 2 | 3 |
| KTPL12_B01 câu 1 | 2 | 4 | 4 |
| KTPL12_B02 câu 1 | 3 | 2 | 4 |
| KTPL12_B03 câu 1 | 3 | 2 | 2 |
| KTPL12_B04 câu 1 | 2 | 1 | 1 |
| KTPL12_B06 câu 1 | 3 | 1 | 1 |
| TH10_B20 câu 1 | 1 | 4 | 2 |
| TH10_B20 câu 2 | 2 | 3 | 3 |
| TH10_B20 câu 5 | 1 | 2 | 4 |

- Chi tiết mức 3 (số nhãn của nhận định đúng; badge tương đối 1–4 của nhận định đúng):

| Mã bài + tình huống | Số nhãn | Badge tương đối |
|---|---:|---:|
| DL11_B06 tình huống 2 | 1 | 2 |
| DL11_B07 tình huống 2 | 2 | 1 |
| DL11_B09 tình huống 2 | 1 | 4 |
| DL11_B11 tình huống 2 | 1 | 4 |
| DL11_B12 tình huống 2 | 2 | 3 |
| DL11_B13 tình huống 3 | 3 | 1 |
| DL11_B15 tình huống 2 | 1 | 4 |
| DL11_B16 tình huống 2 | 1 | 2 |
| DL11_B18 tình huống 2 | 1 | 2 |
| DL11_B19 tình huống 2 | 2 | 4 |
| DL11_B20 tình huống 2 | 2 | 3 |
| DL11_B21 tình huống 2 | 1 | 3 |
| DL11_B23 tình huống 2 | 1 | 4 |
| DL11_B24 tình huống 2 | 1 | 2 |
| DL11_B26 tình huống 2 | 1 | 3 |
| DL11_B27 tình huống 2 | 1 | 4 |
| DL11_B29 tình huống 1 | 2 | 3 |
| DL11_B29 tình huống 2 | 1 | 3 |
| DL11_B30 tình huống 2 | 1 | 4 |
| DL11_B31 tình huống 2 | 1 | 2 |
| KTPL10_B01 tình huống 3 | 2 | 1 |
| KTPL10_B02 tình huống 3 | 2 | 3 |
| KTPL10_B03 tình huống 3 | 2 | 4 |
| KTPL10_B10 tình huống 3 | 3 | 1 |
| KTPL10_B12 tình huống 3 | 1 | 3 |
| KTPL10_B19 tình huống 3 | 2 | 4 |
| KTPL10_B21 tình huống 3 | 2 | 4 |
| KTPL10_B23 tình huống 3 | 2 | 1 |
| KTPL11_B03 tình huống 3 | 3 | 1 |
| KTPL11_B17 tình huống 3 | 1 | 2 |
| KTPL12_B01 tình huống 3 | 2 | 3 |
| KTPL12_B02 tình huống 3 | 3 | 2 |
| KTPL12_B03 tình huống 3 | 3 | 2 |
| KTPL12_B04 tình huống 3 | 2 | 3 |
| KTPL12_B06 tình huống 3 | 3 | 4 |
| TH10_B20 tình huống 1 | 2 | 3 |
| TH10_B20 tình huống 2 | 1 | 4 |

- Kết luận phần Sao: Bản V1.34 đạt hai điểm sửa 18:54–18:55 trên đủ 170 bài (nhãn dấu chấm cuối nhận diện đúng, badge mức 3 tương đối 1–4, trùng 0 cả 3 mức, không nhãn Đúng/Sai lộ, hàng dài cắt đúng), kèm 3 điểm báo ở trên (DL11_B31 mức 2 chạy 3; KTPL10_B05 mức 3 tình huống 2 "Hình 2." badge 2; lệch hoán vị `permFromSeed`) để Đạo Diễn quyết. Sao không tự sửa DATA/đáp án/giọng đọc.

— Sao, bổ sung 18:54–18:55 ngày 16/12/2026

---

## Bổ sung 04:23–04:24 ngày 17/12/2026 — phá chu kì vị trí/chạy 3 còn sót (Bản V1.35)

- Phạm vi: đủ **170/170 bài phần Sao** (Địa lí 11–12, KTPL 10–11–12, Tin học 10, Anh 10). App live tải tươi **Bản V1.35 · 04:24, BUILD 17/12/2026 04:24** (3.973.316 byte, MD5 `93b62608d53b9e6b6339d4e2c004938a`, https://khaibcmt.github.io/gia-su-ai-do-bai/); DATA giải mã từ chính bản live (849 bài) giống hệt DATA bản V1.34, đúng ghi chú DATA/đáp án/giọng/logo không đổi. Hàm mới trong bản live: `optInfoOf` + `targetPositions` chọn dãy vị trí đáp án đúng cho cả 5 câu cùng lúc, xét luôn nhãn số phải né từng câu (thay `targetPosAt` của V1.34; `targetPosOf`/`renderKnowledge` sửa theo, `figNumsOf`/`buildQueue`/`shuffleAvoidFig`/`permFromSeed` giống hệt V1.34). Em chạy hàm thật của bản live bằng Node (gán `queue` như app khi vào bài) cho 170 bài × 3 mức (mức 1: 850 câu, mức 2: 850 câu, mức 3: 510 tình huống/2.040 nhận định), hai lượt cho kết quả giống hệt từng hàng (hạt giống ổn định), kèm quét độc lập toàn bộ mc/tf/tf2/sa (6.934 đoạn). Em kiểm máy, không tự nhận kiểm mắt/nghe; không tự sửa DATA/đáp án/giọng đọc.
- Chu kì/chạy 3/cân bằng mức 1–2 (849/850 câu mỗi mức có hàng phương án; câu còn lại DL11_B28 câu 5 không có hàng phương án): **chu kì xoay vòng 0, tuần hoàn chu kì 2 và chu kì 3 đều 0, chạy 3 liên tiếp 0 ở cả hai mức** (0/170 bài mỗi mức). Dãy cũ còn sót đã hết: **DL11_B31 mức 2 dãy badge đáp án đúng nay là 2-4-1-3-2** (V1.34 là 2-2-2-3-4), mức 1 là 4-2-1-2-3. Cân bằng từng bài: 169/170 bài mẫu đếm vị trí (2,1,1,1), 1 bài (DL11_B28, 4 câu có hàng phương án) mẫu (1,1,1,1); không bài nào thiếu vị trí (V1.34 mỗi mức có 4 bài thiếu một vị trí). Badge đáp án đúng thực tế khớp dãy `targetPositions` chọn ở 849/849 câu mỗi mức, không câu nào phải né dự phòng trong `renderKnowledge`. Phân bố toàn phần Sao: mức 1 vị trí 1/2/3/4 = 218/224/203/204, mức 2 = 208/210/215/216. Dãy mức 1 và mức 2 của cùng bài chỉ giống nhau ở 1/170 bài (TH10_B33, dãy 1-4-2-3-3 — trùng ngẫu nhiên theo hạt giống, không chu kì/chạy 3), em ghi nhận để Đạo Diễn biết.
- Trùng nhãn số/badge: mức 1 và mức 2 mỗi mức **41 câu có nhãn số, hàng đáp án đúng không trùng badge 41/41, còn trùng 0** (gồm DL11_B05 câu 1 "mục 4." nay badge 2 ở cả hai mức). Mức 3: **37 tình huống có nhận định đúng mang nhãn số, vị trí tương đối không trùng 37/37, còn trùng 0**; badge hàng nhận định tương đối **1–2–3–4 đủ 510/510 tình huống**, thứ tự chữ các nhận định giữ nguyên giữa 4 câu a–d của cùng tình huống (màu hàng vẫn đổi giữa a–d ở 510/510 như V1.34). Quét độc lập 6.934 đoạn: "Bước N."/"Chương trình N"/"Chân N"/"chu kì N"/"Ô số N:"/nhãn tiếng Anh + số đều 0 trong phần Sao, không hồi quy nhãn cũ. Thăm dò hàm thật: `figNumsOf("…","Bước 3.")=[3]`, `Chương trình 2→[2]`, `Chân 4→[4]`, `chu kì 1→[1]`, `Ô số 2:→[2]`, `đánh số ②→[2]`.
- Mức 3 không hồi quy: **không hàng nào lộ nhãn "Đúng."/"Sai." trước** (0/510 tình huống, HTML thẻ kiến thức không mang thuộc tính Đúng/Sai); vị trí tương đối của 990 nhận định đúng = 277/217/253/243, giống hệt V1.34 (cơ chế mức 3 không đổi ở bản này); 15/16 mẫu Đúng/Sai theo vị trí đều xuất hiện (chỉ thiếu mẫu Sai cả 4). Hàng dài: cơ chế cắt chi tiết thừa kích hoạt 125 câu mức 1, 125 câu mức 2, 78 tình huống mức 3, **cắt đúng 0 lỗi**; đáp án đúng là hàng dài nhất duy nhất ở 222/849 câu (26,1%) mỗi mức 1–2 và nhận định đúng dài nhất ở 247/990 (25,0%) mức 3 — quanh mức ngẫu nhiên 25%. Màu hàng đáp án đúng mức 1 theo c0–c7 = 97/118/107/116/92/105/127/87, mức 2 = 107/111/113/102/117/119/106/74 (c7 thấp hơn các màu khác ở cả hai mức, như ghi nhận ở V1.34); mức 3 màu nhận định đúng và sai phân bố tương tự nhau, không màu nào chỉ dành cho Đúng.
- Một điểm biên còn lại như V1.34, em báo mã bài + câu để Đạo Diễn quyết, không tự sửa: **KTPL10_B05 mức 3 tình huống 2 "Căn cứ Hình 2. Thu, chi ngân sách nhà nước quý I/2026…" có nhận định đúng "Chi thường xuyên là khoản chi lớn nhất trong tổng chi với 71,1%." ở badge 2**. `figNumsOf` nhánh mức 3 (`skipQLabel`) hiện không nhận "Hình N."/"Bảng N." trong tình huống (thăm dò hàm thật: mức 3 `figNumsOf("Căn cứ Hình 2.…","Nhận định đúng",true)=[]`, trong khi nhánh mức 1/2 nhận `[2]`). Quét độc lập riêng dạng "Hình/Bảng N" đứng độc lập trong tình huống mức 3 của phần Sao: chỉ 2 tình huống có dạng này (DL11_B02 tình huống 2 "Hình 2" nhận định đúng badge 1, không trùng; KTPL10_B05 tình huống 2 trên là trường hợp trùng duy nhất). Nếu Đạo Diễn tính tham chiếu Hình/Bảng trong tình huống mức 3 thuộc phạm vi trùng badge thì đây là lỗi còn sót duy nhất của phần Sao ở V1.35; theo định nghĩa nhãn số hiện hành của app thì trùng vẫn là 0 cả 3 mức. Điểm lệch hoán vị `permFromSeed` em đã báo ở V1.34 không đổi ở bản này (hàm giống hệt V1.34).
- Chi tiết mức 1–2 (số nhãn; badge hàng đáp án đúng):

| Mã bài + câu | Số nhãn | Badge mức 1 | Badge mức 2 |
|---|---:|---:|---:|
| DL11_B02 câu 1 | 2 | 1 | 4 |
| DL11_B05 câu 1 | 4 | 2 | 2 |
| DL11_B06 câu 1 | 1 | 4 | 2 |
| DL11_B07 câu 1 | 2 | 3 | 1 |
| DL11_B09 câu 1 | 1 | 4 | 3 |
| DL11_B11 câu 1 | 1 | 3 | 3 |
| DL11_B12 câu 1 | 2 | 3 | 3 |
| DL11_B13 câu 1 | 3 | 1 | 1 |
| DL11_B15 câu 1 | 1 | 4 | 2 |
| DL11_B16 câu 1 | 1 | 3 | 3 |
| DL11_B18 câu 1 | 1 | 2 | 3 |
| DL11_B19 câu 1 | 2 | 4 | 4 |
| DL11_B20 câu 1 | 2 | 4 | 4 |
| DL11_B21 câu 1 | 1 | 2 | 4 |
| DL11_B23 câu 1 | 1 | 2 | 4 |
| DL11_B24 câu 1 | 1 | 3 | 2 |
| DL11_B25 câu 5 | 2 | 3 | 1 |
| DL11_B26 câu 1 | 1 | 4 | 2 |
| DL11_B27 câu 1 | 1 | 4 | 2 |
| DL11_B29 câu 1 | 1 | 2 | 2 |
| DL11_B30 câu 1 | 1 | 2 | 3 |
| DL11_B31 câu 1 | 1 | 4 | 2 |
| DL12_B19 câu 5 | 3 | 2 | 1 |
| KTPL10_B01 câu 1 | 2,3 | 1 | 4 |
| KTPL10_B02 câu 1 | 2 | 4 | 3 |
| KTPL10_B03 câu 1 | 2 | 1 | 1 |
| KTPL10_B10 câu 1 | 3 | 2 | 4 |
| KTPL10_B12 câu 1 | 1 | 4 | 2 |
| KTPL10_B19 câu 1 | 2 | 4 | 1 |
| KTPL10_B21 câu 1 | 2 | 1 | 3 |
| KTPL10_B23 câu 1 | 2 | 3 | 1 |
| KTPL11_B03 câu 1 | 3 | 1 | 1 |
| KTPL11_B17 câu 1 | 1 | 4 | 3 |
| KTPL12_B01 câu 1 | 2 | 4 | 3 |
| KTPL12_B02 câu 1 | 3 | 4 | 2 |
| KTPL12_B03 câu 1 | 3 | 1 | 1 |
| KTPL12_B04 câu 1 | 2 | 4 | 4 |
| KTPL12_B06 câu 1 | 3 | 1 | 2 |
| TH10_B20 câu 1 | 1 | 2 | 2 |
| TH10_B20 câu 2 | 2 | 1 | 3 |
| TH10_B20 câu 5 | 1 | 4 | 2 |

- Chi tiết mức 3 (số nhãn của nhận định đúng; badge tương đối 1–4 của nhận định đúng):

| Mã bài + tình huống | Số nhãn | Badge tương đối |
|---|---:|---:|
| DL11_B06 tình huống 2 | 1 | 2 |
| DL11_B07 tình huống 2 | 2 | 1 |
| DL11_B09 tình huống 2 | 1 | 4 |
| DL11_B11 tình huống 2 | 1 | 4 |
| DL11_B12 tình huống 2 | 2 | 3 |
| DL11_B13 tình huống 3 | 3 | 1 |
| DL11_B15 tình huống 2 | 1 | 4 |
| DL11_B16 tình huống 2 | 1 | 2 |
| DL11_B18 tình huống 2 | 1 | 2 |
| DL11_B19 tình huống 2 | 2 | 4 |
| DL11_B20 tình huống 2 | 2 | 3 |
| DL11_B21 tình huống 2 | 1 | 3 |
| DL11_B23 tình huống 2 | 1 | 4 |
| DL11_B24 tình huống 2 | 1 | 2 |
| DL11_B26 tình huống 2 | 1 | 3 |
| DL11_B27 tình huống 2 | 1 | 4 |
| DL11_B29 tình huống 1 | 2 | 3 |
| DL11_B29 tình huống 2 | 1 | 3 |
| DL11_B30 tình huống 2 | 1 | 4 |
| DL11_B31 tình huống 2 | 1 | 2 |
| KTPL10_B01 tình huống 3 | 2 | 1 |
| KTPL10_B02 tình huống 3 | 2 | 3 |
| KTPL10_B03 tình huống 3 | 2 | 4 |
| KTPL10_B10 tình huống 3 | 3 | 1 |
| KTPL10_B12 tình huống 3 | 1 | 3 |
| KTPL10_B19 tình huống 3 | 2 | 4 |
| KTPL10_B21 tình huống 3 | 2 | 4 |
| KTPL10_B23 tình huống 3 | 2 | 1 |
| KTPL11_B03 tình huống 3 | 3 | 1 |
| KTPL11_B17 tình huống 3 | 1 | 2 |
| KTPL12_B01 tình huống 3 | 2 | 3 |
| KTPL12_B02 tình huống 3 | 3 | 2 |
| KTPL12_B03 tình huống 3 | 3 | 2 |
| KTPL12_B04 tình huống 3 | 2 | 3 |
| KTPL12_B06 tình huống 3 | 3 | 4 |
| TH10_B20 tình huống 1 | 2 | 3 |
| TH10_B20 tình huống 2 | 1 | 4 |

- Kết luận phần Sao: Bản V1.35 đạt yêu cầu bổ sung 04:23–04:24 trên đủ 170/170 bài — chu kì vị trí 0, chạy 3 = 0 (kể cả DL11_B31 mức 2), nhãn số trùng badge 0 cả 3 mức theo định nghĩa hiện hành, vị trí cân bằng từng bài, mức 3 badge tương đối 1–4 và không lộ Đúng/Sai trước, không hồi quy so với V1.34. Còn 1 điểm biên KTPL10_B05 mức 3 tình huống 2 "Hình 2." badge 2 như trên để Đạo Diễn quyết có thuộc phạm vi trùng badge hay không. Sao không tự sửa DATA/đáp án/giọng đọc.

— Sao, bổ sung 04:23–04:24 ngày 17/12/2026

---

## Bổ sung 05:05–05:16 ngày 17/12/2026 — rà toàn diện sửa một lần cuối (Bản V1.36)

- Phạm vi: đủ **170/170 bài phần Sao** (Địa lí 11–12, KTPL 10–11–12, Tin học 10, Anh 10). App live tải tươi **Bản V1.36 · 05:16, BUILD 17/12/2026 05:16** (3.974.919 byte, MD5 `370c492f10e2e562c99e66424caa0b54`, https://khaibcmt.github.io/gia-su-ai-do-bai/); DATA giải mã từ chính bản live (849 bài) giống hệt DATA bản V1.35, đúng ghi chú DATA/đáp án/giọng/logo không đổi. Hàm mới/đổi trong bản live so với V1.35: `figNumsOf` mở rộng nhận nhãn số mọi dạng kể cả mức 3 (không còn bỏ qua nhãn trong tình huống), `capStandout` thêm dấu … vào mọi hàng khi cắt, `cleanQ` gỡ mọi mã thô `%%HL...%%` và chữ DỰ KIẾN SẢN PHẨM, `permFromSeed` đổi sang mulberry32, `shuffleAvoidFig` xếp tối thiểu khi không tránh hết trùng, `renderKnowledge` badge • cho hàng tình huống/bỏ chữ Bốn ở nhãn/màu theo `data` để ổn định câu a–d mức 3, `ask` ẩn tiền tố "Tình huống N:" ở câu hỏi hiển thị. Em chạy hàm thật của bản live bằng Node (gán `queue` như app khi vào bài) cho 170 bài × 3 mức (mức 1: 850 câu, mức 2: 850 câu, mức 3: 510 tình huống/2.040 nhận định), hai lượt cho kết quả giống hệt từng hàng, kèm quét độc lập toàn bộ mc/tf/tf2/sa phần Sao (6.934 đoạn). Em kiểm máy, không tự nhận kiểm mắt/nghe; không tự sửa DATA/đáp án/giọng đọc.
- Nhãn số trùng badge: mức 1 và mức 2 mỗi mức **100 câu có nhãn số theo hàm `figNumsOf` V1.36, hàng đáp án đúng không trùng badge 100/100, còn trùng 0** (849/850 câu mỗi mức có hàng phương án; câu còn lại DL11_B28 câu 5 không có hàng phương án). Mức 3: **126 nhận định đúng có nhãn số thuộc 95 tình huống, còn đúng 1 lượt trùng** — chi tiết ở mục dưới; badge hàng nhận định tương đối **1–2–3–4 đủ 510/510 tình huống**, thứ tự và màu hàng giữ nguyên giữa 4 câu a–d của cùng tình huống (**510/510**, HTML thẻ kiến thức giống hệt giữa a–d). Thăm dò hàm thật mọi dạng nhãn đều nhận đúng: Hình 2/Bảng 3/Tư liệu 4/mục 2/Bài 1/Câu 3/Ví dụ 2/Luyện tập 4/Hoạt động 1/dòng 2/cổng 3/hộp 4/túi 1/vật 2/dao động 3/tháng 4/ngày 2/thứ nhất-hai-ba/bậc hai/mục III (La Mã)/②/chỉ số trên ²/chỉ số dưới ₃/P1/R2/h1/A4/Hình 2.3/Bước 3. đều cho đúng số; riêng mức 3 `figNumsOf("Căn cứ Hình 2.…","Nhận định đúng",true)=[2]` (V1.35 là `[]`). Quét độc lập 6.934 đoạn phần Sao: dạng nhãn + số 55 đoạn, nhãn + chữ số (một/nhất/hai/ba/bốn…) 58 đoạn, nhãn + La Mã 7 đoạn, khoanh tròn/chỉ số trên-dưới 52 đoạn, chữ-số dính liền 12 đoạn, `[N]` 5 đoạn, `(N)` 2 đoạn, Hình/Bảng x.N 62 đoạn.
- Lượt trùng mức 3 còn lại duy nhất của phần Sao, em báo mã bài + câu và đối chiếu tổng 33 lượt toàn đội: **KTPL10_B05 mức 3 tình huống 2 "Căn cứ Hình 2. Thu, chi ngân sách nhà nước quý I/2026…"** — cả 3 nhận định đúng đều mang tập nhãn app nhận là **[2,1]**, xếp ở badge 2 ("Tổng thu ngân sách nhà nước quý I/2026 ước đạt 829,4 nghìn tỉ đồng." — trùng badge 2), badge 3 ("Trong tổng thu, thu nội địa là khoản thu lớn nhất với 89,3%.") và badge 4 ("Chi thường xuyên là khoản chi lớn nhất trong tổng chi với 71,1%."); nhận định sai ở badge 1. Em kiểm chứng bằng liệt kê mọi cách xếp 3 nhận định đúng vào 4 vị trí: chỉ có 2 vị trí an toàn (3 và 4) cho 3 nhận định đúng cùng tập nhãn [2,1] nên **tối thiểu vẫn còn 1 lượt trùng, bản live đã xếp đúng mức tối thiểu đó** (không có tình huống nào khác trong phần Sao xếp chưa tối thiểu). Như vậy phần Sao đóng góp **1/33 lượt** trùng mức 3 còn lại toàn đội theo định nghĩa nhãn của app; điểm biên cũ KTPL10_B05 nay đã được app nhận diện nhãn Hình 2. ở mức 3 và xếp tối thiểu, không còn là lỗi bỏ sót nhận diện như V1.35.
- Chu kì/chạy 3/cân bằng mức 1–2 không hồi quy: **chu kì xoay vòng 0, tuần hoàn chu kì 2 và chu kì 3 đều 0, chạy 3 liên tiếp 0 ở cả hai mức** (0/170 bài mỗi mức); cân bằng từng bài 169/170 bài mẫu đếm vị trí (2,1,1,1), 1 bài (DL11_B28, 4 câu có hàng phương án) mẫu (1,1,1,1), không bài nào thiếu vị trí; badge đáp án đúng thực tế khớp dãy `targetPositions` chọn ở 849/849 câu mỗi mức. DL11_B31 mức 2 dãy badge đáp án đúng giữ **2-4-1-3-2**, mức 1 là 4-2-1-2-3. Phân bố toàn phần Sao: mức 1 vị trí 1/2/3/4 = 215/226/203/205, mức 2 = 208/210/216/215. Dãy mức 1 và mức 2 của cùng bài chỉ giống nhau ở 1/170 bài (TH10_B33, dãy 1-4-2-3-3).
- Dấu … mọi hàng khi cắt: cơ chế cắt hàng dài kích hoạt 125 câu mức 1, 125 câu mức 2, 78 tình huống mức 3; **cả 4 hàng đều kết thúc bằng dấu … ở 125/125 câu mức 1, 125/125 câu mức 2 và 78/78 tình huống mức 3** (hàng đáp án/nhận định đúng có … 125/125 và hàng còn lại 375/375 ở mỗi mức 1–2, không còn dấu … chỉ điểm hàng bị cắt); cắt đúng độ dài 0 lỗi; ngoài các câu kích hoạt cắt, 0 hàng phương án mức 1–2 có dấu … thừa. Đáp án đúng là hàng dài nhất duy nhất ở 222/849 câu (26,1%) mỗi mức 1–2 và nhận định đúng dài nhất ở 249/990 (25,2%) mức 3 — quanh mức ngẫu nhiên 25%.
- Màu độc lập vị trí + ổn định mức 3: màu hàng đáp án đúng mức 1 theo c0–c7 = 111/108/117/123/94/110/91/95, mức 2 = 116/115/114/97/92/119/92/104; bảng vị trí × màu mọi hàng phương án (3.396 hàng mỗi mức 1–2) không ô nào trống và không màu nào cố định theo badge (chi-bình-phương 27,41 với 21 bậc tự do ở cả hai mức; riêng hàng đáp án đúng mức 1 là 26,41, mức 2 là 34,36 — mọi ô vị trí × màu đều có 15–46 câu, không cặp màu-vị trí nào bị loại trừ). Mức 3: màu nhận định đúng theo c0–c7 = 113/114/127/116/135/131/130/124 và nhận định sai = 134/124/153/122/123/134/126/134, phân bố tương tự nhau, không màu nào chỉ dành cho Đúng; màu từng hàng ổn định giữa câu a–d ở 510/510 tình huống.
- Gỡ mã thô/chữ thừa + badge • + ẩn tiền tố: hàng tình huống mức 3 mang badge **• ở 838/838 hàng** (tính theo tình huống, không còn số thứ tự hàng tình huống); quét toàn bộ HTML thẻ kiến thức + câu hỏi hiển thị của 3.740 item: **HLTBL 0, HLIMG 0, mã thô `%%HL...%%` 0, DỰ KIẾN SẢN PHẨM 0, nhãn "Bốn ý" 0** (nhãn nay là "Ý kiến thức — phân biệt từng hàng"; chữ "Bốn" còn lại chỉ là nội dung bài thật, ví dụ DL11_B09 câu 4 "Bốn quyền tự do của EU", DL11_B23 câu 2 "Bốn đảo lớn nhất của Nhật Bản", KTPL10_B23 phương án "Bốn kì."), **tiền tố "Tình huống N:" ở câu hỏi hiển thị 0** và trong HTML thẻ kiến thức 0. Đối chiếu DATA gốc phần Sao vẫn còn 62 đoạn chứa mã thô (HLTBL 25 đoạn, HLIMG 37 đoạn) và 0 đoạn DỰ KIẾN SẢN PHẨM — các mã này đã bị gỡ khỏi hiển thị, đúng yêu cầu; thăm dò hàm thật `cleanQ` gỡ đúng cả hai dạng. Mức 3 **không hàng nào lộ nhãn "Đúng."/"Sai." trước** (0/510 tình huống); vị trí tương đối của 990 nhận định đúng = 244/229/238/279; 15/16 mẫu Đúng/Sai theo vị trí đều xuất hiện (chỉ thiếu mẫu Sai cả 4).
- Chi tiết mức 1–2 (số nhãn; badge hàng đáp án đúng):

| Mã bài + câu | Số nhãn | Badge mức 1 | Badge mức 2 |
|---|---:|---:|---:|
| DL11_B01 câu 1 | 1 | 2 | 4 |
| DL11_B02 câu 1 | 2 | 4 | 4 |
| DL11_B02 câu 3 | 2 | 3 | 3 |
| DL11_B03 câu 1 | 3 | 1 | 1 |
| DL11_B04 câu 1 | 1 | 3 | 4 |
| DL11_B05 câu 1 | 4 | 2 | 2 |
| DL11_B06 câu 1 | 1 | 4 | 2 |
| DL11_B07 câu 1 | 2,3 | 4 | 1 |
| DL11_B09 câu 1 | 1 | 4 | 3 |
| DL11_B09 câu 3 | 1 | 2 | 2 |
| DL11_B11 câu 1 | 1 | 3 | 3 |
| DL11_B12 câu 1 | 2,1 | 3 | 3 |
| DL11_B12 câu 3 | 3 | 2 | 2 |
| DL11_B13 câu 1 | 3 | 1 | 1 |
| DL11_B13 câu 3 | 2 | 4 | 4 |
| DL11_B14 câu 4 | 3 | 4 | 2 |
| DL11_B15 câu 1 | 1 | 4 | 2 |
| DL11_B16 câu 1 | 1,2 | 3 | 3 |
| DL11_B16 câu 3 | 1 | 2 | 4 |
| DL11_B18 câu 1 | 1 | 2 | 3 |
| DL11_B19 câu 1 | 2,1 | 4 | 4 |
| DL11_B20 câu 1 | 2,1 | 4 | 4 |
| DL11_B20 câu 2 | 1 | 2 | 2 |
| DL11_B21 câu 1 | 1 | 2 | 3 |
| DL11_B21 câu 5 | 2 | 3 | 3 |
| DL11_B22 câu 3 | 3,1 | 4 | 2 |
| DL11_B22 câu 4 | 1 | 4 | 4 |
| DL11_B22 câu 5 | 2 | 3 | 1 |
| DL11_B23 câu 1 | 1 | 2 | 4 |
| DL11_B24 câu 1 | 1 | 4 | 2 |
| DL11_B24 câu 3 | 1 | 2 | 3 |
| DL11_B25 câu 2 | 2 | 3 | 4 |
| DL11_B25 câu 5 | 2 | 1 | 1 |
| DL11_B26 câu 1 | 1 | 4 | 2 |
| DL11_B26 câu 3 | 2 | 1 | 3 |
| DL11_B27 câu 1 | 1,2 | 4 | 4 |
| DL11_B27 câu 2 | 2 | 3 | 4 |
| DL11_B29 câu 1 | 1 | 2 | 2 |
| DL11_B30 câu 1 | 1 | 4 | 2 |
| DL11_B30 câu 3 | 2 | 3 | 4 |
| DL11_B30 câu 5 | 1 | 2 | 3 |
| DL11_B31 câu 1 | 1 | 4 | 2 |
| DL11_B31 câu 3 | 4 | 1 | 1 |
| DL12_B13 câu 5 | 3 | 4 | 2 |
| DL12_B19 câu 5 | 3 | 2 | 1 |
| DL12_B35 câu 2 | 1 | 3 | 4 |
| KTPL10_B01 câu 1 | 3,2 | 1 | 4 |
| KTPL10_B01 câu 3 | 1 | 2 | 2 |
| KTPL10_B02 câu 1 | 2 | 4 | 3 |
| KTPL10_B03 câu 1 | 2 | 1 | 1 |
| KTPL10_B10 câu 1 | 3 | 2 | 4 |
| KTPL10_B12 câu 1 | 1 | 4 | 2 |
| KTPL10_B14 câu 4 | 3 | 4 | 2 |
| KTPL10_B15 câu 1 | 1 | 3 | 2 |
| KTPL10_B15 câu 5 | 1 | 2 | 4 |
| KTPL10_B17 câu 2 | 1 | 4 | 3 |
| KTPL10_B18 câu 4 | 1 | 4 | 3 |
| KTPL10_B19 câu 1 | 2 | 4 | 3 |
| KTPL10_B19 câu 5 | 3,4 | 1 | 1 |
| KTPL10_B20 câu 1 | 1 | 3 | 2 |
| KTPL10_B21 câu 1 | 2 | 1 | 3 |
| KTPL10_B22 câu 4 | 1 | 2 | 2 |
| KTPL10_B23 câu 1 | 2 | 3 | 1 |
| KTPL10_B23 câu 5 | 1 | 2 | 4 |
| KTPL11_B03 câu 1 | 3 | 1 | 1 |
| KTPL11_B06 câu 2 | 3 | 4 | 4 |
| KTPL11_B11 câu 1 | 1 | 4 | 2 |
| KTPL11_B11 câu 5 | 3 | 1 | 4 |
| KTPL11_B17 câu 1 | 1 | 4 | 3 |
| KTPL11_B20 câu 3 | 2 | 4 | 1 |
| KTPL12_B01 câu 1 | 2 | 4 | 3 |
| KTPL12_B02 câu 1 | 3 | 4 | 2 |
| KTPL12_B03 câu 1 | 3 | 1 | 1 |
| KTPL12_B04 câu 1 | 2 | 4 | 4 |
| KTPL12_B06 câu 1 | 3 | 1 | 2 |
| KTPL12_B07 câu 4 | 1 | 4 | 2 |
| KTPL12_B11 câu 3 | 3 | 1 | 4 |
| KTPL12_B14 câu 4 | 1 | 4 | 3 |
| TH10_B04 câu 2 | 1 | 2 | 2 |
| TH10_B04 câu 4 | 4 | 3 | 1 |
| TH10_B05 câu 4 | 3 | 2 | 4 |
| TH10_B11 câu 3 | 2 | 1 | 1 |
| TH10_B11 câu 4 | 1 | 3 | 3 |
| TH10_B15 câu 1 | 1 | 2 | 3 |
| TH10_B20 câu 1 | 1 | 2 | 2 |
| TH10_B20 câu 2 | 2 | 1 | 3 |
| TH10_B20 câu 3 | 1 | 3 | 3 |
| TH10_B20 câu 5 | 1 | 4 | 4 |
| TH10_B21 câu 3 | 2 | 4 | 1 |
| TH10_B22 câu 1 | 2 | 4 | 4 |
| TH10_B24 câu 4 | 1,2 | 3 | 4 |
| TH10_B31 câu 3 | 1 | 3 | 4 |
| TH10_B31 câu 4 | 2 | 4 | 3 |
| TH10_B32 câu 1 | 1 | 4 | 4 |
| TH10_B32 câu 2 | 2 | 1 | 1 |
| TH10_B32 câu 3 | 3 | 2 | 1 |
| TH10_B32 câu 4 | 2,4 | 1 | 3 |
| TH10_B32 câu 5 | 1 | 3 | 2 |
| TH10_B34 câu 2 | 1 | 2 | 2 |
| TH10_B34 câu 5 | 1 | 3 | 4 |

- Chi tiết mức 3 (số nhãn của từng nhận định đúng; badge tương đối 1–4 của nhận định đúng đó; tình huống có nhiều nhận định đúng mang nhãn thì liệt kê từng nhận định):

| Mã bài + tình huống | Số nhãn | Badge tương đối |
|---|---:|---:|
| DL11_B01 tình huống 1 | 1 | 2 |
| DL11_B01 tình huống 1 | 1 | 3 |
| DL11_B01 tình huống 1 | 1 | 4 |
| DL11_B01 tình huống 2 | 1 | 4 |
| DL11_B02 tình huống 2 | 2 | 3 |
| DL11_B03 tình huống 2 | 1 | 2 |
| DL11_B03 tình huống 2 | 1 | 4 |
| DL11_B03 tình huống 3 | 3 | 4 |
| DL11_B04 tình huống 2 | 1 | 2 |
| DL11_B04 tình huống 3 | 1 | 4 |
| DL11_B05 tình huống 1 | 1 | 2 |
| DL11_B05 tình huống 1 | 1 | 3 |
| DL11_B05 tình huống 2 | 3 | 1 |
| DL11_B05 tình huống 2 | 1 | 2 |
| DL11_B05 tình huống 2 | 3 | 4 |
| DL11_B05 tình huống 3 | 4 | 1 |
| DL11_B06 tình huống 1 | 2 | 1 |
| DL11_B06 tình huống 1 | 2 | 3 |
| DL11_B06 tình huống 1 | 2 | 4 |
| DL11_B06 tình huống 2 | 1 | 2 |
| DL11_B07 tình huống 1 | 1 | 2 |
| DL11_B07 tình huống 1 | 1 | 3 |
| DL11_B07 tình huống 1 | 1 | 4 |
| DL11_B07 tình huống 2 | 2,3 | 1 |
| DL11_B08 tình huống 1 | 2 | 1 |
| DL11_B08 tình huống 1 | 2 | 3 |
| DL11_B08 tình huống 1 | 2 | 4 |
| DL11_B09 tình huống 1 | 2 | 1 |
| DL11_B09 tình huống 1 | 2 | 3 |
| DL11_B09 tình huống 1 | 2 | 4 |
| DL11_B09 tình huống 2 | 1 | 4 |
| DL11_B11 tình huống 1 | 2 | 1 |
| DL11_B11 tình huống 1 | 2 | 3 |
| DL11_B11 tình huống 1 | 2 | 4 |
| DL11_B11 tình huống 2 | 1 | 4 |
| DL11_B12 tình huống 2 | 2,1 | 3 |
| DL11_B13 tình huống 2 | 2 | 4 |
| DL11_B13 tình huống 3 | 3 | 1 |
| DL11_B15 tình huống 2 | 1 | 4 |
| DL11_B16 tình huống 2 | 1,2 | 3 |
| DL11_B17 tình huống 1 | 3 | 1 |
| DL11_B17 tình huống 1 | 3 | 4 |
| DL11_B18 tình huống 2 | 1 | 2 |
| DL11_B19 tình huống 2 | 2,1 | 4 |
| DL11_B20 tình huống 2 | 2,1 | 3 |
| DL11_B20 tình huống 3 | 1 | 2 |
| DL11_B21 tình huống 2 | 1 | 3 |
| DL11_B22 tình huống 1 | 3 | 4 |
| DL11_B23 tình huống 2 | 1 | 4 |
| DL11_B24 tình huống 2 | 1 | 2 |
| DL11_B25 tình huống 3 | 2 | 1 |
| DL11_B26 tình huống 2 | 1 | 3 |
| DL11_B27 tình huống 2 | 1,2 | 4 |
| DL11_B27 tình huống 3 | 2 | 3 |
| DL11_B29 tình huống 1 | 2 | 4 |
| DL11_B29 tình huống 2 | 1 | 3 |
| DL11_B30 tình huống 2 | 1 | 4 |
| DL11_B31 tình huống 2 | 1 | 2 |
| DL12_B01 tình huống 1 | 1 | 2 |
| DL12_B01 tình huống 1 | 1 | 3 |
| DL12_B04 tình huống 2 | 4 | 3 |
| DL12_B07 tình huống 1 | 3 | 1 |
| DL12_B07 tình huống 1 | 3 | 2 |
| DL12_B07 tình huống 1 | 3 | 4 |
| DL12_B10 tình huống 1 | 3 | 1 |
| DL12_B10 tình huống 1 | 3 | 2 |
| DL12_B10 tình huống 1 | 3 | 4 |
| DL12_B12 tình huống 2 | 2 | 3 |
| DL12_B17 tình huống 2 | 3 | 1 |
| DL12_B17 tình huống 3 | 1 | 4 |
| DL12_B18 tình huống 3 | 1 | 3 |
| DL12_B19 tình huống 2 | 1 | 2 |
| DL12_B19 tình huống 2 | 1 | 3 |
| DL12_B35 tình huống 1 | 1 | 2 |
| KTPL10_B01 tình huống 3 | 3,2 | 1 |
| KTPL10_B02 tình huống 3 | 2 | 3 |
| KTPL10_B03 tình huống 3 | 2 | 4 |
| KTPL10_B05 tình huống 2 | 2,1 | 2 |
| KTPL10_B05 tình huống 2 | 2,1 | 3 |
| KTPL10_B05 tình huống 2 | 2,1 | 4 |
| KTPL10_B10 tình huống 3 | 3 | 1 |
| KTPL10_B12 tình huống 3 | 1 | 3 |
| KTPL10_B14 tình huống 2 | 1 | 3 |
| KTPL10_B14 tình huống 2 | 1 | 4 |
| KTPL10_B15 tình huống 2 | 1 | 4 |
| KTPL10_B15 tình huống 3 | 1 | 2 |
| KTPL10_B17 tình huống 1 | 1 | 3 |
| KTPL10_B19 tình huống 3 | 2 | 4 |
| KTPL10_B20 tình huống 3 | 1 | 2 |
| KTPL10_B21 tình huống 3 | 2 | 4 |
| KTPL10_B23 tình huống 3 | 2 | 1 |
| KTPL11_B03 tình huống 3 | 3 | 1 |
| KTPL11_B06 tình huống 2 | 3 | 1 |
| KTPL11_B06 tình huống 2 | 3 | 2 |
| KTPL11_B06 tình huống 2 | 3 | 4 |
| KTPL11_B11 tình huống 3 | 1 | 2 |
| KTPL11_B14 tình huống 1 | 3,4 | 1 |
| KTPL11_B15 tình huống 2 | 2 | 3 |
| KTPL11_B17 tình huống 3 | 1 | 2 |
| KTPL12_B01 tình huống 3 | 2 | 3 |
| KTPL12_B02 tình huống 3 | 3 | 2 |
| KTPL12_B03 tình huống 3 | 3 | 2 |
| KTPL12_B04 tình huống 3 | 2 | 3 |
| KTPL12_B06 tình huống 3 | 3 | 4 |
| KTPL12_B14 tình huống 3 | 1 | 4 |
| TH10_B01 tình huống 2 | 1 | 3 |
| TH10_B01 tình huống 3 | 1 | 4 |
| TH10_B02 tình huống 3 | 2 | 4 |
| TH10_B03 tình huống 3 | 3 | 4 |
| TH10_B04 tình huống 2 | 2 | 1 |
| TH10_B04 tình huống 2 | 2 | 3 |
| TH10_B04 tình huống 2 | 1,2 | 4 |
| TH10_B04 tình huống 3 | 4 | 1 |
| TH10_B10 tình huống 1 | 1 | 4 |
| TH10_B11 tình huống 1 | 2 | 4 |
| TH10_B15 tình huống 2 | 1 | 4 |
| TH10_B15 tình huống 3 | 1 | 2 |
| TH10_B20 tình huống 1 | 2 | 3 |
| TH10_B20 tình huống 2 | 1 | 4 |
| TH10_B20 tình huống 3 | 1 | 2 |
| TH10_B22 tình huống 3 | 2 | 4 |
| TH10_B24 tình huống 1 | 2 | 3 |
| TH10_B24 tình huống 1 | 2 | 4 |
| TH10_B26 tình huống 1 | 1 | 2 |
| TH10_B32 tình huống 3 | 1 | 4 |
| TH10_B34 tình huống 2 | 1 | 4 |

- Kết luận phần Sao: Bản V1.36 đạt yêu cầu rà toàn diện sửa một lần cuối trên đủ 170/170 bài — nhãn số mọi dạng kể cả mức 3 được nhận diện (mức 1/2 trùng 0/100 câu mỗi mức), chu kì/tuần hoàn/chạy 3 = 0 mức 1–2, dấu … có ở mọi hàng khi cắt, màu độc lập vị trí và ổn định câu a–d mức 3, badge • hàng tình huống, không còn mã thô HLTBL/HLIMG/chữ DỰ KIẾN SẢN PHẨM/chữ Bốn ở nhãn/tiền tố Tình huống N trên hiển thị, mức 3 không lộ Đúng/Sai. Còn đúng **1 lượt trùng mức 3 đã xếp tối thiểu và không tránh được** theo tập nhãn app nhận: KTPL10_B05 tình huống 2, nhận định đúng "Tổng thu ngân sách nhà nước quý I/2026 ước đạt 829,4 nghìn tỉ đồng." ở badge 2 (tập nhãn [2,1]) — em báo để Đạo Diễn đối chiếu tổng 33 lượt toàn đội, không tự sửa DATA/đáp án/giọng đọc.

— Sao, bổ sung 05:05–05:16 ngày 17/12/2026
