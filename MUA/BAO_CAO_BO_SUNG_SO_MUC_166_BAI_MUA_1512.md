# Báo cáo bổ sung số mục SGK cho thẻ giảng “Hỏi gia sư” — Mưa 166 bài (15/12/2026)

Giao việc Đạo diễn 13:13 ngày 15/12/2026. Làm SH11_B04 trước tiên, rồi rà đủ 166 bài CNNN 10–12 + Sinh học 10–12 (trừ SH11_B01 mẫu của Gió).

## Kết quả tổng

- Thẻ giảng/chốt ý: **908 thẻ / 166 bài**. Có số mục SGK (I./II./… kèm mục con khi thẻ chỉ một mục con): **781 thẻ**. Không đánh số đúng SGK (Mở đầu/Luyện tập/Vận dụng/Kết nối năng lực/Dừng lại và suy ngẫm + 3 thẻ tổng hợp không có mục riêng): **127 thẻ**.
- `anh_sgk` gắn cho thẻ giảng: **328 thẻ** (SH11_B04 soi ảnh thật SGK_LIB; các bài còn lại gắn từ ảnh thẻ mổ xẻ cùng bài khi khớp rõ từ khoá đề mục, ngưỡng ≥4 từ khoá). Chưa gắn **580 thẻ** — liệt kê từng thẻ ở mục cuối, không bịa ảnh.
- Trường hiển thị sửa/thêm: `giai_thich_tung_muc_sgk[].de_muc_sgk`, `giai_thich_tung_muc_sgk[].nhan_the_hien_thi` (dạng “Giảng kỹ mục I. …”), `giai_thich_tung_muc_sgk[].anh_sgk` + `anh_sgk_ghi_chu`; đồng bộ sang `the_goi_y_dong[nhom 1]` cùng thứ tự thẻ.
- Luật hash: script đối chiếu toàn bộ trường ngoài 4 trường hiển thị trên trước/sau — **giống hệt 166/166**, không đổi chữ đọc Thái Sơn/khoá hash.
- Thẻ chưa chắc tuyệt đối: **28 thẻ** (ranh giới gộp mục/thẻ tổng hợp/vênh chữ giữa nguồn) — liệt kê riêng dưới đây kèm căn cứ, số mục vẫn ghi ứng viên tốt nhất để Đạo diễn quyết.

## SH11_B04 — bài Thầy test 13:13 (làm trước)

- MUC_I: I. Khái quát về quang hợp: 1. Khái niệm về quang hợp; 2. Vai trò của quang hợp — chưa gắn ảnh (mục I.1–2 không có hình riêng trong kho).
- MUC_II: I. Khái quát về quang hợp: 3. Hệ sắc tố quang hợp — `sgk-lib/sinh/11/bai-4/hinh-x15.png` (sơ đồ carotenoid → diệp lục b → diệp lục a, soi ảnh thật).
- MUC_III: II. Quá trình quang hợp ở thực vật: 1. Pha sáng — `hinh-x02.png` (hai pha trong lục lạp).
- MUC_IV: II. Quá trình quang hợp ở thực vật: 2. Pha tối — `hinh-x11.png` (chu trình C3/Calvin đầy đủ).
- MUC_V: III. Ảnh hưởng của các yếu tố ngoại cảnh đến quang hợp — `hinh-x10.png` (đồ thị điểm bù/bão hoà CO2).
- MUC_VI: IV. Quang hợp và năng suất cây trồng — `hinh-x06.png` (nhà kính đèn LED).

## Thẻ chưa chắc — nhờ Đạo diễn liếc

- SH10_B01 MUC_IV: II. Các ngành nghề liên quan đến sinh học — căn cứ: hoc24/kenhhoctap ghi 'đến', VietJack lý thuyết ghi 'tới'; số II chắc
- SH10_B07 MUC_II: II. Cấu tạo tế bào nhân sơ: 1. Lông, roi và màng ngoài — căn cứ: VietJack lý thuyết ghi 'Cấu tạo tế bào nhân sơ', trang giải SGK ghi 'Cấu tạo của tế bào nhân sơ'; số II.1 chắc
- SH10_B07 MUC_III: II. Cấu tạo tế bào nhân sơ: 2. Thành tế bào và màng tế bào — căn cứ: VietJack lý thuyết Bài 7 KNTT: II.2; tên mục II còn biến thể có/không 'của'
- SH10_B07 MUC_IV: II. Cấu tạo tế bào nhân sơ: 3. Tế bào chất — căn cứ: VietJack lý thuyết Bài 7 KNTT: II.3; tên mục II còn biến thể có/không 'của'
- SH10_B07 MUC_V: II. Cấu tạo tế bào nhân sơ: 4. Vùng nhân — căn cứ: VietJack lý thuyết Bài 7 KNTT: II.4 (plasmid trong mục này); tên mục II còn biến thể
- SH10_B11 MUC_V: IV. Thu hoạch: Kết quả, giải thích, kết luận — căn cứ: VietJack: IV Thu hoạch; tiểu mục kết quả/giải thích là nội dung báo cáo, chưa xác minh là đề mục SGK
- SH10_B11 MUC_VI: IV. Thu hoạch: Báo cáo thực hành và trả lời câu hỏi — căn cứ: VietJack: IV Thu hoạch viết báo cáo; phần trả lời câu hỏi chưa xác minh đề mục riêng
- SH10_B15 MUC_I: I. Yêu cầu cần đạt — căn cứ: VietJack lý thuyết Bài 15: I Yêu cầu cần đạt, II Chuẩn bị, III Cách tiến hành, IV Thu hoạch; không thấy mục Nguyên lí riêng nên phần nguyên lí của thẻ chưa khớp đề mục
- SH10_B15 MUC_III: IV. Thu hoạch: Kết quả thí nghiệm phân tích ảnh hưởng của một số yếu tố đến hoạt tính của enzyme phân hủy protein — căn cứ: VietJack: IV Thu hoạch; tiểu mục kết quả là nội dung báo cáo, chưa xác minh là đề mục SGK
- SH10_B15 MUC_V: IV. Thu hoạch: Kết quả thí nghiệm kiểm tra hoạt tính thủy phân tinh bột của enzyme amylase — căn cứ: VietJack: IV Thu hoạch; tiểu mục kết quả chưa xác minh là đề mục SGK
- SH10_B15 MUC_VI: IV. Thu hoạch — căn cứ: VietJack: IV Thu hoạch viết báo cáo; phần trả lời câu hỏi chưa xác minh đề mục riêng
- SH10_B26 MUC_V: IV. Thu hoạch — căn cứ: Ứng viên IV.Thu hoạch theo trình tự I-II-III như Bài 23, nhưng vietjack ghi 'III. Thu hoạch' (trùng số, nghi lỗi gõ) và chưa thấy nguồn thứ hai ghi rõ IV nên chưa chắc
- SH11_B02 MUC_V: III.2–3. Dinh dưỡng nitrogen — 2. Nguồn cung cấp nitrogen cho thực vật; 3. Quá trình biến đổi nitrate và ammonium ở thực vật (a. Quá trình khử nitrate; b. Quá trình đồng hoá ammonium) — căn cứ: VietJack sinh-11-kn Bài 2: III. Dinh dưỡng nitrogen gồm 1. Vai trò của nitrogen, 2. Nguồn cung cấp nitrogen cho thực vật, 3. Quá trình biến đổi nitrate và ammonium ở thực vật (a/b); tiêu đề thẻ chỉ nêu phần 2–3 nhưng khoảng trang 15–17 chứa cả III.1
- SH11_B07 MUC_I: I. Yêu cầu cần đạt + III. Cách tiến hành — 1. Nguyên lí (mục đích thí nghiệm hạt nảy mầm thải CO2) — căn cứ: VietJack sinh-11-kn Bài 7: I. Yêu cầu cần đạt; III.1 Nguyên lí CO2 + nước vôi trong; 'Mục đích' còn là IV.1 trong mẫu báo cáo
- SH11_B07 MUC_VI: IV. Thu hoạch — 1. Mục đích; 2. Kết quả và giải thích; 3. Trả lời câu hỏi (biến thể hạt khô/hạt luộc chín và an toàn không phải đề mục SGK riêng) — căn cứ: VietJack sinh-11-kn Bài 7: IV gồm 1/2/3 như trên, không có đề mục biến thể hay an toàn
- SH11_B14 MUC_VI: Không có đề mục SGK riêng cho so sánh/vận dụng: tổng hợp từ I.1 (bảng đặc điểm cảm ứng ở thực vật/động vật) + II. CƠ CHẾ CẢM ỨNG Ở SINH VẬT + phần không đánh số LUYỆN TẬP VÀ VẬN DỤNG cuối bài — căn cứ: vietjack sinh-11-kn Bài 14 chỉ có I (1–2) và II; kenhgiaovien/tech12h bản Kết nối tri thức cho thấy sau II là LUYỆN TẬP VÀ VẬN DỤNG không đánh số
- SH11_B16 MUC_I: II. CHUẨN BỊ (1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật) + III. CÁCH TIẾN HÀNH — 1. Nguyên lí — căn cứ: vietjack sinh-11-kn Bài 16: I. YÊU CẦU CẦN ĐẠT; II. CHUẨN BỊ (1–3); III. CÁCH TIẾN HÀNH gồm 1. Nguyên lí, 2. Quy trình thí nghiệm (a–c), 3. Quan sát…; IV. THU HOẠCH; chưa rõ thẻ có gộp I hay không
- SH11_B20 MUC_IV: III.1. Khái niệm và vai trò của hormone thực vật + III.2a. Nhóm hormone kích thích sinh trưởng — căn cứ: vietjack.com/sinh-11-kn Bài 20 KNTT: III. Hormone thực vật gồm 1. Khái niệm/vai trò, 2. Các loại (a kích thích, b ức chế), 3. Tương quan, 4. Ứng dụng; thẻ chỉ nêu nhóm kích thích nên vị trí III.1 suy theo thứ tự
- SH11_B20 MUC_VI: IV. Phát triển ở thực vật có hoa (1. Quá trình phát triển; 2. Các nhân tố chi phối) + V. Ứng dụng hiểu biết về sinh trưởng và phát triển — căn cứ: vietjack.com/sinh-11-kn Bài 20 KNTT: sau III là IV rồi V; chưa rõ III.4 Ứng dụng của hormone thuộc thẻ này hay thẻ hormone trước
- SH11_B21 MUC_I: II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật) — căn cứ: vietjack.com/sinh-11-kn Bài 21 KNTT: I. Yêu cầu cần đạt, II. Chuẩn bị gồm 1–3, III. Cách tiến hành, IV. Thu hoạch; thẻ chỉ nêu chuẩn bị nên chưa rõ có gộp I hay không
- SH11_B22 MUC_II: II.2. Phát triển qua biến thái (a. Phát triển qua biến thái hoàn toàn; b. Phát triển qua biến thái không hoàn toàn), có thể kèm II.1. Phát triển không qua biến thái để đối chiếu — căn cứ: VietJack sinh-11-kn Bài 22 KNTT: II. Các hình thức phát triển gồm 1 không qua biến thái, 2a hoàn toàn, 2b không hoàn toàn; phụ đề thẻ chỉ nêu hai kiểu biến thái
- SH11_B22 MUC_III: I.2. Các giai đoạn sinh trưởng và phát triển (a. Giai đoạn phôi/thai ở người; b. Giai đoạn hậu phôi) + IV. Tuổi dậy thì — căn cứ: VietJack sinh-11-kn Bài 22 KNTT: hợp tử/thai nằm trong I.2a, dậy thì là mục IV riêng, không có mục riêng 'Phát triển ở người'
- SH11_B23 MUC_VI: IV. Thu hoạch (1. Mục đích; 3. Trả lời câu hỏi: a kiểu phát triển, b tiến hoá thích nghi) — thẻ tổng kết, không có mục riêng 'ý nghĩa' — căn cứ: VietJack sinh-11-kn Bài 23 KNTT: IV.1-3; ý giảm cạnh tranh thuộc IV.3b, trùng một phần MUC_V
- SH11_B24 MUC_IV: Không có mục riêng: tổng hợp từ I. Khái niệm sinh sản (phân loại vô tính) + II. Dấu hiệu đặc trưng (cột sinh sản vô tính) + IV. Các hình thức sinh sản ở sinh vật (nhánh vô tính) — căn cứ: VietJack sinh-11-kn Bài 24 KNTT chỉ có I, II, III, IV; vô tính được định nghĩa ở I, so sánh ở II, sơ đồ ở IV
- SH11_B24 MUC_V: Không có mục riêng: tổng hợp từ I. Khái niệm sinh sản (phân loại hữu tính) + II. Dấu hiệu đặc trưng (cột sinh sản hữu tính) + IV. Các hình thức sinh sản ở sinh vật (nhánh hữu tính) — căn cứ: VietJack sinh-11-kn Bài 24 KNTT chỉ có I, II, III, IV; hữu tính được định nghĩa ở I, so sánh ở II, sơ đồ ở IV
- SH11_B28 MUC_IV: II. Mối quan hệ giữa các quá trình sinh lí trong cơ thể động vật (phần mở đầu của mục II + các ví dụ không đánh số về tuần hoàn với hô hấp/bài tiết/tiêu hoá) — căn cứ: vietjack sinh-11-kn Bài 28: II không có tiểu mục đánh số, chỉ bullet ví dụ tuần hoàn-hô hấp, tuần hoàn-bài tiết, tiêu hoá-tuần hoàn; ranh giới với MUC_V chồng lấn
- SH11_B28 MUC_V: II. Mối quan hệ giữa các quá trình sinh lí trong cơ thể động vật (các ví dụ không đánh số: tuần hoàn-hô hấp, tuần hoàn-bài tiết, tiêu hoá-tuần hoàn) — căn cứ: vietjack sinh-11-kn Bài 28: ba bullet ví dụ trên đều qua máu/tuần hoàn, không tách thành tiểu mục riêng cho tiêu hoá-hô hấp-bài tiết
- SH11_B29 MUC_V: III. Sinh học cơ thể và các ngành trồng trọt, chăn nuôi, thú y + IV. Sinh học cơ thể và ngành lâm nghiệp (các đoạn không đánh số về nuôi cấy mô tế bào) + Dừng lại và suy ngẫm (không đánh số, câu hỏi công nghệ nuôi cấy mô tế bào/tính toàn năng) — căn cứ: vietjack sinh-11-kn Bài 29: nuôi cấy mô chỉ xuất hiện trong III và IV, không có mục V; kenhgiaovien (giáo án/đáp án KNTT Bài 29) xác nhận Dừng lại và suy ngẫm trang 185-186 hỏi nuôi cấy mô/tính toàn năng

## Chi tiết từng bài (đủ 166 bài)

### CNNN10_B01 — Bài 1: Giới thiệu về trồng trọt
- MUC_I: I. Vai trò và triển vọng của trồng trọt trong bối cảnh cách mạng công nghiệp 4.0 | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Một số thành tựu ứng dụng công nghệ cao trong trồng trọt ở Việt Nam | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: III. Một số thành tựu ứng dụng công nghệ cao trong trồng trọt trên thế giới | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: IV. Yêu cầu cơ bản với người lao động của một số ngành nghề phổ biến trong trồng trọt | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B02 — Bài 2: Cây trồng và các yếu tố chính trong trồng trọt
- MUC_I: I. Phân loại cây trồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Một số yếu tố chính trong trồng trọt | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B03 — Bài 3: Giới thiệu về đất trồng
- MUC_I: I. Khái niệm về đất trồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Các thành phần và vai trò cơ bản của đất trồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: III.1. Keo đất | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: III.2. Một số tính chất của đất trồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B04 — Bài 4: Sử dụng, cải tạo và bảo vệ đất trồng
- MUC_I: I.1. Chọn cây trồng phù hợp với từng loại đất | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.3. Canh tác bền vững | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II.1. Cải tạo đất chua | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II.2. Cải tạo đất mặn | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II.3. Cải tạo đất xám bạc màu | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B05 — Bài 5: Giá thể trồng cây
- MUC_I: I. Giới thiệu giá thể trồng cây | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II.1. Giá thể than bùn | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II.2. Giá thể mùn cưa | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II.3. Giá thể trấu hun | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II.4. Giá thể xơ dừa | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: III.1. Giá thể perlite | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VII: III.2. Giá thể gốm | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B06 — Bài 6: Thực hành: Xác định độ chua và độ mặn của đất
- MUC_I: I.1. Chuẩn bị xác định độ chua của đất | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.2. Các bước thực hành xác định độ chua của đất | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.3. Đánh giá kết quả độ chua của đất | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II.1. Chuẩn bị xác định độ mặn của đất | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II.2. Các bước thực hành xác định độ mặn của đất | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: II.3. Đánh giá kết quả độ mặn của đất | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B07 — Bài 7: Giới thiệu về phân bón
- MUC_I: I. Phân bón và vai trò của phân bón | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II.1. Phân bón hóa học | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II.2. Phân bón hữu cơ | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II.3. Phân bón vi sinh | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B08 — Bài 8: Sử dụng và bảo quản phân bón
- MUC_I: I. Sử dụng và bảo quản phân bón hoá học | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-8/hinh-x06.png
- MUC_II: II. Sử dụng và bảo quản phân bón hữu cơ | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-8/hinh-x04.png
- MUC_III: III. Sử dụng và bảo quản phân bón vi sinh | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-8/hinh-x06.png

### CNNN10_B09 — Bài 9: Ứng dụng công nghệ vi sinh trong sản xuất phân bón
- MUC_I: I. Sản xuất phân bón vi sinh | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-9/hinh-x06.png
- MUC_II: II.1. Phân bón vi sinh cố định đạm | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-9/hinh-x06.png
- MUC_III: II.2. Phân bón vi sinh chuyển hoá lân | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-9/hinh-x01.png
- MUC_IV: II.3. Phân bón vi sinh phân giải chất hữu cơ | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-9/hinh-x05.png

### CNNN10_B10 — Bài 10: Thực hành: Nhận biết một số loại phân bón hoá học
- MUC_I: I. Chuẩn bị | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II.1. Phân biệt nhóm phân bón hoà tan và nhóm phân bón ít hoặc không hoà tan | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-10/hinh-x09.png
- MUC_III: II.2. Phân biệt phân đạm và phân kali trong nhóm hoà tan | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-10/hinh-x09.png
- MUC_IV: II.3. Phân biệt một số loại phân đạm | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-10/hinh-x04.png
- MUC_V: II.4. Phân biệt một số loại phân kali | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-10/hinh-x07.png
- MUC_VI: III. Thu hoạch | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B11 — Bài 11: Khái niệm và vai trò của giống cây trồng
- MUC_I: I. Khái niệm giống cây trồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I. Ba loại giống: giống bản địa, giống nhập nội và giống lai | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II. Vai trò của giống cây trồng đối với năng suất và chất lượng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-11/hinh-11.5-7.png
- MUC_IV: II. Vai trò của giống cây trồng đối với khả năng kháng sâu, bệnh và chống chịu điều kiện bất lợi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-11/hinh-11.5-3.png
- MUC_V: II. Vai trò của giống cây trồng đối với việc tăng vụ và thay đổi cơ cấu cây trồng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-11/hinh-11.5.png
- MUC_VI: II. Vai trò của giống cây trồng đối với cơ giới hoá trong sản xuất | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B12 — Bài 12: Một số phương pháp chọn tạo giống cây trồng
- MUC_I: I. Chọn lọc hỗn hợp | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-12/hinh-12.1.png
- MUC_II: I. Chọn lọc cá thể | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II. Tạo giống thuần chủng bằng phương pháp lai | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-12/hinh-12.5-5.png
- MUC_IV: II. Tạo giống ưu thế lai | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-12/hinh-12.5-6.png
- MUC_V: II. Tạo giống bằng phương pháp gây đột biến | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-12/hinh-12.7.png
- MUC_VI: II. Tạo giống bằng công nghệ gene | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-12/hinh-12.9-2.png

### CNNN10_B13 — Bài 13: Nhân giống cây trồng
- MUC_I: I. Các cấp giống cây trồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Nhân giống hữu tính | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-13/hinh-x10.png
- MUC_III: II. Nhân giống vô tính: Giâm cành | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Nhân giống vô tính: Chiết cành | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II. Nhân giống vô tính: Ghép | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: II. Nhân giống vô tính: Nuôi cấy mô tế bào | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-13/hinh-x05.jpg

### CNNN10_B14 — Bài 14: Thực hành: Nhân giống cây ăn quả bằng phương pháp ghép
- MUC_I: I. Ghép đoạn cành: Chuẩn bị | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I. Ghép đoạn cành: Các bước thực hành (Bước 1–2) | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I. Ghép đoạn cành: Các bước thực hành (Bước 3–4) | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Ghép chữ T: Chuẩn bị | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II. Ghép chữ T: Các bước thực hành (Bước 1–2) | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: II. Ghép chữ T: Các bước thực hành (Bước 3–4) | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B15 — Bài 15: Sâu, bệnh hại cây trồng và ý nghĩa của việc phòng trừ
- MUC_I: I. Khái niệm sâu hại, bệnh hại — 1. Sâu hại | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I. Khái niệm sâu hại, bệnh hại — 2. Bệnh hại | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II. Tác hại của sâu, bệnh hại cây trồng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-15/hinh-15.3-2.jpg
- MUC_IV: III. Một số biện pháp phòng trừ — 1. Biện pháp canh tác; 2. Biện pháp cơ giới, vật lí | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Một số biện pháp phòng trừ — 3. Biện pháp sinh học; 4. Biện pháp hóa học; 5. Biện pháp quản lí dịch hại tổng hợp | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: IV. Ý nghĩa của việc phòng trừ sâu, bệnh hại cây trồng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-15/hinh-15.3-2.jpg

### CNNN10_B16 — Bài 16: Một số sâu hại cây trồng thường gặp và biện pháp phòng trừ
- MUC_I: I.1. Sâu tơ hại rau — a) Đặc điểm hình thái, sinh học | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.1. Sâu tơ hại rau — b) Đặc điểm gây hại; c) Biện pháp phòng trừ | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Rầy nâu hại lúa — a) Đặc điểm hình thái, sinh học; b) Đặc điểm gây hại | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: I.2. Rầy nâu hại lúa — c) Biện pháp phòng trừ | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: I.3. Sâu keo mùa thu — Đặc điểm hình thái, sinh học; gây hại và phòng trừ | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: I.4. Ruồi đục quả — Đặc điểm hình thái, sinh học; gây hại và phòng trừ | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B17 — Bài 17: Một số bệnh hại cây trồng thường gặp và biện pháp phòng trừ
- MUC_I: I.1. Bệnh thán thư — a) Tác nhân gây hại và đặc điểm nhận biết | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.1. Bệnh thán thư — b) Biện pháp phòng trừ | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Bệnh vàng lá greening (trên cây ăn quả có múi) — a) Tác nhân gây hại và đặc điểm nhận biết; b) Biện pháp phòng trừ | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-17/hinh-x02.png
- MUC_IV: I.3. Bệnh đạo ôn hại lúa — a) Tác nhân gây hại và đặc điểm nhận biết; b) Biện pháp phòng trừ | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-17/hinh-x04.png
- MUC_V: I.4. Bệnh héo xanh vi khuẩn — a) Tác nhân gây hại và đặc điểm nhận biết; b) Biện pháp phòng trừ | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-17/hinh-x03.png
- MUC_VI: II. Nhận biết một số bệnh hại cây trồng thường gặp — 1. Chuẩn bị; 2. Các bước thực hành; 3. Thực hành; 4. Đánh giá kết quả | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B18 — Bài 18: Ứng dụng công nghệ vi sinh trong phòng trừ sâu, bệnh hại cây trồng
- MUC_I: Mở đầu: Chế phẩm vi sinh vật trong phòng trừ sâu, bệnh hại là gì, gồm những loại nào | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-18/hinh-18.5-2.png
- MUC_II: I.1 + I.2. Chế phẩm vi khuẩn trừ sâu — Khái niệm và các bước sản xuất | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-18/hinh-18.1.png
- MUC_III: I.3. Chế phẩm vi khuẩn trừ sâu — Tác dụng và cách sử dụng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-18/hinh-18.1.png
- MUC_IV: II. Chế phẩm virus trừ sâu — Khái niệm, các bước sản xuất, tác dụng và cách sử dụng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-18/hinh-18.1-5.png
- MUC_V: III. Chế phẩm nấm trừ sâu, bệnh — Khái niệm, các bước sản xuất, tác dụng và cách sử dụng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-18/hinh-18.5-2.png
- MUC_VI: Luyện tập và Vận dụng — So sánh ba quy trình sản xuất; tác dụng ba loại chế phẩm; tình huống bạn An | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-18/hinh-18.1.png

