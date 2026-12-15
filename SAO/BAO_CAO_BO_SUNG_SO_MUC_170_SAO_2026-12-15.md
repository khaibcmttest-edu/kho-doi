# Báo cáo bổ sung số mục SGK cho thẻ giảng "Hỏi gia sư" — Sao 170 bài (15/12/2026)

- Giao: Đạo diễn 13:13 ngày 15/12/2026. Phần Sao: 170 bài Địa lí 11–12 (66), KTPL 10–12 (60), Tin học 10 (34), Tiếng Anh 10 (10). Dữ liệu gốc: JSON hiện hành app Gia sư AI `hgs/<MA>.json` tải tươi 15/12/2026 (đã gồm `ten_the_hien_thi`/`tham_chieu_anh`/`nhan_the_hien_thi` đợt rà soát 11:35, chưa có `de_muc_sgk`/`anh_sgk`).
- Đối chiếu mục lục SGK Kết nối tri thức thật từng bài (lý thuyết VietJack KNTT từng bài Địa 11/12, KTPL 10/11/12, Tin 10; cấu trúc Unit Tiếng Anh 10 Global Success), không suy số theo thứ tự thẻ. Trường sửa/thêm duy nhất: `de_muc_sgk` + `nhan_the_hien_thi` (dạng "Giảng kỹ mục I. …" / "1. …: a) …") + `anh_sgk_ghi_chu`, ghi đồng bộ ở `giai_thich_tung_muc_sgk[]` và `the_goi_y_dong[nhom 1]` cùng thứ tự thẻ.
- Kết quả: **497 thẻ giảng / 170 bài**; có số mục SGK đúng sách **442 thẻ**; không đánh số đúng sách **55 thẻ** (30 thẻ Tiếng Anh 10 — SGK Global Success chỉ ghi tên phần Language/Grammar/Reading, không đánh số mục; 25 thẻ tổng hợp/thực hành/nhiệm vụ/ôn tập Tin học + DL12_B18 + KTPL10_B18 không có mục riêng). So với `tieu_de_muc` cũ, **315 thẻ** được sửa số mục/tên đề mục cho đúng SGK (thực hành Địa đổi I./II. → 1.2.3.4; KTPL/Tin nhiều bài sách chỉ 2–3 mục lớn a/b/c nhưng thẻ cũ đánh 1-2-3-4 theo thứ tự thẻ).
- Ảnh `anh_sgk`: **0/497 thẻ gắn được** — kho hình SGK_LIB tươi 15/12/2026 (1.325 ảnh) chỉ có Sinh học + Công nghệ nông nghiệp, chưa có Địa lí/KTPL/Tin học/Tiếng Anh. Sao ghi `anh_sgk_ghi_chu` từng thẻ kèm hình/bảng của bài cần tìm (259 mục mổ xẻ Hình/Bảng/sơ đồ liệt kê từng bài dưới), tuyệt đối không bịa/không lấy ảnh khác/qimg chấm đỏ thay thế. Nhờ Đạo diễn bổ sung kho hình 4 môn này rồi gán theo số hiệu đã liệt kê.
- Luật cứng: hash cyrb53(norm_speak) toàn bộ trường chữ đọc (ten_bai, tom_tat_sgk, nhan_the, cau_hoi_kich_hoat, tieu_de_muc, so_hieu_hinh, loi_giai_thich_thai_son, nhan_dinh, dap_an, giai_thich_chuan) trước/sau khớp từng bài **170/170**; đối chiếu sâu JSON trước/sau ngoài 3 trường hiển thị trên không một giá trị nào khác bị đổi; manifest `_audio` khớp **169/170** (TH10_B34 lệch sẵn 4 khoá mục 3–4, giữ nguyên chờ Đạo diễn). Không bài nào buộc đổi chữ đọc trong đợt này.

## Điểm cần Đạo diễn quyết (không tự sửa nội dung/mã)

- **DL11_B21** (Bài 21: Kinh tế Liên bang Nga): Thẻ thiếu hẳn mục I. Tình hình phát triển kinh tế của SGK; hai thẻ hiện có là mục II và III (đã sửa số), cần Đạo diễn quyết bổ sung thẻ mục I (buộc sinh giọng mới).
- **DL12_B06** (Bài 6: Thực hành: Tuyên truyền sử dụng hợp lí tài nguyên thiên nhiên hoặc bảo vệ môi trường ở địa phương): Chưa chắc hệ đánh số thực hành (chưa thấy trang KNTT nguyên văn); áp 1.2.3 như các bài thực hành Địa 12 khác.
- **DL12_B19** (Bài 19: Thực hành: Vẽ biểu đồ, nhận xét và giải thích tình hình phát triển ngành công nghiệp): Chưa chắc cấu trúc (Nội dung 1/Nội dung 2 trong mục Nội dung); áp 1. Nội dung / 2. Gợi ý thực hiện như DL12_B15.
- **DL12_B26** (Bài 26: Thực hành: Tìm hiểu vấn đề phát triển kinh tế biển ở Đồng bằng sông Hồng): Nguồn không nhất quán (VietJack ghi I/II/III, trái quy luật thực hành 1.2.3); áp 1.2.3, cần đối chiếu SGK giấy.
- **DL12_B27** (Bài 27: Phát triển kinh tế – xã hội ở Bắc Trung Bộ): Chưa khẳng định từng chữ tên mục II/III (chưa thấy trang lý thuyết nguyên văn).
- **DL12_B28** (Bài 28: Phát triển kinh tế – xã hội ở Duyên hải Nam Trung Bộ và Tây Nguyên (Nam Trung Bộ)): Chưa khẳng định từng chữ tên mục II/III (chưa thấy trang lý thuyết nguyên văn).
- **DL12_B29** (Bài 29: Thực hành: Phân tích ý nghĩa của phát triển kinh tế – xã hội đối với quốc phòng, an ninh ở Duyên hải Nam Trung Bộ và Tây Nguyên (Nam Trung Bộ)): Nguồn ghi lẫn I./2./3.; áp 1.2.3, cần đối chiếu SGK giấy.
- **KTPL10_B15** (Bài 15: Nội dung cơ bản của Hiến pháp về chế độ chính trị): Chưa chắc cấu trúc mục (nguồn VietJack và VnDoc/đề cương ghi khác nhau); giữ số/nội dung thẻ hiện hành, cần đối chiếu SGK giấy.
- **KTPL10_B18** (Bài 18: Đặc điểm, cấu trúc và nguyên tắc hoạt động của hệ thống chính trị nước Cộng hoà xã hội chủ nghĩa Việt Nam): LỆCH MÃ: nội dung thẻ là Bài 19 SGK thật (hệ thống chính trị); thiếu thẻ đúng mã Bài 18 thật (bộ máy nhà nước) và Bài 20 thật (đặc điểm, nguyên tắc bộ máy nhà nước). Sao chỉ gắn số mục theo nội dung thẻ, không tự đổi mã/nội dung đọc; chờ Đạo diễn quyết.
- **KTPL10_B19** (Bài 19: Quốc hội, Chủ tịch nước và Chính phủ nước Cộng hoà xã hội chủ nghĩa Việt Nam): LỆCH MÃ: nội dung thẻ là Bài 21 SGK thật (Quốc hội, Chủ tịch nước, Chính phủ).
- **KTPL10_B20** (Bài 20: Toà án nhân dân và Viện kiểm sát nhân dân): LỆCH MÃ: nội dung thẻ là Bài 22 SGK thật rút gọn (Tòa án/Viện kiểm sát), trùng B22 bản chi tiết.
- **KTPL10_B21** (Bài 21: Hội đồng nhân dân và Uỷ ban nhân dân): LỆCH MÃ: nội dung thẻ là Bài 23 SGK thật rút gọn (HĐND/UBND), trùng B23 bản chi tiết.
- **KTPL11_B08** (Bài 8: Văn hoá tiêu dùng): Thẻ thiếu mục 4. Thực hiện hành vi tiêu dùng có văn hoá của SGK; cần Đạo diễn quyết bổ sung thẻ (buộc sinh giọng mới).
- **TH10_B08** (Bài 8: Mạng máy tính trong cuộc sống hiện đại): Thẻ chưa khớp mục 3. Điện toán đám mây và 4. Kết nối vạn vật của SGK; số mục gắn theo mục cha gần nhất, cần Đạo diễn quyết bổ sung/sửa nội dung.
- **TH10_B10** (Bài 10: Thực hành khai thác tài nguyên trên Internet): Sách gồm Nhiệm vụ 1 (Google Translate) và Nhiệm vụ 2 (học liệu mở); thẻ hiện có đều thuộc Nhiệm vụ 2, thiếu Nhiệm vụ 1.
- **TH10_B16** (Bài 16: Ngôn ngữ lập trình bậc cao và Python): Thẻ thiếu mục 3. Một số lệnh Python đầu tiên của SGK.
- **TH10_B19** (Bài 19: Câu lệnh rẽ nhánh if): Thẻ thiếu mục 1. Biểu thức lôgic của SGK; if-elif-else không phải mục riêng Bài 19.
- **TH10_B21** (Bài 21: Câu lệnh lặp while): Thẻ thiếu mục 2. Cấu trúc lập trình của SGK.
- **TH10_B23** (Bài 23: Một số lệnh làm việc với dữ liệu danh sách): Thẻ thiếu mục 1. Duyệt danh sách với toán tử in của SGK.
- **TH10_B26** (Bài 26: Hàm trong Python): Thẻ thiếu mục 1. Một số hàm thiết kế sẵn của Python của SGK.
- **TH10_B27** (Bài 27: Tham số của hàm): Thẻ thiếu mục 2. Cách sử dụng chương trình con của SGK.
- **TH10_B34** (Bài 34: Nghề phát triển phần mềm): Manifest _audio trong app thiếu 4 khoá mục 3–4 (lệch có sẵn từ đợt rà soát trước, giữ nguyên chờ Đạo diễn).
- Tiếng Anh 10: 30 thẻ giữ tên phần Language/Grammar/Reading(–Skills) không số vì SGK không đánh số mục; Grammar là tiểu mục trong Language, "Reading và Skills" Unit 1–5 là nhãn gộp nội bộ — nếu thầy muốn số hoá đề mục Anh cần chốt chuẩn riêng.

## Danh sách đủ 170 bài


### Tiếng Anh 10

#### 1. ANH10_UNIT01 — Unit 1: Family Life
- MUC_1: `de_muc_sgk` = "Language: Cụm phụ âm /br/, /kr/, /tr/ và từ vựng việc nhà" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Grammar: Present simple và Present continuous" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Reading và Skills: Lợi ích làm việc nhà, family routines" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tiếng Anh 10); hình/bảng cần tìm: Bảng cụm phụ âm /br/, /kr/, /tr/ trong phần Language; Sơ đồ lợi ích của việc làm việc nhà trong phần Reading.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).
#### 2. ANH10_UNIT02 — Unit 2: Humans and the Environment
- MUC_1: `de_muc_sgk` = "Language: Cụm phụ âm /kl/, /pl/, /gr/, /pr/ và từ vựng môi trường" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Grammar: will và be going to, passive voice" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Reading và Skills: Green living và đề xuất cải thiện môi trường" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tiếng Anh 10); hình/bảng cần tìm: Bảng cụm phụ âm /kl/, /pl/, /gr/, /pr/ trong phần Language; Sơ đồ lối sống xanh trong phần Reading Green living.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).
#### 3. ANH10_UNIT03 — Unit 3: Music
- MUC_1: `de_muc_sgk` = "Language: Trọng âm từ hai âm tiết và từ vựng âm nhạc" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Grammar: Compound sentences, to-infinitive và bare infinitive" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Reading và Skills: American Idol, blog trải nghiệm âm nhạc" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tiếng Anh 10); hình/bảng cần tìm: Bảng trọng âm từ hai âm tiết trong phần Language; Sơ đồ các vòng thi American Idol trong phần Reading.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).
#### 4. ANH10_UNIT04 — Unit 4: For a Better Community
- MUC_1: `de_muc_sgk` = "Language: Trọng âm từ cùng cách viết và từ vựng cộng đồng" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Grammar: Past simple và Past continuous với when, while" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Reading và Skills: Tình nguyện, thư xin làm tình nguyện viên" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tiếng Anh 10); hình/bảng cần tìm: Bảng trọng âm từ hai âm tiết cùng cách viết trong phần Language; Sơ đồ các hoạt động tình nguyện phổ biến của thanh thiếu niên.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).
#### 5. ANH10_UNIT05 — Unit 5: Inventions
- MUC_1: `de_muc_sgk` = "Language: Trọng âm danh từ ba âm tiết và từ vựng phát minh" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Grammar: Present perfect, gerund và to-infinitive" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Reading và Skills: Artificial Intelligence và công dụng phát minh" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tiếng Anh 10); hình/bảng cần tìm: Bảng trọng âm danh từ ba âm tiết trong phần Language; Sơ đồ ứng dụng của trí tuệ nhân tạo trong phần Reading.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).
#### 6. ANH10_UNIT06 — Unit 6: Gender Equality
- MUC_1: `de_muc_sgk` = "Language: Trọng âm ba âm tiết và từ vựng bình đẳng giới" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Grammar: Câu bị động với động từ khuyết thiếu" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Reading: For an equal world và ba thách thức của phụ nữ" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tiếng Anh 10); hình/bảng cần tìm: Bảng chuyển câu chủ động sang bị động với modal, Unit 6; Sơ đồ ba thách thức đối với phụ nữ trong Reading, Unit 6.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).
#### 7. ANH10_UNIT07 — Unit 7: Viet Nam and International Organisations
- MUC_1: `de_muc_sgk` = "Language: Trọng âm từ dài và từ vựng tổ chức quốc tế" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Grammar: So sánh hơn và so sánh nhất của tính từ" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Reading: UNICEF và các chương trình ở Việt Nam" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tiếng Anh 10); hình/bảng cần tìm: Bảng so sánh hơn và so sánh nhất của tính từ, Unit 7; Sơ đồ các tổ chức quốc tế và mốc Việt Nam tham gia, Unit 7.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).
#### 8. ANH10_UNIT08 — Unit 8: New Ways to Learn
- MUC_1: `de_muc_sgk` = "Language: Trọng âm câu và từ vựng cách học mới" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Grammar: Mệnh đề quan hệ xác định và không xác định" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Reading: Laura và Kim bàn học trực tuyến, trực tiếp" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tiếng Anh 10); hình/bảng cần tìm: Bảng đại từ quan hệ who, which, that, whose, Unit 8; Sơ đồ đối chiếu học trực tuyến và học trực tiếp, Unit 8.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).
#### 9. ANH10_UNIT09 — Unit 9: Protecting the Environment
- MUC_1: `de_muc_sgk` = "Language: Nhịp điệu câu và từ vựng môi trường" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Grammar: Câu tường thuật reported speech" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Reading: Bốn vấn đề môi trường lớn" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tiếng Anh 10); hình/bảng cần tìm: Bảng lùi thì và đổi trạng từ trong câu tường thuật, Unit 9; Sơ đồ nguyên nhân, hậu quả bốn vấn đề môi trường, Unit 9.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).
#### 10. ANH10_UNIT10 — Unit 10: Ecotourism
- MUC_1: `de_muc_sgk` = "Language: Ngữ điệu câu và từ vựng du lịch sinh thái" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Grammar: Câu điều kiện loại một và loại hai" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Reading: Bốn tờ rơi tour du lịch sinh thái" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tiếng Anh 10); hình/bảng cần tìm: Bảng câu điều kiện loại một và loại hai, Unit 10; Sơ đồ hành vi của khách du lịch sinh thái, Unit 10.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).

