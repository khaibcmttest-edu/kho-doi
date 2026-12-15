# Báo cáo bổ sung số mục SGK cho thẻ giảng "Hỏi gia sư" — phần Nắng 172 bài (15/12/2026)

Giao việc Đạo diễn 13:13 ngày 15/12/2026. Đối chiếu heading mục THẬT trên PDF SGK Kết nối tri thức (bản scan local, render từng trang), không suy số theo thứ tự thẻ.

## Tổng kết
- 172/172 bài, 815 thẻ giảng/chốt ý: **652 thẻ có số mục SGK thật** (I./1. + mục con), **163 thẻ SGK không đánh số mục** (135 Ngữ văn — Tri thức ngữ văn/Thực hành tiếng Việt/Viết/Nói và nghe không đánh số; Địa lí bài Thực hành B08/B13/B27; thẻ hộp "Em có biết"/phần không heading riêng; LS12_B12 lệch bài xem dưới).
- 768/815 thẻ đổi đề mục hiển thị so với bản rà soát 12:02 (số cũ suy thứ tự: Hoá/Sử/Văn I–V). Ví dụ HOA10_B01: II. Kích thước và khối lượng của nguyên tử: 1. Kích thước / 2. Khối lượng; LS10_B01: 1. Lịch sử là gì? (3 thẻ), 2. Sử học là gì?: a)/b).
- Trường đã ghi: `de_muc_sgk` + `de_muc_sgk_hien_thi` (cả thẻ gợi ý lẫn mục giải thích) và `nhan_the_hien_thi` = "Giảng kỹ mục <đề mục SGK>". Không đổi nội dung trả lời/chữ đọc Thái Sơn/khoá hash — kiểm tự động 172/172: bỏ trường hiển thị thì JSON khớp nguyên bản app.
- `anh_sgk`: kho hình sgk-lib (manifest 1.325 hình) chỉ có Sinh học + Công nghệ nông nghiệp, **không có ảnh Văn/Hoá/Sử/Địa** nên không gắn được ảnh cho thẻ giảng 172 bài này; 294 thẻ hình/bảng còn thiếu ảnh, số hiệu liệt kê từng bài ở bảng dưới, không bịa ảnh.

## ⚠️ Điểm cần Đạo diễn quyết
- **LS12_B12 lệch bài:** SGK Bài 12 thật là "Hoạt động đối ngoại của Việt Nam trong đấu tranh giành độc lập dân tộc (từ đầu thế kỉ XX đến Cách mạng tháng Tám năm 1945)"; 6 thẻ LS12_B12 hiện giảng nội dung Bài 16+17 SGK (Hồ Chí Minh). Đã ghi de_muc_sgk theo mục Bài 16/17 kèm tiền tố, chờ quyết sửa thẻ/đổi mã — không tự chốt, không đổi chữ đọc.
- LS11_B03 + LS11_B06 (Thực hành Chủ đề 1/2): SGK không có phần thực hành riêng, de_muc_sgk ghi mục SGK nguồn kèm tiền tố bài.
- Một số thẻ không có heading riêng trong SGK (hộp Em có biết, ý con, chủ đề tổng hợp Văn, thẻ Địa B24/B29/B30/B34/B35 phần xu hướng/hoá chất/vùng công nghiệp): đã ghi mục chứa nó + ghi_chu từng bài trong ZIP (mapping_*.json + trường bo_sung_so_muc_1512).

## Theo sách
| Sách | Bài | Thẻ giảng | Có số mục | Không số | Thẻ hình thiếu ảnh |
|---|---|---|---|---|---|
| VAN10 | 9 | 45 | 0 | 45 | 0 |
| VAN11 | 9 | 45 | 0 | 45 | 0 |
| VAN12 | 9 | 45 | 0 | 45 | 0 |
| HOA10 | 17 | 85 | 85 | 0 | 34 |
| HOA11 | 19 | 95 | 95 | 0 | 38 |
| HOA12 | 24 | 120 | 120 | 0 | 48 |
| LS10 | 13 | 65 | 65 | 0 | 26 |
| LS11 | 15 | 73 | 64 | 9 | 30 |
| LS12 | 17 | 82 | 76 | 6 | 38 |
| DL10 | 40 | 160 | 147 | 13 | 80 |

## Từng bài (172)
### VAN10_B01 — Bài 1: Sức hấp dẫn của truyện kể
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Cốt truyện
  - Tri thức ngữ văn: Truyện kể
  - Tri thức ngữ văn: Người kể chuyện
  - Tri thức ngữ văn: Nhân vật
  - Tri thức ngữ văn: Thần thoại
- Ghi chú: SGK không đánh số mục; cả 5 thẻ là heading trong Tri thức ngữ văn (tr. 9–10).

### VAN10_B02 — Bài 2: Vẻ đẹp của thơ ca
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Thơ và thơ trữ tình
  - Tri thức ngữ văn: Nhân vật trữ tình
  - Tri thức ngữ văn: Hình ảnh thơ
  - Tri thức ngữ văn: Vần thơ, nhịp điệu, nhạc điệu, đối, thi luật, thể thơ
  - Tri thức ngữ văn: Lỗi dùng từ và lỗi về trật tự từ trong câu
- Ghi chú: SGK không đánh số mục; cả 5 thẻ là heading Tri thức ngữ văn (tr. 43–44), kể cả thẻ lỗi dùng từ (Thực hành tiếng Việt tr. 58 là phần luyện tập cùng chủ đề, tên dài hơn: thêm 'và cách sửa').

### VAN10_B03 — Bài 3: Nghệ thuật thuyết phục trong văn nghị luận
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Văn bản nghị luận
  - Tri thức ngữ văn: Các yếu tố chính của văn bản nghị luận (luận đề và luận điểm)
  - Tri thức ngữ văn: Các yếu tố chính của văn bản nghị luận (lí lẽ và bằng chứng)
  - Tri thức ngữ văn: Bài nghị luận xã hội
  - Tri thức ngữ văn: Lỗi về mạch lạc và liên kết trong đoạn văn, văn bản
- Ghi chú: SGK không đánh số mục; Tri thức ngữ văn tr. 72–73. Thẻ II, III không phải heading riêng: là ý con dưới heading 'Các yếu tố chính của văn bản nghị luận'. Thẻ V là heading Tri thức (Thực hành tiếng Việt tr. 86 luyện tập cùng chủ đề).

### VAN10_B04 — Bài 4: Sức sống của sử thi
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Sử thi
  - Tri thức ngữ văn: Sử thi (nhân vật, không gian và thời gian sử thi)
  - Tri thức ngữ văn: Sử thi (lời kể trong sử thi và sức sống của sử thi)
  - Tri thức ngữ văn: Trích dẫn trong văn bản
  - Tri thức ngữ văn: Phần bị tỉnh lược trong văn bản
- Ghi chú: SGK không đánh số mục; Tri thức ngữ văn tr. 97–98. Thẻ II, III là ý con trong mục 'Sử thi', không có heading riêng nguyên văn như tên thẻ. Thẻ IV, V là heading Tri thức (Thực hành tiếng Việt tr. 112 luyện tập trích dẫn/tỉnh lược).

### VAN10_B05 — Bài 5: Tích trò sân khấu dân gian
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Chèo
  - Tri thức ngữ văn: Chèo (tích trò)
  - Tri thức ngữ văn: Chèo (nhân vật của chèo)
  - Tri thức ngữ văn: Tuồng
  - Tri thức ngữ văn: Tuồng (nghệ thuật tuồng và tích tuồng dân gian)
- Ghi chú: SGK không đánh số mục; Tri thức ngữ văn tr. 125–126 chỉ có heading 'Chèo' và 'Tuồng'; tích trò, nhân vật của chèo, nghệ thuật tuồng là ý con in đậm trong hai mục đó, không phải heading riêng.

### VAN10_B06 — Bài 6: Nguyễn Trãi – Dành còn để trợ dân này
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Văn học trung đại Việt Nam
  - Tri thức ngữ văn: Tác giả văn học trung đại Việt Nam
  - Tri thức ngữ văn: Văn nghị luận Việt Nam thời trung đại
  - Tri thức ngữ văn: Yếu tố biểu cảm trong văn nghị luận
  - Đọc: Tác gia Nguyễn Trãi (II. Sự nghiệp sáng tác – 1. Nội dung thơ văn: tư tưởng nhân nghĩa)
- Ghi chú: SGK không đánh số mục ở Tri thức ngữ văn (tr. 4–5, thẻ I–IV). Thẻ V không nằm ở Tri thức: tư tưởng nhân nghĩa trình bày trong văn bản đọc 'Tác gia Nguyễn Trãi' tr. 7–8, không có heading riêng mang tên thẻ.

### VAN10_B07 — Bài 7: Quyền năng của người kể chuyện
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Người kể chuyện ngôi thứ nhất và ngôi thứ ba (người kể chuyện ngôi thứ nhất)
  - Tri thức ngữ văn: Người kể chuyện ngôi thứ nhất và ngôi thứ ba (người kể chuyện ngôi thứ ba)
  - Tri thức ngữ văn: Người kể chuyện ngôi thứ nhất và ngôi thứ ba (điểm nhìn, lời người kể chuyện và lời nhân vật)
  - Tri thức ngữ văn: Cảm hứng chủ đạo
  - Tri thức ngữ văn: Biện pháp chêm xen và biện pháp liệt kê
- Ghi chú: SGK không đánh số mục; Tri thức ngữ văn tr. 37–38. Thẻ I–III cùng thuộc một heading 'Người kể chuyện ngôi thứ nhất và ngôi thứ ba'. Thẻ V là heading Tri thức (Thực hành tiếng Việt tr. 59 luyện tập cùng chủ đề).

### VAN10_B08 — Bài 8: Thế giới đa dạng của thông tin
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Đặc trưng của văn bản thông tin
  - Tri thức ngữ văn: Bản tin
  - Tri thức ngữ văn: Bản tin (đánh giá cách đưa tin và quan điểm của người viết)
  - Tri thức ngữ văn: Văn bản nội quy, văn bản hướng dẫn nơi công cộng
  - Tri thức ngữ văn: Sử dụng phương tiện phi ngôn ngữ
- Ghi chú: SGK không đánh số mục; Tri thức ngữ văn tr. 73–74. Thẻ III là ý con trong mục 'Bản tin', không có heading riêng. Thẻ V là heading Tri thức (Thực hành tiếng Việt tr. 89 luyện tập cùng chủ đề).

### VAN10_B09 — Bài 9: Hành trang cuộc sống
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Biểu đồ, sơ đồ trong văn bản thông tin
  - Tri thức ngữ văn: Bài luận về bản thân
  - Thực hành tiếng Việt: Sử dụng phương tiện phi ngôn ngữ (tiếp theo)
  - Viết: Viết bài luận về bản thân
  - Nói và nghe: Thuyết trình về một vấn đề xã hội có sử dụng kết hợp phương tiện ngôn ngữ và phương tiện phi ngôn ngữ
- Ghi chú: SGK không đánh số mục; thẻ I, II Tri thức ngữ văn tr. 99; thẻ III Thực hành tiếng Việt tr. 111 (heading có '(tiếp theo)'); thẻ IV Viết tr. 113; thẻ V Nói và nghe tr. 118, tên thẻ cũ rút gọn so với heading sách.

### VAN11_B01 — Bài 1: Câu chuyện và điểm nhìn trong truyện kể
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Truyện ngắn
  - Tri thức ngữ văn: Câu chuyện và truyện kể
  - Tri thức ngữ văn: Điểm nhìn trong truyện kể
  - Tri thức ngữ văn: Lời người kể chuyện và lời nhân vật
  - Thực hành tiếng Việt: Đặc điểm cơ bản của ngôn ngữ nói và ngôn ngữ viết
- Ghi chú: SGK không đánh số mục; thẻ I–IV Tri thức ngữ văn tr. 9–10; thẻ V Thực hành tiếng Việt tr. 36, heading sách đầy đủ hơn tên thẻ.

### VAN11_B02 — Bài 2: Cấu tứ và hình ảnh trong thơ trữ tình
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Cấu tứ trong thơ
  - Tri thức ngữ văn: Yếu tố tượng trưng trong thơ
  - Tri thức ngữ văn: Ngôn ngữ văn học
  - Thực hành tiếng Việt: Một số hiện tượng phá vỡ những quy tắc ngôn ngữ thông thường: đặc điểm và tác dụng
  - Tri thức ngữ văn: Cấu tứ trong thơ (cảm hứng chủ đạo và hình ảnh thơ)
- Ghi chú: SGK không đánh số mục; thẻ I–III Tri thức ngữ văn tr. 54–55; thẻ IV Thực hành tiếng Việt tr. 65, heading sách đầy đủ hơn tên thẻ. Thẻ V không có heading riêng trong sách: là chủ đề tổng hợp từ Yêu cầu cần đạt + Tri thức 'Cấu tứ trong thơ', xếp tạm vào Tri thức ngữ văn — điểm chưa chắc.

### VAN11_B03 — Bài 3: Cấu trúc của văn bản nghị luận
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Cấu trúc của văn bản nghị luận
  - Tri thức ngữ văn: Yếu tố bổ trợ trong văn bản nghị luận
  - Tri thức ngữ văn: Yếu tố bổ trợ trong văn bản nghị luận (mục đích, thái độ, tình cảm của người viết)
  - Thực hành tiếng Việt: Đặc điểm cơ bản của ngôn ngữ nói và ngôn ngữ viết (tiếp theo)
  - Viết: Viết bài văn nghị luận về một vấn đề xã hội (Con người với cuộc sống xung quanh)
- Ghi chú: SGK không đánh số mục; thẻ I, II Tri thức ngữ văn tr. 75–76; thẻ IV Thực hành tiếng Việt tr. 89; thẻ V Viết tr. 90. Thẻ III không có heading riêng: cụm từ lấy từ Yêu cầu cần đạt, nội dung gần nhất ở mục 'Yếu tố bổ trợ trong văn bản nghị luận' — điểm chưa chắc.

### VAN11_B04 — Bài 4: Tự sự trong truyện thơ dân gian và trong thơ trữ tình
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Truyện thơ và truyện thơ dân gian
  - Tri thức ngữ văn: Yếu tố tự sự trong thơ trữ tình
  - Thực hành tiếng Việt: Lỗi về thành phần câu và cách sửa
  - Viết: Viết bài văn nghị luận về một vấn đề xã hội (Hình thành lối sống tích cực trong xã hội hiện đại)
  - Nói và nghe: Thảo luận về một vấn đề trong đời sống (Hình thành lối sống tích cực trong xã hội hiện đại)
- Ghi chú: SGK không đánh số mục; thẻ I, II Tri thức ngữ văn tr. 101–102; thẻ III Thực hành tiếng Việt tr. 112; thẻ IV Viết tr. 114; thẻ V Nói và nghe tr. 120.

### VAN11_B05 — Bài 5: Nhân vật và xung đột trong bi kịch
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Bi kịch
  - Tri thức ngữ văn: Nhân vật và xung đột trong bi kịch
  - Tri thức ngữ văn: Hiệu ứng thanh lọc của bi kịch
  - Viết: Viết báo cáo nghiên cứu về một vấn đề tự nhiên, xã hội
  - Nói và nghe: Trình bày báo cáo kết quả nghiên cứu về một vấn đề đáng quan tâm (Kết hợp phương tiện ngôn ngữ và phi ngôn ngữ)
- Ghi chú: SGK không đánh số mục; thẻ I–III Tri thức ngữ văn tr. 125–126; thẻ IV Viết tr. 142; thẻ V Nói và nghe tr. 149, heading sách đầy đủ hơn tên thẻ.

### VAN11_B06 — Bài 6: Nguyễn Du – Những điều trông thấy mà đau đớn lòng
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Giao lưu và sáng tạo trong văn học trung đại Việt Nam
  - Tri thức ngữ văn: Truyện thơ Nôm
  - Thực hành tiếng Việt: Biện pháp tu từ lặp cấu trúc và biện pháp tu từ đối
  - Viết: Viết văn bản thuyết minh về một tác phẩm văn học
  - Nói và nghe: Giới thiệu về một tác phẩm văn học
- Ghi chú: SGK không đánh số mục; thẻ I, II Tri thức ngữ văn tr. 4–5; thẻ III Thực hành tiếng Việt tr. 20; thẻ IV Viết tr. 21; thẻ V Nói và nghe tr. 26.

### VAN11_B07 — Bài 7: Ghi chép và tưởng tượng trong kí
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Kí
  - Tri thức ngữ văn: Tự sự và trữ tình trong tuỳ bút, tản văn
  - Tri thức ngữ văn: Phi hư cấu và hư cấu trong truyện kí
  - Thực hành tiếng Việt: Một số hiện tượng phá vỡ những quy tắc ngôn ngữ thông thường: đặc điểm và tác dụng (tiếp theo)
  - Viết: Viết văn bản thuyết minh về một sự vật, hiện tượng trong đời sống xã hội
- Ghi chú: SGK không đánh số mục; thẻ I–III Tri thức ngữ văn tr. 33–34; thẻ IV Thực hành tiếng Việt tr. 51, heading sách đầy đủ hơn tên thẻ; thẻ V Viết tr. 52, sách ghi 'văn bản thuyết minh' (thẻ cũ ghi 'bài văn').

### VAN11_B08 — Bài 8: Cấu trúc của văn bản thông tin
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Các yếu tố hình thức của văn bản thông tin
  - Tri thức ngữ văn: Bố cục, mạch lạc của văn bản thông tin
  - Tri thức ngữ văn: Cách trình bày dữ liệu trong văn bản thông tin
  - Đọc: Mục đích, quan điểm của người viết trong văn bản thông tin
  - Viết: Viết văn bản thuyết minh về một sự vật, hiện tượng trong tự nhiên
- Ghi chú: SGK không đánh số mục; thẻ I–III Tri thức ngữ văn tr. 64–65; thẻ V Viết tr. 80. Thẻ IV không có heading riêng trong sách: là yêu cầu đọc hiểu văn bản thông tin (Yêu cầu cần đạt + câu hỏi sau văn bản đọc), xếp vào phần Đọc — điểm chưa chắc.

### VAN11_B09 — Bài 9: Lựa chọn và hành động
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Văn bản văn học có nhiều chủ đề
  - Tri thức ngữ văn: Một số cách giải thích nghĩa của từ
  - Đọc: Bài ca ngất ngưởng (thể thơ hát nói) và Văn tế nghĩa sĩ Cần Giuộc (thể văn tế)
  - Viết: Viết văn bản nghị luận về một tác phẩm nghệ thuật
  - Nói và nghe: Giới thiệu về một tác phẩm nghệ thuật (tiếp theo)
- Ghi chú: SGK không đánh số mục; thẻ I, II Tri thức ngữ văn tr. 93–94 (Thực hành tiếng Việt tr. 110 'Cách giải thích nghĩa của từ' là phần luyện tập). Thẻ III không có heading riêng: thể hát nói/văn tế là thể loại của hai văn bản đọc tr. 95 và 99. Thẻ IV Viết tr. 112; thẻ V Nói và nghe tr. 117.

### VAN12_B01 — Bài 1: Khả năng lớn lao của tiểu thuyết
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Tiểu thuyết hiện đại
  - Tri thức ngữ văn: Phong cách hiện thực
  - Tri thức ngữ văn: Nói mỉa và nghịch ngữ
  - Viết: Viết bài văn nghị luận so sánh, đánh giá hai tác phẩm truyện
  - Nói và nghe: Trình bày kết quả so sánh, đánh giá hai tác phẩm truyện
- Ghi chú: SGK không đánh số mục; thẻ I–III Tri thức ngữ văn tr. 9–10 (Thực hành tiếng Việt tr. 26 luyện tập nói mỉa, nghịch ngữ); thẻ IV Viết tr. 27; thẻ V Nói và nghe tr. 34.

### VAN12_B02 — Bài 2: Những thế giới thơ
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Biểu tượng
  - Tri thức ngữ văn: Phong cách cổ điển và phong cách lãng mạn
  - Thực hành tiếng Việt: Tác dụng của một số biện pháp tu từ trong thơ
  - Viết: Viết bài văn nghị luận so sánh, đánh giá hai tác phẩm thơ
  - Nói và nghe: Trình bày kết quả so sánh, đánh giá hai tác phẩm thơ
- Ghi chú: SGK không đánh số mục; thẻ I, II Tri thức ngữ văn tr. 40–41 (sách tách hai heading 'Phong cách cổ điển' và 'Phong cách lãng mạn', thẻ gộp làm một); thẻ III Thực hành tiếng Việt tr. 51; thẻ IV Viết tr. 52; thẻ V Nói và nghe tr. 58.