### CNNN10_B19 — Bài 19: Quy trình trồng trọt và cơ giới hóa trong trồng trọt
- MUC_I: Mở đầu: Quy trình trồng trọt là gì, gồm những bước cơ bản nào | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-19/hinh-19.1.png
- MUC_II: I. Bước 1: Làm đất, bón phân lót | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I. Bước 2: Gieo hạt, trồng cây con | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-19/hinh-19.1-11.png
- MUC_IV: I. Bước 3 + Bước 4: Chăm sóc, phòng trừ sâu bệnh và Thu hoạch | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-19/hinh-19.1-7.png
- MUC_V: II. Cơ giới hóa trong trồng trọt — Khái niệm, vai trò và ứng dụng trong làm đất, gieo trồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: II. Cơ giới hóa trong chăm sóc, phòng trừ sâu bệnh, thu hoạch + Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-19/hinh-19.1-7.png

### CNNN10_B20 — Bài 20: Công nghệ cao trong thu hoạch và bảo quản sản phẩm trồng trọt
- MUC_I: Mở đầu: Thu hoạch, bảo quản sản phẩm trồng trọt nhằm mục đích gì | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-20/hinh-x03.png
- MUC_II: I. Một số ứng dụng công nghệ cao trong thu hoạch sản phẩm trồng trọt | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-20/hinh-x03.png
- MUC_III: II.1. Bảo quản bằng kho silo | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-20/hinh-x02.png
- MUC_IV: II.2. Bảo quản trong kho lạnh | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-20/hinh-x09.png
- MUC_V: II.3. Bảo quản bằng chiếu xạ + II.4. Bảo quản bằng khí quyển điều chỉnh | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-20/hinh-x01.png
- MUC_VI: II.5. Bảo quản bằng công nghệ plasma lạnh + Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-20/hinh-x04.png

### CNNN10_B21 — Bài 21: Chế biến sản phẩm trồng trọt
- MUC_I: Mở đầu: Tại sao phải chế biến sản phẩm trồng trọt | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-21/hinh-x10.png
- MUC_II: I. Mục đích của việc chế biến sản phẩm trồng trọt | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-21/hinh-x10.png
- MUC_III: II. Một số phương pháp chế biến thông thường | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: III.1. Công nghệ sấy lạnh | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III.2. Công nghệ xử lí bằng áp suất cao + III.3. Công nghệ chiên chân không | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-21/hinh-x08.png
- MUC_VI: IV. Thực hành chế biến xirô từ quả + Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B22 — Bài 22: Dự án trồng hoa trong chậu
- MUC_I: Mở đầu: Mục tiêu bài học dự án trồng hoa trong chậu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.1. Thu thập thông tin | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Lựa chọn đối tượng, dụng cụ và thiết bị + I.3. Tính toán chi phí | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: I.4. Báo cáo | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II.1. Chuẩn bị + II.2.a. Gieo trồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: II.2.b. Chăm sóc + II.3. Đánh giá + Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B23 — Bài 23: Giới thiệu về trồng trọt công nghệ cao
- MUC_I: Mở đầu: Mục tiêu bài học trồng trọt công nghệ cao | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I. Trồng trọt công nghệ cao | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II.1. Ưu điểm của trồng trọt công nghệ cao | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II.2. Hạn chế của trồng trọt công nghệ cao | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Thực trạng phát triển nông nghiệp công nghệ cao ở Việt Nam | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập + Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B24 — Bài 24: Một số công nghệ cao trong trồng trọt
- MUC_I: Mở đầu: Mục tiêu bài học một số công nghệ cao trong trồng trọt | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I. Công nghệ nhà kính | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Một số mô hình nhà kính phổ biến | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-24/hinh-24.6-3.png
- MUC_IV: II. Công nghệ tưới nước tự động, tiết kiệm | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-24/hinh-24.4.png
- MUC_V: III. Ứng dụng công nghệ Internet kết nối vạn vật trong trồng trọt | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập + Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B25 — Bài 25: Công nghệ trồng cây không dùng đất
- MUC_I: Mở đầu: Mục tiêu bài học công nghệ trồng cây không dùng đất | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-25/hinh-25.1-3.png
- MUC_II: I. Khái niệm và cơ sở khoa học của kĩ thuật trồng cây không dùng đất | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-25/hinh-25.1-3.png
- MUC_III: I.2.b. Giá thể trồng cây không dùng đất | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-25/hinh-25.1-3.png
- MUC_IV: II.1. Kĩ thuật thuỷ canh | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II.2. Kĩ thuật khí canh | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: III. Thực hành trồng cây không dùng đất + Vận dụng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-25/hinh-25.1-3.png

### CNNN10_B26 — Bài 26: Sự cần thiết phải bảo vệ môi trường trong trồng trọt
- MUC_I: Mở đầu: Mục tiêu bài học sự cần thiết phải bảo vệ môi trường trong trồng trọt | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-26/hinh-26.1.png
- MUC_II: I. Khái niệm và hiện trạng ô nhiễm môi trường trong trồng trọt | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-26/hinh-26.1.png
- MUC_III: II. Một số nguyên nhân gây ô nhiễm môi trường trong trồng trọt | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-26/hinh-26.1.png
- MUC_IV: III. Một số ảnh hưởng của ô nhiễm môi trường trong trồng trọt | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-26/hinh-26.2-2.png
- MUC_V: IV. Một số biện pháp hạn chế ô nhiễm môi trường trong trồng trọt | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-26/hinh-26.1.png
- MUC_VI: Luyện tập và Vận dụng trang 136 | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B27 — Bài 27: Ứng dụng công nghệ vi sinh trong bảo vệ môi trường và xử lí chất thải trồng trọt
- MUC_I: Mở đầu: Vì sao phải xử lí chất thải trồng trọt? | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-27/hinh-27.2-4.png
- MUC_II: I. Sản xuất phân bón hữu cơ vi sinh từ chất thải trồng trọt | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-27/hinh-27.2-4.png
- MUC_III: II. Sản xuất thức ăn ủ chua cho trâu, bò từ chất thải trồng trọt | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-27/hinh-27.3-2.png
- MUC_IV: III. Ứng dụng công nghệ vi sinh trong bảo vệ môi trường trong trồng trọt | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: Luyện tập trang 139 | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Vận dụng trang 139 | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN10_B28 — Bài 28: Thực hành: Sử dụng rơm, rạ để trồng nấm rơm
- MUC_I: Mở đầu: Vì sao dùng rơm, rạ để trồng nấm rơm? | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: 1. Chuẩn bị: Dụng cụ và nguyên vật liệu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: 2. Các bước thực hành: Bước 1 Xử lí nguyên liệu và Bước 2 Đóng mô và cấy giống | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-28/hinh-x05.png
- MUC_IV: 2. Các bước thực hành: Bước 3 Chăm sóc mô nấm và Bước 4 Thu hoạch nấm | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/10/bai-28/hinh-x04.png
- MUC_V: 3. Thực hành theo nhóm | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: 4. Đánh giá kết quả thực hành | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B01 — Bài 1: Vai trò và triển vọng của chăn nuôi
- MUC_I: Mở đầu: Chăn nuôi trong đời sống con người | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I. Vai trò của chăn nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-1/hinh-x09.png
- MUC_III: II. Thành tựu trong công tác giống và nuôi dưỡng, chăm sóc vật nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-1/hinh-x08.jpg
- MUC_IV: II. Thành tựu trong xử lí chất thải và bảo vệ môi trường | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Triển vọng của chăn nuôi trong bối cảnh cách mạng công nghiệp 4.0 | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: IV. Yêu cầu cơ bản đối với người lao động trong chăn nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B02 — Bài 2: Vật nuôi và phương thức chăn nuôi
- MUC_I: Mở đầu: Vật nuôi được phân loại như thế nào | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I. Phân loại vật nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II. Chăn thả tự do | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Chăn nuôi công nghiệp và chăn nuôi bán công nghiệp | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-2/hinh-x04.png
- MUC_V: III. Xu hướng phát triển của chăn nuôi ở Việt Nam và trên thế giới | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập – Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN11_B03 — Bài 3: Khái niệm, vai trò của giống trong chăn nuôi
- MUC_I: Mở đầu: Bốn giống gà trong Hình 3.1 | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I.1. Khái niệm giống vật nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Điều kiện để công nhận giống vật nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-3/hinh-3.2-5.png
- MUC_IV: II. Vai trò của giống đối với năng suất chăn nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II. Vai trò của giống đối với chất lượng sản phẩm chăn nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-3/hinh-3.2-4.png
- MUC_VI: Luyện tập – Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN11_B04 — Bài 4: Chọn giống vật nuôi
- MUC_I: Mở đầu: Chọn giống vật nuôi là gì? | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I. Khái niệm chọn giống vật nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II. Các chỉ tiêu cơ bản — Ngoại hình và thể chất | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Sinh trưởng, phát dục và khả năng sản xuất | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-4/hinh-4.1-2.png
- MUC_V: III. Các phương pháp chọn giống vật nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập – Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN11_B05 — Bài 5: Nhân giống vật nuôi
- MUC_I: Mở đầu: Nhân giống vật nuôi là gì? | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I. Khái niệm nhân giống thuần chủng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-5/hinh-5.1.png
- MUC_III: I. Mục đích và đối tượng áp dụng nhân giống thuần chủng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-5/hinh-5.1.png
- MUC_IV: II. Khái niệm lai giống | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II. Các phương pháp lai giống — Lai kinh tế và lai cải tạo | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-5/hinh-5.3-5.png
- MUC_VI: II. Lai gây thành, lai xa | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B06 — Bài 6: Ứng dụng công nghệ sinh học trong chọn và nhân giống vật nuôi
- MUC_I: Mở đầu: Chọn và nhân giống vật nuôi là gì? | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I. Công nghệ cấy truyền phôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I. Các bước cấy truyền phôi và tiêu chí bò cho phôi, bò nhận phôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-6/hinh-6.1-2.png
- MUC_IV: II. Công nghệ thụ tinh trong ống nghiệm | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Xác định giới tính phôi ở vật nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-6/hinh-6.2.png
- MUC_VI: IV. Ứng dụng chỉ thị phân tử trong chọn giống | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-6/hinh-6.3.png

### CNNN11_B07 — Bài 7: Thức ăn và nhu cầu dinh dưỡng của vật nuôi
- MUC_I: Mở đầu: Thức ăn chăn nuôi là gì? | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I. Khái niệm, các loại và vai trò của thức ăn chăn nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-7/hinh-7.2-2.png
- MUC_III: I. Thành phần dinh dưỡng và vai trò các nhóm thức ăn | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-7/hinh-7.2-2.png
- MUC_IV: II. Nhu cầu dinh dưỡng của vật nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-7/hinh-7.2-4.png
- MUC_V: III. Tiêu chuẩn ăn của vật nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: IV. Khẩu phần ăn, nguyên tắc lập khẩu phần | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B08 — Bài 8: Sản xuất và chế biến thức ăn chăn nuôi
- MUC_I: Mở đầu: Các phương pháp sản xuất, chế biến thức ăn chăn nuôi | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/11/bai-8/hinh-8.10-3.png
- MUC_II: I. Phương pháp sản xuất thức ăn truyền thống | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I. Sản xuất thức ăn hỗn hợp hoàn chỉnh dạng bột và dạng viên | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-8/hinh-8.3-4.png
- MUC_IV: II. Phương pháp chế biến vật lí và hóa học | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II. Phương pháp chế biến bằng vi sinh vật | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-8/hinh-8.10-3.png
- MUC_VI: III. Ứng dụng công nghệ cao | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B09 — Bài 9: Bảo quản thức ăn chăn nuôi
- MUC_I: Mở đầu: Mục đích và các phương pháp bảo quản thức ăn chăn nuôi | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/11/bai-9/hinh-9.3-2.png
- MUC_II: I. Khái niệm và ý nghĩa của bảo quản thức ăn chăn nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-9/hinh-9.4-3.png
- MUC_III: II.1 Bảo quản thức ăn chăn nuôi trong kho | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-9/hinh-9.4-2.png
- MUC_IV: II.2 Bảo quản thức ăn chăn nuôi bằng phương pháp làm khô | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-9/hinh-9.3-2.png
- MUC_V: II.3a Sử dụng chất bảo quản có nguồn gốc sinh học | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: II.3b Bảo quản thức ăn bằng silo | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-9/hinh-9.4-3.png

### CNNN11_B10 — Bài 10: Thực hành: Chế biến, bảo quản thức ăn cho vật nuôi
- MUC_I: Mở đầu: Cách chế biến, bảo quản thức ăn cho vật nuôi và những vấn đề cần chú ý | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I. Chế biến thức ăn giàu tinh bột bằng phương pháp lên men — chuẩn bị nguyên liệu và chế phẩm vi sinh (Bước 1–2) | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-10/hinh-x03.png
- MUC_III: I. Chế biến thức ăn giàu tinh bột bằng phương pháp lên men — phối trộn, làm ẩm và ủ (Bước 3–5) | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-10/hinh-x03.png
- MUC_IV: I. Đánh giá sản phẩm lên men và thực hành ủ một ki-lô-gam nguyên liệu (Bước 6) | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-10/hinh-x03.png
- MUC_V: II. Chế biến và bảo quản thức ăn thô, xanh bằng phương pháp ủ chua — sơ chế và phối trộn nguyên liệu (Bước 1–2) | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-10/hinh-x03.png
- MUC_VI: II. Ủ chua — ủ kín, sử dụng, bảo quản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-10/hinh-x01.png

### CNNN11_B11 — Bài 11: Vai trò của phòng, trị bệnh trong chăn nuôi
- MUC_I: Mở đầu: Bệnh ở vật nuôi là gì? Tác hại của bệnh và vai trò của phòng, trị bệnh | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I.1 Khái niệm bệnh — một số bệnh phổ biến, nguyên nhân và biểu hiện chung | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2 Vai trò của phòng, trị bệnh đối với vật nuôi — bảo vệ vật nuôi và tăng sức đề kháng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: I.2 Vai trò đối với hiệu quả chăn nuôi, sức khỏe con người và môi trường | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II. Biện pháp an toàn cho người, vật nuôi và môi trường trong chăn nuôi nông hộ | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-11/hinh-11.1.png
- MUC_VI: II. Biện pháp an toàn trong chăn nuôi trang trại | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-11/hinh-11.1.png

### CNNN11_B12 — Bài 12: Một số bệnh phổ biến ở lợn và biện pháp phòng, trị bệnh
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.1 Đặc điểm và nguyên nhân gây bệnh dịch tả lợn cổ điển | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2 Biện pháp phòng, trị bệnh dịch tả lợn cổ điển | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Bệnh tai xanh | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Bệnh tụ huyết trùng lợn | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập, Vận dụng và Kết nối năng lực | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B13 — Bài 13: Một số bệnh phổ biến ở gia cầm và biện pháp phòng, trị bệnh
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.1 Đặc điểm và nguyên nhân gây bệnh Newcastle ở gia cầm | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2 Biện pháp phòng, trị bệnh Newcastle ở gia cầm | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Bệnh cúm gia cầm | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Bệnh tụ huyết trùng gia cầm | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập, Vận dụng và Kết nối năng lực | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B14 — Bài 14: Một số bệnh phổ biến ở trâu, bò và biện pháp phòng, trị bệnh
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.1 Đặc điểm và nguyên nhân gây bệnh lở mồm, long móng ở trâu, bò | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-14/hinh-x02.png
- MUC_III: I.2 Biện pháp phòng, trị bệnh lở mồm, long móng ở trâu, bò | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-14/hinh-x02.png
- MUC_IV: II.1 Đặc điểm và nguyên nhân gây bệnh tụ huyết trùng ở trâu, bò | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II.2 Biện pháp phòng, trị bệnh tụ huyết trùng ở trâu, bò | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B15 — Bài 15: Ứng dụng công nghệ sinh học trong phòng, trị bệnh cho vật nuôi
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.1 Quy trình sản xuất vaccine DNA tái tổ hợp | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-15/hinh-15.1.png
- MUC_III: I.2 Ưu điểm của vaccine DNA tái tổ hợp | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-15/hinh-15.1.png
- MUC_IV: II. Các bước phát hiện sớm virus gây bệnh ở vật nuôi | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/11/bai-15/hinh-15.3.png
- MUC_V: II. Ý nghĩa của việc phát hiện sớm virus gây bệnh ở vật nuôi | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/11/bai-15/hinh-15.3.png
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-15/hinh-15.3.png

