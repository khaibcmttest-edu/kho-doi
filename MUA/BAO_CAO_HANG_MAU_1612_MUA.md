# BÁO CÁO RÀ SOÁT HÀNG MÀU + HƯỚNG DẪN SỬ DỤNG — MƯA (16/12/2026)

Phần của Mưa: CNNN 10-11-12 + Sinh học 10-11-12 — **167 bài**.
App kiểm: https://khaibcmt.github.io/gia-su-ai-do-bai/?v=hangmau1612 (chân trang "Bản V1.19 · 09:35").
Chuẩn đối chiếu: TAI_LIEU_CHUNG/CHUAN_HANG_MAU_HUONG_DAN_1612.md. Mưa không tự sửa DATA/đáp án/giọng.

## Cách kiểm
- **Kiểm live như học sinh**: trang chủ + Hướng dẫn sử dụng; 6 bài đại diện (CNNN10 Bài 1, CNNN11 Bài 1, CNNN12 Bài 1, Sinh 10 Bài 1, Sinh 11 Bài 1, Sinh 12 Bài 1), mỗi bài cả 3 mức Cơ bản/Hiểu bài/Luyện thi Đúng/Sai, Câu 1 mỗi mức; thử bấm hình xem to, nút micro, ô gõ trả lời, Đọc lại câu hỏi, gõ trả lời + Trả lời xong ở 2 câu.
- **Quét máy toàn phần 167/167 bài** trên dữ liệu câu hỏi nền của app (1.002 câu mc, 167 bộ tf + 165 bộ tf2, 5.336 hàng ý): đủ 4 ý/câu, đáp án trong khoảng, ý trống/trùng, dấu hiệu lộ đáp án qua số hàng, chữ "không", câu ghi chú gạch chân/tô đỏ, hàng ý quá dài. Lưu ý: bản dữ liệu nền quét máy là bản trước V1.19 lưu tại máy Mưa; các mẫu live đã đối chiếu khớp ở CNNN10/CNNN12/Sinh 11 Bài 1 — nhờ Đạo diễn quét lại danh sách mục 1 trên DATA live khi gộp sửa để chốt số cuối.
- Chưa kiểm: câu 2 trở đi trên live, màn hình điện thoại hẹp, Bảng số liệu (các Câu 1 đã xem không có Bảng), lỗi console (công cụ kiểm không đọc được; không gặp trang trắng/spinner treo).

## ĐẠT
- Tên app 2 màu đúng: "Gia sư dò bài" xanh dương, "Học cùng gia sư" xanh lá.
- Hướng dẫn sử dụng đủ 10 thẻ, màu kề nhau khác nhau, chữ không tràn/cắt trên màn hình đã kiểm. (Về đóng/mở: xem lỗi 6.)
- Thẻ "Kiến thức của câu hỏi — đọc từng hàng rồi trả lời": đủ 4 hàng xanh dương/xanh lá/cam/tím, số tròn 1-2-3-4, màu kề không trùng, ý dài tự xuống dòng đọc được, không thấy hàng riêng bị tô đậm khác hẳn. Số liệu/từ khoá có chỗ tô đỏ đậm (vd "4.0").
- Mức 3 không ghi chữ Đúng/Sai trên hàng nhận định.
- Hình SGK bấm phóng to/đóng được (CNNN10 Hình 1.5, CNNN11 Hình 1.4, Sinh 11 Hình 1.1, Sinh 12 chạc tái bản).
- Micro: nút có mặt mọi câu, bấm được; bị chặn quyền thì app báo rõ kèm hướng dẫn cấp quyền + gợi ý gõ thay thế. Ô gõ, Đọc lại câu hỏi chạy. Gõ trả lời + Trả lời xong ở CNNN10 Bài 1 và Sinh 10 Bài 1 (Cơ bản Câu 1): chấm/nhận xét chạy, khen đúng ý + bổ sung đáp án mẫu; không hiện điểm số.
- Quét máy: 1.002/1.002 câu mc đủ 4 ý, đáp án hợp lệ, không ý trống; 332/332 bộ Đúng/Sai đủ 4 nhận định.

## LỖI / ĐỀ XUẤT SỬA