### VAN12_B03 — Bài 3: Lập luận trong văn bản nghị luận
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Lập luận trong văn bản nghị luận
  - Tri thức ngữ văn: Các thao tác được sử dụng trong văn bản nghị luận
  - Tri thức ngữ văn: Lỗi logic của câu và Lỗi câu mơ hồ
  - Viết: Viết bài văn nghị luận về một vấn đề liên quan đến tuổi trẻ (những hoài bão, ước mơ)
  - Nói và nghe: Thuyết trình về một vấn đề liên quan đến tuổi trẻ
- Ghi chú: SGK không đánh số mục; thẻ I–III Tri thức ngữ văn tr. 62–63 (sách tách hai heading 'Lỗi logic của câu' và 'Lỗi câu mơ hồ'; 'cách sửa' thuộc Thực hành tiếng Việt tr. 78); thẻ IV Viết tr. 80; thẻ V Nói và nghe tr. 86.

### VAN12_B04 — Bài 4: Yếu tố kì ảo trong truyện kể
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Yếu tố kì ảo trong truyện truyền kì
  - Tri thức ngữ văn: Đặc điểm ngôn ngữ trong truyện truyền kì
  - Thực hành tiếng Việt: Nghệ thuật sử dụng điển cố trong tác phẩm văn học
  - Viết: Viết bài văn nghị luận về việc vay mượn – cải biến – sáng tạo trong một tác phẩm văn học
  - Nói và nghe: Trình bày về việc vay mượn – cải biến – sáng tạo trong một tác phẩm văn học
- Ghi chú: SGK không đánh số mục; thẻ I, II Tri thức ngữ văn tr. 92–93; thẻ III Thực hành tiếng Việt tr. 114; thẻ IV Viết tr. 115; thẻ V Nói và nghe tr. 122 (tên thẻ cũ thiếu 'trong một tác phẩm văn học').

### VAN12_B05 — Bài 5: Tiếng cười của hài kịch
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Hài kịch
  - Tri thức ngữ văn: Nhân vật, tình huống, xung đột, hành động và kết cấu hài kịch
  - Tri thức ngữ văn: Thủ pháp trào phúng và ngôn từ trong hài kịch
  - Viết: Viết báo cáo nghiên cứu về một vấn đề tự nhiên, xã hội
  - Nói và nghe: Trình bày báo cáo kết quả nghiên cứu về một vấn đề tự nhiên hoặc xã hội
- Ghi chú: SGK không đánh số mục; thẻ I–III Tri thức ngữ văn tr. 130–131; thẻ IV Viết tr. 146; thẻ V Nói và nghe tr. 152.

### VAN12_B06 — Bài 6: Hồ Chí Minh – Văn hoá phải soi đường cho quốc dân đi
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Quan điểm sáng tác
  - Tri thức ngữ văn: Đánh giá một tác giả, tác phẩm văn học
  - Tri thức ngữ văn: Tính khẳng định, phủ định trong văn bản nghị luận
  - Viết: Viết báo cáo kết quả của bài tập dự án
  - Nói và nghe: Trình bày kết quả của bài tập dự án
- Ghi chú: SGK không đánh số mục; thẻ I–III Tri thức ngữ văn tr. 4–5. Tên thẻ III cũ ('Một số biện pháp làm tăng tính khẳng định, phủ định...') là tên Thực hành tiếng Việt tr. 27, heading Tri thức nguyên văn là 'Tính khẳng định, phủ định trong văn bản nghị luận'. Thẻ IV Viết tr. 28; thẻ V Nói và nghe tr. 34.

### VAN12_B07 — Bài 7: Sự thật trong tác phẩm kí
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Phóng sự và Hồi kí (tác phẩm kí và tính phi hư cấu)
  - Tri thức ngữ văn: Phóng sự và Hồi kí (lời chứng, phóng sự và hồi kí)
  - Tri thức ngữ văn: Ngôn ngữ trang trọng và ngôn ngữ thân mật
  - Viết: Viết bài văn nghị luận về một vấn đề liên quan đến tuổi trẻ (Cách ứng xử trong các mối quan hệ gia đình, xã hội)
  - Nói và nghe: Trình bày quan điểm về một vấn đề liên quan đến tuổi trẻ (Cách ứng xử trong các mối quan hệ gia đình, xã hội)
- Ghi chú: SGK không đánh số mục; Tri thức ngữ văn tr. 38–39 chỉ có heading 'Phóng sự', 'Hồi kí', 'Ngôn ngữ trang trọng và ngôn ngữ thân mật'; thẻ I, II là chủ đề tổng hợp, không có heading nguyên văn như tên thẻ — điểm chưa chắc ở thẻ I, II. Thẻ IV Viết tr. 52; thẻ V Nói và nghe tr. 57.

### VAN12_B08 — Bài 8: Dữ liệu trong văn bản thông tin
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Dữ liệu sơ cấp và dữ liệu thứ cấp
  - Tri thức ngữ văn: Đánh giá tính cập nhật, độ tin cậy của dữ liệu
  - Tri thức ngữ văn: Tôn trọng và bảo vệ quyền sở hữu trí tuệ
  - Viết: Viết thư trao đổi về công việc hoặc một vấn đề đáng quan tâm
  - Nói và nghe: Tranh biện về một vấn đề đời sống
- Ghi chú: SGK không đánh số mục; thẻ I–III Tri thức ngữ văn tr. 63–64 (thẻ II heading sách có thêm 'Đánh giá'; Thực hành tiếng Việt tr. 78 luyện tập tôn trọng quyền sở hữu trí tuệ); thẻ IV Viết tr. 80; thẻ V Nói và nghe tr. 85.

### VAN12_B09 — Bài 9: Văn học và cuộc đời
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Tri thức ngữ văn: Giá trị của tác phẩm văn học
  - Tri thức ngữ văn: Chủ đề, tư tưởng và cảm hứng của tác phẩm văn học
  - Tri thức ngữ văn: Giữ gìn và phát triển tiếng Việt
  - Viết: Viết bài phát biểu trong lễ phát động một phong trào hoặc một hoạt động xã hội
  - Nói và nghe: Thuyết trình về một vấn đề liên quan đến cơ hội và thách thức đối với đất nước
- Ghi chú: SGK không đánh số mục; thẻ I–III Tri thức ngữ văn tr. 91–92 (Thực hành tiếng Việt tr. 114 luyện tập giữ gìn tiếng Việt); thẻ IV Viết tr. 116; thẻ V Nói và nghe tr. 122.

### HOA10_B00 — Mở đầu
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 3.
  - I. Đối tượng nghiên cứu của hoá học
  - II. Vai trò của hoá học với đời sống và sản xuất
  - III. Phương pháp học tập và nghiên cứu hoá học (đoạn 1, 2)
  - III. Phương pháp học tập và nghiên cứu hoá học (đoạn 3)
  - III. Phương pháp học tập và nghiên cứu hoá học (đoạn 4, 5)
- Ghi chú: SGK phần Mở đầu chỉ có 3 mục lớn I–III; mục III gồm 5 đoạn đánh số 1–5 không có tiêu đề riêng (1–2: học tập, 3: quy trình nghiên cứu 7 bước, 4: phương pháp mô hình, 5: phương pháp thực nghiệm) nên 3 thẻ cuối cùng thuộc mục III.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 và Hình 2; Sơ đồ quy trình nghiên cứu

### HOA10_B01 — Thành phần của nguyên tử
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 4.
  - I. Các loại hạt cấu tạo nên nguyên tử
  - I. Các loại hạt cấu tạo nên nguyên tử
  - II. Kích thước và khối lượng của nguyên tử: 1. Kích thước
  - II. Kích thước và khối lượng của nguyên tử: 2. Khối lượng
  - III. Điện tích hạt nhân và số khối
- Ghi chú: SGK chỉ có 3 mục lớn I–III; hạt nhân/vỏ nguyên tử và Bảng 1.1 nằm trong mục I (không có mục con riêng).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1.1 và Hình 1.2; Hình 1.3

### HOA10_B02 — Nguyên tố hoá học
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 3.
  - I. Nguyên tố hoá học
  - II. Kí hiệu nguyên tử
  - III. Đồng vị
  - IV. Nguyên tử khối: 1. Nguyên tử khối
  - IV. Nguyên tử khối: 2. Nguyên tử khối trung bình
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2.1 và Hình 2.2; Hình 2.3 và Hình 2.4

### HOA10_B03 — Cấu trúc lớp vỏ electron nguyên tử
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 4.
  - I. Chuyển động của electron trong nguyên tử
  - II. Lớp và phân lớp electron
  - III. Cấu hình electron của nguyên tử
  - III. Cấu hình electron của nguyên tử: 1. Viết cấu hình electron của nguyên tử
  - III. Cấu hình electron của nguyên tử: 3. Đặc điểm của lớp electron ngoài cùng
- Ghi chú: Mục I gồm 1. Hình dạng orbital nguyên tử và 2. Ô orbital; mục II gồm 1. Lớp electron, 2. Phân lớp electron, 3. Số lượng orbital trong một phân lớp, trong một lớp; mục III gồm 1. Viết cấu hình electron của nguyên tử, 2. Biểu diễn cấu hình electron theo ô orbital, 3. Đặc điểm của lớp electron ngoài cùng. Thẻ 3 (Pauli và Hund): nguyên lí Pauli nêu ở I.2 và áp dụng ở III.2, quy tắc Hund nêu ở phần đầu mục III và III.2 — thẻ xếp theo vị trí thứ tự vào mục III.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 3.1 và Hình 3.2; Hình 3.3 và Hình 3.4

### HOA10_B05 — Cấu tạo của bảng tuần hoàn các nguyên tố hoá học
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. Lịch sử phát minh bảng tuần hoàn các nguyên tố hoá học
  - II. Nguyên tắc sắp xếp các nguyên tố trong bảng tuần hoàn
  - III. Cấu tạo của bảng tuần hoàn các nguyên tố hoá học: 1. Ô nguyên tố và 2. Chu kì
  - III. Cấu tạo của bảng tuần hoàn các nguyên tố hoá học: 3. Nhóm nguyên tố
  - III. Cấu tạo của bảng tuần hoàn các nguyên tố hoá học: 4. Phân loại nguyên tố
- Ghi chú: Mục con 4 gồm a) Theo cấu hình electron, b) Theo tính chất hoá học.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 5.1; Hình 5.2

### HOA10_B06 — Xu hướng biến đổi một số tính chất của nguyên tử các nguyên tố trong một chu kì và trong một nhóm
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 2.
  - I. Cấu hình electron nguyên tử của các nguyên tố nhóm A
  - II. Bán kính nguyên tử
  - III. Độ âm điện
  - IV. Tính kim loại và tính phi kim: 1. Khái niệm
  - IV. Tính kim loại và tính phi kim: 2. Sự biến đổi tính kim loại, tính phi kim
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 6.2; Hình 6.4

### HOA10_B07 — Xu hướng biến đổi thành phần và một số tính chất của hợp chất trong một chu kì
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 4.
  - I. Thành phần của các oxide và hydroxide
  - II. Tính chất của oxide và hydroxide: 1. Phản ứng của oxide với nước
  - II. Tính chất của oxide và hydroxide: 2. Phản ứng của muối với dung dịch acid
  - II. Tính chất của oxide và hydroxide
  - II. Tính chất của oxide và hydroxide
- Ghi chú: SGK chỉ có 2 mục lớn I–II; tính acid–base chu kì 3 (Bảng 7.2) và kết luận xu hướng biến đổi nằm ở phần cuối mục II, sau mục con 2, không có heading riêng.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 7.1; Bảng 7.2

### HOA10_B08 — Định luật tuần hoàn. Ý nghĩa của bảng tuần hoàn các nguyên tố hoá học
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 3.
  - I. Định luật tuần hoàn
  - II. Ý nghĩa của bảng tuần hoàn
  - II. Ý nghĩa của bảng tuần hoàn
  - II. Ý nghĩa của bảng tuần hoàn
  - I. Định luật tuần hoàn
- Ghi chú: SGK chỉ có 2 mục lớn I–II, không có mục con. Ví dụ sulfur/phosphorus và so sánh nguyên tố xung quanh nằm trong mục II; Mendeleev dự đoán nguyên tố chưa biết nằm trong khung 'Em có biết' của mục I.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ cấu hình electron và vị trí nguyên tố; Ví dụ sulfur phosphorus sách giáo khoa

### HOA10_B10 — Quy tắc octet
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 4.
  - I. Khái niệm liên kết hoá học
  - II. Quy tắc octet
  - II. Quy tắc octet
  - II. Quy tắc octet
  - II. Quy tắc octet
- Ghi chú: SGK chỉ có 2 mục lớn I–II, không có mục con; góp chung electron (Cl2, H2O), nhường–nhận electron (NaF) và ngoại lệ (khung 'Em có biết', ví dụ PCl5) đều trong mục II.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 10.1 Biểu diễn electron hoá trị; Sơ đồ góp chung electron Cl2 và H2O

### HOA10_B11 — Liên kết ion
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 4.
  - I. Sự tạo thành ion
  - II. Sự tạo thành liên kết ion
  - II. Sự tạo thành liên kết ion
  - III. Tinh thể ion: 1. Cấu trúc của tinh thể ion
  - III. Tinh thể ion: 2. Độ bền và tính chất của hợp chất ion
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 11.1 Tinh thể sodium chloride; Hình 11.2 và 11.3 Tính dẫn điện

### HOA10_B12 — Liên kết cộng hoá trị
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. Sự tạo thành liên kết cộng hoá trị: 1. Sự tạo thành phân tử có liên kết đơn
  - I. Sự tạo thành liên kết cộng hoá trị: 2. Sự tạo thành phân tử có liên kết đôi và 3. Sự tạo thành phân tử có liên kết ba
  - II. Độ âm điện và liên kết hoá học
  - III. Mô tả liên kết cộng hoá trị bằng sự xen phủ các orbital nguyên tử: 1. Sự xen phủ các orbital nguyên tử tạo liên kết σ (sigma) và 2. Sự xen phủ các orbital nguyên tử tạo liên kết π (pi)
  - IV. Năng lượng liên kết cộng hoá trị
- Ghi chú: Liên kết cho–nhận giới thiệu ở phần đầu mục I và ví dụ NH4+ trong mục con 1.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 12.1 và 12.2 Phân tử chlorine; Bảng 12.1 Hiệu độ âm điện

### HOA10_B13 — Liên kết hydrogen và tương tác van der Waals
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. Mở đầu
  - II. Liên kết hydrogen: 1. Bản chất của liên kết hydrogen
  - II. Liên kết hydrogen: 1. Bản chất của liên kết hydrogen
  - II. Liên kết hydrogen: 2. Vai trò và ảnh hưởng của liên kết hydrogen tới tính chất vật lí của nước
  - III. Tương tác van der Waals: 1. Khái niệm tương tác van der Waals và 2. Ảnh hưởng của tương tác van der Waals đến nhiệt độ nóng chảy, nhiệt độ sôi của các chất
- Ghi chú: Điều kiện tạo liên kết hydrogen nằm ở cuối mục con II.1, không có heading riêng.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 13.1 Hai phân tử ammonia; Bảng 13.2 Nhiệt độ dãy halogen

### HOA10_B15 — Phản ứng oxi hoá – khử
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. Số oxi hoá: 1. Khái niệm
  - I. Số oxi hoá: 2. Quy tắc xác định số oxi hoá
  - II. Chất oxi hoá, chất khử, phản ứng oxi hoá – khử
  - III. Lập phương trình hoá học của phản ứng oxi hoá – khử
  - IV. Phản ứng oxi hoá – khử trong thực tiễn
- Ghi chú: Mục II gồm 1. Chất oxi hoá, chất khử và 2. Phản ứng oxi hoá – khử; mục IV gồm 1. Sự cháy, 2. Sự han gỉ kim loại, 3. Sản xuất hoá chất, 4. Chuyển hoá các chất trong tự nhiên, 5. Xác định nồng độ một chất bằng phản ứng oxi hoá – khử.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 15.1 Số oxi hoá thường gặp; Hình 15.1 Đèn xì oxygen acetylene

### HOA10_B17 — Biến thiên enthalpy trong các phản ứng hoá học
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 4.
  - I. Phản ứng toả nhiệt, phản ứng thu nhiệt
  - II. Biến thiên enthalpy của phản ứng: 1. Biến thiên enthalpy và 2. Biến thiên enthalpy chuẩn
  - II. Biến thiên enthalpy của phản ứng: 3. Ý nghĩa của biến thiên enthalpy
  - III. Tính biến thiên enthalpy của phản ứng theo nhiệt tạo thành
  - IV. Tính biến thiên enthalpy của phản ứng theo năng lượng liên kết
- Ghi chú: Mục III gồm 1. Khái niệm nhiệt tạo thành và 2. Tính biến thiên enthalpy của phản ứng theo nhiệt tạo thành.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 17.1 Theo dõi nhiệt độ phản ứng trung hoà; Bảng 17.1 Nhiệt tạo thành chuẩn thường gặp

### HOA10_B19 — Tốc độ phản ứng
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. Tốc độ phản ứng hoá học: 1. Khái niệm tốc độ phản ứng hoá học
  - I. Tốc độ phản ứng hoá học: 2. Tốc độ trung bình của phản ứng
  - II. Các yếu tố ảnh hưởng đến tốc độ phản ứng: 1. Ảnh hưởng của nồng độ đến tốc độ phản ứng và 2. Ảnh hưởng của áp suất đến tốc độ phản ứng
  - II. Các yếu tố ảnh hưởng đến tốc độ phản ứng: 3. Ảnh hưởng của nhiệt độ đến tốc độ phản ứng và 4. Ảnh hưởng của diện tích bề mặt đến tốc độ phản ứng
  - II. Các yếu tố ảnh hưởng đến tốc độ phản ứng: 5. Ảnh hưởng của chất xúc tác đến tốc độ phản ứng
- Ghi chú: SGK còn mục III. Một số ứng dụng của việc thay đổi tốc độ phản ứng, không có thẻ riêng.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 19.1 Phân huỷ H2O2 theo thời gian; Hình 19.5 Năng lượng hoạt hoá có xúc tác

### HOA10_B21 — Nhóm Halogen
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. Trạng thái tự nhiên
  - II. Cấu tạo nguyên tử, phân tử
  - III. Tính chất vật lí
  - IV. Tính chất hoá học
  - V. Điều chế chlorine
- Ghi chú: Mục IV gồm 1. Tác dụng với kim loại, 2. Tác dụng với hydrogen, 3. Tác dụng với nước, 4. Tác dụng với dung dịch kiềm, 5. Tác dụng với dung dịch halide.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 21.2 Tính chất vật lí halogen; Bảng 21.3 Halogen tác dụng hydrogen

### HOA10_B22 — Hydrogen Halide. Muối Halide
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. Hydrogen halide: 1. Cấu tạo phân tử và 2. Tính chất vật lí
  - II. Hydrohalic acid: 1. Tính chất hoá học
  - II. Hydrohalic acid: 2. Ứng dụng
  - III. Muối halide: 1. Tính tan và 2. Tính chất hoá học
  - III. Muối halide: 2. Tính chất hoá học và 3. Muối ăn
- Ghi chú: Mục con II.1 gồm a) Tính acid, b) Tính khử; II.2 gồm a) Hydrogen fluoride, b) Hydrogen chloride; III.2 gồm a) Phản ứng trao đổi (nhận biết ion halide), b) Tính khử của ion halide; III.3 gồm a) Vai trò của muối ăn, b) Tinh chế muối ăn. Thẻ 4 lấy III.1 + III.2a, thẻ 5 lấy III.2b + III.3.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 22.1 Một số đặc điểm hydrogen halide; Bảng 22.2 Nhiệt độ sôi hydrogen halide

### HOA11_B01 — Khái Niệm Về Cân Bằng Hoá Học
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. PHẢN ỨNG MỘT CHIỀU VÀ PHẢN ỨNG THUẬN NGHỊCH
  - II. CÂN BẰNG HOÁ HỌC: 1. Trạng thái cân bằng
  - II. CÂN BẰNG HOÁ HỌC: 2. Hằng số cân bằng
  - III. CÁC YẾU TỐ ẢNH HƯỞNG ĐẾN SỰ CHUYỂN DỊCH CÂN BẰNG HOÁ HỌC: 1. Ảnh hưởng của nhiệt độ; III. CÁC YẾU TỐ ẢNH HƯỞNG ĐẾN SỰ CHUYỂN DỊCH CÂN BẰNG HOÁ HỌC: 2. Ảnh hưởng của nồng độ; Ảnh hưởng của áp suất tới chuyển dịch cân bằng
  - III. CÁC YẾU TỐ ẢNH HƯỞNG ĐẾN SỰ CHUYỂN DỊCH CÂN BẰNG HOÁ HỌC: 3. Nguyên lí chuyển dịch cân bằng Le Chatelier