### CNNN11_B16 — Bài 16: Chuồng nuôi và biện pháp vệ sinh trong chăn nuôi
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.1 Một số yêu cầu chung về chuồng nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2 Các kiểu chuồng nuôi phổ biến | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: I.3 Một số yêu cầu chuồng hở cho các vật nuôi phổ biến | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II. Biện pháp đảm bảo vệ sinh chuồng nuôi và bảo vệ môi trường trong chăn nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B17 — Bài 17: Nuôi dưỡng và chăm sóc vật nuôi
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I. Quy trình nuôi dưỡng và chăm sóc gà đẻ trứng, chuồng nuôi và thức ăn | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_III: I. Cách chăm sóc gà đẻ trứng và chế biến thức ăn bổ sung canxi | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/11/bai-17/hinh-x06.png
- MUC_IV: II. Quy trình nuôi dưỡng và chăm sóc lợn thịt | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Quy trình nuôi dưỡng và chăm sóc bò sữa | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B18 — Bài 18: Chăn nuôi theo tiêu chuẩn VietGAP
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I. Khái niệm chăn nuôi theo tiêu chuẩn VietGAP | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/11/bai-18/hinh-18.1.png
- MUC_III: I. Lợi ích của chăn nuôi theo tiêu chuẩn VietGAP | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/11/bai-18/hinh-18.1.png
- MUC_IV: II. Quy trình chăn nuôi VietGAP, bước 1 đến bước 3 | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_V: II. Quy trình chăn nuôi VietGAP, bước 4 đến bước 7 | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B19 — Bài 19: Chăn nuôi công nghệ cao
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-19/hinh-19.1-2.png
- MUC_II: I. Khái niệm chăn nuôi công nghệ cao | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-19/hinh-19.1-2.png
- MUC_III: II.1. Mô hình chăn nuôi gà đẻ thu trứng tự động | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II.2. Mô hình sử dụng robot trong chăn nuôi bò | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II.3. Mô hình chăn nuôi lợn gắn chip | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-19/hinh-19.2.png
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B20 — Bài 20: Bảo quản và chế biến sản phẩm chăn nuôi
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-20/hinh-20.1.png
- MUC_II: I.1. Khái niệm và vai trò của bảo quản sản phẩm chăn nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2a. Công nghệ bảo quản lạnh | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_IV: I.2b. Công nghệ xử lí nhiệt độ cao: thanh trùng và tiệt trùng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_V: II.1. Vai trò của chế biến và công nghệ sản xuất thịt hộp | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-20/hinh-20.6-3.png
- MUC_VI: II.2b. Sữa lên men và Luyện tập, Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN11_B21 — Bài 21: Sự cần thiết bảo vệ môi trường trong chăn nuôi
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-21/hinh-x04.png
- MUC_II: I.1. Chất thải chăn nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-21/hinh-x04.png
- MUC_III: I.2. Xác vật nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Ảnh hưởng của ô nhiễm môi trường trong chăn nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-21/hinh-x04.png
- MUC_V: III. Một số biện pháp hạn chế ô nhiễm môi trường chăn nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-21/hinh-x04.png
- MUC_VI: Kết nối năng lực, Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN11_B22 — Bài 22: Xử lí chất thải chăn nuôi
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I.1. Khí sinh học và hố sinh học | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Ủ phân compost | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: I.3. Xử lí nhiệt, I.4. Lọc khí thải và khí nhà kính | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_V: II. Công nghệ sinh học trong bảo vệ môi trường chăn nuôi | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/11/bai-22/hinh-22.1-2.png
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN12_B01 — Bài 1: Vai trò và triển vọng của lâm nghiệp
- MUC_I: Mở đầu: Vai trò và triển vọng của lâm nghiệp | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I.1. Vai trò của lâm nghiệp đối với đời sống con người | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Vai trò của lâm nghiệp đối với môi trường | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-1/hinh-1.1-2.png
- MUC_IV: II. Triển vọng của lâm nghiệp | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Đặc trưng sản xuất lâm nghiệp và IV. Yêu cầu với người lao động | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B02 — Bài 2: Các hoạt động lâm nghiệp cơ bản và nguyên nhân chủ yếu làm suy thoái tài nguyên rừng
- MUC_I: Mở đầu: Các hoạt động lâm nghiệp cơ bản và nguyên nhân suy thoái rừng | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-2/hinh-2.2-2.jpg
- MUC_II: I. Một số hoạt động lâm nghiệp cơ bản | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II.1. Một số nguyên nhân chủ yếu làm suy thoái tài nguyên rừng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-2/hinh-2.2-2.jpg
- MUC_IV: II.2. Một số giải pháp chủ yếu khắc phục suy thoái tài nguyên rừng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-2/hinh-2.2-3.jpg
- MUC_V: Luyện tập 1 và Luyện tập 2 | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B03 — Bài 3: Vai trò, nhiệm vụ của trồng rừng và chăm sóc rừng
- MUC_I: Mở đầu: Trồng và chăm sóc rừng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I.1. Vai trò của trồng rừng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-3/hinh-3.2.jpg
- MUC_III: I.2. Vai trò của chăm sóc rừng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Nhiệm vụ của trồng rừng và chăm sóc rừng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Luyện tập 1 và Luyện tập 2 | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: IV. Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B04 — Bài 4: Quy luật sinh trưởng và phát triển của cây rừng
- MUC_I: Mở đầu: Sinh trưởng của cây rừng | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-4/hinh-4.1.png
- MUC_II: I. Khái niệm sinh trưởng và phát triển của cây rừng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-4/hinh-4.2-2.jpg
- MUC_III: II.1. Giai đoạn non và giai đoạn gần thành thục | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II.2. Giai đoạn thành thục và giai đoạn già cỗi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Luyện tập 1 và Luyện tập 2 | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: IV. Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B05 — Bài 5: Kĩ thuật trồng và chăm sóc rừng
- MUC_I: Mở đầu: Trồng rừng vào thời gian nào, đúng kĩ thuật là gì | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I.1. Thời vụ trồng rừng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Kĩ thuật trồng rừng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Chăm sóc rừng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Luyện tập 1, Luyện tập 2 và Luyện tập 3 | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: IV. Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B06 — Bài 6: Ý nghĩa, nhiệm vụ, thực trạng của việc bảo vệ và khai thác rừng
- MUC_I: Mở đầu: Thực trạng bảo vệ và khai thác rừng ở nước ta | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I. Ý nghĩa của việc bảo vệ và khai thác rừng bền vững | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II. Nhiệm vụ của bảo vệ và khai thác rừng bền vững | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: III. Thực trạng trồng, chăm sóc, bảo vệ và khai thác rừng ở nước ta | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Luyện tập 1 và Luyện tập 2 | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: IV. Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B07 — Bài 7: Biện pháp bảo vệ và khai thác tài nguyên rừng
- MUC_I: Mở đầu: Khai thác tài nguyên rừng | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-7/hinh-7.1.png
- MUC_II: I. Một số biện pháp bảo vệ tài nguyên rừng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-7/hinh-7.2-2.jpg
- MUC_III: II. Một số phương thức khai thác tài nguyên rừng phổ biến | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-7/hinh-7.1.png
- MUC_IV: Kết nối năng lực: Vì sao không khai thác trắng ở nơi dốc cao, mưa nhiều | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_V: III. Luyện tập 1 và Luyện tập 2 | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: IV. Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B08 — Bài 8: Vai trò và triển vọng của thuỷ sản
- MUC_I: Mở đầu: Thuỷ sản ngoài chế biến còn vai trò gì? | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-8/hinh-8.1.png
- MUC_II: I. Vai trò của thuỷ sản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-8/hinh-8.2.jpg
- MUC_III: II. Triển vọng và xu hướng phát triển thuỷ sản | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: III. Yêu cầu cơ bản đối với người lao động | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: Kết nối năng lực và Luyện tập: Xu hướng phát triển thuỷ sản | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: IV. Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B09 — Bài 9: Các nhóm thuỷ sản và một số phương thức nuôi phổ biến
- MUC_I: Mở đầu: Thuỷ sản gồm những nhóm nào? | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I.1. Phân loại thuỷ sản theo nguồn gốc | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Phân loại thuỷ sản theo đặc tính sinh vật học | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Một số phương thức nuôi thuỷ sản ở Việt Nam | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: Luyện tập: Phân loại thuỷ sản và phương thức nuôi | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: IV. Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B10 — Bài 10: Giới thiệu về môi trường nuôi thuỷ sản
- MUC_I: Mở đầu: Môi trường nuôi thuỷ sản là gì? | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-10/hinh-10.1-5.png
- MUC_II: I.1. Yêu cầu thuỷ lí | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Yêu cầu thuỷ hoá | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: I.3. Yêu cầu thuỷ sinh | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II. Các yếu tố ảnh hưởng đến môi trường nuôi thuỷ sản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-10/hinh-10.1-5.png
- MUC_VI: III–IV. Luyện tập và Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B11 — Bài 11: Quản lí môi trường nuôi thuỷ sản
- MUC_I: Mở đầu: Vì sao phải quản lí môi trường nuôi thuỷ sản? | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-11/hinh-11.1-8.png
- MUC_II: I. Vai trò của việc quản lí môi trường nuôi thuỷ sản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-11/hinh-11.1-8.png
- MUC_III: II.1. Quản lí nguồn nước trước khi nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II.2. Quản lí nguồn nước trong quá trình nuôi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II.3 và III. Quản lí nguồn nước sau khi nuôi và xác định chỉ tiêu | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B12 — Bài 12: Biện pháp xử lí môi trường nuôi thuỷ sản
- MUC_I: Mở đầu: Ngoài hệ thực vật, còn biện pháp nào xử lí môi trường nuôi thuỷ sản? | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-12/hinh-12.1.png
- MUC_II: I.1. Xử lí nước trước khi nuôi thuỷ sản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-12/hinh-12.3.jpg
- MUC_III: I.2. Xử lí nước sau khi thu hoạch thuỷ sản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-12/hinh-12.3.jpg
- MUC_IV: II.1 và II.2. Công nghệ sinh học xử lí chất thải hữu cơ và khí độc | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_V: II.3 và Kết nối năng lực: Công nghệ sinh học xử lí vi sinh vật gây hại | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B13 — Bài 13: Vai trò của giống thuỷ sản
- MUC_I: Mở đầu: Giống thuỷ sản là gì? Chúng có vai trò như thế nào? | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I.1. Khái niệm giống thuỷ sản | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Yêu cầu về con giống thương phẩm | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II.1 và Kết nối năng lực: Giống quyết định năng suất nuôi thuỷ sản | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_V: II.2 và Kết nối năng lực: Giống quy định chất lượng sản phẩm thuỷ sản | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B14 — Bài 14: Sinh sản của cá và tôm
- MUC_I: Mở đầu: Cá và tôm thường sinh sản vào mùa nào trong năm? | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_II: I.1. Đặc điểm sinh sản của cá | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2 và Kết nối năng lực: Đặc điểm sinh sản của tôm | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_IV: II.1. Kĩ thuật ương nuôi cá giống | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II.2. Kĩ thuật ương nuôi tôm giống trong bể | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B15 — Bài 15: Ứng dụng công nghệ sinh học trong chọn và nhân giống thuỷ sản
- MUC_I: Mở đầu: Những kĩ thuật nào của công nghệ sinh học đang được ứng dụng trong chọn và nhân giống thuỷ sản? | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-15/hinh-15.1-2.png
- MUC_II: I. Ứng dụng chỉ thị phân tử trong chọn giống thuỷ sản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-15/hinh-15.1-2.png
- MUC_III: II.1. Sử dụng các chất kích thích sinh sản | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II.2. Điều khiển giới tính động vật thuỷ sản | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II.3. Bảo quản lạnh tinh trùng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-15/hinh-15.1.png
- MUC_VI: Luyện tập và Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B16 — Bài 16: Thức ăn thuỷ sản
- MUC_I: Mở đầu: Thức ăn thuỷ sản được chia thành mấy nhóm? Thức ăn trong Hình 16.1 thuộc nhóm nào? | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-16/hinh-16.3-3.png
- MUC_II: I.1. Khái niệm thức ăn thuỷ sản | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I.2. Thành phần dinh dưỡng trong thức ăn thuỷ sản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-16/hinh-16.3-3.png
- MUC_IV: II. Vai trò của thức ăn hỗn hợp và chất bổ sung | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_V: II. Vai trò của thức ăn tươi sống và nguyên liệu | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B17 — Bài 17: Phương pháp bảo quản và chế biến thức ăn thuỷ sản
- MUC_I: Mở đầu: Phương pháp bảo quản thức ăn thuỷ sản trong Hình 17.1 phù hợp để bảo quản nhóm thức ăn nào? Phương pháp này có những ưu và nhược điểm gì? | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-17/hinh-17.1.png
- MUC_II: I. Bảo quản thức ăn hỗn hợp và chất bổ sung | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-17/hinh-17.1-2.png
- MUC_III: I. Bảo quản thức ăn tươi sống và nguyên liệu | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_IV: II.1. Chế biến thức ăn thủ công | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-17/hinh-17.4-3.png
- MUC_V: II.2. Chế biến thức ăn công nghiệp | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-17/hinh-17.4-4.png
- MUC_VI: III. Bảo quản, chế biến thức ăn thuỷ sản ở quy mô nhỏ và Luyện tập, Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-17/hinh-17.1.png

### CNNN12_B18 — Bài 18: Ứng dụng công nghệ sinh học trong bảo quản, chế biến thức ăn thuỷ sản
- MUC_I: Mở đầu: Công nghệ sinh học có vai trò như thế nào trong chế biến thức ăn giàu lysine (Hình 18.1)? Việc ứng dụng công nghệ sinh học trong bảo quản và chế biến thức ăn thuỷ sản nhằm mục đích gì? | nguồn: tieu-de-muc-da-co-so | anh_sgk: sgk-lib/cnnn/12/bai-18/hinh-18.1.png
- MUC_II: I.1. Chế biến thức ăn thuỷ sản giàu lysine từ phế phụ phẩm cá tra | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-18/hinh-18.2.png
- MUC_III: I.2. Công nghệ lên men khô đậu nành | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-18/hinh-18.2-2.png
- MUC_IV: II. Ứng dụng công nghệ sinh học trong bảo quản thức ăn thuỷ sản | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: Luyện tập 1 và 2 | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn
- MUC_VI: Vận dụng | nguồn: tieu-de-muc-da-co-so | anh_sgk: chưa gắn

### CNNN12_B19 — Bài 19: Công nghệ nuôi một số loài thuỷ sản phổ biến ở Việt Nam
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-19/hinh-19.1-11.png
- MUC_II: I. Nuôi cá rô phi trong lồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I. Nuôi cá rô phi trong lồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Kĩ thuật nuôi tôm thẻ chân trắng trong ao | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: III. Kĩ thuật nuôi ngao Bến Tre ngoài bãi triều | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN12_B20 — Bài 20: Nuôi thuỷ sản theo tiêu chuẩn VietGAP
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-20/hinh-20.2-3.png
- MUC_II: I. Khái niệm và lợi ích của nuôi trồng thuỷ sản theo tiêu chuẩn VietGAP | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-20/hinh-20.2-3.png
- MUC_III: II. Quy trình nuôi thuỷ sản theo tiêu chuẩn VietGAP | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-20/hinh-20.1.png
- MUC_IV: II. Quy trình nuôi thuỷ sản theo tiêu chuẩn VietGAP | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-20/hinh-20.1.png
- MUC_V: II. Quy trình nuôi thuỷ sản theo tiêu chuẩn VietGAP | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-20/hinh-20.1.png
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN12_B21 — Bài 21: Một số ứng dụng công nghệ cao trong nuôi thuỷ sản
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-21/hinh-21.1.png
- MUC_II: I. Khái niệm và ưu, nhược điểm của công nghệ nuôi thuỷ sản tuần hoàn | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-21/hinh-21.1.png
- MUC_III: I. Thành phần và nguyên lí hoạt động của hệ thống nuôi thuỷ sản tuần hoàn | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-21/hinh-21.2-4.png
- MUC_IV: I. Ứng dụng của công nghệ nuôi thuỷ sản tuần hoàn và khái niệm công nghệ Biofloc | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-21/hinh-21.2.png
- MUC_V: II. Ưu, nhược điểm và ứng dụng của công nghệ Biofloc trong nuôi trồng thuỷ sản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-21/hinh-21.2.png
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN12_B22 — Bài 22: Bảo quản và chế biến sản phẩm thuỷ sản
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I. Một số phương pháp bảo quản thuỷ sản phổ biến | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: I. Ứng dụng công nghệ cao trong bảo quản thuỷ sản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-22/hinh-22.4.jpg
- MUC_IV: II. Một số phương pháp chế biến thuỷ sản phổ biến | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II. Ứng dụng công nghệ cao trong chế biến thuỷ sản | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-22/hinh-22.4.jpg
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN12_B23 — Bài 23: Vai trò của phòng, trị bệnh thuỷ sản
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: I. Khái niệm bệnh thủy sản | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: II. Vai trò của phòng, trị bệnh đối với các loài thủy sản | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: II. Vai trò của phòng, trị bệnh đối với hiệu quả nuôi trồng thủy sản | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: II. Vai trò của phòng, trị bệnh thủy sản đối với môi trường sinh thái | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN12_B24 — Bài 24: Một số bệnh thuỷ sản phổ biến và biện pháp phòng, trị
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-24/hinh-24.1-2.png
- MUC_II: I–IV. Đặc điểm và nguyên nhân gây bệnh (1. của từng bệnh: I. Bệnh lồi mắt ở cá rô phi, II. Bệnh gan thận mủ trên cá tra, III. Bệnh hoại tử thần kinh (VNN), IV. Bệnh đốm trắng trên tôm) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-24/hinh-24.1-7.png
- MUC_III: I. Bệnh lồi mắt ở cá rô phi; II. Bệnh gan thận mủ trên cá tra; III. Bệnh hoại tử thần kinh (VNN); IV. Bệnh đốm trắng trên tôm | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-24/hinh-24.1-8.png
- MUC_IV: I–IV. Biện pháp phòng, trị bệnh: a) Phòng bệnh (mục 2 của từng bệnh) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: I–IV. Biện pháp phòng, trị bệnh: b) Trị bệnh (mục 2 của từng bệnh) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN12_B25 — Bài 25: Ứng dụng công nghệ sinh học trong phòng, trị bệnh thuỷ sản
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-25/hinh-25.8-5.png
- MUC_II: I. Ứng dụng công nghệ sinh học trong chẩn đoán sớm bệnh thuỷ sản: 1. Kĩ thuật PCR | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-25/hinh-25.3.png
- MUC_III: I. Ứng dụng công nghệ sinh học trong chẩn đoán sớm bệnh thuỷ sản: 2. Kit chẩn đoán | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-25/hinh-25.3.png
- MUC_IV: II. Ứng dụng công nghệ sinh học trong sản xuất vaccine | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-25/hinh-25.8-5.png
- MUC_V: III. Ứng dụng công nghệ sinh học trong sản xuất chế phẩm vi sinh và chế phẩm thảo dược | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-25/hinh-25.8-5.png
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN12_B26 — Bài 26: Bảo vệ nguồn lợi thuỷ sản
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-26/hinh-26.2-2.png
- MUC_II: I. Ý nghĩa, nhiệm vụ của việc bảo vệ nguồn lợi thuỷ sản: 2. Ý nghĩa của việc bảo vệ nguồn lợi thuỷ sản | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-26/hinh-26.2-2.png
- MUC_III: I. Ý nghĩa, nhiệm vụ của việc bảo vệ nguồn lợi thuỷ sản: 3. Nhiệm vụ của bảo vệ nguồn lợi thuỷ sản | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-26/hinh-26.2-2.png
- MUC_IV: II. Một số biện pháp bảo vệ nguồn lợi thuỷ sản: 1. Khai thác thuỷ sản đúng quy định của pháp luật, thân thiện với môi trường; 2. Thả các loài thuỷ sản quý, hiếm | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-26/hinh-26.2-2.png
- MUC_V: II. Một số biện pháp bảo vệ nguồn lợi thuỷ sản: 3. Thiết lập các khu bảo tồn biển; 4. Bảo vệ môi trường sống của các loài thuỷ sản | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-26/hinh-26.2-2.png
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### CNNN12_B27 — Bài 27: Khai thác nguồn lợi thuỷ sản
- MUC_I: Mở đầu | nguồn: da-co-so-muc | anh_sgk: sgk-lib/cnnn/12/bai-27/hinh-27.2-2.png
- MUC_II: I. Ý nghĩa, nhiệm vụ của khai thác nguồn lợi thuỷ sản: 1. Ý nghĩa | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-27/hinh-27.2-2.png
- MUC_III: I. Ý nghĩa, nhiệm vụ của khai thác nguồn lợi thuỷ sản: 2. Nhiệm vụ | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-27/hinh-27.2-2.png
- MUC_IV: II. Một số phương pháp khai thác nguồn lợi thuỷ sản phổ biến: 1. Lưới kéo; 2. Lưới rê | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-27/hinh-27.2-2.png
- MUC_V: II. Một số phương pháp khai thác nguồn lợi thuỷ sản phổ biến: 3. Lưới vây; 4. Câu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/cnnn/12/bai-27/hinh-27.2-2.png
- MUC_VI: Luyện tập và Vận dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH10_B01 — Bài 1: Giới thiệu khái quát môn Sinh học
- MUC_I: Mở đầu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I. Sinh học và các lĩnh vực của sinh học: 1. Khái niệm và đối tượng của sinh học; 2. Mục tiêu của sinh học; 3. Các lĩnh vực nghiên cứu của sinh học | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: I. Sinh học và các lĩnh vực của sinh học: 4. Vai trò của sinh học; 5. Sinh học trong tương lai | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: II. Các ngành nghề liên quan đến sinh học | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_V: III. Sinh học với sự phát triển bền vững và những vấn đề xã hội | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: Dừng lại và suy ngẫm | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B02 — Bài 2: Phương pháp nghiên cứu và học tập môn Sinh học
- MUC_I: Mở đầu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I. Phương pháp nghiên cứu sinh học: 1. Phương pháp quan sát; 2. Một số phương pháp làm việc trong phòng thí nghiệm; 3. Phương pháp thực nghiệm khoa học | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-2/hinh-2.4-7.png
- MUC_III: II. Các thiết bị nghiên cứu và học tập môn Sinh học: 1. Kính hiển vi; 2. Máy li tâm; 3. Các thiết bị khác | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III. Các kĩ năng trong tiến trình nghiên cứu khoa học | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-2/hinh-2.4-7.png
- MUC_V: IV. Tin sinh học – Công cụ nghiên cứu và học tập môn Sinh học | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B03 — Bài 3: Các cấp độ tổ chức của thế giới sống
- MUC_I: Mở đầu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-3/hinh-3.1-3.jpg
- MUC_II: I. Các cấp độ tổ chức sống: 1. Khái niệm cấp độ tổ chức sống; 2. Các cấp độ tổ chức sống cơ bản | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-3/hinh-3.1-3.jpg
- MUC_III: I. Các cấp độ tổ chức sống: 3. Mối quan hệ giữa các cấp độ tổ chức của thế giới sống | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-3/hinh-3.1-3.jpg
- MUC_IV: II. Đặc điểm chung của thế giới sống: 1. Thế giới sống được tổ chức theo thứ bậc; 2. Các cấp độ tổ chức sống là những hệ mở và tự điều chỉnh | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-3/hinh-3.1-3.jpg
- MUC_V: II. Đặc điểm chung của thế giới sống: 3. Thế giới sống liên tục tiến hóa | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B04 — Bài 4: Các nguyên tố hoá học và nước
- MUC_I: Mở đầu; I. Khái quát về học thuyết tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Các nguyên tố hoá học trong tế bào: 1. Các nguyên tố hoá học trong tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-4/hinh-x01.png
- MUC_III: II. Các nguyên tố hoá học trong tế bào: 2. Nguyên tố carbon | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-4/hinh-x05.png
- MUC_IV: III. Nước và vai trò của nước đối với sự sống: 1. Cấu trúc và tính chất vật lí, hoá học của nước | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-4/hinh-x05.png
- MUC_V: III. Nước và vai trò của nước đối với sự sống: 2. Vai trò sinh học của nước đối với tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B05 — Bài 5: Các phân tử sinh học
- MUC_I: Mở đầu; I. Khái niệm và thành phần cấu tạo của các phân tử sinh học trong tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Các phân tử sinh học: 1. Carbohydrate – chất đường bột | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II. Các phân tử sinh học: 2. Lipid – chất béo | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: II. Các phân tử sinh học: 3. Protein – chất đạm | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-5/hinh-x06.png
- MUC_V: II. Các phân tử sinh học: 4. Nucleic acid | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B06 — Bài 6: Thực hành: Nhận biết một số phân tử sinh học
- MUC_I: I. Yêu cầu cần đạt | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Chuẩn bị: 1. Dụng cụ, thiết bị; 2. Nguyên liệu, hoá chất | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III. Cách tiến hành thí nghiệm: 1. Nhận biết đường glucose | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III. Cách tiến hành thí nghiệm: 2. Nhận biết lipid bằng phép thử nhũ tương | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III. Cách tiến hành thí nghiệm: 3. Nhận biết protein bằng phép thử Biuret | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Thu hoạch | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B07 — Bài 7: Tế bào nhân sơ
- MUC_I: I. Đặc điểm chung của tế bào nhân sơ | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Cấu tạo tế bào nhân sơ: 1. Lông, roi và màng ngoài | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/10/bai-7/hinh-7.3.png
- MUC_III: II. Cấu tạo tế bào nhân sơ: 2. Thành tế bào và màng tế bào | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/10/bai-7/hinh-7.3.png
- MUC_IV: II. Cấu tạo tế bào nhân sơ: 3. Tế bào chất | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/10/bai-7/hinh-7.3.png
- MUC_V: II. Cấu tạo tế bào nhân sơ: 4. Vùng nhân | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/10/bai-7/hinh-7.3-3.png
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B08 — Bài 8: Tế bào nhân thực
- MUC_I: I. Đặc điểm chung của tế bào nhân thực; II. Cấu tạo tế bào nhân thực: 1. Nhân – trung tâm thông tin của tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-8/hinh-8.2-9.jpg
- MUC_II: II. Cấu tạo tế bào nhân thực: 2. Ribosome – “nhà máy” tổng hợp protein; 3. Lưới nội chất – “bến cảng” và “nhà máy” tổng hợp sinh học; 4. Bộ máy Golgi – nơi phân loại, đóng gói và phân phối sản phẩm của tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II. Cấu tạo tế bào nhân thực: 5. Lysosome – “nhà máy” tái chế rác thải và chế biến thức ăn của tế bào; 6. Không bào – “túi bảo dưỡng” đa năng của tế bào; 7. Peroxisome – bào quan giải độc và chuyển hóa lipid | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: II. Cấu tạo tế bào nhân thực: 8. Ti thể – “nhà máy điện” của tế bào; 9. Lục lạp – bào quan hấp thụ năng lượng ánh sáng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-8/hinh-8.2-11.jpg
- MUC_V: II. Cấu tạo tế bào nhân thực: 10. Tế bào chất và khung xương tế bào; 11. Cấu trúc và chức năng của màng tế bào; 12. Thành tế bào; 13. Lông và roi; 14. Chất nền ngoại bào và các mối nối giữa các tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-8/hinh-8.2-11.jpg
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B09 — Bài 9: Thực hành: Quan sát tế bào
- MUC_I: I. Yêu cầu cần đạt; II. Chuẩn bị: 1. Dụng cụ, thiết bị | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Chuẩn bị: 2. Nguyên liệu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III. Cách tiến hành: 1. Làm tiêu bản và quan sát tế bào nhân sơ (vi khuẩn) – Bước 1. Cố định mẫu; Bước 2. Nhuộm mẫu vật; Bước 3. Rửa mẫu nhuộm | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III. Cách tiến hành: 1. Làm tiêu bản và quan sát tế bào nhân sơ (vi khuẩn) – Bước 4. Quan sát tiêu bản | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III. Cách tiến hành: 2. Làm tiêu bản hiển vi và quan sát tế bào nhân thực | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Thu hoạch | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B10 — Bài 10: Trao đổi chất qua màng tế bào
- MUC_I: Mở đầu; I. Khái niệm trao đổi chất qua màng tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Các cơ chế trao đổi chất qua màng tế bào: 1. Vận chuyển thụ động: a) Khuếch tán đơn giản, b) Khuếch tán tăng cường | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-10/hinh-x07.png
- MUC_III: II. Các cơ chế trao đổi chất qua màng tế bào: 1. Vận chuyển thụ động: c) Thẩm thấu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-10/hinh-x04.png
- MUC_IV: II. Các cơ chế trao đổi chất qua màng tế bào: 2. Vận chuyển chủ động | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-10/hinh-x03.png
- MUC_V: II. Các cơ chế trao đổi chất qua màng tế bào: 3. Vận chuyển vật chất nhờ biến dạng màng tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-10/hinh-x08.png
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B11 — Bài 11: Thực hành: Thí nghiệm co và phản co nguyên sinh
- MUC_I: I. Yêu cầu cần đạt; II. Chuẩn bị | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: III. Cách tiến hành: 1. Nguyên lí | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III. Cách tiến hành: 2. Quy trình thí nghiệm: a) Thí nghiệm co nguyên sinh | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III. Cách tiến hành: 2. Quy trình thí nghiệm: b) Thí nghiệm phản co nguyên sinh | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: IV. Thu hoạch: Kết quả, giải thích, kết luận | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_VI: IV. Thu hoạch: Báo cáo thực hành và trả lời câu hỏi | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn

### SH10_B12 — Bài 12: Truyền tin tế bào
- MUC_I: Mở đầu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-12/hinh-12.2.png
- MUC_II: I. Truyền tin giữa các tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-12/hinh-12.3.png
- MUC_III: I. Truyền tin giữa các tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-12/hinh-12.2.png
- MUC_IV: II. Truyền tin trong tế bào: 1. Tiếp nhận tín hiệu; 2. Truyền tín hiệu; 3. Đáp ứng tín hiệu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-12/hinh-12.3.png
- MUC_V: II. Truyền tin trong tế bào: 1. Tiếp nhận tín hiệu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-12/hinh-12.3.png
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-12/hinh-12.3.png

### SH10_B13 — Bài 13: Khái quát về chuyển hoá vật chất và năng lượng
- MUC_I: Mở đầu; I. Khái quát về năng lượng và sự chuyển hóa: 1. Các dạng năng lượng trong tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I. Khái quát về năng lượng và sự chuyển hóa: 2. ATP – “đồng tiền” năng lượng của tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-13/hinh-13.1-4.png
- MUC_III: I. Khái quát về năng lượng và sự chuyển hóa: 3. Sự chuyển hóa vật chất và năng lượng trong tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: II. Enzyme: 1. Khái niệm, cấu trúc và cơ chế hoạt động của enzyme | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: II. Enzyme: 3. Các yếu tố ảnh hưởng đến hoạt tính của enzyme; 4. Điều hòa quá trình chuyển hóa vật chất và năng lượng thông qua enzyme | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-13/hinh-13.2.png
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B14 — Bài 14: Phân giải và tổng hợp các chất trong tế bào
- MUC_I: Mở đầu; I. Phân giải các chất và giải phóng năng lượng trong tế bào: 1. Khái niệm phân giải các chất và các con đường phân giải | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I. Phân giải các chất và giải phóng năng lượng trong tế bào: 2. Hô hấp tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-14/hinh-x09.png
- MUC_III: I. Phân giải các chất và giải phóng năng lượng trong tế bào: 3. Lên men | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-14/hinh-x08.png
- MUC_IV: II. Tổng hợp các chất và tích lũy các chất trong tế bào: 1. Khái quát về quá trình tổng hợp các chất trong tế bào; 2. Vai trò của quang hợp trong tổng hợp các chất và tích lũy năng lượng trong tế bào thực vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-14/hinh-x02.png
- MUC_V: II. Tổng hợp các chất và tích lũy các chất trong tế bào: 3. Vai trò của quang khử trong tổng hợp các chất và tích lũy năng lượng ở vi khuẩn; 4. Vai trò của hóa tổng hợp trong tổng hợp các chất và tích lũy năng lượng ở vi khuẩn; 5. Mối quan hệ giữa quá trình phân giải và quá trình tổng hợp trong tế bào | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-14/hinh-x09.png
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B15 — Bài 15: Thực hành: Thí nghiệm phân tích ảnh hưởng của một số yếu tố đến hoạt tính của enzyme và kiểm tra hoạt tính của enzyme amylase
- MUC_I: I. Yêu cầu cần đạt | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_II: III. Cách tiến hành: 1. Thí nghiệm phân tích ảnh hưởng của một số yếu tố đến hoạt tính của enzyme phân hủy protein | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: IV. Thu hoạch: Kết quả thí nghiệm phân tích ảnh hưởng của một số yếu tố đến hoạt tính của enzyme phân hủy protein | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_IV: III. Cách tiến hành: 2. Thí nghiệm kiểm tra hoạt tính thủy phân tinh bột của enzyme amylase | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: IV. Thu hoạch: Kết quả thí nghiệm kiểm tra hoạt tính thủy phân tinh bột của enzyme amylase | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_VI: IV. Thu hoạch | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn

### SH10_B16 — Bài 16: Chu kì tế bào và nguyên phân
- MUC_I: I. Chu kì tế bào ở sinh vật nhân thực | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I. Chu kì tế bào ở sinh vật nhân thực | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-16/hinh-16.1-2.png
- MUC_III: I. Chu kì tế bào ở sinh vật nhân thực | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: II. Nguyên phân: 1. Phân chia nhân | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: II. Nguyên phân: 2. Phân chia tế bào chất; 3. Ý nghĩa của nguyên phân | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: III. Bệnh ung thư: 1. Cơ sở khoa học về bệnh ung thư; 2. Tình trạng ung thư ở Việt Nam và cách phòng tránh bệnh ung thư | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B17 — Bài 17: Giảm phân
- MUC_I: I. Diễn biến của giảm phân | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-17/hinh-17.1.png
- MUC_II: I. Diễn biến của giảm phân: 1. Giảm phân I | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-17/hinh-17.1-5.png
- MUC_III: I. Diễn biến của giảm phân: 2. Giảm phân II | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-17/hinh-17.1-5.png
- MUC_IV: I. Diễn biến của giảm phân: 3. Kết quả của giảm phân | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-17/hinh-17.1.png
- MUC_V: II. Các yếu tố ảnh hưởng đến giảm phân | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: III. Ý nghĩa của giảm phân | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-17/hinh-17.1-2.png

### SH10_B18 — Bài 18: Thực hành: Làm và quan sát tiêu bản quá trình nguyên phân và giảm phân
- MUC_I: II. Chuẩn bị: 1. Dụng cụ; 2. Hóa chất; 3. Mẫu vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: III. Cách tiến hành: 1. Thực hành: làm và quan sát tiêu bản quá trình nguyên phân của tế bào: Bước 1. Cố định mẫu; Bước 2. Nhuộm mẫu vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III. Cách tiến hành: 1. Thực hành: làm và quan sát tiêu bản quá trình nguyên phân của tế bào: Bước 3. Làm tiêu bản; Bước 4. Quan sát tiêu bản | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III. Cách tiến hành: 2. Thực hành: làm và quan sát tiêu bản quá trình giảm phân của tế bào: Bước 1. Mổ châu chấu; Bước 2. Cố định mẫu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III. Cách tiến hành: 2. Thực hành: làm và quan sát tiêu bản quá trình giảm phân của tế bào: Bước 3. Làm tiêu bản; Bước 4. Quan sát tiêu bản | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Thu hoạch | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B19 — Bài 19: Công nghệ tế bào
- MUC_I: I. Công nghệ tế bào động vật: 1. Khái niệm; 2. Nguyên lí | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I. Công nghệ tế bào động vật: 3. Thành tựu: a) Nhân bản vô tính vật nuôi | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-19/hinh-x06.png
- MUC_III: I. Công nghệ tế bào động vật: 3. Thành tựu: b) Liệu pháp tế bào gốc; c) Liệu pháp gene | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-19/hinh-x05.png
- MUC_IV: II. Công nghệ tế bào thực vật: 1. Khái niệm; 2. Nguyên lí | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: II. Công nghệ tế bào thực vật: 3. Thành tựu: a) Nuôi cấy mô tế bào; b) Lai tế bào sinh dưỡng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-19/hinh-x01.png
- MUC_VI: II. Công nghệ tế bào thực vật: 3. Thành tựu: c) Nuôi cấy hạt phấn hoặc noãn chưa thụ tinh | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B20 — Bài 20: Sự đa dạng và phương pháp nghiên cứu vi sinh vật
- MUC_I: I. Các nhóm vi sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-20/hinh-20.1.png
- MUC_II: I. Các nhóm vi sinh vật: Đặc điểm chung của vi sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II. Các kiểu dinh dưỡng của vi sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-20/hinh-20.1-3.png
- MUC_IV: I. Các nhóm vi sinh vật: Đặc điểm chung của vi sinh vật (phân bố rộng) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III. Một số phương pháp nghiên cứu vi sinh vật: 1. Phương pháp quan sát | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: III. Một số phương pháp nghiên cứu vi sinh vật: 2. Phương pháp phân lập và nuôi cấy vi sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-20/hinh-20.1-4.png

### SH10_B21 — Bài 21: Trao đổi chất, sinh trưởng và sinh sản ở vi sinh vật
- MUC_I: I. Quá trình tổng hợp và phân giải các chất ở vi sinh vật: 1. Quá trình tổng hợp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-21/hinh-x08.png
- MUC_II: I. Quá trình tổng hợp và phân giải các chất ở vi sinh vật: 2. Phân giải các chất | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-21/hinh-x04.png
- MUC_III: II. Sinh trưởng của quần thể vi khuẩn: 1. Nuôi cấy không liên tục; 2. Nuôi cấy liên tục | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III. Các yếu tố ảnh hưởng đến sinh trưởng của quần thể vi sinh vật: 1. Các yếu tố vật lí; 2. Các yếu tố hóa học | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III. Các yếu tố ảnh hưởng đến sinh trưởng của quần thể vi sinh vật: 3. Kháng sinh, ý nghĩa của kháng sinh và tác hại của việc lạm dụng kháng sinh | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Các hình thức sinh sản ở vi sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B22 — Bài 22: Vai trò và ứng dụng của vi sinh vật
- MUC_I: I. Vai trò của vi sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-22/hinh-22.1-8.png
- MUC_II: II. Một số ứng dụng của vi sinh vật: 1. Cơ sở khoa học của việc ứng dụng vi sinh vật trong thực tiễn | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II. Một số ứng dụng của vi sinh vật: 2. Ứng dụng của công nghệ vi sinh vật: a) Trong nông nghiệp; b) Trong chế biến thực phẩm | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-22/hinh-22.1-6.png
- MUC_IV: II. Một số ứng dụng của vi sinh vật: 2. Ứng dụng của công nghệ vi sinh vật: c) Trong y dược; d) Trong xử lí chất thải | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-22/hinh-22.1-6.png
- MUC_V: III. Một số thành tựu và triển vọng của công nghệ vi sinh vật trong tương lai: 1. Một số thành tựu của công nghệ vi sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-22/hinh-22.1-6.png
- MUC_VI: III. Một số thành tựu và triển vọng của công nghệ vi sinh vật trong tương lai: 2. Triển vọng của công nghệ vi sinh vật trong tương lai; 3. Một số ngành nghề liên quan đến công nghệ vi sinh vật và triển vọng phát triển của ngành nghề đó | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-22/hinh-22.1-6.png

### SH10_B23 — Bài 23: Thực hành: Một số phương pháp nghiên cứu vi sinh vật thông dụng, tìm hiểu về các sản phẩm công nghệ vi sinh vật và làm một số sản phẩm lên men từ vi sinh vật
- MUC_I: I. Yêu cầu cần đạt; III. Cách tiến hành: 1. Tìm hiểu về các sản phẩm của công nghệ vi sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Chuẩn bị | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III. Cách tiến hành: 2. Quan sát tế bào vi khuẩn trong sữa chua | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III. Cách tiến hành: 3. Thực hành làm sữa chua | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III. Cách tiến hành: 4. Thực hành làm dưa chua | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Thu hoạch | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B24 — Bài 24: Khái quát về virus
- MUC_I: I. Virus và các đặc điểm chung của virus | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I. Virus và các đặc điểm chung của virus | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: I. Virus và các đặc điểm chung của virus | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-24/hinh-24.1-2.png
- MUC_IV: II. Quá trình nhân lên của virus: (1) Hấp phụ; (2) Xâm nhập; (3) Tổng hợp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-24/hinh-24.2-2.png
- MUC_V: II. Quá trình nhân lên của virus: (4) Lắp ráp; (5) Giải phóng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-24/hinh-24.2-2.png
- MUC_VI: Luyện tập và vận dụng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B25 — Bài 25: Một số bệnh do virus và các thành tựu nghiên cứu ứng dụng virus
- MUC_I: I. Cơ chế gây bệnh chung của virus | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Một số bệnh do virus: 1. Hội chứng suy giảm miễn dịch mắc phải (AIDS) ở người | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II. Một số bệnh do virus: 2. Bệnh cúm ở người và động vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/10/bai-25/hinh-25.4.png
- MUC_IV: II. Một số bệnh do virus: 3. Bệnh ở thực vật do virus | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III. Một số thành tựu ứng dụng virus: 2. Sản xuất thuốc trừ sâu từ virus | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: III. Một số thành tựu ứng dụng virus: 1. Chế tạo vaccine | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH10_B26 — Bài 26: Thực hành: Điều tra một số bệnh do virus và tuyên truyền phòng chống bệnh
- MUC_I: I. Yêu cầu cần đạt | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Chuẩn bị | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III. Cách tiến hành: 1. Điều tra một số bệnh do virus ở người | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III. Cách tiến hành: 2. Điều tra một số bệnh ở cây trồng do virus gây ra tại địa phương | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: IV. Thu hoạch | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_VI: III. Cách tiến hành: 2. Điều tra một số bệnh ở cây trồng do virus gây ra tại địa phương (Chú ý) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B02 — Bài 2: Trao đổi nước và khoáng ở thực vật
- MUC_I: I. Vai trò của nước và chất khoáng — 1. Vai trò của nước; 2. Vai trò của các nguyên tố khoáng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II.1. Hấp thụ nước và khoáng ở rễ (a. Hấp thụ nước ở tế bào lông hút; b. Hấp thụ khoáng ở tế bào lông hút; c. Vận chuyển nước và chất khoáng từ lông hút vào mạch gỗ của rễ) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II.2. Vận chuyển nước và các chất trong thân (a. Dòng mạch gỗ; b. Dòng mạch rây) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: II.3. Thoát hơi nước ở lá (a. Thoát hơi nước qua bề mặt lá; b. Thoát hơi nước qua khí khổng; c. Vai trò của thoát hơi nước) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-2/hinh-2.1-3.png
- MUC_V: III.2–3. Dinh dưỡng nitrogen — 2. Nguồn cung cấp nitrogen cho thực vật; 3. Quá trình biến đổi nitrate và ammonium ở thực vật (a. Quá trình khử nitrate; b. Quá trình đồng hoá ammonium) | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/11/bai-2/hinh-2.9-5.png
- MUC_VI: IV. Các nhân tố ảnh hưởng đến hoạt động trao đổi nước và dinh dưỡng khoáng (1. Ánh sáng; 2. Nhiệt độ; 3. Độ ẩm đất và không khí) + V. Ứng dụng quá trình trao đổi nước và khoáng ở thực vật trong sản xuất nông nghiệp (1. Tưới nước hợp lí cho cây trồng; 2. Phân bón và năng suất cây trồng) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-2/hinh-2.1-4.png

### SH11_B03 — Bài 3: Thực hành: Trao đổi nước và khoáng ở thực vật
- MUC_I: III.1a. Cách tiến hành — 1. Thí nghiệm trao đổi nước ở thực vật, a. Chứng minh quá trình hấp thụ nước ở rễ | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-3/hinh-x06.png
- MUC_II: III.1b. Cách tiến hành — 1. Thí nghiệm trao đổi nước ở thực vật, b. Chứng minh quá trình vận chuyển nước ở thân | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-3/hinh-x03.png
- MUC_III: III.1c. Cách tiến hành — 1. Thí nghiệm trao đổi nước ở thực vật, c. Chứng minh quá trình thoát hơi nước ở lá | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-3/hinh-x02.png
- MUC_IV: III.1d. Cách tiến hành — 1. Thí nghiệm trao đổi nước ở thực vật, d. Thực hành quan sát cấu tạo khí khổng ở lá | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-3/hinh-x05.png
- MUC_V: III.1e. Cách tiến hành — 1. Thí nghiệm trao đổi nước ở thực vật, e. Thực hành tưới nước chăm sóc cây | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: III.2. Cách tiến hành — 2. Thực hành trồng cây thuỷ canh, khí canh (a. Nguyên lí; b. Quy trình thực hành) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B04 — Bài 4: Quang hợp ở thực vật
- MUC_I: I. Khái quát về quang hợp: 1. Khái niệm về quang hợp; 2. Vai trò của quang hợp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I. Khái quát về quang hợp: 3. Hệ sắc tố quang hợp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-4/hinh-x15.png
- MUC_III: II. Quá trình quang hợp ở thực vật: 1. Pha sáng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-4/hinh-x02.png
- MUC_IV: II. Quá trình quang hợp ở thực vật: 2. Pha tối | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-4/hinh-x11.png
- MUC_V: III. Ảnh hưởng của các yếu tố ngoại cảnh đến quang hợp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-4/hinh-x10.png
- MUC_VI: IV. Quang hợp và năng suất cây trồng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-4/hinh-x06.png

### SH11_B05 — Bài 5: Thực hành: Quang hợp ở thực vật
- MUC_I: I. Yêu cầu cần đạt + II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: III.1. Cách tiến hành — 1. Quan sát lục lạp trong tế bào thực vật (a. Nguyên lí; b. Quy trình thí nghiệm) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III.2. Cách tiến hành — 2. Tách chiết các sắc tố trong lá cây (a. Nguyên lí; b. Quy trình thí nghiệm) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III.3. Cách tiến hành — 3. Sự tạo thành tinh bột trong quang hợp (a. Nguyên lí; b. Quy trình thí nghiệm) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-5/hinh-x06.png
- MUC_V: III.4. Cách tiến hành — 4. Sự thải oxygen trong quang hợp (a. Nguyên lí; b. Quy trình thí nghiệm) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Thu hoạch (1. Mục đích; 2. Kết quả và giải thích; 3. Trả lời câu hỏi) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B06 — Bài 6: Hô hấp ở thực vật
- MUC_I: I. Khái quát về hô hấp ở thực vật — 1. Khái niệm; 2. Vai trò của hô hấp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Các con đường hô hấp ở thực vật — 1. Hô hấp hiếu khí (a. Đường phân; b. Oxy hoá pyruvate và chu trình Krebs; c. Chuỗi truyền electron) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-6/hinh-6.2-3.png
- MUC_III: II. Các con đường hô hấp ở thực vật — 2. Lên men | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-6/hinh-6.2-3.png
- MUC_IV: III. Các yếu tố ảnh hưởng đến hô hấp ở thực vật — 1. Nước; 2. Nhiệt độ; 3. Hàm lượng O2; 4. Hàm lượng CO2 | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: IV. Ứng dụng của hô hấp ở thực vật vào thực tiễn — 1. Hô hấp trong bảo quản nông sản; 2. Hô hấp trong trồng trọt | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: V. Mối quan hệ giữa quang hợp và hô hấp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-6/hinh-6.2-2.png

### SH11_B07 — Bài 7: Thực hành: Hô hấp ở thực vật
- MUC_I: I. Yêu cầu cần đạt + III. Cách tiến hành — 1. Nguyên lí (mục đích thí nghiệm hạt nảy mầm thải CO2) | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_II: II. Chuẩn bị — 1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-7/hinh-x02.png
- MUC_III: III. Cách tiến hành — 2. Quy trình thí nghiệm, Bước 2 (phần bố trí chuông A có đĩa hạt nảy mầm + cốc nước vôi, chuông B chỉ cốc nước vôi đối chứng) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-7/hinh-x02.png
- MUC_IV: III. Cách tiến hành — 2. Quy trình thí nghiệm, cuối Bước 2 (để 2 chuông khoảng 1 giờ) + Bước 3. Quan sát hiện tượng và kết quả thí nghiệm | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III.2 Bước 3 (ghi kết quả và giải thích) + IV. Thu hoạch — 2. Kết quả và giải thích | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Thu hoạch — 1. Mục đích; 2. Kết quả và giải thích; 3. Trả lời câu hỏi (biến thể hạt khô/hạt luộc chín và an toàn không phải đề mục SGK riêng) | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn

### SH11_B08 — Bài 8: Dinh dưỡng và tiêu hoá ở động vật
- MUC_I: I. Quá trình dinh dưỡng (phần mở đầu 4 giai đoạn) — 1. Lấy thức ăn (a. Ăn lọc; b. Ăn hút; c. Ăn thức ăn rắn kích cỡ khác nhau) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-8/hinh-x10.png
- MUC_II: I. Quá trình dinh dưỡng — 2. Tiêu hoá thức ăn (phần khái niệm/phân loại nội bào–ngoại bào) + a. Tiêu hoá thức ăn ở động vật chưa có cơ quan tiêu hóa; b. Tiêu hoá thức ăn trong túi tiêu hoá | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-8/hinh-x03.png
- MUC_III: I. Quá trình dinh dưỡng — 2. Tiêu hoá thức ăn, c. Tiêu hoá thức ăn trong ống tiêu hoá (phần đầu: ống tiêu hoá người, tiêu hoá ở khoang miệng và ở dạ dày) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-8/hinh-x05.png
- MUC_IV: I.2c. Tiêu hoá thức ăn trong ống tiêu hoá (phần tiêu hoá ở ruột non) + I.3. Hấp thụ chất dinh dưỡng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-8/hinh-x02.png
- MUC_V: I.4. Đồng hoá và sử dụng chất dinh dưỡng + II. Ứng dụng — 1. Xây dựng chế độ ăn uống khoa học (a. Đủ năng lượng; b. Đủ các chất dinh dưỡng và khối lượng mỗi chất dinh dưỡng) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: II. Ứng dụng — 2. Vai trò của việc sử dụng thực phẩm sạch trong đời sống; 3. Các bệnh về tiêu hoá và cách phòng tránh | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B09 — Bài 9: Hô hấp ở động vật
- MUC_I: I. Vai trò của hô hấp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-9/hinh-9.6-16.png
- MUC_II: II. Các hình thức trao đổi khí — 1. Trao đổi khí qua bề mặt cơ thể; 2. Trao đổi khí qua hệ thống ống khí | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-9/hinh-9.6-10.png
- MUC_III: II. Các hình thức trao đổi khí — 3. Trao đổi khí qua mang | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-9/hinh-9.6-15.png
- MUC_IV: II. Các hình thức trao đổi khí — 4. Trao đổi khí qua phổi, a. Trao đổi khí qua phổi ở người | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-9/hinh-9.6-8.png
- MUC_V: II. Các hình thức trao đổi khí — 4. Trao đổi khí qua phổi, b. Trao đổi khí qua phổi ở chim | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-9/hinh-9.6-10.png
- MUC_VI: III. Bệnh về hô hấp + IV. Lợi ích của luyện tập thể dục, thể thao đối với hô hấp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B10 — Bài 10: Tuần hoàn ở động vật
- MUC_I: I. Khái quát hệ tuần hoàn | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Các dạng hệ tuần hoàn (1. Hệ tuần hoàn hở; 2. Hệ tuần hoàn kín) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-10/hinh-10.2-6.png
- MUC_III: III. Cấu tạo và hoạt động của tim (1. Cấu tạo tim; 2. Hoạt động của tim) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: IV. Cấu tạo và hoạt động của hệ mạch (1. Cấu tạo của hệ mạch; 2. Hoạt động của hệ mạch) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: V. Điều hoà hoạt động tim mạch | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: VI. Ứng dụng (1. Lợi ích của luyện tập thể dục, thể thao thường xuyên đối với hệ tuần hoàn; 2. Tác hại của lạm dụng rượu, bia đối với tim mạch và sức khoẻ; 3. Bệnh về hệ tuần hoàn) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-10/hinh-10.2-2.png