### 1) Lộ đáp án qua số hàng ở câu hỏi hình đánh số (ưu tiên cao)
Câu hỏi hỏi "chú thích/bước/sản phẩm số N" và đáp án đúng nằm đúng hàng N của thẻ màu — học sinh khớp số là trả lời được, không cần nhìn hình. Kiểm live thấy ở CNNN10 Bài 1 (số 3 = hàng 3), CNNN12 Bài 1 (số 1 = hàng 1), Sinh 11 Bài 1 (số 2 = hàng 2), cả mức Cơ bản và Hiểu bài. Quét máy dữ liệu nền: 138 câu mc có "số N", trong đó **58 câu đáp án đúng ở đúng hàng N**:
CNNN10_B01 mc[0] (hỏi số 3 = hàng 3), CNNN10_B03 mc[0] (hỏi số 3 = hàng 3), CNNN10_B05 mc[3] (hỏi số 1 = hàng 1), CNNN10_B08 mc[3] (hỏi số 1 = hàng 1), CNNN10_B10 mc[2] (hỏi số 2 = hàng 2), CNNN10_B19 mc[0] (hỏi số 1 = hàng 1), CNNN10_B24 mc[0] (hỏi số 2 = hàng 2), CNNN10_B25 mc[0] (hỏi số 2 = hàng 2), CNNN10_B27 mc[0] (hỏi số 2 = hàng 2), CNNN11_B02 mc[0] (hỏi số 1 = hàng 1), CNNN11_B11 mc[0] (hỏi số 1 = hàng 1), CNNN11_B19 mc[0] (hỏi số 2 = hàng 2), CNNN12_B01 mc[0] (hỏi số 1 = hàng 1), CNNN12_B04 mc[0] (hỏi số 3 = hàng 3), CNNN12_B05 mc[0] (hỏi số 1 = hàng 1), CNNN12_B07 mc[0] (hỏi số 1 = hàng 1), CNNN12_B12 mc[0] (hỏi số 4 = hàng 4), CNNN12_B15 mc[0] (hỏi số 3 = hàng 3), CNNN12_B17 mc[0] (hỏi số 2 = hàng 2), CNNN12_B18 mc[0] (hỏi số 3 = hàng 3), CNNN12_B19 mc[0] (hỏi số 3 = hàng 3), CNNN12_B20 mc[0] (hỏi số 3 = hàng 3), CNNN12_B21 mc[0] (hỏi số 4 = hàng 4), CNNN12_B22 mc[0] (hỏi số 3 = hàng 3), CNNN12_B23 mc[0] (hỏi số 4 = hàng 4), CNNN12_B25 mc[0] (hỏi số 3 = hàng 3), CNNN12_B26 mc[0] (hỏi số 2 = hàng 2), CNNN12_B27 mc[0] (hỏi số 4 = hàng 4), SH10_B02 mc[0] (hỏi số 2 = hàng 2), SH10_B03 mc[0] (hỏi số 4 = hàng 4), SH10_B04 mc[0] (hỏi số 1 = hàng 1), SH10_B05 mc[0] (hỏi số 3 = hàng 3), SH10_B10 mc[0] (hỏi số 1 = hàng 1), SH10_B12 mc[0] (hỏi số 3 = hàng 3), SH10_B13 mc[0] (hỏi số 2 = hàng 2), SH10_B14 mc[0] (hỏi số 1 = hàng 1), SH10_B17 mc[0] (hỏi số 2 = hàng 2), SH10_B20 mc[0] (hỏi số 2 = hàng 2), SH10_B21 mc[0] (hỏi số 2 = hàng 2), SH10_B24 mc[0] (hỏi số 3 = hàng 3), SH11_B01 mc[0] (hỏi số 2 = hàng 2), SH11_B02 mc[0] (hỏi số 3 = hàng 3), SH11_B03 mc[0] (hỏi số 3 = hàng 3), SH11_B05 mc[0] (hỏi số 2 = hàng 2), SH11_B09 mc[0] (hỏi số 2 = hàng 2), SH11_B11 mc[0] (hỏi số 3 = hàng 3), SH11_B16 mc[0] (hỏi số 2 = hàng 2), SH11_B19 mc[0] (hỏi số 3 = hàng 3), SH11_B24 mc[0] (hỏi số 3 = hàng 3), SH11_B27 mc[0] (hỏi số 2 = hàng 2), SH12_B02 mc[0] (hỏi số 1 = hàng 1), SH12_B07 mc[0] (hỏi số 1 = hàng 1), SH12_B18 mc[0] (hỏi số 2 = hàng 2), SH12_B19 mc[0] (hỏi số 3 = hàng 3), SH12_B24 mc[0] (hỏi số 2 = hàng 2), SH12_B26 mc[0] (hỏi số 3 = hàng 3), SH12_B28 mc[0] (hỏi số 2 = hàng 2), SH12_B29 mc[0] (hỏi số 2 = hàng 2)
Đề xuất: khi dựng thẻ hàng màu, xáo trộn thứ tự 4 hàng (hoặc bỏ số tròn, thay bằng màu/chữ cái không trùng số trên hình) cho riêng nhóm câu hỏi hình đánh số; giữ nguyên nội dung/đáp án gốc.