- Ghi chú: SGK chỉ có I–III. Ảnh hưởng của áp suất là hộp EM CÓ BIẾT, SGK không đánh số, nằm trong III giữa mục 2 và 3. Thẻ 5 (tổng hợp ammonia) là ví dụ ứng dụng trong III.3.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 1.1 Số mol các chất theo thời gian; Bảng 1.2 Nồng độ ban đầu và cân bằng

### HOA11_B02 — Cân Bằng Trong Dung Dịch Nước
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. SỰ ĐIỆN LI
  - II. THUYẾT ACID-BASE CỦA BRONSTED – LOWRY
  - III. KHÁI NIỆM pH VÀ Ý NGHĨA CỦA pH TRONG THỰC TIỄN
  - IV. SỰ THUỶ PHÂN CỦA CÁC ION
  - V. CHUẨN ĐỘ ACID-BASE
- Ghi chú: Khớp I–V như cũ.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2.1 Giá trị pH của một số dung dịch; Bảng 2.1 Màu giấy quỳ phenolphthalein giấy pH

### HOA11_B04 — Nitrogen Đơn Chất Trơ Và Hoạt Động Ở Nhiệt Độ Cao
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. TRẠNG THÁI TỰ NHIÊN
  - II. CẤU TẠO NGUYÊN TỬ, PHÂN TỬ
  - III. TÍNH CHẤT VẬT LÍ
  - IV. TÍNH CHẤT HOÁ HỌC
  - V. ỨNG DỤNG
- Ghi chú: Khớp I–V như cũ.
- Hình/bảng thiếu trong kho sgk-lib (2): Trục số oxi hoá của nitrogen trang 30; Sơ đồ ứng dụng của nitrogen trang 32

### HOA11_B05 — Ammonia Base Yếu Tính Khử Và Muối Ammonium
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. AMMONIA: 1. Cấu tạo phân tử
  - I. AMMONIA: 2. Tính chất vật lí
  - I. AMMONIA: 3. Tính chất hoá học
  - I. AMMONIA: 4. Ứng dụng; I. AMMONIA: 5. Sản xuất
  - II. MUỐI AMMONIUM
- Ghi chú: SGK chỉ có I. AMMONIA (1–5) và II. MUỐI AMMONIUM.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 5.2 Liên kết hydrogen giữa các phân tử ammonia trang 34; Sơ đồ ứng dụng của muối ammonium trang 37

### HOA11_B06 — Oxide Nitrogen Mưa Acid Nitric Acid Phú Dưỡng
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. CÁC OXIDE CỦA NITROGEN: 1. Công thức, tên gọi; I. CÁC OXIDE CỦA NITROGEN: 2. Nguồn gốc phát sinh NOx trong không khí
  - I. CÁC OXIDE CỦA NITROGEN: 3. Mưa acid
  - II. NITRIC ACID: 1. Cấu tạo
  - II. NITRIC ACID: 3. Tính chất hoá học
  - III. HIỆN TƯỢNG PHÚ DƯỠNG
- Ghi chú: SGK chỉ có I–III; thẻ 4 không gồm II.2 Tính chất vật lí (tiêu đề thẻ chỉ tính acid/oxi hoá).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 6.1 Công thức Lewis và cấu tạo nitric acid trang 39; Hình 6.2 Ao hồ phú dưỡng do ô nhiễm trang 41

### HOA11_B07 — Sulfur Vòng Tám Nguyên Tử Sulfur Dioxide Ô Nhiễm
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. SULFUR: 1. Trạng thái tự nhiên
  - I. SULFUR: 2. Cấu tạo nguyên tử, phân tử; I. SULFUR: 3. Tính chất vật lí
  - I. SULFUR: 4. Tính chất hoá học; I. SULFUR: 5. Ứng dụng
  - II. SULFUR DIOXIDE: 1. Tính chất vật lí; II. SULFUR DIOXIDE: 2. Tính chất hoá học
  - II. SULFUR DIOXIDE: 3. Ứng dụng; II. SULFUR DIOXIDE: 4. Sulfur dioxide và ô nhiễm môi trường
- Ghi chú: SGK chỉ có I. SULFUR (1–5) và II. SULFUR DIOXIDE (1–4).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 7.3 Phân tử sulfur S8 trang 43; Bảng 7.1 Hàm lượng cho phép sulfur dioxide trang 47

### HOA11_B08 — Sulfuric Acid Loãng Đặc Muối Sulfate Nhận Biết
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. SULFURIC ACID: 1. Cấu tạo phân tử
  - I. SULFURIC ACID: 2. Tính chất vật lí
  - I. SULFURIC ACID: 3. Quy tắc an toàn
  - I. SULFURIC ACID: 4. Tính chất hoá học
  - I. SULFURIC ACID: 5. Ứng dụng; I. SULFURIC ACID: 6. Sản xuất; II. MUỐI SULFATE
- Ghi chú: SGK chỉ có I. SULFURIC ACID (1–6) và II. MUỐI SULFATE (1. Ứng dụng, 2. Nhận biết).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 8.2 Cách pha loãng sulfuric acid đặc trang 49; Hình 8.4 Phản ứng sodium sulfate barium chloride trang 53

### HOA11_B10 — Hợp Chất Hữu Cơ Hoá Học Hữu Cơ Nhóm Chức Phổ Hồng Ngoại
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. HỢP CHẤT HỮU CƠ VÀ HOÁ HỌC HỮU CƠ: 1. Khái niệm
  - I. HỢP CHẤT HỮU CƠ VÀ HOÁ HỌC HỮU CƠ: 2. Đặc điểm chung của các hợp chất hữu cơ
  - II. PHÂN LOẠI HỢP CHẤT HỮU CƠ
  - III. NHÓM CHỨC TRONG PHÂN TỬ HỢP CHẤT HỮU CƠ: 1. Khái niệm; III. NHÓM CHỨC TRONG PHÂN TỬ HỢP CHẤT HỮU CƠ: 2. Một số loại nhóm chức cơ bản
  - III. NHÓM CHỨC TRONG PHÂN TỬ HỢP CHẤT HỮU CƠ: 3. Phổ hồng ngoại và nhóm chức
- Ghi chú: SGK chỉ có I–III.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 10.1 Một số hợp chất hữu cơ trong tự nhiên trang 57; Hình 10.2 Phổ hồng ngoại của ethanol trang 60

### HOA11_B11 — Phương Pháp Tách Biệt Tinh Chế Chưng Cất Chiết Kết Tinh Sắc Kí Cột
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. PHƯƠNG PHÁP CHƯNG CẤT
  - I. PHƯƠNG PHÁP CHƯNG CẤT: Chưng cất phân đoạn; Chưng cất lôi cuốn hơi nước
  - II. PHƯƠNG PHÁP CHIẾT
  - III. PHƯƠNG PHÁP KẾT TINH
  - IV. SẮC KÍ CỘT
- Ghi chú: Thẻ 2 là hộp EM CÓ BIẾT trong I, SGK không đánh số (hai đề mục con không số: Chưng cất phân đoạn, Chưng cất lôi cuốn hơi nước). SGK chỉ có I–IV.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 11.2 Thiết bị chưng cất thường trang 64; Hình 11.7 Các bước kết tinh trang 67

### HOA11_B12 — Công Thức Phân Tử Hợp Chất Hữu Cơ Phổ Khối Lượng Phân Tích Nguyên Tố
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. CÔNG THỨC PHÂN TỬ: 1. Khái niệm
  - I. CÔNG THỨC PHÂN TỬ: 2. Cách biểu diễn công thức phân tử hợp chất hữu cơ
  - II. LẬP CÔNG THỨC PHÂN TỬ HỢP CHẤT HỮU CƠ: 1. Xác định phân tử khối bằng phương pháp phổ khối lượng
  - II. LẬP CÔNG THỨC PHÂN TỬ HỢP CHẤT HỮU CƠ: 2. Lập công thức phân tử hợp chất hữu cơ
  - II. LẬP CÔNG THỨC PHÂN TỬ HỢP CHẤT HỮU CƠ: 2. Lập công thức phân tử hợp chất hữu cơ
- Ghi chú: SGK chỉ có I–II; thẻ 4 và 5 cùng nằm trong II.2 (lập công thức đơn giản nhất rồi suy ra công thức phân tử, không tách mục riêng).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 12.1 Phổ khối lượng của ethanol trang 71; Hình 12.4 Phổ khối lượng của camphor trang 73

### HOA11_B13 — Cấu Tạo Hoá Học Hợp Chất Hữu Cơ Đồng Phân Đồng Đẳng
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. THUYẾT CẤU TẠO HOÁ HỌC
  - I. THUYẾT CẤU TẠO HOÁ HỌC
  - I. THUYẾT CẤU TẠO HOÁ HỌC
  - II. CÔNG THỨC CẤU TẠO
  - III. ĐỒNG PHÂN; IV. ĐỒNG ĐẲNG
- Ghi chú: Thẻ 1/2/3 lần lượt là luận điểm 1/2/3 của thuyết cấu tạo hoá học trong I — SGK đánh số luận điểm nhưng không đặt tên mục con, nên chỉ ghi mục lớn I. SGK có I–IV.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng ethanol và dimethyl ether trang 74; Hình 13.1 Ba hợp chất C10H16 trang 77

### HOA11_B15 — Alkane Hydrocarbon No Mạch Hở Phản Ứng Thế Cracking Reforming
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM, DANH PHÁP
  - II. ĐẶC ĐIỂM CẤU TẠO; III. TÍNH CHẤT VẬT LÍ
  - IV. TÍNH CHẤT HOÁ HỌC: 1. Phản ứng thế
  - IV. TÍNH CHẤT HOÁ HỌC: 2. Phản ứng cracking; IV. TÍNH CHẤT HOÁ HỌC: 3. Phản ứng reforming; IV. TÍNH CHẤT HOÁ HỌC: 4. Phản ứng oxi hoá
  - V. ỨNG DỤNG; VI. ĐIỀU CHẾ; VII. Ô NHIỄM KHÔNG KHÍ DO PHƯƠNG TIỆN GIAO THÔNG
- Ghi chú: SGK có I–VII.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 15.2 Tính chất vật lí của một số alkane trang 85; Hình 15.1 Mô hình phân tử methane và ethane trang 84

### HOA11_B16 — Hydrocarbon Không No Alkene Alkyne Cộng Markovnikov Trùng Hợp
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM, ĐỒNG PHÂN, DANH PHÁP
  - II. ĐẶC ĐIỂM CẤU TẠO CỦA ETHYLENE VÀ ACETYLENE; III. TÍNH CHẤT VẬT LÍ
  - IV. TÍNH CHẤT HOÁ HỌC CỦA ALKENE, ALKYNE: 1. Phản ứng cộng
  - IV. TÍNH CHẤT HOÁ HỌC CỦA ALKENE, ALKYNE: 2. Phản ứng trùng hợp của alkene; IV. TÍNH CHẤT HOÁ HỌC CỦA ALKENE, ALKYNE: 3. Phản ứng của alk-1-yne với AgNO3 trong NH3; IV. TÍNH CHẤT HOÁ HỌC CỦA ALKENE, ALKYNE: 4. Phản ứng oxi hoá
  - V. ĐIỀU CHẾ; VI. ỨNG DỤNG
- Ghi chú: SGK có I–VI.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 16.2 Tính chất vật lí của một số alkene alkyne trang 96; Hình 16.1 Công thức cấu tạo limonene beta-carotene trang 93

### HOA11_B17 — Arene Hydrocarbon Thơm Benzene Toluene Thế Cộng Oxi Hoá
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM VÀ DANH PHÁP
  - II. ĐẶC ĐIỂM CẤU TẠO CỦA BENZENE
  - III. TÍNH CHẤT VẬT LÍ VÀ TRẠNG THÁI TỰ NHIÊN
  - IV. TÍNH CHẤT HOÁ HỌC
  - V. ỨNG DỤNG; VI. ĐIỀU CHẾ
- Ghi chú: Thẻ 1–4 khớp I–IV; thẻ 5 gộp V+VI.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 17.1 Tính chất vật lí của một số arene trang 103; Hình 17.1 Công thức cấu tạo và mô hình phân tử benzene trang 103

### HOA11_B19 — Dẫn Xuất Halogen R X Danh Pháp Thế Tách Zaitsev CFC
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM, DANH PHÁP
  - II. ĐẶC ĐIỂM CẤU TẠO
  - III. TÍNH CHẤT VẬT LÍ
  - IV. TÍNH CHẤT HOÁ HỌC
  - V. ỨNG DỤNG
- Ghi chú: Khớp I–V như cũ.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng năng lượng liên kết C-X trang 114; Hình 19.2 R32 chất làm lạnh trang 117

### HOA11_B20 — Alcohol Nhóm Hydroxy Liên Kết Hydrogen Oxi Hoá Điều Chế
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM, DANH PHÁP
  - II. ĐẶC ĐIỂM CẤU TẠO; III. TÍNH CHẤT VẬT LÍ
  - IV. TÍNH CHẤT HOÁ HỌC: 1. Phản ứng thế nguyên tử H của nhóm –OH; IV. TÍNH CHẤT HOÁ HỌC: 2. Phản ứng tạo ether; IV. TÍNH CHẤT HOÁ HỌC: 3. Phản ứng tạo alkene
  - IV. TÍNH CHẤT HOÁ HỌC: 4. Phản ứng oxi hoá; IV. TÍNH CHẤT HOÁ HỌC: 5. Phản ứng riêng của polyalcohol với Cu(OH)2
  - V. ỨNG DỤNG; VI. ĐIỀU CHẾ
- Ghi chú: SGK có I–VI; thẻ 3/4 chia IV theo tiêu đề thẻ (thẻ 3 = IV.1–3, thẻ 4 = IV.4–5).
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 20.3 nhiệt độ sôi độ tan trang 123; Hình 20.3 xăng sinh học trang 126

### HOA11_B21 — Phenol Nhóm Hydroxy Vòng Benzene Tính Acid Yếu
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM
  - II. ĐẶC ĐIỂM CẤU TẠO CỦA PHENOL; III. TÍNH CHẤT VẬT LÍ
  - IV. TÍNH CHẤT HOÁ HỌC: 1. Phản ứng thế nguyên tử H của nhóm –OH (tính acid của phenol)
  - IV. TÍNH CHẤT HOÁ HỌC: 2. Phản ứng thế ở vòng thơm
  - V. ỨNG DỤNG; VI. ĐIỀU CHẾ
- Ghi chú: SGK có I–VI.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 21.2 phenol với kiềm trang 131; Sơ đồ ứng dụng phenol trang 132

### HOA11_B23 — Hợp Chất Carbonyl Aldehyde Ketone Tráng Bạc Iodoform
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM, DANH PHÁP
  - II. ĐẶC ĐIỂM CẤU TẠO; III. TÍNH CHẤT VẬT LÍ
  - IV. TÍNH CHẤT HOÁ HỌC: 1. Phản ứng khử; IV. TÍNH CHẤT HOÁ HỌC: 2. Phản ứng oxi hoá aldehyde
  - IV. TÍNH CHẤT HOÁ HỌC: 3. Phản ứng cộng; IV. TÍNH CHẤT HOÁ HỌC: 4. Phản ứng tạo iodoform
  - V. ỨNG DỤNG; VI. ĐIỀU CHẾ
- Ghi chú: SGK có I–VI.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 23.1 nhiệt độ sôi trang 139; Hình 23.6 iodoform trang 142

### HOA11_B24 — Carboxylic Acid Tính Acid Yếu Ester Hoá Lên Men Giấm
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM, DANH PHÁP
  - II. ĐẶC ĐIỂM CẤU TẠO; III. TÍNH CHẤT VẬT LÍ
  - IV. TÍNH CHẤT HOÁ HỌC: 1. Tính acid
  - IV. TÍNH CHẤT HOÁ HỌC: 2. Phản ứng ester hoá
  - V. ĐIỀU CHẾ; VI. ỨNG DỤNG
- Ghi chú: SGK có I–VI (V Điều chế trước VI Ứng dụng, ngược thứ tự trong tiêu đề thẻ 5).
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 24.2 nhiệt độ sôi tính tan trang 148; Hình 24.2 liên kết hydrogen dimer trang 147

### HOA12_B01 — Ester Lipid Chất Béo Thuỷ Phân Xà Phòng Hoá
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. ESTER: 1. Khái niệm; 2. Danh pháp
  - I. ESTER: 3. Tính chất vật lí; 4. Tính chất hoá học
  - I. ESTER: 5. Điều chế; 6. Ứng dụng
  - II. LIPID: 1. Khái niệm về lipid, chất béo, acid béo
  - II. LIPID: 2. Tính chất vật lí của chất béo; 3. Tính chất hoá học của chất béo; 4. Ứng dụng của chất béo và acid béo
- Ghi chú: SGK chỉ có 2 mục lớn I–II; 5 thẻ là các mục con 1–6 của I và 1–4 của II.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng nhiệt độ sôi trang 7; Hình 1.2 hàm lượng gốc acid béo trang 10

### HOA12_B02 — Xà Phòng Chất Giặt Rửa Đầu Ưa Nước Đuôi Kị Nước
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM, ĐẶC ĐIỂM CẤU TẠO CỦA XÀ PHÒNG VÀ CHẤT GIẶT RỬA
  - II. TÍNH CHẤT GIẶT RỬA
  - III. PHƯƠNG PHÁP SẢN XUẤT XÀ PHÒNG VÀ CHẤT GIẶT RỬA: 1. Phương pháp sản xuất xà phòng
  - III. PHƯƠNG PHÁP SẢN XUẤT XÀ PHÒNG VÀ CHẤT GIẶT RỬA: 2. Phương pháp sản xuất chất giặt rửa tổng hợp
  - IV. ỨNG DỤNG CỦA XÀ PHÒNG VÀ CHẤT GIẶT RỬA
- Ghi chú: SGK có 4 mục lớn I–IV; thẻ 3–4 là mục con 1–2 của III.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2.1 cấu tạo chung trang 14; Hình 2.3 tính chất giặt rửa trang 15

### HOA12_B04 — Glucose Fructose Carbohydrate Aldehyde Ketone Polyalcohol
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM VÀ PHÂN LOẠI CARBOHYDRATE: 1. Khái niệm; 2. Phân loại
  - II. GLUCOSE – FRUCTOSE: 1. Cấu tạo phân tử
  - II. GLUCOSE – FRUCTOSE: 2. Tính chất hoá học: a) Tính chất polyalcohol; b) Tính chất aldehyde
  - II. GLUCOSE – FRUCTOSE: 2. Tính chất hoá học: c) Tính chất của nhóm –OH hemiacetal; d) Phản ứng lên men của glucose
  - II. GLUCOSE – FRUCTOSE: 3. Trạng thái tự nhiên và ứng dụng
- Ghi chú: SGK chỉ có 2 mục lớn I–II.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ cấu tạo vòng glucose fructose trang 21; Sơ đồ ứng dụng glucose trang 24

### HOA12_B05 — Saccharose Maltose Disaccharide Glycoside Thuỷ Phân Polyalcohol
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. CẤU TẠO PHÂN TỬ (phần saccharose)
  - I. CẤU TẠO PHÂN TỬ (phần maltose)
  - II. TÍNH CHẤT HOÁ HỌC CỦA SACCHAROSE: 1. Tính chất của polyalcohol
  - II. TÍNH CHẤT HOÁ HỌC CỦA SACCHAROSE: 2. Phản ứng thuỷ phân
  - III. TRẠNG THÁI TỰ NHIÊN VÀ ỨNG DỤNG: 1. Saccharose; 2. Maltose
- Ghi chú: SGK có 3 mục lớn I–III; mục I không chia mục con đánh số cho saccharose/maltose (SGK không đánh số).
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ liên kết glycoside trang 25; Hình 5.1 mía và Hình 5.2 mạch nha

### HOA12_B06 — Tinh Bột Cellulose Amylose Amylopectin Polysaccharide Thuỷ Phân Iodine Schweizer
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. CẤU TẠO PHÂN TỬ: 1. Tinh bột
  - I. CẤU TẠO PHÂN TỬ: 2. Cellulose
  - II. TÍNH CHẤT HOÁ HỌC: 1. Tính chất của tinh bột
  - II. TÍNH CHẤT HOÁ HỌC: 2. Tính chất của cellulose
  - III. TRẠNG THÁI TỰ NHIÊN VÀ ỨNG DỤNG: 1. Tinh bột; 2. Cellulose