### Địa lí 11

#### 11. DL11_B01 — Bài 1: Sự khác biệt về trình độ phát triển kinh tế – xã hội của các nhóm nước
- MUC_I: `de_muc_sgk` = "I. Các nhóm nước"
- MUC_II: `de_muc_sgk` = "II. Sự khác biệt về kinh tế – xã hội của các nhóm nước"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 1.1; Bảng 1.1.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 12. DL11_B02 — Bài 2: Toàn cầu hoá và khu vực hoá kinh tế
- MUC_I: `de_muc_sgk` = "I. Toàn cầu hoá kinh tế"
- MUC_II: `de_muc_sgk` = "II. Khu vực hoá kinh tế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 2; Hình 2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 13. DL11_B03 — Bài 3: Thực hành: Tìm hiểu về cơ hội, thách thức của toàn cầu hoá và khu vực hoá kinh tế
- MUC_I: `de_muc_sgk` = "1. Nội dung"
- MUC_II: `de_muc_sgk` = "2. Nguồn tư liệu; 3. Gợi ý cấu trúc báo cáo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Khung cấu trúc báo cáo; Hai nguồn tư liệu gợi ý.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 14. DL11_B04 — Bài 4: Một số tổ chức quốc tế và khu vực, an ninh toàn cầu
- MUC_I: `de_muc_sgk` = "I. Một số tổ chức quốc tế và khu vực"
- MUC_II: `de_muc_sgk` = "II. An ninh toàn cầu và bảo vệ hoà bình trên thế giới"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 4.1; Bốn tổ chức quốc tế và khu vực trong bài.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 15. DL11_B05 — Bài 5: Thực hành: Viết báo cáo về đặc điểm và biểu hiện của nền kinh tế tri thức
- MUC_I: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_II: `de_muc_sgk` = "3. Gợi ý cấu trúc báo cáo; 4. Thông tin tham khảo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Khung cấu trúc báo cáo; Thông tin tham khảo trang 21.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 16. DL11_B06 — Bài 6: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội khu vực Mỹ La tinh
- MUC_I: `de_muc_sgk` = "I. Phạm vi lãnh thổ và vị trí địa lí; II. Điều kiện tự nhiên và tài nguyên thiên nhiên"
- MUC_III: `de_muc_sgk` = "III. Dân cư và xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 6.1; Hình 6.4.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 17. DL11_B07 — Bài 7: Kinh tế khu vực Mỹ La tinh
- MUC_I: `de_muc_sgk` = "I. Tình hình phát triển kinh tế"
- MUC_II: `de_muc_sgk` = "II. Các ngành kinh tế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 7.1; Bảng 7.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 18. DL11_B08 — Bài 8: Thực hành: Viết báo cáo về tình hình phát triển kinh tế – xã hội ở Cộng hoà Liên bang Bra-xin
- MUC_I: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_II: `de_muc_sgk` = "3. Gợi ý cấu trúc báo cáo; 4. Thông tin tham khảo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 8.1; Bảng 8.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 19. DL11_B09 — Bài 9: Liên minh châu Âu – Một liên kết kinh tế khu vực lớn
- MUC_I: `de_muc_sgk` = "I. Quy mô, mục tiêu và thể chế hoạt động của EU"
- MUC_II: `de_muc_sgk` = "II. Vị thế của EU trong nền kinh tế thế giới; III. Một số biểu hiện của hợp tác và liên kết trong EU"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 9.2; Bảng 9.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 20. DL11_B10 — Bài 10: Thực hành: Viết báo cáo về sự phát triển công nghiệp của Cộng hoà Liên bang Đức
- MUC_I: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_II: `de_muc_sgk` = "3. Gợi ý cấu trúc báo cáo; 4. Thông tin tham khảo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 10; Hình 10.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 21. DL11_B11 — Bài 11: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội khu vực Đông Nam Á
- MUC_I: `de_muc_sgk` = "I. Phạm vi lãnh thổ và vị trí địa lí"
- MUC_II_III: `de_muc_sgk` = "II. Điều kiện tự nhiên và tài nguyên thiên nhiên; III. Dân cư và xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 11.1; Bảng 11.1.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 22. DL11_B12 — Bài 12: Kinh tế khu vực Đông Nam Á
- MUC_I: `de_muc_sgk` = "I. Tình hình phát triển kinh tế"
- MUC_II: `de_muc_sgk` = "II. Các ngành kinh tế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 12.1; Hình 12.1.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 23. DL11_B13 — Bài 13: Hiệp hội các quốc gia Đông Nam Á (ASEAN)
- MUC_I: `de_muc_sgk` = "I. Mục tiêu và cơ chế hoạt động của ASEAN"
- MUC_II_III_IV: `de_muc_sgk` = "II. Một số hợp tác của ASEAN; III. Thành tựu và thách thức; IV. Sự hợp tác và vai trò của Việt Nam trong ASEAN"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 13.1; Bảng 13.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 24. DL11_B14 — Bài 14: Thực hành: Tìm hiểu hoạt động kinh tế đối ngoại của khu vực Đông Nam Á
- MUC_1_2: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_3_4: `de_muc_sgk` = "3. Gợi ý cấu trúc báo cáo; 4. Thông tin tham khảo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 14; Bảng 12.3.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 25. DL11_B15 — Bài 15: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội khu vực Tây Nam Á
- MUC_I: `de_muc_sgk` = "I. Phạm vi lãnh thổ và vị trí địa lí"
- MUC_II_III: `de_muc_sgk` = "II. Điều kiện tự nhiên và tài nguyên thiên nhiên; III. Dân cư và xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 15.1; Bảng 15.1.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 26. DL11_B16 — Bài 16: Kinh tế khu vực Tây Nam Á
- MUC_I: `de_muc_sgk` = "I. Tình hình phát triển kinh tế"
- MUC_II: `de_muc_sgk` = "II. Một số hoạt động kinh tế nổi bật"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 16.1; Bảng 16.3.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 27. DL11_B17 — Bài 17: Thực hành: Viết báo cáo về vấn đề dầu khí của khu vực Tây Nam Á
- MUC_1_2: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_3_4: `de_muc_sgk` = "3. Gợi ý cấu trúc báo cáo; 4. Thông tin tham khảo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 17; Thông tin tham khảo trang 80.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 28. DL11_B18 — Bài 18: Vị trí địa lí, điều kiện tự nhiên và dân cư Hoa Kỳ
- MUC_I_II: `de_muc_sgk` = "I. Vị trí địa lí; II. Điều kiện tự nhiên và tài nguyên thiên nhiên"
- MUC_III: `de_muc_sgk` = "III. Dân cư"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 18.1; Hình 18.3.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 29. DL11_B19 — Bài 19: Kinh tế Hoa Kỳ
- MUC_I: `de_muc_sgk` = "I. Nền kinh tế hàng đầu thế giới"
- MUC_II_III: `de_muc_sgk` = "II. Các ngành kinh tế; III. Sự phân hoá lãnh thổ kinh tế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 19.1; Bảng 19.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 30. DL11_B20 — Bài 20: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Liên bang Nga
- MUC_I_II: `de_muc_sgk` = "I. Phạm vi lãnh thổ và vị trí địa lí; II. Điều kiện tự nhiên và tài nguyên thiên nhiên"
- MUC_III: `de_muc_sgk` = "III. Dân cư và xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 20.1; Hình 20.7.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 31. DL11_B21 — Bài 21: Kinh tế Liên bang Nga
- MUC_I: `de_muc_sgk` = "II. Các ngành kinh tế"
- MUC_II: `de_muc_sgk` = "III. Một số vùng kinh tế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 21.1; Hình 21.4.
- Lưu ý: Thẻ thiếu hẳn mục I. Tình hình phát triển kinh tế của SGK; hai thẻ hiện có là mục II và III (đã sửa số), cần Đạo diễn quyết bổ sung thẻ mục I (buộc sinh giọng mới).
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 32. DL11_B22 — Bài 22: Thực hành: Tìm hiểu về công nghiệp khai thác dầu khí của Liên bang Nga
- MUC_1_2: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_3: `de_muc_sgk` = "3. Thông tin tham khảo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 22.1; Bảng 22.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 33. DL11_B23 — Bài 23: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Nhật Bản
- MUC_1: `de_muc_sgk` = "I. Vị trí địa lí"
- MUC_2_3: `de_muc_sgk` = "II. Điều kiện tự nhiên và tài nguyên thiên nhiên; III. Dân cư và xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 23.1; Bảng 23.1.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 34. DL11_B24 — Bài 24: Kinh tế Nhật Bản
- MUC_1: `de_muc_sgk` = "I. Tình hình phát triển kinh tế"
- MUC_2_3: `de_muc_sgk` = "II. Các ngành kinh tế; III. Các vùng kinh tế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 24.1; Hình 24.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 35. DL11_B25 — Bài 25: Thực hành viết báo cáo về hoạt động kinh tế đối ngoại của Nhật Bản
- MUC_1_2: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_3_4: `de_muc_sgk` = "3. Gợi ý cấu trúc báo cáo; 4. Thông tin tham khảo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 25.1; Bảng 25.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 36. DL11_B26 — Bài 26: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Trung Quốc
- MUC_1_2: `de_muc_sgk` = "I. Phạm vi lãnh thổ và vị trí địa lí; II. Điều kiện tự nhiên và tài nguyên thiên nhiên"
- MUC_3: `de_muc_sgk` = "III. Dân cư và xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Hình 26.1; Hình 26.4.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 37. DL11_B27 — Bài 27: Kinh tế Trung Quốc
- MUC_1: `de_muc_sgk` = "I. Đặc điểm chung"
- MUC_2: `de_muc_sgk` = "II. Các ngành kinh tế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 27.1; Hình 27.1.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 38. DL11_B28 — Bài 28: Thực hành: Viết báo cáo về sự thay đổi của kinh tế vùng duyên hải Trung Quốc
- MUC_1_2: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_3_4: `de_muc_sgk` = "3. Gợi ý cấu trúc báo cáo; 4. Thông tin tham khảo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 28; Hình 28.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 39. DL11_B29 — Bài 29: Thực hành: Tìm hiểu về kinh tế của Ô-xtrây-li-a
- MUC_1_2: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_3_4: `de_muc_sgk` = "3. Gợi ý cấu trúc báo cáo; 4. Thông tin tham khảo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 29; Hình 29.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 40. DL11_B30 — Bài 30: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Cộng hoà Nam Phi
- MUC_1: `de_muc_sgk` = "I. Vị trí địa lí"
- MUC_2_3: `de_muc_sgk` = "II. Điều kiện tự nhiên và tài nguyên thiên nhiên; III. Dân cư và xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 30.1; Bảng 30.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 41. DL11_B31 — Bài 31: Kinh tế Cộng hoà Nam Phi
- MUC_1: `de_muc_sgk` = "I. Tình hình phát triển kinh tế"
- MUC_2: `de_muc_sgk` = "II. Các ngành kinh tế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 11); hình/bảng cần tìm: Bảng 31.1; Hình 31.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### Địa lí 12