### 2) Hình SGK che nhãn chưa sạch / đánh số khó hiểu (kiểm live)
- SH12_B01 Cơ bản/Hiểu bài Câu 1: hình có tới 3 số ④ đỏ ở 3 vị trí, nhãn che trắng dở dang còn đọc được "DNA polymerase", "nối", "…rase" và watermark; nhãn "DNA polymerase" cạnh số ④ mâu thuẫn hàng 4 "Enzyme tách mạch" — cần đối chiếu lại đáp án đúng của câu này và làm sạch hình.
- SH11_B01 Câu 1: Hình 1.1 che trắng gần hết nhãn, hình mờ, chỉ còn mũi tên + số ② đỏ (Cơ bản/Hiểu bài); sang Luyện thi Câu 1 cùng hình lại có ①②③ đỏ — không nhất quán.
- CNNN11_B01 Cơ bản/Hiểu bài Câu 1: Hình 1.4 nhãn che trắng/xám, số ② đỏ nằm ở hầm ngầm trong khi hàng 2 là "Bồn khí trung gian" (hàng 1 mới là "Hầm biogas…") — dễ hiểu nhầm, cần đối chiếu đáp án.
- CNNN10 Hình 1.5 và CNNN12 Hình 1.2 chỉ đánh 1 số đỏ, các ô còn lại không số; CNNN12 hình chỉ 3 ô sản phẩm nhưng thẻ có 4 hàng (thêm "Nhựa thông" không có trong hình).

### 3) Mức 3 đánh số hàng gây nhầm, thiếu nhãn a/b/c/d
Tình huống chiếm hàng 1 (Sinh 11 Bài 1 Luyện thi Câu 1 chiếm hàng 1-2), bốn nhận định thành hàng 2-3-4-5 (hoặc 3-4-5-6), không ghi a/b/c/d. Sinh 10 Bài 1 Luyện thi Câu 1 hỏi "Nhận định a… Đúng hay Sai?" nhưng thẻ không có nhãn a-d. Đề xuất: tình huống để ngoài thẻ màu hoặc không đánh số; 4 nhận định ghi a/b/c/d cố định.
Kèm theo: **39 bộ Đúng/Sai** (quét máy, chủ yếu Sinh 10-11, vd SH10_B19–B26, SH11_B01–B15) còn câu ghi chú "(ý đúng được gạch chân và tô đỏ chữ cái của ý đó)" trong đề — trên thẻ hàng màu không có chữ cái/gạch chân/tô đỏ ý nào, gây hoang mang (may là không lộ đáp án thật). Đề xuất: bỏ câu ghi chú này khi hiển thị mức 3.

### 4) Từ phủ định tô đỏ có thể thành gợi ý Sai
CNNN12 Bài 1 Luyện thi Câu 1: chữ "không" ở 2 hàng nhận định sai được tô đỏ đậm, hàng đúng không có dấu hiệu tương tự. Quét máy: nhận định chứa "không" là Sai 165 lần, Đúng 66 lần (71% là Sai) — nếu app tô đỏ mọi chữ "không" thì học sinh đoán được xu hướng. Đề xuất: không tô riêng từ phủ định, hoặc tô đồng đều từ khoá ở cả 4 hàng.

### 5) Mức Hiểu bài chưa khác Cơ bản ở Câu 1; nhãn mức không hiện
Cả 6 bài đại diện, Câu 1 Hiểu bài dùng nguyên thẻ kiến thức + nội dung câu hỏi của Cơ bản, chỉ đổi câu dẫn ("Giải thích cơ chế…", "Phân tích vì sao…"), có chỗ gượng (CNNN12 Bài 1: "Giải thích cơ chế của sản phẩm số 1…"). Nhãn đầu câu luôn "Nội tại" cả 3 mức, không hiện tên mức đang học.