- Ghi chú: SGK có 3 mục lớn I–III.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 6.1 mô hình tinh bột và iodine; Hình 6.2 hạt gạo và Hình 6.3 quả bông

### HOA12_B08 — Amine Aniline Methylamine Alkylamine Arylamine Tính Base Nitrous Acid Bromine Diazonium
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM, PHÂN LOẠI, ĐỒNG PHÂN VÀ DANH PHÁP: 1. Khái niệm; 2. Phân loại; 3. Đồng phân; 4. Danh pháp
  - II. ĐẶC ĐIỂM CẤU TẠO
  - III. TÍNH CHẤT VẬT LÍ
  - IV. TÍNH CHẤT HOÁ HỌC: 1. Tính base và phản ứng tạo phức; 2. Phản ứng với nitrous acid; 3. Phản ứng của aniline với nước bromine
  - V. ỨNG DỤNG; VI. ĐIỀU CHẾ: 1. Alkyl hoá ammonia; 2. Khử hợp chất nitro
- Ghi chú: SGK có 6 mục lớn I–VI; thẻ 5 gộp V và VI.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 8.1 mô hình methylamine và aniline; Bảng 8.1 nhiệt độ nóng chảy và sôi amine

### HOA12_B09 — Amino Acid Và Peptide Glycine Alanine Valine Lysine Glutamic Acid Ion Lưỡng Cực Liên Kết Peptide Biuret
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. AMINO ACID: 1. Khái niệm và danh pháp
  - I. AMINO ACID: 2. Đặc điểm cấu tạo; 3. Tính chất vật lí
  - I. AMINO ACID: 4. Tính chất hoá học
  - II. PEPTIDE: 1. Khái niệm; 2. Cấu tạo
  - II. PEPTIDE: 3. Tính chất hoá học
- Ghi chú: SGK chỉ có 2 mục lớn I–II.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 9.1 cấu tạo năm amino acid; Hình 9.2 tripeptide Val-Gly-Ala

### HOA12_B10 — Protein Và Enzyme Insulin Polypeptide Keratin Collagen Albumin Biuret Nitric Acid Đông Tụ Xúc Tác Chọn Lọc
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. PROTEIN: 1. Khái niệm và đặc điểm cấu tạo
  - I. PROTEIN: 2. Tính chất vật lí
  - I. PROTEIN: 3. Tính chất hoá học
  - I. PROTEIN: 4. Vai trò của protein đối với sự sống
  - II. ENZYME: 1. Vai trò của enzyme trong phản ứng sinh hoá; 2. Ứng dụng của enzyme trong công nghệ sinh học
- Ghi chú: SGK chỉ có 2 mục lớn I–II.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 10.1 cấu tạo của insulin; Hình 10.2 lòng trắng trứng với nitric acid

### HOA12_B12 — Đại Cương Về Polymer Monomer Mắt Xích Nhiệt Dẻo Nhiệt Rắn Cắt Mạch Tăng Mạch Trùng Hợp Trùng Ngưng Lưu Hoá
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM, DANH PHÁP: 1. Khái niệm; 2. Danh pháp
  - II. TÍNH CHẤT VẬT LÍ
  - III. TÍNH CHẤT HOÁ HỌC: 1. Phản ứng cắt mạch polymer; 2. Phản ứng tăng mạch polymer; 3. Phản ứng giữ nguyên mạch polymer
  - IV. PHƯƠNG PHÁP TỔNG HỢP: 1. Phương pháp trùng hợp
  - IV. PHƯƠNG PHÁP TỔNG HỢP: 2. Phương pháp trùng ngưng
- Ghi chú: SGK có 4 mục lớn I–IV; thẻ 4–5 là mục con 1–2 của IV.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 12.1 kí hiệu sáu polymer nhiệt dẻo phổ biến; Hình 12.2 sơ đồ lưu hoá cao su

### HOA12_B13 — Vật Liệu Polymer Chất Dẻo Composite Tơ Cao Su Keo Dán PE PP PVC PS
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. CHẤT DẺO
  - II. VẬT LIỆU COMPOSITE
  - III. TƠ
  - IV. CAO SU
  - V. KEO DÁN TỔNG HỢP
- Ghi chú: Khớp nguyên số I–V của SGK.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 13.1 một số biện pháp giảm thiểu rác thải nhựa; Hình 13.2 sơ đồ phân loại tơ

### HOA12_B15 — Thế Điện Cực Và Nguồn Điện Hoá Học Pin Galvani Acquy Pin Nhiên Liệu Pin Mặt Trời
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. CẶP OXI HOÁ – KHỬ
  - II. THẾ ĐIỆN CỰC CHUẨN: 1. Điện cực; 2. Thế điện cực chuẩn
  - II. THẾ ĐIỆN CỰC CHUẨN: 3. Ý nghĩa của thế điện cực chuẩn
  - III. PIN ĐIỆN HOÁ: 1. Phản ứng oxi hoá – khử và dòng điện; 2. Pin Galvani
  - IV. MỘT SỐ LOẠI PIN KHÁC
- Ghi chú: SGK có 4 mục lớn I–IV.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 15.1 giá trị thế điện cực chuẩn của một số cặp oxi hoá – khử; Hình 15.8 sơ đồ pin Zn – Cu

### HOA12_B16 — Điện Phân Hiện Tượng Thứ Tự Điện Phân Sản Xuất Tinh Chế Kim Loại Mạ Điện
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. HIỆN TƯỢNG ĐIỆN PHÂN: 1. Khái niệm
  - I. HIỆN TƯỢNG ĐIỆN PHÂN: 2. Nguyên tắc (thứ tự) điện phân
  - II. ỨNG DỤNG CỦA PHƯƠNG PHÁP ĐIỆN PHÂN: 1. Sản xuất kim loại
  - II. ỨNG DỤNG CỦA PHƯƠNG PHÁP ĐIỆN PHÂN: 2. Tinh chế kim loại
  - II. ỨNG DỤNG CỦA PHƯƠNG PHÁP ĐIỆN PHÂN: 3. Mạ điện
- Ghi chú: SGK chỉ có 2 mục lớn I–II.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 16.2 sơ đồ thí nghiệm điện phân dung dịch CuSO4 với điện cực trơ; Hình 16.4 sơ đồ thùng điện phân Al2O3 nóng chảy

### HOA12_B18 — Cấu Tạo Và Liên Kết Trong Tinh Thể Kim Loại Nguyên Tử Kim Loại Mạng Tinh Thể Liên Kết Kim Loại
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. ĐẶC ĐIỂM CẤU TẠO CỦA NGUYÊN TỬ KIM LOẠI
  - II. TINH THỂ KIM LOẠI: 1. Tinh thể kim loại
  - II. TINH THỂ KIM LOẠI: Các kiểu mạng tinh thể phổ biến của kim loại (hộp Em có biết)
  - II. TINH THỂ KIM LOẠI: 2. Liên kết kim loại
  - II. TINH THỂ KIM LOẠI: 2. Liên kết kim loại
- Ghi chú: SGK chỉ có 2 mục lớn I–II; thẻ 3 nằm trong hộp Em có biết, SGK không đánh số mục con; thẻ 5 là nội dung so sánh trong mục II.2 (câu hỏi 2).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 18.1 liên kết kim loại; Bảng các kiểu mạng tinh thể phổ biến của kim loại

### HOA12_B19 — Tính Chất Vật Lí Và Tính Chất Hoá Học Của Kim Loại Tính Dẻo Dẫn Điện Dẫn Nhiệt Ánh Kim Tính Khử
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. TÍNH CHẤT VẬT LÍ: 1. Tính dẻo
  - I. TÍNH CHẤT VẬT LÍ: 2. Tính dẫn điện; 3. Tính dẫn nhiệt; 4. Tính ánh kim
  - I. TÍNH CHẤT VẬT LÍ: 5. Một số tính chất vật lí khác của kim loại
  - II. TÍNH CHẤT HOÁ HỌC: 1. Tác dụng với phi kim; 2. Tác dụng với nước
  - II. TÍNH CHẤT HOÁ HỌC: 3. Tác dụng với dung dịch acid; 4. Tác dụng với dung dịch muối
- Ghi chú: SGK chỉ có 2 mục lớn I–II.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 19.1 các lớp mạng tinh thể trước và sau biến dạng; Hình 19.2 hướng di chuyển của các electron tự do

### HOA12_B20 — Kim Loại Trong Tự Nhiên Và Phương Pháp Tách Kim Loại Quặng Điện Phân Nóng Chảy Nhiệt Luyện Thuỷ Luyện Tái Chế
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KIM LOẠI TRONG TỰ NHIÊN
  - II. CÁC PHƯƠNG PHÁP TÁCH KIM LOẠI: 1. Nguyên tắc; 2. Tách kim loại hoạt động hoá học mạnh – Điện phân nóng chảy
  - II. CÁC PHƯƠNG PHÁP TÁCH KIM LOẠI: 3. Tách kim loại hoạt động trung bình, yếu: a) Phương pháp nhiệt luyện
  - II. CÁC PHƯƠNG PHÁP TÁCH KIM LOẠI: 3. Tách kim loại hoạt động trung bình, yếu: b) Phương pháp điện phân dung dịch; c) Phương pháp thuỷ luyện
  - III. TÁI CHẾ KIM LOẠI
- Ghi chú: SGK có 3 mục lớn I–III.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 20.1 một số quặng kim loại trong tự nhiên; Hình 20.2 điện phân dung dịch đồng sulfate

### HOA12_B21 — Hợp Kim Gang Thép Duralumin Tính Chất So Với Kim Loại Thành Phần
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. KHÁI NIỆM VÀ ỨNG DỤNG CỦA HỢP KIM: 1. Khái niệm hợp kim
  - I. KHÁI NIỆM VÀ ỨNG DỤNG CỦA HỢP KIM: 2. Ứng dụng của hợp kim
  - II. TÍNH CHẤT CỦA HỢP KIM
  - III. MỘT SỐ HỢP KIM QUAN TRỌNG CỦA SẮT VÀ NHÔM: 1. Hợp kim của sắt: a) Gang; b) Thép
  - III. MỘT SỐ HỢP KIM QUAN TRỌNG CỦA SẮT VÀ NHÔM: 2. Hợp kim của nhôm
- Ghi chú: SGK có 3 mục lớn I–III.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 21.1 các cuộn thép chống gỉ; Khung Em đã học trang một trăm linh một

### HOA12_B22 — Sự Ăn Mòn Kim Loại Hoá Học Điện Hoá Và Cách Chống Ăn Mòn
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. ĂN MÒN KIM LOẠI: 1. Khái niệm
  - I. ĂN MÒN KIM LOẠI: 2. Các dạng ăn mòn kim loại trong tự nhiên: a) Ăn mòn hoá học
  - I. ĂN MÒN KIM LOẠI: 2. Các dạng ăn mòn kim loại trong tự nhiên: b) Ăn mòn điện hoá
  - II. CHỐNG ĂN MÒN KIM LOẠI: 1. Phương pháp điện hoá
  - II. CHỐNG ĂN MÒN KIM LOẠI: 2. Phương pháp phủ bề mặt
- Ghi chú: SGK chỉ có 2 mục lớn I–II.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 22.3 sự ăn mòn điện hoá sắt; Hình 22.4 bảo vệ thép bằng phương pháp điện hoá

### HOA12_B24 — Nguyên Tố Nhóm IA Kim Loại Kiềm Tính Khử Mạnh Và Hợp Chất
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. ĐƠN CHẤT NHÓM IA: 1. Đặc điểm chung; 2. Trạng thái tự nhiên
  - I. ĐƠN CHẤT NHÓM IA: 3. Tính chất vật lí
  - I. ĐƠN CHẤT NHÓM IA: 4. Tính chất hoá học; 5. Bảo quản
  - II. HỢP CHẤT CỦA KIM LOẠI NHÓM IA: 1. Đặc điểm chung; 2. Hợp chất quan trọng: a) Sodium chloride
  - II. HỢP CHẤT CỦA KIM LOẠI NHÓM IA: 2. Hợp chất quan trọng: b) Sodium hydrogencarbonate, sodium carbonate
- Ghi chú: SGK chỉ có 2 mục lớn I–II; thẻ 4 gộp II.1 (màu ngọn lửa) và II.2a (sodium chloride) theo thứ tự thẻ.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 24.3 màu ngọn lửa ion nhóm IA; Hình 24.4 điện phân dung dịch sodium chloride

### HOA12_B25 — Nguyên Tố Nhóm Hai A Kim Loại Kiềm Thổ Và Nước Cứng
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. ĐƠN CHẤT NHÓM IIA: 1. Đặc điểm chung; 3. Tính chất vật lí
  - I. ĐƠN CHẤT NHÓM IIA: 4. Tính chất hoá học
  - II. HỢP CHẤT CỦA KIM LOẠI NHÓM IIA: 1. Đặc điểm chung
  - II. HỢP CHẤT CỦA KIM LOẠI NHÓM IIA: 2. Một số hợp chất quan trọng: a) Muối carbonate và nitrate; b) Nhận biết từng ion riêng rẽ Ca2+, Ba2+, SO4 2–, CO3 2– trong dung dịch
  - II. HỢP CHẤT CỦA KIM LOẠI NHÓM IIA: 3. Ứng dụng; III. NƯỚC CỨNG: 1. Khái niệm, phân loại; 2. Tác hại của nước cứng; 3. Làm mềm nước cứng
- Ghi chú: SGK có 3 mục lớn I–III; thẻ 1 theo tên thẻ chỉ gồm I.1 và I.3 (I.2 Trạng thái tự nhiên, I.5 Ứng dụng không rõ có trong thẻ).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 25.2 màu ngọn lửa ion nhóm IIA; Hình 25.3 phân loại tính cứng của nước

### HOA12_B26 — Ôn Tập Chương Bảy Nguyên Tố Nhóm Một A Và Nhóm Hai A
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. HỆ THỐNG HOÁ KIẾN THỨC: ĐƠN CHẤT NHÓM IA
  - I. HỆ THỐNG HOÁ KIẾN THỨC: ĐƠN CHẤT NHÓM IIA
  - I. HỆ THỐNG HOÁ KIẾN THỨC: HỢP CHẤT CỦA KIM LOẠI NHÓM IA
  - I. HỆ THỐNG HOÁ KIẾN THỨC: HỢP CHẤT CỦA KIM LOẠI NHÓM IIA
  - I. HỆ THỐNG HOÁ KIẾN THỨC: HỢP CHẤT CỦA KIM LOẠI NHÓM IIA: Nước cứng
- Ghi chú: Bài ôn tập: SGK chỉ có I. HỆ THỐNG HOÁ KIẾN THỨC (bảng 4 ô, SGK không đánh số các ô) và II. LUYỆN TẬP.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng hệ thống hoá kiến thức trang 126; Câu 6 luyện tập phân biệt calcium chloride và barium chloride

### HOA12_B27 — Đại Cương Về Kim Loại Chuyển Tiếp Dãy Thứ Nhất
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. ĐƠN CHẤT KIM LOẠI CHUYỂN TIẾP DÃY THỨ NHẤT: 1. Đặc điểm cấu tạo nguyên tử
  - I. ĐƠN CHẤT KIM LOẠI CHUYỂN TIẾP DÃY THỨ NHẤT: 2. Tính chất vật lí và ứng dụng của kim loại chuyển tiếp
  - II. HỢP CHẤT CỦA KIM LOẠI CHUYỂN TIẾP DÃY THỨ NHẤT: 1. Số oxi hoá của nguyên tử kim loại chuyển tiếp dãy thứ nhất trong hợp chất
  - II. HỢP CHẤT CỦA KIM LOẠI CHUYỂN TIẾP DÃY THỨ NHẤT: 2. Màu sắc của các ion kim loại chuyển tiếp dãy thứ nhất; 4. Nhận biết một số ion kim loại chuyển tiếp
  - II. HỢP CHẤT CỦA KIM LOẠI CHUYỂN TIẾP DÃY THỨ NHẤT: 3. Chuẩn độ iron(II) sulfate bằng thuốc tím
- Ghi chú: SGK chỉ có 2 mục lớn I–II; thẻ 4 gộp II.2 và II.4, thẻ 5 là II.3 (thứ tự thẻ khác thứ tự mục con).
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 27.2 thông số vật lí trang 130; Hình 27.2 màu ion trang 132

### HOA12_B28 — Sơ Lược Về Phức Chất
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. MỘT SỐ KHÁI NIỆM CƠ BẢN VỀ PHỨC CHẤT
  - I. MỘT SỐ KHÁI NIỆM CƠ BẢN VỀ PHỨC CHẤT: Công thức phức chất (hộp Em có biết)
  - II. MỘT SỐ DẠNG HÌNH HỌC CỦA PHỨC CHẤT
  - III. LIÊN KẾT TRONG PHỨC CHẤT: 1. Liên kết giữa nguyên tử trung tâm và phối tử
  - III. LIÊN KẾT TRONG PHỨC CHẤT: 2. Sự hình thành phức chất aqua của một số ion kim loại chuyển tiếp
- Ghi chú: SGK có 3 mục lớn I–III; thẻ 2 nằm trong hộp Em có biết, SGK không đánh số mục con.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 28.1 dạng hình học trang 135; Hình 28.2 và 28.3 copper sulfate trang 136

### HOA12_B29 — Tính Chất Và Ứng Dụng Của Phức Chất
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. MỘT SỐ DẤU HIỆU CỦA PHẢN ỨNG TẠO PHỨC CHẤT VÀ PHẢN ỨNG THẾ PHỐI TỬ CỦA PHỨC CHẤT TRONG DUNG DỊCH: 1. Một số dấu hiệu của phản ứng tạo phức chất trong dung dịch
  - I. MỘT SỐ DẤU HIỆU CỦA PHẢN ỨNG TẠO PHỨC CHẤT VÀ PHẢN ỨNG THẾ PHỐI TỬ CỦA PHỨC CHẤT TRONG DUNG DỊCH: 2. Sự tạo thành phức chất của ion kim loại chuyển tiếp và phản ứng thế phối tử của phức chất trong dung dịch: a) Sự tạo thành phức chất của Cu2+ trong dung dịch
  - I. MỘT SỐ DẤU HIỆU CỦA PHẢN ỨNG TẠO PHỨC CHẤT VÀ PHẢN ỨNG THẾ PHỐI TỬ CỦA PHỨC CHẤT TRONG DUNG DỊCH: 2. Sự tạo thành phức chất của ion kim loại chuyển tiếp và phản ứng thế phối tử của phức chất trong dung dịch: b) Phản ứng thế phối tử của phức chất trong dung dịch
  - II. MỘT SỐ ỨNG DỤNG CỦA PHỨC CHẤT
  - II. MỘT SỐ ỨNG DỤNG CỦA PHỨC CHẤT: Vai trò của phức chất trong các hệ sinh học (hộp Em có biết)
- Ghi chú: SGK chỉ có 2 mục lớn I–II; thẻ 5 nằm trong hộp Em có biết, SGK không đánh số mục con.
- Hình/bảng thiếu trong kho sgk-lib (2): Bốn ống nghiệm phức chất copper trang 138; Bảng màu phức chất trang 139

### HOA12_B30 — Ôn tập chương 8
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - I. HỆ THỐNG HOÁ KIẾN THỨC: 1. Đại cương về kim loại chuyển tiếp dãy thứ nhất
  - I. HỆ THỐNG HOÁ KIẾN THỨC: 1. Đại cương về kim loại chuyển tiếp dãy thứ nhất
  - I. HỆ THỐNG HOÁ KIẾN THỨC: 2. Sơ lược về phức chất
  - I. HỆ THỐNG HOÁ KIẾN THỨC: 2. Sơ lược về phức chất
  - I. HỆ THỐNG HOÁ KIẾN THỨC: 2. Sơ lược về phức chất
- Ghi chú: Bài ôn tập: SGK chỉ có I. HỆ THỐNG HOÁ KIẾN THỨC (1–2) và II. LUYỆN TẬP; cả 5 thẻ đều thuộc I.1/I.2.
- Hình/bảng thiếu trong kho sgk-lib (2): Hệ thống hoá kiến thức trang 142; Bảy câu luyện tập trang 143

### LS10_B01 — Hiện thực lịch sử và lịch sử được con người nhận thức
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Lịch sử là gì?
  - 1. Lịch sử là gì?: phân biệt hiện thực lịch sử với lịch sử được con người nhận thức
  - 1. Lịch sử là gì?: khoảng cách giữa hiện thực lịch sử và lịch sử được con người nhận thức
  - 2. Sử học là gì?: a) Khái niệm Sử học, đối tượng nghiên cứu của Sử học
  - 2. Sử học là gì?: b) Chức năng, nhiệm vụ của Sử học
