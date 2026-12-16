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