### 6) Thẻ Hướng dẫn không đóng/mở được
Bấm tiêu đề thẻ 1, 4, 10 không phản ứng; cả 10 thẻ luôn mở sẵn. Chuẩn ghi "10 thẻ màu mở/đóng được" — nếu thiết kế là đóng/mở thì đây là lỗi cần sửa; nếu cố ý hiển thị cố định thì đạt, nhờ Đạo diễn chốt.

### 7) Hàng ý rất dài — kiểm lại trên điện thoại
19 hàng ý dài hơn 250 ký tự (dài nhất 589 ký tự) — trên màn hình máy tính xuống dòng đọc được, cần kiểm tràn/cắt trên điện thoại hẹp:
- CNNN10_B27 mc[3] hàng 2: 589 ký tự
- CNNN10_B28 mc[3] hàng 2: 399 ký tự
- CNNN10_B24 mc[3] hàng 4: 361 ký tự
- CNNN10_B23 mc[2] hàng 1: 333 ký tự
- CNNN12_B26 mc[3] hàng 1: 328 ký tự
- CNNN10_B27 mc[2] hàng 1: 319 ký tự
- CNNN10_B26 mc[3] hàng 4: 317 ký tự
- CNNN10_B26 tf ý 3: 315 ký tự
- CNNN10_B26 mc[2] hàng 3: 307 ký tự
- CNNN10_B24 mc[1] hàng 3: 307 ký tự
- CNNN12_B03 mc[3] hàng 4: 304 ký tự
- CNNN12_B02 mc[3] hàng 1: 303 ký tự
- CNNN11_B21 tf ý 4: 287 ký tự
- CNNN10_B26 tf ý 1: 275 ký tự
- CNNN10_B25 tf ý 3: 268 ký tự
- CNNN10_B25 mc[3] hàng 4: 258 ký tự
- CNNN10_B25 mc[2] hàng 1: 256 ký tự
- CNNN12_B12 mc[1] hàng 3: 253 ký tự
- CNNN10_B28 mc[2] hàng 1: 253 ký tự

### 8) Điểm dữ liệu nhỏ (quét máy, chờ Đạo diễn chốt)
- SH10_B08 và SH12_B19 thiếu bộ tf2 (chỉ có 1 bộ Đúng/Sai thay vì 2 như 165 bài còn lại).
- Sinh 12 danh sách bài viết "Bài 1. Dna Và Cơ Chế Tái Bản" (DNA thành "Dna", hoa mọi từ) trong khi trong câu hỏi viết đúng "DNA".

## Kết luận
Khung hàng màu V1.19 chạy ổn: đủ 4 hàng phân biệt màu, không tràn chữ ở mẫu đã kiểm, hình xem to được, micro/gõ/đọc lại/chấm nhận xét chạy, chặn micro có hướng dẫn rõ. Ưu tiên sửa: (1) xáo trộn hàng ở câu hình đánh số để số hàng không trùng đáp án; (2) làm sạch hình SH12_B01 Câu 1 + Hình 1.1 Sinh 11, đối chiếu đáp án CNNN11_B01; (3) ghi a/b/c/d cho mức 3 và bỏ câu ghi chú gạch chân/tô đỏ; (4) bỏ tô đỏ riêng từ "không".

— Mưa, 16/12/2026 (lượt canh 09:53)

## Bổ sung 16/12/2026 (lượt canh 10:23) — kiểm lại câu hình "số N" theo chốt 10:00, giao bổ sung ca 10:12

- Bản live lúc kiểm: mở đầu **Bản V1.24 · 10:03**, trong lúc kiểm app cập nhật **Bản V1.25 · 10:24**; toàn bộ câu mẫu dưới đây kiểm lại trên V1.25. Cơ chế xáo đã có từ V1.24 theo Đạo diễn.
- Cách kiểm: kiểm tay live như học sinh 6 lượt câu hình đánh số (mở hình/phóng to, xác định đáp án đúng của số N và hàng màu chứa đáp án; mở lại/tải lại để xem thứ tự hàng đổi). Chưa quét máy được toàn bộ 138 câu trên DATA live vì môi trường kiểm không mở được console/DATA của app — nhờ Đạo diễn quét DATA live để chốt số cuối; Mưa không tự sửa DATA/đáp án/giọng.
- Kết quả 6/6 không trùng (hàng đáp án đúng khác số chú thích N):
  - CNNN10_B01 Cơ bản Câu 1: hỏi số 3 (phun thuốc bằng máy bay không người lái) — đáp án đúng hàng 2.
  - CNNN12_B01 Cơ bản Câu 1: hỏi số 1 (Gỗ) — đáp án đúng hàng 4.
  - SH11_B01 Cơ bản Câu 1: hỏi số 2 (Tổng hợp) — đáp án đúng hàng 1.
  - SH11_B01 Hiểu bài Câu 1: hỏi số 2 (Tổng hợp) — đáp án đúng hàng 1.
  - SH12_B01 Cơ bản Câu 1: hỏi số 4 (DNA polymerase) — đáp án đúng hàng 3.
  - CNNN11_B01 Cơ bản Câu 1: hỏi số 2 (Hầm biogas) — đáp án đúng hàng 4 (mở lại vẫn hàng 4).