#### 42. DL12_B01 — Bài 1: Vị trí địa lí và phạm vi lãnh thổ
- MUC_1: `de_muc_sgk` = "I. Vị trí địa lí, phạm vi lãnh thổ"
- MUC_2: `de_muc_sgk` = "II. Ảnh hưởng của vị trí địa lí, phạm vi lãnh thổ đến tự nhiên, kinh tế - xã hội và an ninh quốc phòng"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Hình 1.1; Hình 1.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 43. DL12_B02 — Bài 2: Thiên nhiên nhiệt đới ẩm gió mùa
- MUC_1: `de_muc_sgk` = "I. Biểu hiện của thiên nhiên nhiệt đới ẩm gió mùa"
- MUC_2: `de_muc_sgk` = "II. Ảnh hưởng của thiên nhiên nhiệt đới ẩm gió mùa đến hoạt động sản xuất và đời sống"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 2.1; Hình 2.3.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 44. DL12_B03 — Bài 3: Sự phân hoá đa dạng của thiên nhiên
- MUC_1: `de_muc_sgk` = "I. Sự phân hoá đa dạng của thiên nhiên"
- MUC_2: `de_muc_sgk` = "II. Các miền địa lí tự nhiên; III. Ảnh hưởng của sự phân hoá đa dạng thiên nhiên đến phát triển kinh tế - xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Hình 3.1; Hình 3.3.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 45. DL12_B04 — Bài 4: Thực hành: Viết báo cáo về sự phân hoá tự nhiên Việt Nam
- MUC_1: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_2: `de_muc_sgk` = "3. Gợi ý thực hiện"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Cấu trúc báo cáo; Mục III.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 46. DL12_B05 — Bài 5: Vấn đề sử dụng hợp lí tài nguyên thiên nhiên và bảo vệ môi trường
- MUC_1: `de_muc_sgk` = "I. Vấn đề sử dụng hợp lí tài nguyên thiên nhiên"
- MUC_2: `de_muc_sgk` = "II. Vấn đề bảo vệ môi trường"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 5; Hình 5.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 47. DL12_B06 — Bài 6: Thực hành: Tuyên truyền sử dụng hợp lí tài nguyên thiên nhiên hoặc bảo vệ môi trường ở địa phương
- MUC_1: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_2: `de_muc_sgk` = "3. Gợi ý thực hiện"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Đề cương tài nguyên; Đề cương môi trường.
- Lưu ý: Chưa chắc hệ đánh số thực hành (chưa thấy trang KNTT nguyên văn); áp 1.2.3 như các bài thực hành Địa 12 khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 48. DL12_B07 — Bài 7: Dân số Việt Nam
- MUC_1: `de_muc_sgk` = "I. Đặc điểm dân số"
- MUC_2: `de_muc_sgk` = "II. Thế mạnh và hạn chế về dân số; III. Chiến lược dân số của Việt Nam"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Hình 7.1; Bảng 7.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 49. DL12_B08 — Bài 8: Lao động và việc làm
- MUC_1: `de_muc_sgk` = "I. Đặc điểm nguồn lao động"
- MUC_2: `de_muc_sgk` = "II. Sử dụng lao động; III. Vấn đề việc làm và hướng giải quyết"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 8.2; Hình 8.2.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 50. DL12_B09 — Bài 9: Đô thị hoá
- MUC_1: `de_muc_sgk` = "I. Đặc điểm đô thị hoá"
- MUC_2: `de_muc_sgk` = "II. Ảnh hưởng của đô thị hoá đến phát triển kinh tế - xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 9; Hình 9.1.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 51. DL12_B10 — Bài 10: Thực hành: Viết báo cáo về một chủ đề dân cư ở Việt Nam
- MUC_1: `de_muc_sgk` = "1. Nội dung; 2. Nguồn tư liệu"
- MUC_2: `de_muc_sgk` = "3. Gợi ý thực hiện"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Ba chủ đề dân cư; Bốn bước thực hiện.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 52. DL12_B11 — Bài 11: Chuyển dịch cơ cấu kinh tế
- MUC_1: `de_muc_sgk` = "I. Ý nghĩa của sự chuyển dịch cơ cấu kinh tế"
- MUC_2: `de_muc_sgk` = "II. Chuyển dịch cơ cấu kinh tế: 1. Chuyển dịch theo hướng công nghiệp hoá, hiện đại hoá"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Hình 11. Cơ cấu tổng sản phẩm trong nước giai đoạn 2010 – 2024; Bảng 11. Cơ cấu tổng sản phẩm trong nước phân theo thành phần kinh tế 2010 – 2024.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 53. DL12_B12 — Bài 12: Vấn đề phát triển ngành nông nghiệp
- MUC_1: `de_muc_sgk` = "I. Thế mạnh và hạn chế đối với phát triển nông nghiệp"
- MUC_2: `de_muc_sgk` = "II. Sự chuyển dịch cơ cấu nông nghiệp; III. Hiện trạng phát triển và phân bố; IV. Xu hướng phát triển"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Hình 12.1. Cơ cấu giá trị sản xuất ngành nông nghiệp nước ta năm 2010 và năm 2024; Bảng 12.1, Hình 12.2, Bảng 12.2, Bảng 12.3 và Hình 12.3. Trồng trọt, chăn nuôi và bản đồ nông nghiệp Việt Nam năm 2024.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 54. DL12_B13 — Bài 13: Vấn đề phát triển ngành lâm nghiệp và thuỷ sản
- MUC_1: `de_muc_sgk` = "I. Vấn đề phát triển ngành lâm nghiệp"
- MUC_2: `de_muc_sgk` = "II. Vấn đề phát triển ngành thuỷ sản"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 13.1 và Hình 13.1. Diện tích rừng, tỉ lệ che phủ và bản đồ lâm nghiệp Việt Nam năm 2024; Bảng 13.2 và Hình 13.2. Sản lượng thuỷ sản 2010 – 2024 và bản đồ thuỷ sản Việt Nam năm 2024.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 55. DL12_B14 — Bài 14: Tổ chức lãnh thổ nông nghiệp
- MUC_1: `de_muc_sgk` = "I. Trang trại"
- MUC_2: `de_muc_sgk` = "II. Khu nông nghiệp công nghệ cao"
- MUC_3: `de_muc_sgk` = "III. Vùng chuyên canh"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 14. Số lượng trang trại và cơ cấu trang trại phân theo lĩnh vực hoạt động ở nước ta năm 2011 và năm 2024.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 56. DL12_B15 — Bài 15: Thực hành: Tìm hiểu vai trò, tình hình phát triển và chuyển dịch cơ cấu ngành nông nghiệp, lâm nghiệp và thuỷ sản
- MUC_1: `de_muc_sgk` = "1. Nội dung"
- MUC_2: `de_muc_sgk` = "2. Gợi ý thực hiện"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 15. Quy mô giá trị sản xuất ngành nông nghiệp, lâm nghiệp và thuỷ sản nước ta năm 2010 và năm 2024; Bảng 15. Cơ cấu giá trị sản xuất và biểu đồ tròn bán kính tỉ lệ.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 57. DL12_B16 — Bài 16: Chuyển dịch cơ cấu ngành công nghiệp
- MUC_1: `de_muc_sgk` = "I. Chuyển dịch cơ cấu công nghiệp theo ngành"
- MUC_2: `de_muc_sgk` = "II. Chuyển dịch cơ cấu công nghiệp theo thành phần kinh tế"
- MUC_3: `de_muc_sgk` = "III. Chuyển dịch cơ cấu công nghiệp theo lãnh thổ"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 16.1. Cơ cấu giá trị sản xuất công nghiệp theo nhóm ngành ở nước ta giai đoạn 2010 – 2024.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 58. DL12_B17 — Bài 17: Một số ngành công nghiệp
- MUC_1: `de_muc_sgk` = "I. Công nghiệp khai thác than, dầu thô và khí tự nhiên; II. Công nghiệp sản xuất điện"
- MUC_2: `de_muc_sgk` = "III. Công nghiệp sản xuất sản phẩm điện tử, máy vi tính; IV. Công nghiệp sản xuất, chế biến thực phẩm; V. Công nghiệp sản xuất đồ uống"
- MUC_3: `de_muc_sgk` = "VI. Công nghiệp dệt và sản xuất trang phục; VII. Công nghiệp sản xuất giày, dép"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Hình 17.3. Sản lượng và cơ cấu nguồn điện sản xuất của nước ta năm 2010 và năm 2024.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 59. DL12_B18 — Bài 18: Một số hình thức tổ chức lãnh thổ công nghiệp
- MUC_1: `de_muc_sgk` = "I. Khu công nghiệp"
- MUC_2: `de_muc_sgk` = "II. Khu công nghệ cao"
- MUC_3: `de_muc_sgk` = "Tổng hợp I. Khu công nghiệp; II. Khu công nghệ cao (sách không có mục riêng; phần so sánh ở Luyện tập)" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 18. Các khu công nghệ cao ở Việt Nam đến năm 2025.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 60. DL12_B19 — Bài 19: Thực hành: Vẽ biểu đồ, nhận xét và giải thích tình hình phát triển ngành công nghiệp
- MUC_1: `de_muc_sgk` = "1. Nội dung: vẽ biểu đồ, nhận xét quy mô công nghiệp"
- MUC_2: `de_muc_sgk` = "1. Nội dung: nhận xét chuyển dịch cơ cấu công nghiệp"
- MUC_3: `de_muc_sgk` = "2. Gợi ý thực hiện"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 19. Giá trị sản xuất ngành công nghiệp của nước ta giai đoạn 2010 – 2024.
- Lưu ý: Chưa chắc cấu trúc (Nội dung 1/Nội dung 2 trong mục Nội dung); áp 1. Nội dung / 2. Gợi ý thực hiện như DL12_B15.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 61. DL12_B20 — Bài 20: Vai trò, các nhân tố ảnh hưởng đến sự phát triển và phân bố các ngành dịch vụ
- MUC_1: `de_muc_sgk` = "I. Vai trò"
- MUC_2: `de_muc_sgk` = "II. Các nhân tố ảnh hưởng đến sự phát triển và phân bố các ngành dịch vụ: 1. Trình độ phát triển kinh tế; 2. Dân cư; 3. Thị trường"
- MUC_3: `de_muc_sgk` = "II. Các nhân tố ảnh hưởng đến sự phát triển và phân bố các ngành dịch vụ: 4. Cơ sở vật chất – kĩ thuật khoa học – công nghệ; 5. Chính sách; 6. Vị trí địa lí và điều kiện tự nhiên, tài nguyên thiên nhiên"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Khung Em có biết trang 88: Tài nguyên mới cho dịch vụ.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 62. DL12_B21 — Bài 21: Giao thông vận tải và bưu chính viễn thông
- MUC_1: `de_muc_sgk` = "I. Giao thông vận tải: 1. Đường bộ (ô tô); 2. Đường sắt; 3. Đường thuỷ nội địa (sông)"
- MUC_2: `de_muc_sgk` = "I. Giao thông vận tải: 4. Đường biển; 5. Đường hàng không; 6. Đường ống"
- MUC_3: `de_muc_sgk` = "II. Bưu chính viễn thông"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 21.1: Khối lượng hàng hoá vận chuyển phân theo ngành vận tải 2010 – 2024.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 63. DL12_B22 — Bài 22: Thương mại và du lịch
- MUC_1: `de_muc_sgk` = "I. Thương mại: 1. Nội thương; 2. Ngoại thương"
- MUC_2: `de_muc_sgk` = "II. Du lịch: 1. Sự phát triển ngành du lịch"
- MUC_3: `de_muc_sgk` = "II. Du lịch: 2. Phân hoá lãnh thổ du lịch; 3. Du lịch với sự phát triển bền vững"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 22.1: Trị giá xuất khẩu, nhập khẩu hàng hoá 2010 – 2024.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 64. DL12_B23 — Bài 23: Thực hành: Tìm hiểu sự phát triển một số ngành dịch vụ
- MUC_1: `de_muc_sgk` = "1. Nội dung"
- MUC_2: `de_muc_sgk` = "2. Nguồn tư liệu"
- MUC_3: `de_muc_sgk` = "3. Gợi ý"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Khung gợi ý thực hiện: bốn ý đoạn văn quảng bá.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 65. DL12_B24 — Bài 24: Khai thác thế mạnh ở Trung du và miền núi phía Bắc
- MUC_1: `de_muc_sgk` = "I. Khái quát"
- MUC_2: `de_muc_sgk` = "II. Khai thác thế mạnh để phát triển kinh tế: 1. Khai thác và chế biến khoáng sản; 2. Phát triển thuỷ điện"
- MUC_3: `de_muc_sgk` = "II. Khai thác thế mạnh để phát triển kinh tế: 3. Phát triển cây công nghiệp, rau quả có nguồn gốc cận nhiệt và ôn đới; 4. Phát triển chăn nuôi gia súc lớn; III. Ý nghĩa của phát triển kinh tế - xã hội đối với quốc phòng an ninh"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 24: Số lượng trâu, bò của vùng và tỉ lệ so với cả nước 2010 đến 2024.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 66. DL12_B25 — Bài 25: Phát triển kinh tế – xã hội ở Đồng bằng sông Hồng
- MUC_1: `de_muc_sgk` = "I. Khái quát"
- MUC_2: `de_muc_sgk` = "II. Các thế mạnh và hạn chế đối với sự phát triển kinh tế - xã hội"
- MUC_3: `de_muc_sgk` = "III. Một số vấn đề phát triển kinh tế - xã hội: 1. Vấn đề phát triển công nghiệp; 2. Vấn đề phát triển dịch vụ"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 25: Một số tiêu chí về dân số và lao động 2010 và 2024.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 67. DL12_B26 — Bài 26: Thực hành: Tìm hiểu vấn đề phát triển kinh tế biển ở Đồng bằng sông Hồng
- MUC_1: `de_muc_sgk` = "1. Nội dung"
- MUC_2: `de_muc_sgk` = "2. Nguồn tư liệu"
- MUC_3: `de_muc_sgk` = "3. Gợi ý thực hiện"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Tư liệu chính: ba đường dẫn tham khảo về kinh tế biển.
- Lưu ý: Nguồn không nhất quán (VietJack ghi I/II/III, trái quy luật thực hành 1.2.3); áp 1.2.3, cần đối chiếu SGK giấy.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 68. DL12_B27 — Bài 27: Phát triển kinh tế – xã hội ở Bắc Trung Bộ
- MUC_1: `de_muc_sgk` = "I. Khái quát"
- MUC_2: `de_muc_sgk` = "II. Phát triển nông nghiệp, lâm nghiệp và thuỷ sản"
- MUC_3: `de_muc_sgk` = "III. Phát triển du lịch"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 27.1, 27.2 và 27.3: lúa, gia súc gia cầm, thuỷ sản.
- Lưu ý: Chưa khẳng định từng chữ tên mục II/III (chưa thấy trang lý thuyết nguyên văn).
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 69. DL12_B28 — Bài 28: Phát triển kinh tế – xã hội ở Duyên hải Nam Trung Bộ và Tây Nguyên (Nam Trung Bộ)
- MUC_1: `de_muc_sgk` = "I. Khái quát"
- MUC_2: `de_muc_sgk` = "II. Thế mạnh và hạn chế phát triển kinh tế"
- MUC_3: `de_muc_sgk` = "III. Các ngành kinh tế của vùng"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Bảng 28.1, 28.2 và 28.3: cá biển, cây công nghiệp, gỗ.
- Lưu ý: Chưa khẳng định từng chữ tên mục II/III (chưa thấy trang lý thuyết nguyên văn).
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 70. DL12_B29 — Bài 29: Thực hành: Phân tích ý nghĩa của phát triển kinh tế – xã hội đối với quốc phòng, an ninh ở Duyên hải Nam Trung Bộ và Tây Nguyên (Nam Trung Bộ)
- MUC_1: `de_muc_sgk` = "1. Nội dung"
- MUC_2: `de_muc_sgk` = "2. Nguồn tư liệu"
- MUC_3: `de_muc_sgk` = "3. Gợi ý thực hiện"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Tư liệu chính: ba đường dẫn tham khảo của Bài 29.
- Lưu ý: Nguồn ghi lẫn I./2./3.; áp 1.2.3, cần đối chiếu SGK giấy.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 71. DL12_B30 — Bài 30: Phát triển kinh tế – xã hội ở Đông Nam Bộ
- MUC_1: `de_muc_sgk` = "I. Khái quát"
- MUC_2: `de_muc_sgk` = "II. Các thế mạnh và hạn chế để phát triển kinh tế"
- MUC_3: `de_muc_sgk` = "III. Phát triển các ngành kinh tế; IV. Vấn đề bảo vệ môi trường"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Hình 30.1, 30.2, 30.3 và Bảng 30.1 đến 30.4: Đông Nam Bộ.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 72. DL12_B31 — Bài 31: Sử dụng hợp lí tự nhiên để phát triển kinh tế ở Đồng bằng sông Cửu Long
- MUC_1: `de_muc_sgk` = "I. Khái quát"
- MUC_2: `de_muc_sgk` = "II. Sử dụng hợp lí tự nhiên"
- MUC_3: `de_muc_sgk` = "III. Phát triển sản xuất lương thực và thực phẩm; IV. Phát triển du lịch"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Hình 31.1, 31.2, 31.3 và Bảng 31.1 đến 31.3: Đồng bằng sông Cửu Long.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 73. DL12_B32 — Bài 32: Thực hành: Viết báo cáo về biến đổi khí hậu ở Đồng bằng sông Cửu Long
- MUC_1: `de_muc_sgk` = "1. Nội dung"
- MUC_2: `de_muc_sgk` = "2. Nguồn tư liệu"
- MUC_3: `de_muc_sgk` = "3. Gợi ý cấu trúc báo cáo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Khung báo cáo trang 162 và ba đường dẫn tham khảo của Bài 32.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 74. DL12_B33 — Bài 33: Phát triển kinh tế và đảm bảo quốc phòng, an ninh ở Biển Đông và các đảo, quần đảo
- MUC_1: `de_muc_sgk` = "I. Khái quát về Biển Đông và các đảo, quần đảo"
- MUC_2: `de_muc_sgk` = "II. Tài nguyên thiên nhiên vùng biển, đảo Việt Nam"
- MUC_3: `de_muc_sgk` = "III. Vấn đề khai thác tổng hợp tài nguyên biển, đảo; IV. Sự cần thiết phải bảo vệ môi trường biển, đảo; V. Ý nghĩa chiến lược của Biển Đông trong phát triển kinh tế và đảm bảo quốc phòng an ninh"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Hình 33.1, 33.2 và Bảng 33.1 đến 33.3: Kinh tế biển, đảo Việt Nam.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 75. DL12_B34 — Bài 34: Thực hành: Viết báo cáo tuyên truyền về bảo vệ chủ quyền biển, đảo của Việt Nam
- MUC_1: `de_muc_sgk` = "1. Nội dung"
- MUC_2: `de_muc_sgk` = "2. Nguồn tư liệu"
- MUC_3: `de_muc_sgk` = "3. Gợi ý thực hiện"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Khung trang 171: mục tiêu, hai nội dung, nguồn tư liệu, bốn bước.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 76. DL12_B35 — Bài 35: Thực hành: Tìm hiểu Địa lí địa phương
- MUC_1: `de_muc_sgk` = "1. Nội dung"
- MUC_2: `de_muc_sgk` = "2. Nguồn tư liệu"
- MUC_3: `de_muc_sgk` = "3. Gợi ý cấu trúc báo cáo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Địa lí 12); hình/bảng cần tìm: Khung trang 172 đến 173: mục tiêu, nội dung, tư liệu, bốn chủ đề.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### Kinh tế và Pháp luật 10