### SH11_B11 — Bài 11: Thực hành: Một số thí nghiệm về hệ tuần hoàn
- MUC_I: I. Yêu cầu cần đạt + II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: III. Cách tiến hành — 1. Thực hành đếm nhịp tim | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-11/hinh-x05.png
- MUC_III: III. Cách tiến hành — 2. Thực hành đo huyết áp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III. Cách tiến hành — 3. Thí nghiệm tìm hiểu tính tự động của tim | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-11/hinh-x04.png
- MUC_V: III. Cách tiến hành — 4. Thí nghiệm tìm hiểu vai trò của dây thần kinh giao cảm – đối giao cảm đối với hoạt động của tim ếch | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-11/hinh-x06.png
- MUC_VI: III. Cách tiến hành — 5. Thí nghiệm tìm hiểu tác động của adrenalin lên hoạt động của tim ếch + IV. Thu hoạch | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B12 — Bài 12: Miễn dịch ở động vật
- MUC_I: I. Nguyên nhân gây bệnh ở người và động vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Khái niệm miễn dịch | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III. Miễn dịch không đặc hiệu (1. Hàng rào bảo vệ vật lí và hoá học; 2. Các đáp ứng không đặc hiệu) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: IV. Miễn dịch đặc hiệu — 1. Kháng nguyên là gì?; 2. Tế bào B, tế bào T và kháng thể; 3. Cơ chế miễn dịch đặc hiệu | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-12/hinh-12.1.png
- MUC_V: IV. Miễn dịch đặc hiệu — 4. Đáp ứng miễn dịch nguyên phát và thứ phát; 5. Dị ứng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: V. Các bệnh phát sinh do chức năng hệ miễn dịch bị phá vỡ (1. Hội chứng suy giảm miễn dịch mắc phải; 2. Bệnh ung thư; 3. Bệnh tự miễn) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B13 — Bài 13: Bài tiết và cân bằng nội môi
- MUC_I: I. Khái niệm và vai trò của bài tiết | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Thận và chức năng tạo nước tiểu — 1. Cấu tạo của thận | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-13/hinh-x03.png
- MUC_III: II. Thận và chức năng tạo nước tiểu — 2. Chức năng tạo nước tiểu của thận | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-13/hinh-x03.png
- MUC_IV: III. Cân bằng nội môi — 1. Khái niệm nội môi, cân bằng nội môi | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III. Cân bằng nội môi — 2. Một số cơ quan tham gia điều hoà cân bằng nội môi | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Vận dụng (1. Các biện pháp bảo vệ thận; 2. Một số bệnh về hệ tiết niệu và biện pháp phòng tránh; 3. Tầm quan trọng của việc xét nghiệm định kì các chỉ số sinh hoá liên quan đến cân bằng nội môi) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B14 — Bài 14: Khái quát về cảm ứng ở sinh vật
- MUC_I: I. KHÁI NIỆM VÀ VAI TRÒ CỦA CẢM ỨNG — 1. Khái niệm cảm ứng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I. KHÁI NIỆM VÀ VAI TRÒ CỦA CẢM ỨNG — 2. Vai trò của cảm ứng đối với sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II. CƠ CHẾ CẢM ỨNG Ở SINH VẬT (đoạn mở đầu không đánh số nhỏ: bốn bộ phận tiếp nhận kích thích, dẫn truyền thông tin kích thích, xử lí thông tin và đáp ứng) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: II. CƠ CHẾ CẢM ỨNG Ở SINH VẬT (đoạn không đánh số nhỏ về cơ chế cảm ứng ở thực vật: thụ thể trên màng tế bào) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-14/hinh-x01.png
- MUC_V: II. CƠ CHẾ CẢM ỨNG Ở SINH VẬT (đoạn không đánh số nhỏ về cơ chế cảm ứng ở động vật: cung phản xạ, xung thần kinh) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-14/hinh-x01.png
- MUC_VI: Không có đề mục SGK riêng cho so sánh/vận dụng: tổng hợp từ I.1 (bảng đặc điểm cảm ứng ở thực vật/động vật) + II. CƠ CHẾ CẢM ỨNG Ở SINH VẬT + phần không đánh số LUYỆN TẬP VÀ VẬN DỤNG cuối bài | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/11/bai-14/hinh-x01.png

### SH11_B15 — Bài 15: Cảm ứng ở thực vật
- MUC_I: I. KHÁI NIỆM, VAI TRÒ VÀ ĐẶC ĐIỂM CỦA CẢM ỨNG Ở THỰC VẬT — 1. Khái niệm; 2. Vai trò của cảm ứng; 3. Đặc điểm của cảm ứng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-15/hinh-x11.png
- MUC_II: II. CÁC HÌNH THỨC CẢM ỨNG VÀ CƠ CHẾ CẢM ỨNG Ở THỰC VẬT — 1. Các hình thức cảm ứng, a. Hướng động (vận động định hướng) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-15/hinh-x11.png
- MUC_III: II. CÁC HÌNH THỨC CẢM ỨNG VÀ CƠ CHẾ CẢM ỨNG Ở THỰC VẬT — 1. Các hình thức cảm ứng, b. Ứng động (vận động cảm ứng) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-15/hinh-x11.png
- MUC_IV: II. CÁC HÌNH THỨC CẢM ỨNG VÀ CƠ CHẾ CẢM ỨNG Ở THỰC VẬT — 2. Cơ chế của cảm ứng, a. Cơ chế hướng động | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-15/hinh-x11.png
- MUC_V: II. CÁC HÌNH THỨC CẢM ỨNG VÀ CƠ CHẾ CẢM ỨNG Ở THỰC VẬT — 2. Cơ chế của cảm ứng, b. Cơ chế ứng động | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-15/hinh-x11.png
- MUC_VI: III. ỨNG DỤNG CẢM ỨNG Ở THỰC VẬT — 1. Ứng dụng của hướng động; 2. Ứng dụng của ứng động | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-15/hinh-x11.png

### SH11_B16 — Bài 16: Thực hành: Cảm ứng ở thực vật
- MUC_I: II. CHUẨN BỊ (1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật) + III. CÁCH TIẾN HÀNH — 1. Nguyên lí | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_II: III. CÁCH TIẾN HÀNH — 2. Quy trình thí nghiệm chứng minh tính hướng động ở thực vật, a. Thí nghiệm chứng minh tính hướng sáng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-16/hinh-x03.png
- MUC_III: III. CÁCH TIẾN HÀNH — 2. Quy trình thí nghiệm chứng minh tính hướng động ở thực vật, b. Thí nghiệm chứng minh tính hướng nước và hướng trọng lực | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-16/hinh-x06.png
- MUC_IV: III. CÁCH TIẾN HÀNH — 2. Quy trình thí nghiệm chứng minh tính hướng động ở thực vật, c. Thí nghiệm hướng hoá | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-16/hinh-x02.png
- MUC_V: III. CÁCH TIẾN HÀNH — 3. Quan sát một số hình thức cảm ứng của thực vật trong tự nhiên | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. THU HOẠCH — 1. Mục đích; 2. Kết quả và giải thích; 3. Trả lời câu hỏi | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B17 — Bài 17: Cảm ứng ở động vật
- MUC_I: I. CÁC HÌNH THỨC CẢM ỨNG Ở ĐỘNG VẬT — 1. Cảm ứng ở động vật có hệ thần kinh lưới; 2. Cảm ứng ở động vật có hệ thần kinh chuỗi hạch; 3. Cảm ứng ở động vật có hệ thần kinh ống | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. TẾ BÀO THẦN KINH — 1. Cấu tạo của neuron; 2. Chức năng của neuron (a. Điện thế nghỉ và điện thế hoạt động; b. Lan truyền điện thế hoạt động) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III. SYNAPSE — 1. Cấu tạo của synapse; 2. Truyền tin qua synapse | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-17/hinh-x31.png
- MUC_IV: IV. PHẢN XẠ — 1. Khái niệm phản xạ và cung phản xạ; 2. Các thụ thể cảm giác; 3. Vai trò của cảm giác vị giác, khứu giác, xúc giác; 4. Thị giác; 5. Thính giác và giữ thăng bằng; 6. Phản xạ không điều kiện và phản xạ có điều kiện | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-17/hinh-x12.png
- MUC_V: V. MỘT SỐ BỆNH DO TỔN THƯƠNG HỆ THẦN KINH VÀ CƠ CHẾ GIẢM ĐAU — 1. Bệnh do tổn thương hệ thần kinh; 2. Cơ chế giảm đau của thuốc giảm đau | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: VI. BẢO VỆ HỆ THẦN KINH ĐỐI VỚI CHẤT KÍCH THÍCH | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B18 — Bài 18: Tập tính ở động vật
- MUC_I: I. Khái niệm và vai trò của tập tính (1. Khái niệm; 2. Vai trò của tập tính) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Tập tính bẩm sinh và tập tính học được (1. Tập tính bẩm sinh; 2. Tập tính học được) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III. Một số dạng tập tính phổ biến ở động vật (1. Kiếm ăn; 2. Bảo vệ lãnh thổ; 3. Sinh sản; 4. Di cư; 5. Xã hội) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: IV. Pheromone (1. Pheromone gây ra các tập tính liên quan đến sinh sản; 2. Pheromone gây ra các tập tính không liên quan đến sinh sản) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: V. Một số hình thức học tập ở động vật (1. Quen nhờn; 2. In vết; 3. Học cách nhận biết không gian và các bản đồ nhận thức; 4. Học liên kết; 5. Học xã hội; 6. Nhận thức và giải quyết vấn đề) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: VI. Cơ chế học tập ở người + VII. Ứng dụng + VIII. Quan sát và mô tả tập tính (1. Cách tiến hành; 2. Thu hoạch) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B19 — Bài 19: Khái quát về sinh trưởng và phát triển ở sinh vật
- MUC_I: I.1. Khái niệm sinh trưởng và phát triển | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I.2. Các dấu hiệu đặc trưng của sinh trưởng và phát triển | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II. Mối quan hệ giữa sinh trưởng và phát triển | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III.1a. Vòng đời — Khái niệm | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-19/hinh-x01.png
- MUC_V: III.1b. Một số ứng dụng hiểu biết về vòng đời của sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: III.2. Tuổi thọ của sinh vật (a. Khái niệm; b. Một số yếu tố ảnh hưởng đến tuổi thọ của con người) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B20 — Bài 20: Sinh trưởng và phát triển ở thực vật
- MUC_I: I.1. Đặc điểm sinh trưởng và phát triển ở thực vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I.2. Một số yếu tố môi trường ảnh hưởng đến sinh trưởng và phát triển ở thực vật (a. Nước; b. Ánh sáng; c. Nhiệt độ; d. Chất khoáng) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II. Mô phân sinh, sinh trưởng sơ cấp và sinh trưởng thứ cấp (1. Mô phân sinh; 2. Sinh trưởng sơ cấp và sinh trưởng thứ cấp) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III.1. Khái niệm và vai trò của hormone thực vật + III.2a. Nhóm hormone kích thích sinh trưởng | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_V: III.2b. Nhóm hormone ức chế sinh trưởng + III.3. Tương quan giữa các hormone | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Phát triển ở thực vật có hoa (1. Quá trình phát triển; 2. Các nhân tố chi phối) + V. Ứng dụng hiểu biết về sinh trưởng và phát triển | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn

### SH11_B21 — Bài 21: Thực hành: Bấm ngọn, tỉa cành, xử lí kích thích tố và tính tuổi cây
- MUC_I: II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật) | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_II: III.1a. Thực hành bấm ngọn, tỉa cành — Nguyên lí | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III.1b. Thực hành bấm ngọn, tỉa cành — Quy trình thực hành | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-21/hinh-x02.png
- MUC_IV: III.2. Thực hành đánh giá ảnh hưởng của hormone đến sinh trưởng, phát triển của thực vật (a. Nguyên lí; b. Quy trình thí nghiệm) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III.3. Thực hành tính tuổi cây (a. Nguyên lí; b. Quy trình thí nghiệm) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Thu hoạch | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B22 — Bài 22: Sinh trưởng và phát triển ở động vật
- MUC_I: I. Đặc điểm và các giai đoạn sinh trưởng, phát triển (1. Đặc điểm sinh trưởng và phát triển; 2. Các giai đoạn sinh trưởng và phát triển: a. Giai đoạn phôi, b. Giai đoạn hậu phôi) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II.2. Phát triển qua biến thái (a. Phát triển qua biến thái hoàn toàn; b. Phát triển qua biến thái không hoàn toàn), có thể kèm II.1. Phát triển không qua biến thái để đối chiếu | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_III: I.2. Các giai đoạn sinh trưởng và phát triển (a. Giai đoạn phôi/thai ở người; b. Giai đoạn hậu phôi) + IV. Tuổi dậy thì | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/11/bai-22/hinh-22.1-5.png
- MUC_IV: III.1. Các yếu tố bên trong (a. Di truyền; b. Hormone) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III.2. Các yếu tố bên ngoài (a. Thức ăn; b. Nhiệt độ; c. Ánh sáng) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: V. Ứng dụng hiểu biết về sinh trưởng và phát triển vào thực tiễn cuộc sống | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B23 — Bài 23: Thực hành: Quan sát biến thái ở động vật
- MUC_I: I. Yêu cầu cần đạt + II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Mẫu vật) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: III.1. Quan sát quá trình biến thái ở bướm | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III.2. Quan sát quá trình biến thái ở ếch | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: IV.2. Kết quả và giải thích (trong IV. Thu hoạch) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: IV.3b. Các giai đoạn phát triển của bướm và ếch thể hiện khía cạnh tiến hoá thích nghi như thế nào? (trong IV.3. Trả lời câu hỏi) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_VI: IV. Thu hoạch (1. Mục đích; 3. Trả lời câu hỏi: a kiểu phát triển, b tiến hoá thích nghi) — thẻ tổng kết, không có mục riêng 'ý nghĩa' | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn

### SH11_B24 — Bài 24: Khái quát về sinh sản ở sinh vật
- MUC_I: I. Khái niệm sinh sản | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Dấu hiệu đặc trưng của sinh sản | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-24/hinh-x02.png
- MUC_III: III. Vai trò của sinh sản đối với sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: Không có mục riêng: tổng hợp từ I. Khái niệm sinh sản (phân loại vô tính) + II. Dấu hiệu đặc trưng (cột sinh sản vô tính) + IV. Các hình thức sinh sản ở sinh vật (nhánh vô tính) | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/11/bai-24/hinh-x04.png
- MUC_V: Không có mục riêng: tổng hợp từ I. Khái niệm sinh sản (phân loại hữu tính) + II. Dấu hiệu đặc trưng (cột sinh sản hữu tính) + IV. Các hình thức sinh sản ở sinh vật (nhánh hữu tính) | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/11/bai-24/hinh-x04.png
- MUC_VI: IV. Các hình thức sinh sản ở sinh vật | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-24/hinh-x04.png

### SH11_B25 — Bài 25: Sinh sản ở thực vật
- MUC_I: I.1. Hình thức sinh sản vô tính (a. Sinh sản sinh dưỡng; b. Sinh sản bằng bào tử) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: I.2. Các phương pháp nhân giống vô tính và ứng dụng trong thực tiễn (a. Giâm cành; b. Chiết cành; c. Ghép; d. Nhân giống in vitro) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II.1. Cấu tạo chung của hoa | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-25/hinh-x09.png
- MUC_IV: II.2a. Hình thành hạt phấn và túi phôi (trong II.2. Quá trình sinh sản hữu tính ở thực vật) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: II.2b. Thụ phấn và thụ tinh (trong II.2. Quá trình sinh sản hữu tính ở thực vật) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-25/hinh-x01.png
- MUC_VI: II.2c. Quá trình hình thành hạt và quả + câu hỏi so sánh sinh sản vô tính/hữu tính ở phần luyện tập cuối bài (không đánh số mục) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-25/hinh-x12.png

### SH11_B26 — Bài 26: Thực hành: Nhân giống vô tính và thụ phấn cho cây
- MUC_I: I. Yêu cầu cần đạt + II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Mẫu vật) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: III. Cách tiến hành > 1. Thực hành nhân giống vô tính cây trồng > a. Nguyên lí + b. Quy trình thực hành (• Giâm cành, không đánh số) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-26/hinh-x01.png
- MUC_III: III. Cách tiến hành > 1. Thực hành nhân giống vô tính cây trồng > b. Quy trình thực hành (• Chiết cành, không đánh số) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: III. Cách tiến hành > 1. Thực hành nhân giống vô tính cây trồng > b. Quy trình thực hành (• Ghép mắt, không đánh số) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III. Cách tiến hành > 2. Thực hành thụ phấn cho cây ngô (a. Nguyên lí; b. Quy trình thực hành) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-26/hinh-x04.png
- MUC_VI: IV. Thu hoạch (1. Mục đích; 2. Kết quả và giải thích; 3. Trả lời câu hỏi) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH11_B27 — Bài 27: Sinh sản ở động vật
- MUC_I: I. Sinh sản vô tính ở động vật (1. Phân đôi; 2. Nảy chồi; 3. Phân mảnh; 4. Trinh sinh) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-27/hinh-x06.png
- MUC_II: II. Sinh sản hữu tính ở động vật > 1. Các hình thức sinh sản hữu tính (a. Đẻ trứng; b. Đẻ trứng thai (noãn thai sinh); c. Đẻ con (thai sinh)) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: II. Sinh sản hữu tính ở động vật > 2. Quá trình sinh sản hữu tính ở người > a. Hình thành tinh trùng và trứng | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-27/hinh-x08.png
- MUC_IV: II. Sinh sản hữu tính ở động vật > 2. Quá trình sinh sản hữu tính ở người > b. Thụ tinh + c. Phát triển phôi thai + d. Đẻ con (sinh con) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-27/hinh-x08.png
- MUC_V: II. Sinh sản hữu tính ở động vật > 3. Cơ chế điều hoà sinh sản (a. Cơ chế điều hoà sinh tinh; b. Cơ chế điều hoà sinh trứng; c. Ảnh hưởng của thần kinh và môi trường sống đến quá trình sinh tinh và sinh trứng) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-27/hinh-x11.png
- MUC_VI: III. Ứng dụng (1. Một số biện pháp điều khiển số con ở động vật; 2. Một số biện pháp điều khiển giới tính ở động vật; 3. Một số thành tựu thụ tinh trong ống nghiệm; 4. Sinh đẻ có kế hoạch ở người và các biện pháp tránh thai) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-27/hinh-x14.png

### SH11_B28 — Bài 28: Mối quan hệ giữa các quá trình sinh lí trong cơ thể sinh vật
- MUC_I: I. Mối quan hệ giữa các quá trình sinh lí trong cơ thể thực vật (phần mở đầu của mục I, không đánh số tiểu mục) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-28/hinh-x03.png
- MUC_II: I. Mối quan hệ giữa các quá trình sinh lí trong cơ thể thực vật (ví dụ không đánh số: mối quan hệ giữa hấp thụ nước và thoát hơi nước) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-28/hinh-x03.png
- MUC_III: I. Mối quan hệ giữa các quá trình sinh lí trong cơ thể thực vật (ví dụ không đánh số: mối quan hệ giữa quang hợp và hô hấp) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-28/hinh-x03.png
- MUC_IV: II. Mối quan hệ giữa các quá trình sinh lí trong cơ thể động vật (phần mở đầu của mục II + các ví dụ không đánh số về tuần hoàn với hô hấp/bài tiết/tiêu hoá) | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/11/bai-28/hinh-x04.png
- MUC_V: II. Mối quan hệ giữa các quá trình sinh lí trong cơ thể động vật (các ví dụ không đánh số: tuần hoàn-hô hấp, tuần hoàn-bài tiết, tiêu hoá-tuần hoàn) | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: sgk-lib/sinh/11/bai-28/hinh-x04.png
- MUC_VI: II. Mối quan hệ giữa các quá trình sinh lí trong cơ thể động vật (đoạn cuối không đánh số: cơ thể sinh vật là một hệ thống mở và có khả năng tự điều chỉnh) + Luyện tập và vận dụng (không đánh số) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: sgk-lib/sinh/11/bai-28/hinh-x04.png

### SH11_B29 — Bài 29: Một số ngành nghề liên quan đến sinh học cơ thể
- MUC_I: I. Sinh học cơ thể và các ngành y học – dược học | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_II: II. Sinh học cơ thể và ngành nuôi trồng thuỷ sản | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_III: III. Sinh học cơ thể và các ngành trồng trọt, chăn nuôi, thú y | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_IV: IV. Sinh học cơ thể và ngành lâm nghiệp | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn
- MUC_V: III. Sinh học cơ thể và các ngành trồng trọt, chăn nuôi, thú y + IV. Sinh học cơ thể và ngành lâm nghiệp (các đoạn không đánh số về nuôi cấy mô tế bào) + Dừng lại và suy ngẫm (không đánh số, câu hỏi công nghệ nuôi cấy mô tế bào/tính toàn năng) | nguồn: doi-chieu-muc-luc-SGK | CHƯA CHẮC | anh_sgk: chưa gắn
- MUC_VI: Luyện tập và vận dụng (không đánh số; câu hỏi về triển vọng ngành nghề và lựa chọn ngành nghề) | nguồn: doi-chieu-muc-luc-SGK | anh_sgk: chưa gắn

### SH12_B01 — Bài 1: DNA và cơ chế tái bản DNA
- MUC_I: I. Chức năng của DNA | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II_1: II. Tái bản DNA — 1. Khởi đầu sao chép | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-1/hinh-x04.jpg
- MUC_II_2: II. Tái bản DNA — 2. Tổng hợp mạch DNA mới | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B02 — Bài 2: Gene, quá trình truyền đạt thông tin di truyền và hệ gene
- MUC_I: I. Gene | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Hệ gene | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: III. Quá trình truyền đạt thông tin di truyền từ gene tới protein | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B03 — Bài 3: Điều hoà biểu hiện gene
- MUC_I_1: I.1. Thí nghiệm phát hiện ra operon lac ở vi khuẩn E. coli | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_I_2: I.2. Cấu trúc và cơ chế điều hoà biểu hiện gene của operon lac | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Ý nghĩa và ứng dụng thực tiễn của điều hoà biểu hiện gene | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B04 — Bài 4: Đột biến gene
- MUC_I: I. Khái niệm và các dạng đột biến gene | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Nguyên nhân và cơ chế phát sinh đột biến gene | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III_1_2: III.1–2. Vai trò trong nghiên cứu di truyền và chọn giống | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III_3: III.3. Vai trò của đột biến gene trong tiến hoá | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B05 — Bài 5: Công nghệ gene
- MUC_I_1_2: I.1–2. Khái niệm và nguyên lí công nghệ DNA tái tổ hợp | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-5/hinh-x04.png
- MUC_I_3: I.3. Một số thành tựu của công nghệ DNA tái tổ hợp | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II_1_2A: II.1–2a. Sinh vật biến đổi gene và nguyên lí tạo động vật biến đổi gene | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II_2B_3: II.2b–3. Thực vật biến đổi gene, thành tựu và quan ngại | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B06 — Bài 6: Thực hành: Tách chiết DNA
- MUC_I_II: I–II. Yêu cầu cần đạt và chuẩn bị | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III_1: III.1. Nguyên lí tách chiết DNA | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III_2: III.2. Cách tiến hành với mẫu gan gà | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: IV. Thu hoạch và báo cáo thực hành | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B07 — Bài 7: Cấu trúc và chức năng của nhiễm sắc thể
- MUC_1: 1. Cấu trúc siêu hiển vi của nhiễm sắc thể ở kì trung gian | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-7/hinh-7.1-2.jpg
- MUC_2: 2. Sự co xoắn của nhiễm sắc thể ở kì đầu và kì giữa | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Nhiễm sắc thể mang thông tin di truyền, locus và allele | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Truyền đạt thông tin di truyền qua nguyên phân, giảm phân và thụ tinh | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B08 — Bài 8: Học thuyết di truyền Mendel
- MUC_1: 1. Bối cảnh ra đời thí nghiệm của Mendel | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Thí nghiệm lai một tính trạng và quy luật phân li | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-8/hinh-8.3-2.jpg
- MUC_3: 3. Cơ sở tế bào học của quy luật phân li | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-8/hinh-8.3-2.jpg
- MUC_4: 4. Thí nghiệm lai hai tính trạng và quy luật phân li độc lập | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-8/hinh-8.3-2.jpg