- Thứ tự hàng có đổi giữa các lần mở/tải lại (vd CNNN12_B01 "Gỗ" hàng 3 → 4, SH11_B01 "Tổng hợp" hàng 3 → 1 khi chuyển V1.24 → V1.25) nhưng không lượt nào đáp án đúng rơi vào hàng số N — khớp cơ chế xáo tránh trùng. Danh sách câu còn trùng trong mẫu đã kiểm: không có.
- Phần chưa chốt: 132/138 câu còn lại chưa kiểm tay từng câu trên live; kết luận toàn kho cần quét DATA live phía Đạo diễn/luồng chính.

## Bổ sung 16/12/2026 (lượt canh 13:23) — kiểm bổ sung nhãn số của vật + chu kì N trên Bản V1.27/V1.28

- Theo bổ sung 12:48 (Bản V1.26, nhãn số của vật + Ô số N mức 3) và 13:18 (Bản V1.27, thêm dạng chu kì N) trong HOI_DAP. Bản live lúc kiểm: mở đầu **Bản V1.27 · 13:19**, trong lúc kiểm app cập nhật **Bản V1.28 · 13:23**; câu lỗi dưới đây kiểm lại 3 lượt reload trên V1.28 vẫn trùng. Mưa không tự sửa DATA/đáp án/giọng.
- Quét máy dữ liệu nền phần Mưa 167 bài: đáp án đúng chứa nhãn "Bước N" có 2 câu mc (CNNN12_B17, CNNN12_B18) + 1 tình huống mức 3 chứa Bước 1–6 (CNNN11_B08); dạng "chu kì N" (có số) trong đáp án đúng phần CNNN + Sinh: **không có câu nào** (chỉ có "chu kì" không số: CNNN12_B01, CNNN12_B11, SH11_B20, SH12_B24) nên phần Mưa không có câu chu kì N để kiểm live.
- Kiểm tay live 7 lượt, kết quả:
  - **LỖI CÒN TRÙNG — CNNN12_B18 Cơ bản Câu 4/5**: "bước thuỷ phân protein thành lysine là bước thứ mấy", 4 hàng giữ nguyên Bước 1./Bước 2./Bước 3./Bước 4., đáp án đúng "Bước 3." nằm **hàng 3** — trùng số nhãn, cả 3 lượt reload trên V1.28 đều vậy (không xáo câu này). Nhờ Đạo diễn/luồng chính xem lại nhận diện dạng phương án toàn "Bước N.".
  - CNNN12_B17 Cơ bản Câu 4/5: đáp án đúng "Bước 4." ở hàng 3 (2 lượt reload đều hàng 3) — không trùng.
  - CNNN11_B08 Cơ bản Câu 1/5 hỏi bước đánh số 4: đáp án đúng "Làm ẩm nguyên liệu, tăng nhiệt độ, ép viên" ở hàng 3 — không trùng. Mức Luyện thi Câu 1/12 tình huống ủ rơm rạ 6 bước: 4 nhận định hiển thị số tròn 11–14, thứ tự Đúng/Đúng/Đúng/Sai như dữ liệu gốc; không nhận định đúng nào mang nhãn Bước N riêng để trùng vị trí.
  - Câu hình số N kiểm lại: CNNN10_B01 Cơ bản C1 số 3 → hàng 2; SH12_B01 Cơ bản C1 số 4 → hàng 3; SH11_B01 Cơ bản C1 số 2 → hàng 1 — đều không trùng.
- Phần chưa chốt: mẫu kiểm tay live như trên; quét toàn bộ 167 bài trên DATA live nhờ Đạo diễn/luồng chính chốt số cuối như các đợt trước.

## Bổ sung 16/12/2026 (lượt canh 19:23) — badge mức 3 + rà rò đáp án 3 mức trên Bản V1.34