#### 77. KTPL10_B01 — Bài 1: Các hoạt động kinh tế cơ bản trong đời sống xã hội
- MUC_1: `de_muc_sgk` = "1. Hoạt động sản xuất"
- MUC_2: `de_muc_sgk` = "2. Hoạt động phân phối – trao đổi"
- MUC_3: `de_muc_sgk` = "3. Hoạt động tiêu dùng"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Hình ảnh trang 7 đến 9: sản xuất ô tô, lúa; chợ phiên; tranh gạo.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 78. KTPL10_B02 — Bài 2: Các chủ thể của nền kinh tế
- MUC_1: `de_muc_sgk` = "1. Chủ thể sản xuất"
- MUC_2: `de_muc_sgk` = "2. Chủ thể tiêu dùng"
- MUC_3: `de_muc_sgk` = "3. Chủ thể trung gian; 4. Chủ thể Nhà nước"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Tranh trang 12 đến 15: cổ đông, công nhân may, sữa, cá, việc làm.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 79. KTPL10_B03 — Bài 3: Thị trường
- MUC_1: `de_muc_sgk` = "1. Khái niệm thị trường"
- MUC_2: `de_muc_sgk` = "2. Các loại thị trường"
- MUC_3: `de_muc_sgk` = "3. Các chức năng cơ bản của thị trường"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Hình trang 19, 20: vật liệu xây dựng, bảng giá chứng khoán.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 80. KTPL10_B04 — Bài 4: Cơ chế thị trường
- MUC_1: `de_muc_sgk` = "1. Cơ chế thị trường: a) Khái niệm cơ chế thị trường"
- MUC_2: `de_muc_sgk` = "1. Cơ chế thị trường: b) Ưu điểm của cơ chế thị trường; c) Nhược điểm của cơ chế thị trường"
- MUC_3: `de_muc_sgk` = "2. Giá cả thị trường: a) Khái niệm giá cả thị trường; b) Chức năng của giá cả thị trường"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Hình trang 24: xưởng dệt may Việt Nam.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 81. KTPL10_B05 — Bài 5: Ngân sách nhà nước
- MUC_1: `de_muc_sgk` = "1. Khái niệm, đặc điểm của ngân sách nhà nước"
- MUC_2: `de_muc_sgk` = "2. Vai trò của ngân sách nhà nước"
- MUC_3: `de_muc_sgk` = "3. Quy định cơ bản của pháp luật về quyền và nghĩa vụ công dân trong việc thực hiện pháp luật ngân sách"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Hình 2 trang 30: Thu, chi ngân sách nhà nước quý một năm hai nghìn không trăm hai mươi sáu.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 82. KTPL10_B06 — Bài 6: Thuế
- MUC_1: `de_muc_sgk` = "1. Thuế và vai trò của thuế: a) Thuế là gì? b) Vai trò của thuế"
- MUC_2: `de_muc_sgk` = "2. Một số loại thuế phổ biến"
- MUC_3: `de_muc_sgk` = "3. Quy định cơ bản của pháp luật về quyền và nghĩa vụ công dân trong việc thực hiện pháp luật thuế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Hình 1 trang 37: Biểu thuế lũy tiến thu nhập tiền lương, tiền công.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 83. KTPL10_B07 — Bài 7: Sản xuất kinh doanh và các mô hình sản xuất kinh doanh
- MUC_1: `de_muc_sgk` = "1. Vai trò của sản xuất kinh doanh"
- MUC_2: `de_muc_sgk` = "2. Một số mô hình sản xuất kinh doanh: a) Hộ sản xuất kinh doanh; b) Hợp tác xã, Liên hiệp hợp tác xã"
- MUC_3: `de_muc_sgk` = "2. Một số mô hình sản xuất kinh doanh: c) Doanh nghiệp"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Ảnh trang 45: Hộ sản xuất kinh doanh.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 84. KTPL10_B08 — Bài 8: Tín dụng và vai trò của tín dụng trong đời sống
- MUC_1: `de_muc_sgk` = "1. Khái niệm và đặc điểm của tín dụng"
- MUC_2: `de_muc_sgk` = "2. Vai trò của tín dụng: luân chuyển nguồn vốn"
- MUC_3: `de_muc_sgk` = "2. Vai trò của tín dụng: điều tiết và thúc đẩy phát triển"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Ảnh trang 55: Giao dịch tín dụng tại ngân hàng.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 85. KTPL10_B09 — Bài 9: Dịch vụ tín dụng
- MUC_1: `de_muc_sgk` = "1. Tín dụng ngân hàng"
- MUC_2: `de_muc_sgk` = "2. Tín dụng thương mại; 3. Tín dụng tiêu dùng"
- MUC_3: `de_muc_sgk` = "4. Tín dụng nhà nước"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Ảnh trang 63: Thẻ tín dụng ngân hàng.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 86. KTPL10_B10 — Bài 10: Lập kế hoạch tài chính cá nhân
- MUC_1: `de_muc_sgk` = "1. Khái niệm kế hoạch tài chính cá nhân"
- MUC_2: `de_muc_sgk` = "2. Các loại kế hoạch tài chính cá nhân; 3. Tầm quan trọng của việc lập kế hoạch tài chính cá nhân"
- MUC_3: `de_muc_sgk` = "4. Các bước lập kế hoạch tài chính cá nhân"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Biểu đồ tròn trang 73: Phân bổ thu nhập theo quy tắc tám mươi, mười ba, bảy.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 87. KTPL10_B11 — Bài 11: Khái niệm, đặc điểm và vai trò của pháp luật
- MUC_1: `de_muc_sgk` = "1. Khái niệm và đặc điểm của pháp luật: a) Khái niệm pháp luật"
- MUC_2: `de_muc_sgk` = "1. Khái niệm và đặc điểm của pháp luật: b) Đặc điểm của pháp luật"
- MUC_3: `de_muc_sgk` = "2. Vai trò của pháp luật trong đời sống xã hội: a) Pháp luật là phương tiện để Nhà nước quản lí xã hội; b) Pháp luật là phương tiện để công dân thực hiện quyền và nghĩa vụ của mình"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Khung chốt trang 79–80: Ba đặc điểm của pháp luật.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 88. KTPL10_B12 — Bài 12: Hệ thống pháp luật và văn bản pháp luật Việt Nam
- MUC_1: `de_muc_sgk` = "1. Hệ thống pháp luật Việt Nam"
- MUC_2: `de_muc_sgk` = "2. Văn bản pháp luật Việt Nam: a) Văn bản quy phạm pháp luật"
- MUC_3: `de_muc_sgk` = "2. Văn bản pháp luật Việt Nam: b) Văn bản áp dụng pháp luật"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Sơ đồ trang 85: Hệ thống pháp luật Việt Nam.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 89. KTPL10_B13 — Bài 13: Thực hiện pháp luật
- MUC_1: `de_muc_sgk` = "1. Khái niệm thực hiện pháp luật"
- MUC_2: `de_muc_sgk` = "2. Các hình thức thực hiện pháp luật: a) Tuân thủ pháp luật; b) Thi hành pháp luật"
- MUC_3: `de_muc_sgk` = "2. Các hình thức thực hiện pháp luật: c) Sử dụng pháp luật; d) Áp dụng pháp luật"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Tranh trang 94: Toà tuyên án.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 90. KTPL10_B14 — Bài 14: Khái niệm, đặc điểm, vị trí của Hiến pháp
- MUC_1: `de_muc_sgk` = "1. Khái niệm và vị trí của Hiến pháp nước Cộng hòa xã hội chủ nghĩa Việt Nam: khái niệm Hiến pháp"
- MUC_2: `de_muc_sgk` = "2. Đặc điểm của Hiến pháp nước Cộng hòa xã hội chủ nghĩa Việt Nam"
- MUC_3: `de_muc_sgk` = "1. Khái niệm và vị trí của Hiến pháp nước Cộng hòa xã hội chủ nghĩa Việt Nam: vị trí của Hiến pháp"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Bảng trang 100: Đặc điểm của Hiến pháp.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 91. KTPL10_B15 — Bài 15: Nội dung cơ bản của Hiến pháp về chế độ chính trị
- MUC_1: `de_muc_sgk` = "1. Chủ quyền, lãnh thổ, Quốc kì, Quốc huy, Quốc ca, Quốc khánh, Thủ đô"
- MUC_2: `de_muc_sgk` = "2. Hình thức chính thể, bản chất Nhà nước và tổ chức quyền lực"
- MUC_3: `de_muc_sgk` = "3. Chính sách dân tộc và đường lối đối ngoại"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Bảng trang 107: Quy định của Hiến pháp về chế độ chính trị.
- Lưu ý: Chưa chắc cấu trúc mục (nguồn VietJack và VnDoc/đề cương ghi khác nhau); giữ số/nội dung thẻ hiện hành, cần đối chiếu SGK giấy.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 92. KTPL10_B16 — Bài 16: Nội dung cơ bản của Hiến pháp về quyền con người, quyền và nghĩa vụ cơ bản của công dân
- MUC_1: `de_muc_sgk` = "1. Một số nội dung của Hiến pháp năm 2013 về quyền con người"
- MUC_2: `de_muc_sgk` = "2. Một số nội dung của Hiến pháp năm 2013 về quyền và nghĩa vụ cơ bản của công dân: a) Quyền chính trị, dân sự; b) Quyền kinh tế, văn hoá, xã hội"
- MUC_3: `de_muc_sgk` = "2. Một số nội dung của Hiến pháp năm 2013 về quyền và nghĩa vụ cơ bản của công dân: c) Nghĩa vụ cơ bản của công dân"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Bảng trang 113: Nhóm quyền, nghĩa vụ theo Hiến pháp.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 93. KTPL10_B17 — Bài 17: Nội dung cơ bản của Hiến pháp về kinh tế, văn hoá, xã hội, giáo dục, khoa học, công nghệ, môi trường
- MUC_1: `de_muc_sgk` = "1. Nội dung cơ bản của Hiến pháp về kinh tế"
- MUC_2: `de_muc_sgk` = "2. Nội dung cơ bản của Hiến pháp về văn hoá, xã hội; 3. Nội dung cơ bản của Hiến pháp về giáo dục"
- MUC_3: `de_muc_sgk` = "4. Nội dung cơ bản của Hiến pháp về khoa học, công nghệ; 5. Nội dung cơ bản của Hiến pháp về môi trường"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Bảng trang 119: Nội dung, quy định của Hiến pháp, hành vi thực hiện tốt.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 94. KTPL10_B18 — Bài 18: Đặc điểm, cấu trúc và nguyên tắc hoạt động của hệ thống chính trị nước Cộng hoà xã hội chủ nghĩa Việt Nam
- MUC_1: `de_muc_sgk` = "1. Cấu trúc của hệ thống chính trị Việt Nam; 3. Đặc điểm cơ bản của hệ thống chính trị Việt Nam"
- MUC_2: `de_muc_sgk` = "2. Nguyên tắc tổ chức và hoạt động của hệ thống chính trị Việt Nam"
- MUC_3: `de_muc_sgk` = "Tổng hợp vai trò và mối quan hệ của các tổ chức trong hệ thống chính trị (sách không có mục riêng)" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Sơ đồ trang 122: Cấu trúc hệ thống chính trị nước Cộng hoà xã hội chủ nghĩa Việt Nam.
- Lưu ý: LỆCH MÃ: nội dung thẻ là Bài 19 SGK thật (hệ thống chính trị); thiếu thẻ đúng mã Bài 18 thật (bộ máy nhà nước) và Bài 20 thật (đặc điểm, nguyên tắc bộ máy nhà nước). Sao chỉ gắn số mục theo nội dung thẻ, không tự đổi mã/nội dung đọc; chờ Đạo diễn quyết.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 95. KTPL10_B19 — Bài 19: Quốc hội, Chủ tịch nước và Chính phủ nước Cộng hoà xã hội chủ nghĩa Việt Nam
- MUC_1: `de_muc_sgk` = "1. Quốc hội: a) Chức năng của Quốc hội"
- MUC_2: `de_muc_sgk` = "2. Chủ tịch nước: a) Chức năng, nhiệm vụ, quyền hạn của Chủ tịch nước"
- MUC_3: `de_muc_sgk` = "3. Chính phủ: a) Chức năng của Chính phủ"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Bảng trang 131: Chức năng, nhiệm vụ của Quốc hội.
- Lưu ý: LỆCH MÃ: nội dung thẻ là Bài 21 SGK thật (Quốc hội, Chủ tịch nước, Chính phủ).
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 96. KTPL10_B20 — Bài 20: Toà án nhân dân và Viện kiểm sát nhân dân
- MUC_1: `de_muc_sgk` = "1. Tòa án nhân dân: a) Chức năng của Tòa án nhân dân"
- MUC_2: `de_muc_sgk` = "2. Viện kiểm sát nhân dân: a) Chức năng của Viện kiểm sát nhân dân — thực hành quyền công tố"
- MUC_3: `de_muc_sgk` = "2. Viện kiểm sát nhân dân: a) Chức năng của Viện kiểm sát nhân dân — kiểm sát hoạt động tư pháp"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Khung Em có biết trang 138: Điều 46 nhiệm vụ, quyền hạn của Toà án nhân dân tối cao.
- Lưu ý: LỆCH MÃ: nội dung thẻ là Bài 22 SGK thật rút gọn (Tòa án/Viện kiểm sát), trùng B22 bản chi tiết.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 97. KTPL10_B21 — Bài 21: Hội đồng nhân dân và Uỷ ban nhân dân
- MUC_1: `de_muc_sgk` = "1. Hội đồng nhân dân: a) Chức năng của Hội đồng nhân dân"
- MUC_2: `de_muc_sgk` = "1. Hội đồng nhân dân: a) Chức năng của Hội đồng nhân dân (nhiệm vụ)"
- MUC_3: `de_muc_sgk` = "2. Ủy ban nhân dân: a) Chức năng của Ủy ban nhân dân"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Bảng trang 145: Ba chức năng của Hội đồng nhân dân.
- Lưu ý: LỆCH MÃ: nội dung thẻ là Bài 23 SGK thật rút gọn (HĐND/UBND), trùng B23 bản chi tiết.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 98. KTPL10_B22 — Bài 22: Tòa án nhân dân và Viện kiểm sát nhân dân
- MUC_I: `de_muc_sgk` = "1. Tòa án nhân dân: a) Chức năng của Tòa án nhân dân"
- MUC_II: `de_muc_sgk` = "1. Tòa án nhân dân: b) Cơ cấu tổ chức và hoạt động của Tòa án nhân dân — cơ cấu tổ chức"
- MUC_III: `de_muc_sgk` = "1. Tòa án nhân dân: b) Cơ cấu tổ chức và hoạt động của Tòa án nhân dân — hoạt động xét xử"
- MUC_IV: `de_muc_sgk` = "2. Viện kiểm sát nhân dân: a) Chức năng của Viện kiểm sát nhân dân — thực hành quyền công tố"
- MUC_V: `de_muc_sgk` = "2. Viện kiểm sát nhân dân: a) Chức năng của Viện kiểm sát nhân dân — kiểm sát hoạt động tư pháp"
- MUC_VI: `de_muc_sgk` = "2. Viện kiểm sát nhân dân: b) Cơ cấu tổ chức và hoạt động của Viện kiểm sát nhân dân"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Sơ đồ cơ cấu tổ chức Tòa án nhân dân: Từ tối cao đến cấp huyện, quân sự; Ảnh phiên tòa xét xử sơ thẩm: Xét xử công khai, tập thể, đa số; Sơ đồ chức năng Viện kiểm sát: Công tố và kiểm sát hoạt động tư pháp; Sơ đồ hệ thống Viện kiểm sát nhân dân: Viện trưởng lãnh đạo thống nhất.
- Hash trường đọc trước/sau khớp (65 khoá; manifest app 65 khoá, khớp).
#### 99. KTPL10_B23 — Bài 23: Hội đồng nhân dân và Ủy ban nhân dân
- MUC_I: `de_muc_sgk` = "1. Hội đồng nhân dân: a) Chức năng của Hội đồng nhân dân"
- MUC_II: `de_muc_sgk` = "1. Hội đồng nhân dân: b) Cơ cấu tổ chức của Hội đồng nhân dân"
- MUC_III: `de_muc_sgk` = "1. Hội đồng nhân dân: c) Hoạt động của Hội đồng nhân dân"
- MUC_IV: `de_muc_sgk` = "2. Ủy ban nhân dân: a) Chức năng của Ủy ban nhân dân"
- MUC_V: `de_muc_sgk` = "2. Ủy ban nhân dân: b) Cơ cấu tổ chức của Ủy ban nhân dân"
- MUC_VI: `de_muc_sgk` = "2. Ủy ban nhân dân: c) Hoạt động của Ủy ban nhân dân"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 10); hình/bảng cần tìm: Sơ đồ cơ cấu tổ chức Hội đồng nhân dân: Thường trực, các Ban, Tổ đại biểu; Ảnh kì họp Hội đồng nhân dân: Thảo luận, biểu quyết thông qua nghị quyết; Sơ đồ chức năng Ủy ban nhân dân: Chấp hành nghị quyết, thi hành pháp luật; Sơ đồ cơ cấu Ủy ban nhân dân: Sở cấp tỉnh, Phòng cấp huyện, Ủy viên chuyên môn.
- Hash trường đọc trước/sau khớp (65 khoá; manifest app 65 khoá, khớp).