### SH12_B09 — Bài 9: Mở rộng học thuyết Mendel
- MUC_1: 1. Trội không hoàn toàn giữa các allele cùng một gene | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-9/hinh-x01.png
- MUC_2: 2. Đồng trội và ví dụ nhóm máu ABO ở người | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Sản phẩm các gene khác nhau tương tác gián tiếp qua con đường chuyển hóa | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Tương tác cộng gộp và tính trạng số lượng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B10 — Bài 10: Di truyền giới tính và di truyền liên kết với giới tính
- MUC_1: 1. Nhiễm sắc thể giới tính và gene quy định giới tính | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Các kiểu di truyền giới tính và tỉ lệ giới tính một : một | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Di truyền liên kết với nhiễm sắc thể X qua thí nghiệm của Morgan | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Di truyền liên kết với nhiễm sắc thể Y và ứng dụng thực tiễn | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B11 — Bài 11: Liên kết gene và hoán vị gene
- MUC_1: 1. Thí nghiệm liên kết gene của Morgan và cơ sở tế bào học | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-11/hinh-x04.png
- MUC_2: 2. Vai trò của liên kết gene trong tự nhiên và chọn giống | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Hoán vị gene: thí nghiệm, cơ sở tế bào học và tần số hoán vị | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-11/hinh-x02.jpg
- MUC_4: 4. Bản đồ di truyền và quan điểm của Mendel, Morgan | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B12 — Bài 12: Đột biến nhiễm sắc thể
- MUC_1: 1. Khái niệm đột biến nhiễm sắc thể | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-12/hinh-12.1.png
- MUC_2: 2. Đột biến cấu trúc nhiễm sắc thể: nguyên nhân, cơ chế và các dạng | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-12/hinh-12.1.png
- MUC_3: 3. Đột biến số lượng nhiễm sắc thể: lệch bội và đa bội | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-12/hinh-12.1.png
- MUC_4: 4. Tác hại, vai trò của đột biến nhiễm sắc thể và mối quan hệ di truyền với biến dị | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-12/hinh-12.1.png

### SH12_B13 — Bài 13: Di truyền học người và di truyền y học
- MUC_1: 1. Khái niệm, vai trò của di truyền học người và di truyền y học | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Phương pháp nghiên cứu phả hệ và nghiên cứu nhiễm sắc thể người | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-13/hinh-13.1-2.png
- MUC_3: 3. Y học tư vấn: khái niệm, cơ sở khoa học và tư vấn | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Liệu pháp gene: thành tựu nghiên cứu và ứng dụng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B14 — Bài 14: Thực hành: Quan sát một số dạng đột biến nhiễm sắc thể
- MUC_1: 1. Yêu cầu cần đạt, chuẩn bị dụng cụ và mẫu vật | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Nguyên lí quan sát đột biến nhiễm sắc thể | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Cách tiến hành quan sát tiêu bản dưới kính hiển vi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Thu hoạch: bảng kết quả, báo cáo và trả lời câu hỏi | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B15 — Bài 15: Di truyền gene ngoài nhân
- MUC_1: 1. Thí nghiệm của Correns về di truyền gene ngoài nhân | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Đặc điểm di truyền gene ngoài nhân | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Ứng dụng trong y học và nông nghiệp | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Ứng dụng trong nghiên cứu tiến hóa | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B16 — Bài 16: Tương tác giữa kiểu gene với môi trường và thành tựu chọn giống
- MUC_1: 1. Sự tương tác giữa kiểu gene và môi trường | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Mức phản ứng của kiểu gene và vận dụng thực tiễn | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Khái niệm, vai trò của chọn, tạo giống bằng lai hữu tính | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Một số thành tựu chọn, tạo giống vật nuôi, cây trồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B17 — Bài 17: Thực hành: Thí nghiệm về thường biến ở cây trồng
- MUC_I_II: I–II. Yêu cầu cần đạt và chuẩn bị | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III_1: III.1. Nguyên lí thí nghiệm thường biến | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III_2A_C: III.2a–c. Chuẩn bị đất, trồng cây, tưới nước | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III_2D_IV: III.2d–e và IV. Theo dõi, xử lí, thu hoạch | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B18 — Bài 18: Di truyền học quần thể
- MUC_I: I. Quần thể và các đặc trưng di truyền của quần thể | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II_1: II.1. Quần thể ngẫu phối | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II_2: II.2. Định luật Hardy – Weinberg | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: III. Quần thể tự thụ phấn và quần thể giao phối gần | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B19 — Bài 19: Các bằng chứng tiến hoá
- MUC_I: I. Bằng chứng hoá thạch | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Bằng chứng giải phẫu so sánh | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III_1: III.1. Bằng chứng tế bào học | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III_2: III.2. Bằng chứng phân tử | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B20 — Bài 20: Quan niệm của Darwin về chọn lọc tự nhiên và hình thành loài
- MUC_I_1: I.1. Quan sát các loài sinh vật trong tự nhiên | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-20/hinh-x05.jpg
- MUC_I_2: I.2. Quan sát các giống vật nuôi và cây trồng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Đề xuất giả thuyết chọn lọc tự nhiên giải thích quá trình hình thành loài | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: III. Kiểm chứng giả thuyết | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B21 — Bài 21: Học thuyết tiến hoá tổng hợp hiện đại
- MUC_I: I. Khái niệm tiến hoá nhỏ | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Các nhân tố tiến hoá | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III: III. Hình thành đặc điểm thích nghi | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_IV: IV. Loài và cơ chế hình thành loài | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B22 — Bài 22: Tiến hoá lớn và quá trình phát sinh chủng loại
- MUC_I: I. Tiến hoá lớn | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_II: II. Quá trình phát sinh sự sống trên Trái Đất | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_III_IV: III–IV. Sự phát triển của sinh vật qua các đại địa chất và sơ đồ cây sự sống | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_V: V. Quá trình phát sinh loài người | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B23 — Bài 23: Môi trường và các nhân tố sinh thái
- MUC_1: 1. Môi trường sống của sinh vật | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Nhân tố sinh thái vô sinh và hữu sinh | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Giới hạn sinh thái và ổ sinh thái | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-23/hinh-23.5-2.png
- MUC_4: 4. Sự thích nghi của sinh vật với môi trường | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B24 — Bài 24: Sinh thái học quần thể
- MUC_1: 1. Khái niệm và quan hệ trong quần thể | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Kích thước, mật độ và kiểu phân bố | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Cấu trúc tuổi, giới tính và tăng trưởng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Biến động số lượng và cân bằng quần thể | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B25 — Bài 25: Thực hành: Xác định một số đặc trưng cơ bản của quần thể sinh vật
- MUC_1: 1. Mục đích và chuẩn bị thực hành | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Xác định mật độ, kích thước bằng ô tiêu chuẩn | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Phương pháp bắt, thả, bắt lại và kiểu phân bố | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Xử lí số liệu, báo cáo và lưu ý sai số | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B26 — Bài 26: Quần xã sinh vật
- MUC_1: 1. Khái niệm và đặc trưng thành phần loài | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Cấu trúc không gian của quần xã | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Quan hệ hỗ trợ giữa các loài | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-26/hinh-x10.jpg
- MUC_4: 4. Quan hệ đối kháng và cân bằng sinh học | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-26/hinh-x10.jpg

### SH12_B27 — Bài 27: Thực hành: Tìm hiểu cấu trúc dinh dưỡng của quần xã trong tự nhiên
- MUC_1: 1. Mục đích và chuẩn bị thực hành | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Khảo sát loài và quan hệ dinh dưỡng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Phân loại vai trò dinh dưỡng và bậc dinh dưỡng | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Xây dựng chuỗi, lưới thức ăn và báo cáo | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B28 — Bài 28: Hệ sinh thái
- MUC_1: 1. Khái niệm hệ sinh thái | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Thành phần cấu trúc của hệ sinh thái | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-28/hinh-28.1-2.png
- MUC_3: 3. Các kiểu hệ sinh thái tự nhiên | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Hệ sinh thái nhân tạo và vai trò con người | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-28/hinh-28.2.png

### SH12_B29 — Bài 29: Trao đổi chất và chuyển hóa năng lượng trong hệ sinh thái
- MUC_1: 1. Chuỗi thức ăn và lưới thức ăn | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Bậc dinh dưỡng và tháp sinh thái | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Dòng năng lượng và hiệu suất sinh thái | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-29/hinh-29.4-2.png
- MUC_4: 4. Trao đổi vật chất trong hệ sinh thái | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B30 — Bài 30: Diễn thế sinh thái
- MUC_1: 1. Khái niệm diễn thế sinh thái | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Diễn thế nguyên sinh và thứ sinh | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-30/hinh-30.1-2.png
- MUC_3: 3. Nguyên nhân và xu hướng diễn thế | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Ý nghĩa và ứng dụng của diễn thế | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B31 — Bài 31: Sinh quyển, khu sinh học và chu trình sinh - địa - hóa
- MUC_1: 1. Sinh quyển là lớp vỏ sống của Trái Đất | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Khu sinh học trên cạn và dưới nước | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Chu trình cacbon và chu trình nước | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Chu trình nitơ, photpho và bảo vệ sinh quyển | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B32 — Bài 32: Thực hành: Thiết kế hệ sinh thái nhân tạo
- MUC_1: 1. Mục tiêu và nguyên tắc thiết kế hệ sinh thái nhân tạo | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Chuẩn bị dụng cụ, vật liệu và sinh vật | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Cách tiến hành thiết kế, vận hành và theo dõi hệ sinh thái nhân tạo | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Báo cáo kết quả, đánh giá và rút kinh nghiệm | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B33 — Bài 33: Sinh thái học phục hồi và bảo tồn đa dạng sinh vật
- MUC_1: 1. Khái niệm và nguyên nhân suy thoái hệ sinh thái | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Sinh thái học phục hồi: mục tiêu và biện pháp | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Bảo tồn đa dạng sinh vật: bảo tồn tại chỗ và chuyển chỗ | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Vai trò của con người, pháp luật và cộng đồng trong bảo tồn | nguồn: da-co-so-muc | anh_sgk: chưa gắn

### SH12_B34 — Bài 34: Phát triển bền vững
- MUC_1: 1. Khái niệm và mục tiêu phát triển bền vững | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-34/hinh-34.1-3.jpg
- MUC_2: 2. Ba trụ cột kinh tế, xã hội và môi trường | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-34/hinh-34.1-3.jpg
- MUC_3: 3. Nguyên tắc và thách thức của phát triển bền vững | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-34/hinh-34.1-3.jpg
- MUC_4: 4. Biện pháp phát triển bền vững và trách nhiệm của học sinh | nguồn: da-co-so-muc | anh_sgk: sgk-lib/sinh/12/bai-34/hinh-34.1-3.jpg

### SH12_B35 — Bài 35: Dự án: Tìm hiểu thực trạng bảo tồn sinh thái tại địa phương và đề xuất giải pháp bảo tồn
- MUC_1: 1. Mục tiêu và lựa chọn đối tượng, địa điểm dự án | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_2: 2. Thu thập thông tin, khảo sát thực trạng bảo tồn tại địa phương | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_3: 3. Phân tích nguyên nhân, đánh giá thực trạng bảo tồn | nguồn: da-co-so-muc | anh_sgk: chưa gắn
- MUC_4: 4. Đề xuất giải pháp, báo cáo và thuyết trình dự án | nguồn: da-co-so-muc | anh_sgk: chưa gắn

## Thẻ giảng chưa gắn anh_sgk (kèm lí do)