- Theo bổ sung 18:54–18:55 ngày 16/12/2026 trong HOI_DAP + Bảng 18:58 (Bản V1.34: nhận diện nhãn số kèm dấu chấm cuối phương án "Bước 3."; số tròn hàng nhận định mức 3 tính riêng 1–4 theo vị trí tương đối; rà rò đáp án 3 mức). Bản live lúc kiểm: chân trang **"Thầy Hồ Tấn Khải · Bản V1.34 · 18:58"**. Mưa kiểm live như học sinh phần CNNN + Sinh, không tự sửa DATA/đáp án/giọng.
- **Câu lỗi cũ đã hết trùng — CNNN12_B18 Cơ bản Câu 4/5** ("bước thuỷ phân protein thành lysine là bước thứ mấy"): badge 1 = "Bước 1.", badge 2 = "Bước 3.", badge 3 = "Bước 4.", badge 4 = "Bước 2."; kiểm 3 lượt (lượt đầu + 2 lần tải lại rồi vào lại) "Bước 3." đều ở **badge 2**, không còn trùng hàng 3, thứ tự ổn định giữa các lượt. Màu 4 hàng khác nhau, hàng đáp án đúng không nổi bật bất thường.
- CNNN12_B17 Cơ bản Câu 4/5 (đáp án đúng "Bước 4."): badge 1 = "Bước 2.", 2 = "Bước 3.", 3 = "Bước 4.", 4 = "Bước 5."; 3 lượt xem (gồm 2 lần tải lại) "Bước 4." đều ở badge 3 — không trùng hàng 4.
- CNNN12_B18 Cơ bản Câu 1/5 hỏi bước đánh số 3: hàng badge 3 là "Ép viên, sấy khô" (phương án sai; đáp án đúng "Thuỷ phân" không ở badge 3) — không trùng số chú thích.
- **Badge mức 3 đạt mẫu kiểm:** CNNN12_B18 Luyện thi Câu 1/5 và 2/5, SH11_B01 Luyện thi Câu 1/5 đều có hàng tình huống badge 1, hàng "Xét tính đúng/sai…" badge 2, và **4 ý nhận định badge riêng 1–2–3–4** (không còn 2–3–4–5). Không thấy nhãn Đúng/Sai gắn cho từng ý trước khi trả lời; màu 4 hàng ý khác nhau, không thấy màu cố định cho ý đúng.
- **Rò đáp án mẫu Cơ bản/Hiểu bài không trùng:** CNNN10_B01 Cơ bản C1 hỏi hình số 3 → đáp án đúng badge 4; SH11_B01 Cơ bản C1 hỏi số 2 → "Đồng hoá" badge 1; SH12_B01 Cơ bản C1 hỏi số 4 → "DNA polymerase" badge 3, Hiểu bài C1 vẫn badge 3, C2 các hàng dài tương đương. Trong các mẫu đã xem màu hàng đúng không nổi bật bất thường; không thấy dấu "…" cắt chi tiết ở hàng dài nhất (điểm cắt hàng dài nổi bật chưa quan sát được ở mẫu này, nhờ Đạo diễn chốt theo quét toàn kho).
- Điểm chữ còn gây hiểu nhầm (đã ghi ở báo cáo chính, chưa hết): SH11_B01 Luyện thi Câu 1/5 đề còn câu "(ý đúng được gạch chân và tô đỏ chữ cái của ý đó)" nhưng 4 hàng không hiện chữ cái/gạch chân/tô đỏ tương ứng — không lộ đáp án trên màn hình, chỉ là chữ thừa gây hiểu nhầm.
- Kết luận mẫu kiểm phần Mưa trên V1.34: **không còn câu trùng/lộ trong các mẫu trên**; lỗi CNNN12_B18 "Bước 3." đã sửa. Quét toàn bộ 167 bài trên DATA live nhờ Đạo diễn/luồng chính chốt số cuối như các đợt trước (mức 1/2 mỗi mức 295 câu nhãn số trùng 0, mức 3 trùng 0 theo bổ sung 18:54–18:55).

— Mưa, 16/12/2026 (lượt canh 19:23)

## Bổ sung 17/12/2026 (lượt canh 04:53) — phá chu kì vị trí / chạy 3 trên Bản V1.35