### Kinh tế và Pháp luật 11

#### 100. KTPL11_B01 — Bài 1: Cạnh tranh trong nền kinh tế thị trường
- MUC_1: `de_muc_sgk` = "1. Khái niệm cạnh tranh"
- MUC_2: `de_muc_sgk` = "2. Nguyên nhân dẫn đến cạnh tranh"
- MUC_3: `de_muc_sgk` = "3. Vai trò của cạnh tranh; 4. Cạnh tranh không lành mạnh"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp Em có biết trang 9: Hành vi cạnh tranh không lành mạnh.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 101. KTPL11_B02 — Bài 2: Cung – cầu trong nền kinh tế thị trường
- MUC_1: `de_muc_sgk` = "1. Cung và các nhân tố ảnh hưởng đến cung"
- MUC_2: `de_muc_sgk` = "2. Cầu và các nhân tố ảnh hưởng đến cầu"
- MUC_3: `de_muc_sgk` = "3. Mối quan hệ cung – cầu và vai trò của quan hệ cung – cầu"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 14: Vai trò của quan hệ cung – cầu.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 102. KTPL11_B03 — Bài 3: Lạm phát
- MUC_1: `de_muc_sgk` = "1. Khái niệm và các loại hình lạm phát"
- MUC_2: `de_muc_sgk` = "2. Nguyên nhân dẫn đến lạm phát"
- MUC_3: `de_muc_sgk` = "3. Hậu quả của lạm phát; 4. Vai trò của Nhà nước trong kiểm soát và kiềm chế lạm phát"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Biểu đồ trang 17: Tốc độ tăng chỉ số giá tiêu dùng giai đoạn hai nghìn mười sáu đến hai nghìn hai mươi mốt.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 103. KTPL11_B04 — Bài 4: Thất nghiệp
- MUC_1: `de_muc_sgk` = "1. Khái niệm thất nghiệp và các loại hình thất nghiệp"
- MUC_2: `de_muc_sgk` = "2. Nguyên nhân dẫn đến thất nghiệp"
- MUC_3: `de_muc_sgk` = "3. Hậu quả của thất nghiệp; 4. Vai trò của Nhà nước trong giải quyết thất nghiệp"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hình ảnh trang 27: Phòng bảo hiểm thất nghiệp.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 104. KTPL11_B05 — Bài 5: Thị trường lao động và việc làm
- MUC_1: `de_muc_sgk` = "1. Lao động và thị trường lao động"
- MUC_2: `de_muc_sgk` = "2. Việc làm và thị trường việc làm"
- MUC_3: `de_muc_sgk` = "3. Mối quan hệ giữa thị trường lao động và thị trường việc làm; 4. Xu hướng tuyển dụng lao động của thị trường lao động"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 34: Bốn xu hướng thị trường lao động.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 105. KTPL11_B06 — Bài 6: Ý tưởng, cơ hội kinh doanh và các năng lực cần thiết của người kinh doanh
- MUC_1: `de_muc_sgk` = "1. Khái niệm và tầm quan trọng của việc xây dựng ý tưởng kinh doanh, các nguồn giúp tạo ý tưởng kinh doanh"
- MUC_2: `de_muc_sgk` = "2. Khái niệm cơ hội kinh doanh và tầm quan trọng của việc xác định, đánh giá các cơ hội kinh doanh"
- MUC_3: `de_muc_sgk` = "3. Các năng lực cần thiết của người kinh doanh"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 40: Bốn năng lực cần thiết của người kinh doanh.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 106. KTPL11_B07 — Bài 7: Đạo đức kinh doanh
- MUC_1: `de_muc_sgk` = "1. Quan niệm và biểu hiện của đạo đức kinh doanh: a) Quan niệm về đạo đức kinh doanh"
- MUC_2: `de_muc_sgk` = "1. Quan niệm và biểu hiện của đạo đức kinh doanh: b) Biểu hiện của đạo đức kinh doanh"
- MUC_3: `de_muc_sgk` = "2. Vai trò của đạo đức kinh doanh"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 43: Năm phẩm chất đạo đức trong kinh doanh.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 107. KTPL11_B08 — Bài 8: Văn hoá tiêu dùng
- MUC_1: `de_muc_sgk` = "1. Vai trò của tiêu dùng đối với sự phát triển kinh tế"
- MUC_2: `de_muc_sgk` = "2. Khái niệm và vai trò của văn hoá tiêu dùng"
- MUC_3: `de_muc_sgk` = "3. Đặc điểm văn hoá tiêu dùng Việt Nam và biện pháp xây dựng văn hoá tiêu dùng"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 49: Bốn đặc điểm văn hoá tiêu dùng Việt Nam.
- Lưu ý: Thẻ thiếu mục 4. Thực hiện hành vi tiêu dùng có văn hoá của SGK; cần Đạo diễn quyết bổ sung thẻ (buộc sinh giọng mới).
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 108. KTPL11_B09 — Bài 9: Quyền bình đẳng của công dân trước pháp luật
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền bình đẳng của công dân trước pháp luật: a) Công dân bình đẳng về quyền và nghĩa vụ"
- MUC_2: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền bình đẳng của công dân trước pháp luật: b) Công dân bình đẳng về trách nhiệm pháp lí"
- MUC_3: `de_muc_sgk` = "2. Ý nghĩa của quyền bình đẳng của công dân trước pháp luật"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận mục một: Bình đẳng về quyền, nghĩa vụ và trách nhiệm pháp lí.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 109. KTPL11_B10 — Bài 10: Bình đẳng giới trong các lĩnh vực
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về bình đẳng giới trong các lĩnh vực: a) Bình đẳng giới trong lĩnh vực chính trị; b) Bình đẳng giới trong lĩnh vực kinh tế"
- MUC_2: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về bình đẳng giới trong các lĩnh vực: c) Bình đẳng giới trong lĩnh vực lao động; d) Bình đẳng giới trong lĩnh vực giáo dục và đào tạo; e) Bình đẳng giới trong gia đình"
- MUC_3: `de_muc_sgk` = "2. Ý nghĩa của bình đẳng giới trong các lĩnh vực"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 64–65: Năm lĩnh vực bình đẳng giới.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 110. KTPL11_B11 — Bài 11: Quyền bình đẳng giữa các dân tộc
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền bình đẳng giữa các dân tộc: a) Bình đẳng về chính trị; b) Bình đẳng về kinh tế"
- MUC_2: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền bình đẳng giữa các dân tộc: c) Bình đẳng về văn hoá, giáo dục"
- MUC_3: `de_muc_sgk` = "2. Ý nghĩa của quyền bình đẳng giữa các dân tộc"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 72: Ba lĩnh vực bình đẳng dân tộc.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 111. KTPL11_B12 — Bài 12: Quyền bình đẳng giữa các tôn giáo
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền bình đẳng giữa các tôn giáo: a) Quyền bình đẳng giữa các tôn giáo"
- MUC_2: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền bình đẳng giữa các tôn giáo: b) Nghĩa vụ của công dân; c) Trách nhiệm pháp lí"
- MUC_3: `de_muc_sgk` = "2. Ý nghĩa của quyền bình đẳng giữa các tôn giáo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 78: Ba nội dung bình đẳng tôn giáo.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 112. KTPL11_B13 — Bài 13: Quyền và nghĩa vụ của công dân trong tham gia quản lí nhà nước và xã hội
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ cơ bản của công dân trong tham gia quản lí nhà nước và xã hội: a) Quyền của công dân"
- MUC_2: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ cơ bản của công dân trong tham gia quản lí nhà nước và xã hội: b) Nghĩa vụ của công dân"
- MUC_3: `de_muc_sgk` = "2. Hậu quả của hành vi vi phạm quyền và nghĩa vụ cơ bản của công dân trong tham gia quản lí nhà nước và xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 84: Hậu quả vi phạm quyền và nghĩa vụ công dân.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 113. KTPL11_B14 — Bài 14: Quyền và nghĩa vụ của công dân về bầu cử và ứng cử
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ cơ bản của công dân về bầu cử, ứng cử: a) Quyền bầu cử"
- MUC_2: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ cơ bản của công dân về bầu cử, ứng cử: b) Quyền ứng cử; c) Nghĩa vụ về bầu cử, ứng cử"
- MUC_3: `de_muc_sgk` = "2. Hậu quả của hành vi vi phạm quyền và nghĩa vụ cơ bản của công dân về bầu cử, ứng cử"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 92: Hậu quả vi phạm quyền và nghĩa vụ về bầu cử và ứng cử.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 114. KTPL11_B15 — Bài 15: Quyền và nghĩa vụ của công dân về khiếu nại, tố cáo
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ cơ bản của công dân về khiếu nại, tố cáo: a) Quyền khiếu nại"
- MUC_2: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ cơ bản của công dân về khiếu nại, tố cáo: b) Quyền tố cáo; c) Nghĩa vụ về khiếu nại, tố cáo"
- MUC_3: `de_muc_sgk` = "2. Hậu quả của hành vi vi phạm quyền và nghĩa vụ cơ bản của công dân về khiếu nại, tố cáo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 100: Hậu quả vi phạm quyền và nghĩa vụ về khiếu nại, tố cáo.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 115. KTPL11_B16 — Bài 16: Quyền và nghĩa vụ của công dân về bảo vệ Tổ quốc
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ cơ bản của công dân trong bảo vệ Tổ quốc: a) Quyền của công dân"
- MUC_2: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ cơ bản của công dân trong bảo vệ Tổ quốc: b) Nghĩa vụ của công dân"
- MUC_3: `de_muc_sgk` = "2. Hậu quả của hành vi vi phạm quyền và nghĩa vụ cơ bản của công dân trong bảo vệ Tổ quốc"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận trang 106: Hậu quả vi phạm quyền và nghĩa vụ về bảo vệ Tổ quốc.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 116. KTPL11_B17 — Bài 17: Quyền bất khả xâm phạm về thân thể và quyền được pháp luật bảo hộ về tính mạng, sức khoẻ, danh dự, nhân phẩm của công dân
- MUC_1: `de_muc_sgk` = "1. Quyền bất khả xâm phạm về thân thể của công dân"
- MUC_2: `de_muc_sgk` = "2. Quyền được pháp luật bảo hộ về tính mạng, sức khoẻ, danh dự và nhân phẩm của công dân"
- MUC_3: `de_muc_sgk` = "3. Trách nhiệm của học sinh trong việc thực hiện quyền bất khả xâm phạm về thân thể và quyền được pháp luật bảo hộ về tính mạng, sức khoẻ, danh dự, nhân phẩm của công dân"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Bốn bức tranh trang 114: Trách nhiệm của học sinh.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 117. KTPL11_B18 — Bài 18: Quyền bất khả xâm phạm về chỗ ở của công dân
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền bất khả xâm phạm về chỗ ở của công dân"
- MUC_2: `de_muc_sgk` = "2. Hậu quả của hành vi vi phạm quyền bất khả xâm phạm về chỗ ở của công dân"
- MUC_3: `de_muc_sgk` = "3. Trách nhiệm của học sinh trong việc thực hiện quyền bất khả xâm phạm về chỗ ở của công dân"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận hậu quả vi phạm quyền bất khả xâm phạm về chỗ ở.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 118. KTPL11_B19 — Bài 19: Quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín của công dân
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín của công dân"
- MUC_2: `de_muc_sgk` = "2. Hậu quả của hành vi vi phạm quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín của công dân"
- MUC_3: `de_muc_sgk` = "3. Trách nhiệm của học sinh trong việc thực hiện quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín của công dân"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận hậu quả vi phạm quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 119. KTPL11_B20 — Bài 20: Quyền và nghĩa vụ của công dân về tự do ngôn luận, báo chí và tiếp cận thông tin
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ của công dân về tự do ngôn luận, báo chí và tiếp cận thông tin"
- MUC_2: `de_muc_sgk` = "2. Hậu quả của hành vi vi phạm quyền và nghĩa vụ của công dân về tự do ngôn luận, báo chí và tiếp cận thông tin"
- MUC_3: `de_muc_sgk` = "3. Trách nhiệm của học sinh trong việc thực hiện quyền và nghĩa vụ của công dân về tự do ngôn luận, báo chí và tiếp cận thông tin"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận hậu quả vi phạm quyền và nghĩa vụ của công dân về tự do ngôn luận, báo chí và tiếp cận thông tin.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 120. KTPL11_B21 — Bài 21: Quyền và nghĩa vụ của công dân về tự do tín ngưỡng và tôn giáo
- MUC_1: `de_muc_sgk` = "1. Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ của công dân về tự do tín ngưỡng và tôn giáo"
- MUC_2: `de_muc_sgk` = "2. Hậu quả của hành vi vi phạm quyền và nghĩa vụ của công dân về tự do tín ngưỡng và tôn giáo"
- MUC_3: `de_muc_sgk` = "3. Trách nhiệm của học sinh trong việc thực hiện quyền và nghĩa vụ của công dân về tự do tín ngưỡng và tôn giáo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 11); hình/bảng cần tìm: Hộp kết luận hậu quả vi phạm quyền và nghĩa vụ của công dân về tự do tín ngưỡng và tôn giáo.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### Kinh tế và Pháp luật 12