- CNNN10_B01 MUC_I: I. Vai trò và triển vọng của trồng trọt trong bối cảnh cách mạng công nghiệp 4.0 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B01 MUC_II: II. Một số thành tựu ứng dụng công nghệ cao trong trồng trọt ở Việt Nam — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B01 MUC_III: III. Một số thành tựu ứng dụng công nghệ cao trong trồng trọt trên thế giới — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B01 MUC_IV: IV. Yêu cầu cơ bản với người lao động của một số ngành nghề phổ biến trong trồng trọt — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B02 MUC_I: I. Phân loại cây trồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B02 MUC_II: II. Một số yếu tố chính trong trồng trọt — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B03 MUC_I: I. Khái niệm về đất trồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B03 MUC_II: II. Các thành phần và vai trò cơ bản của đất trồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B03 MUC_III: III.1. Keo đất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B03 MUC_IV: III.2. Một số tính chất của đất trồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B04 MUC_I: I.1. Chọn cây trồng phù hợp với từng loại đất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B04 MUC_II: I.3. Canh tác bền vững — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B04 MUC_III: II.1. Cải tạo đất chua — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B04 MUC_IV: II.2. Cải tạo đất mặn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B04 MUC_V: II.3. Cải tạo đất xám bạc màu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B05 MUC_I: I. Giới thiệu giá thể trồng cây — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B05 MUC_II: II.1. Giá thể than bùn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B05 MUC_III: II.2. Giá thể mùn cưa — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B05 MUC_IV: II.3. Giá thể trấu hun — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B05 MUC_V: II.4. Giá thể xơ dừa — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B05 MUC_VI: III.1. Giá thể perlite — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B05 MUC_VII: III.2. Giá thể gốm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B06 MUC_I: I.1. Chuẩn bị xác định độ chua của đất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B06 MUC_II: I.2. Các bước thực hành xác định độ chua của đất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B06 MUC_III: I.3. Đánh giá kết quả độ chua của đất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B06 MUC_IV: II.1. Chuẩn bị xác định độ mặn của đất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B06 MUC_V: II.2. Các bước thực hành xác định độ mặn của đất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B06 MUC_VI: II.3. Đánh giá kết quả độ mặn của đất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B07 MUC_I: I. Phân bón và vai trò của phân bón — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B07 MUC_II: II.1. Phân bón hóa học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B07 MUC_III: II.2. Phân bón hữu cơ — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B07 MUC_IV: II.3. Phân bón vi sinh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B10 MUC_I: I. Chuẩn bị — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B10 MUC_VI: III. Thu hoạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B11 MUC_I: I. Khái niệm giống cây trồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B11 MUC_II: I. Ba loại giống: giống bản địa, giống nhập nội và giống lai — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B11 MUC_VI: II. Vai trò của giống cây trồng đối với cơ giới hoá trong sản xuất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B12 MUC_II: I. Chọn lọc cá thể — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B13 MUC_I: I. Các cấp giống cây trồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B13 MUC_III: II. Nhân giống vô tính: Giâm cành — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B13 MUC_IV: II. Nhân giống vô tính: Chiết cành — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B13 MUC_V: II. Nhân giống vô tính: Ghép — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B14 MUC_I: I. Ghép đoạn cành: Chuẩn bị — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B14 MUC_II: I. Ghép đoạn cành: Các bước thực hành (Bước 1–2) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B14 MUC_III: I. Ghép đoạn cành: Các bước thực hành (Bước 3–4) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B14 MUC_IV: II. Ghép chữ T: Chuẩn bị — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B14 MUC_V: II. Ghép chữ T: Các bước thực hành (Bước 1–2) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B14 MUC_VI: II. Ghép chữ T: Các bước thực hành (Bước 3–4) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B15 MUC_I: I. Khái niệm sâu hại, bệnh hại — 1. Sâu hại — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B15 MUC_II: I. Khái niệm sâu hại, bệnh hại — 2. Bệnh hại — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B15 MUC_IV: III. Một số biện pháp phòng trừ — 1. Biện pháp canh tác; 2. Biện pháp cơ giới, vật lí — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B15 MUC_V: III. Một số biện pháp phòng trừ — 3. Biện pháp sinh học; 4. Biện pháp hóa học; 5. Biện pháp quản lí dịch hại tổng hợp — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B16 MUC_I: I.1. Sâu tơ hại rau — a) Đặc điểm hình thái, sinh học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B16 MUC_II: I.1. Sâu tơ hại rau — b) Đặc điểm gây hại; c) Biện pháp phòng trừ — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B16 MUC_III: I.2. Rầy nâu hại lúa — a) Đặc điểm hình thái, sinh học; b) Đặc điểm gây hại — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B16 MUC_IV: I.2. Rầy nâu hại lúa — c) Biện pháp phòng trừ — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B16 MUC_V: I.3. Sâu keo mùa thu — Đặc điểm hình thái, sinh học; gây hại và phòng trừ — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B16 MUC_VI: I.4. Ruồi đục quả — Đặc điểm hình thái, sinh học; gây hại và phòng trừ — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B17 MUC_I: I.1. Bệnh thán thư — a) Tác nhân gây hại và đặc điểm nhận biết — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B17 MUC_II: I.1. Bệnh thán thư — b) Biện pháp phòng trừ — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B17 MUC_VI: II. Nhận biết một số bệnh hại cây trồng thường gặp — 1. Chuẩn bị; 2. Các bước thực hành; 3. Thực hành; 4. Đánh giá kết quả — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B19 MUC_II: I. Bước 1: Làm đất, bón phân lót — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B19 MUC_V: II. Cơ giới hóa trong trồng trọt — Khái niệm, vai trò và ứng dụng trong làm đất, gieo trồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B21 MUC_III: II. Một số phương pháp chế biến thông thường — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B21 MUC_IV: III.1. Công nghệ sấy lạnh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B21 MUC_VI: IV. Thực hành chế biến xirô từ quả + Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B22 MUC_I: Mở đầu: Mục tiêu bài học dự án trồng hoa trong chậu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B22 MUC_II: I.1. Thu thập thông tin — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B22 MUC_III: I.2. Lựa chọn đối tượng, dụng cụ và thiết bị + I.3. Tính toán chi phí — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B22 MUC_IV: I.4. Báo cáo — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B22 MUC_V: II.1. Chuẩn bị + II.2.a. Gieo trồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B22 MUC_VI: II.2.b. Chăm sóc + II.3. Đánh giá + Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B23 MUC_I: Mở đầu: Mục tiêu bài học trồng trọt công nghệ cao — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B23 MUC_II: I. Trồng trọt công nghệ cao — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B23 MUC_III: II.1. Ưu điểm của trồng trọt công nghệ cao — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B23 MUC_IV: II.2. Hạn chế của trồng trọt công nghệ cao — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B23 MUC_V: III. Thực trạng phát triển nông nghiệp công nghệ cao ở Việt Nam — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B23 MUC_VI: Luyện tập + Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B24 MUC_I: Mở đầu: Mục tiêu bài học một số công nghệ cao trong trồng trọt — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B24 MUC_II: I. Công nghệ nhà kính — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B24 MUC_V: III. Ứng dụng công nghệ Internet kết nối vạn vật trong trồng trọt — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B24 MUC_VI: Luyện tập + Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B25 MUC_IV: II.1. Kĩ thuật thuỷ canh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B25 MUC_V: II.2. Kĩ thuật khí canh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B26 MUC_VI: Luyện tập và Vận dụng trang 136 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B27 MUC_IV: III. Ứng dụng công nghệ vi sinh trong bảo vệ môi trường trong trồng trọt — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B27 MUC_V: Luyện tập trang 139 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B27 MUC_VI: Vận dụng trang 139 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B28 MUC_I: Mở đầu: Vì sao dùng rơm, rạ để trồng nấm rơm? — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B28 MUC_II: 1. Chuẩn bị: Dụng cụ và nguyên vật liệu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B28 MUC_V: 3. Thực hành theo nhóm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN10_B28 MUC_VI: 4. Đánh giá kết quả thực hành — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B01 MUC_I: Mở đầu: Chăn nuôi trong đời sống con người — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B01 MUC_IV: II. Thành tựu trong xử lí chất thải và bảo vệ môi trường — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B01 MUC_V: III. Triển vọng của chăn nuôi trong bối cảnh cách mạng công nghiệp 4.0 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B01 MUC_VI: IV. Yêu cầu cơ bản đối với người lao động trong chăn nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B02 MUC_I: Mở đầu: Vật nuôi được phân loại như thế nào — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B02 MUC_II: I. Phân loại vật nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B02 MUC_III: II. Chăn thả tự do — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B02 MUC_V: III. Xu hướng phát triển của chăn nuôi ở Việt Nam và trên thế giới — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B02 MUC_VI: Luyện tập – Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B03 MUC_I: Mở đầu: Bốn giống gà trong Hình 3.1 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B03 MUC_II: I.1. Khái niệm giống vật nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B03 MUC_IV: II. Vai trò của giống đối với năng suất chăn nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B03 MUC_VI: Luyện tập – Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B04 MUC_I: Mở đầu: Chọn giống vật nuôi là gì? — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B04 MUC_II: I. Khái niệm chọn giống vật nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B04 MUC_III: II. Các chỉ tiêu cơ bản — Ngoại hình và thể chất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B04 MUC_V: III. Các phương pháp chọn giống vật nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B04 MUC_VI: Luyện tập – Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B05 MUC_I: Mở đầu: Nhân giống vật nuôi là gì? — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B05 MUC_IV: II. Khái niệm lai giống — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B05 MUC_VI: II. Lai gây thành, lai xa — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B06 MUC_I: Mở đầu: Chọn và nhân giống vật nuôi là gì? — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B06 MUC_II: I. Công nghệ cấy truyền phôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B06 MUC_IV: II. Công nghệ thụ tinh trong ống nghiệm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B07 MUC_I: Mở đầu: Thức ăn chăn nuôi là gì? — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B07 MUC_V: III. Tiêu chuẩn ăn của vật nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B07 MUC_VI: IV. Khẩu phần ăn, nguyên tắc lập khẩu phần — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B08 MUC_II: I. Phương pháp sản xuất thức ăn truyền thống — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B08 MUC_IV: II. Phương pháp chế biến vật lí và hóa học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B08 MUC_VI: III. Ứng dụng công nghệ cao — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B09 MUC_V: II.3a Sử dụng chất bảo quản có nguồn gốc sinh học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B10 MUC_I: Mở đầu: Cách chế biến, bảo quản thức ăn cho vật nuôi và những vấn đề cần chú ý — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B11 MUC_I: Mở đầu: Bệnh ở vật nuôi là gì? Tác hại của bệnh và vai trò của phòng, trị bệnh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B11 MUC_II: I.1 Khái niệm bệnh — một số bệnh phổ biến, nguyên nhân và biểu hiện chung — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B11 MUC_III: I.2 Vai trò của phòng, trị bệnh đối với vật nuôi — bảo vệ vật nuôi và tăng sức đề kháng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B11 MUC_IV: I.2 Vai trò đối với hiệu quả chăn nuôi, sức khỏe con người và môi trường — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B12 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B12 MUC_II: I.1 Đặc điểm và nguyên nhân gây bệnh dịch tả lợn cổ điển — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B12 MUC_III: I.2 Biện pháp phòng, trị bệnh dịch tả lợn cổ điển — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B12 MUC_IV: II. Bệnh tai xanh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B12 MUC_V: III. Bệnh tụ huyết trùng lợn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B12 MUC_VI: Luyện tập, Vận dụng và Kết nối năng lực — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B13 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B13 MUC_II: I.1 Đặc điểm và nguyên nhân gây bệnh Newcastle ở gia cầm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B13 MUC_III: I.2 Biện pháp phòng, trị bệnh Newcastle ở gia cầm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B13 MUC_IV: II. Bệnh cúm gia cầm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B13 MUC_V: III. Bệnh tụ huyết trùng gia cầm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B13 MUC_VI: Luyện tập, Vận dụng và Kết nối năng lực — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B14 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B14 MUC_IV: II.1 Đặc điểm và nguyên nhân gây bệnh tụ huyết trùng ở trâu, bò — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B14 MUC_V: II.2 Biện pháp phòng, trị bệnh tụ huyết trùng ở trâu, bò — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B14 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B15 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B16 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B16 MUC_II: I.1 Một số yêu cầu chung về chuồng nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B16 MUC_III: I.2 Các kiểu chuồng nuôi phổ biến — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B16 MUC_IV: I.3 Một số yêu cầu chuồng hở cho các vật nuôi phổ biến — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B16 MUC_V: II. Biện pháp đảm bảo vệ sinh chuồng nuôi và bảo vệ môi trường trong chăn nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B16 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B17 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B17 MUC_II: I. Quy trình nuôi dưỡng và chăm sóc gà đẻ trứng, chuồng nuôi và thức ăn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B17 MUC_IV: II. Quy trình nuôi dưỡng và chăm sóc lợn thịt — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B17 MUC_V: III. Quy trình nuôi dưỡng và chăm sóc bò sữa — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B17 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B18 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B18 MUC_IV: II. Quy trình chăn nuôi VietGAP, bước 1 đến bước 3 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B18 MUC_V: II. Quy trình chăn nuôi VietGAP, bước 4 đến bước 7 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B18 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B19 MUC_III: II.1. Mô hình chăn nuôi gà đẻ thu trứng tự động — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B19 MUC_IV: II.2. Mô hình sử dụng robot trong chăn nuôi bò — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B19 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B20 MUC_II: I.1. Khái niệm và vai trò của bảo quản sản phẩm chăn nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B20 MUC_III: I.2a. Công nghệ bảo quản lạnh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B20 MUC_IV: I.2b. Công nghệ xử lí nhiệt độ cao: thanh trùng và tiệt trùng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B20 MUC_VI: II.2b. Sữa lên men và Luyện tập, Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B21 MUC_III: I.2. Xác vật nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B21 MUC_VI: Kết nối năng lực, Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B22 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B22 MUC_II: I.1. Khí sinh học và hố sinh học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B22 MUC_III: I.2. Ủ phân compost — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B22 MUC_IV: I.3. Xử lí nhiệt, I.4. Lọc khí thải và khí nhà kính — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN11_B22 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B01 MUC_I: Mở đầu: Vai trò và triển vọng của lâm nghiệp — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B01 MUC_II: I.1. Vai trò của lâm nghiệp đối với đời sống con người — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B01 MUC_IV: II. Triển vọng của lâm nghiệp — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B01 MUC_V: III. Đặc trưng sản xuất lâm nghiệp và IV. Yêu cầu với người lao động — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B01 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B02 MUC_II: I. Một số hoạt động lâm nghiệp cơ bản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B02 MUC_V: Luyện tập 1 và Luyện tập 2 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B02 MUC_VI: Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B03 MUC_I: Mở đầu: Trồng và chăm sóc rừng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B03 MUC_III: I.2. Vai trò của chăm sóc rừng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B03 MUC_IV: II. Nhiệm vụ của trồng rừng và chăm sóc rừng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B03 MUC_V: III. Luyện tập 1 và Luyện tập 2 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B03 MUC_VI: IV. Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B04 MUC_III: II.1. Giai đoạn non và giai đoạn gần thành thục — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B04 MUC_IV: II.2. Giai đoạn thành thục và giai đoạn già cỗi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B04 MUC_V: III. Luyện tập 1 và Luyện tập 2 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B04 MUC_VI: IV. Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B05 MUC_I: Mở đầu: Trồng rừng vào thời gian nào, đúng kĩ thuật là gì — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B05 MUC_II: I.1. Thời vụ trồng rừng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B05 MUC_III: I.2. Kĩ thuật trồng rừng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B05 MUC_IV: II. Chăm sóc rừng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B05 MUC_V: III. Luyện tập 1, Luyện tập 2 và Luyện tập 3 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B05 MUC_VI: IV. Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B06 MUC_I: Mở đầu: Thực trạng bảo vệ và khai thác rừng ở nước ta — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B06 MUC_II: I. Ý nghĩa của việc bảo vệ và khai thác rừng bền vững — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B06 MUC_III: II. Nhiệm vụ của bảo vệ và khai thác rừng bền vững — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B06 MUC_IV: III. Thực trạng trồng, chăm sóc, bảo vệ và khai thác rừng ở nước ta — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B06 MUC_V: III. Luyện tập 1 và Luyện tập 2 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B06 MUC_VI: IV. Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B07 MUC_IV: Kết nối năng lực: Vì sao không khai thác trắng ở nơi dốc cao, mưa nhiều — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B07 MUC_V: III. Luyện tập 1 và Luyện tập 2 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B07 MUC_VI: IV. Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B08 MUC_III: II. Triển vọng và xu hướng phát triển thuỷ sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B08 MUC_IV: III. Yêu cầu cơ bản đối với người lao động — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B08 MUC_V: Kết nối năng lực và Luyện tập: Xu hướng phát triển thuỷ sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B08 MUC_VI: IV. Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B09 MUC_I: Mở đầu: Thuỷ sản gồm những nhóm nào? — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B09 MUC_II: I.1. Phân loại thuỷ sản theo nguồn gốc — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B09 MUC_III: I.2. Phân loại thuỷ sản theo đặc tính sinh vật học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B09 MUC_IV: II. Một số phương thức nuôi thuỷ sản ở Việt Nam — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B09 MUC_V: Luyện tập: Phân loại thuỷ sản và phương thức nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B09 MUC_VI: IV. Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B10 MUC_II: I.1. Yêu cầu thuỷ lí — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B10 MUC_III: I.2. Yêu cầu thuỷ hoá — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B10 MUC_IV: I.3. Yêu cầu thuỷ sinh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B10 MUC_VI: III–IV. Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B11 MUC_III: II.1. Quản lí nguồn nước trước khi nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B11 MUC_IV: II.2. Quản lí nguồn nước trong quá trình nuôi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B11 MUC_V: II.3 và III. Quản lí nguồn nước sau khi nuôi và xác định chỉ tiêu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B11 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B12 MUC_IV: II.1 và II.2. Công nghệ sinh học xử lí chất thải hữu cơ và khí độc — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B12 MUC_V: II.3 và Kết nối năng lực: Công nghệ sinh học xử lí vi sinh vật gây hại — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B12 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B13 MUC_I: Mở đầu: Giống thuỷ sản là gì? Chúng có vai trò như thế nào? — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B13 MUC_II: I.1. Khái niệm giống thuỷ sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B13 MUC_III: I.2. Yêu cầu về con giống thương phẩm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B13 MUC_IV: II.1 và Kết nối năng lực: Giống quyết định năng suất nuôi thuỷ sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B13 MUC_V: II.2 và Kết nối năng lực: Giống quy định chất lượng sản phẩm thuỷ sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B13 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B14 MUC_I: Mở đầu: Cá và tôm thường sinh sản vào mùa nào trong năm? — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B14 MUC_II: I.1. Đặc điểm sinh sản của cá — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B14 MUC_III: I.2 và Kết nối năng lực: Đặc điểm sinh sản của tôm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B14 MUC_IV: II.1. Kĩ thuật ương nuôi cá giống — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B14 MUC_V: II.2. Kĩ thuật ương nuôi tôm giống trong bể — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B14 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B15 MUC_III: II.1. Sử dụng các chất kích thích sinh sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B15 MUC_IV: II.2. Điều khiển giới tính động vật thuỷ sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B15 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B16 MUC_II: I.1. Khái niệm thức ăn thuỷ sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B16 MUC_IV: II. Vai trò của thức ăn hỗn hợp và chất bổ sung — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B16 MUC_V: II. Vai trò của thức ăn tươi sống và nguyên liệu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B16 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B17 MUC_III: I. Bảo quản thức ăn tươi sống và nguyên liệu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B18 MUC_IV: II. Ứng dụng công nghệ sinh học trong bảo quản thức ăn thuỷ sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B18 MUC_V: Luyện tập 1 và 2 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B18 MUC_VI: Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B19 MUC_II: I. Nuôi cá rô phi trong lồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B19 MUC_III: I. Nuôi cá rô phi trong lồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B19 MUC_IV: II. Kĩ thuật nuôi tôm thẻ chân trắng trong ao — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B19 MUC_V: III. Kĩ thuật nuôi ngao Bến Tre ngoài bãi triều — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B19 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B20 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B21 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B22 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B22 MUC_II: I. Một số phương pháp bảo quản thuỷ sản phổ biến — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B22 MUC_IV: II. Một số phương pháp chế biến thuỷ sản phổ biến — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B22 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B23 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B23 MUC_II: I. Khái niệm bệnh thủy sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B23 MUC_III: II. Vai trò của phòng, trị bệnh đối với các loài thủy sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B23 MUC_IV: II. Vai trò của phòng, trị bệnh đối với hiệu quả nuôi trồng thủy sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B23 MUC_V: II. Vai trò của phòng, trị bệnh thủy sản đối với môi trường sinh thái — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B23 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B24 MUC_IV: I–IV. Biện pháp phòng, trị bệnh: a) Phòng bệnh (mục 2 của từng bệnh) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B24 MUC_V: I–IV. Biện pháp phòng, trị bệnh: b) Trị bệnh (mục 2 của từng bệnh) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B24 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B25 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B26 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- CNNN12_B27 MUC_VI: Luyện tập và Vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B01 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B01 MUC_II: I. Sinh học và các lĩnh vực của sinh học: 1. Khái niệm và đối tượng của sinh học; 2. Mục tiêu của sinh học; 3. Các lĩnh vực nghiên cứu của sinh học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B01 MUC_III: I. Sinh học và các lĩnh vực của sinh học: 4. Vai trò của sinh học; 5. Sinh học trong tương lai — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B01 MUC_IV: II. Các ngành nghề liên quan đến sinh học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B01 MUC_V: III. Sinh học với sự phát triển bền vững và những vấn đề xã hội — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B01 MUC_VI: Dừng lại và suy ngẫm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B02 MUC_I: Mở đầu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B02 MUC_III: II. Các thiết bị nghiên cứu và học tập môn Sinh học: 1. Kính hiển vi; 2. Máy li tâm; 3. Các thiết bị khác — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B02 MUC_V: IV. Tin sinh học – Công cụ nghiên cứu và học tập môn Sinh học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B02 MUC_VI: Luyện tập và vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B03 MUC_V: II. Đặc điểm chung của thế giới sống: 3. Thế giới sống liên tục tiến hóa — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B03 MUC_VI: Luyện tập và vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B04 MUC_I: Mở đầu; I. Khái quát về học thuyết tế bào — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B04 MUC_V: III. Nước và vai trò của nước đối với sự sống: 2. Vai trò sinh học của nước đối với tế bào — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B04 MUC_VI: Luyện tập và vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B05 MUC_I: Mở đầu; I. Khái niệm và thành phần cấu tạo của các phân tử sinh học trong tế bào — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B05 MUC_II: II. Các phân tử sinh học: 1. Carbohydrate – chất đường bột — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B05 MUC_III: II. Các phân tử sinh học: 2. Lipid – chất béo — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B05 MUC_V: II. Các phân tử sinh học: 4. Nucleic acid — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B05 MUC_VI: Luyện tập và vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B06 MUC_I: I. Yêu cầu cần đạt — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B06 MUC_II: II. Chuẩn bị: 1. Dụng cụ, thiết bị; 2. Nguyên liệu, hoá chất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B06 MUC_III: III. Cách tiến hành thí nghiệm: 1. Nhận biết đường glucose — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B06 MUC_IV: III. Cách tiến hành thí nghiệm: 2. Nhận biết lipid bằng phép thử nhũ tương — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B06 MUC_V: III. Cách tiến hành thí nghiệm: 3. Nhận biết protein bằng phép thử Biuret — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B06 MUC_VI: IV. Thu hoạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B07 MUC_I: I. Đặc điểm chung của tế bào nhân sơ — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B07 MUC_VI: Luyện tập và vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B08 MUC_II: II. Cấu tạo tế bào nhân thực: 2. Ribosome – “nhà máy” tổng hợp protein; 3. Lưới nội chất – “bến cảng” và “nhà máy” tổng hợp sinh học; 4. Bộ máy Golgi – nơi phân loại, đóng gói và phân phối sản phẩm của tế bào — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B08 MUC_III: II. Cấu tạo tế bào nhân thực: 5. Lysosome – “nhà máy” tái chế rác thải và chế biến thức ăn của tế bào; 6. Không bào – “túi bảo dưỡng” đa năng của tế bào; 7. Peroxisome – bào quan giải độc và chuyển hóa lipid — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B08 MUC_VI: Luyện tập và vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B09 MUC_I: I. Yêu cầu cần đạt; II. Chuẩn bị: 1. Dụng cụ, thiết bị — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B09 MUC_II: II. Chuẩn bị: 2. Nguyên liệu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B09 MUC_III: III. Cách tiến hành: 1. Làm tiêu bản và quan sát tế bào nhân sơ (vi khuẩn) – Bước 1. Cố định mẫu; Bước 2. Nhuộm mẫu vật; Bước 3. Rửa mẫu nhuộm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B09 MUC_IV: III. Cách tiến hành: 1. Làm tiêu bản và quan sát tế bào nhân sơ (vi khuẩn) – Bước 4. Quan sát tiêu bản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B09 MUC_V: III. Cách tiến hành: 2. Làm tiêu bản hiển vi và quan sát tế bào nhân thực — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B09 MUC_VI: IV. Thu hoạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B10 MUC_I: Mở đầu; I. Khái niệm trao đổi chất qua màng tế bào — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B10 MUC_VI: Luyện tập và vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B11 MUC_I: I. Yêu cầu cần đạt; II. Chuẩn bị — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B11 MUC_II: III. Cách tiến hành: 1. Nguyên lí — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B11 MUC_III: III. Cách tiến hành: 2. Quy trình thí nghiệm: a) Thí nghiệm co nguyên sinh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B11 MUC_IV: III. Cách tiến hành: 2. Quy trình thí nghiệm: b) Thí nghiệm phản co nguyên sinh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B11 MUC_V: IV. Thu hoạch: Kết quả, giải thích, kết luận — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B11 MUC_VI: IV. Thu hoạch: Báo cáo thực hành và trả lời câu hỏi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B13 MUC_I: Mở đầu; I. Khái quát về năng lượng và sự chuyển hóa: 1. Các dạng năng lượng trong tế bào — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B13 MUC_III: I. Khái quát về năng lượng và sự chuyển hóa: 3. Sự chuyển hóa vật chất và năng lượng trong tế bào — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B13 MUC_IV: II. Enzyme: 1. Khái niệm, cấu trúc và cơ chế hoạt động của enzyme — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B13 MUC_VI: Luyện tập và vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B14 MUC_I: Mở đầu; I. Phân giải các chất và giải phóng năng lượng trong tế bào: 1. Khái niệm phân giải các chất và các con đường phân giải — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B14 MUC_VI: Luyện tập và vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B15 MUC_I: I. Yêu cầu cần đạt — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B15 MUC_II: III. Cách tiến hành: 1. Thí nghiệm phân tích ảnh hưởng của một số yếu tố đến hoạt tính của enzyme phân hủy protein — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B15 MUC_III: IV. Thu hoạch: Kết quả thí nghiệm phân tích ảnh hưởng của một số yếu tố đến hoạt tính của enzyme phân hủy protein — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B15 MUC_IV: III. Cách tiến hành: 2. Thí nghiệm kiểm tra hoạt tính thủy phân tinh bột của enzyme amylase — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B15 MUC_V: IV. Thu hoạch: Kết quả thí nghiệm kiểm tra hoạt tính thủy phân tinh bột của enzyme amylase — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B15 MUC_VI: IV. Thu hoạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B16 MUC_I: I. Chu kì tế bào ở sinh vật nhân thực — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B16 MUC_III: I. Chu kì tế bào ở sinh vật nhân thực — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B16 MUC_IV: II. Nguyên phân: 1. Phân chia nhân — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B16 MUC_V: II. Nguyên phân: 2. Phân chia tế bào chất; 3. Ý nghĩa của nguyên phân — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B16 MUC_VI: III. Bệnh ung thư: 1. Cơ sở khoa học về bệnh ung thư; 2. Tình trạng ung thư ở Việt Nam và cách phòng tránh bệnh ung thư — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B17 MUC_V: II. Các yếu tố ảnh hưởng đến giảm phân — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B18 MUC_I: II. Chuẩn bị: 1. Dụng cụ; 2. Hóa chất; 3. Mẫu vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B18 MUC_II: III. Cách tiến hành: 1. Thực hành: làm và quan sát tiêu bản quá trình nguyên phân của tế bào: Bước 1. Cố định mẫu; Bước 2. Nhuộm mẫu vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B18 MUC_III: III. Cách tiến hành: 1. Thực hành: làm và quan sát tiêu bản quá trình nguyên phân của tế bào: Bước 3. Làm tiêu bản; Bước 4. Quan sát tiêu bản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B18 MUC_IV: III. Cách tiến hành: 2. Thực hành: làm và quan sát tiêu bản quá trình giảm phân của tế bào: Bước 1. Mổ châu chấu; Bước 2. Cố định mẫu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B18 MUC_V: III. Cách tiến hành: 2. Thực hành: làm và quan sát tiêu bản quá trình giảm phân của tế bào: Bước 3. Làm tiêu bản; Bước 4. Quan sát tiêu bản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B18 MUC_VI: IV. Thu hoạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B19 MUC_I: I. Công nghệ tế bào động vật: 1. Khái niệm; 2. Nguyên lí — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B19 MUC_IV: II. Công nghệ tế bào thực vật: 1. Khái niệm; 2. Nguyên lí — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B19 MUC_VI: II. Công nghệ tế bào thực vật: 3. Thành tựu: c) Nuôi cấy hạt phấn hoặc noãn chưa thụ tinh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B20 MUC_II: I. Các nhóm vi sinh vật: Đặc điểm chung của vi sinh vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B20 MUC_IV: I. Các nhóm vi sinh vật: Đặc điểm chung của vi sinh vật (phân bố rộng) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B20 MUC_V: III. Một số phương pháp nghiên cứu vi sinh vật: 1. Phương pháp quan sát — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B21 MUC_III: II. Sinh trưởng của quần thể vi khuẩn: 1. Nuôi cấy không liên tục; 2. Nuôi cấy liên tục — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B21 MUC_IV: III. Các yếu tố ảnh hưởng đến sinh trưởng của quần thể vi sinh vật: 1. Các yếu tố vật lí; 2. Các yếu tố hóa học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B21 MUC_V: III. Các yếu tố ảnh hưởng đến sinh trưởng của quần thể vi sinh vật: 3. Kháng sinh, ý nghĩa của kháng sinh và tác hại của việc lạm dụng kháng sinh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B21 MUC_VI: IV. Các hình thức sinh sản ở vi sinh vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B22 MUC_II: II. Một số ứng dụng của vi sinh vật: 1. Cơ sở khoa học của việc ứng dụng vi sinh vật trong thực tiễn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B23 MUC_I: I. Yêu cầu cần đạt; III. Cách tiến hành: 1. Tìm hiểu về các sản phẩm của công nghệ vi sinh vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B23 MUC_II: II. Chuẩn bị — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B23 MUC_III: III. Cách tiến hành: 2. Quan sát tế bào vi khuẩn trong sữa chua — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B23 MUC_IV: III. Cách tiến hành: 3. Thực hành làm sữa chua — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B23 MUC_V: III. Cách tiến hành: 4. Thực hành làm dưa chua — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B23 MUC_VI: IV. Thu hoạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B24 MUC_I: I. Virus và các đặc điểm chung của virus — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B24 MUC_II: I. Virus và các đặc điểm chung của virus — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B24 MUC_VI: Luyện tập và vận dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B25 MUC_I: I. Cơ chế gây bệnh chung của virus — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B25 MUC_II: II. Một số bệnh do virus: 1. Hội chứng suy giảm miễn dịch mắc phải (AIDS) ở người — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B25 MUC_IV: II. Một số bệnh do virus: 3. Bệnh ở thực vật do virus — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B25 MUC_V: III. Một số thành tựu ứng dụng virus: 2. Sản xuất thuốc trừ sâu từ virus — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B25 MUC_VI: III. Một số thành tựu ứng dụng virus: 1. Chế tạo vaccine — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B26 MUC_I: I. Yêu cầu cần đạt — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B26 MUC_II: II. Chuẩn bị — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B26 MUC_III: III. Cách tiến hành: 1. Điều tra một số bệnh do virus ở người — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B26 MUC_IV: III. Cách tiến hành: 2. Điều tra một số bệnh ở cây trồng do virus gây ra tại địa phương — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B26 MUC_V: IV. Thu hoạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH10_B26 MUC_VI: III. Cách tiến hành: 2. Điều tra một số bệnh ở cây trồng do virus gây ra tại địa phương (Chú ý) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B02 MUC_I: I. Vai trò của nước và chất khoáng — 1. Vai trò của nước; 2. Vai trò của các nguyên tố khoáng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B02 MUC_II: II.1. Hấp thụ nước và khoáng ở rễ (a. Hấp thụ nước ở tế bào lông hút; b. Hấp thụ khoáng ở tế bào lông hút; c. Vận chuyển nước và chất khoáng từ lông hút vào mạch gỗ của rễ) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B02 MUC_III: II.2. Vận chuyển nước và các chất trong thân (a. Dòng mạch gỗ; b. Dòng mạch rây) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B03 MUC_V: III.1e. Cách tiến hành — 1. Thí nghiệm trao đổi nước ở thực vật, e. Thực hành tưới nước chăm sóc cây — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B03 MUC_VI: III.2. Cách tiến hành — 2. Thực hành trồng cây thuỷ canh, khí canh (a. Nguyên lí; b. Quy trình thực hành) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B04 MUC_I: I. Khái quát về quang hợp: 1. Khái niệm về quang hợp; 2. Vai trò của quang hợp — muc I.1-2 khong co hinh rieng trong kho; hinh he sac to thuoc I.3
- SH11_B05 MUC_I: I. Yêu cầu cần đạt + II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B05 MUC_II: III.1. Cách tiến hành — 1. Quan sát lục lạp trong tế bào thực vật (a. Nguyên lí; b. Quy trình thí nghiệm) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B05 MUC_III: III.2. Cách tiến hành — 2. Tách chiết các sắc tố trong lá cây (a. Nguyên lí; b. Quy trình thí nghiệm) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B05 MUC_V: III.4. Cách tiến hành — 4. Sự thải oxygen trong quang hợp (a. Nguyên lí; b. Quy trình thí nghiệm) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B05 MUC_VI: IV. Thu hoạch (1. Mục đích; 2. Kết quả và giải thích; 3. Trả lời câu hỏi) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B06 MUC_I: I. Khái quát về hô hấp ở thực vật — 1. Khái niệm; 2. Vai trò của hô hấp — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B06 MUC_IV: III. Các yếu tố ảnh hưởng đến hô hấp ở thực vật — 1. Nước; 2. Nhiệt độ; 3. Hàm lượng O2; 4. Hàm lượng CO2 — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B06 MUC_V: IV. Ứng dụng của hô hấp ở thực vật vào thực tiễn — 1. Hô hấp trong bảo quản nông sản; 2. Hô hấp trong trồng trọt — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B07 MUC_I: I. Yêu cầu cần đạt + III. Cách tiến hành — 1. Nguyên lí (mục đích thí nghiệm hạt nảy mầm thải CO2) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B07 MUC_IV: III. Cách tiến hành — 2. Quy trình thí nghiệm, cuối Bước 2 (để 2 chuông khoảng 1 giờ) + Bước 3. Quan sát hiện tượng và kết quả thí nghiệm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B07 MUC_V: III.2 Bước 3 (ghi kết quả và giải thích) + IV. Thu hoạch — 2. Kết quả và giải thích — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B07 MUC_VI: IV. Thu hoạch — 1. Mục đích; 2. Kết quả và giải thích; 3. Trả lời câu hỏi (biến thể hạt khô/hạt luộc chín và an toàn không phải đề mục SGK riêng) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B08 MUC_V: I.4. Đồng hoá và sử dụng chất dinh dưỡng + II. Ứng dụng — 1. Xây dựng chế độ ăn uống khoa học (a. Đủ năng lượng; b. Đủ các chất dinh dưỡng và khối lượng mỗi chất dinh dưỡng) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B08 MUC_VI: II. Ứng dụng — 2. Vai trò của việc sử dụng thực phẩm sạch trong đời sống; 3. Các bệnh về tiêu hoá và cách phòng tránh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B09 MUC_VI: III. Bệnh về hô hấp + IV. Lợi ích của luyện tập thể dục, thể thao đối với hô hấp — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B10 MUC_I: I. Khái quát hệ tuần hoàn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B10 MUC_III: III. Cấu tạo và hoạt động của tim (1. Cấu tạo tim; 2. Hoạt động của tim) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B10 MUC_IV: IV. Cấu tạo và hoạt động của hệ mạch (1. Cấu tạo của hệ mạch; 2. Hoạt động của hệ mạch) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B10 MUC_V: V. Điều hoà hoạt động tim mạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B11 MUC_I: I. Yêu cầu cần đạt + II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B11 MUC_III: III. Cách tiến hành — 2. Thực hành đo huyết áp — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B11 MUC_VI: III. Cách tiến hành — 5. Thí nghiệm tìm hiểu tác động của adrenalin lên hoạt động của tim ếch + IV. Thu hoạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B12 MUC_I: I. Nguyên nhân gây bệnh ở người và động vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B12 MUC_II: II. Khái niệm miễn dịch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B12 MUC_III: III. Miễn dịch không đặc hiệu (1. Hàng rào bảo vệ vật lí và hoá học; 2. Các đáp ứng không đặc hiệu) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B12 MUC_V: IV. Miễn dịch đặc hiệu — 4. Đáp ứng miễn dịch nguyên phát và thứ phát; 5. Dị ứng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B12 MUC_VI: V. Các bệnh phát sinh do chức năng hệ miễn dịch bị phá vỡ (1. Hội chứng suy giảm miễn dịch mắc phải; 2. Bệnh ung thư; 3. Bệnh tự miễn) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B13 MUC_I: I. Khái niệm và vai trò của bài tiết — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B13 MUC_IV: III. Cân bằng nội môi — 1. Khái niệm nội môi, cân bằng nội môi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B13 MUC_V: III. Cân bằng nội môi — 2. Một số cơ quan tham gia điều hoà cân bằng nội môi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B13 MUC_VI: IV. Vận dụng (1. Các biện pháp bảo vệ thận; 2. Một số bệnh về hệ tiết niệu và biện pháp phòng tránh; 3. Tầm quan trọng của việc xét nghiệm định kì các chỉ số sinh hoá liên quan đến cân bằng nội môi) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B14 MUC_I: I. KHÁI NIỆM VÀ VAI TRÒ CỦA CẢM ỨNG — 1. Khái niệm cảm ứng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B14 MUC_II: I. KHÁI NIỆM VÀ VAI TRÒ CỦA CẢM ỨNG — 2. Vai trò của cảm ứng đối với sinh vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B14 MUC_III: II. CƠ CHẾ CẢM ỨNG Ở SINH VẬT (đoạn mở đầu không đánh số nhỏ: bốn bộ phận tiếp nhận kích thích, dẫn truyền thông tin kích thích, xử lí thông tin và đáp ứng) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B16 MUC_I: II. CHUẨN BỊ (1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật) + III. CÁCH TIẾN HÀNH — 1. Nguyên lí — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B16 MUC_V: III. CÁCH TIẾN HÀNH — 3. Quan sát một số hình thức cảm ứng của thực vật trong tự nhiên — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B16 MUC_VI: IV. THU HOẠCH — 1. Mục đích; 2. Kết quả và giải thích; 3. Trả lời câu hỏi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B17 MUC_I: I. CÁC HÌNH THỨC CẢM ỨNG Ở ĐỘNG VẬT — 1. Cảm ứng ở động vật có hệ thần kinh lưới; 2. Cảm ứng ở động vật có hệ thần kinh chuỗi hạch; 3. Cảm ứng ở động vật có hệ thần kinh ống — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B17 MUC_II: II. TẾ BÀO THẦN KINH — 1. Cấu tạo của neuron; 2. Chức năng của neuron (a. Điện thế nghỉ và điện thế hoạt động; b. Lan truyền điện thế hoạt động) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B17 MUC_V: V. MỘT SỐ BỆNH DO TỔN THƯƠNG HỆ THẦN KINH VÀ CƠ CHẾ GIẢM ĐAU — 1. Bệnh do tổn thương hệ thần kinh; 2. Cơ chế giảm đau của thuốc giảm đau — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B17 MUC_VI: VI. BẢO VỆ HỆ THẦN KINH ĐỐI VỚI CHẤT KÍCH THÍCH — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B18 MUC_I: I. Khái niệm và vai trò của tập tính (1. Khái niệm; 2. Vai trò của tập tính) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B18 MUC_II: II. Tập tính bẩm sinh và tập tính học được (1. Tập tính bẩm sinh; 2. Tập tính học được) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B18 MUC_III: III. Một số dạng tập tính phổ biến ở động vật (1. Kiếm ăn; 2. Bảo vệ lãnh thổ; 3. Sinh sản; 4. Di cư; 5. Xã hội) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B18 MUC_IV: IV. Pheromone (1. Pheromone gây ra các tập tính liên quan đến sinh sản; 2. Pheromone gây ra các tập tính không liên quan đến sinh sản) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B18 MUC_V: V. Một số hình thức học tập ở động vật (1. Quen nhờn; 2. In vết; 3. Học cách nhận biết không gian và các bản đồ nhận thức; 4. Học liên kết; 5. Học xã hội; 6. Nhận thức và giải quyết vấn đề) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B18 MUC_VI: VI. Cơ chế học tập ở người + VII. Ứng dụng + VIII. Quan sát và mô tả tập tính (1. Cách tiến hành; 2. Thu hoạch) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B19 MUC_I: I.1. Khái niệm sinh trưởng và phát triển — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B19 MUC_II: I.2. Các dấu hiệu đặc trưng của sinh trưởng và phát triển — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B19 MUC_III: II. Mối quan hệ giữa sinh trưởng và phát triển — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B19 MUC_V: III.1b. Một số ứng dụng hiểu biết về vòng đời của sinh vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B19 MUC_VI: III.2. Tuổi thọ của sinh vật (a. Khái niệm; b. Một số yếu tố ảnh hưởng đến tuổi thọ của con người) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B20 MUC_I: I.1. Đặc điểm sinh trưởng và phát triển ở thực vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B20 MUC_II: I.2. Một số yếu tố môi trường ảnh hưởng đến sinh trưởng và phát triển ở thực vật (a. Nước; b. Ánh sáng; c. Nhiệt độ; d. Chất khoáng) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B20 MUC_III: II. Mô phân sinh, sinh trưởng sơ cấp và sinh trưởng thứ cấp (1. Mô phân sinh; 2. Sinh trưởng sơ cấp và sinh trưởng thứ cấp) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B20 MUC_IV: III.1. Khái niệm và vai trò của hormone thực vật + III.2a. Nhóm hormone kích thích sinh trưởng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B20 MUC_V: III.2b. Nhóm hormone ức chế sinh trưởng + III.3. Tương quan giữa các hormone — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B20 MUC_VI: IV. Phát triển ở thực vật có hoa (1. Quá trình phát triển; 2. Các nhân tố chi phối) + V. Ứng dụng hiểu biết về sinh trưởng và phát triển — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B21 MUC_I: II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Hoá chất; 3. Mẫu vật) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B21 MUC_II: III.1a. Thực hành bấm ngọn, tỉa cành — Nguyên lí — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B21 MUC_IV: III.2. Thực hành đánh giá ảnh hưởng của hormone đến sinh trưởng, phát triển của thực vật (a. Nguyên lí; b. Quy trình thí nghiệm) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B21 MUC_V: III.3. Thực hành tính tuổi cây (a. Nguyên lí; b. Quy trình thí nghiệm) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B21 MUC_VI: IV. Thu hoạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B22 MUC_I: I. Đặc điểm và các giai đoạn sinh trưởng, phát triển (1. Đặc điểm sinh trưởng và phát triển; 2. Các giai đoạn sinh trưởng và phát triển: a. Giai đoạn phôi, b. Giai đoạn hậu phôi) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B22 MUC_II: II.2. Phát triển qua biến thái (a. Phát triển qua biến thái hoàn toàn; b. Phát triển qua biến thái không hoàn toàn), có thể kèm II.1. Phát triển không qua biến thái để đối chiếu — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B22 MUC_IV: III.1. Các yếu tố bên trong (a. Di truyền; b. Hormone) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B22 MUC_V: III.2. Các yếu tố bên ngoài (a. Thức ăn; b. Nhiệt độ; c. Ánh sáng) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B22 MUC_VI: V. Ứng dụng hiểu biết về sinh trưởng và phát triển vào thực tiễn cuộc sống — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B23 MUC_I: I. Yêu cầu cần đạt + II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Mẫu vật) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B23 MUC_II: III.1. Quan sát quá trình biến thái ở bướm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B23 MUC_III: III.2. Quan sát quá trình biến thái ở ếch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B23 MUC_IV: IV.2. Kết quả và giải thích (trong IV. Thu hoạch) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B23 MUC_V: IV.3b. Các giai đoạn phát triển của bướm và ếch thể hiện khía cạnh tiến hoá thích nghi như thế nào? (trong IV.3. Trả lời câu hỏi) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B23 MUC_VI: IV. Thu hoạch (1. Mục đích; 3. Trả lời câu hỏi: a kiểu phát triển, b tiến hoá thích nghi) — thẻ tổng kết, không có mục riêng 'ý nghĩa' — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B24 MUC_I: I. Khái niệm sinh sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B24 MUC_III: III. Vai trò của sinh sản đối với sinh vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B25 MUC_I: I.1. Hình thức sinh sản vô tính (a. Sinh sản sinh dưỡng; b. Sinh sản bằng bào tử) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B25 MUC_II: I.2. Các phương pháp nhân giống vô tính và ứng dụng trong thực tiễn (a. Giâm cành; b. Chiết cành; c. Ghép; d. Nhân giống in vitro) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B25 MUC_IV: II.2a. Hình thành hạt phấn và túi phôi (trong II.2. Quá trình sinh sản hữu tính ở thực vật) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B26 MUC_I: I. Yêu cầu cần đạt + II. Chuẩn bị (1. Dụng cụ, thiết bị; 2. Mẫu vật) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B26 MUC_III: III. Cách tiến hành > 1. Thực hành nhân giống vô tính cây trồng > b. Quy trình thực hành (• Chiết cành, không đánh số) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B26 MUC_IV: III. Cách tiến hành > 1. Thực hành nhân giống vô tính cây trồng > b. Quy trình thực hành (• Ghép mắt, không đánh số) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B26 MUC_VI: IV. Thu hoạch (1. Mục đích; 2. Kết quả và giải thích; 3. Trả lời câu hỏi) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B27 MUC_II: II. Sinh sản hữu tính ở động vật > 1. Các hình thức sinh sản hữu tính (a. Đẻ trứng; b. Đẻ trứng thai (noãn thai sinh); c. Đẻ con (thai sinh)) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B29 MUC_I: I. Sinh học cơ thể và các ngành y học – dược học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B29 MUC_II: II. Sinh học cơ thể và ngành nuôi trồng thuỷ sản — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B29 MUC_III: III. Sinh học cơ thể và các ngành trồng trọt, chăn nuôi, thú y — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B29 MUC_IV: IV. Sinh học cơ thể và ngành lâm nghiệp — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B29 MUC_V: III. Sinh học cơ thể và các ngành trồng trọt, chăn nuôi, thú y + IV. Sinh học cơ thể và ngành lâm nghiệp (các đoạn không đánh số về nuôi cấy mô tế bào) + Dừng lại và suy ngẫm (không đánh số, câu hỏi công nghệ nuôi cấy mô tế bào/tính toàn năng) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH11_B29 MUC_VI: Luyện tập và vận dụng (không đánh số; câu hỏi về triển vọng ngành nghề và lựa chọn ngành nghề) — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B01 MUC_I: I. Chức năng của DNA — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B01 MUC_II_2: II. Tái bản DNA — 2. Tổng hợp mạch DNA mới — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B02 MUC_I: I. Gene — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B02 MUC_II: II. Hệ gene — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B02 MUC_III: III. Quá trình truyền đạt thông tin di truyền từ gene tới protein — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B03 MUC_I_1: I.1. Thí nghiệm phát hiện ra operon lac ở vi khuẩn E. coli — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B03 MUC_I_2: I.2. Cấu trúc và cơ chế điều hoà biểu hiện gene của operon lac — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B03 MUC_II: II. Ý nghĩa và ứng dụng thực tiễn của điều hoà biểu hiện gene — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B04 MUC_I: I. Khái niệm và các dạng đột biến gene — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B04 MUC_II: II. Nguyên nhân và cơ chế phát sinh đột biến gene — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B04 MUC_III_1_2: III.1–2. Vai trò trong nghiên cứu di truyền và chọn giống — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B04 MUC_III_3: III.3. Vai trò của đột biến gene trong tiến hoá — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B05 MUC_I_3: I.3. Một số thành tựu của công nghệ DNA tái tổ hợp — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B05 MUC_II_1_2A: II.1–2a. Sinh vật biến đổi gene và nguyên lí tạo động vật biến đổi gene — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B05 MUC_II_2B_3: II.2b–3. Thực vật biến đổi gene, thành tựu và quan ngại — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B06 MUC_I_II: I–II. Yêu cầu cần đạt và chuẩn bị — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B06 MUC_III_1: III.1. Nguyên lí tách chiết DNA — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B06 MUC_III_2: III.2. Cách tiến hành với mẫu gan gà — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B06 MUC_IV: IV. Thu hoạch và báo cáo thực hành — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B07 MUC_2: 2. Sự co xoắn của nhiễm sắc thể ở kì đầu và kì giữa — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B07 MUC_3: 3. Nhiễm sắc thể mang thông tin di truyền, locus và allele — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B07 MUC_4: 4. Truyền đạt thông tin di truyền qua nguyên phân, giảm phân và thụ tinh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B08 MUC_1: 1. Bối cảnh ra đời thí nghiệm của Mendel — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B09 MUC_2: 2. Đồng trội và ví dụ nhóm máu ABO ở người — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B09 MUC_3: 3. Sản phẩm các gene khác nhau tương tác gián tiếp qua con đường chuyển hóa — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B09 MUC_4: 4. Tương tác cộng gộp và tính trạng số lượng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B10 MUC_1: 1. Nhiễm sắc thể giới tính và gene quy định giới tính — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B10 MUC_2: 2. Các kiểu di truyền giới tính và tỉ lệ giới tính một : một — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B10 MUC_3: 3. Di truyền liên kết với nhiễm sắc thể X qua thí nghiệm của Morgan — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B10 MUC_4: 4. Di truyền liên kết với nhiễm sắc thể Y và ứng dụng thực tiễn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B11 MUC_2: 2. Vai trò của liên kết gene trong tự nhiên và chọn giống — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B11 MUC_4: 4. Bản đồ di truyền và quan điểm của Mendel, Morgan — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B13 MUC_1: 1. Khái niệm, vai trò của di truyền học người và di truyền y học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B13 MUC_3: 3. Y học tư vấn: khái niệm, cơ sở khoa học và tư vấn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B13 MUC_4: 4. Liệu pháp gene: thành tựu nghiên cứu và ứng dụng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B14 MUC_1: 1. Yêu cầu cần đạt, chuẩn bị dụng cụ và mẫu vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B14 MUC_2: 2. Nguyên lí quan sát đột biến nhiễm sắc thể — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B14 MUC_3: 3. Cách tiến hành quan sát tiêu bản dưới kính hiển vi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B14 MUC_4: 4. Thu hoạch: bảng kết quả, báo cáo và trả lời câu hỏi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B15 MUC_1: 1. Thí nghiệm của Correns về di truyền gene ngoài nhân — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B15 MUC_2: 2. Đặc điểm di truyền gene ngoài nhân — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B15 MUC_3: 3. Ứng dụng trong y học và nông nghiệp — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B15 MUC_4: 4. Ứng dụng trong nghiên cứu tiến hóa — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B16 MUC_1: 1. Sự tương tác giữa kiểu gene và môi trường — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B16 MUC_2: 2. Mức phản ứng của kiểu gene và vận dụng thực tiễn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B16 MUC_3: 3. Khái niệm, vai trò của chọn, tạo giống bằng lai hữu tính — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B16 MUC_4: 4. Một số thành tựu chọn, tạo giống vật nuôi, cây trồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B17 MUC_I_II: I–II. Yêu cầu cần đạt và chuẩn bị — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B17 MUC_III_1: III.1. Nguyên lí thí nghiệm thường biến — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B17 MUC_III_2A_C: III.2a–c. Chuẩn bị đất, trồng cây, tưới nước — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B17 MUC_III_2D_IV: III.2d–e và IV. Theo dõi, xử lí, thu hoạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B18 MUC_I: I. Quần thể và các đặc trưng di truyền của quần thể — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B18 MUC_II_1: II.1. Quần thể ngẫu phối — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B18 MUC_II_2: II.2. Định luật Hardy – Weinberg — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B18 MUC_III: III. Quần thể tự thụ phấn và quần thể giao phối gần — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B19 MUC_I: I. Bằng chứng hoá thạch — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B19 MUC_II: II. Bằng chứng giải phẫu so sánh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B19 MUC_III_1: III.1. Bằng chứng tế bào học — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B19 MUC_III_2: III.2. Bằng chứng phân tử — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B20 MUC_I_2: I.2. Quan sát các giống vật nuôi và cây trồng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B20 MUC_II: II. Đề xuất giả thuyết chọn lọc tự nhiên giải thích quá trình hình thành loài — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B20 MUC_III: III. Kiểm chứng giả thuyết — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B21 MUC_I: I. Khái niệm tiến hoá nhỏ — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B21 MUC_II: II. Các nhân tố tiến hoá — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B21 MUC_III: III. Hình thành đặc điểm thích nghi — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B21 MUC_IV: IV. Loài và cơ chế hình thành loài — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B22 MUC_I: I. Tiến hoá lớn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B22 MUC_II: II. Quá trình phát sinh sự sống trên Trái Đất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B22 MUC_III_IV: III–IV. Sự phát triển của sinh vật qua các đại địa chất và sơ đồ cây sự sống — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B22 MUC_V: V. Quá trình phát sinh loài người — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B23 MUC_1: 1. Môi trường sống của sinh vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B23 MUC_2: 2. Nhân tố sinh thái vô sinh và hữu sinh — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B23 MUC_4: 4. Sự thích nghi của sinh vật với môi trường — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B24 MUC_1: 1. Khái niệm và quan hệ trong quần thể — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B24 MUC_2: 2. Kích thước, mật độ và kiểu phân bố — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B24 MUC_3: 3. Cấu trúc tuổi, giới tính và tăng trưởng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B24 MUC_4: 4. Biến động số lượng và cân bằng quần thể — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B25 MUC_1: 1. Mục đích và chuẩn bị thực hành — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B25 MUC_2: 2. Xác định mật độ, kích thước bằng ô tiêu chuẩn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B25 MUC_3: 3. Phương pháp bắt, thả, bắt lại và kiểu phân bố — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B25 MUC_4: 4. Xử lí số liệu, báo cáo và lưu ý sai số — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B26 MUC_1: 1. Khái niệm và đặc trưng thành phần loài — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B26 MUC_2: 2. Cấu trúc không gian của quần xã — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B27 MUC_1: 1. Mục đích và chuẩn bị thực hành — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B27 MUC_2: 2. Khảo sát loài và quan hệ dinh dưỡng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B27 MUC_3: 3. Phân loại vai trò dinh dưỡng và bậc dinh dưỡng — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B27 MUC_4: 4. Xây dựng chuỗi, lưới thức ăn và báo cáo — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B28 MUC_1: 1. Khái niệm hệ sinh thái — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B28 MUC_3: 3. Các kiểu hệ sinh thái tự nhiên — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B29 MUC_1: 1. Chuỗi thức ăn và lưới thức ăn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B29 MUC_2: 2. Bậc dinh dưỡng và tháp sinh thái — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B29 MUC_4: 4. Trao đổi vật chất trong hệ sinh thái — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B30 MUC_1: 1. Khái niệm diễn thế sinh thái — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B30 MUC_3: 3. Nguyên nhân và xu hướng diễn thế — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B30 MUC_4: 4. Ý nghĩa và ứng dụng của diễn thế — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B31 MUC_1: 1. Sinh quyển là lớp vỏ sống của Trái Đất — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B31 MUC_2: 2. Khu sinh học trên cạn và dưới nước — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B31 MUC_3: 3. Chu trình cacbon và chu trình nước — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B31 MUC_4: 4. Chu trình nitơ, photpho và bảo vệ sinh quyển — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B32 MUC_1: 1. Mục tiêu và nguyên tắc thiết kế hệ sinh thái nhân tạo — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B32 MUC_2: 2. Chuẩn bị dụng cụ, vật liệu và sinh vật — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B32 MUC_3: 3. Cách tiến hành thiết kế, vận hành và theo dõi hệ sinh thái nhân tạo — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B32 MUC_4: 4. Báo cáo kết quả, đánh giá và rút kinh nghiệm — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B33 MUC_1: 1. Khái niệm và nguyên nhân suy thoái hệ sinh thái — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B33 MUC_2: 2. Sinh thái học phục hồi: mục tiêu và biện pháp — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B33 MUC_3: 3. Bảo tồn đa dạng sinh vật: bảo tồn tại chỗ và chuyển chỗ — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B33 MUC_4: 4. Vai trò của con người, pháp luật và cộng đồng trong bảo tồn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B35 MUC_1: 1. Mục tiêu và lựa chọn đối tượng, địa điểm dự án — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B35 MUC_2: 2. Thu thập thông tin, khảo sát thực trạng bảo tồn tại địa phương — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B35 MUC_3: 3. Phân tích nguyên nhân, đánh giá thực trạng bảo tồn — chua gan: khong co hinh mo xe khop ro muc nay trong kho
- SH12_B35 MUC_4: 4. Đề xuất giải pháp, báo cáo và thuyết trình dự án — chua gan: khong co hinh mo xe khop ro muc nay trong kho