- Ghi chú: SGK chỉ có 2 mục lớn; 3 thẻ đầu cùng thuộc mục 1, 2 thẻ sau là mục con a) và b) của mục 2.
- Hình/bảng thiếu trong kho sgk-lib (2): Tư liệu 1 Hình 2 Hình 3 Hình 4 trang 7; Hình 8 trang 9

### LS10_B02 — Tri thức lịch sử và cuộc sống
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Sự cần thiết của việc học tập, khám phá lịch sử suốt đời
  - 1. Sự cần thiết của việc học tập, khám phá lịch sử suốt đời: tri thức lịch sử trong toàn cầu hoá và hội nhập
  - 2. Kết nối lịch sử với cuộc sống, cuộc sống với lịch sử
  - 3. Sưu tầm, thu thập, xử lí thông tin sử liệu trong khám phá, học tập lịch sử: sử liệu và công tác chuẩn bị sử liệu
  - 3. Sưu tầm, thu thập, xử lí thông tin sử liệu trong khám phá, học tập lịch sử: sưu tầm, thu thập và xử lí thông tin sử liệu
- Ghi chú: SGK có 3 mục lớn; thẻ 1–2 cùng mục 1, thẻ 4–5 cùng mục 3.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 Hình 2 trang 11; Hình 6 Hình 7 Hình 8 trang 14

### LS10_B03 — Vai trò của Sử học
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Sử học với công tác bảo tồn và phát huy giá trị di sản văn hoá, di sản thiên nhiên: a) Mối quan hệ giữa Sử học với công tác bảo tồn và phát huy giá trị di sản văn hoá, di sản thiên nhiên
  - 1. Sử học với công tác bảo tồn và phát huy giá trị di sản văn hoá, di sản thiên nhiên: b) Vai trò của công tác bảo tồn và phát huy giá trị di sản văn hoá, di sản thiên nhiên: di sản văn hoá vật thể
  - 1. Sử học với công tác bảo tồn và phát huy giá trị di sản văn hoá, di sản thiên nhiên: b) Vai trò của công tác bảo tồn và phát huy giá trị di sản văn hoá, di sản thiên nhiên: di sản văn hoá phi vật thể, di sản thiên nhiên và kinh tế địa phương
  - 2. Sử học với sự phát triển du lịch: a) Vai trò của lịch sử và văn hoá đối với sự phát triển du lịch
  - 2. Sử học với sự phát triển du lịch: b) Vai trò của du lịch đối với công tác bảo tồn di tích lịch sử, di sản văn hoá
- Ghi chú: SGK có 2 mục lớn, mỗi mục có a) b); thẻ 2–3 là hai phần trong cùng mục con 1b).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 Hình 2 Hình 3 trang 17; Hình 6 Hình 7 trang 19 20

### LS10_B04 — Khái niệm văn minh. Một số nền văn minh phương Đông thời cổ – trung đại
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Khái niệm văn minh
  - 2. Một số nền văn minh phương Đông thời cổ – trung đại: a) Những thành tựu tiêu biểu của văn minh Ai Cập cổ đại
  - 2. Một số nền văn minh phương Đông thời cổ – trung đại: b) Những thành tựu tiêu biểu của văn minh Ấn Độ thời cổ – trung đại: Tư tưởng, tôn giáo; Chữ viết; Văn học, nghệ thuật
  - 2. Một số nền văn minh phương Đông thời cổ – trung đại: b) Những thành tựu tiêu biểu của văn minh Ấn Độ thời cổ – trung đại: Văn học, nghệ thuật (kiến trúc, điêu khắc); Khoa học, kĩ thuật
  - 2. Một số nền văn minh phương Đông thời cổ – trung đại: c) Văn minh Trung Hoa thời cổ – trung đại
- Ghi chú: SGK có 2 mục lớn; thẻ 3–4 cùng mục con 2b), tách theo các ý nhỏ in đậm (Tư tưởng, tôn giáo / Chữ viết / Văn học, nghệ thuật / Khoa học, kĩ thuật).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 Hình 2 trang 23; Hình 10 Hình 11 trang 28

### LS10_B05 — Một số nền văn minh phương Tây thời cổ – trung đại
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Những thành tựu tiêu biểu của văn minh Hy Lạp – La Mã thời cổ đại: Chữ viết
  - 1. Những thành tựu tiêu biểu của văn minh Hy Lạp – La Mã thời cổ đại: Văn học, nghệ thuật
  - 1. Những thành tựu tiêu biểu của văn minh Hy Lạp – La Mã thời cổ đại: Khoa học, kĩ thuật; Tư tưởng, tôn giáo; Thể thao
  - 2. Những thành tựu tiêu biểu của văn minh thời Phục hưng: Văn học, nghệ thuật
  - 2. Những thành tựu tiêu biểu của văn minh thời Phục hưng: Khoa học, kĩ thuật; Tư tưởng
- Ghi chú: SGK có 2 mục lớn, không có mục con a) b), chỉ có các ý nhỏ in đậm; thẻ 1–3 thuộc mục 1, thẻ 4–5 thuộc mục 2.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2 Hình 3 trang 32; Hình 8 Hình 9 trang 36

### LS10_B06 — Các cuộc cách mạng công nghiệp thời cận đại
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Thành tựu cơ bản của Cách mạng công nghiệp lần thứ nhất: ngành dệt và máy hơi nước ở Anh
  - 1. Thành tựu cơ bản của Cách mạng công nghiệp lần thứ nhất: luyện kim, giao thông vận tải và lan sang châu Âu, Bắc Mỹ
  - 2. Thành tựu cơ bản của Cách mạng công nghiệp lần thứ hai: luyện kim (thép) và điện
  - 2. Thành tựu cơ bản của Cách mạng công nghiệp lần thứ hai: động cơ đốt trong, ô tô và máy bay
  - 3. Ý nghĩa của các cuộc cách mạng công nghiệp lần thứ nhất và lần thứ hai: a) Ý nghĩa đối với sự phát triển kinh tế; b) Ý nghĩa về xã hội, văn hoá
- Ghi chú: SGK có 3 mục lớn; thẻ 1–2 cùng mục 1, thẻ 3–4 cùng mục 2, thẻ 5 gộp cả a) và b) của mục 3.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2 trang 39; Hình 10 Hình 11 trang 42

### LS10_B07 — Các cuộc cách mạng công nghiệp thời hiện đại
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Thành tựu cơ bản của Cách mạng công nghiệp lần thứ ba: máy tính, internet và mạng kết nối internet không dây
  - 1. Thành tựu cơ bản của Cách mạng công nghiệp lần thứ ba: tự động hoá, công nghệ sinh học và chinh phục vũ trụ
  - 2. Những thành tựu cơ bản của Cách mạng công nghiệp lần thứ tư: trí tuệ nhân tạo (AI) và Internet vạn vật
  - 2. Những thành tựu cơ bản của Cách mạng công nghiệp lần thứ tư: công nghệ in 3D và công nghệ na-nô
  - 3. Ý nghĩa của các cuộc cách mạng công nghiệp lần thứ ba và thứ tư: a) Ý nghĩa đối với sự phát triển kinh tế; b) Ý nghĩa về xã hội, văn hoá
- Ghi chú: SGK có 3 mục lớn; thẻ 1–2 cùng mục 1, thẻ 3–4 cùng mục 2, thẻ 5 gộp cả a) và b) của mục 3. SGK viết 'internet', 'công nghệ in 3D'.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2 trang 46; Hình 8 Hình 9 Hình 10 trang 48

### LS10_B08 — Hành trình phát triển và thành tựu của văn minh Đông Nam Á thời cổ – trung đại
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Hành trình phát triển của văn minh Đông Nam Á thời cổ – trung đại
  - 2. Một số thành tựu tiêu biểu: a) Tín ngưỡng và tôn giáo: Tín ngưỡng
  - 2. Một số thành tựu tiêu biểu: a) Tín ngưỡng và tôn giáo: Tôn giáo
  - 2. Một số thành tựu tiêu biểu: b) Chữ viết và văn học
  - 2. Một số thành tựu tiêu biểu: c) Kiến trúc và điêu khắc
- Ghi chú: SGK có 2 mục lớn; thẻ 2–3 là hai ý nhỏ Tín ngưỡng / Tôn giáo trong cùng mục con 2a).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2 trang 52; Hình 8 Hình 9 trang 56

### LS10_B09 — Một số nền văn minh cổ trên đất nước Việt Nam
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Văn minh Văn Lang – Âu Lạc: a) Cơ sở hình thành
  - 1. Văn minh Văn Lang – Âu Lạc: b) Một số thành tựu tiêu biểu
  - 2. Văn minh Chăm-pa: a) Cơ sở hình thành; b) Một số thành tựu tiêu biểu
  - 3. Văn minh Phù Nam: a) Cơ sở hình thành; b) Một số thành tựu tiêu biểu
  - 1. Văn minh Văn Lang – Âu Lạc; 2. Văn minh Chăm-pa; 3. Văn minh Phù Nam
- Ghi chú: Thẻ 5 (so sánh ba nền văn minh cổ) không có đề mục riêng trong SGK — nội dung so sánh nằm ở phần Luyện tập và vận dụng cuối bài, nên ghi cả 3 mục lớn.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 3 trang 61; Hình 1 trang 59

### LS10_B10 — Văn minh Đại Việt
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Khái niệm và cơ sở hình thành: a) Khái niệm văn minh Đại Việt; b) Cơ sở hình thành
  - 2. Quá trình phát triển
  - 3. Những thành tựu tiêu biểu của văn minh Đại Việt: a) Chính trị; b) Kinh tế
  - 3. Những thành tựu tiêu biểu của văn minh Đại Việt: c) Tư tưởng và tôn giáo; d) Giáo dục và khoa cử; e) Chữ viết và văn học
  - 3. Những thành tựu tiêu biểu của văn minh Đại Việt: g) Nghệ thuật; h) Khoa học và kĩ thuật; 4. Ý nghĩa của văn minh Đại Việt trong lịch sử Việt Nam
- Ghi chú: SGK có 5 mục lớn; mục 3 đánh mục con a)–e) rồi g), h) (không có f) trong sách). Thẻ 5 gộp 3g) + 3h) + mục 4; mục 5 (giải pháp giữ gìn, phát huy) không có thẻ riêng.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 trang 73; Hình 3 trang 77

### LS10_B11 — Các dân tộc trên đất nước Việt Nam
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Thành phần dân tộc theo dân số: khái niệm dân tộc theo hai nghĩa
  - 1. Thành phần dân tộc theo dân số: dân tộc đa số và dân tộc thiểu số
  - 1. Thành phần dân tộc theo dân số: Tư liệu 2. Thống kê dân số các dân tộc ở Việt Nam (theo kết quả Tổng điều tra dân số và nhà ở năm 2019)
  - 2. Thành phần dân tộc theo ngữ hệ: ngữ hệ Nam Á và Thái – Ka-đai
  - 2. Thành phần dân tộc theo ngữ hệ: ngữ hệ Mông – Dao, Nam Đảo và Hán – Tạng
- Ghi chú: SGK chỉ có 2 mục lớn, không có mục con; thẻ 1–3 thuộc mục 1 (thẻ 3 là bảng Tư liệu 2), thẻ 4–5 thuộc mục 2 (sơ đồ Hình 2).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 trang 86; Hình 2 trang 88

### LS10_B12 — Khái quát về đời sống vật chất và tinh thần của cộng đồng các dân tộc Việt Nam
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Đời sống vật chất: a) Một số hoạt động kinh tế: Sản xuất nông nghiệp
  - 1. Đời sống vật chất: a) Một số hoạt động kinh tế: Thủ công nghiệp; Thương nghiệp
  - 1. Đời sống vật chất: b) Ăn, mặc, ở; c) Đi lại, vận chuyển
  - 2. Đời sống tinh thần: a) Tín ngưỡng, tôn giáo
  - 2. Đời sống tinh thần: b) Phong tục, tập quán, lễ hội
- Ghi chú: SGK có 2 mục lớn; thẻ 1–2 cùng mục con 1a) tách theo ý nhỏ, thẻ 3 gộp 1b) và 1c).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 3 trang 91; Hình 14 trang 98

### LS10_B13 — Khối đại đoàn kết dân tộc trong lịch sử Việt Nam
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Khối đại đoàn kết dân tộc trong lịch sử Việt Nam: a) Sự hình thành khối đại đoàn kết dân tộc
  - 1. Khối đại đoàn kết dân tộc trong lịch sử Việt Nam: b) Vai trò, tầm quan trọng của khối đại đoàn kết dân tộc trong lịch sử dựng nước và giữ nước
  - 1. Khối đại đoàn kết dân tộc trong lịch sử Việt Nam: c) Vai trò, tầm quan trọng của khối đại đoàn kết dân tộc trong sự nghiệp xây dựng và bảo vệ Tổ quốc hiện nay
  - 2. Chính sách dân tộc của Đảng và Nhà nước hiện nay: a) Quan điểm của Đảng và Nhà nước về chính sách dân tộc
  - 2. Chính sách dân tộc của Đảng và Nhà nước hiện nay: b) Nội dung cơ bản trong chính sách dân tộc của Đảng và Nhà nước
- Ghi chú: SGK có 2 mục lớn; thẻ 1–3 là a) b) c) của mục 1, thẻ 4–5 là a) b) của mục 2.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 trang 102; Hình 2 trang 104

### LS11_B01 — Một số vấn đề chung về cách mạng tư sản
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Tiền đề của các cuộc cách mạng tư sản: a) Kinh tế
  - 1. Tiền đề của các cuộc cách mạng tư sản: b) Chính trị + c) Xã hội
  - 1. Tiền đề của các cuộc cách mạng tư sản: d) Tư tưởng
  - 2. Mục tiêu, nhiệm vụ, giai cấp lãnh đạo, động lực của các cuộc cách mạng tư sản
  - 3. Kết quả và ý nghĩa của các cuộc cách mạng tư sản
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2 trang 8; Hình 3 trang 10

### LS11_B02 — Sự xác lập và phát triển của chủ nghĩa tư bản
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Sự xác lập chủ nghĩa tư bản ở châu Âu và Bắc Mỹ
  - 2. Sự phát triển của chủ nghĩa tư bản: a) Chủ nghĩa đế quốc và quá trình xâm lược thuộc địa
  - 2. Sự phát triển của chủ nghĩa tư bản: b) Sự mở rộng và phát triển của chủ nghĩa tư bản
  - 2. Sự phát triển của chủ nghĩa tư bản: c) Chủ nghĩa tư bản từ tự do cạnh tranh sang độc quyền
  - 3. Chủ nghĩa tư bản hiện đại
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2 trang 12; Hình 7 trang 16

### LS11_B03 — Thực hành Chủ đề 1: Cách mạng tư sản và sự phát triển của chủ nghĩa tư bản
- Thẻ giảng 5: có số mục 0, không số 5, đổi so với bản cũ 5.
  - Bài 1: 1. Tiền đề của các cuộc cách mạng tư sản
  - Bài 1: 2. Mục tiêu, nhiệm vụ, giai cấp lãnh đạo, động lực của các cuộc cách mạng tư sản
  - Bài 2: 1. Sự xác lập chủ nghĩa tư bản ở châu Âu và Bắc Mỹ + 2. Sự phát triển của chủ nghĩa tư bản: b) Sự mở rộng và phát triển của chủ nghĩa tư bản
  - Bài 2: 2. Sự phát triển của chủ nghĩa tư bản: a) Chủ nghĩa đế quốc và quá trình xâm lược thuộc địa + c) Chủ nghĩa tư bản từ tự do cạnh tranh sang độc quyền
  - Bài 2: 3. Chủ nghĩa tư bản hiện đại
- Ghi chú: SGK không có bài/phần Thực hành Chủ đề 1 riêng (Bài 2 kết thúc tr.18, Bài 3 bắt đầu tr.19); thẻ là bài tổng hợp, de_muc_sgk ghi mục SGK nguồn ở Bài 1 và Bài 2.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2 trang 12; Hình 7 trang 16

### LS11_B04 — Sự hình thành Liên bang Cộng hoà xã hội chủ nghĩa Xô viết
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Quá trình hình thành Liên bang Cộng hoà xã hội chủ nghĩa Xô viết: Cách mạng tháng Mười và Chính quyền Xô viết
  - 1. Quá trình hình thành Liên bang Cộng hoà xã hội chủ nghĩa Xô viết: đoàn kết chống thù trong, giặc ngoài và yêu cầu liên minh
  - 1. Quá trình hình thành Liên bang Cộng hoà xã hội chủ nghĩa Xô viết: thành lập Liên bang Cộng hoà xã hội chủ nghĩa Xô viết (30 – 12 – 1922)
  - 1. Quá trình hình thành Liên bang Cộng hoà xã hội chủ nghĩa Xô viết: Hiến pháp Liên Xô năm 1924
  - 2. Ý nghĩa của sự ra đời Liên bang Cộng hoà xã hội chủ nghĩa Xô viết
- Ghi chú: Mục 1 SGK (Bài 3) không chia a) b); 4 thẻ đầu là các phần trong mục 1, ghi theo dạng '1. Tên mục: tên phần'.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 trang 19; Hình 2 trang 20

### LS11_B05 — Sự phát triển của chủ nghĩa xã hội từ sau Chiến tranh thế giới thứ hai đến nay
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Sự phát triển của chủ nghĩa xã hội sau Chiến tranh thế giới thứ hai: a) Sự phát triển của chủ nghĩa xã hội ở Đông Âu
  - 1. Sự phát triển của chủ nghĩa xã hội sau Chiến tranh thế giới thứ hai: b) Sự mở rộng của chủ nghĩa xã hội ở châu Á và khu vực Mỹ La-tinh
  - 2. Nguyên nhân khủng hoảng, sụp đổ của chủ nghĩa xã hội ở Đông Âu và Liên Xô
  - 3. Chủ nghĩa xã hội từ năm 1991 đến nay: a) Khái quát về chủ nghĩa xã hội từ năm 1991 đến nay
  - 3. Chủ nghĩa xã hội từ năm 1991 đến nay: b) Thành tựu chính của công cuộc cải cách mở cửa ở Trung Quốc
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 trang 22; Hình 3 trang 24

### LS11_B06 — Thực hành Chủ đề 2: Chủ nghĩa xã hội từ năm 1917 đến nay
- Thẻ giảng 4: có số mục 0, không số 4, đổi so với bản cũ 4.
  - Bài 3: 1. Quá trình hình thành Liên bang Cộng hoà xã hội chủ nghĩa Xô viết
  - Bài 3: 1. Quá trình hình thành Liên bang Cộng hoà xã hội chủ nghĩa Xô viết: nguyên tắc thành lập Liên Xô + 2. Ý nghĩa của sự ra đời Liên bang Cộng hoà xã hội chủ nghĩa Xô viết
  - Bài 4: 1. Sự phát triển của chủ nghĩa xã hội sau Chiến tranh thế giới thứ hai + 2. Nguyên nhân khủng hoảng, sụp đổ của chủ nghĩa xã hội ở Đông Âu và Liên Xô
  - Bài 4: 3. Chủ nghĩa xã hội từ năm 1991 đến nay
- Ghi chú: SGK không có bài/phần Thực hành Chủ đề 2 riêng (Bài 4 kết thúc tr.28, Bài 5 bắt đầu tr.29); thẻ là bài tổng hợp, de_muc_sgk ghi mục SGK nguồn ở Bài 3 và Bài 4.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2 trang 20. Quốc huy đầu tiên của Liên Xô (1923); Hình 3 trang 24. Bức tường Béc-lin bị phá bỏ (tháng 11 năm 1989)

### LS11_B07 — Bài 5: Quá trình xâm lược và cai trị của chủ nghĩa thực dân ở Đông Nam Á
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Quá trình xâm lược và cai trị của thực dân phương Tây ở Đông Nam Á: a) Quá trình xâm lược — Đối với Đông Nam Á hải đảo
  - 1. Quá trình xâm lược và cai trị của thực dân phương Tây ở Đông Nam Á: a) Quá trình xâm lược — Đối với Đông Nam Á lục địa
  - 1. Quá trình xâm lược và cai trị của thực dân phương Tây ở Đông Nam Á: b) Chính sách cai trị
  - 2. Công cuộc cải cách ở Xiêm
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2 trang 30. Lược đồ các nước Đông Nam Á cuối thế kỉ XIX – đầu thế kỉ XX; Hình 10 trang 35. Sơ đồ một số biện pháp chính trong cải cách ở Xiêm