#### 121. KTPL12_B01 — Bài 1: Tăng trưởng và phát triển kinh tế
- MUC_1: `de_muc_sgk` = "1. Tăng trưởng kinh tế"
- MUC_2: `de_muc_sgk` = "2. Phát triển kinh tế"
- MUC_3: `de_muc_sgk` = "3. Mối quan hệ giữa tăng trưởng kinh tế và phát triển bền vững"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Hộp kết luận phân biệt tăng trưởng kinh tế và phát triển kinh tế.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 122. KTPL12_B02 — Bài 2: Hội nhập kinh tế quốc tế
- MUC_1: `de_muc_sgk` = "1. Khái niệm và sự cần thiết hội nhập kinh tế quốc tế"
- MUC_2: `de_muc_sgk` = "2. Các hình thức hội nhập kinh tế quốc tế"
- MUC_3: `de_muc_sgk` = "3. Đường lối, chính sách hội nhập kinh tế quốc tế của Việt Nam"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Biểu đồ 1. Mức độ đóng góp của khu vực đầu tư trực tiếp nước ngoài vào tổng sản phẩm quốc nội của Việt Nam giai đoạn hai nghìn mười đến hai nghìn hai mươi mốt.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 123. KTPL12_B03 — Bài 3: Bảo hiểm
- MUC_1: `de_muc_sgk` = "1. Bảo hiểm và một số loại hình bảo hiểm"
- MUC_2: `de_muc_sgk` = "1. Bảo hiểm thương mại: tài sản, con người, trách nhiệm dân sự"
- MUC_3: `de_muc_sgk` = "2. Vai trò của bảo hiểm"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Bảng 1. Một số số liệu của ngành Bảo hiểm Việt Nam giai đoạn hai nghìn mười tám đến hai nghìn hai mươi mốt.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 124. KTPL12_B04 — Bài 4: An sinh xã hội
- MUC_1: `de_muc_sgk` = "1. An sinh xã hội, hỗ trợ việc làm và chính sách về bảo hiểm"
- MUC_2: `de_muc_sgk` = "1. Trợ giúp xã hội và bảo đảm các dịch vụ xã hội cơ bản"
- MUC_3: `de_muc_sgk` = "2. Vai trò của an sinh xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Thông tin kết quả thực hiện các chính sách an sinh xã hội của Việt Nam trong bài.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 125. KTPL12_B05 — Bài 5: Lập kế hoạch kinh doanh
- MUC_1: `de_muc_sgk` = "1. Lập kế hoạch kinh doanh"
- MUC_2: `de_muc_sgk` = "2. Các bước lập kế hoạch kinh doanh: xác định ý tưởng và mục tiêu"
- MUC_3: `de_muc_sgk` = "2. Các bước lập kế hoạch kinh doanh: điều kiện, chiến lược, cơ hội và rủi ro"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Thông tin nội dung cơ bản của kế hoạch kinh doanh trong bài.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 126. KTPL12_B06 — Bài 6: Trách nhiệm xã hội của doanh nghiệp
- MUC_1: `de_muc_sgk` = "1. Khái niệm, hình thức thực hiện trách nhiệm xã hội của doanh nghiệp: khái niệm"
- MUC_2: `de_muc_sgk` = "1. Khái niệm, hình thức thực hiện trách nhiệm xã hội của doanh nghiệp: các hình thức thực hiện"
- MUC_3: `de_muc_sgk` = "2. Ý nghĩa của việc thực hiện trách nhiệm xã hội của doanh nghiệp"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Sơ đồ bốn hình thức trách nhiệm xã hội của doanh nghiệp trong bài.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 127. KTPL12_B07 — Bài 7: Quản lí thu, chi trong gia đình
- MUC_1: `de_muc_sgk` = "1. Quản lí thu, chi và sự cần thiết phải quản lí thu, chi trong gia đình"
- MUC_2: `de_muc_sgk` = "2. Xây dựng kế hoạch: mục tiêu tài chính và nguồn thu nhập"
- MUC_3: `de_muc_sgk` = "2. Xây dựng kế hoạch: phân chia khoản chi và thực hiện kế hoạch"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Sơ đồ năm bước xây dựng kế hoạch quản lí thu, chi trong gia đình.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 128. KTPL12_B08 — Bài 8: Quyền và nghĩa vụ của công dân về kinh doanh và nộp thuế
- MUC_1: `de_muc_sgk` = "1. Quyền và nghĩa vụ cơ bản của công dân về kinh doanh: quyền cơ bản"
- MUC_2: `de_muc_sgk` = "1. Quyền và nghĩa vụ cơ bản của công dân về kinh doanh: nghĩa vụ cơ bản"
- MUC_3: `de_muc_sgk` = "2. Quyền và nghĩa vụ cơ bản của công dân về nộp thuế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Thông tin Điều 7, Điều 8 Luật Doanh nghiệp năm 2020 về quyền, nghĩa vụ doanh nghiệp.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 129. KTPL12_B09 — Bài 9: Quyền và nghĩa vụ của công dân về sở hữu tài sản và tôn trọng tài sản của người khác
- MUC_1: `de_muc_sgk` = "1. Quyền và nghĩa vụ cơ bản của công dân về sở hữu tài sản: quyền cơ bản"
- MUC_2: `de_muc_sgk` = "1. Quyền và nghĩa vụ cơ bản của công dân về sở hữu tài sản: nghĩa vụ cơ bản"
- MUC_3: `de_muc_sgk` = "2. Nghĩa vụ tôn trọng tài sản của người khác"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Thông tin Điều 32 Hiến pháp năm 2013 và Điều 158 Bộ luật Dân sự năm 2015 về quyền sở hữu.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 130. KTPL12_B10 — Bài 10: Quyền và nghĩa vụ của công dân trong hôn nhân và gia đình
- MUC_1: `de_muc_sgk` = "1. Quyền và nghĩa vụ của công dân trong hôn nhân"
- MUC_2: `de_muc_sgk` = "2. Quyền và nghĩa vụ của công dân trong gia đình: a) Quyền và nghĩa vụ giữa vợ và chồng"
- MUC_3: `de_muc_sgk` = "2. Quyền và nghĩa vụ của công dân trong gia đình: b) Quyền và nghĩa vụ giữa cha mẹ và con, giữa các thành viên khác trong gia đình"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Thông tin Điều 36 Hiến pháp năm 2013 và Điều 5 Luật Hôn nhân và Gia đình năm 2014 về bảo vệ chế độ hôn nhân.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 131. KTPL12_B11 — Bài 11: Quyền và nghĩa vụ của công dân trong học tập
- MUC_1: `de_muc_sgk` = "1. Quyền của công dân trong học tập: bình đẳng về cơ hội và ưu tiên trong giáo dục"
- MUC_2: `de_muc_sgk` = "1. Quyền của công dân trong học tập: học không hạn chế, chọn ngành nghề, học suốt đời"
- MUC_3: `de_muc_sgk` = "2. Nghĩa vụ của công dân trong học tập"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Thông tin Điều 39 Hiến pháp năm 2013 và Điều 83 Luật Giáo dục năm 2019 về quyền của người học.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 132. KTPL12_B12 — Bài 12: Quyền và nghĩa vụ của công dân trong bảo vệ, chăm sóc sức khoẻ và bảo đảm an sinh xã hội
- MUC_1: `de_muc_sgk` = "1. Quyền và nghĩa vụ của công dân trong bảo vệ, chăm sóc sức khoẻ: quyền của công dân"
- MUC_2: `de_muc_sgk` = "1. Quyền và nghĩa vụ của công dân trong bảo vệ, chăm sóc sức khoẻ: nghĩa vụ của công dân"
- MUC_3: `de_muc_sgk` = "2. Quyền và nghĩa vụ của công dân trong bảo đảm an sinh xã hội"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Em có biết Luật Khám bệnh, chữa bệnh năm 2023 Điều 9, 10, 11 về quyền của người bệnh.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 133. KTPL12_B13 — Bài 13: Quyền và nghĩa vụ của công dân trong bảo vệ di sản văn hoá, môi trường và tài nguyên thiên nhiên
- MUC_1: `de_muc_sgk` = "1. Quyền và nghĩa vụ của công dân trong bảo vệ di sản văn hoá"
- MUC_2: `de_muc_sgk` = "2. Quyền và nghĩa vụ của công dân về bảo vệ môi trường và tài nguyên thiên nhiên: quyền của công dân"
- MUC_3: `de_muc_sgk` = "2. Quyền và nghĩa vụ của công dân về bảo vệ môi trường và tài nguyên thiên nhiên: nghĩa vụ của công dân"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Em có biết Luật Bảo vệ môi trường năm 2020 Điều 4, 6, 60 về nguyên tắc, hành vi nghiêm cấm và trách nhiệm hộ gia đình.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 134. KTPL12_B14 — Bài 14: Một số vấn đề chung về pháp luật quốc tế
- MUC_1: `de_muc_sgk` = "1. Khái niệm và vai trò của pháp luật quốc tế"
- MUC_2: `de_muc_sgk` = "2. Các nguyên tắc cơ bản của pháp luật quốc tế"
- MUC_3: `de_muc_sgk` = "3. Mối quan hệ giữa pháp luật quốc tế và luật quốc gia"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Em có biết khoản 1 Điều 6 Luật Điều ước quốc tế năm 2016 về áp dụng điều ước quốc tế.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 135. KTPL12_B15 — Bài 15: Công pháp quốc tế về dân cư, lãnh thổ và chủ quyền quốc gia
- MUC_1: `de_muc_sgk` = "1. Công pháp quốc tế về dân cư"
- MUC_2: `de_muc_sgk` = "2. Công pháp quốc tế về lãnh thổ và biên giới quốc gia"
- MUC_3: `de_muc_sgk` = "3. Công pháp quốc tế về các vùng biển thuộc chủ quyền và quyền chủ quyền của quốc gia"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Em có biết đi qua không gây hại trong vùng lãnh hải của quốc gia ven biển.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 136. KTPL12_B16 — Bài 16: Nguyên tắc cơ bản của Tổ chức Thương mại thế giới và hợp đồng thương mại quốc tế
- MUC_1: `de_muc_sgk` = "1. Nguyên tắc cơ bản của Tổ chức Thương mại thế giới"
- MUC_2: `de_muc_sgk` = "2. Nguyên tắc cơ bản của hợp đồng thương mại quốc tế"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Kinh tế và Pháp luật 12); hình/bảng cần tìm: Em có biết Hiệp định chung về thuế quan và thương mại G A T T một nghìn chín trăm bốn mươi bảy; Em có biết Luật Thương mại Việt Nam năm hai nghìn lẻ năm về tự do thoả thuận.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### Tin học 10