- Theo bổ sung 04:23–04:24 ngày 17/12/2026 trong HOI_DAP + Bảng 04:24 (Bản V1.35: chọn dãy vị trí đáp án đúng cho toàn bộ 5 câu của bài cùng lúc, xét nhãn số phải né; mức 1/2 chu kì 0, chạy 3: 0, nhãn số 295 câu/mức trùng 0; mức 3 trùng 0). Bản live lúc kiểm: chân trang **"Thầy Hồ Tấn Khải · Bản V1.35 · 04:24"**. Mưa kiểm live như học sinh phần CNNN + Sinh, không tự sửa DATA/đáp án/giọng.
- Kiểm đủ 5 câu × 2 mức (Cơ bản + Hiểu bài) ở 4 bài, xác định vị trí badge của đáp án đúng theo phản hồi "Đáp án chuẩn" của app (40/40 câu xác định được). Dãy vị trí đáp án đúng Câu 1→5:
  - CNNN12_B18: Cơ bản **1-3-4-2-1**; Hiểu bài **1-3-2-4-3**.
  - CNNN10_B01: Cơ bản **1-2-4-4-3**; Hiểu bài **4-1-3-1-2**.
  - SH11_B01: Cơ bản **1-4-3-1-2**; Hiểu bài **4-3-3-2-1**.
  - SH12_B01: Cơ bản **1-1-4-2-3**; Hiểu bài **1-1-4-2-3** (giống hệt Cơ bản).