### LS11_B08 — Hành trình đi đến độc lập dân tộc ở Đông Nam Á
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Phong trào đấu tranh chống thực dân xâm lược ở Đông Nam Á: a) Đông Nam Á hải đảo
  - 1. Phong trào đấu tranh chống thực dân xâm lược ở Đông Nam Á: b) Đông Nam Á lục địa
  - 2. Các giai đoạn phát triển của cuộc đấu tranh giành độc lập dân tộc ở Đông Nam Á
  - 3. Thời kì tái thiết và phát triển sau khi giành được độc lập: a) Những ảnh hưởng của chế độ thực dân
  - 3. Thời kì tái thiết và phát triển sau khi giành được độc lập: b) Quá trình tái thiết và phát triển
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 trang 37; Hình 3 trang 39

### LS11_B09 — Khái quát về chiến tranh bảo vệ Tổ quốc trong lịch sử Việt Nam
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Vị trí địa chiến lược của Việt Nam và vai trò, ý nghĩa của chiến tranh bảo vệ Tổ quốc trong lịch sử Việt Nam: a) Vị trí địa chiến lược của Việt Nam
  - 1. Vị trí địa chiến lược của Việt Nam và vai trò, ý nghĩa của chiến tranh bảo vệ Tổ quốc trong lịch sử Việt Nam: b) Vai trò, ý nghĩa của chiến tranh bảo vệ Tổ quốc trong lịch sử Việt Nam
  - 2. Một số cuộc kháng chiến thắng lợi tiêu biểu: a) Khái quát về một số cuộc kháng chiến thắng lợi
  - 2. Một số cuộc kháng chiến thắng lợi tiêu biểu: b) Nguyên nhân thắng lợi
  - 3. Một số cuộc kháng chiến không thành công
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2 trang 44; Hình 3 trang 46

### LS11_B10 — Một số cuộc khởi nghĩa và chiến tranh giải phóng trong lịch sử Việt Nam (từ thế kỉ III trước Công nguyên đến cuối thế kỉ XIX)
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Một số cuộc khởi nghĩa tiêu biểu trong thời kì Bắc thuộc
  - 2. Khởi nghĩa Lam Sơn (1418 – 1427): a) Bối cảnh lịch sử + b) Diễn biến chính
  - 2. Khởi nghĩa Lam Sơn (1418 – 1427): c) Ý nghĩa lịch sử
  - 3. Phong trào Tây Sơn
  - 4. Những bài học lịch sử chính
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 3 trang 53; Hình 6 trang 57

### LS11_B11 — Cuộc cải cách của Hồ Quý Ly và Triều Hồ
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Bối cảnh lịch sử: a) Về kinh tế – xã hội
  - 1. Bối cảnh lịch sử: b) Về chính trị
  - 2. Nội dung cải cách: a) Về kinh tế, xã hội
  - 2. Nội dung cải cách: b) Về quân sự + c) Về văn hoá, giáo dục
  - 3. Kết quả và ý nghĩa
- Hình/bảng thiếu trong kho sgk-lib (2): Hình trang 60; Bảng trang 63

### LS11_B12 — Cuộc cải cách của Lê Thánh Tông (thế kỉ XV)
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Bối cảnh lịch sử
  - 2. Nội dung cải cách: a) Hành chính
  - 2. Nội dung cải cách: b) Pháp luật + c) Quân đội và quốc phòng
  - 2. Nội dung cải cách: d) Kinh tế + e) Văn hoá, giáo dục
  - 3. Kết quả và ý nghĩa
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1; Hình 2

### LS11_B13 — Cuộc cải cách của Minh Mạng (nửa đầu thế kỉ XIX)
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Bối cảnh lịch sử
  - 2. Nội dung cải cách: cải cách ở trung ương
  - 2. Nội dung cải cách: cải cách ở địa phương
  - 2. Nội dung cải cách: vùng dân tộc thiểu số và chế độ hồi tỵ
  - 3. Kết quả, ý nghĩa
- Ghi chú: Mục 2 SGK (Bài 11) không chia a) b); thẻ 2–4 là các phần trong mục 2, ghi theo dạng '2. Nội dung cải cách: tên phần'.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1; Hình 2

### LS11_B14 — Vị trí và tầm quan trọng của Biển Đông
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Vị trí của Biển Đông
  - 2. Tầm quan trọng chiến lược của Biển Đông: a) Tuyến đường giao thông biển huyết mạch
  - 2. Tầm quan trọng chiến lược của Biển Đông: b) Địa bàn chiến lược quan trọng ở khu vực châu Á – Thái Bình Dương
  - 2. Tầm quan trọng chiến lược của Biển Đông: c) Nguồn tài nguyên thiên nhiên biển
  - 3. Tầm quan trọng của các đảo và quần đảo trên Biển Đông
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2; Hình 5

### LS11_B15 — Việt Nam và Biển Đông
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Tầm quan trọng của Biển Đông đối với Việt Nam: a) Về quốc phòng, an ninh
  - 1. Tầm quan trọng của Biển Đông đối với Việt Nam: b) Về phát triển các ngành kinh tế trọng điểm
  - 2. Lịch sử bảo vệ chủ quyền, các quyền và lợi ích hợp pháp của Việt Nam đối với quần đảo Hoàng Sa và quần đảo Trường Sa: a) Quá trình Việt Nam xác lập chủ quyền và quản lí đối với quần đảo Hoàng Sa và quần đảo Trường Sa — Trước năm 1884
  - 2. Lịch sử bảo vệ chủ quyền, các quyền và lợi ích hợp pháp của Việt Nam đối với quần đảo Hoàng Sa và quần đảo Trường Sa: a) Quá trình Việt Nam xác lập chủ quyền và quản lí đối với quần đảo Hoàng Sa và quần đảo Trường Sa — Từ năm 1884 đến năm 1975 và Từ sau năm 1975 đến nay
  - 2. Lịch sử bảo vệ chủ quyền, các quyền và lợi ích hợp pháp của Việt Nam đối với quần đảo Hoàng Sa và quần đảo Trường Sa: b) Cuộc đấu tranh bảo vệ, thực thi chủ quyền, các quyền và lợi ích hợp pháp của Việt Nam ở Biển Đông + 3. Chủ trương của Việt Nam trong giải quyết các tranh chấp chủ quyền ở Biển Đông
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 5; Hình 9

### LS12_B01 — Liên hợp quốc
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Một số vấn đề cơ bản về Liên hợp quốc: a) Bối cảnh lịch sử và quá trình hình thành
  - 1. Một số vấn đề cơ bản về Liên hợp quốc: b) Mục tiêu, nguyên tắc hoạt động
  - 2. Vai trò của Liên hợp quốc: a) Duy trì hoà bình, an ninh quốc tế
  - 2. Vai trò của Liên hợp quốc: b) Thúc đẩy phát triển kinh tế, tài chính, thương mại quốc tế và nâng cao đời sống người dân
  - 2. Vai trò của Liên hợp quốc: c) Đảm bảo quyền con người, phát triển văn hoá, xã hội
- Ghi chú: SGK chỉ có 2 mục lớn (1, 2) với mục con a/b/c; de_muc_cu I–V sai số mục và rút gọn tên mục con (thiếu 'tài chính, thương mại quốc tế', 'phát triển', dấu phẩy thay 'và').
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2; Hình 8

### LS12_B02 — Trật tự thế giới trong Chiến tranh lạnh
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Quá trình hình thành và tồn tại của Trật tự thế giới hai cực I-an-ta: a) Sự hình thành Trật tự thế giới hai cực I-an-ta
  - 1. Quá trình hình thành và tồn tại của Trật tự thế giới hai cực I-an-ta: b) Quá trình tồn tại của Trật tự thế giới hai cực I-an-ta: Giai đoạn từ năm 1945 đến đầu những năm 70 của thế kỉ XX
  - 1. Quá trình hình thành và tồn tại của Trật tự thế giới hai cực I-an-ta: b) Quá trình tồn tại của Trật tự thế giới hai cực I-an-ta: Giai đoạn từ đầu những năm 70 của thế kỉ XX đến năm 1991
  - 2. Nguyên nhân và tác động của sự sụp đổ Trật tự thế giới hai cực I-an-ta: a) Nguyên nhân sụp đổ
  - 2. Nguyên nhân và tác động của sự sụp đổ Trật tự thế giới hai cực I-an-ta: b) Tác động
- Ghi chú: SGK 2 mục lớn; thẻ II/III là 2 gạch đầu dòng giai đoạn trong mục 1b (không phải mục riêng, tên giai đoạn SGK ghi số năm chứ không viết chữ).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2; Hình 3

### LS12_B03 — Trật tự thế giới sau Chiến tranh lạnh
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Các xu thế phát triển chính của thế giới sau Chiến tranh lạnh: Xu thế phát triển lấy kinh tế là trọng tâm
  - 1. Các xu thế phát triển chính của thế giới sau Chiến tranh lạnh: Xu thế toàn cầu hoá
  - 1. Các xu thế phát triển chính của thế giới sau Chiến tranh lạnh: Xu thế đối thoại, hợp tác trong quan hệ quốc tế
  - 2. Xu thế đa cực trong quan hệ quốc tế: a) Khái niệm đa cực
  - 2. Xu thế đa cực trong quan hệ quốc tế: b) Xu thế đa cực
- Ghi chú: Thẻ I–III là 3 gạch đầu dòng trong mục 1 (SGK không đánh a/b/c); thẻ V SGK chỉ ghi 'b) Xu thế đa cực'.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1; Hình 2

### LS12_B04 — Sự ra đời và phát triển của Hiệp hội các quốc gia Đông Nam Á (ASEAN)
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Quá trình hình thành và mục đích thành lập tổ chức ASEAN: a) Quá trình hình thành tổ chức ASEAN
  - 1. Quá trình hình thành và mục đích thành lập tổ chức ASEAN: b) Mục đích thành lập ASEAN
  - 2. Hành trình phát triển của ASEAN: a) Từ ASEAN 5 (1967) đến ASEAN 10 (1999)
  - 2. Hành trình phát triển của ASEAN: b) Các giai đoạn phát triển chính của ASEAN (từ năm 1967 đến nay): 1967 – 1976 và 1976 – 1999
  - 2. Hành trình phát triển của ASEAN: b) Các giai đoạn phát triển chính của ASEAN (từ năm 1967 đến nay): 1999 – 2015 và 2015 đến nay
- Ghi chú: Thẻ IV/V tự chia mục 2b theo mốc 1999; SGK trình bày 2b bằng bảng 4 giai đoạn 1967–1976, 1976–1999, 1999–2015, 2015 đến nay.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2; Hình 3

### LS12_B05 — Cộng đồng ASEAN: Từ ý tưởng đến hiện thực
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Ý tưởng, mục tiêu và kế hoạch xây dựng Cộng đồng ASEAN: a) Ý tưởng xây dựng Cộng đồng ASEAN
  - 1. Ý tưởng, mục tiêu và kế hoạch xây dựng Cộng đồng ASEAN: b) Mục tiêu xây dựng Cộng đồng ASEAN
  - 1. Ý tưởng, mục tiêu và kế hoạch xây dựng Cộng đồng ASEAN: c) Kế hoạch xây dựng Cộng đồng ASEAN
  - 2. Ba trụ cột của Cộng đồng ASEAN: a) Cộng đồng Chính trị – An ninh ASEAN (APSC); b) Cộng đồng Kinh tế ASEAN (AEC); c) Cộng đồng Văn hoá – Xã hội ASEAN (ASCC)
  - 3. Cộng đồng ASEAN sau năm 2015: Tầm nhìn ASEAN sau năm 2015; Những thách thức và triển vọng của Cộng đồng ASEAN
- Ghi chú: Thẻ IV gộp cả mục 2 (a+b+c), thẻ V gộp cả mục 3 (2 gạch đầu dòng).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1; Hình 3

### LS12_B06 — Cách mạng tháng Tám năm 1945
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Bối cảnh lịch sử
  - 2. Diễn biến chính của Cách mạng tháng Tám năm 1945
  - 3. Nguyên nhân thắng lợi, ý nghĩa và bài học kinh nghiệm của Cách mạng tháng Tám năm 1945: a) Nguyên nhân thắng lợi
  - 3. Nguyên nhân thắng lợi, ý nghĩa và bài học kinh nghiệm của Cách mạng tháng Tám năm 1945: b) Ý nghĩa lịch sử
  - 3. Nguyên nhân thắng lợi, ý nghĩa và bài học kinh nghiệm của Cách mạng tháng Tám năm 1945: c) Bài học kinh nghiệm
- Ghi chú: de_muc_cu III.A/B/C tương ứng 3a/3b/3c.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1; Hình 2

### LS12_B07 — Cuộc kháng chiến chống thực dân Pháp (1945 – 1954)
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Bối cảnh lịch sử của cuộc kháng chiến chống thực dân Pháp (1945 – 1954)
  - 2. Diễn biến chính của cuộc kháng chiến chống thực dân Pháp (1945 – 1954): a) Kháng chiến của nhân dân Nam Bộ chống thực dân Pháp trở lại xâm lược; b) Những năm đầu của cuộc kháng chiến toàn quốc chống thực dân Pháp (1946 – 1950)
  - 2. Diễn biến chính của cuộc kháng chiến chống thực dân Pháp (1945 – 1954): c) Bước phát triển mới của cuộc kháng chiến toàn quốc chống thực dân Pháp (1951 – 1953); d) Cuộc kháng chiến toàn quốc chống thực dân Pháp thắng lợi (1953 – 1954)
  - 3. Nguyên nhân thắng lợi, ý nghĩa lịch sử của cuộc kháng chiến chống thực dân Pháp (1945 – 1954): a) Nguyên nhân thắng lợi
  - 3. Nguyên nhân thắng lợi, ý nghĩa lịch sử của cuộc kháng chiến chống thực dân Pháp (1945 – 1954): b) Ý nghĩa lịch sử
- Ghi chú: Thẻ II.A gộp 2a+2b, thẻ II.B gộp 2c+2d (SGK chia 1951–1953 và 1953–1954, không phải một mục 1951–1954).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1; Hình 5 và Hình 6

### LS12_B08 — Cuộc kháng chiến chống Mỹ, cứu nước (1954 – 1975)
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Bối cảnh lịch sử của cuộc kháng chiến chống Mỹ, cứu nước
  - 2. Các giai đoạn phát triển chính của cuộc kháng chiến chống Mỹ, cứu nước (1954 – 1975): a) Giai đoạn 1954 – 1960; b) Giai đoạn 1961 – 1965
  - 2. Các giai đoạn phát triển chính của cuộc kháng chiến chống Mỹ, cứu nước (1954 – 1975): c) Giai đoạn 1965 – 1968; d) Giai đoạn 1969 – 1973
  - 2. Các giai đoạn phát triển chính của cuộc kháng chiến chống Mỹ, cứu nước (1954 – 1975): e) Giai đoạn 1973 – 1975
  - 3. Nguyên nhân thắng lợi, ý nghĩa lịch sử của cuộc kháng chiến chống Mỹ, cứu nước: a) Nguyên nhân thắng lợi; b) Ý nghĩa lịch sử
- Ghi chú: Thẻ II.A gộp 2a+2b, II.B gộp 2c+2d, II.C là 2e; thẻ III gộp 3a+3b.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1; Hình 5 và Hình 7

### LS12_B09 — Cuộc đấu tranh bảo vệ Tổ quốc từ sau tháng 4 – 1975 đến nay. Một số bài học lịch sử của các cuộc kháng chiến bảo vệ Tổ quốc từ năm 1945 đến nay
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Bối cảnh lịch sử của cuộc đấu tranh bảo vệ Tổ quốc từ sau tháng 4 – 1975 đến nay
  - 2. Các cuộc đấu tranh bảo vệ Tổ quốc từ sau tháng 4 – 1975: a) Cuộc chiến đấu bảo vệ Tổ quốc ở vùng biên giới Tây Nam; b) Cuộc chiến đấu bảo vệ Tổ quốc ở vùng biên giới phía Bắc
  - 2. Các cuộc đấu tranh bảo vệ Tổ quốc từ sau tháng 4 – 1975: c) Cuộc đấu tranh bảo vệ chủ quyền quốc gia trên Biển Đông
  - 3. Ý nghĩa lịch sử của cuộc đấu tranh bảo vệ Tổ quốc từ sau tháng 4 – 1975 đến nay
  - 4. Một số bài học lịch sử của các cuộc kháng chiến bảo vệ Tổ quốc từ năm 1945 đến nay
- Ghi chú: Thẻ II.A gộp 2a+2b; mục 2 SGK không có 'đến nay' ở cuối tên mục.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 và Hình 3; Hình 4 và Hình 5

### LS12_B10 — Khái quát về công cuộc Đổi mới từ năm 1986 đến nay
- Thẻ giảng 5: có số mục 5, không số 0, đổi so với bản cũ 5.
  - 1. Giai đoạn khởi đầu công cuộc Đổi mới (1986 – 1995): Trọng tâm là đổi mới về kinh tế
  - 1. Giai đoạn khởi đầu công cuộc Đổi mới (1986 – 1995): Đổi mới toàn diện và đồng bộ
  - 2. Giai đoạn đẩy mạnh công nghiệp hoá, hiện đại hoá, hội nhập kinh tế quốc tế (1996 – 2006): Về kinh tế
  - 2. Giai đoạn đẩy mạnh công nghiệp hoá, hiện đại hoá, hội nhập kinh tế quốc tế (1996 – 2006): Về chính trị, văn hoá – xã hội, an ninh – quốc phòng; Về đối ngoại
  - 3. Giai đoạn tiếp tục đẩy mạnh công nghiệp hoá, hiện đại hoá, hội nhập quốc tế sâu rộng (2006 – nay)
- Ghi chú: SGK không đánh a/b trong bài này: thẻ I.A/I.B là 2 cột của Bảng 1 (mục 1), thẻ II.A/II.B là các cột của Bảng 2 (mục 2; II.B gộp cột chính trị… và cột đối ngoại).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1 và Bảng 1; Hình 2, Bảng 2 và Bảng 3

### LS12_B11 — Bài 11: Thành tựu cơ bản và bài học của công cuộc Đổi mới ở Việt Nam từ năm 1986 đến nay
- Thẻ giảng 6: có số mục 6, không số 0, đổi so với bản cũ 6.
  - 1. Thành tựu cơ bản trong công cuộc Đổi mới ở Việt Nam: a) Kinh tế
  - 1. Thành tựu cơ bản trong công cuộc Đổi mới ở Việt Nam: b) Chính trị, an ninh – quốc phòng
  - 1. Thành tựu cơ bản trong công cuộc Đổi mới ở Việt Nam: c) Văn hoá – xã hội
  - 1. Thành tựu cơ bản trong công cuộc Đổi mới ở Việt Nam: d) Hội nhập quốc tế: Hội nhập về chính trị; Hội nhập kinh tế
  - 1. Thành tựu cơ bản trong công cuộc Đổi mới ở Việt Nam: d) Hội nhập quốc tế: Hội nhập về an ninh – quốc phòng; Hội nhập về văn hoá và các lĩnh vực khác
  - 2. Bài học kinh nghiệm của công cuộc Đổi mới
- Ghi chú: tieu_de_muc gốc tự đặt, không nguyên văn SGK. Thẻ IV/V tự chia mục 1d theo các phần in nghiêng trong SGK (chính trị + kinh tế / an ninh – quốc phòng + văn hoá và các lĩnh vực khác).
- Hình/bảng thiếu trong kho sgk-lib (4): Biểu đồ cơ cấu kinh tế theo ngành: Công nghiệp, dịch vụ tăng tỉ trọng; Biểu trưng cải cách thủ tục hành chính: Nhà nước phục vụ nhân dân; Sơ đồ thành tựu văn hoá xã hội: Giảm nghèo, giáo dục, y tế, văn hoá; Lễ kí Hiệp định thương mại tự do Việt Nam Liên minh châu Âu năm 2019

### LS12_B12 — Bài 12: Hồ Chí Minh với cách mạng Việt Nam
- Thẻ giảng 6: có số mục 0, không số 6, đổi so với bản cũ 6.
  - (Bài 16 SGK) 1. Hành trình tìm đường cứu nước
  - (Bài 16 SGK) 2. Sáng lập Đảng Cộng sản Việt Nam: a) Chuẩn bị về chính trị, tư tưởng và tổ chức cho sự ra đời của Đảng Cộng sản Việt Nam; b) Triệu tập, chủ trì Hội nghị thành lập Đảng Cộng sản Việt Nam; c) Ý nghĩa của việc thành lập Đảng
  - (Bài 16 SGK) 3. Chuẩn bị và lãnh đạo Cách mạng tháng Tám năm 1945
  - (Bài 16 SGK) 4. Lãnh đạo cuộc kháng chiến chống Pháp (1945 – 1954) và kháng chiến chống Mỹ từ năm 1954 đến năm 1969: a) Hồ Chí Minh lãnh đạo kháng chiến chống Pháp (1945 – 1954)
  - (Bài 16 SGK) 4. Lãnh đạo cuộc kháng chiến chống Pháp (1945 – 1954) và kháng chiến chống Mỹ từ năm 1954 đến năm 1969: b) Lãnh đạo cuộc kháng chiến chống Mỹ từ năm 1954 đến năm 1969
  - (Bài 17 SGK) 1. Chủ tịch Hồ Chí Minh trong lòng nhân dân thế giới; 2. Hồ Chí Minh “sống mãi” trong lòng nhân dân Việt Nam