#### 137. TH10_B01 — Bài 1: Thông tin và xử lí thông tin
- MUC_1: `de_muc_sgk` = "1. Thông tin và dữ liệu"
- MUC_2: `de_muc_sgk` = "2. Đơn vị lưu trữ dữ liệu"
- MUC_3: `de_muc_sgk` = "3. Lưu trữ, xử lí và truyền thông bằng thiết bị số"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình 1.1. Quá trình xử lí thông tin, dữ liệu bằng máy tính.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 138. TH10_B02 — Bài 2: Vai trò của thiết bị thông minh và tin học đối với xã hội
- MUC_1: `de_muc_sgk` = "1. Thiết bị thông minh: a) Thiết bị thông minh là một hệ thống xử lí thông tin"
- MUC_2: `de_muc_sgk` = "1. Thiết bị thông minh: b) Vai trò của thiết bị thông minh đối với xã hội trong cuộc cách mạng công nghiệp lần thứ tư"
- MUC_3: `de_muc_sgk` = "2. Các thành tựu của tin học"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình 2.2. Các thời kì của cách mạng công nghiệp.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 139. TH10_B03 — Bài 3: Một số kiểu dữ liệu và dữ liệu văn bản
- MUC_1: `de_muc_sgk` = "1. Phân loại và biểu diễn thông tin trong máy tính"
- MUC_2: `de_muc_sgk` = "2. Biểu diễn dữ liệu văn bản: a) Bảng mã ASCII"
- MUC_3: `de_muc_sgk` = "2. Biểu diễn dữ liệu văn bản: b) Bảng mã Unicode và tiếng Việt trong Unicode; c) Số hoá văn bản"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình 3.2. Sơ đồ phân loại các kiểu dữ liệu.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 140. TH10_B04 — Bài 4: Hệ nhị phân và dữ liệu số nguyên
- MUC_1: `de_muc_sgk` = "1. Hệ nhị phân và biểu diễn số nguyên: a) Hệ nhị phân; b) Đổi biểu diễn số nguyên dương từ hệ thập phân sang hệ nhị phân"
- MUC_2: `de_muc_sgk` = "1. Hệ nhị phân và biểu diễn số nguyên: c) Biểu diễn số nguyên trong máy tính"
- MUC_3: `de_muc_sgk` = "2. Các phép tính số học trong hệ nhị phân"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình 4.1. Đổi số mười chín sang hệ nhị phân.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 141. TH10_B05 — Bài 5: Dữ liệu lôgic
- MUC_1: `de_muc_sgk` = "1. Các giá trị chân lí và các phép toán lôgic: a) Lôgic mệnh đề"
- MUC_2: `de_muc_sgk` = "1. Các giá trị chân lí và các phép toán lôgic: b) Các phép toán lôgic cơ bản"
- MUC_3: `de_muc_sgk` = "2. Biểu diễn dữ liệu lôgic"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình 5.2. Hình vuông biểu diễn bằng biểu thức lôgic.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 142. TH10_B06 — Bài 6: Dữ liệu âm thanh và hình ảnh
- MUC_1: `de_muc_sgk` = "1. Biểu diễn âm thanh: a) Số hoá âm thanh"
- MUC_2: `de_muc_sgk` = "1. Biểu diễn âm thanh: b) Các định dạng lưu trữ âm thanh"
- MUC_3: `de_muc_sgk` = "2. Biểu diễn hình ảnh"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình 6.3. Xấp xỉ tín hiệu tương tự bằng tín hiệu số.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 143. TH10_B07 — Bài 7: Thực hành sử dụng thiết bị số thông dụng
- MUC_1: `de_muc_sgk` = "1. Trợ thủ số cá nhân"
- MUC_2: `de_muc_sgk` = "2. Thực hành sử dụng thiết bị số cá nhân: Nhiệm vụ 1, Nhiệm vụ 2"
- MUC_3: `de_muc_sgk` = "2. Thực hành sử dụng thiết bị số cá nhân: Nhiệm vụ 3, Nhiệm vụ 4"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình 7.3. Màn hình chính.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).
#### 144. TH10_B08 — Bài 8: Mạng máy tính trong cuộc sống hiện đại
- MUC_1: `de_muc_sgk` = "1. Mạng LAN và Internet: mạng máy tính là gì"
- MUC_2: `de_muc_sgk` = "1. Mạng LAN và Internet"
- MUC_3: `de_muc_sgk` = "1. Mạng LAN và Internet: các thiết bị mạng cơ bản"
- MUC_4: `de_muc_sgk` = "2. Vai trò của Internet: ứng dụng của mạng trong cuộc sống"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình mạng LAN trong trường học; Ví dụ ngôi nhà thông minh kết nối Internet vạn vật.
- Lưu ý: Thẻ chưa khớp mục 3. Điện toán đám mây và 4. Kết nối vạn vật của SGK; số mục gắn theo mục cha gần nhất, cần Đạo diễn quyết bổ sung/sửa nội dung.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 145. TH10_B09 — Bài 9: An toàn trên không gian mạng
- MUC_1: `de_muc_sgk` = "1. Một số nguy cơ trên mạng"
- MUC_2: `de_muc_sgk` = "2. Phần mềm độc hại"
- MUC_3: `de_muc_sgk` = "Thực hành (sách không đánh số mục): bảo vệ dữ liệu cá nhân và tài khoản" [không đánh số đúng SGK]
- MUC_4: `de_muc_sgk` = "Thực hành (sách không đánh số mục): sao lưu dữ liệu và ứng phó sự cố" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ thư điện tử lừa đảo giả mạo; Hình các lớp bảo vệ tài khoản.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 146. TH10_B10 — Bài 10: Thực hành khai thác tài nguyên trên Internet
- MUC_1: `de_muc_sgk` = "Nhiệm vụ 2: Khai thác nguồn học liệu mở — tìm kiếm thông tin trên Internet" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Nhiệm vụ 2: Khai thác nguồn học liệu mở — đánh giá độ tin cậy của thông tin" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Nhiệm vụ 2: Khai thác nguồn học liệu mở — tải tài nguyên về máy" [không đánh số đúng SGK]
- MUC_4: `de_muc_sgk` = "Nhiệm vụ 2: Khai thác nguồn học liệu mở — lưu trữ và chia sẻ tài nguyên trên đám mây" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ tìm kiếm tài liệu học tập bằng từ khoá; Hình thư mục lưu trữ đám mây của lớp.
- Lưu ý: Sách gồm Nhiệm vụ 1 (Google Translate) và Nhiệm vụ 2 (học liệu mở); thẻ hiện có đều thuộc Nhiệm vụ 2, thiếu Nhiệm vụ 1.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 147. TH10_B11 — Bài 11: Ứng xử trên môi trường số. Nghĩa vụ tôn trọng bản quyền
- MUC_1: `de_muc_sgk` = "1. Những vấn đề đạo đức, pháp luật và văn hóa trên môi trường số"
- MUC_2: `de_muc_sgk` = "3. Quyền tác giả và bản quyền: a) Quyền tác giả"
- MUC_3: `de_muc_sgk` = "3. Quyền tác giả và bản quyền: c) Tôn trọng bản quyền trong tin học"
- MUC_4: `de_muc_sgk` = "2. Một số quy định pháp lí đối với người dùng trên mạng; 3. Quyền tác giả và bản quyền: b) Vi phạm bản quyền đối với tác phẩm tin học"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ trích dẫn nguồn trong bài thuyết trình; Hình biểu tượng giấy phép sử dụng.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 148. TH10_B12 — Bài 12: Phần mềm thiết kế đồ họa
- MUC_1: `de_muc_sgk` = "1. Thiết kế đồ họa: đồ họa vector và đồ họa bitmap"
- MUC_2: `de_muc_sgk` = "2. Phần mềm đồ họa: phần mềm Inkscape và giao diện làm việc"
- MUC_3: `de_muc_sgk` = "3. Các đối tượng đồ họa của hình vẽ"
- MUC_4: `de_muc_sgk` = "3. Các đối tượng đồ họa của hình vẽ: màu sắc và xuất bản sản phẩm (sách không có mục riêng)"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình giao diện phần mềm Inkscape; Ví dụ vẽ logo bằng các hình cơ bản.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 149. TH10_B13 — Bài 13: Bổ sung các đối tượng đồ họa
- MUC_1: `de_muc_sgk` = "1. Các đối tượng hình khối"
- MUC_2: `de_muc_sgk` = "2. Thiết lập màu tô, màu vẽ và tô màu cho đối tượng"
- MUC_3: `de_muc_sgk` = "3. Các phép ghép đối tượng đồ họa"
- MUC_4: `de_muc_sgk` = "3. Các phép ghép đối tượng đồ họa: sao chép, nhân bản và thứ tự lớp của đối tượng (sách không có mục riêng)"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình miếng dưa hấu và thứ tự các lớp; Ví dụ vẽ đám mây bằng phép hợp.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 150. TH10_B14 — Bài 14: Làm việc với đối tượng đường và văn bản
- MUC_1: `de_muc_sgk` = "1. Đối tượng dạng đường"
- MUC_2: `de_muc_sgk` = "2. Sử dụng công cụ tinh chỉnh đường"
- MUC_3: `de_muc_sgk` = "3. Đối tượng văn bản"
- MUC_4: `de_muc_sgk` = "3. Đối tượng văn bản: đặt văn bản theo đường (sách không có mục riêng)"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình đường cong với điểm neo và điểm chỉ hướng; Ví dụ vẽ chiếc lá bằng đối tượng đường.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 151. TH10_B15 — Bài 15: Hoàn thiện hình ảnh đồ họa
- MUC_1: `de_muc_sgk` = "Nhiệm vụ 1–7 (sách không đánh số mục): phân tích bố cục và các nhóm đối tượng của sản phẩm" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Nhiệm vụ 1–7 (sách không đánh số mục): vẽ nền và các chi tiết trang trí bằng phép ghép" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Nhiệm vụ 1–7 (sách không đánh số mục): nhóm đối tượng, căn chỉnh và phân bố" [không đánh số đúng SGK]
- MUC_4: `de_muc_sgk` = "Nhiệm vụ 1–7 (sách không đánh số mục): hoàn thiện và xuất hình ảnh" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình tờ rơi hội chợ sách hoàn chỉnh; Ví dụ thiết kế thiệp chúc mừng.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 152. TH10_B16 — Bài 16: Ngôn ngữ lập trình bậc cao và Python
- MUC_1: `de_muc_sgk` = "1. Ngôn ngữ lập trình bậc cao: ngôn ngữ máy và ngôn ngữ lập trình bậc cao"
- MUC_2: `de_muc_sgk` = "1. Ngôn ngữ lập trình bậc cao: chương trình dịch"
- MUC_3: `de_muc_sgk` = "1. Ngôn ngữ lập trình bậc cao: ngôn ngữ lập trình Python"
- MUC_4: `de_muc_sgk` = "2. Môi trường lập trình Python: a) Chế độ gõ lệnh trực tiếp; b) Chế độ soạn thảo"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ gõ lệnh trực tiếp trong môi trường Python; Hình môi trường soạn thảo chương trình.
- Lưu ý: Thẻ thiếu mục 3. Một số lệnh Python đầu tiên của SGK.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 153. TH10_B17 — Bài 17: Biến và lệnh gán
- MUC_1: `de_muc_sgk` = "1. Biến và lệnh gán"
- MUC_2: `de_muc_sgk` = "1. Biến và lệnh gán: quy tắc đặt tên biến; 3. Từ khóa"
- MUC_3: `de_muc_sgk` = "2. Các phép toán trên một số kiểu dữ liệu cơ bản"
- MUC_4: `de_muc_sgk` = "1. Biến và lệnh gán: gán biểu thức và gán đồng thời nhiều biến"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ gán giá trị và tính biểu thức với biến; Ví dụ hoán đổi hai biến bằng gán đồng thời.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 154. TH10_B18 — Bài 18: Các lệnh vào ra đơn giản
- MUC_1: `de_muc_sgk` = "1. Các lệnh vào ra đơn giản: lệnh print() đưa dữ liệu ra màn hình"
- MUC_2: `de_muc_sgk` = "1. Các lệnh vào ra đơn giản: lệnh input() đưa dữ liệu vào từ bàn phím"
- MUC_3: `de_muc_sgk` = "2. Chuyển đổi kiểu dữ liệu cơ bản của Python"
- MUC_4: `de_muc_sgk` = "Thực hành (sách không đánh số mục): chương trình đơn giản nhập, tính và in kết quả" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ in nhiều giá trị bằng lệnh print; Ví dụ nhập dữ liệu và tính toán trong bài.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 155. TH10_B19 — Bài 19: Câu lệnh rẽ nhánh if
- MUC_1: `de_muc_sgk` = "2. Lệnh IF: dạng thiếu"
- MUC_2: `de_muc_sgk` = "2. Lệnh IF: dạng đủ"
- MUC_3: `de_muc_sgk` = "Tổng hợp câu lệnh if-elif-else nhiều nhánh (Bài 19 sách không có mục riêng)" [không đánh số đúng SGK]
- MUC_4: `de_muc_sgk` = "2. Lệnh IF: khối lệnh và thụt lề trong câu lệnh rẽ nhánh"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Sơ đồ khối câu lệnh rẽ nhánh trong bài; Ví dụ xếp loại học lực trong bài.
- Lưu ý: Thẻ thiếu mục 1. Biểu thức lôgic của SGK; if-elif-else không phải mục riêng Bài 19.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 156. TH10_B20 — Bài 20: Câu lệnh lặp for
- MUC_1: `de_muc_sgk` = "1. Lệnh For: cấu trúc câu lệnh lặp for"
- MUC_2: `de_muc_sgk` = "2. Lệnh Range"
- MUC_3: `de_muc_sgk` = "1. Lệnh For: dùng biến chạy trong khối lệnh lặp"
- MUC_4: `de_muc_sgk` = "1. Lệnh For: lặp lồng nhau và lưu ý thụt lề"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Sơ đồ khối vòng lặp for trong bài; Ví dụ tính tổng bằng vòng lặp for.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 157. TH10_B21 — Bài 21: Câu lệnh lặp while
- MUC_1: `de_muc_sgk` = "1. Lệnh While: cấu trúc câu lệnh lặp while"
- MUC_2: `de_muc_sgk` = "1. Lệnh While: cập nhật biến điều kiện tránh lặp vô hạn"
- MUC_3: `de_muc_sgk` = "1. Lệnh While: ứng dụng nhập dữ liệu đến khi hợp lệ"
- MUC_4: `de_muc_sgk` = "1. Lệnh While: lệnh break, continue và chọn for hay while"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Sơ đồ khối vòng lặp while trong bài; Ví dụ cộng dồn đến khi vượt giới hạn.
- Lưu ý: Thẻ thiếu mục 2. Cấu trúc lập trình của SGK.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 158. TH10_B22 — Bài 22: Kiểu dữ liệu danh sách
- MUC_1: `de_muc_sgk` = "1. Kiểu dữ liệu danh sách: khởi tạo danh sách"
- MUC_2: `de_muc_sgk` = "1. Kiểu dữ liệu danh sách: truy cập phần tử và độ dài danh sách"
- MUC_3: `de_muc_sgk` = "1. Kiểu dữ liệu danh sách; 2. Duyệt các phần tử của danh sách"
- MUC_4: `de_muc_sgk` = "3. Thêm phần tử vào danh sách; xoá phần tử của danh sách"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình minh hoạ danh sách và chỉ mục trong bài; Ví dụ nhập và xử lí danh sách điểm.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 159. TH10_B23 — Bài 23: Một số lệnh làm việc với dữ liệu danh sách
- MUC_1: `de_muc_sgk` = "2. Một số lệnh làm việc với danh sách: thêm phần tử bằng append và insert"
- MUC_2: `de_muc_sgk` = "2. Một số lệnh làm việc với danh sách: xoá phần tử bằng remove và pop"
- MUC_3: `de_muc_sgk` = "2. Một số lệnh làm việc với danh sách: sắp xếp bằng sort và reverse"
- MUC_4: `de_muc_sgk` = "2. Một số lệnh làm việc với danh sách: lưu ý khi dùng các lệnh với danh sách"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ thêm và xoá phần tử trong danh sách điểm; Ví dụ sắp xếp danh sách điểm.
- Lưu ý: Thẻ thiếu mục 1. Duyệt danh sách với toán tử in của SGK.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 160. TH10_B24 — Bài 24: Xâu kí tự
- MUC_1: `de_muc_sgk` = "1. Xâu là một dãy các kí tự: khái niệm xâu kí tự"
- MUC_2: `de_muc_sgk` = "1. Xâu là một dãy các kí tự: chỉ số và độ dài của xâu"
- MUC_3: `de_muc_sgk` = "1. Xâu là một dãy các kí tự; 2. Lệnh duyệt kí tự của xâu: cắt xâu con, nối xâu và lặp xâu"
- MUC_4: `de_muc_sgk` = "1. Xâu là một dãy các kí tự: xâu không sửa trực tiếp được từng kí tự"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình minh hoạ chỉ số của các kí tự trong xâu; Ví dụ cắt xâu con và nối xâu.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 161. TH10_B25 — Bài 25: Một số lệnh làm việc với xâu kí tự
- MUC_1: `de_muc_sgk` = "2. Một số lệnh thường dùng với xâu kí tự: chuyển đổi chữ hoa, chữ thường bằng upper và lower"
- MUC_2: `de_muc_sgk` = "1. Xâu con và lệnh tìm vị trí xâu con: tìm và đếm xâu con bằng find và count"
- MUC_3: `de_muc_sgk` = "2. Một số lệnh thường dùng với xâu kí tự: tách và nối xâu bằng split và join"
- MUC_4: `de_muc_sgk` = "2. Một số lệnh thường dùng với xâu kí tự: thay thế và cắt khoảng trắng bằng replace và strip"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ tách một câu thành các từ; Ví dụ chuẩn hoá dữ liệu nhập vào.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 162. TH10_B26 — Bài 26: Hàm trong Python
- MUC_1: `de_muc_sgk` = "Tổng hợp khái niệm và lợi ích của hàm (sách không có mục riêng)" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "2. Thiết lập các hàm tự định nghĩa: khai báo hàm bằng từ khoá def"
- MUC_3: `de_muc_sgk` = "2. Thiết lập các hàm tự định nghĩa: gọi hàm"
- MUC_4: `de_muc_sgk` = "2. Thiết lập các hàm tự định nghĩa: lệnh return và giá trị trả về"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ hàm tính diện tích hình chữ nhật; Ví dụ hàm in thông báo không trả về giá trị.
- Lưu ý: Thẻ thiếu mục 1. Một số hàm thiết kế sẵn của Python của SGK.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 163. TH10_B27 — Bài 27: Tham số của hàm
- MUC_1: `de_muc_sgk` = "1. Tham số và đối số của hàm"
- MUC_2: `de_muc_sgk` = "1. Tham số và đối số của hàm: truyền đối số theo vị trí"
- MUC_3: `de_muc_sgk` = "1. Tham số và đối số của hàm: truyền đối số theo tên tham số"
- MUC_4: `de_muc_sgk` = "1. Tham số và đối số của hàm: giá trị mặc định của tham số"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ hàm chào có tham số tên và lời chào mặc định; Ví dụ truyền đối số theo tên.
- Lưu ý: Thẻ thiếu mục 2. Cách sử dụng chương trình con của SGK.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 164. TH10_B28 — Bài 28: Phạm vi của biến
- MUC_1: `de_muc_sgk` = "2. Phạm vi của biến khai báo ngoài hàm: biến toàn cục"
- MUC_2: `de_muc_sgk` = "1. Phạm vi của biến khai báo trong hàm: biến cục bộ"
- MUC_3: `de_muc_sgk` = "2. Phạm vi của biến khai báo ngoài hàm: biến cùng tên và từ khoá global"
- MUC_4: `de_muc_sgk` = "Tổng hợp 1. Phạm vi của biến khai báo trong hàm; 2. Phạm vi của biến khai báo ngoài hàm: lưu ý khi dùng biến trong hàm" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Sơ đồ phạm vi biến trong bài; Ví dụ chương trình có biến cùng tên.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 165. TH10_B29 — Bài 29: Nhận biết lỗi chương trình
- MUC_1: `de_muc_sgk` = "1. Nhận biết lỗi chương trình: lỗi cú pháp"
- MUC_2: `de_muc_sgk` = "1. Nhận biết lỗi chương trình: lỗi ngoại lệ"
- MUC_3: `de_muc_sgk` = "1. Nhận biết lỗi chương trình: lỗi lôgic"
- MUC_4: `de_muc_sgk` = "1. Nhận biết lỗi chương trình; 2. Một số lỗi ngoại lệ thường gặp: đọc thông báo lỗi"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ chương trình báo lỗi cú pháp; Ví dụ chương trình chạy ra kết quả sai.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 166. TH10_B30 — Bài 30: Kiểm thử và gỡ lỗi chương trình
- MUC_1: `de_muc_sgk` = "1. Một vài phương pháp kiểm thử chương trình"
- MUC_2: `de_muc_sgk` = "1. Một vài phương pháp kiểm thử chương trình: b) Kiểm thử chương trình với các bộ dữ liệu test"
- MUC_3: `de_muc_sgk` = "1. Một vài phương pháp kiểm thử chương trình: a) Quan sát mã lỗi Runtime và bắt lỗi ngoại lệ"
- MUC_4: `de_muc_sgk` = "Tổng hợp kiểm thử lại sau khi sửa (sách không có mục riêng)" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Bảng bộ dữ liệu kiểm thử trong bài; Ví dụ gỡ lỗi bằng lệnh in trung gian.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 167. TH10_B31 — Bài 31: Thực hành viết chương trình đơn giản
- MUC_1: `de_muc_sgk` = "Nhiệm vụ 1–2 (sách không đánh số mục): phân tích bài toán" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Nhiệm vụ 1–2 (sách không đánh số mục): thiết kế thuật toán và hàm" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Nhiệm vụ 1–2 (sách không đánh số mục): viết chương trình" [không đánh số đúng SGK]
- MUC_4: `de_muc_sgk` = "Nhiệm vụ 1–2 (sách không đánh số mục): kiểm thử và hoàn thiện" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Ví dụ chương trình mẫu trong bài; Các nhiệm vụ thực hành trong bài.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 168. TH10_B32 — Bài 32: Ôn tập lập trình Python
- MUC_1: `de_muc_sgk` = "Ôn tập (sách không đánh số mục): biến, kiểu dữ liệu, nhập và xuất" [không đánh số đúng SGK]
- MUC_2: `de_muc_sgk` = "Ôn tập (sách không đánh số mục): câu lệnh rẽ nhánh và câu lệnh lặp" [không đánh số đúng SGK]
- MUC_3: `de_muc_sgk` = "Ôn tập (sách không đánh số mục): xâu, danh sách và hàm" [không đánh số đúng SGK]
- MUC_4: `de_muc_sgk` = "Ôn tập (sách không đánh số mục): lỗi, kiểm thử và gỡ lỗi" [không đánh số đúng SGK]
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Sơ đồ hệ thống kiến thức ôn tập; Bài tập tổng hợp cuối bài ôn tập.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 169. TH10_B33 — Bài 33: Nghề thiết kế đồ hoạ máy tính
- MUC_1: `de_muc_sgk` = "1. Khái niệm về thiết kế đồ họa: công việc của nghề thiết kế đồ hoạ máy tính"
- MUC_2: `de_muc_sgk` = "1. Khái niệm về thiết kế đồ họa: sản phẩm và công cụ của nghề"
- MUC_3: `de_muc_sgk` = "2. Kiến thức, kĩ năng cần có của người thiết kế đồ họa"
- MUC_4: `de_muc_sgk` = "3. Học tập và việc làm trong ngành thiết kế đồ họa"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Hình ảnh sản phẩm đồ hoạ trong bài; Hình ảnh người thiết kế làm việc.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).
#### 170. TH10_B34 — Bài 34: Nghề phát triển phần mềm
- MUC_1: `de_muc_sgk` = "1. Phát triển phần mềm là gì?: công việc phát triển phần mềm"
- MUC_2: `de_muc_sgk` = "1. Phát triển phần mềm là gì?: các vị trí trong nhóm phát triển phần mềm"
- MUC_3: `de_muc_sgk` = "2. Kiến thức, kĩ năng của người phát triển phần mềm"
- MUC_4: `de_muc_sgk` = "2. Kiến thức, kĩ năng của người phát triển phần mềm: định hướng học tập và rèn luyện"
- Ảnh: chưa gắn `anh_sgk` (kho hình chưa có Tin học 10); hình/bảng cần tìm: Sơ đồ quy trình phát triển phần mềm; Hình ảnh nhóm phát triển phần mềm làm việc.
- Lưu ý: Manifest _audio trong app thiếu 4 khoá mục 3–4 (lệch có sẵn từ đợt rà soát trước, giữ nguyên chờ Đạo diễn).
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 45 khoá, lệch sẵn).