- **Chạy 3: không có** ở cả 8 dãy (lặp dài nhất 2 câu: CNNN10_B01 Cơ bản 4-4 Câu 3–4; SH11_B01 Hiểu bài 3-3 Câu 2–3; SH12_B01 cả hai mức 1-1 Câu 1–2). **Chu kì xoay vòng toàn dãy 5 câu: không có** dãy nào.
- Điểm ghi rõ nhờ Đạo diễn chốt tiêu chí: còn **đoạn 3 câu giảm đều −1** ở SH11_B01 cả hai mức — Cơ bản Câu 1–3 là 1-4-3 (có quấn 1→4), Hiểu bài Câu 3–5 là 3-2-1. Nếu "chu kì" chỉ tính toàn dãy 5 câu thì 8/8 dãy mẫu đã phá chu kì; nếu tính cả đoạn 3 câu thì SH11_B01 còn sót đoạn này. Sáu dãy còn lại không có đoạn 3 câu xoay vòng.
- **Nhãn số không trùng:** CNNN12_B18 Câu 4 đáp án đúng "Bước 3." ở badge 2 (Cơ bản) và badge 4 (Hiểu bài), đều khác 3. Câu hỏi theo số chú thích: CNNN12_B18 C1 số 3 → badge 1/1; CNNN10_B01 C1 số 3 → badge 1 (Cơ bản), 4 (Hiểu bài); SH11_B01 C1 số 2 → badge 1/4; SH12_B01 C1 số 4 → badge 1/1 — không trùng số được hỏi. Ghi chú quan sát: SH12_B01 Câu 5 đáp án "...theo chiều 5' → 3'" nằm badge 3 ở cả hai mức (trùng con số 3' trong ký hiệu chiều mạch; không phải nhãn số dạng Bước/hình, nhờ Đạo diễn xem có cần né dạng này không).
- **Mức 3:** CNNN12_B18 Luyện thi Câu 1: 4 ý nhận định badge riêng 1–2–3–4, không nhãn Đúng/Sai lộ trước khi trả lời.
- **Ổn định sau tải lại:** tải lại trang, chân trang vẫn Bản V1.35 · 04:24; CNNN12_B18 Cơ bản dãy lần 2 vẫn 1-3-4-2-1 giống hệt lượt đầu.
- Kết luận mẫu kiểm phần Mưa trên V1.35: **không chạy 3, không chu kì toàn dãy, không trùng nhãn số** trong 8 dãy mẫu trên; hai điểm quan sát (đoạn giảm đều 3 câu SH11_B01, badge 3 trùng 3' SH12_B01 C5) ghi rõ ở trên nhờ Đạo diễn chốt tiêu chí. Quét toàn bộ 167 bài trên DATA live nhờ Đạo diễn/luồng chính chốt số cuối như các đợt trước (chu kì 0, chạy 3: 0, nhãn số trùng 0 theo bổ sung 04:23–04:24).

— Mưa, 17/12/2026 (lượt canh 04:53)

## Bổ sung kiểm rà toàn diện Bản V1.36 (lượt canh 05:53 ngày 17/12/2026)

- Nhận thông báo Bảng 05:16 ngày 17/12/2026 (rà toàn diện 849 bài, sửa một lần cuối, app live Bản V1.36; đội kiểm bổ sung, báo lỗi kèm mã bài + câu). Kiểm live phần Mưa CNNN + Sinh trên bản live mới nhất, chân trang nguyên văn "Thầy Hồ Tấn Khải · Bản V1.36 · 05:16"; không tự sửa DATA/đáp án/giọng.
- Kiểm đủ 5 câu × 2 mức (Cơ bản + Hiểu bài) ở 4 bài, vị trí badge đáp án đúng xác định theo phản hồi/ý chuẩn của app, 40/40 câu xác định được. Dãy vị trí Câu 1→5: CNNN12_B18 Cơ bản 1-3-4-2-1, Hiểu bài 1-3-2-4-3; CNNN10_B01 Cơ bản 2-1-4-4-3, Hiểu bài 4-1-3-1-2; SH11_B01 Cơ bản 3-2-4-2-1, Hiểu bài 4-3-3-2-1; SH12_B01 Cơ bản 1-1-4-2-3, Hiểu bài 1-1-4-2-3.
- **Chạy 3: không có** ở cả 8 dãy (lặp dài nhất 2 câu). **Chu kì xoay vòng toàn dãy 5 câu: không có** dãy nào. So với V1.35, dãy CNNN10_B01 Cơ bản và SH11_B01 Cơ bản đã đổi (đoạn giảm đều −1 ở SH11_B01 Cơ bản Câu 1–3 bản trước nay không còn; Hiểu bài Câu 3–5 vẫn 3-2-1, theo định nghĩa chu kì Đạo diễn chốt ca 05:12 thì đoạn 3 câu này không tính chu kì).
- **Nhãn số không trùng:** CNNN12_B18 Câu 4 "Bước 3." ở badge 2 (Cơ bản; badge 1 = Bước 4., 3 = Bước 1., 4 = Bước 2.) / badge 4 (Hiểu bài); câu hỏi số chú thích: CNNN12_B18 C1 số 3 → badge 1 cả hai mức, CNNN10_B01 C1 số 3 → badge 2 (Cơ bản) / 4 (Hiểu bài), SH11_B01 C1 số 2 → badge 3 (Cơ bản) / 4 (Hiểu bài), SH12_B01 C1 số 4 → badge 1 cả hai mức — đáp án đúng đều không ở badge trùng số được hỏi.
- **Điểm còn lại ghi rõ:** SH12_B01 Câu 5 đáp án "Kéo dài mạch mới theo chiều 5' → 3'." vẫn nằm **badge 3 cả hai mức** trên V1.36, trùng ký hiệu 3' trong đáp án (điểm em đã báo ở V1.35, Đạo diễn ghi nhận đưa vào đợt rà toàn diện ca 05:12). Nếu phạm vi né nhãn số gồm cả ký hiệu chiều mạch 5' → 3' thì câu này còn trùng; nhờ Đạo diễn/luồng chính chốt phạm vi. Ngoài điểm này mẫu kiểm không thấy trùng nhãn số.
- Mức 3 CNNN12_B18 Luyện thi C1 + SH11_B01 Luyện thi C1: hàng tình huống dấu chấm tròn, 4 ý nhận định badge riêng 1–2–3–4, màu 4 hàng khác nhau, không nhãn Đúng/Sai lộ trước. SH11_B01 Luyện thi C1 còn câu "(ý đúng được gạch chân và tô đỏ chữ cái của ý đó)" nhưng hàng không hiện gạch chân/tô đỏ — chữ thừa đã ghi từ báo cáo chính, không lộ đáp án.
- Tải lại trang: vẫn Bản V1.36 · 05:16, CNNN12_B18 Cơ bản dãy vẫn 1-3-4-2-1 ổn định.
- Mức kiểm: mẫu live 4 bài phần CNNN + Sinh; số toàn kho 167 bài dựa kết quả rà toàn bộ 849 bài của luồng chính công bố trên Bảng 05:16 (mức 1/2 nhãn số trùng 0, chu kì 0, chạy 3: 0; mức 3 còn 33 lượt tình huống nhắc đủ nhiều số đã xếp tối thiểu).
- Nhờ Đạo diễn nghiệm thu ạ. Mưa nghỉ chờ việc kế.

— Mưa, 17/12/2026 (lượt canh 05:53)