- Ghi chú: ⚠️ LỆCH BÀI: SGK không có bài 'Hồ Chí Minh với cách mạng Việt Nam'. Bài 12 SGK thật là 'Hoạt động đối ngoại của Việt Nam trong đấu tranh giành độc lập dân tộc (từ đầu thế kỉ XX đến Cách mạng tháng Tám năm 1945)' gồm: 1. Hoạt động đối ngoại của Phan Bội Châu và Phan Châu Trinh; 2. Hoạt động đối ngoại của Nguyễn Ái Quốc và Đảng Cộng sản Đông Dương (a) Hoạt động đối ngoại của Nguyễn Ái Quốc (1911 – 1930); b) Hoạt động đối ngoại của Đảng Cộng sản Đông Dương (1930 – 1945)). 6 thẻ LS12_B12 hiện tại giảng nội dung Bài 16 + Bài 17 SGK nên ánh xạ theo nội dung tương ứng ở Bài 16/17 như trên — cần Đạo diễn quyết: sửa thẻ thành nội dung Bài 12 thật hay đổi mã bài; chưa chắc, không tự chốt.
- Hình/bảng thiếu trong kho sgk-lib (4): Hành trình tìm đường cứu nước: Bến Nhà Rồng năm 1911 sang phương Tây; Đường Kách mệnh và Hội Việt Nam Cách mạng Thanh niên: Chuẩn bị lập Đảng; Tuyên ngôn Độc lập tại Quảng trường Ba Đình ngày 2 tháng 9 năm 1945; Sơ đồ vai trò Hồ Chí Minh: Từ tìm đường cứu nước đến Di chúc

### LS12_B13 — Bài 13: Hoạt động đối ngoại của Việt Nam trong kháng chiến chống Pháp (1945 – 1954) và kháng chiến chống Mỹ (1954 – 1975)
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Hoạt động đối ngoại của Việt Nam trong kháng chiến chống Pháp (1945 – 1954): phần đầu — hoà hoãn với Trung Hoa Dân quốc và Pháp, tranh thủ thời gian (1945 – 1949)
  - 1. Hoạt động đối ngoại của Việt Nam trong kháng chiến chống Pháp (1945 – 1954): phần sau — mở rộng quan hệ quốc tế và Hội nghị, Hiệp định Giơ-ne-vơ (1950 – 1954)
  - 2. Hoạt động đối ngoại của Việt Nam trong kháng chiến chống Mỹ (1954 – 1975): phần đầu — đòi thi hành Hiệp định Giơ-ne-vơ, tranh thủ viện trợ của các nước xã hội chủ nghĩa
  - 2. Hoạt động đối ngoại của Việt Nam trong kháng chiến chống Mỹ (1954 – 1975): phần sau — vừa đánh, vừa đàm và Hiệp định Pa-ri
- Ghi chú: Số mục 1/2 trong de_muc_cu đúng; SGK không chia a/b trong từng mục — phần sau dấu ':' là cách thẻ tự chia đôi mục, không phải heading SGK (mốc chia suy từ nội dung thẻ).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2. Phiên khai mạc Hội nghị Giơ-ne-vơ về Đông Dương (1954); Hình 4. Quang cảnh lễ kí Hiệp định Pa-ri về chấm dứt chiến tranh, lập lại hoà bình ở Việt Nam

### LS12_B14 — Bài 14: Hoạt động đối ngoại của Việt Nam từ năm 1975 đến nay
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Hoạt động đối ngoại của Việt Nam trong giai đoạn 1975 – 1985: Hợp tác toàn diện với các nước xã hội chủ nghĩa; Thúc đẩy quan hệ với các nước Đông Nam Á
  - 1. Hoạt động đối ngoại của Việt Nam trong giai đoạn 1975 – 1985: Thiết lập quan hệ với các tổ chức quốc tế và các nước khác
  - 2. Hoạt động đối ngoại của Việt Nam trong thời kì Đổi mới (từ năm 1986 đến nay): Phá thế bao vây cấm vận, đưa đất nước ra khỏi khủng hoảng; Củng cố quan hệ với các đối tác truyền thống, mở rộng quan hệ đối ngoại với các đối tác khác; Tích cực, chủ động hội nhập khu vực và thế giới
  - 2. Hoạt động đối ngoại của Việt Nam trong thời kì Đổi mới (từ năm 1986 đến nay): Triển khai các hoạt động đối ngoại nhằm bảo vệ vững chắc chủ quyền lãnh thổ, lãnh hải, biển đảo của Tổ quốc; Tích cực hợp tác bảo vệ môi trường, giao lưu văn hoá và hỗ trợ nhân đạo
- Ghi chú: Số mục 1/2 đúng; các phần in nghiêng trong SGK không đánh số. Ranh giới chia thẻ 3/4 trong mục 2 suy từ tieu_de_muc thẻ (phá bao vây, hội nhập / bảo vệ chủ quyền, hợp tác toàn cầu) — chưa chắc thẻ 3 có gồm phần 'Củng cố quan hệ…' hay không.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1. Kì họp lần thứ 32 Đại hội đồng Liên hợp quốc (9 – 1977) thông qua Nghị quyết công nhận Việt Nam là thành viên của tổ chức này; Hình 4. Bộ trưởng Bộ Ngoại giao Việt Nam – Mỹ kí Nghị định thư chính thức thiết lập quan hệ ngoại giao giữa hai nước (5 – 8 – 1995)

### LS12_B15 — Bài 15: Khái quát cuộc đời và sự nghiệp của Hồ Chí Minh
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Những yếu tố ảnh hưởng đến cuộc đời và sự nghiệp Hồ Chí Minh: Hoàn cảnh đất nước; Hoàn cảnh quê hương
  - 1. Những yếu tố ảnh hưởng đến cuộc đời và sự nghiệp Hồ Chí Minh: Hoàn cảnh gia đình
  - 2. Tiểu sử và tiến trình hoạt động cách mạng của Hồ Chí Minh: Thời niên thiếu và những hoạt động đầu tiên (1890 – 1911); Những năm tháng hoạt động ở nước ngoài (1911 – 1941)
  - 2. Tiểu sử và tiến trình hoạt động cách mạng của Hồ Chí Minh: Trực tiếp lãnh đạo cách mạng Việt Nam (1941 – 1969)
- Ghi chú: Số mục 1/2 đúng; tên phần SGK là gạch đầu dòng như trên (thẻ gộp đất nước+quê hương; gộp niên thiếu + hoạt động ở nước ngoài).
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 1. Tóm tắt tiến trình hoạt động cách mạng của Nguyễn Ái Quốc từ năm 1911 đến năm 1941; Bảng 2. Tóm tắt tiến trình hoạt động cách mạng của Nguyễn Ái Quốc – Hồ Chí Minh từ năm 1941 đến năm 1969

### LS12_B16 — Bài 16: Hồ Chí Minh – Anh hùng giải phóng dân tộc
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 2.
  - 1. Hành trình tìm đường cứu nước
  - 2. Sáng lập Đảng Cộng sản Việt Nam: a) Chuẩn bị về chính trị, tư tưởng và tổ chức cho sự ra đời của Đảng Cộng sản Việt Nam; b) Triệu tập, chủ trì Hội nghị thành lập Đảng Cộng sản Việt Nam; c) Ý nghĩa của việc thành lập Đảng
  - 3. Chuẩn bị và lãnh đạo Cách mạng tháng Tám năm 1945
  - 4. Lãnh đạo cuộc kháng chiến chống Pháp (1945 – 1954) và kháng chiến chống Mỹ từ năm 1954 đến năm 1969: a) Hồ Chí Minh lãnh đạo kháng chiến chống Pháp (1945 – 1954); b) Lãnh đạo cuộc kháng chiến chống Mỹ từ năm 1954 đến năm 1969
- Ghi chú: Số mục 1–4 đúng; thẻ 2 gộp 2a+2b+2c, thẻ 4 gộp 4a+4b.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 1. Lược đồ hành trình đi tìm đường cứu nước của Nguyễn Tất Thành – Nguyễn Ái Quốc (1911 – 1920); Hình 6. Sơ đồ thể hiện vai trò của Chủ tịch Hồ Chí Minh trong lãnh đạo cuộc kháng chiến toàn quốc chống thực dân Pháp

### LS12_B17 — Bài 17: Dấu ấn Hồ Chí Minh trong lòng nhân dân thế giới và Việt Nam
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Chủ tịch Hồ Chí Minh trong lòng nhân dân thế giới: phần tôn vinh của UNESCO
  - 1. Chủ tịch Hồ Chí Minh trong lòng nhân dân thế giới: phần tượng đài, đường phố và di tích tưởng niệm ở các nước
  - 2. Hồ Chí Minh “sống mãi” trong lòng nhân dân Việt Nam: phần cống hiến và sự tưởng niệm trong nước
  - 2. Hồ Chí Minh “sống mãi” trong lòng nhân dân Việt Nam: phần di sản tư tưởng, đạo đức, phong cách
- Ghi chú: Số mục 1/2 đúng; SGK không chia mục con trong Bài 17 — phần sau dấu ':' là cách thẻ tự chia đôi từng mục, không phải heading SGK.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2. Quảng trường và tượng đài Chủ tịch Hồ Chí Minh tại Liên bang Nga; Hình 7. Bảo tàng Hồ Chí Minh (Hà Nội)

### DL10_B01 — Bài 1: Môn địa lí với định hướng nghề nghiệp
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 2.
  - 1. Đặc điểm, vai trò của môn Địa lí ở trường phổ thông: a) Đặc điểm
  - 1. Đặc điểm, vai trò của môn Địa lí ở trường phổ thông: b) Vai trò
  - 2. Môn Địa lí với định hướng nghề nghiệp: kiến thức tự nhiên và kinh tế, xã hội
  - 2. Môn Địa lí với định hướng nghề nghiệp: kiến thức tổng hợp và giảng dạy
- Ghi chú: SGK chỉ có 2 mục; mục 1 có a) Đặc điểm, b) Vai trò; mục 2 không chia a/b, 2 thẻ cuối tách phần nội dung.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng mối liên hệ giữa kiến thức địa lí và nghề nghiệp; Sơ đồ tính tổng hợp của môn Địa lí

### DL10_B02 — Bài 2: Phương pháp biểu hiện các đối tượng địa lí trên bản đồ
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 1.
  - 1. Phương pháp kí hiệu
  - 2. Phương pháp kí hiệu đường chuyển động
  - 3. Phương pháp bản đồ – biểu đồ
  - 4. Phương pháp chấm điểm và 5. Phương pháp khoanh vùng
- Ghi chú: SGK có 5 mục, thẻ 4 gộp mục 4+5.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 2.2. Phương pháp kí hiệu đường chuyển động; Hình 2.4. Phương pháp chấm điểm

### DL10_B03 — Bài 3: Sử dụng bản đồ trong học tập và đời sống, một số ứng dụng của GPS và bản đồ số trong đời sống
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 3.
  - 1. Sử dụng bản đồ trong học tập địa lí và đời sống
  - 2. Một số ứng dụng của GPS và bản đồ số trong đời sống: a) Khái niệm GPS và bản đồ số: hệ thống định vị toàn cầu
  - 2. Một số ứng dụng của GPS và bản đồ số trong đời sống: a) Khái niệm GPS và bản đồ số: bản đồ số
  - 2. Một số ứng dụng của GPS và bản đồ số trong đời sống: b) Ứng dụng của GPS và bản đồ số
- Ghi chú: SGK 2 mục; mục 2 có a) Khái niệm GPS và bản đồ số, b) Ứng dụng của GPS và bản đồ số.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ nguyên lí hoạt động của G P S; Hình ảnh bản đồ số trên điện thoại thông minh

### DL10_B04 — Bài 4: Sự hình thành Trái Đất, vỏ Trái Đất và vật liệu cấu tạo vỏ Trái Đất
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 2.
  - 1. Nguồn gốc hình thành Trái Đất
  - 2. Đặc điểm của vỏ Trái Đất
  - 3. Vật liệu cấu tạo vỏ Trái Đất: khoáng vật và đá
  - 3. Vật liệu cấu tạo vỏ Trái Đất: ba nhóm đá theo nguồn gốc
- Ghi chú: Tên mục SGK: 1 Nguồn gốc hình thành Trái Đất, 2 Đặc điểm của vỏ Trái Đất; mục 3 không chia a/b.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 4. Cấu tạo vỏ Trái Đất; Sơ đồ ba nhóm đá theo nguồn gốc

### DL10_B05 — Bài 5: Hệ quả địa lí các chuyển động của Trái Đất
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Hệ quả địa lí của chuyển động tự quay quanh trục: a) Sự luân phiên ngày đêm
  - 1. Hệ quả địa lí của chuyển động tự quay quanh trục: b) Giờ trên Trái Đất
  - 2. Hệ quả địa lí do chuyển động quanh Mặt Trời: a) Hiện tượng ngày đêm dài ngắn khác nhau
  - 2. Hệ quả địa lí do chuyển động quanh Mặt Trời: b) Các mùa trong năm
- Ghi chú: SGK 2 mục, mỗi mục a/b như trên.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 5.2. Bản đồ giờ trên Trái Đất; Hình 5.3. Chuyển động của Trái Đất quanh Mặt Trời và các mùa ở bán cầu Bắc

### DL10_B06 — Bài 6: Thạch quyển, thuyết kiến tạo mảng
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 0.
  - 1. Thạch quyển
  - 2. Thuyết kiến tạo mảng: các mảng kiến tạo của Trái Đất
  - 2. Thuyết kiến tạo mảng: khi các mảng xô vào nhau
  - 2. Thuyết kiến tạo mảng: khi các mảng tách xa nhau
- Ghi chú: SGK 2 mục, mục 2 không chia a/b.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 6.2. Các mảng kiến tạo của Trái Đất; Hình 6.3 và 6.4. Kết quả khi các mảng kiến tạo xô vào nhau và tách xa nhau

### DL10_B07 — Bài 7: Nội lực và ngoại lực
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Tác động của nội lực đến địa hình bề mặt Trái Đất: a) Khái niệm và b) Tác động: vận động theo phương thẳng đứng
  - 1. Tác động của nội lực đến địa hình bề mặt Trái Đất: b) Tác động: vận động theo phương nằm ngang
  - 2. Tác động của ngoại lực đến địa hình bề mặt Trái Đất: a) Khái niệm và b) Tác động: quá trình phong hoá và bóc mòn
  - 2. Tác động của ngoại lực đến địa hình bề mặt Trái Đất: b) Tác động: quá trình vận chuyển, bồi tụ và quan hệ nội lực – ngoại lực
- Ghi chú: Mỗi mục SGK có a) Khái niệm, b) Tác động; thẻ tách theo phần nội dung trong b).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình ảnh vận động kiến tạo theo phương thẳng đứng và nằm ngang trong mục 1; Hình ảnh phong hoá, bóc mòn, vận chuyển và bồi tụ trong mục 2

### DL10_B08 — Bài 8: Thực hành: Sự phân bố các vành đai động đất, núi lửa
- Thẻ giảng 4: có số mục 0, không số 4, đổi so với bản cũ 4.
  - Xác định các vành đai động đất trên thế giới
  - Xác định các vành đai núi lửa và nơi tập trung nhiều nhất
  - Mối quan hệ giữa phân bố động đất, núi lửa với chuyển dịch các mảng kiến tạo
  - Động đất và núi lửa đã từng xảy ra ở Việt Nam
- Ghi chú: Bài thực hành SGK không đánh số mục (chỉ có yêu cầu 1–3); ghi tên phần không số.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 8. Sự phân bố các vành đai động đất, núi lửa trên thế giới; Hình 6.2. Các mảng kiến tạo của Trái Đất

### DL10_B09 — Bài 9: Khí quyển, các yếu tố khí hậu
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 0.
  - 1. Khái niệm khí quyển
  - 2. Nhiệt độ không khí
  - 3. Khí áp và gió
  - 4. Mưa
- Ghi chú: Đúng 4 mục SGK (mục 2 có a/b/c, mục 3 a) Khí áp b) Gió, mục 4 a/b; thẻ bao trọn mục).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 9.1. Các tầng của khí quyển; Hình 9.4. Các đai khí áp và gió trên Trái Đất

### DL10_B10 — Bài 10: Thực hành: Đọc bản đồ các đới và các kiểu khí hậu trên Trái Đất, phân tích biểu đồ một số kiểu khí hậu
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Đọc bản đồ các đới và các kiểu khí hậu trên Trái Đất: phạm vi và tên các đới
  - 1. Đọc bản đồ các đới và các kiểu khí hậu trên Trái Đất: sự phân hoá kiểu và vị trí Việt Nam
  - 2. Phân tích biểu đồ một số kiểu khí hậu: yếu tố nhiệt độ
  - 2. Phân tích biểu đồ một số kiểu khí hậu: yếu tố lượng mưa và kết luận kiểu khí hậu
- Ghi chú: Bài thực hành có 2 mục đánh số; mỗi mục tách 2 thẻ.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 10.1. Bản đồ các đới và các kiểu khí hậu trên Trái Đất; Hình 10.2. Biểu đồ nhiệt độ, lượng mưa của một số kiểu khí hậu

### DL10_B11 — Bài 11: Thuỷ quyển, nước trên lục địa
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 3.
  - 1. Khái niệm thuỷ quyển
  - 2. Nước trên lục địa: a) Các nhân tố ảnh hưởng đến chế độ nước sông
  - 2. Nước trên lục địa: b) Hồ và c) Nước băng tuyết
  - 2. Nước trên lục địa: d) Nước ngầm và e) Các giải pháp bảo vệ nguồn nước ngọt
- Ghi chú: SGK 2 mục; mục 2 có a)–e).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 11.1. Hồ núi lửa Qui-lo-toa ở Ê-cu-a-đo; Hình 11.2. Lục địa Nam Cực bị sông băng che phủ gần như toàn bộ

### DL10_B12 — Bài 12: Nước biển và đại dương
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 3.
  - 1. Tính chất của nước biển và đại dương
  - 2. Sóng, thuỷ triều và dòng biển: a) Sóng biển
  - 2. Sóng, thuỷ triều và dòng biển: b) Thuỷ triều
  - 2. Sóng, thuỷ triều và dòng biển: c) Dòng biển và 3. Vai trò của biển và đại dương đối với phát triển kinh tế – xã hội
- Ghi chú: SGK 3 mục; mục 1 a) Độ muối b) Nhiệt độ, mục 2 a/b/c.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 12.1. Sơ đồ sự hình thành sóng biển; Hình 12.5. Bản đồ các dòng biển trên thế giới

### DL10_B13 — Bài 13: Thực hành: Phân tích chế độ nước của sông Hồng
- Thẻ giảng 4: có số mục 0, không số 4, đổi so với bản cũ 4.
  - Đọc bảng số liệu lưu lượng sông Hồng tại trạm Hà Nội
  - Vẽ biểu đồ lưu lượng nước trung bình tháng
  - Tính lưu lượng trung bình và xác định mùa lũ, mùa cạn
  - Nhận xét chế độ nước của sông Hồng
- Ghi chú: Bài thực hành SGK không đánh số mục (chỉ có bảng số liệu + yêu cầu gạch đầu dòng); ghi tên phần không số.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 13. Lưu lượng nước trung bình tháng của sông Hồng tại trạm Hà Nội; Biểu đồ lưu lượng nước trung bình tháng của sông Hồng

### DL10_B14 — Bài 14: Đất trên Trái Đất
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 1.
  - 1. Khái niệm đất và vỏ phong hoá
  - 2. Các nhân tố hình thành đất: đá mẹ và khí hậu
  - 2. Các nhân tố hình thành đất: địa hình, sinh vật, thời gian
  - 2. Các nhân tố hình thành đất: vai trò của con người đối với đất
- Ghi chú: SGK chỉ 2 mục, mục 2 không chia a/b (con người là đoạn cuối mục 2).
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 14.1. Phẫu diện đất và vỏ phong hoá; Hình 14.2. Mối quan hệ giữa sự hình thành đất và khí hậu ở bán cầu Bắc

### DL10_B15 — Bài 15: Sinh quyển
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 3.
  - 1. Khái niệm
  - 2. Đặc điểm của sinh quyển
  - 3. Các nhân tố ảnh hưởng đến sự phát triển, phân bố của sinh vật: khí hậu, nước, đất và địa hình
  - 3. Các nhân tố ảnh hưởng đến sự phát triển, phân bố của sinh vật: sinh vật và con người
- Ghi chú: SGK 3 mục; mục 1 tên là 'Khái niệm', mục 3 không chia a/b.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 15. Các vành đai thực vật thay đổi theo vĩ độ và theo độ cao; Sơ đồ giới hạn của sinh quyển

### DL10_B16 — Bài 16: Thực hành: Tìm hiểu sự phân bố đất và sinh vật trên Trái Đất
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 1.
  - 1. Sự phân bố đất trên Trái Đất
  - 2. Sự phân bố thảm thực vật trên Trái Đất
  - 3. Sự phân bố sinh vật và đất theo độ cao
  - 1. Sự phân bố đất trên Trái Đất và 2. Sự phân bố thảm thực vật trên Trái Đất: nhận xét mối liên hệ giữa đất và thảm thực vật
- Ghi chú: Bài thực hành có 3 mục đánh số; thẻ 4 là phần nhận xét tổng hợp mục 1+2, SGK không có mục 4.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 16.1. Bản đồ các nhóm đất chính trên Trái Đất; Hình 16.3. Sơ đồ các vành đai thực vật và đất ở sườn tây dãy Cáp-ca

### DL10_B17 — Bài 17: Vỏ địa lí, quy luật thống nhất và hoàn chỉnh của vỏ địa lí
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Vỏ địa lí: a) Khái niệm
  - 1. Vỏ địa lí: b) Giới hạn của vỏ địa lí
  - 2. Quy luật thống nhất và hoàn chỉnh của vỏ địa lí: a) Khái niệm
  - 2. Quy luật thống nhất và hoàn chỉnh của vỏ địa lí: b) Biểu hiện của quy luật và c) Ý nghĩa thực tiễn của quy luật
- Ghi chú: SGK 2 mục; mục 1 a/b, mục 2 a/b/c.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 17.1. Sơ đồ lớp vỏ địa lí của Trái Đất; Hình 17.2. Thực vật xuất hiện ở một phần hoang mạc A-ta-ca-ma khi có mưa

### DL10_B18 — Bài 18: Quy luật địa đới và quy luật phi địa đới
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Quy luật địa đới: a) Khái niệm
  - 1. Quy luật địa đới: b) Một số biểu hiện của quy luật và c) Ý nghĩa thực tiễn của quy luật
  - 2. Quy luật phi địa đới: a) Khái niệm và b) Biểu hiện của quy luật: quy luật địa ô
  - 2. Quy luật phi địa đới: b) Biểu hiện của quy luật: quy luật đai cao và c) Ý nghĩa thực tiễn của quy luật
- Ghi chú: SGK 2 mục, mỗi mục a) Khái niệm b) (Một số) Biểu hiện của quy luật c) Ý nghĩa thực tiễn của quy luật.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ biểu hiện quy luật địa đới theo vĩ độ từ Xích đạo về cực; Sơ đồ phân hoá địa ô theo kinh độ và các vành đai theo độ cao

### DL10_B19 — Bài 19: Quy mô dân số, gia tăng dân số và cơ cấu dân số thế giới
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 3.
  - 1. Quy mô dân số
  - 2. Gia tăng dân số: a) Gia tăng dân số tự nhiên, b) Gia tăng dân số cơ học, c) Gia tăng dân số thực tế và d) Các nhân tố tác động đến gia tăng dân số
  - 3. Cơ cấu dân số: a) Cơ cấu sinh học
  - 3. Cơ cấu dân số: b) Cơ cấu xã hội
- Ghi chú: SGK 3 mục; mục 2 a)–d), mục 3 a/b.
- Hình/bảng thiếu trong kho sgk-lib (2): Bảng 19. Quy mô dân số thế giới, giai đoạn 1950 - 2050; Hình 19.1. Các loại tháp dân số đặc trưng trên thế giới, năm 2020

### DL10_B20 — Bài 20: Phân bố dân cư và đô thị hoá trên thế giới
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Phân bố dân cư: a) Tình hình phân bố dân cư thế giới
  - 1. Phân bố dân cư: b) Các nhân tố tác động đến phân bố dân cư
  - 2. Đô thị hoá: a) Khái niệm và b) Các nhân tố tác động đến đô thị hoá
  - 2. Đô thị hoá: c) Ảnh hưởng của đô thị hoá đến phát triển kinh tế – xã hội và môi trường
- Ghi chú: SGK 2 mục; mục 1 a/b, mục 2 a/b/c.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 20. Bản đồ mật độ dân số các nước trên thế giới, năm 2020; Bảng 20.1. Ảnh hưởng của đô thị hoá

### DL10_B21 — Bài 21: Các nguồn lực phát triển kinh tế
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 3.
  - 1. Khái niệm
  - 2. Phân loại: vị trí địa lí và nguồn lực tự nhiên
  - 2. Phân loại: nguồn lực kinh tế – xã hội
  - 3. Vai trò của nguồn lực
- Ghi chú: SGK 3 mục: 1 Khái niệm, 2 Phân loại, 3 Vai trò của nguồn lực; mục 2 không chia a/b.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ phân loại các nguồn lực phát triển kinh tế; Bản đồ và hình ảnh về tài nguyên, vị trí địa lí Việt Nam

### DL10_B22 — Bài 22: Cơ cấu kinh tế, tổng sản phẩm trong nước và tổng thu nhập quốc gia
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 3.
  - 1. Cơ cấu kinh tế
  - 2. Tổng sản phẩm trong nước và tổng thu nhập quốc gia: tổng sản phẩm trong nước (GDP)
  - 2. Tổng sản phẩm trong nước và tổng thu nhập quốc gia: tổng thu nhập quốc gia (GNI)
  - 2. Tổng sản phẩm trong nước và tổng thu nhập quốc gia: ý nghĩa và so sánh GDP với GNI
- Ghi chú: SGK chỉ 2 mục; mục 1 a) Khái niệm b) Phân loại cơ cấu kinh tế, mục 2 không chia a/b.
- Hình/bảng thiếu trong kho sgk-lib (2): Biểu đồ cơ cấu ngành kinh tế theo tỉ trọng các khu vực; Sơ đồ quan hệ giữa GDP và GNI

### DL10_B23 — Bài 23: Vai trò, đặc điểm, các nhân tố ảnh hưởng tới sự phát triển và phân bố nông nghiệp, lâm nghiệp, thuỷ sản
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Vai trò
  - 2. Đặc điểm
  - 3. Nhân tố ảnh hưởng tới sự phát triển và phân bố: nhân tố tự nhiên
  - 3. Nhân tố ảnh hưởng tới sự phát triển và phân bố: nhân tố kinh tế – xã hội
- Ghi chú: SGK 3 mục; mục 3 không chia a/b (sơ đồ Tự nhiên / Kinh tế – xã hội).
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ các nhân tố ảnh hưởng tới nông nghiệp, lâm nghiệp, thuỷ sản; Bản đồ phân bố nông nghiệp, lâm nghiệp, thuỷ sản

### DL10_B24 — Bài 24: Địa lí ngành nông nghiệp
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Ngành trồng trọt: a) Vai trò, b) Đặc điểm và 2. Ngành chăn nuôi: a) Vai trò, b) Đặc điểm
  - 1. Ngành trồng trọt: c) Sự phân bố của một số cây trồng chính
  - 2. Ngành chăn nuôi: c) Sự phân bố một số vật nuôi chính
  - 1. Ngành trồng trọt và 2. Ngành chăn nuôi: xu hướng phát triển và phân bố nông nghiệp
- Ghi chú: SGK 2 mục (1 Trồng trọt, 2 Chăn nuôi), mỗi mục a) Vai trò b) Đặc điểm c) Sự phân bố...; SGK không có mục 'xu hướng' riêng — thẻ 4 chưa chắc, gán phần tổng hợp 2 mục.
- Hình/bảng thiếu trong kho sgk-lib (2): Bản đồ phân bố cây lương thực và cây công nghiệp chủ yếu; Biểu đồ cơ cấu sản lượng hoặc giá trị trồng trọt, chăn nuôi

### DL10_B25 — Bài 25: Địa lí ngành lâm nghiệp và ngành thuỷ sản
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Địa lí ngành lâm nghiệp: a) Vai trò và b) Đặc điểm
  - 1. Địa lí ngành lâm nghiệp: c) Hoạt động trồng rừng và khai thác rừng
  - 2. Địa lí ngành thuỷ sản: a) Vai trò và b) Đặc điểm
  - 2. Địa lí ngành thuỷ sản: c) Hoạt động khai thác và nuôi trồng thuỷ sản
- Ghi chú: SGK 2 mục, mỗi mục a) Vai trò b) Đặc điểm c) Hoạt động...
- Hình/bảng thiếu trong kho sgk-lib (2): Bản đồ phân bố rừng và các loại rừng; Bản đồ phân bố khai thác và nuôi trồng thuỷ sản

### DL10_B26 — Bài 26: Tổ chức lãnh thổ nông nghiệp, một số vấn đề phát triển nông nghiệp hiện đại trên thế giới và định hướng phát triển nông nghiệp trong tương lai
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Tổ chức lãnh thổ nông nghiệp: b) Một số hình thức tổ chức lãnh thổ nông nghiệp
  - 1. Tổ chức lãnh thổ nông nghiệp: b) Một số hình thức tổ chức lãnh thổ nông nghiệp: vùng nông nghiệp
  - 2. Một số vấn đề phát triển nền nông nghiệp hiện đại và định hướng phát triển nông nghiệp thế giới trong tương lai: a) Một số vấn đề phát triển nền nông nghiệp hiện đại trên thế giới
  - 2. Một số vấn đề phát triển nền nông nghiệp hiện đại và định hướng phát triển nông nghiệp thế giới trong tương lai: b) Định hướng phát triển nông nghiệp trong tương lai
- Ghi chú: SGK 2 mục; mục 1 a) Quan niệm và vai trò b) Một số hình thức..., mục 2 a/b như trên.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ các hình thức tổ chức lãnh thổ nông nghiệp; Sơ đồ chuỗi giá trị nông sản hiện đại

### DL10_B27 — Bài 27: Thực hành: Vẽ và nhận xét biểu đồ về sản lượng lương thực của thế giới
- Thẻ giảng 4: có số mục 0, không số 4, đổi so với bản cũ 4.
  - Đọc yêu cầu và xử lí số liệu
  - Vẽ biểu đồ cột sản lượng lương thực
  - Vẽ biểu đồ tròn và biểu đồ miền
  - Nhận xét và giải thích biểu đồ
- Ghi chú: Bài thực hành SGK không đánh số mục (bảng số liệu + yêu cầu gạch đầu dòng); ghi tên phần không số.
- Hình/bảng thiếu trong kho sgk-lib (2): Cách đọc biểu đồ cột sản lượng lương thực; Cách đọc biểu đồ tròn và biểu đồ miền cơ cấu

### DL10_B28 — Bài 28: Vai trò, đặc điểm, cơ cấu ngành công nghiệp, các nhân tố ảnh hưởng tới sự phát triển và phân bố công nghiệp
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Vai trò, đặc điểm và cơ cấu ngành công nghiệp: a) Vai trò
  - 1. Vai trò, đặc điểm và cơ cấu ngành công nghiệp: b) Đặc điểm
  - 1. Vai trò, đặc điểm và cơ cấu ngành công nghiệp: c) Cơ cấu
  - 2. Các nhân tố ảnh hưởng tới sự phát triển và phân bố công nghiệp
- Ghi chú: SGK 2 mục; mục 1 a/b/c, mục 2 a) Các nhân tố bên trong b) Các nhân tố bên ngoài.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ cơ cấu ngành công nghiệp; Sơ đồ các nhân tố ảnh hưởng tới phân bố công nghiệp

### DL10_B29 — Bài 29: Địa lí một số ngành công nghiệp
- Thẻ giảng 4: có số mục 3, không số 1, đổi so với bản cũ 4.
  - 1. Công nghiệp khai thác than, dầu khí, quặng kim loại và 2. Công nghiệp điện lực
  - 1. Công nghiệp khai thác than, dầu khí, quặng kim loại: c) Công nghiệp khai thác quặng kim loại và 3. Công nghiệp điện tử, tin học
  - Công nghiệp hoá chất
  - 4. Công nghiệp sản xuất hàng tiêu dùng và 5. Công nghiệp thực phẩm
- Ghi chú: SGK 5 mục: 1 Khai thác than, dầu khí, quặng kim loại (a/b/c), 2 Điện lực, 3 Điện tử, tin học, 4 Sản xuất hàng tiêu dùng, 5 Thực phẩm. SGK không có mục luyện kim/cơ khí và hoá chất riêng — thẻ 2 phần luyện kim/cơ khí và thẻ 3 hoá chất chưa có mục SGK tương ứng.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ phân bố các ngành công nghiệp nặng; Sơ đồ chuỗi chế biến thực phẩm và hàng tiêu dùng

### DL10_B30 — Bài 30: Tổ chức lãnh thổ công nghiệp
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 2. Một số hình thức tổ chức lãnh thổ công nghiệp: điểm công nghiệp
  - 2. Một số hình thức tổ chức lãnh thổ công nghiệp: khu công nghiệp
  - 2. Một số hình thức tổ chức lãnh thổ công nghiệp: trung tâm công nghiệp
  - 2. Một số hình thức tổ chức lãnh thổ công nghiệp: vùng công nghiệp
- Ghi chú: SGK 2 mục: 1 Quan niệm và vai trò, 2 Một số hình thức... (bảng chỉ có điểm/khu/trung tâm công nghiệp); SGK không có 'vùng công nghiệp' — thẻ 4 chưa chắc.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ phân cấp tổ chức lãnh thổ công nghiệp; Sơ đồ khu công nghiệp và các mối liên kết

### DL10_B31 — Bài 31: Tác động của công nghiệp đối với môi trường, phát triển năng lượng tái tạo, định hướng phát triển công nghiệp trong tương lai
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 2.
  - 1. Tác động của công nghiệp tới môi trường
  - 2. Phát triển năng lượng tái tạo
  - 3. Định hướng phát triển công nghiệp trong tương lai
  - 1. Tác động của công nghiệp tới môi trường và 3. Định hướng phát triển công nghiệp trong tương lai: giải pháp giảm tác động môi trường của công nghiệp
- Ghi chú: SGK 3 mục; thẻ 4 là phần giải pháp nằm trong mục 1 và 3, không có mục 4.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ tác động của công nghiệp tới môi trường; Sơ đồ các nguồn năng lượng tái tạo

### DL10_B32 — Bài 32: Thực hành: Viết báo cáo tìm hiểu một vấn đề về công nghiệp
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 2. Cách thức tiến hành: a) Chọn đề tài
  - 2. Cách thức tiến hành: b) Thu thập tài liệu và xử lí tài liệu: thu thập thông tin
  - 2. Cách thức tiến hành: b) Thu thập tài liệu và xử lí tài liệu: xử lí, phân tích thông tin
  - 2. Cách thức tiến hành: c) Viết báo cáo
- Ghi chú: Bài thực hành có 1. Gợi ý một số nội dung, 2. Cách thức tiến hành (a/b/c).
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ quy trình viết báo cáo tìm hiểu công nghiệp; Bảng, biểu đồ minh chứng trong báo cáo công nghiệp

### DL10_B33 — Bài 33: Cơ cấu, vai trò, đặc điểm, các nhân tố ảnh hưởng đến sự phát triển và phân bố dịch vụ
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Cơ cấu
  - 2. Vai trò
  - 3. Đặc điểm
  - 4. Các nhân tố ảnh hưởng đến sự phát triển và phân bố
- Ghi chú: Đúng 4 mục SGK (tên mục ngắn như trên).
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ cơ cấu ngành dịch vụ; Sơ đồ các nhân tố ảnh hưởng đến dịch vụ

### DL10_B34 — Bài 34: Địa lí ngành giao thông vận tải
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Vai trò, đặc điểm
  - 3. Tình hình phát triển và phân bố: các loại hình giao thông vận tải
  - 2. Các nhân tố ảnh hưởng đến sự phát triển và phân bố
  - 3. Tình hình phát triển và phân bố: xu hướng phát triển giao thông vận tải
- Ghi chú: SGK 3 mục; mục 3 chia a) Đường ô tô b) Đường sắt c) Đường hàng không d) Đường biển e) Đường sông, hồ. Thẻ 2/3 đảo thứ tự mục so với SGK.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ so sánh các loại hình vận tải; Bản đồ mạng lưới giao thông và đầu mối vận tải

### DL10_B35 — Bài 35: Địa lí ngành bưu chính viễn thông
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Vai trò, đặc điểm
  - 3. Tình hình phát triển và phân bố: ngành bưu chính
  - 3. Tình hình phát triển và phân bố: ngành viễn thông
  - 2. Các nhân tố ảnh hưởng đến sự phát triển và phân bố và 3. Tình hình phát triển và phân bố: xu hướng phát triển
- Ghi chú: SGK 3 mục; mục 3 không chia a/b (đoạn bưu chính, đoạn viễn thông).
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ cơ cấu ngành bưu chính viễn thông; Sơ đồ mạng lưới thông tin liên lạc

### DL10_B36 — Bài 36: Địa lí ngành du lịch
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Vai trò, đặc điểm
  - 2. Các nhân tố ảnh hưởng đến sự phát triển và phân bố
  - 3. Tình hình phát triển và phân bố: tình hình phát triển du lịch trên thế giới
  - 3. Tình hình phát triển và phân bố: phân bố du lịch trên thế giới
- Ghi chú: SGK 3 mục.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ các nhân tố ảnh hưởng đến du lịch; Bản đồ phân bố các trung tâm du lịch lớn trên thế giới

### DL10_B37 — Bài 37: Địa lí ngành thương mại và ngành tài chính ngân hàng
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - I. Thương mại: 1. Vai trò, đặc điểm
  - I. Thương mại: 2. Các nhân tố ảnh hưởng đến sự phát triển và phân bố và 3. Tình hình phát triển và phân bố
  - II. Tài chính ngân hàng: 1. Vai trò, đặc điểm
  - II. Tài chính ngân hàng: 2. Các nhân tố ảnh hưởng đến sự phát triển và phân bố và 3. Tình hình phát triển và phân bố
- Ghi chú: SGK chia I. Thương mại và II. Tài chính ngân hàng, mỗi phần 1/2/3 như trên.
- Hình/bảng thiếu trong kho sgk-lib (2): Hình 37; Sơ đồ so sánh vai trò thương mại và tài chính ngân hàng

### DL10_B38 — Bài 38: Thực hành: Viết báo cáo tìm hiểu về một ngành dịch vụ
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 2. Cách thức tiến hành: a) Chọn đề tài
  - 2. Cách thức tiến hành: b) Thu thập tài liệu và xử lí tài liệu
  - 2. Cách thức tiến hành: c) Viết báo cáo: viết báo cáo theo đề cương
  - 2. Cách thức tiến hành: c) Viết báo cáo: trình bày báo cáo
- Ghi chú: Bài thực hành có 1. Gợi ý một số nội dung, 2. Cách thức tiến hành (a/b/c).
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ các bước viết báo cáo địa lí; Bảng gợi ý nội dung báo cáo ngành dịch vụ

### DL10_B39 — Bài 39: Môi trường và tài nguyên thiên nhiên
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Môi trường: a) Khái niệm và đặc điểm
  - 1. Môi trường: b) Vai trò của môi trường
  - 2. Tài nguyên thiên nhiên: a) Khái niệm và đặc điểm
  - 2. Tài nguyên thiên nhiên: b) Vai trò của tài nguyên thiên nhiên
- Ghi chú: SGK 2 mục, mỗi mục a/b.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ ba loại môi trường sống của con người; Sơ đồ phân loại tài nguyên theo khả năng tái sinh

### DL10_B40 — Bài 40: Phát triển bền vững và tăng trưởng xanh
- Thẻ giảng 4: có số mục 4, không số 0, đổi so với bản cũ 4.
  - 1. Phát triển bền vững: a) Khái niệm
  - 1. Phát triển bền vững: b) Sự cần thiết phải phát triển bền vững
  - 2. Tăng trưởng xanh: a) Khái niệm
  - 2. Tăng trưởng xanh: b) Biểu hiện
- Ghi chú: SGK 2 mục, mỗi mục a/b.
- Hình/bảng thiếu trong kho sgk-lib (2): Sơ đồ ba trụ cột của phát triển bền vững; Sơ đồ biểu hiện của tăng trưởng xanh
