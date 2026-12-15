# Báo cáo rà soát hoàn thiện 166 bài "Hỏi gia sư" — Mưa (15/12/2026)

Giao việc: Đạo diễn 11:35 ngày 15/12/2026 (Thầy lệnh rà lại hoàn thiện 849 bài; phần Mưa 166 bài CNNN 10–12 + Sinh học 10–12 trừ SH11_B01 mẫu của Gió).

## Cách làm + luật giữ hash
- Rà từng bài trong 166 bài: (1) thẻ mổ xẻ Hình/Bảng/sơ đồ — soi ẢNH THẬT trong SGK_LIB (contact sheet từng bài), gán tham chiếu ảnh đúng số hiệu, không gán theo tên file/nhãn manifest vì nhãn sai/thiếu nhiều; kho không có/không xác nhận được thì để trống + ghi lí do, không bịa, không lấy ảnh khác thay. (2) thẻ giảng — kiểm đề mục SGK trong tieu_de_muc/nhan_the.
- KHÔNG đổi bất kỳ trường chữ được đọc nào (ten_bai, tom_tat_sgk, nhan_the, cau_hoi_kich_hoat, tieu_de_muc, so_hieu_hinh, loi_giai_thich_thai_son, nhan_dinh, giai_thich_chuan) — script kiểm tập hợp trường đọc trước/sau giống hệt 166/166, khoá hash giọng Thái Sơn không đổi.
- Chỉ THÊM trường hiển thị: `mo_xe_so_do[].anh_sgk` (đường ảnh SGK_LIB, vd sgk-lib/cnnn/12/bai-5/hinh-5.1.png), `mo_xe_so_do[].tham_chieu_anh_ghi_chu`, `giai_thich_tung_muc_sgk[].de_muc_sgk` và `the_goi_y_dong[nhom 1].de_muc_sgk`. App/Đạo diễn gộp: hiển thị anh_sgk trên thẻ mổ xẻ, hiển thị de_muc_sgk làm tên thẻ giảng.

## Tổng kết
- Thẻ mổ xẻ gán được ảnh SGK_LIB đúng hình thật: **546/628**; còn **82 thẻ** kho thiếu/không xác nhận được (liệt kê từng thẻ ở mục dưới).
- Mục giảng đã có đề mục SGK rõ trong tieu_de_muc: **782/908**; trường hiển thị de_muc_sgk đã bổ sung cho **810/908** mục (suy chắc từ tieu_de_muc/nhan_the hiện có, không bịa số mục; mục còn lại chủ yếu Mở đầu/Luyện tập–Vận dụng/mục gộp không suy chắc đề mục gốc nên để trống chờ Đạo diễn quyết nếu cần).
- 12 bài SGK_LIB không có thư mục ảnh: SH10_B06, SH10_B09, SH10_B11, SH10_B15, SH10_B18, SH10_B23, SH10_B26, SH11_B23, SH11_B29, SH12_B17, SH12_B27, SH12_B32.
- Ca kiểm chứng đầu tiên của Thầy — CNNN12_B05 gán đủ 4/4: Hình 5.1 → sgk-lib/cnnn/12/bai-5/hinh-5.1.png; Bảng 5.1 đầy đủ → hinh-5.2.png (tên file mang số 5.2 nhưng ảnh thật là Bảng 5.1); Bảng 5.1 bản câm → hinh-5.1-2.png; Hình 5.2 → hinh-5.2-2.jpg (bản đánh số 1–4 là hinh-5.2.jpg).
- 3 thẻ SH12 gán theo suy luận vị trí hình đầu bài, nhờ Đạo diễn liếc lại: SH12_B18 Bảng 18.2 → hinh-x01.png; SH12_B20 Hình 20.1 → hinh-x05.jpg; SH12_B21 Hình 21.1 → hinh-x03.png (chi tiết trong ghi chú từng thẻ).

## Danh sách 166 bài (đủ, không bỏ sót)

| Mã bài | Tên bài | Ảnh mổ xẻ gán/tổng | Đề mục đạt/tổng | de_muc_sgk bổ sung | Thẻ còn thiếu ảnh |
|---|---|---|---|---|---|
| CNNN10_B01 | Bài 1: Giới thiệu về trồng trọt | 12/12 | 4/4 | 4 | — |
| CNNN10_B02 | Bài 2: Cây trồng và các yếu tố chính trong trồng trọt | 3/3 | 2/2 | 2 | — |
| CNNN10_B03 | Bài 3: Giới thiệu về đất trồng | 3/3 | 4/4 | 4 | — |
| CNNN10_B04 | Bài 4: Sử dụng, cải tạo và bảo vệ đất trồng | 3/3 | 5/5 | 5 | — |
| CNNN10_B05 | Bài 5: Giá thể trồng cây | 12/12 | 7/7 | 7 | — |
| CNNN10_B06 | Bài 6: Thực hành: Xác định độ chua và độ mặn của đất | 10/10 | 6/6 | 6 | — |
| CNNN10_B07 | Bài 7: Giới thiệu về phân bón | 1/1 | 4/4 | 4 | — |
| CNNN10_B08 | Bài 8: Sử dụng và bảo quản phân bón | 5/5 | 3/3 | 3 | — |
| CNNN10_B09 | Bài 9: Ứng dụng công nghệ vi sinh trong sản xuất phân bón | 3/3 | 4/4 | 4 | — |
| CNNN10_B10 | Bài 10: Thực hành: Nhận biết một số loại phân bón hoá học | 5/5 | 6/6 | 6 | — |
| CNNN10_B11 | Bài 11: Khái niệm và vai trò của giống cây trồng | 4/4 | 6/6 | 6 | — |
| CNNN10_B12 | Bài 12: Một số phương pháp chọn tạo giống cây trồng | 10/10 | 6/6 | 6 | — |
| CNNN10_B13 | Bài 13: Nhân giống cây trồng | 5/6 | 6/6 | 6 | Hình 13.6: Các bước nhân giống chuối bằng nuôi cấy mô tế bào (mục II) |
| CNNN10_B14 | Bài 14: Thực hành: Nhân giống cây ăn quả bằng phương pháp ghép | 7/7 | 6/6 | 6 | — |
| CNNN10_B15 | Bài 15: Sâu, bệnh hại cây trồng và ý nghĩa của việc phòng trừ | 4/4 | 6/6 | 6 | — |
| CNNN10_B16 | Bài 16: Một số sâu hại cây trồng thường gặp và biện pháp phòng trừ | 0/4 | 6/6 | 6 | Hình 16.1 & Hình 16.2: Sâu tơ hại rau (mục I.1); Hình 16.3 & Hình 16.4: Rầy nâu hại lúa (mục I.2); Hình 16.5 & Hình 16.6: Sâu keo mùa thu (mục I.3); Hình 16.7 & Hình 16.8: Ruồi đục quả (mục I.4) |
| CNNN10_B17 | Bài 17: Một số bệnh hại cây trồng thường gặp và biện pháp phòng trừ | 4/4 | 6/6 | 6 | — |
| CNNN10_B18 | Bài 18: Ứng dụng công nghệ vi sinh trong phòng trừ sâu, bệnh hại cây trồng | 6/6 | 6/6 | 6 | — |
| CNNN10_B19 | Bài 19: Quy trình trồng trọt và cơ giới hóa trong trồng trọt | 6/6 | 6/6 | 6 | — |
| CNNN10_B20 | Bài 20: Công nghệ cao trong thu hoạch và bảo quản sản phẩm trồng trọt | 8/8 | 6/6 | 6 | — |
| CNNN10_B21 | Bài 21: Chế biến sản phẩm trồng trọt | 8/8 | 6/6 | 6 | — |
| CNNN10_B22 | Bài 22: Dự án trồng hoa trong chậu | 3/3 | 6/6 | 6 | — |
| CNNN10_B23 | Bài 23: Giới thiệu về trồng trọt công nghệ cao | 2/2 | 6/6 | 6 | — |
| CNNN10_B24 | Bài 24: Một số công nghệ cao trong trồng trọt | 6/6 | 6/6 | 6 | — |
| CNNN10_B25 | Bài 25: Công nghệ trồng cây không dùng đất | 7/7 | 6/6 | 6 | — |
| CNNN10_B26 | Bài 26: Sự cần thiết phải bảo vệ môi trường trong trồng trọt | 2/2 | 6/6 | 6 | — |
| CNNN10_B27 | Bài 27: Ứng dụng công nghệ vi sinh trong bảo vệ môi trường và xử lí chất thải trồng trọt | 2/2 | 6/6 | 6 | — |
| CNNN10_B28 | Bài 28: Thực hành: Sử dụng rơm, rạ để trồng nấm rơm | 5/5 | 6/6 | 6 | — |
| CNNN11_B01 | Bài 1: Vai trò và triển vọng của chăn nuôi | 5/5 | 5/6 | 5 | — |
| CNNN11_B02 | Bài 2: Vật nuôi và phương thức chăn nuôi | 7/7 | 4/6 | 4 | — |
| CNNN11_B03 | Bài 3: Khái niệm, vai trò của giống trong chăn nuôi | 4/4 | 4/6 | 4 | — |
| CNNN11_B04 | Bài 4: Chọn giống vật nuôi | 4/4 | 4/6 | 4 | — |
| CNNN11_B05 | Bài 5: Nhân giống vật nuôi | 4/4 | 5/6 | 5 | — |
| CNNN11_B06 | Bài 6: Ứng dụng công nghệ sinh học trong chọn và nhân giống vật nuôi | 3/4 | 5/6 | 5 | Hình 6.3: Các bước thụ tinh trong ống nghiệm ở bò |
| CNNN11_B07 | Bài 7: Thức ăn và nhu cầu dinh dưỡng của vật nuôi | 4/4 | 5/6 | 5 | — |
| CNNN11_B08 | Bài 8: Sản xuất và chế biến thức ăn chăn nuôi | 4/4 | 5/6 | 5 | — |
| CNNN11_B09 | Bài 9: Bảo quản thức ăn chăn nuôi | 4/4 | 5/6 | 5 | — |
| CNNN11_B10 | Bài 10: Thực hành: Chế biến, bảo quản thức ăn cho vật nuôi | 4/4 | 5/6 | 5 | — |
| CNNN11_B11 | Bài 11: Vai trò của phòng, trị bệnh trong chăn nuôi | 4/4 | 5/6 | 5 | — |
| CNNN11_B12 | Bài 12: Một số bệnh phổ biến ở lợn và biện pháp phòng, trị bệnh | 3/4 | 6/6 | 6 | Bảng: So sánh biện pháp phòng, trị ba bệnh phổ biến ở lợn (Luyện tập 2, tr.66) |
| CNNN11_B13 | Bài 13: Một số bệnh phổ biến ở gia cầm và biện pháp phòng, trị bệnh | 4/4 | 6/6 | 6 | — |
| CNNN11_B14 | Bài 14: Một số bệnh phổ biến ở trâu, bò và biện pháp phòng, trị bệnh | 3/4 | 6/6 | 6 | Bảng: So sánh biện pháp phòng, trị bệnh lở mồm, long móng và bệnh tụ huyết trùng |
| CNNN11_B15 | Bài 15: Ứng dụng công nghệ sinh học trong phòng, trị bệnh cho vật nuôi | 4/4 | 6/6 | 4 | — |
| CNNN11_B16 | Bài 16: Chuồng nuôi và biện pháp vệ sinh trong chăn nuôi | 4/4 | 6/6 | 6 | — |
| CNNN11_B17 | Bài 17: Nuôi dưỡng và chăm sóc vật nuôi | 4/4 | 6/6 | 4 | — |
| CNNN11_B18 | Bài 18: Chăn nuôi theo tiêu chuẩn VietGAP | 4/4 | 6/6 | 2 | — |
| CNNN11_B19 | Bài 19: Chăn nuôi công nghệ cao | 4/4 | 6/6 | 6 | — |
| CNNN11_B20 | Bài 20: Bảo quản và chế biến sản phẩm chăn nuôi | 4/4 | 6/6 | 3 | — |
| CNNN11_B21 | Bài 21: Sự cần thiết bảo vệ môi trường trong chăn nuôi | 4/4 | 6/6 | 6 | — |
| CNNN11_B22 | Bài 22: Xử lí chất thải chăn nuôi | 4/4 | 6/6 | 5 | — |
| CNNN12_B01 | Bài 1: Vai trò và triển vọng của lâm nghiệp | 4/4 | 4/6 | 4 | — |
| CNNN12_B02 | Bài 2: Các hoạt động lâm nghiệp cơ bản và nguyên nhân chủ yếu làm suy thoái tài nguyên rừng | 4/4 | 3/6 | 3 | — |
| CNNN12_B03 | Bài 3: Vai trò, nhiệm vụ của trồng rừng và chăm sóc rừng | 3/4 | 3/6 | 3 | Hình 3.2 ảnh d: Lâm sản ngoài gỗ |
| CNNN12_B04 | Bài 4: Quy luật sinh trưởng và phát triển của cây rừng | 3/4 | 3/6 | 3 | Hình 4.2 ảnh a: Giai đoạn già cỗi |
| CNNN12_B05 | Bài 5: Kĩ thuật trồng và chăm sóc rừng | 4/4 | 3/6 | 3 | — |
| CNNN12_B06 | Bài 6: Ý nghĩa, nhiệm vụ, thực trạng của việc bảo vệ và khai thác rừng | 2/4 | 3/6 | 3 | Hình 6.2 nhóm Tổng diện tích: Diện tích rừng trồng tăng liên tục; Hình 6.2 nhóm theo mục đích: Sản xuất, Phòng hộ và Đặc dụng |
| CNNN12_B07 | Bài 7: Biện pháp bảo vệ và khai thác tài nguyên rừng | 3/4 | 2/6 | 2 | Hình 7.3 nhóm khai thác trắng và khai thác chọn |
| CNNN12_B08 | Bài 8: Vai trò và triển vọng của thuỷ sản | 3/4 | 3/6 | 3 | Hình 8.2 nhóm ảnh b và ảnh d |
| CNNN12_B09 | Bài 9: Các nhóm thuỷ sản và một số phương thức nuôi phổ biến | 4/4 | 3/6 | 3 | — |
| CNNN12_B10 | Bài 10: Giới thiệu về môi trường nuôi thuỷ sản | 4/4 | 4/6 | 4 | — |
| CNNN12_B11 | Bài 11: Quản lí môi trường nuôi thuỷ sản | 4/4 | 3/6 | 3 | — |
| CNNN12_B12 | Bài 12: Biện pháp xử lí môi trường nuôi thuỷ sản | 4/4 | 2/6 | 2 | — |
| CNNN12_B13 | Bài 13: Vai trò của giống thuỷ sản | 4/4 | 2/6 | 2 | — |
| CNNN12_B14 | Bài 14: Sinh sản của cá và tôm | 3/4 | 3/6 | 3 | Hình 14.4 và Hình 14.5: Hoạt động giao vĩ của tôm và tôm càng xanh ôm trứng |
| CNNN12_B15 | Bài 15: Ứng dụng công nghệ sinh học trong chọn và nhân giống thuỷ sản | 3/4 | 4/6 | 4 | Hình 15.6 và Hình 15.7: Bảo quản ngắn hạn và bảo quản dài hạn tinh trùng |
| CNNN12_B16 | Bài 16: Thức ăn thuỷ sản | 3/4 | 2/6 | 2 | Bảng 16.1 và Bảng 16.2: Tỉ lệ thành phần dinh dưỡng và vai trò của các nhóm thức ăn thuỷ sản |
| CNNN12_B17 | Bài 17: Phương pháp bảo quản và chế biến thức ăn thuỷ sản | 4/4 | 2/6 | 2 | — |
| CNNN12_B18 | Bài 18: Ứng dụng công nghệ sinh học trong bảo quản, chế biến thức ăn thuỷ sản | 4/4 | 3/6 | 3 | — |
| CNNN12_B19 | Bài 19: Công nghệ nuôi một số loài thuỷ sản phổ biến ở Việt Nam | 4/4 | 6/6 | 6 | — |
| CNNN12_B20 | Bài 20: Nuôi thuỷ sản theo tiêu chuẩn VietGAP | 4/4 | 6/6 | 6 | — |
| CNNN12_B21 | Bài 21: Một số ứng dụng công nghệ cao trong nuôi thuỷ sản | 4/4 | 6/6 | 6 | — |
| CNNN12_B22 | Bài 22: Bảo quản và chế biến sản phẩm thuỷ sản | 4/4 | 6/6 | 6 | — |
| CNNN12_B23 | Bài 23: Vai trò của phòng, trị bệnh thuỷ sản | 4/4 | 6/6 | 6 | — |
| CNNN12_B24 | Bài 24: Một số bệnh thuỷ sản phổ biến và biện pháp phòng, trị | 4/4 | 2/6 | 2 | — |
| CNNN12_B25 | Bài 25: Ứng dụng công nghệ sinh học trong phòng, trị bệnh thuỷ sản | 4/4 | 2/6 | 2 | — |
| CNNN12_B26 | Bài 26: Bảo vệ nguồn lợi thuỷ sản | 4/4 | 2/6 | 2 | — |
| CNNN12_B27 | Bài 27: Khai thác nguồn lợi thuỷ sản | 4/4 | 2/6 | 2 | — |
| SH10_B01 | Bài 1: Giới thiệu khái quát môn Sinh học | 3/4 | 6/6 | 6 | Sơ đồ phân chia lĩnh vực nghiên cứu sinh học theo cấp độ tổ chức của thế giới sống (trang sáu) |
| SH10_B02 | Bài 2: Phương pháp nghiên cứu và học tập môn Sinh học | 3/4 | 6/6 | 6 | So sánh kính hiển vi quang học và kính hiển vi điện tử (trang mười bốn và mười lăm) |
| SH10_B03 | Bài 3: Các cấp độ tổ chức của thế giới sống | 4/4 | 6/6 | 6 | — |
| SH10_B04 | Bài 4: Các nguyên tố hoá học và nước | 4/4 | 6/6 | 6 | — |
| SH10_B05 | Bài 5: Các phân tử sinh học | 4/4 | 6/6 | 6 | — |
| SH10_B06 | Bài 6: Thực hành: Nhận biết một số phân tử sinh học | 0/4 | 6/6 | 6 | Hình minh hoạ đầy đủ: Sự đổi màu trong ống nghiệm khi nhận biết glu-cô-zơ bằng phép thử bê-nê-đích; Hình minh hoạ bản đánh số một đến bốn: Điền màu xanh, xanh lục, vàng cam và kết tủa đỏ gạch; Hình minh hoạ đầy đủ: Nhận biết prô-tê-in bằng phép thử bi-u-rét, dung dịch chuyển xanh tím; Hình minh hoạ bản đánh số một đến ba: Điền mẫu prô-tê-in, thuốc thử bi-u-rét và màu xanh tím |
| SH10_B07 | Bài 7: Tế bào nhân sơ | 4/4 | 6/6 | 6 | — |
| SH10_B08 | Bài 8: Tế bào nhân thực | 4/4 | 6/6 | 6 | — |
| SH10_B09 | Bài 9: Thực hành: Quan sát tế bào | 0/4 | 6/6 | 6 | Sơ đồ các bước làm tiêu bản vi khuẩn nước dưa muối: Cố định, nhuộm xanh, rửa, quan sát; Sơ đồ các bước làm tiêu bản biểu bì vảy hành: Tách mỏng, nhuộm, đậy la-men nghiêng; Hình kết quả quan sát vi khuẩn nước dưa muối: Chấm, que nhỏ bắt màu xanh, không rõ vùng nhân; Hình kết quả tế bào biểu bì vảy hành: Đa giác xếp sít, rõ thành tế bào và nhân lệch |
| SH10_B10 | Bài 10: Trao đổi chất qua màng tế bào | 4/4 | 6/6 | 6 | — |
| SH10_B11 | Bài 11: Thực hành: Thí nghiệm co và phản co nguyên sinh | 0/4 | 6/6 | 6 | Sơ đồ tế bào biểu bì bình thường: Chất nguyên sinh áp sát thành, không bào tím lớn; Sơ đồ tế bào co nguyên sinh: Ưu trương, nguyên sinh tím co tròn tách thành; Sơ đồ tế bào phản co nguyên sinh: Nhược trương, nguyên sinh dãn áp sát thành; Sơ đồ khí khổng đóng mở: Tế bào hạt đậu mất nước đóng, trương nước mở |
| SH10_B12 | Bài 12: Truyền tin tế bào | 4/4 | 6/6 | 6 | — |
| SH10_B13 | Bài 13: Khái quát về chuyển hoá vật chất và năng lượng | 4/4 | 6/6 | 6 | — |
| SH10_B14 | Bài 14: Phân giải và tổng hợp các chất trong tế bào | 4/4 | 6/6 | 6 | — |
| SH10_B15 | Bài 15: Thực hành: Thí nghiệm phân tích ảnh hưởng của một số yếu tố đến hoạt tính của enzyme và kiểm tra hoạt tính của enzyme amylase | 0/4 | 6/6 | 6 | Sơ đồ bố trí bốn ống thí nghiệm một: Nước cất, nước vôi, nước sôi, nước đá; Bảng kết quả thí nghiệm một: Thời gian an-bu-min đục chuyển sang trong; Đĩa pê-tri tinh bột bốn vị trí: Đường kính vết lõm sau mười lăm phút; Sơ đồ a-mi-la-zơ nước bọt: Tinh bột cơm, cháo thành man-tô-zơ ngọt |
| SH10_B16 | Bài 16: Chu kì tế bào và nguyên phân | 4/4 | 6/6 | 6 | — |
| SH10_B17 | Bài 17: Giảm phân | 4/4 | 6/6 | 6 | — |
| SH10_B18 | Bài 18: Thực hành: Làm và quan sát tiêu bản quá trình nguyên phân và giảm phân | 0/4 | 6/6 | 6 | Sơ đồ tiêu bản rễ hành nguyên phân: Đầu rễ, nhuộm màu, các kì phân bào; Sơ đồ các kì nguyên phân quan sát được: Trung gian, đầu, giữa, sau, cuối; Sơ đồ tiêu bản ống sinh tinh giảm phân: Châu chấu đực, nhuộm màu, nhiều kì; Sơ đồ các kì giảm phân quan sát được: Hai lần phân bào, hai hàng, một hàng |
| SH10_B19 | Bài 19: Công nghệ tế bào | 3/4 | 6/6 | 6 | Sơ đồ lai tế bào sinh dưỡng ở thực vật: Tế bào trần, dung hợp, cây lai khác loài |
| SH10_B20 | Bài 20: Sự đa dạng và phương pháp nghiên cứu vi sinh vật | 4/4 | 6/6 | 6 | — |
| SH10_B21 | Bài 21: Trao đổi chất, sinh trưởng và sinh sản ở vi sinh vật | 4/4 | 6/6 | 6 | — |
| SH10_B22 | Bài 22: Vai trò và ứng dụng của vi sinh vật | 3/4 | 6/6 | 6 | Hình 22.3 Bể xử lí sinh học: Hiếu khí, thiếu khí, kị khí, mê-tan |
| SH10_B23 | Bài 23: Thực hành: Một số phương pháp nghiên cứu vi sinh vật thông dụng, tìm hiểu về các sản phẩm công nghệ vi sinh vật và làm một số sản phẩm lên men từ vi sinh vật | 0/4 | 6/6 | 6 | Sơ đồ quan sát vi khuẩn sữa chua: Pha loãng, nhỏ giọt, đậy la-men, soi kính; Sơ đồ làm sữa chua: Pha sữa ấm, men cái, đóng lọ, ủ bốn mươi độ; Sơ đồ làm dưa chua: Phơi héo, cắt khúc, nước muối, nén ngập hai ngày; Sơ đồ tập san công nghệ vi sinh vật: Thu thập, phân loại, trình bày sản phẩm |
| SH10_B24 | Bài 24: Khái quát về virus | 4/4 | 6/6 | 6 | — |
| SH10_B25 | Bài 25: Một số bệnh do virus và các thành tựu nghiên cứu ứng dụng virus | 4/4 | 6/6 | 6 | — |
| SH10_B26 | Bài 26: Thực hành: Điều tra một số bệnh do virus và tuyên truyền phòng chống bệnh | 0/4 | 6/6 | 6 | Sơ đồ quy trình điều tra bệnh virus ở người: Thu thập, ghi chép, báo cáo, tờ rơi; Bảng báo cáo điều tra: Bệnh, virus, vật trung gian, triệu chứng, phòng chống; Sơ đồ điều tra bệnh cây trồng: Mẫu vật khoai tây, cà chua, cam, chanh; Tờ rơi tuyên truyền phòng bệnh virus: Thông điệp đúng, ngắn, dễ nhớ |
| SH11_B02 | Bài 2: Trao đổi nước và khoáng ở thực vật | 4/4 | 6/6 | 6 | — |
| SH11_B03 | Bài 3: Thực hành: Trao đổi nước và khoáng ở thực vật | 4/4 | 6/6 | 6 | — |
| SH11_B04 | Bài 4: Quang hợp ở thực vật | 3/4 | 6/6 | 6 | Sơ đồ con đường xê bốn, xê a em: cố định sơ bộ, tách không gian, thời gian |
| SH11_B05 | Bài 5: Thực hành: Quang hợp ở thực vật | 4/4 | 6/6 | 6 | — |
| SH11_B06 | Bài 6: Hô hấp ở thực vật | 3/4 | 6/6 | 6 | Sơ đồ chuỗi truyền ê-léc-tron: en a đê hát, ép a đê hát hai, nước, a tê pê |
| SH11_B07 | Bài 7: Thực hành: Hô hấp ở thực vật | 2/4 | 6/6 | 6 | Sơ đồ phản ứng nhận biết khí các-bô-ních: nước vôi trong tạo kết tủa trắng; Sơ đồ biến thể đối chứng: hạt nảy mầm, hạt khô, hạt luộc chín so sánh váng trắng |
| SH11_B08 | Bài 8: Dinh dưỡng và tiêu hoá ở động vật | 4/4 | 6/6 | 6 | — |
| SH11_B09 | Bài 9: Hô hấp ở động vật | 4/4 | 6/6 | 6 | — |
| SH11_B10 | Bài 10: Tuần hoàn ở động vật | 4/4 | 6/6 | 6 | — |
| SH11_B11 | Bài 11: Thực hành: Một số thí nghiệm về hệ tuần hoàn | 4/4 | 6/6 | 6 | — |
| SH11_B12 | Bài 12: Miễn dịch ở động vật | 4/4 | 6/6 | 6 | — |
| SH11_B13 | Bài 13: Bài tiết và cân bằng nội môi | 4/4 | 6/6 | 6 | — |
| SH11_B14 | Bài 14: Khái quát về cảm ứng ở sinh vật | 1/4 | 6/6 | 6 | Sơ đồ cơ chế cảm ứng chung: Tiếp nhận, dẫn truyền, xử lí thông tin, đáp ứng; Sơ đồ cảm ứng ở thực vật: Thụ thể màng, dòng điện tử, chất hoá học, rễ thân lá; Sơ đồ cung phản xạ ở động vật: Thụ thể cảm giác, thần kinh trung ương, cơ tuyến |
| SH11_B15 | Bài 15: Cảm ứng ở thực vật | 4/4 | 6/6 | 6 | — |
| SH11_B16 | Bài 16: Thực hành: Cảm ứng ở thực vật | 3/4 | 6/6 | 6 | Bảng quan sát cảm ứng tự nhiên: Hiện tượng, loại cảm ứng, tác nhân, phản ứng |
| SH11_B17 | Bài 17: Cảm ứng ở động vật | 4/4 | 6/6 | 6 | — |
| SH11_B18 | Bài 18: Tập tính ở động vật | 4/4 | 6/6 | 6 | — |
| SH11_B19 | Bài 19: Khái quát về sinh trưởng và phát triển ở sinh vật | 4/4 | 6/6 | 6 | — |
| SH11_B20 | Bài 20: Sinh trưởng và phát triển ở thực vật | 4/4 | 6/6 | 6 | — |
| SH11_B21 | Bài 21: Thực hành: Bấm ngọn, tỉa cành, xử lí kích thích tố và tính tuổi cây | 4/4 | 6/6 | 6 | — |
| SH11_B22 | Bài 22: Sinh trưởng và phát triển ở động vật | 4/4 | 6/6 | 6 | — |
| SH11_B23 | Bài 23: Thực hành: Quan sát biến thái ở động vật | 0/4 | 6/6 | 6 | Bảng báo cáo biến thái bướm: Sâu, nhộng, bướm cấu tạo hình thái; Bảng báo cáo biến thái ếch: Nòng nọc mang đuôi, ếch bốn chi; Sơ đồ vòng đời tằm: Trứng, sâu ăn lá dâu, kén nhộng, ngài; Sơ đồ vòng đời ếch: Trứng nước, nòng nọc, mọc chân, ếch |
| SH11_B24 | Bài 24: Khái quát về sinh sản ở sinh vật | 4/4 | 6/6 | 6 | — |
| SH11_B25 | Bài 25: Sinh sản ở thực vật | 4/4 | 6/6 | 6 | — |
| SH11_B26 | Bài 26: Thực hành: Nhân giống vô tính và thụ phấn cho cây | 2/4 | 6/6 | 6 | Hình quy trình chiết cành: Khoanh vỏ, bó bầu, rễ, cắt trồng; Hình ghép mắt cửa sổ: Mở gốc, lấy mắt, đặt khớp, buộc chặt |
| SH11_B27 | Bài 27: Sinh sản ở động vật | 4/4 | 6/6 | 6 | — |
| SH11_B28 | Bài 28: Mối quan hệ giữa các quá trình sinh lí trong cơ thể sinh vật | 4/4 | 6/6 | 6 | — |
| SH11_B29 | Bài 29: Một số ngành nghề liên quan đến sinh học cơ thể | 0/4 | 6/6 | 6 | Sơ đồ ngành y học, dược học: Bác sĩ, dược sĩ, kĩ thuật viên y học; Sơ đồ ngành nuôi trồng thuỷ sản: Giống, thức ăn, nước nuôi, dịch bệnh; Sơ đồ trồng trọt, chăn nuôi, thú y: Giống cây, giống vật nuôi, chăm sóc; Sơ đồ lâm nghiệp, nuôi cấy mô: Cây rừng, đô thị, tế bào toàn năng |
| SH12_B01 | Bài 1: DNA và cơ chế tái bản DNA | 2/2 | 3/3 | 3 | — |
| SH12_B02 | Bài 2: Gene, quá trình truyền đạt thông tin di truyền và hệ gene | 2/2 | 3/3 | 3 | — |
| SH12_B03 | Bài 3: Điều hoà biểu hiện gene | 2/2 | 3/3 | 3 | — |
| SH12_B04 | Bài 4: Đột biến gene | 1/1 | 4/4 | 4 | — |
| SH12_B05 | Bài 5: Công nghệ gene | 1/1 | 4/4 | 4 | — |
| SH12_B06 | Bài 6: Thực hành: Tách chiết DNA | 1/1 | 4/4 | 4 | — |
| SH12_B07 | Bài 7: Cấu trúc và chức năng của nhiễm sắc thể | 2/2 | 0/4 | 4 | — |
| SH12_B08 | Bài 8: Học thuyết di truyền Mendel | 2/2 | 0/4 | 4 | — |
| SH12_B09 | Bài 9: Mở rộng học thuyết Mendel | 2/2 | 0/4 | 4 | — |
| SH12_B10 | Bài 10: Di truyền giới tính và di truyền liên kết với giới tính | 2/2 | 0/4 | 4 | — |
| SH12_B11 | Bài 11: Liên kết gene và hoán vị gene | 2/2 | 0/4 | 4 | — |
| SH12_B12 | Bài 12: Đột biến nhiễm sắc thể | 2/2 | 0/4 | 4 | — |
| SH12_B13 | Bài 13: Di truyền học người và di truyền y học | 2/2 | 0/4 | 4 | — |
| SH12_B14 | Bài 14: Thực hành: Quan sát một số dạng đột biến nhiễm sắc thể | 1/2 | 0/4 | 4 | Bảng 14.1: Kết quả quan sát |
| SH12_B15 | Bài 15: Di truyền gene ngoài nhân | 2/2 | 0/4 | 4 | — |
| SH12_B16 | Bài 16: Tương tác giữa kiểu gene với môi trường và thành tựu chọn giống | 2/2 | 0/4 | 4 | — |
| SH12_B17 | Bài 17: Thực hành: Thí nghiệm về thường biến ở cây trồng | 0/1 | 4/4 | 4 | Sơ đồ tóm tắt kiến thức Chương 3, trang 90 |
| SH12_B18 | Bài 18: Di truyền học quần thể | 1/1 | 4/4 | 4 | — |
| SH12_B19 | Bài 19: Các bằng chứng tiến hoá | 1/1 | 4/4 | 4 | — |
| SH12_B20 | Bài 20: Quan niệm của Darwin về chọn lọc tự nhiên và hình thành loài | 1/1 | 4/4 | 4 | — |
| SH12_B21 | Bài 21: Học thuyết tiến hoá tổng hợp hiện đại | 1/1 | 4/4 | 4 | — |
| SH12_B22 | Bài 22: Tiến hoá lớn và quá trình phát sinh chủng loại | 0/1 | 4/4 | 4 | Bảng 22.1, trang 116 |
| SH12_B23 | Bài 23: Môi trường và các nhân tố sinh thái | 1/2 | 4/4 | 4 | Sơ đồ ổ sinh thái và nơi ở của loài |
| SH12_B24 | Bài 24: Sinh thái học quần thể | 2/2 | 4/4 | 4 | — |
| SH12_B25 | Bài 25: Thực hành: Xác định một số đặc trưng cơ bản của quần thể sinh vật | 1/2 | 4/4 | 4 | Bảng ghi số liệu và biểu đồ kết quả thực hành |
| SH12_B26 | Bài 26: Quần xã sinh vật | 1/2 | 4/4 | 4 | Sơ đồ phân tầng thẳng đứng của rừng nhiệt đới |
| SH12_B27 | Bài 27: Thực hành: Tìm hiểu cấu trúc dinh dưỡng của quần xã trong tự nhiên | 0/2 | 4/4 | 4 | Chuỗi thức ăn và lưới thức ăn của quần xã khảo sát; Bảng phân loại sinh vật theo vai trò dinh dưỡng |
| SH12_B28 | Bài 28: Hệ sinh thái | 2/2 | 4/4 | 4 | — |
| SH12_B29 | Bài 29: Trao đổi chất và chuyển hóa năng lượng trong hệ sinh thái | 2/2 | 4/4 | 4 | — |
| SH12_B30 | Bài 30: Diễn thế sinh thái | 2/2 | 4/4 | 4 | — |
| SH12_B31 | Bài 31: Sinh quyển, khu sinh học và chu trình sinh - địa - hóa | 2/2 | 4/4 | 4 | — |
| SH12_B32 | Bài 32: Thực hành: Thiết kế hệ sinh thái nhân tạo | 0/2 | 4/4 | 4 | Sơ đồ thành phần của một hệ sinh thái nhân tạo thu nhỏ; Sơ đồ chuỗi thức ăn và vòng tuần hoàn vật chất trong hệ nhân tạo |
| SH12_B33 | Bài 33: Sinh thái học phục hồi và bảo tồn đa dạng sinh vật | 0/2 | 4/4 | 4 | Sơ đồ các biện pháp phục hồi một hệ sinh thái suy thoái; Sơ đồ bảo tồn tại chỗ và bảo tồn chuyển chỗ |
| SH12_B34 | Bài 34: Phát triển bền vững | 1/2 | 4/4 | 4 | Sơ đồ vòng tuần hoàn tái sử dụng, tái chế tài nguyên |
| SH12_B35 | Bài 35: Dự án: Tìm hiểu thực trạng bảo tồn sinh thái tại địa phương và đề xuất giải pháp bảo tồn | 0/2 | 4/4 | 4 | Sơ đồ quy trình thực hiện dự án bảo tồn tại địa phương; Sơ đồ phân tích nguyên nhân và đề xuất giải pháp bảo tồn |

## Chi tiết thẻ còn thiếu ảnh (82 thẻ) + lí do

- CNNN10_B13 — Hình 13.6: Các bước nhân giống chuối bằng nuôi cấy mô tế bào (mục II): Kho không có ảnh/sơ đồ chuối nuôi cấy mô xác nhận được; chỉ có bản câm 5 bước không phân biệt được với Hình 13.5 nên không gán.
- CNNN10_B16 — Hình 16.1 & Hình 16.2: Sâu tơ hại rau (mục I.1): Thẻ gộp Hình 16.1 + 16.2 nhưng kho tách 2 file riêng (hinh-x01 = 16.1, hinh-x08 = 16.2), không có 1 file chứa cả cặp nên không gán 1 file.
- CNNN10_B16 — Hình 16.3 & Hình 16.4: Rầy nâu hại lúa (mục I.2): Thẻ gộp Hình 16.3 + 16.4 nhưng kho tách 2 file riêng (hinh-x09 = 16.3, hinh-x12 = 16.4), không có 1 file chứa cả cặp nên không gán 1 file.
- CNNN10_B16 — Hình 16.5 & Hình 16.6: Sâu keo mùa thu (mục I.3): Thẻ gộp Hình 16.5 + 16.6 nhưng kho tách 2 file riêng (hinh-x11 = 16.5, hinh-x04 = 16.6), không có 1 file chứa cả cặp nên không gán 1 file.
- CNNN10_B16 — Hình 16.7 & Hình 16.8: Ruồi đục quả (mục I.4): Thẻ gộp Hình 16.7 + 16.8 nhưng kho tách 2 file riêng (hinh-x14 = 16.7, hinh-x03 = 16.8), không có 1 file chứa cả cặp đầy đủ nên không gán 1 file.
- CNNN11_B06 — Hình 6.3: Các bước thụ tinh trong ống nghiệm ở bò: Kho bài 6 không có ảnh thụ tinh trong ống nghiệm ở bò; các file còn lại là cấy truyền phôi, xác định giới tính phôi và chỉ thị phân tử ở gà.
- CNNN11_B12 — Bảng: So sánh biện pháp phòng, trị ba bệnh phổ biến ở lợn (Luyện tập 2, tr.66): Kho bai-12 chỉ có 3 ảnh, không có bảng so sánh
- CNNN11_B14 — Bảng: So sánh biện pháp phòng, trị bệnh lở mồm, long móng và bệnh tụ huyết trùng: Kho bai-14 không có bảng so sánh hai bệnh
- CNNN12_B03 — Hình 3.2 ảnh d: Lâm sản ngoài gỗ: Kho không có file riêng ảnh d; ảnh d lâm sản ngoài gỗ chỉ nằm trong hình ghép hinh-3.2.jpg (phần d) / bản đánh số hinh-3.2-2.jpg (phần 4), không gán file ghép thay ảnh riêng.
- CNNN12_B04 — Hình 4.2 ảnh a: Giai đoạn già cỗi: Kho không có file riêng ảnh a; ảnh a chỉ nằm trong hình ghép hinh-4.2-2.jpg (phần a) / hinh-4.2.jpg (phần 1), không gán file ghép thay ảnh riêng.
- CNNN12_B06 — Hình 6.2 nhóm Tổng diện tích: Diện tích rừng trồng tăng liên tục: Kho không có file riêng nhóm Tổng diện tích; nhóm này chỉ là phần trái của biểu đồ ghép hinh-6.2.png, không gán cả biểu đồ thay ảnh nhóm.
- CNNN12_B06 — Hình 6.2 nhóm theo mục đích: Sản xuất, Phòng hộ và Đặc dụng: Kho không có file riêng nhóm theo mục đích; Đặc dụng/Phòng hộ/Sản xuất chỉ nằm trong biểu đồ ghép hinh-6.2.png, không gán cả biểu đồ thay ảnh nhóm.
- CNNN12_B07 — Hình 7.3 nhóm khai thác trắng và khai thác chọn: Kho không có file riêng nhóm khai thác trắng và khai thác chọn; hai ảnh này là phần a,b trong hình ghép hinh-7.3.png, không gán cả hình ghép thay ảnh nhóm.
- CNNN12_B08 — Hình 8.2 nhóm ảnh b và ảnh d: Kho không có file riêng nhóm ảnh b và d; b) tôm, d) tàu/container chỉ nằm trong hình ghép hinh-8.2.jpg, không gán cả hình ghép thay ảnh nhóm.
- CNNN12_B14 — Hình 14.4 và Hình 14.5: Hoạt động giao vĩ của tôm và tôm càng xanh ôm trứng: Không file đơn nào chứa cả Hình 14.4 giao vĩ và Hình 14.5 ôm trứng; sheet chỉ có ảnh tôm ôm trứng riêng (hinh-14.1-12.png) và tôm càng xanh riêng (hinh-14.1-3.png), không thấy ảnh giao vĩ nên không gán.
- CNNN12_B15 — Hình 15.6 và Hình 15.7: Bảo quản ngắn hạn và bảo quản dài hạn tinh trùng: Không file đơn nào chứa cả Hình 15.6 và 15.7; bảo quản ngắn hạn là hinh-15.6.png, bảo quản dài hạn nitrogen lỏng là hinh-15.7-2.jpg, hai file riêng nên không gán một file.
- CNNN12_B16 — Bảng 16.1 và Bảng 16.2: Tỉ lệ thành phần dinh dưỡng và vai trò của các nhóm thức ăn thuỷ sản: Không file đơn nào chứa cả Bảng 16.1 và 16.2; Bảng 16.1 đầy đủ là hinh-16.3-5.png, Bảng 16.2 là hinh-16.3-8.png, hai file riêng nên không gán một file.
- SH10_B01 — Sơ đồ phân chia lĩnh vực nghiên cứu sinh học theo cấp độ tổ chức của thế giới sống (trang sáu): Không có sơ đồ phân chia lĩnh vực trong 3 ảnh của bài
- SH10_B02 — So sánh kính hiển vi quang học và kính hiển vi điện tử (trang mười bốn và mười lăm): Chỉ có ảnh kính hiển vi quang học đơn lẻ (hinh-2.4-4.png), không có hình so sánh quang học/điện tử
- SH10_B06 — Hình minh hoạ đầy đủ: Sự đổi màu trong ống nghiệm khi nhận biết glu-cô-zơ bằng phép thử bê-nê-đích: SGK_LIB không có thư mục ảnh bài này
- SH10_B06 — Hình minh hoạ bản đánh số một đến bốn: Điền màu xanh, xanh lục, vàng cam và kết tủa đỏ gạch: SGK_LIB không có thư mục ảnh bài này
- SH10_B06 — Hình minh hoạ đầy đủ: Nhận biết prô-tê-in bằng phép thử bi-u-rét, dung dịch chuyển xanh tím: SGK_LIB không có thư mục ảnh bài này
- SH10_B06 — Hình minh hoạ bản đánh số một đến ba: Điền mẫu prô-tê-in, thuốc thử bi-u-rét và màu xanh tím: SGK_LIB không có thư mục ảnh bài này
- SH10_B09 — Sơ đồ các bước làm tiêu bản vi khuẩn nước dưa muối: Cố định, nhuộm xanh, rửa, quan sát: SGK_LIB không có thư mục ảnh bài này
- SH10_B09 — Sơ đồ các bước làm tiêu bản biểu bì vảy hành: Tách mỏng, nhuộm, đậy la-men nghiêng: SGK_LIB không có thư mục ảnh bài này
- SH10_B09 — Hình kết quả quan sát vi khuẩn nước dưa muối: Chấm, que nhỏ bắt màu xanh, không rõ vùng nhân: SGK_LIB không có thư mục ảnh bài này
- SH10_B09 — Hình kết quả tế bào biểu bì vảy hành: Đa giác xếp sít, rõ thành tế bào và nhân lệch: SGK_LIB không có thư mục ảnh bài này
- SH10_B11 — Sơ đồ tế bào biểu bì bình thường: Chất nguyên sinh áp sát thành, không bào tím lớn: SGK_LIB không có thư mục ảnh bài này
- SH10_B11 — Sơ đồ tế bào co nguyên sinh: Ưu trương, nguyên sinh tím co tròn tách thành: SGK_LIB không có thư mục ảnh bài này
- SH10_B11 — Sơ đồ tế bào phản co nguyên sinh: Nhược trương, nguyên sinh dãn áp sát thành: SGK_LIB không có thư mục ảnh bài này
- SH10_B11 — Sơ đồ khí khổng đóng mở: Tế bào hạt đậu mất nước đóng, trương nước mở: SGK_LIB không có thư mục ảnh bài này
- SH10_B15 — Sơ đồ bố trí bốn ống thí nghiệm một: Nước cất, nước vôi, nước sôi, nước đá: SGK_LIB không có thư mục ảnh bài này
- SH10_B15 — Bảng kết quả thí nghiệm một: Thời gian an-bu-min đục chuyển sang trong: SGK_LIB không có thư mục ảnh bài này
- SH10_B15 — Đĩa pê-tri tinh bột bốn vị trí: Đường kính vết lõm sau mười lăm phút: SGK_LIB không có thư mục ảnh bài này
- SH10_B15 — Sơ đồ a-mi-la-zơ nước bọt: Tinh bột cơm, cháo thành man-tô-zơ ngọt: SGK_LIB không có thư mục ảnh bài này
- SH10_B18 — Sơ đồ tiêu bản rễ hành nguyên phân: Đầu rễ, nhuộm màu, các kì phân bào: SGK_LIB không có thư mục ảnh bài này
- SH10_B18 — Sơ đồ các kì nguyên phân quan sát được: Trung gian, đầu, giữa, sau, cuối: SGK_LIB không có thư mục ảnh bài này
- SH10_B18 — Sơ đồ tiêu bản ống sinh tinh giảm phân: Châu chấu đực, nhuộm màu, nhiều kì: SGK_LIB không có thư mục ảnh bài này
- SH10_B18 — Sơ đồ các kì giảm phân quan sát được: Hai lần phân bào, hai hàng, một hàng: SGK_LIB không có thư mục ảnh bài này
- SH10_B19 — Sơ đồ lai tế bào sinh dưỡng ở thực vật: Tế bào trần, dung hợp, cây lai khác loài: Không có sơ đồ lai tế bào sinh dưỡng trong ảnh của bài
- SH10_B22 — Hình 22.3 Bể xử lí sinh học: Hiếu khí, thiếu khí, kị khí, mê-tan: Chỉ có ảnh chụp hệ thống xử lí nước thải (hinh-22.1-11.png), không có sơ đồ bể hiếu khí/thiếu khí/kị khí/mê-tan
- SH10_B23 — Sơ đồ quan sát vi khuẩn sữa chua: Pha loãng, nhỏ giọt, đậy la-men, soi kính: SGK_LIB không có thư mục ảnh bài này
- SH10_B23 — Sơ đồ làm sữa chua: Pha sữa ấm, men cái, đóng lọ, ủ bốn mươi độ: SGK_LIB không có thư mục ảnh bài này
- SH10_B23 — Sơ đồ làm dưa chua: Phơi héo, cắt khúc, nước muối, nén ngập hai ngày: SGK_LIB không có thư mục ảnh bài này
- SH10_B23 — Sơ đồ tập san công nghệ vi sinh vật: Thu thập, phân loại, trình bày sản phẩm: SGK_LIB không có thư mục ảnh bài này
- SH10_B26 — Sơ đồ quy trình điều tra bệnh virus ở người: Thu thập, ghi chép, báo cáo, tờ rơi: SGK_LIB không có thư mục ảnh bài này
- SH10_B26 — Bảng báo cáo điều tra: Bệnh, virus, vật trung gian, triệu chứng, phòng chống: SGK_LIB không có thư mục ảnh bài này
- SH10_B26 — Sơ đồ điều tra bệnh cây trồng: Mẫu vật khoai tây, cà chua, cam, chanh: SGK_LIB không có thư mục ảnh bài này
- SH10_B26 — Tờ rơi tuyên truyền phòng bệnh virus: Thông điệp đúng, ngắn, dễ nhớ: SGK_LIB không có thư mục ảnh bài này
- SH11_B04 — Sơ đồ con đường xê bốn, xê a em: cố định sơ bộ, tách không gian, thời gian: C4 (hinh-x09.png) và CAM (hinh-x08.png) là hai file riêng, không có file gộp cả hai con đường
- SH11_B06 — Sơ đồ chuỗi truyền ê-léc-tron: en a đê hát, ép a đê hát hai, nước, a tê pê: Không có sơ đồ chuỗi truyền electron riêng; chỉ là một ô trong sơ đồ hô hấp hinh-6.2-3.png
- SH11_B07 — Sơ đồ phản ứng nhận biết khí các-bô-ních: nước vôi trong tạo kết tủa trắng: Không có sơ đồ phản ứng nước vôi/CO2 trong 2 ảnh của bài
- SH11_B07 — Sơ đồ biến thể đối chứng: hạt nảy mầm, hạt khô, hạt luộc chín so sánh váng trắng: Không có hình biến thể đối chứng hạt khô/hạt luộc trong 2 ảnh của bài
- SH11_B14 — Sơ đồ cơ chế cảm ứng chung: Tiếp nhận, dẫn truyền, xử lí thông tin, đáp ứng: Bài chỉ có 1 ảnh (cảm ứng trinh nữ/tay rụt), không có sơ đồ cơ chế cảm ứng chung
- SH11_B14 — Sơ đồ cảm ứng ở thực vật: Thụ thể màng, dòng điện tử, chất hoá học, rễ thân lá: Bài chỉ có 1 ảnh, không có sơ đồ cơ chế cảm ứng ở thực vật
- SH11_B14 — Sơ đồ cung phản xạ ở động vật: Thụ thể cảm giác, thần kinh trung ương, cơ tuyến: Bài chỉ có 1 ảnh, không có sơ đồ cung phản xạ
- SH11_B16 — Bảng quan sát cảm ứng tự nhiên: Hiện tượng, loại cảm ứng, tác nhân, phản ứng: Không có bảng quan sát cảm ứng tự nhiên trong ảnh của bài
- SH11_B23 — Bảng báo cáo biến thái bướm: Sâu, nhộng, bướm cấu tạo hình thái: SGK_LIB không có thư mục ảnh bài này
- SH11_B23 — Bảng báo cáo biến thái ếch: Nòng nọc mang đuôi, ếch bốn chi: SGK_LIB không có thư mục ảnh bài này
- SH11_B23 — Sơ đồ vòng đời tằm: Trứng, sâu ăn lá dâu, kén nhộng, ngài: SGK_LIB không có thư mục ảnh bài này
- SH11_B23 — Sơ đồ vòng đời ếch: Trứng nước, nòng nọc, mọc chân, ếch: SGK_LIB không có thư mục ảnh bài này
- SH11_B26 — Hình quy trình chiết cành: Khoanh vỏ, bó bầu, rễ, cắt trồng: Không có hình quy trình chiết cành trong 4 ảnh của bài
- SH11_B26 — Hình ghép mắt cửa sổ: Mở gốc, lấy mắt, đặt khớp, buộc chặt: Không có hình ghép mắt cửa sổ trong 4 ảnh của bài
- SH11_B29 — Sơ đồ ngành y học, dược học: Bác sĩ, dược sĩ, kĩ thuật viên y học: SGK_LIB không có thư mục ảnh bài này
- SH11_B29 — Sơ đồ ngành nuôi trồng thuỷ sản: Giống, thức ăn, nước nuôi, dịch bệnh: SGK_LIB không có thư mục ảnh bài này
- SH11_B29 — Sơ đồ trồng trọt, chăn nuôi, thú y: Giống cây, giống vật nuôi, chăm sóc: SGK_LIB không có thư mục ảnh bài này
- SH11_B29 — Sơ đồ lâm nghiệp, nuôi cấy mô: Cây rừng, đô thị, tế bào toàn năng: SGK_LIB không có thư mục ảnh bài này
- SH12_B14 — Bảng 14.1: Kết quả quan sát: Thư mục chỉ có 1 ảnh Hình 14.1; không có ảnh Bảng 14.1 kết quả quan sát.
- SH12_B17 — Sơ đồ tóm tắt kiến thức Chương 3, trang 90: SH12_B17 không có thư mục ảnh SGK_LIB, không có contact sheet; không gán được.
- SH12_B22 — Bảng 22.1, trang 116: Thư mục có cây sự sống/Miller/nội cộng sinh/phát sinh loài người nhưng không có Bảng 22.1 (bảng địa chất); không gán.
- SH12_B23 — Sơ đồ ổ sinh thái và nơi ở của loài: Không có sơ đồ ổ sinh thái/nơi ở trong thư mục (chỉ có ảnh bò, khỉ, thông, đất ngập nước và đồ thị giới hạn).
- SH12_B25 — Bảng ghi số liệu và biểu đồ kết quả thực hành: Thư mục chỉ có 1 ảnh ô tiêu chuẩn; không có bảng ghi số liệu/biểu đồ kết quả.
- SH12_B26 — Sơ đồ phân tầng thẳng đứng của rừng nhiệt đới: Không có sơ đồ phân tầng thẳng đứng rừng nhiệt đới trong thư mục (chỉ có ảnh loài ưu thế, savanna, ruộng bậc thang).
- SH12_B27 — Chuỗi thức ăn và lưới thức ăn của quần xã khảo sát: SH12_B27 không có thư mục ảnh SGK_LIB, không có contact sheet; không gán được.
- SH12_B27 — Bảng phân loại sinh vật theo vai trò dinh dưỡng: SH12_B27 không có thư mục ảnh SGK_LIB, không có contact sheet; không gán được.
- SH12_B32 — Sơ đồ thành phần của một hệ sinh thái nhân tạo thu nhỏ: SH12_B32 không có thư mục ảnh SGK_LIB, không có contact sheet; không gán được.
- SH12_B32 — Sơ đồ chuỗi thức ăn và vòng tuần hoàn vật chất trong hệ nhân tạo: SH12_B32 không có thư mục ảnh SGK_LIB, không có contact sheet; không gán được.
- SH12_B33 — Sơ đồ các biện pháp phục hồi một hệ sinh thái suy thoái: Không có sơ đồ biện pháp phục hồi; chỉ có ảnh trồng ngập mặn hinh-x04.png và Hình 33.1 giá trị HST.
- SH12_B33 — Sơ đồ bảo tồn tại chỗ và bảo tồn chuyển chỗ: Không có sơ đồ bảo tồn tại chỗ/chuyển chỗ; chỉ có ảnh voọc Hình 33.4 hinh-x01.jpg.
- SH12_B34 — Sơ đồ vòng tuần hoàn tái sử dụng, tái chế tài nguyên: Không có sơ đồ vòng tuần hoàn tái sử dụng/tái chế; thư mục chỉ có SDG, turbine gió, giáo dục môi trường.
- SH12_B35 — Sơ đồ quy trình thực hiện dự án bảo tồn tại địa phương: Thư mục chỉ có ảnh chim ở đất ngập nước hinh-x01.png; không có sơ đồ quy trình dự án.
- SH12_B35 — Sơ đồ phân tích nguyên nhân và đề xuất giải pháp bảo tồn: Thư mục chỉ có ảnh chim ở đất ngập nước hinh-x01.png; không có sơ đồ phân tích nguyên nhân/giải pháp.

## Chi tiết gán ảnh từng thẻ

- CNNN10_B01 — Hình 1.1 → `sgk-lib/cnnn/10/bai-1/hinh-x05.png` — Bản đánh số 1–6 khớp mô tả thẻ (gạo, ngô, lúa mì, khoai tây, sắn, khoai lang); bản a–g là hinh-x13.
- CNNN10_B01 — Hình 1.2 → `sgk-lib/cnnn/10/bai-1/hinh-x18.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B01 — Hình 1.3 → `sgk-lib/cnnn/10/bai-1/hinh-x04.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B01 — Hình 1.4 → `sgk-lib/cnnn/10/bai-1/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B01 — Hình 1.5 → `sgk-lib/cnnn/10/bai-1/hinh-x12.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B01 — Hình 1.6 → `sgk-lib/cnnn/10/bai-1/hinh-x07.jpg` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B01 — Hình 1.7 → `sgk-lib/cnnn/10/bai-1/hinh-x16.png` — Bản đánh số 1–2 khớp mô tả thẻ (ô một tưới nhỏ giọt, ô hai tưới phun mưa); bản a/b là hinh-x08.
- CNNN10_B01 — Hình 1.8 → `sgk-lib/cnnn/10/bai-1/hinh-x02.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B01 — Hình 1.9 → `sgk-lib/cnnn/10/bai-1/hinh-x11.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B01 — Hình 1.10 → `sgk-lib/cnnn/10/bai-1/hinh-x14.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B01 — Hình 1.11 → `sgk-lib/cnnn/10/bai-1/hinh-x15.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B01 — Hình 1.12 → `sgk-lib/cnnn/10/bai-1/hinh-x17.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B02 — Hình 2.1 → `sgk-lib/cnnn/10/bai-2/hinh-x02.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B02 — Hình 2.2 → `sgk-lib/cnnn/10/bai-2/hinh-x05.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B02 — Hình 2.3 → `sgk-lib/cnnn/10/bai-2/hinh-x06.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B03 — Hình 3.1 → `sgk-lib/cnnn/10/bai-3/hinh-x02.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B03 — Hình 3.2 → `sgk-lib/cnnn/10/bai-3/hinh-3.2-3.png` — Sơ đồ đầy đủ ghi Phần lỏng/Phần rắn/Phần khí/Sinh vật đất; bản câm đánh số là hinh-3.2-2. Tên file mang số 3.2 nhưng nội dung đúng Hình 3.2.
- CNNN10_B03 — Hình 3.3 → `sgk-lib/cnnn/10/bai-3/hinh-3.2-4.png` — Sơ đồ keo âm/keo dương đầy đủ; bản đánh số 1–2 là hinh-3.2. Tên file mang số 3.2 nhưng nội dung đúng Hình 3.3.
- CNNN10_B04 — Hình 4.1 → `sgk-lib/cnnn/10/bai-4/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B04 — Hình 4.2 → `sgk-lib/cnnn/10/bai-4/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B04 — Hình 4.3 → `sgk-lib/cnnn/10/bai-4/hinh-x02.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.1 → `sgk-lib/cnnn/10/bai-5/hinh-x06.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.2 → `sgk-lib/cnnn/10/bai-5/hinh-x09.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.3 → `sgk-lib/cnnn/10/bai-5/hinh-x16.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.4 → `sgk-lib/cnnn/10/bai-5/hinh-x10.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.5 → `sgk-lib/cnnn/10/bai-5/hinh-x14.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.6 → `sgk-lib/cnnn/10/bai-5/hinh-x13.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.7 → `sgk-lib/cnnn/10/bai-5/hinh-x05.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.8 → `sgk-lib/cnnn/10/bai-5/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.9 → `sgk-lib/cnnn/10/bai-5/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.10 → `sgk-lib/cnnn/10/bai-5/hinh-x15.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.11 → `sgk-lib/cnnn/10/bai-5/hinh-x08.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B05 — Hình 5.12 → `sgk-lib/cnnn/10/bai-5/hinh-x07.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B06 — Hình 6.1 → `sgk-lib/cnnn/10/bai-6/hinh-x14.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B06 — Hình 6.3 → `sgk-lib/cnnn/10/bai-6/hinh-x05.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B06 — Hình 6.5 → `sgk-lib/cnnn/10/bai-6/hinh-x02.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B06 — Hình 6.7 → `sgk-lib/cnnn/10/bai-6/hinh-x07.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B06 — Hình 6.8 → `sgk-lib/cnnn/10/bai-6/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B06 — Hình 6.9 → `sgk-lib/cnnn/10/bai-6/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B06 — Hình 6.10 → `sgk-lib/cnnn/10/bai-6/hinh-x13.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B06 — Bảng 6.2 → `sgk-lib/cnnn/10/bai-6/hinh-x11.png` — File chứa cả Bảng 6.2 và Bảng 6.3 bản đầy đủ; bản câm là hinh-x06.
- CNNN10_B06 — Bảng 6.3 → `sgk-lib/cnnn/10/bai-6/hinh-x11.png` — File chứa cả Bảng 6.2 và Bảng 6.3 bản đầy đủ; bản câm là hinh-x06.
- CNNN10_B06 — Bảng 6.6 → `sgk-lib/cnnn/10/bai-6/hinh-x09.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B07 — Hình 7.1 → `sgk-lib/cnnn/10/bai-7/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B08 — Sơ đồ Cách bón phân bón hoá học (mục I.1) → `sgk-lib/cnnn/10/bai-8/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B08 — Bảng 8.1. Các nguyên tắc cơ bản khi bảo quản phân bón hoá học → `sgk-lib/cnnn/10/bai-8/hinh-x06.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B08 — Sơ đồ Cách bón phân bón hữu cơ (mục II.1) → `sgk-lib/cnnn/10/bai-8/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B08 — Ba phương pháp ủ bảo quản phân bón hữu cơ (mục II.2) → `sgk-lib/cnnn/10/bai-8/hinh-x04.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B08 — Sơ đồ Cách bón phân bón vi sinh (mục III.1) → `sgk-lib/cnnn/10/bai-8/hinh-x07.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B09 — Sơ đồ các bước sản xuất phân bón vi sinh cố định đạm (mục II.1) → `sgk-lib/cnnn/10/bai-9/hinh-x06.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B09 — Sơ đồ các bước sản xuất phân bón vi sinh chuyển hoá lân (mục II.2) → `sgk-lib/cnnn/10/bai-9/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B09 — Sơ đồ các bước sản xuất phân bón vi sinh phân giải chất hữu cơ (mục II.3) → `sgk-lib/cnnn/10/bai-9/hinh-x05.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B10 — Ảnh ba loại phân bón hoá học: phân lân, phân đạm, phân kali (mục I) → `sgk-lib/cnnn/10/bai-10/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B10 — Sơ đồ các bước phân biệt nhóm phân bón hoà tan và nhóm phân bón ít hoặc không hoà tan (mục II.1) → `sgk-lib/cnnn/10/bai-10/hinh-x09.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B10 — Sơ đồ các bước phân biệt phân đạm và phân kali bằng lửa đèn cồn (mục II.2) → `sgk-lib/cnnn/10/bai-10/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B10 — Sơ đồ các bước phân biệt một số loại phân đạm (mục II.3) → `sgk-lib/cnnn/10/bai-10/hinh-x04.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B10 — Sơ đồ các bước phân biệt một số loại phân kali (mục II.4) → `sgk-lib/cnnn/10/bai-10/hinh-x07.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B11 — Hình 11.5: Giống mới giúp tăng vụ và thay đổi cơ cấu cây trồng (mục II) → `sgk-lib/cnnn/10/bai-11/hinh-11.5.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B11 — Hình 11.4: Giống ngô DK9955 và khả năng kháng sâu, bệnh (mục II) → `sgk-lib/cnnn/10/bai-11/hinh-11.5-3.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B11 — Bảng năng suất và chất lượng của một số giống lúa (mục II) → `sgk-lib/cnnn/10/bai-11/hinh-11.5-7.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B11 — Ảnh ba giống lúa chín vàng minh hoạ cho mục I → `sgk-lib/cnnn/10/bai-11/hinh-11.5-6.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B12 — Hình 12.1: Chọn lọc hỗn hợp (mục I) → `sgk-lib/cnnn/10/bai-12/hinh-12.1.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B12 — Hình 12.2: Chọn lọc cá thể (mục I) → `sgk-lib/cnnn/10/bai-12/hinh-12.2.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B12 — Hình 12.3: Sơ đồ sáu bước tạo giống thuần chủng bằng phương pháp lai đơn (mục II) → `sgk-lib/cnnn/10/bai-12/hinh-12.5-5.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B12 — Hình 12.4: Một số giống lúa thuần chủng (mục II) → `sgk-lib/cnnn/10/bai-12/hinh-12.5-2.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B12 — Hình 12.5: Sơ đồ sáu bước tạo giống ưu thế lai (mục II) → `sgk-lib/cnnn/10/bai-12/hinh-12.5-6.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B12 — Hình 12.6: Một số giống cây trồng ưu thế lai (mục II) → `sgk-lib/cnnn/10/bai-12/hinh-12.5-4.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B12 — Hình 12.7: Sơ đồ sáu bước tạo giống bằng phương pháp gây đột biến (mục II) → `sgk-lib/cnnn/10/bai-12/hinh-12.7.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B12 — Hình 12.8: Một số thành tựu của tạo giống cây bằng phương pháp gây đột biến (mục II) → `sgk-lib/cnnn/10/bai-12/hinh-12.7-3.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B12 — Hình 12.9: Sơ đồ tạo giống cây trồng bằng kĩ thuật chuyển gene (mục II) → `sgk-lib/cnnn/10/bai-12/hinh-12.9-2.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B12 — Hình 12.10: Một số giống cây trồng được tạo ra bằng kĩ thuật chuyển gene (mục II) → `sgk-lib/cnnn/10/bai-12/hinh-12.9-4.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B13 — Hình 13.1: Sơ đồ nhân giống hữu tính ở cây trồng (mục II) → `sgk-lib/cnnn/10/bai-13/hinh-x10.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B13 — Hình 13.2: Các bước giâm cành (mục II) → `sgk-lib/cnnn/10/bai-13/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B13 — Hình 13.3: Các bước chiết cành (mục II) → `sgk-lib/cnnn/10/bai-13/hinh-x09.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B13 — Hình 13.4: Các bước ghép cành (mục II) → `sgk-lib/cnnn/10/bai-13/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B13 — Hình 13.5: Các bước nhân giống cây trồng bằng nuôi cấy mô tế bào (mục II) → `sgk-lib/cnnn/10/bai-13/hinh-x05.jpg` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B14 — Hình 14.1: Bộ dụng cụ ghép (mục I) → `sgk-lib/cnnn/10/bai-14/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B14 — Hình 14.2: Chọn và cắt cành ghép (mục I) → `sgk-lib/cnnn/10/bai-14/hinh-x05.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B14 — Hình 14.3: Chọn vị trí ghép và cắt gốc ghép (mục I) → `sgk-lib/cnnn/10/bai-14/hinh-x11.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B14 — Hình 14.4: Ghép đoạn cành (mục I) → `sgk-lib/cnnn/10/bai-14/hinh-x10.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B14 — Hình 14.5: Cắt mắt ghép (mục II) → `sgk-lib/cnnn/10/bai-14/hinh-x07.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B14 — Hình 14.6: Tạo miệng ghép (mục II) → `sgk-lib/cnnn/10/bai-14/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B14 — Hình 14.7: Ghép mắt (mục II) → `sgk-lib/cnnn/10/bai-14/hinh-x04.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B15 — Hình minh họa: Một số loại sâu hại cây trồng (mục I) → `sgk-lib/cnnn/10/bai-15/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B15 — Hình minh họa: Một số loại bệnh hại cây trồng (mục I) → `sgk-lib/cnnn/10/bai-15/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B15 — Hình 15.3: Một số tác hại của sâu, bệnh đối với cây trồng (mục II) — hình a, b, c, d → `sgk-lib/cnnn/10/bai-15/hinh-15.3-2.jpg` — File chứa trọn Hình 15.3 a–i bản đầy đủ có chú thích; thẻ này là phần a–d trong cùng file.
- CNNN10_B15 — Hình 15.3: Một số tác hại của sâu, bệnh đối với cây trồng (mục II) — hình e, g, h, i → `sgk-lib/cnnn/10/bai-15/hinh-15.3-2.jpg` — File chứa trọn Hình 15.3 a–i bản đầy đủ có chú thích; thẻ này là phần e–i trong cùng file.
- CNNN10_B17 — Hình 17.1: Bệnh thán thư (mục I.1) → `sgk-lib/cnnn/10/bai-17/hinh-x06.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B17 — Hình 17.2: Bệnh vàng lá greening (mục I.2) → `sgk-lib/cnnn/10/bai-17/hinh-x02.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B17 — Hình 17.3: Bệnh đạo ôn hại lúa (mục I.3) → `sgk-lib/cnnn/10/bai-17/hinh-x04.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B17 — Hình 17.4: Bệnh héo xanh vi khuẩn (mục I.4) → `sgk-lib/cnnn/10/bai-17/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B18 — Hình 18.1: Các bước sản xuất chế phẩm vi khuẩn trừ sâu (mục I.2) → `sgk-lib/cnnn/10/bai-18/hinh-18.1.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B18 — Hình 18.2: Sâu non trước và sau khi nhiễm chế phẩm (mục I.3) → `sgk-lib/cnnn/10/bai-18/hinh-18.1-3.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B18 — Hình 18.3: Các bước sản xuất chế phẩm virus trừ sâu (mục II.2) → `sgk-lib/cnnn/10/bai-18/hinh-18.1-5.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B18 — Hình 18.4: Sâu non bị nhiễm virus NPV (mục II.3) → `sgk-lib/cnnn/10/bai-18/hinh-18.1-4.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B18 — Hình 18.5: Các bước sản xuất chế phẩm nấm trừ sâu, bệnh (mục III.2) → `sgk-lib/cnnn/10/bai-18/hinh-18.5-2.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B18 — Hình 18.6: Sâu hại bị nhiễm nấm (mục III.3) → `sgk-lib/cnnn/10/bai-18/hinh-18.5-3.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B19 — Hình 19.1: Các bước cơ bản trong quy trình trồng trọt (mục I) → `sgk-lib/cnnn/10/bai-19/hinh-19.1.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B19 — Hình 19.2: Trồng cây con — trồng rau từ khay bầu và trồng lúa bằng máy bán tự động (mục I, Bước 2) → `sgk-lib/cnnn/10/bai-19/hinh-19.1-11.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B19 — Hình 19.3: Một số hình ảnh cơ giới hoá trong làm đất (mục II) → `sgk-lib/cnnn/10/bai-19/hinh-19.1-6.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B19 — Hình 19.4: Một số hình ảnh cơ giới hoá trong gieo trồng (mục II) → `sgk-lib/cnnn/10/bai-19/hinh-19.1-10.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B19 — Hình 19.5: Một số hình ảnh cơ giới hoá trong chăm sóc và phòng trừ sâu, bệnh hại cây trồng (mục II) → `sgk-lib/cnnn/10/bai-19/hinh-19.1-7.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B19 — Hình 19.6: Một số hình ảnh cơ giới hoá trong thu hoạch nông sản (mục II) → `sgk-lib/cnnn/10/bai-19/hinh-19.1-9.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B20 — Hình 20.1: Một số ứng dụng công nghệ cao trong thu hoạch sản phẩm trồng trọt (mục I) → `sgk-lib/cnnn/10/bai-20/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B20 — Hình 20.2: Bảo quản ngô bằng kho silo (mục II) → `sgk-lib/cnnn/10/bai-20/hinh-x02.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B20 — Hình 20.3: Bảo quản sản phẩm trồng trọt trong kho lạnh (mục II) → `sgk-lib/cnnn/10/bai-20/hinh-x09.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B20 — Hình 20.4: Bảo quản cam bằng công nghệ làm lạnh tiên tiến CAS (mục II) → `sgk-lib/cnnn/10/bai-20/hinh-x04.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B20 — Hình 20.5: Khu vực xử lí chiếu xạ sản phẩm trồng trọt (mục II) → `sgk-lib/cnnn/10/bai-20/hinh-x07.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B20 — Hình 20.6: Buồng chiếu xạ bằng tia gamma (mục II) → `sgk-lib/cnnn/10/bai-20/hinh-x06.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B20 — Hình 20.7: Kho bảo quản sản phẩm trồng trọt bằng công nghệ khí quyển điều chỉnh (mục II) → `sgk-lib/cnnn/10/bai-20/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B20 — Hình 20.8: Xử lí quả dâu tây bằng công nghệ plasma lạnh (mục II) → `sgk-lib/cnnn/10/bai-20/hinh-x05.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B21 — Hình 21.1: Một số sản phẩm trồng trọt sau chế biến (Mở đầu) → `sgk-lib/cnnn/10/bai-21/hinh-x10.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B21 — Hình 21.2: Máy sấy lạnh (mục III) → `sgk-lib/cnnn/10/bai-21/hinh-x09.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B21 — Hình 21.3: Hệ thống xử lí bằng áp suất cao (mục III) → `sgk-lib/cnnn/10/bai-21/hinh-x08.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B21 — Hình 21.4: Hệ thống máy chiên chân không (mục III) → `sgk-lib/cnnn/10/bai-21/hinh-x06.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B21 — Hình 21.5: Một số loại quả dùng làm xirô (mục IV) → `sgk-lib/cnnn/10/bai-21/hinh-x07.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B21 — Hình 21.6: Một số loại quả đã qua sơ chế để làm xirô (mục IV) → `sgk-lib/cnnn/10/bai-21/hinh-x02.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B21 — Hình 21.7: Quả được xếp trong lọ (mục IV) → `sgk-lib/cnnn/10/bai-21/hinh-x05.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B21 — Hình 21.8: Quả tiết ra nước tạo thành xirô (mục IV) → `sgk-lib/cnnn/10/bai-21/hinh-x12.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B22 — Ảnh chăm sóc 1: Tưới nước hằng ngày (mục II.2.b) → `sgk-lib/cnnn/10/bai-22/hinh-x02.png` — Ảnh 1 (khay ươm/cây con) nằm trong bộ ba ảnh chăm sóc không đánh số của file này.
- CNNN10_B22 — Ảnh chăm sóc 2: Bón phân (mục II.2.b) → `sgk-lib/cnnn/10/bai-22/hinh-x02.png` — Ảnh 2 (tay đeo găng bón phân cho hoa trong chậu) nằm trong bộ ba ảnh chăm sóc không đánh số của file này.
- CNNN10_B22 — Ảnh chăm sóc 3: Phòng trừ sâu, bệnh (mục II.2.b) → `sgk-lib/cnnn/10/bai-22/hinh-x02.png` — Ảnh 3 (sâu xanh trên hoa cúc cánh bướm hồng) nằm trong bộ ba ảnh chăm sóc không đánh số của file này.
- CNNN10_B23 — Hình 23.1: Trồng rau trong nhà kính → `sgk-lib/cnnn/10/bai-23/hinh-23.1.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B23 — Hình 23.2: Sản xuất hoa loa kèn trong nhà kính kết hợp tưới tự động tiết kiệm nước ở Gia Lâm – Hà Nội → `sgk-lib/cnnn/10/bai-23/hinh-23.1-3.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B24 — Hình 24.1: Nhà kính trong trồng trọt → `sgk-lib/cnnn/10/bai-24/hinh-24.1-2.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B24 — Hình 24.2: Một số mô hình nhà kính phổ biến → `sgk-lib/cnnn/10/bai-24/hinh-24.6-3.png` — Bộ ba mô hình nhà kính đánh số 1–3 (đơn giản, liên hoàn, hiện đại) trong một file; các bản lẻ tách riêng ở hinh-24.1-4/hinh-24.1-3/hinh-24.1.
- CNNN10_B24 — Hình 24.5: Một số công nghệ tưới tự động → `sgk-lib/cnnn/10/bai-24/hinh-24.4.png` — Ảnh thật có chú thích Hình 24.5 a/b/c dù tên file là hinh-24.4.
- CNNN10_B24 — Hình 24.6: Mô hình IoT trong trồng trọt → `sgk-lib/cnnn/10/bai-24/hinh-24.6-5.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B24 — Hình 24.7: Hệ thống tưới nước tự động → `sgk-lib/cnnn/10/bai-24/hinh-24.6-4.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B24 — Hình 24.8: Máy bay không người lái trong trồng trọt → `sgk-lib/cnnn/10/bai-24/hinh-24.6-2.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B25 — Hình 25.1: Một số loại giá thể trồng cây không dùng đất → `sgk-lib/cnnn/10/bai-25/hinh-25.1-3.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B25 — Hình 25.2: Mô hình trồng rau thuỷ canh → `sgk-lib/cnnn/10/bai-25/hinh-25.1-2.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B25 — Hình 25.3: Sơ đồ hệ thống thuỷ canh không hồi lưu → `sgk-lib/cnnn/10/bai-25/hinh-25.3.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B25 — Hình 25.4: Sơ đồ hệ thống thuỷ canh hồi lưu → `sgk-lib/cnnn/10/bai-25/hinh-25.3-3.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B25 — Hình 25.5: Phun sương dung dịch dinh dưỡng vào rễ cây trong hệ thống khí canh → `sgk-lib/cnnn/10/bai-25/hinh-25.6-4.png` — Sơ đồ phun sương dinh dưỡng vào rễ lơ lửng, khớp mô tả Hình 25.5.
- CNNN10_B25 — Hình 25.6: Sơ đồ cấu tạo hệ thống khí canh → `sgk-lib/cnnn/10/bai-25/hinh-25.6-2.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B25 — Hình 25.7: Sơ đồ nguyên lí hoạt động của hệ thống khí canh → `sgk-lib/cnnn/10/bai-25/hinh-25.6.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B26 — Hình 26.1: Các nguyên nhân gây ô nhiễm môi trường trong trồng trọt → `sgk-lib/cnnn/10/bai-26/hinh-26.1.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B26 — Hình 26.2: Một số ảnh hưởng của ô nhiễm môi trường trong trồng trọt → `sgk-lib/cnnn/10/bai-26/hinh-26.2-2.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B27 — Hình 27.2: Quy trình sản xuất phân bón hữu cơ vi sinh từ chất thải trồng trọt → `sgk-lib/cnnn/10/bai-27/hinh-27.2-4.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B27 — Hình 27.3: Quy trình sản xuất thức ăn ủ chua cho trâu, bò từ chất thải trồng trọt → `sgk-lib/cnnn/10/bai-27/hinh-27.3-2.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B28 — Hình 28.1: Xử lí rơm, rạ bằng nước vôi (Bước 1) → `sgk-lib/cnnn/10/bai-28/hinh-x02.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B28 — Hình 28.2: Đóng mô và cấy giống (Bước 2) → `sgk-lib/cnnn/10/bai-28/hinh-x05.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B28 — Hình 28.3: Chăm sóc mô nấm (Bước 3) → `sgk-lib/cnnn/10/bai-28/hinh-x04.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B28 — Hình 28.4: Nấm rơm đạt tiêu chuẩn thu hoạch (Bước 4) → `sgk-lib/cnnn/10/bai-28/hinh-x03.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN10_B28 — Ảnh minh hoạ: Nấm rơm mọc trên mô nấm (không có số hiệu trong SGK) → `sgk-lib/cnnn/10/bai-28/hinh-x01.png` — Ảnh thật trên sheet khớp số hiệu/mô tả thẻ, bản đầy đủ có chú thích hoặc nhãn a/b/c (không lấy bản câm/đánh số).
- CNNN11_B01 — Hình 1.1: Một số vai trò của chăn nuôi → `sgk-lib/cnnn/11/bai-1/hinh-x09.png` — Bản đầy đủ a–d: thịt treo, thực phẩm thịt/trứng/sữa, da thuộc, phân ủ; bản đánh số 1–4 là hinh-x07.png.
- CNNN11_B01 — Hình 1.2: Bò mẹ cho phôi và các bê con được tạo ra nhờ công nghệ cấy truyền phôi → `sgk-lib/cnnn/11/bai-1/hinh-x02.png` — Chú thích trong ảnh đúng Hình 1.2 bò mẹ cho phôi và bê con cấy truyền phôi.
- CNNN11_B01 — Hình 1.3: Một số ứng dụng công nghệ cao trong nuôi dưỡng, chăm sóc vật nuôi → `sgk-lib/cnnn/11/bai-1/hinh-x08.jpg` — Bản đầy đủ a–d ứng dụng công nghệ cao: nuôi lợn, chải bò tự động, băng chuyền trứng, vắt sữa; bản đánh số 1–4 là hinh-x01.jpg.
- CNNN11_B01 — Hình 1.4: Sơ đồ ứng dụng công nghệ biogas trong xử lí chất thải chăn nuôi → `sgk-lib/cnnn/11/bai-1/hinh-x04.png` — Bản đầy đủ chữ sơ đồ biogas (hầm biogas, bồn khí, máy phát điện); bản câm đánh số 1–6 là hinh-x06.png.
- CNNN11_B01 — Bảng 1.1: Mục tiêu sản lượng thịt, trứng, sữa bình quân đầu người của Việt Nam đến năm 2030 → `sgk-lib/cnnn/11/bai-1/hinh-x03.png` — Bảng đầy đủ số liệu thịt/trứng/sữa 2025–2030; bản câm trống số là hinh-x05.png.
- CNNN11_B02 — Hình 2.1: Một số vật nuôi theo mục đích sử dụng → `sgk-lib/cnnn/11/bai-2/hinh-x01.png` — Bản đầy đủ a–c: bò lấy sữa, chó làm cảnh, chuột bạch nghiên cứu; bản đánh số 1–3 là hinh-x12.png.
- CNNN11_B02 — Hình 2.2: Một số giống vật nuôi ngoại nhập → `sgk-lib/cnnn/11/bai-2/hinh-x08.png` — Bản đầy đủ a–c giống ngoại nhập: Bò Red Sindhi, Dê Boer, Gà Plymouth; bản đánh số 1–3 là hinh-x03.png.
- CNNN11_B02 — Hình 2.3: Một số giống vật nuôi bản địa → `sgk-lib/cnnn/11/bai-2/hinh-x10.png` — Bản đầy đủ a–d giống bản địa: Gà Hồ, Vịt cỏ, Lợn Ba Xuyên, Cừu Phan Rang; bản đánh số 1–4 là hinh-x11.png.
- CNNN11_B02 — Hình 2.4: Nuôi vịt chạy đồng → `sgk-lib/cnnn/11/bai-2/hinh-x02.png` — Ảnh đàn vịt trên đồng/ruộng ngập nước, đúng nuôi vịt chạy đồng.
- CNNN11_B02 — Hình 2.5: Chăn nuôi công nghiệp → `sgk-lib/cnnn/11/bai-2/hinh-x05.png` — Bản đầy đủ a–b chăn nuôi công nghiệp gà đẻ trứng và lợn thịt; bản đánh số 1–2 là hinh-x06.png.
- CNNN11_B02 — Hình 2.6: Chăn nuôi bán công nghiệp → `sgk-lib/cnnn/11/bai-2/hinh-x04.png` — Bản đầy đủ a–b chăn nuôi bán công nghiệp bò và vịt; bản đánh số 1–2 là hinh-x07.png.
- CNNN11_B02 — Hình 2.7: Đặc điểm cơ bản của chăn nuôi bền vững → `sgk-lib/cnnn/11/bai-2/hinh-x09.png` — Bản đầy đủ chữ sơ đồ đặc điểm chăn nuôi bền vững; bản câm đánh số 1–4 là hinh-x13.png.
- CNNN11_B03 — Hình 3.1: Một số giống gà → `sgk-lib/cnnn/11/bai-3/hinh-3.2-8.png` — Bản đầy đủ a–d: Gà Ri, Gà Đông Tảo, Gà Chọi, Gà Ác (tên file ghi 3.2 nhưng ảnh thật là Hình 3.1); bản đánh số 1–4 là hinh-3.2-7.png.
- CNNN11_B03 — Hình 3.2: Điều kiện để công nhận giống vật nuôi → `sgk-lib/cnnn/11/bai-3/hinh-3.2-5.png` — Bản đầy đủ chữ sơ đồ 5 điều kiện công nhận giống; bản câm đánh số 1–5 là hinh-3.2-6.png.
- CNNN11_B03 — Bảng 3.1: Khả năng sản xuất trứng của một số giống gà → `sgk-lib/cnnn/11/bai-3/hinh-3.2.png` — Tiêu đề trong ảnh Bảng 3.1, đầy đủ năng suất trứng 4 giống gà; bản câm trống năng suất là hinh-3.2-2.png.
- CNNN11_B03 — Bảng 3.2: Chất lượng sản phẩm chăn nuôi của một số giống vật nuôi → `sgk-lib/cnnn/11/bai-3/hinh-3.2-4.png` — Tiêu đề trong ảnh Bảng 3.2, đầy đủ chất lượng sản phẩm; bản câm trống cột chất lượng là hinh-3.2-3.png.
- CNNN11_B04 — Hình 4.1: Ngoại hình bò hướng thịt và bò hướng sữa → `sgk-lib/cnnn/11/bai-4/hinh-4.1-6.png` — Bản a–b hai bò ngoại hình hướng thịt/hướng sữa; bản đánh số 1–2 là hinh-4.1-3.png.
- CNNN11_B04 — Bảng 4.1: Khả năng sản xuất của một số giống vật nuôi tại Việt Nam → `sgk-lib/cnnn/11/bai-4/hinh-4.1-2.png` — Tiêu đề trong ảnh Bảng 4.1, đầy đủ khả năng sản xuất; bản câm trống cột khả năng sản xuất là hinh-4.1-8.png.
- CNNN11_B04 — Hình 4.2: Các bước của chọn lọc hàng loạt → `sgk-lib/cnnn/11/bai-4/hinh-4.1-5.png` — Chú thích trong ảnh Hình 4.2, đầy đủ 3 bước chọn lọc hàng loạt; bản câm đánh số 1–3 là hinh-4.1-7.png.
- CNNN11_B04 — Hình 4.3: Các bước của chọn lọc cá thể → `sgk-lib/cnnn/11/bai-4/hinh-4.1.png` — Chú thích trong ảnh Hình 4.3, đầy đủ 3 bước chọn lọc cá thể (tên file ghi 4.1 nhưng ảnh thật là 4.3); bản câm đánh số 1–3 là hinh-4.1-4.png.
- CNNN11_B05 — Hình 5.1: Nhân giống thuần chủng → `sgk-lib/cnnn/11/bai-5/hinh-5.1.png` — Bản đầy đủ: Lợn Móng Cái × Lợn Móng Cái, Gà Ri × Gà Ri; bản câm đánh số 1–4 là hinh-5.1-2.png.
- CNNN11_B05 — Hình 5.3: Sơ đồ lai giống vật nuôi → `sgk-lib/cnnn/11/bai-5/hinh-5.3-4.png` — Bản đầy đủ sơ đồ lai: Lợn Yorkshire × Móng Cái → lợn lai F1, Bò Holstein Friesian × Bò Vàng → bò lai F1; bản câm đánh số 1–4 là hinh-5.3-7.png.
- CNNN11_B05 — Hình 5.4: Lai kinh tế đơn giản và lai kinh tế phức tạp → `sgk-lib/cnnn/11/bai-5/hinh-5.3-3.png` — Bản đầy đủ a) lai kinh tế đơn giản 2 giống, b) lai kinh tế phức tạp 3 giống; bản đánh số 1–2 là hinh-5.3-2.png.
- CNNN11_B05 — Hình 5.6: Sơ đồ lai cải tạo → `sgk-lib/cnnn/11/bai-5/hinh-5.3-5.png` — Chú thích trong ảnh Hình 5.6 sơ đồ lai cải tạo (giống địa phương A × giống cao sản B, F1–F3 tự giao).
- CNNN11_B06 — Hình 6.1: Cấy truyền phôi ở bò → `sgk-lib/cnnn/11/bai-6/hinh-6.1-2.png` — Bản đầy đủ 11 bước cấy truyền phôi ở bò; bản câm đánh số là hinh-6.1.png.
- CNNN11_B06 — Hình 6.2: Các bước xác định giới tính phôi → `sgk-lib/cnnn/11/bai-6/hinh-6.2.png` — Bản đầy đủ 5 bước xác định giới tính phôi (lấy mẫu phôi, tách DNA, PCR, điện di, đối chiếu); bản câm đánh số 1–5 là hinh-6.2-2.png.
- CNNN11_B06 — Hình 6.4: Sơ đồ ứng dụng chỉ thị phân tử trong chọn giống → `sgk-lib/cnnn/11/bai-6/hinh-6.3.png` — Bản đầy đủ chỉ thị phân tử: tách DNA, khuếch đại gene, điện di PCR, phân tích gene chỉ thị (tên file ghi 6.3 nhưng ảnh thật khớp Hình 6.4); bản câm đánh số 1–4 là hinh-6.3-2.png.
- CNNN11_B07 — Hình 7.1: Vai trò của thức ăn chăn nuôi → `sgk-lib/cnnn/11/bai-7/hinh-7.2-2.png` — Bản đầy đủ sơ đồ vai trò thức ăn chăn nuôi (năng lượng, dinh dưỡng sinh trưởng, tạo sản phẩm); bản câm đánh số 1–3 là hinh-7.2-7.png.
- CNNN11_B07 — Hình 7.2: Thành phần dinh dưỡng của thức ăn chăn nuôi → `sgk-lib/cnnn/11/bai-7/hinh-7.2-9.png` — Bản đầy đủ thành phần dinh dưỡng: nước, chất khô, chất vô cơ/hữu cơ, khoáng đa/vi lượng; bản câm đánh số 1–6 là hinh-7.2-10.png.
- CNNN11_B07 — Bảng 7.2: Vai trò của các nhóm thức ăn đối với vật nuôi → `sgk-lib/cnnn/11/bai-7/hinh-7.2-5.png` — Bảng đầy đủ nhóm thức ăn–vai trò–ví dụ; bản câm trống cột Vai trò là hinh-7.2-3.png.
- CNNN11_B07 — Sơ đồ Nhu cầu dinh dưỡng của vật nuôi → `sgk-lib/cnnn/11/bai-7/hinh-7.2-4.png` — Bản đầy đủ sơ đồ nhu cầu dinh dưỡng: nhu cầu duy trì và nhu cầu sản xuất; bản câm đánh số 1–2 là hinh-7.2-8.png.
- CNNN11_B08 — Hình 8.2: Các bước sản xuất thức ăn hỗn hợp hoàn chỉnh dạng bột → `sgk-lib/cnnn/11/bai-8/hinh-8.3-4.png` — Bản đầy đủ 4 bước sản xuất dạng bột (lựa chọn, làm sạch/sấy/nghiền, phối trộn, đóng bao; không ép viên); bản câm đánh số 1–4 là hinh-8.3-5.png.
- CNNN11_B08 — Hình 8.3: Các bước sản xuất thức ăn hỗn hợp hoàn chỉnh dạng viên → `sgk-lib/cnnn/11/bai-8/hinh-8.3.png` — Bản đầy đủ 6 bước sản xuất dạng viên (có làm ẩm/tăng nhiệt/ép viên, hạ nhiệt/làm khô, đóng bao); bản câm đánh số 1–6 là hinh-8.3-6.png.
- CNNN11_B08 — Hình 8.6: Các bước ủ rơm rạ với urê làm thức ăn cho trâu, bò → `sgk-lib/cnnn/11/bai-8/hinh-8.9-5.png` — Bản đầy đủ các bước ủ rơm với urê (rải rơm, bổ sung cám, tưới dung dịch urea, nén, phủ kín, kiểm tra); bản câm đánh số 1–6 là hinh-8.9.png.
- CNNN11_B08 — Hình 8.10: Các bước chế biến thức ăn chăn nuôi bằng công nghệ vi sinh → `sgk-lib/cnnn/11/bai-8/hinh-8.10-3.png` — Bản đầy đủ 5 bước chế biến bằng vi sinh (nguyên liệu giàu tinh bột, nghiền, trộn chế phẩm vi sinh, ủ, thu/đánh giá); bản câm đánh số là hinh-8.10-2.png/hinh-8.10-4.png.
- CNNN11_B09 — Hình 9.3: Các bước bảo quản thức ăn (rơm) cho trâu, bò bằng phương pháp kiềm hóa và làm khô → `sgk-lib/cnnn/11/bai-9/hinh-9.3-2.png` — Bản đầy đủ 5 bước kiềm hóa/làm khô rơm (ngâm nước vôi 1%, rửa, phơi sấy); bản câm đánh số 1–5 là hinh-9.3-3.png.
- CNNN11_B09 — Hình 9.5: Các bước bảo quản thức ăn chăn nuôi bằng silo → `sgk-lib/cnnn/11/bai-9/hinh-9.4-3.png` — Bản đầy đủ 5 bước bảo quản bằng silo (thu hoạch, phơi héo/cắt, lên men, đưa vào silo ủ chua, đánh giá); bản câm đánh số 1–5 là hinh-9.4.png.
- CNNN11_B09 — Ảnh: Thức ăn đóng bao xếp trên kệ trong kho bảo quản (mục II.1) → `sgk-lib/cnnn/11/bai-9/hinh-9.3-4.png` — Ảnh bao thức ăn xếp chồng trên pallet trong kho bảo quản.
- CNNN11_B09 — Ảnh: Kho silo bảo quản thức ăn chăn nuôi (mục II.3) → `sgk-lib/cnnn/11/bai-9/hinh-9.4-2.png` — Ảnh hệ thống kho silo kim loại bảo quản thức ăn chăn nuôi.
- CNNN11_B10 — Hình 10.1: Các bước chế biến thức ăn giàu tinh bột bằng phương pháp lên men → `sgk-lib/cnnn/11/bai-10/hinh-x03.png` — Bản đầy đủ 6 bước lên men thức ăn giàu tinh bột (chuẩn bị nguyên liệu/chế phẩm, phối trộn, làm ẩm, ủ, đánh giá).
- CNNN11_B10 — Hình 10.1 bản câm: Sáu ô đánh số để luyện điền thứ tự các bước lên men → `sgk-lib/cnnn/11/bai-10/hinh-10.1.png` — Bản câm 6 ô đánh số 1–6 của Hình 10.1, không chữ bước.
- CNNN11_B10 — Ảnh: Các bước ủ chua — Bước 1 Sơ chế nguyên liệu và Bước 2 Cân và phối trộn nguyên liệu → `sgk-lib/cnnn/11/bai-10/hinh-x02.png` — Bản đầy đủ Bước 1 sơ chế nguyên liệu và Bước 2 cân/phối trộn nguyên liệu ủ chua.
- CNNN11_B10 — Ảnh: Các bước ủ chua — Bước 3 Ủ và Bước 4 Sử dụng và bảo quản → `sgk-lib/cnnn/11/bai-10/hinh-x01.png` — Bản đầy đủ Bước 3 ủ và Bước 4 sử dụng/bảo quản thức ăn ủ chua.
- CNNN11_B11 — Hình 11.1 — ảnh a: Phun thuốc khử trùng, tiêu độc chuồng nuôi gà → `sgk-lib/cnnn/11/bai-11/hinh-x01.png` — Không có file cắt riêng ảnh a; bản ghép đầy đủ a–b, ảnh a bên trái là phun thuốc khử trùng chuồng gà.
- CNNN11_B11 — Hình 11.1 — ảnh b: Khu trang trại chăn nuôi theo quy hoạch, cách xa khu dân cư → `sgk-lib/cnnn/11/bai-11/hinh-x01.png` — Không có file cắt riêng ảnh b; bản ghép đầy đủ a–b, ảnh b bên phải là khu trang trại theo quy hoạch xa dân cư.
- CNNN11_B11 — Hình 11.1 bản đánh số 1–2: Luyện nhận diện hai biện pháp an toàn sinh học trong chăn nuôi → `sgk-lib/cnnn/11/bai-11/hinh-11.1.png` — Bản đánh số 1–2 của Hình 11.1 (1 phun khử trùng, 2 trang trại quy hoạch).
- CNNN11_B11 — Ảnh: Tiêm phòng vaccine cho đàn gà trong chuồng nuôi → `sgk-lib/cnnn/11/bai-11/hinh-x02.png` — Ảnh hai người tiêm phòng vaccine cho gà trong chuồng nuôi.
- CNNN11_B12 — Ảnh: Đàn lợn trong chuồng nuôi → `sgk-lib/cnnn/11/bai-12/hinh-x01.png` — Ảnh đầy đủ: đàn lợn trong chuồng
- CNNN11_B12 — Ảnh: Người mặc đồ bảo hộ tiêm phòng, điều trị cho lợn trong chuồng → `sgk-lib/cnnn/11/bai-12/hinh-x02.png` — Ảnh đầy đủ: người mặc đồ bảo hộ xanh tiêm/điều trị lợn
- CNNN11_B12 — Ảnh: Lợn có biểu hiện bệnh — tai đỏ sưng, da nổi mảng đỏ → `sgk-lib/cnnn/11/bai-12/hinh-x03.png` — Ảnh đầy đủ: lợn tai đỏ sưng, da mảng đỏ
- CNNN11_B13 — Hình 13.1: Gà có triệu chứng ngoẹo cổ khi bị bệnh Newcastle → `sgk-lib/cnnn/11/bai-13/hinh-x03.png` — Bản đầy đủ có chú thích Hình 13.1 gà ngoẹo cổ Newcastle
- CNNN11_B13 — Hình 13.2: Một số bệnh tích khi mắc bệnh cúm ở gà → `sgk-lib/cnnn/11/bai-13/hinh-x01.png` — Bản đầy đủ Hình 13.2, chú thích a–g bệnh tích cúm gà
- CNNN11_B13 — Hình 13.2 bản đánh số 1–6: Một số bệnh tích khi mắc bệnh cúm ở gà → `sgk-lib/cnnn/11/bai-13/hinh-13.2.png` — Bản đánh số 1–6 Hình 13.2 bệnh tích cúm gà
- CNNN11_B13 — Ảnh: Người mặc đồ bảo hộ tiêm phòng cho đàn gà trong chuồng → `sgk-lib/cnnn/11/bai-13/hinh-x02.png` — Ảnh đầy đủ: người bảo hộ tiêm phòng đàn gà
- CNNN11_B14 — Hình 14.1: Một số triệu chứng của bệnh lở mồm, long móng ở trâu, bò → `sgk-lib/cnnn/11/bai-14/hinh-x02.png` — Bản đầy đủ Hình 14.1, chú thích a) chảy nước mũi b) móng nứt
- CNNN11_B14 — Hình 14.1 bản đánh số 1–2: Một số triệu chứng của bệnh lở mồm, long móng ở trâu, bò → `sgk-lib/cnnn/11/bai-14/hinh-14.1.png` — Bản đánh số 1–2 Hình 14.1
- CNNN11_B14 — Ảnh: Người mặc đồ bảo hộ phun thuốc sát trùng chuồng bò sữa → `sgk-lib/cnnn/11/bai-14/hinh-x01.png` — Ảnh đầy đủ: người bảo hộ phun sát trùng chuồng bò sữa
- CNNN11_B15 — Hình 15.1: Sơ đồ sản xuất vaccine DNA tái tổ hợp → `sgk-lib/cnnn/11/bai-15/hinh-15.1.png` — Bản đầy đủ Hình 15.1 có nhãn sơ đồ vaccine DNA
- CNNN11_B15 — Hình 15.1 bản đánh số 1–9: Sơ đồ sản xuất vaccine DNA tái tổ hợp → `sgk-lib/cnnn/11/bai-15/hinh-15.1-2.png` — Bản đánh số 1–9/câm Hình 15.1
- CNNN11_B15 — Hình 15.3: Các bước phát hiện sớm virus H5N1 gây bệnh cúm ở gia cầm → `sgk-lib/cnnn/11/bai-15/hinh-15.3.png` — Bản đầy đủ Hình 15.3 có chữ các bước phát hiện H5N1
- CNNN11_B15 — Hình 15.3 bản đánh số 1–5: Các bước phát hiện sớm virus H5N1 gây bệnh cúm ở gia cầm → `sgk-lib/cnnn/11/bai-15/hinh-15.3-2.png` — Bản đánh số 1–5/câm Hình 15.3
- CNNN11_B16 — Hình 16.1: Chuồng kín nuôi lợn thịt → `sgk-lib/cnnn/11/bai-16/hinh-16.2-4.png` — Bản đầy đủ chú thích Hình 16.1 a–c chuồng kín lợn thịt (tên file lệch)
- CNNN11_B16 — Hình 16.1 bản đánh số 1–3: Chuồng kín nuôi lợn thịt → `sgk-lib/cnnn/11/bai-16/hinh-16.2-6.png` — Bản đánh số 1–3 Hình 16.1 chuồng kín lợn thịt
- CNNN11_B16 — Hình 16.2: Sơ đồ chuồng hở trong chăn nuôi gà thịt → `sgk-lib/cnnn/11/bai-16/hinh-16.2-5.png` — Bản đầy đủ sơ đồ mặt cắt chuồng hở, nhãn mái trên/mái dưới
- CNNN11_B16 — Hình 16.2 bản đánh số 1–3: Sơ đồ chuồng hở trong chăn nuôi gà thịt → `sgk-lib/cnnn/11/bai-16/hinh-16.2.png` — Bản đánh số 1–3/câm cùng sơ đồ mặt cắt chuồng hở
- CNNN11_B17 — Hình 17.7: Quy trình chế biến thức ăn bổ sung canxi → `sgk-lib/cnnn/11/bai-17/hinh-x06.png` — Bản đầy đủ Bước 1–4 chế biến thức ăn bổ sung canxi
- CNNN11_B17 — Hình 17.7 bản đánh số 1–4: Quy trình chế biến thức ăn bổ sung canxi → `sgk-lib/cnnn/11/bai-17/hinh-17.7.png` — Bản đánh số 1–4 quy trình bổ sung canxi
- CNNN11_B17 — Bảng 17.4: Tỉ lệ phối trộn thức ăn bổ sung canxi → `sgk-lib/cnnn/11/bai-17/hinh-x05.png` — Bảng đầy đủ tỉ lệ 80/10/10, cộng 100 (x02 là bản câm)
- CNNN11_B17 — Bảng lượng thức ăn/ngày của lợn thịt theo giai đoạn → `sgk-lib/cnnn/11/bai-17/hinh-x10.png` — Bảng đầy đủ lượng thức ăn/ngày lợn theo giai đoạn (x12 là bản câm)
- CNNN11_B18 — Hình 18.1: Trang trại chăn nuôi theo tiêu chuẩn VietGAP → `sgk-lib/cnnn/11/bai-18/hinh-18.1.png` — Ảnh đầy đủ trang trại VietGAP nhìn từ trên cao
- CNNN11_B18 — Hình 18.3: Mô hình xử lí chất thải trong chăn nuôi bò sữa → `sgk-lib/cnnn/11/bai-18/hinh-18.3-2.png` — Bản đầy đủ có nhãn mô hình xử lí chất thải bò sữa/biogas
- CNNN11_B18 — Hình 18.3 bản đánh số 1–8: Mô hình xử lí chất thải trong chăn nuôi bò sữa → `sgk-lib/cnnn/11/bai-18/hinh-18.3-3.png` — Bản đánh số 1–8/câm cùng mô hình
- CNNN11_B18 — Ảnh minh họa: Người mặc đồ bảo hộ kiểm tra đàn gà → `sgk-lib/cnnn/11/bai-18/hinh-18.3.png` — Ảnh đầy đủ người bảo hộ kiểm tra đàn gà (tên file lệch)
- CNNN11_B19 — Hình 19.1: Bốn công nghệ cao trong chăn nuôi → `sgk-lib/cnnn/11/bai-19/hinh-19.1-2.png` — Bản đầy đủ a–d bốn công nghệ chăn nuôi
- CNNN11_B19 — Hình 19.1 bản đánh số 1–4: Bốn công nghệ cao trong chăn nuôi → `sgk-lib/cnnn/11/bai-19/hinh-19.1.png` — Bản đánh số 1–4 cùng hình bốn công nghệ
- CNNN11_B19 — Hình 19.2: Mô hình chăn nuôi lợn gắn chip → `sgk-lib/cnnn/11/bai-19/hinh-19.2.png` — Bản đầy đủ a) chuồng lợn gắn chip b) chip ở tai
- CNNN11_B19 — Hình 19.7: Hệ thống thu gom, phân loại trứng tự động → `sgk-lib/cnnn/11/bai-19/hinh-19.7.png` — Ảnh đầy đủ hệ thống thu gom/phân loại trứng tự động
- CNNN11_B20 — Hình 20.1: Các bước bảo quản sữa tươi từ trang trại đến cơ sở chế biến sữa → `sgk-lib/cnnn/11/bai-20/hinh-20.1.png` — Bản đầy đủ Lọc–Làm lạnh–Vận chuyển sữa (20.5.png là bản câm cùng sơ đồ)
- CNNN11_B20 — Hình 20.4: Bảo quản sữa tươi bằng phương pháp thanh trùng → `sgk-lib/cnnn/11/bai-20/hinh-20.1-2.png` — Bản đầy đủ thanh trùng 70–75°C (tên file lệch; bản câm là 20.5-4)
- CNNN11_B20 — Hình 20.5: Bảo quản sữa tươi bằng phương pháp tiệt trùng → `sgk-lib/cnnn/11/bai-20/hinh-20.1-3.png` — Bản đầy đủ tiệt trùng 125–140°C (tên file lệch; bản câm là 20.5-5)
- CNNN11_B20 — Hình 20.6: Các bước sản xuất thịt hộp → `sgk-lib/cnnn/11/bai-20/hinh-20.6-3.png` — Bản đầy đủ 5 bước sản xuất thịt hộp (20.6.png là bản câm)
- CNNN11_B21 — Hình 21.1: Môi trường nước bị ô nhiễm do chất thải chăn nuôi → `sgk-lib/cnnn/11/bai-21/hinh-x04.png` — Ảnh ống xả thải, chú thích cắt '...1. Môi trường nước bị ô nhiễm do chất thải...'
- CNNN11_B21 — Bảng 21.1: Diện tích chuồng nuôi và nơi vận động tối thiểu theo loại vật nuôi → `sgk-lib/cnnn/11/bai-21/hinh-x01.png` — Bảng đầy đủ diện tích chuồng/nơi vận động (x03 là bản câm)
- CNNN11_B21 — Sơ đồ quy hoạch khu chăn nuôi trong trang trại → `sgk-lib/cnnn/11/bai-21/hinh-x05.png` — Sơ đồ quy hoạch: lối vào, khu cách li, khu chăn nuôi, khu xử lí chất thải
- CNNN11_B21 — Ảnh chuồng nuôi lợn tập trung trong nhà → `sgk-lib/cnnn/11/bai-21/hinh-x02.png` — Ảnh đầy đủ chuồng lợn tập trung trong nhà
- CNNN11_B22 — Hình 22.1: Sơ đồ hệ thống khí sinh học và hố sinh học → `sgk-lib/cnnn/11/bai-22/hinh-22.1-4.png` — Bản đầy đủ có nhãn hệ thống biogas/hồ sinh học
- CNNN11_B22 — Hình 22.1 bản đánh số: Các khâu của hệ thống khí sinh học → `sgk-lib/cnnn/11/bai-22/hinh-22.1-3.png` — Bản đánh số/câm cùng sơ đồ khí sinh học
- CNNN11_B22 — Ảnh đống ủ phân compost trong nhà ủ có mái che → `sgk-lib/cnnn/11/bai-22/hinh-22.1.png` — Ảnh đầy đủ đống ủ compost trong nhà có mái che (tên file lệch)
- CNNN11_B22 — Ảnh tường lọc sinh học xử lí khí thải chuồng nuôi công nghiệp → `sgk-lib/cnnn/11/bai-22/hinh-22.1-2.png` — Ảnh đầy đủ tường lọc sinh học khí thải chuồng (tên file lệch)
- CNNN12_B01 — Hình 1.1: Vai trò của rừng với môi trường → `sgk-lib/cnnn/12/bai-1/hinh-1.1-2.png` — Bản đầy đủ có chữ: điều tiết nước, giảm lũ/xói mòn, O2/CO2; tên file lệch, bản đánh số là hinh-1.1.png.
- CNNN12_B01 — Hình 1.1 bản đánh số: Điều tiết nước và chống xói mòn → `sgk-lib/cnnn/12/bai-1/hinh-1.1.png` — Bản đánh số 1-2, bỏ chữ điều tiết nước/giảm xói mòn; tên file không có hậu tố nhưng ảnh là bản đánh số.
- CNNN12_B01 — Hình 1.2: Gỗ, mật ong rừng và sâm Ngọc Linh → `sgk-lib/cnnn/12/bai-1/hinh-1.2-2.jpg` — Bản đầy đủ a) Gỗ b) Mật ong rừng c) Sâm Ngọc Linh.
- CNNN12_B01 — Hình 1.2 bản đánh số: Ba sản phẩm tiêu biểu của rừng → `sgk-lib/cnnn/12/bai-1/hinh-1.2.jpg` — Bản đánh số 1-3 dưới gỗ/mật ong/sâm, không còn nhãn a/b/c.
- CNNN12_B02 — Hình 2.1: Chế biến lâm sản → `sgk-lib/cnnn/12/bai-2/hinh-2.1.png` — Bản đầy đủ: xưởng chế biến gỗ/lâm sản.
- CNNN12_B02 — Hình 2.2: Bốn nguyên nhân làm suy thoái tài nguyên rừng → `sgk-lib/cnnn/12/bai-2/hinh-2.2-2.jpg` — Bản đầy đủ a-d: đốt nương, canh tác đồi dốc, khai thác cạn kiệt, cháy rừng.
- CNNN12_B02 — Hình 2.2 bản đánh số: Bốn nguyên nhân suy thoái rừng → `sgk-lib/cnnn/12/bai-2/hinh-2.2.jpg` — Bản đánh số 1-4 của bốn nguyên nhân suy thoái; tên file gốc nhưng ảnh là bản đánh số.
- CNNN12_B02 — Hình 2.3: Một số giải pháp khắc phục suy thoái tài nguyên rừng → `sgk-lib/cnnn/12/bai-2/hinh-2.2-3.jpg` — Bản đầy đủ Hình 2.3: a) Khu bảo tồn Pù Luông b) Vườn Quốc gia U Minh Thượng; tên file mang số 2.2, bản đánh số là hinh-2.2-4.jpg.
- CNNN12_B03 — Hình 3.1: Chăm sóc rừng → `sgk-lib/cnnn/12/bai-3/hinh-3.2.png` — Ảnh chăm sóc rừng (người tỉa/chăm cây non); tên file mang số 3.2 nhưng nội dung là Hình 3.1.
- CNNN12_B03 — Hình 3.2: Vai trò của trồng rừng → `sgk-lib/cnnn/12/bai-3/hinh-3.2.jpg` — Bản đầy đủ a-d vai trò trồng rừng.
- CNNN12_B03 — Hình 3.2 bản đánh số: Vai trò của trồng rừng → `sgk-lib/cnnn/12/bai-3/hinh-3.2-2.jpg` — Bản đánh số 1-4 của Hình 3.2.
- CNNN12_B04 — Hình 4.1: Quá trình sinh trưởng của cây rừng → `sgk-lib/cnnn/12/bai-4/hinh-4.1.png` — Bản đầy đủ: cây từ mầm đến cây trưởng thành.
- CNNN12_B04 — Hình 4.2: Các giai đoạn sinh trưởng, phát triển của cây rừng → `sgk-lib/cnnn/12/bai-4/hinh-4.2-2.jpg` — Bản đầy đủ a-d các giai đoạn sinh trưởng, phát triển.
- CNNN12_B04 — Hình 4.2 bản đánh số: Các giai đoạn sinh trưởng, phát triển của cây rừng → `sgk-lib/cnnn/12/bai-4/hinh-4.2.jpg` — Bản đánh số 1-4; tên file gốc nhưng ảnh là bản đánh số.
- CNNN12_B05 — Hình 5.1: Chăm sóc rừng trồng → `sgk-lib/cnnn/12/bai-5/hinh-5.1.png` — Hình 5.1 đầy đủ: hai người chăm sóc rừng trồng; đã xác nhận.
- CNNN12_B05 — Bảng 5.1: Thời vụ trồng rừng ở nước ta → `sgk-lib/cnnn/12/bai-5/hinh-5.2.png` — Bảng 5.1 bản đầy đủ: Miền Bắc mùa xuân/xuân hè tháng 2-7, Miền Trung mùa mưa tháng 9-12, Miền Nam mùa mưa tháng 5-11; tên file mang số 5.2 nhưng ảnh là Bảng 5.1.
- CNNN12_B05 — Bảng 5.1 bản câm: Thời vụ trồng rừng ở nước ta → `sgk-lib/cnnn/12/bai-5/hinh-5.1-2.png` — Bảng 5.1 bản câm/đánh số 1-3 ở cột Thời vụ trồng, còn khu vực và lí do.
- CNNN12_B05 — Hình 5.2: Các biện pháp chăm sóc rừng → `sgk-lib/cnnn/12/bai-5/hinh-5.2-2.jpg` — Hình 5.2 bản đầy đủ a-d: bón phân, tỉa cành, tưới nước, xới/vun đất; bản đánh số 1-4 là hinh-5.2.jpg.
- CNNN12_B06 — Hình 6.1: Tuyên truyền bảo vệ rừng → `sgk-lib/cnnn/12/bai-6/hinh-6.1.png` — Bản đầy đủ: kiểm lâm tuyên truyền với người dân ở bìa rừng.
- CNNN12_B06 — Hình 6.2: Diện tích rừng trồng giai đoạn 2007–2022 → `sgk-lib/cnnn/12/bai-6/hinh-6.2.png` — Bản đầy đủ biểu đồ diện tích rừng trồng 2007-2022: Tổng diện tích, Đặc dụng, Phòng hộ, Sản xuất.
- CNNN12_B07 — Hình 7.1: Khai thác tài nguyên rừng → `sgk-lib/cnnn/12/bai-7/hinh-7.1.png` — Bản đầy đủ: máy khai thác gỗ trong rừng.
- CNNN12_B07 — Hình 7.2: Bốn biện pháp bảo vệ rừng → `sgk-lib/cnnn/12/bai-7/hinh-7.2-2.jpg` — Bản đầy đủ a-d bốn biện pháp bảo vệ rừng; bản đánh số 1-4 là hinh-7.2.jpg.
- CNNN12_B07 — Hình 7.3: Ba phương thức khai thác rừng → `sgk-lib/cnnn/12/bai-7/hinh-7.3.png` — Bản đầy đủ a-c ba phương thức khai thác; bản đánh số 1-3 là hinh-7.3-2.png.
- CNNN12_B08 — Hình 8.1: Chế biến thuỷ sản → `sgk-lib/cnnn/12/bai-8/hinh-8.1.png` — Bản đầy đủ: công nhân chế biến thuỷ sản.
- CNNN12_B08 — Hình 8.2: Bốn vai trò của thuỷ sản → `sgk-lib/cnnn/12/bai-8/hinh-8.2.jpg` — Bản đầy đủ a-d bốn vai trò thuỷ sản.
- CNNN12_B08 — Hình 8.2 bản đánh số 1–4 → `sgk-lib/cnnn/12/bai-8/hinh-8.2-2.jpg` — Bản đánh số 1-4 của Hình 8.2.
- CNNN12_B09 — Hình 9.1: Nuôi thuỷ sản thâm canh → `sgk-lib/cnnn/12/bai-9/hinh-9.1.png` — Bản đầy đủ: ao nuôi thâm canh có quạt/sục khí.
- CNNN12_B09 — Hình 9.2 và Hình 9.3: Cá diếc và cá hồi vân → `sgk-lib/cnnn/12/bai-9/hinh-9.4-4.png` — Bản đầy đủ, chú thích trong ảnh ghi Hình 9.2 Cá diếc và Hình 9.3 Cá hồi vân; tên file mang số 9.4, bản đánh số 1-2 là hinh-9.4-3.png.
- CNNN12_B09 — Hình 9.4: Sáu loài thuỷ sản → `sgk-lib/cnnn/12/bai-9/hinh-9.4-2.jpg` — Bản đầy đủ a-g sáu loài: cá chép, cua, ốc nhồi, rong sun, ba ba, ếch; tên file có hậu tố -2.
- CNNN12_B09 — Hình 9.4 bản đánh số 1–6 → `sgk-lib/cnnn/12/bai-9/hinh-9.4.jpg` — Bản đánh số 1-6 của sáu loài Hình 9.4, không còn nhãn tên loài.
- CNNN12_B10 — Hình 10.1: Môi trường nước ao nuôi thuỷ sản → `sgk-lib/cnnn/12/bai-10/hinh-10.1-5.png` — Ảnh ao nuôi có máy quạt nước, khung mở đầu; khớp Hình 10.1 môi trường nước ao nuôi.
- CNNN12_B10 — Một số loài thực vật thuỷ sinh: Bèo tây, rong đuôi chồn, súng → `sgk-lib/cnnn/12/bai-10/hinh-10.1.jpg` — Bản đầy đủ chú thích a) Bèo tây b) Rong đuôi chồn c) Súng.
- CNNN12_B10 — Sinh vật phù du: Thực vật phù du và động vật phù du → `sgk-lib/cnnn/12/bai-10/hinh-10.1-10.png` — Bản đầy đủ a) Thực vật phù du b) Động vật phù du.
- CNNN12_B10 — Màu nước ao nuôi: Vàng nâu và xanh lục → `sgk-lib/cnnn/12/bai-10/hinh-10.1-9.png` — Bản đầy đủ a/b hai màu nước vàng nâu và xanh lục (bản đánh số là hinh-10.1-8.png).
- CNNN12_B11 — Sơ đồ bốn vai trò của việc quản lí môi trường nuôi thuỷ sản → `sgk-lib/cnnn/12/bai-11/hinh-11.1-8.png` — Sơ đồ đầy đủ bốn vai trò quanh ô Quản lí môi trường nuôi thuỷ sản (bản đánh số 1-4 là hinh-11.1-3.png).
- CNNN12_B11 — Thiết bị đo độ mặn, độ pH và hàm lượng oxygen hoà tan; ca nhựa; cốc đong → `sgk-lib/cnnn/12/bai-11/hinh-11.1-6.png` — Bản đầy đủ chú thích a) Thiết bị đo độ mặn, pH, oxygen hoà tan b) Ca nhựa c) Cốc đong.
- CNNN12_B11 — Các bước xác định độ mặn, độ pH và hàm lượng oxygen hoà tan của nước → `sgk-lib/cnnn/12/bai-11/hinh-11.1.jpg` — Bản đầy đủ Bước 1-3 khởi động/đo/đọc kết quả kèm ảnh thiết bị (bản câm là hinh-11.1.png).
- CNNN12_B11 — Hình 11.5: Các bước xác định sinh vật phù du trong nước → `sgk-lib/cnnn/12/bai-11/hinh-11.1-4.png` — Caption trong ảnh: Hình 11.5. Các bước xác định sinh vật phù du trong nước, đầy đủ 3 bước.
- CNNN12_B12 — Thực vật thuỷ sinh xử lí môi trường nuôi thuỷ sản → `sgk-lib/cnnn/12/bai-12/hinh-12.1.png` — Ảnh thực vật thuỷ sinh dưới nước, khung mở đầu.
- CNNN12_B12 — Sơ đồ bốn bước xử lí nước trước khi nuôi thuỷ sản → `sgk-lib/cnnn/12/bai-12/hinh-12.3.jpg` — Sơ đồ đầy đủ 4 bước: Lắng lọc, Diệt tạp khử khuẩn, Khử hoá chất, Bón phân gây màu.
- CNNN12_B12 — Hình 12.3: Các bước xử lí nước trước khi nuôi tôm → `sgk-lib/cnnn/12/bai-12/hinh-12.3-2.jpg` — Caption trong ảnh: Hình 12.3. Các bước xử lí nước trước khi nuôi tôm, đầy đủ 5 bước.
- CNNN12_B12 — Sơ đồ chuyển hoá khí độc ammonia thành nitrate trong ao nuôi → `sgk-lib/cnnn/12/bai-12/hinh-12.3.png` — Sơ đồ đầy đủ nhãn ammonia, nitrite, nitrate và vi khuẩn Nitrosomonas/Nitrobacter (bản đánh số là hinh-12.3-2.png).
- CNNN12_B13 — Hình 13.1: Cá giống → `sgk-lib/cnnn/12/bai-13/hinh-x01.png` — Ảnh ao/bể đầy cá giống nhỏ, khung mở đầu; khớp Hình 13.1 Cá giống.
- CNNN12_B13 — Hình 13.2: Cá rô phi giống, cá tra giống và tôm giống → `sgk-lib/cnnn/12/bai-13/hinh-13.2.jpg` — Bản đầy đủ chú thích a) Cá rô phi giống b) Cá tra giống c) Tôm giống.
- CNNN12_B13 — Bảng 13.1: Thành phần dinh dưỡng trong 100 g phần ăn được của một số loài thuỷ sản → `sgk-lib/cnnn/12/bai-13/hinh-13.2.png` — Bảng đầy đủ số liệu thành phần dinh dưỡng trong 100 g phần ăn được (bản câm trống số là hinh-13.2-2.png).
- CNNN12_B13 — Hình 13.2 bản đánh số 1–2–3: Nhận biết cá rô phi giống, cá tra giống và tôm giống → `sgk-lib/cnnn/12/bai-13/hinh-13.2-2.jpg` — Bản đánh số 1-2-3 trên cùng ba ảnh cá rô phi giống, cá tra giống, tôm giống.
- CNNN12_B14 — Hình 14.1: Hoạt động sinh sản của cá → `sgk-lib/cnnn/12/bai-14/hinh-14.1-4.png` — Tranh cá đẻ trứng dưới lá sen, khớp hoạt động sinh sản của cá.
- CNNN12_B14 — Hình 14.2: Cá ghép đôi trong mùa sinh sản → `sgk-lib/cnnn/12/bai-14/hinh-14.1-11.png` — Ảnh hai cá ghép đôi; khớp Hình 14.2 (ảnh có lẫn dòng chữ trang sách ở trên).
- CNNN12_B14 — Các loại bể ương tôm giống bản đánh số 1–2–3: Bể xi măng, bể composite, bể lót bạt → `sgk-lib/cnnn/12/bai-14/hinh-14.1-14.png` — Bản đánh số 1-2-3 ba loại bể ương (bản đầy đủ a) Bể xi măng b) Bể composite c) Bể lót bạt là hinh-14.1-2.png).
- CNNN12_B15 — Hình 15.1: Bảo quản tinh trùng trong nitrogen lỏng → `sgk-lib/cnnn/12/bai-15/hinh-15.1.png` — Hình vẽ ống tinh trùng và bình nitrogen lỏng, khớp Hình 15.1.
- CNNN12_B15 — Hình 15.2: Sơ đồ chọn giống tôm nhờ ứng dụng chỉ thị phân tử → `sgk-lib/cnnn/12/bai-15/hinh-15.1-2.png` — Sơ đồ a) chọn bằng quan sát hình thái b) chọn bằng chỉ thị phân tử ở tôm.
- CNNN12_B15 — Hình 15.3 bản đánh số một đến năm: Các bước tiêm HCG kích thích cá tra sinh sản → `sgk-lib/cnnn/12/bai-15/hinh-15.3.png` — Bản đánh số 1-5, caption Hình 15.3. Các bước tiêm HCG kích thích cá tra sinh sản (bản đầy đủ là hinh-15.3-3.png).
- CNNN12_B16 — Hình 16.1: Thức ăn viên cho cá → `sgk-lib/cnnn/12/bai-16/hinh-16.1.png` — Caption trong ảnh: Hình 16.1. Thức ăn viên cho cá.
- CNNN12_B16 — Hình 16.2 bản đánh số một đến bốn: Một số loại thức ăn thuỷ sản → `sgk-lib/cnnn/12/bai-16/hinh-16.3.jpg` — Bản đánh số 1-4: cỏ, cá tạp, giun quế, thức ăn viên (bản đầy đủ a-d là hinh-16.3-2.jpg).
- CNNN12_B16 — Hình 16.3 bản đánh số một đến sáu: Sơ đồ thành phần dinh dưỡng trong thức ăn thuỷ sản → `sgk-lib/cnnn/12/bai-16/hinh-16.3-3.png` — Bản đánh số 1-6 sơ đồ thành phần dinh dưỡng thức ăn (bản đầy đủ là hinh-16.3-6.png).
- CNNN12_B17 — Hình 17.1: Bảo quản thức ăn thuỷ sản → `sgk-lib/cnnn/12/bai-17/hinh-17.1.png` — Ảnh kho bảo quản có xe nâng, khung mở đầu; khớp Hình 17.1.
- CNNN12_B17 — Hình 17.2: Kho bảo quản thức ăn hỗn hợp → `sgk-lib/cnnn/12/bai-17/hinh-17.1-2.png` — Ảnh kho xếp chồng bao thức ăn hỗn hợp, khớp Hình 17.2.
- CNNN12_B17 — Hình 17.3 bản đánh số một đến hai: Chế biến thức ăn thủ công nuôi thuỷ sản → `sgk-lib/cnnn/12/bai-17/hinh-17.4-3.png` — Bản đánh số 1-2 máy băm cỏ và xay cá tạp chế biến thủ công (bản đầy đủ a/b là hinh-17.4.png).
- CNNN12_B17 — Hình 17.4 bản đánh số một đến năm: Sơ đồ các bước chế biến thức ăn công nghiệp → `sgk-lib/cnnn/12/bai-17/hinh-17.4-4.png` — Bản đánh số 1-5 sơ đồ các bước chế biến công nghiệp, chữ đã xoá (bản đầy đủ là hinh-17.4-5.png).
- CNNN12_B18 — Hình 18.1: Thức ăn thuỷ sản giàu lysine → `sgk-lib/cnnn/12/bai-18/hinh-18.1.png` — Ảnh viên thức ăn thuỷ sản giàu lysine, khớp Hình 18.1.
- CNNN12_B18 — Hình 18.2 bản đánh số một đến năm: Quy trình chế biến thức ăn giàu lysine từ phế phụ phẩm cá tra → `sgk-lib/cnnn/12/bai-18/hinh-18.2.png` — Bản đánh số 1-5 quy trình chế biến thức ăn giàu lysine từ phế phụ phẩm cá tra, chữ đã xoá (bản đầy đủ là hinh-18.2.jpg).
- CNNN12_B18 — Sơ đồ quy trình lên men khô đậu nành bản đánh số một đến năm → `sgk-lib/cnnn/12/bai-18/hinh-18.2-2.png` — Bản đánh số 1-5 sơ đồ lên men khô đậu nành, chữ đã xoá.
- CNNN12_B18 — Sơ đồ quy trình lên men khô đậu nành đầy đủ → `sgk-lib/cnnn/12/bai-18/hinh-18.2-2.jpg` — Bản đầy đủ 5 bước lên men khô đậu nành: nhân sinh khối, phối trộn, lên men, đánh giá, sấy khô đóng gói.
- CNNN12_B19 — Hình 19.1: Nuôi cá rô phi thương phẩm trong lồng → `sgk-lib/cnnn/12/bai-19/hinh-19.1-11.png` — Ảnh thật: lồng tròn nuôi cá trên hồ, khung bo góc mở đầu; các file cùng tên khác là bảng/ao/tôm/ngao.
- CNNN12_B19 — Bảng 19.1 bản câm: Yêu cầu chất lượng nước nơi đặt lồng → `sgk-lib/cnnn/12/bai-19/hinh-19.1.png` — Ảnh thật: Bảng 19.1 cột Giá trị giới hạn để trống (bản câm).
- CNNN12_B19 — Bảng 19.1 đầy đủ: Yêu cầu chất lượng nước nơi đặt lồng → `sgk-lib/cnnn/12/bai-19/hinh-19.1-15.png` — Ảnh thật: Bảng 19.1 đầy đủ giá trị giới hạn.
- CNNN12_B19 — Bảng 19.3 đầy đủ: Cỡ giống và mật độ thả ngao giống → `sgk-lib/cnnn/12/bai-19/hinh-19.1-12.png` — Ảnh thật: Bảng 19.3 đầy đủ cỡ giống và mật độ thả ngao.
- CNNN12_B20 — Hình 20.1: Nuôi thuỷ sản theo tiêu chuẩn VietGAP (quạt nước trên ao nuôi) → `sgk-lib/cnnn/12/bai-20/hinh-20.1.png` — Ảnh thật: quạt nước xanh trên ao nuôi.
- CNNN12_B20 — Hình 20.2 bản câm: Lợi ích của nuôi trồng thuỷ sản theo tiêu chuẩn VietGAP → `sgk-lib/cnnn/12/bai-20/hinh-20.2-3.png` — Ảnh thật: sơ đồ VietGAP 4 ô trống khoanh số 1-4 (bản câm).
- CNNN12_B20 — Hình 20.2 đầy đủ: Lợi ích của nuôi trồng thuỷ sản theo tiêu chuẩn VietGAP → `sgk-lib/cnnn/12/bai-20/hinh-20.2.jpg` — Ảnh thật: sơ đồ VietGAP đầy đủ 4 lợi ích.
- CNNN12_B20 — Ảnh ao nuôi lót bạt đang cấp nước: Chuẩn bị nơi nuôi theo tiêu chuẩn VietGAP → `sgk-lib/cnnn/12/bai-20/hinh-20.2.png` — Ảnh thật: ao lót bạt đen đang cấp nước.
- CNNN12_B21 — Hình 21.1: Hệ thống nuôi thuỷ sản tuần hoàn trong nhà (bể tròn màu xanh) → `sgk-lib/cnnn/12/bai-21/hinh-21.1.png` — Ảnh thật: bể tròn màu xanh trong nhà.
- CNNN12_B21 — Hình 21.2 bản câm: Thành phần và nguyên lí hoạt động của hệ thống nuôi thuỷ sản tuần hoàn → `sgk-lib/cnnn/12/bai-21/hinh-21.2-4.png` — Ảnh thật: sơ đồ tuần hoàn khoanh số đỏ 1-5, không nhãn (bản câm/đánh số).
- CNNN12_B21 — Hình 21.2 đầy đủ: Thành phần và nguyên lí hoạt động của hệ thống nuôi thuỷ sản tuần hoàn → `sgk-lib/cnnn/12/bai-21/hinh-21.2-2.png` — Ảnh thật: chú thích Hình 21.2 kèm ghi chú 1-5 đầy đủ.
- CNNN12_B21 — Sơ đồ công nghệ Biofloc trong nuôi thuỷ sản: Cá rô phi, vi khuẩn dị dưỡng và chu trình ni-tơ → `sgk-lib/cnnn/12/bai-21/hinh-21.2.png` — Ảnh thật: sơ đồ Biofloc đầy đủ nhãn cá rô phi, vi khuẩn dị dưỡng, NO2/NO3/N2.
- CNNN12_B22 — Hình 22.4 đầy đủ: Quy trình bảo quản cá ngừ đại dương bằng công nghệ nano UFB (sáu bước) → `sgk-lib/cnnn/12/bai-22/hinh-22.4.jpg` — Ảnh thật: quy trình nano UFB 6 bước đầy đủ chữ.
- CNNN12_B22 — Hình 22.4 bản câm: Quy trình bảo quản cá ngừ đại dương bằng công nghệ nano UFB (sáu ô khoanh số đỏ) → `sgk-lib/cnnn/12/bai-22/hinh-22.4-2.png` — Ảnh thật: 6 ô xanh trống khoanh số 1-6 (bản câm của quy trình 6 bước).
- CNNN12_B22 — Hình 22.9 đầy đủ: Các bước làm tôm chua (ba bước) → `sgk-lib/cnnn/12/bai-22/hinh-22.9-2.jpg` — Ảnh thật: 3 bước làm tôm chua đầy đủ chữ.
- CNNN12_B22 — Hình 22.6 đầy đủ: Các bước làm nước mắm truyền thống từ cá (bốn bước, ủ chượp sáu đến mười hai tháng) → `sgk-lib/cnnn/12/bai-22/hinh-22.9-3.jpg` — Ảnh thật: chú thích Hình 22.6, các bước làm nước mắm, ủ chượp 6-12 tháng.
- CNNN12_B23 — Hình 23.2 đầy đủ: Sơ đồ các nguồn lây nhiễm mầm bệnh vào ao nuôi (năm nguồn) → `sgk-lib/cnnn/12/bai-23/hinh-23.1-2.png` — Ảnh thật: sơ đồ 5 nguồn lây nhiễm đầy đủ nhãn quanh ao.
- CNNN12_B23 — Hình 23.2 bản câm: Sơ đồ các nguồn lây nhiễm mầm bệnh vào ao nuôi (năm ô khoanh số đỏ) → `sgk-lib/cnnn/12/bai-23/hinh-23.1-4.png` — Ảnh thật: cùng sơ đồ, 5 ô trống khoanh số 1-5 (bản câm).
- CNNN12_B23 — Hình 23.3: Một số bệnh thường gặp ở thủy sản (a) lở loét cá mú, (b) đốm trắng ba ba, (c) đốm đen tôm → `sgk-lib/cnnn/12/bai-23/hinh-23.1-3.png` — Ảnh thật: a) lở loét cá mú, b) đốm trắng ba ba, c) đốm đen tôm.
- CNNN12_B23 — Hình 23.1: Khử trùng ao nuôi (rải vôi cải tạo ao) → `sgk-lib/cnnn/12/bai-23/hinh-23.1.png` — Ảnh thật: ao rải vôi trắng cải tạo/khử trùng.
- CNNN12_B24 — Hình hai mươi bốn chấm một: Cá rô phi bị bệnh (Mở đầu, trang một trăm hai mươi hai) → `sgk-lib/cnnn/12/bai-24/hinh-24.1-2.png` — Ảnh thật: chú thích Hình 24.1 Cá rô phi bị bệnh.
- CNNN12_B24 — Hình hai mươi bốn chấm hai: Bệnh lồi mắt ở cá rô phi (ba ảnh: mắt lồi, xuất huyết mắt, giải phẫu nội tạng) → `sgk-lib/cnnn/12/bai-24/hinh-24.1-8.png` — Ảnh thật: ba ảnh cá rô phi lồi mắt/xuất huyết/giải phẫu nội tạng.
- CNNN12_B24 — Hình hai mươi bốn chấm ba: Liên cầu khuẩn gây bệnh lồi mắt ở cá rô phi → `sgk-lib/cnnn/12/bai-24/hinh-24.1-7.png` — Ảnh thật: vi khuẩn tím, chú thích Hình 24.3 Liên cầu khuẩn.
- CNNN12_B24 — Hình minh hoạ: Tiêm vắc-xin phòng bệnh hoại tử thần kinh cho cá biển → `sgk-lib/cnnn/12/bai-24/hinh-24.1-3.png` — Ảnh thật: tiêm vắc-xin cho cá, lọ VACCINE VNN.
- CNNN12_B25 — Hình hai mươi lăm chấm một: Nhân bản gen đích của tác nhân gây bệnh bằng kĩ thuật P C R (Mở đầu, trang một trăm hai mươi tám) → `sgk-lib/cnnn/12/bai-25/hinh-25.1.png` — Ảnh thật: phòng lab, tay đeo găng thao tác máy PCR.
- CNNN12_B25 — Hình hai mươi lăm chấm ba: Các bước phát hiện vi-rút gây bệnh đốm trắng trên tôm bằng kĩ thuật P C R (trang một trăm hai mươi chín) → `sgk-lib/cnnn/12/bai-25/hinh-25.3-6.png` — Ảnh thật: chú thích Hình 25.3 các bước phát hiện virus đốm trắng trên tôm bằng PCR.
- CNNN12_B25 — Hình minh hoạ: Kít chẩn đoán nhanh bệnh thuỷ sản (sáu bước, đọc kết quả sau mười lăm phút) → `sgk-lib/cnnn/12/bai-25/hinh-25.3.png` — Ảnh thật: kít chẩn đoán nhanh 6 bước đầy đủ, đọc kết quả sau 15 phút.
- CNNN12_B25 — Hình hai mươi lăm chấm tám: Các bước tạo chế phẩm men tỏi giàu a-li-xin phòng, trị bệnh thuỷ sản (trang một trăm ba mươi hai) → `sgk-lib/cnnn/12/bai-25/hinh-25.8-5.png` — Ảnh thật: sơ đồ men tỏi giàu allicin đầy đủ nguyên liệu và các bước.
- CNNN12_B26 — Hình hai mươi sáu chấm hai: Ý nghĩa của việc bảo vệ nguồn lợi thuỷ sản (trang một trăm ba mươi sáu) → `sgk-lib/cnnn/12/bai-26/hinh-26.2-2.png` — Ảnh thật: sơ đồ Bảo vệ nguồn lợi thuỷ sản đầy đủ 4 ý nghĩa.
- CNNN12_B26 — Hình hai mươi sáu chấm hai bản câm: Bốn ô trống khoanh số đỏ một, hai, ba, bốn để điền bốn ý nghĩa (trang một trăm ba mươi sáu) → `sgk-lib/cnnn/12/bai-26/hinh-26.2.png` — Ảnh thật: cùng sơ đồ, 4 ô trống khoanh số 1-4 (bản câm).
- CNNN12_B26 — Hình minh hoạ: Khu bảo tồn biển Bái Tử Long ở Quảng Ninh và Khu dự trữ sinh quyển ven biển và biển đảo Kiên Giang → `sgk-lib/cnnn/12/bai-26/hinh-26.2-5.png` — Ảnh thật: a) Khu bảo tồn biển Bái Tử Long - Quảng Ninh, b) Khu dự trữ sinh quyển Kiên Giang.
- CNNN12_B26 — Hình minh hoạ: Đàn cá dưới biển và nguồn lợi thuỷ sản đang suy giảm → `sgk-lib/cnnn/12/bai-26/hinh-26.2-3.png` — Ảnh thật: đàn cá dưới biển.
- CNNN12_B27 — Hình hai mươi bảy chấm hai: Ý nghĩa của việc khai thác nguồn lợi thuỷ sản (trang một trăm ba mươi tám) → `sgk-lib/cnnn/12/bai-27/hinh-27.2-2.png` — Ảnh thật: sơ đồ Khai thác nguồn lợi thuỷ sản đầy đủ 4 ý nghĩa.
- CNNN12_B27 — Hình hai mươi bảy chấm hai bản câm: Bốn ô trống khoanh số đỏ một, hai, ba, bốn để điền bốn ý nghĩa (trang một trăm ba mươi tám) → `sgk-lib/cnnn/12/bai-27/hinh-27.2-3.png` — Ảnh thật: cùng sơ đồ, 4 ô trống khoanh số 1-4 (bản câm).
- CNNN12_B27 — Hình hai mươi bảy chấm ba: Treo cờ Tổ quốc trên tàu khi khai thác thuỷ sản → `sgk-lib/cnnn/12/bai-27/hinh-27.2.png` — Ảnh thật: chú thích Hình 27.3 Treo cờ Tổ quốc trên tàu.
- CNNN12_B27 — Hình hai mươi bảy chấm một: Tàu cá khai thác thuỷ sản trên biển (trang một trăm ba mươi tám) → `sgk-lib/cnnn/12/bai-27/hinh-27.1.png` — Ảnh thật: tàu cá khai thác trên biển.
- SH10_B01 — Hình một chấm một: Dưa lưới được nhân giống số lượng lớn bằng biện pháp nuôi cấy mô (trang bảy và tám) → `sgk-lib/sinh/10/bai-1/hinh-x02.png` — Bản đầy đủ có chú thích
- SH10_B01 — Hình một chấm hai: Vi khuẩn Sê-oa-nen-la ô-nê-i-đen-xít có thể sản sinh năng lượng điện (trang tám) → `sgk-lib/sinh/10/bai-1/hinh-x01.png` — Bản đầy đủ có chú thích
- SH10_B01 — Hình một chấm ba: Giống ngô biến đổi gene en ka sáu mươi sáu bê tê có khả năng kháng sâu đục thân (trang mười) → `sgk-lib/sinh/10/bai-1/hinh-x03.png` — Bản đầy đủ có chú thích
- SH10_B02 — Hình hai chấm bốn: Sơ đồ tiến trình nghiên cứu khoa học (trang mười sáu) → `sgk-lib/sinh/10/bai-2/hinh-2.4-7.png` — Bản đầy đủ có chú thích
- SH10_B02 — Bảng quy định an toàn trong phòng thí nghiệm: năm quy tắc an toàn (trang mười ba) → `sgk-lib/sinh/10/bai-2/hinh-2.4-2.png` — Bản đầy đủ có chú thích
- SH10_B02 — Đồ thị tỉ lệ ung thư phổi theo số điếu thuốc lá hút mỗi ngày (trang mười lăm và mười sáu) → `sgk-lib/sinh/10/bai-2/hinh-2.4-6.png` — Bản đầy đủ có chú thích
- SH10_B03 — Hình ba chấm một đầy đủ: Các cấp độ tổ chức của thế giới sống từ nguyên tử đến sinh quyển (trang mười tám) → `sgk-lib/sinh/10/bai-3/hinh-3.1-3.jpg` — Bản đầy đủ có chú thích
- SH10_B03 — Hình ba chấm một bản đánh số một đến mười một: Điền tên các cấp độ tổ chức của thế giới sống (trang mười tám) → `sgk-lib/sinh/10/bai-3/hinh-3.1.jpg` — Bản câm/đánh số để điền
- SH10_B03 — Sơ đồ tóm tắt kiến thức của Phần Mở đầu đầy đủ: Bảy nhánh kiến thức Sinh học (cuối Phần Mở đầu) → `sgk-lib/sinh/10/bai-3/hinh-3.1-4.jpg` — Bản đầy đủ có chú thích
- SH10_B03 — Sơ đồ tóm tắt kiến thức của Phần Mở đầu bản đánh số một đến bảy: Điền tên bảy nhánh kiến thức → `sgk-lib/sinh/10/bai-3/hinh-3.1-2.jpg` — Bản câm/đánh số để điền
- SH10_B04 — Biểu đồ tròn đầy đủ: Hàm lượng các nguyên tố hoá học trong cơ thể người, ô-xy-gen chiếm sáu mươi lăm phần trăm → `sgk-lib/sinh/10/bai-4/hinh-x01.png` — Bản đầy đủ có chú thích
- SH10_B04 — Biểu đồ tròn bản đánh số một đến tám: Điền tên và hàm lượng các nguyên tố hoá học trong cơ thể người → `sgk-lib/sinh/10/bai-4/hinh-x03.png` — Bản câm/đánh số để điền
- SH10_B04 — Hình minh hoạ đầy đủ: Liên kết hi-đrô-gen, liên kết cộng hoá trị, nước đá và nước ở trạng thái lỏng → `sgk-lib/sinh/10/bai-4/hinh-x05.png` — Bản đầy đủ có chú thích
- SH10_B04 — Hình minh hoạ bản đánh số: Điền liên kết hi-đrô-gen, liên kết cộng hoá trị, nước đá và nước lỏng → `sgk-lib/sinh/10/bai-4/hinh-x02.png` — Bản câm/đánh số để điền
- SH10_B05 — Hình minh hoạ đầy đủ: Ba loại đường đơn sáu các-bon glu-cô-zơ, ga-lác-tô-zơ và fruc-tô-zơ → `sgk-lib/sinh/10/bai-5/hinh-x22.png` — Bản đầy đủ có chú thích
- SH10_B05 — Hình minh hoạ bản đánh số một đến ba: Điền tên glu-cô-zơ, ga-lác-tô-zơ và fruc-tô-zơ → `sgk-lib/sinh/10/bai-5/hinh-x05.png` — Bản câm/đánh số để điền
- SH10_B05 — Hình minh hoạ đầy đủ: Cấu trúc đê en a hai mạch xoắn kép, nu-clê-ô-tít và bốn ba-zơ a, tê, gờ, xê → `sgk-lib/sinh/10/bai-5/hinh-x06.png` — Bản đầy đủ có chú thích
- SH10_B05 — Hình minh hoạ bản đánh số một đến tám: Điền liên kết, ba-zơ, đường, phốt-phát và tên bốn ba-zơ đê en a → `sgk-lib/sinh/10/bai-5/hinh-x21.png` — Bản câm/đánh số để điền
- SH10_B07 — Hình bảy chấm một đầy đủ: Thang kích thước từ nguyên tử, vi khuẩn đến tế bào trứng ếch → `sgk-lib/sinh/10/bai-7/hinh-7.1-2.png` — Bản đầy đủ có chú thích
- SH10_B07 — Hình bảy chấm một bản đánh số một đến chín: Điền nguyên tử, vi-rút, vi khuẩn, trứng người, trứng ếch → `sgk-lib/sinh/10/bai-7/hinh-7.1.png` — Bản câm/đánh số để điền
- SH10_B07 — Hình cấu tạo tế bào nhân sơ đầy đủ: Lông, màng ngoài, thành, màng, tế bào chất, vùng nhân, roi → `sgk-lib/sinh/10/bai-7/hinh-7.3.png` — Bản đầy đủ có chú thích
- SH10_B07 — Hình cấu tạo tế bào nhân sơ bản đánh số một đến chín: Điền thành, màng, lông, roi, plát-mít → `sgk-lib/sinh/10/bai-7/hinh-7.3-3.png` — Bản câm/đánh số để điền
- SH10_B08 — Hình tế bào thực vật và tế bào động vật đầy đủ: Thành, lục lạp, không bào lớn ở thực vật, trung thể ở động vật → `sgk-lib/sinh/10/bai-8/hinh-8.2-11.jpg` — Bản đầy đủ có chú thích
- SH10_B08 — Hình tám chấm hai nhân tế bào đầy đủ: Màng nhân, chất nhiễm sắc, hạch nhân, lỗ màng nhân → `sgk-lib/sinh/10/bai-8/hinh-8.2-9.jpg` — Bản đầy đủ có chú thích
- SH10_B08 — Hình ti thể đầy đủ: Màng ngoài, màng trong gấp mào, chất nền, đê en a và ri-bô-xôm → `sgk-lib/sinh/10/bai-8/hinh-8.2-2.jpg` — Bản đầy đủ có chú thích
- SH10_B08 — Hình lục lạp đầy đủ: Màng kép, tai-la-cô-ít xếp gra-num, chất nền và phiến màng → `sgk-lib/sinh/10/bai-8/hinh-8.2-10.jpg` — Bản đầy đủ có chú thích
- SH10_B10 — Hình vận chuyển thụ động ba kiểu: Khuếch tán đơn giản, qua kênh prô-tê-in, qua prô-tê-in mang → `sgk-lib/sinh/10/bai-10/hinh-x07.png` — Bản đầy đủ có chú thích
- SH10_B10 — Hình thẩm thấu ba môi trường: Hồng cầu, tế bào thực vật ở ưu trương, đẳng trương, nhược trương → `sgk-lib/sinh/10/bai-10/hinh-x04.png` — Bản đầy đủ có chú thích
- SH10_B10 — Hình bơm natri kali vận chuyển chủ động: Bơm ion ngược chiều nồng độ nhờ a-tê-pê → `sgk-lib/sinh/10/bai-10/hinh-x03.png` — Bản đầy đủ có chú thích
- SH10_B10 — Hình nhập bào và xuất bào: Thực bào, ẩm bào, ẩm bào qua thụ thể, xuất bào → `sgk-lib/sinh/10/bai-10/hinh-x08.png` — Bản đầy đủ có chú thích
- SH10_B12 — Hình 12.2a và 12.2b: Truyền tin trực tiếp qua kênh nối, cận tiết tới tế bào gần → `sgk-lib/sinh/10/bai-12/hinh-12.2.png` — Ảnh gộp cả 4 phần a-d; thẻ hỏi 12.2a và 12.2b
- SH10_B12 — Hình 12.2c và 12.2d: Truyền tin nội tiết theo máu, qua xi-náp thần kinh → `sgk-lib/sinh/10/bai-12/hinh-12.2.png` — Ảnh gộp cả 4 phần a-d; thẻ hỏi 12.2c và 12.2d
- SH10_B12 — Hình 12.3: Ba giai đoạn tiếp nhận, truyền tín hiệu, đáp ứng trong tế bào → `sgk-lib/sinh/10/bai-12/hinh-12.3.png` — Bản đầy đủ có chú thích
- SH10_B12 — Sơ đồ thụ thể nội bào với an-đô-xtê-rôn: Tín hiệu qua màng, hoạt hoá gen, tổng hợp em a en a → `sgk-lib/sinh/10/bai-12/hinh-12.3-4.png` — Bản đầy đủ có chú thích
- SH10_B13 — Hình 13.1: Cấu tạo a tê pê và chu trình a tê pê, a đê pê → `sgk-lib/sinh/10/bai-13/hinh-13.1-4.png` — Bản đầy đủ có chú thích
- SH10_B13 — Hình 13.2: En-zim xúc tác phản ứng phân giải và phản ứng tổng hợp → `sgk-lib/sinh/10/bai-13/hinh-13.2-7.png` — Bản đầy đủ có chú thích
- SH10_B13 — Đồ thị pê hát và nhiệt độ: Pép-xin, trip-xin, ác-gi-na-zơ có tối ưu riêng → `sgk-lib/sinh/10/bai-13/hinh-13.2-4.png` — Đồ thị pH pepsin/trypsin/arginase; đồ thị nhiệt độ là file riêng hinh-13.2-6.png
- SH10_B13 — Sơ đồ ức chế ngược: Sản phẩm cuối ức chế en-zim đầu chuỗi chuyển hoá → `sgk-lib/sinh/10/bai-13/hinh-13.2.png` — Bản đầy đủ có chú thích
- SH10_B14 — Sơ đồ tổng quan hô hấp hiếu khí: Đường phân, chu trình Crép, chuỗi truyền ê-léc-tron → `sgk-lib/sinh/10/bai-14/hinh-x09.png` — Bản đầy đủ có chú thích
- SH10_B14 — Sơ đồ chu trình Crép: A-xê-tin cô en zim a, a-xít xi-trích, phân tử bốn các-bon → `sgk-lib/sinh/10/bai-14/hinh-x01.png` — Bản đầy đủ có chú thích
- SH10_B14 — Sơ đồ lên men lác-tát và lên men ê-ta-nôn: Tái tạo en a đê cộng ở tế bào chất → `sgk-lib/sinh/10/bai-14/hinh-x08.png` — Bản đầy đủ có chú thích
- SH10_B14 — Sơ đồ quang hợp trong lục lạp: Pha sáng ti-la-cô-ít, pha tối chu trình Can-vin → `sgk-lib/sinh/10/bai-14/hinh-x02.png` — Bản đầy đủ có chú thích
- SH10_B16 — Hình mười sáu chấm một Chu kì tế bào: Vòng kì trung gian và phân bào → `sgk-lib/sinh/10/bai-16/hinh-16.1-2.png` — Bản đầy đủ có chú thích
- SH10_B16 — Sơ đồ nhiễm sắc thể kì giữa: Hai crô-ma-tít chị em, tâm động → `sgk-lib/sinh/10/bai-16/hinh-16.4-2.png` — Bản đầy đủ có chú thích
- SH10_B16 — Sơ đồ khối u di căn: Từ một tế bào đến u di căn → `sgk-lib/sinh/10/bai-16/hinh-16.4.png` — Bản đầy đủ có chú thích
- SH10_B16 — Biểu đồ tròn ung thư phổ biến: Nam sáu mươi lăm phẩy tám, nữ năm mươi chín phẩy bốn phần trăm → `sgk-lib/sinh/10/bai-16/hinh-16.4-4.png` — Bản đầy đủ có chú thích
- SH10_B17 — Sơ đồ giảm phân một bốn kì: Cặp tương đồng, hai hàng, tách về hai cực → `sgk-lib/sinh/10/bai-17/hinh-17.1-5.png` — Bản đầy đủ có chú thích
- SH10_B17 — Sơ đồ giảm phân hai bốn kì: Một hàng, nhiễm sắc thể đơn, nhân mới → `sgk-lib/sinh/10/bai-17/hinh-17.1.png` — Bản đầy đủ có chú thích
- SH10_B17 — Sơ đồ phát sinh tinh trùng, trứng: Bốn mươi sáu, hai mươi ba, hợp tử → `sgk-lib/sinh/10/bai-17/hinh-17.1-8.png` — Bản đầy đủ có chú thích
- SH10_B17 — Sơ đồ vòng đời ếch: Giảm phân, thụ tinh, nguyên phân, lưỡng bội → `sgk-lib/sinh/10/bai-17/hinh-17.1-2.png` — Bản đầy đủ có chú thích
- SH10_B19 — Hình 19.1 Sơ đồ quy trình nhân bản vô tính động vật ở cừu: Chuyển nhân, cấy phôi → `sgk-lib/sinh/10/bai-19/hinh-x06.png` — Bản đầy đủ có chú thích
- SH10_B19 — Sơ đồ liệu pháp tế bào gốc chữa bệnh tiểu đường: Tế bào da, túi phôi, tế bào tuyến tuỵ → `sgk-lib/sinh/10/bai-19/hinh-x05.png` — Bản đầy đủ có chú thích
- SH10_B19 — Sơ đồ mô sẹo phân hoá, cây con trong môi trường nuôi cấy trên đĩa pê-tri → `sgk-lib/sinh/10/bai-19/hinh-x01.png` — Bản đầy đủ có chú thích
- SH10_B20 — Hình 20.1 Sơ đồ các nhóm vi sinh vật: Nhân thực, nhân sơ, Ác-kê-a, vi khuẩn → `sgk-lib/sinh/10/bai-20/hinh-20.1.png` — Bản đầy đủ có chú thích
- SH10_B20 — Bảng 20 Các kiểu dinh dưỡng ở vi sinh vật: Nguồn năng lượng, nguồn các-bon → `sgk-lib/sinh/10/bai-20/hinh-20.1-3.png` — Bản đầy đủ có chú thích
- SH10_B20 — Sơ đồ nhuộm Gram bốn bước: Tím kết tinh, i-ốt, cồn, phúc-sin đỏ → `sgk-lib/sinh/10/bai-20/hinh-20.1-2.png` — Bản đầy đủ có chú thích
- SH10_B20 — Sơ đồ phân lập nuôi cấy vi sinh vật: Que cấy hơ lửa, đĩa thạch, khuẩn lạc → `sgk-lib/sinh/10/bai-20/hinh-20.1-4.png` — Bản đầy đủ có chú thích
- SH10_B21 — Hình 21.1 Sinh tổng hợp các-bô-hi-đrát: Glu-cô-zơ, tinh bột, ki-tin → `sgk-lib/sinh/10/bai-21/hinh-x08.png` — Bản đầy đủ có chú thích
- SH10_B21 — Hình 21.3 Sơ đồ phân giải các chất: En-zim ngoại bào, hấp thụ, năng lượng → `sgk-lib/sinh/10/bai-21/hinh-x04.png` — Bản đầy đủ có chú thích
- SH10_B21 — Hình 21.4 Đường cong sinh trưởng: Tiềm phát, luỹ thừa, cân bằng, suy vong → `sgk-lib/sinh/10/bai-21/hinh-x02.png` — Bản đầy đủ có chú thích
- SH10_B21 — Hình 21.7 Nội bào tử vi khuẩn: Vỏ dày, tiềm sinh, không phải sinh sản → `sgk-lib/sinh/10/bai-21/hinh-x09.png` — Bản đầy đủ có chú thích
- SH10_B22 — Hình 22.1 Vai trò vi sinh vật: Tự nhiên ba nhánh, con người ba nhánh → `sgk-lib/sinh/10/bai-22/hinh-22.1-8.png` — Bản đầy đủ có chú thích
- SH10_B22 — Hình 22.2 Vi sinh vật thực phẩm: Nấm men bia, lác-tích, nấm mốc tương → `sgk-lib/sinh/10/bai-22/hinh-22.1-10.png` — Bản đầy đủ có chú thích
- SH10_B22 — Hình 22.5 Thành tựu công nghệ vi sinh vật: Lên men, thu hồi sản phẩm → `sgk-lib/sinh/10/bai-22/hinh-22.1-6.png` — Bản đầy đủ có chú thích
- SH10_B24 — Hình 24.1 Cấu tạo, hình dạng virus: Xoắn, đa diện, cầu, phức tạp → `sgk-lib/sinh/10/bai-24/hinh-24.1-2.png` — Bản đầy đủ có chú thích
- SH10_B24 — Hình 24.2 Chu kì sinh tan: Hấp phụ đến giải phóng phá vỡ tế bào → `sgk-lib/sinh/10/bai-24/hinh-24.2-2.png` — Ảnh gộp chu kì sinh tan (trái) và tiềm tan (phải)
- SH10_B24 — Hình 24.2 Chu kì tiềm tan: Tích hợp DNA, nhân lên cùng tế bào → `sgk-lib/sinh/10/bai-24/hinh-24.2-2.png` — Ảnh gộp chu kì sinh tan (trái) và tiềm tan (phải)
- SH10_B24 — Sơ đồ năm giai đoạn nhân lên: Hấp phụ, xâm nhập, tổng hợp, lắp ráp, giải phóng → `sgk-lib/sinh/10/bai-24/hinh-24.2-2.png` — Năm giai đoạn nằm ở phần chu kì sinh tan của ảnh gộp
- SH10_B25 — Hình 25.2 Cấu tạo HIV: RNA sợi đơn, enzyme phiên mã ngược, gai glycoprotein → `sgk-lib/sinh/10/bai-25/hinh-25.4-4.png` — Bản đầy đủ có chú thích
- SH10_B25 — Hình 25.3 Quá trình nhân lên của HIV: Tiếp cận đến giải phóng chín bước → `sgk-lib/sinh/10/bai-25/hinh-25.4-5.png` — Bản đầy đủ có chú thích
- SH10_B25 — Hình 25.4 Cấu tạo virus cúm: Các đoạn RNA, gai glycoprotein H và N → `sgk-lib/sinh/10/bai-25/hinh-25.4-10.png` — Bản đầy đủ có chú thích
- SH10_B25 — Sơ đồ đột biến, tái tổ hợp virus cúm: Từ vịt, ở lợn, sang người → `sgk-lib/sinh/10/bai-25/hinh-25.4.png` — Bản đầy đủ có chú thích
- SH11_B02 — Hình 2.2. Sơ đồ khái quát quá trình trao đổi nước trong cây → `sgk-lib/sinh/11/bai-2/hinh-2.1-4.png` — Bản đầy đủ có chú thích
- SH11_B02 — Hình 2.5. Cấu tạo mạch gỗ và động lực dòng mạch gỗ → `sgk-lib/sinh/11/bai-2/hinh-2.1-11.png` — Bản đầy đủ có chú thích
- SH11_B02 — Hình 2.7. Khí khổng mở, đóng theo hàm lượng nước → `sgk-lib/sinh/11/bai-2/hinh-2.1-3.png` — Bản đầy đủ có chú thích
- SH11_B02 — Hình 2.9. Nguồn nitrogen cung cấp cho thực vật → `sgk-lib/sinh/11/bai-2/hinh-2.9-5.png` — Bản đầy đủ có chú thích
- SH11_B03 — Hình thí nghiệm hấp thụ nước ở rễ: ống đối chứng, lớp dầu, mực nước → `sgk-lib/sinh/11/bai-3/hinh-x06.png` — Bản đầy đủ có chú thích
- SH11_B03 — Hình thí nghiệm vận chuyển nước ở thân: hoa trắng cắm dung dịch màu → `sgk-lib/sinh/11/bai-3/hinh-x03.png` — Bản đầy đủ có chú thích
- SH11_B03 — Hình thí nghiệm thoát hơi nước ở lá: giấy cô-ban clo-rua hai mặt lá → `sgk-lib/sinh/11/bai-3/hinh-x02.png` — Bản đầy đủ có chú thích
- SH11_B03 — Hình quan sát khí khổng: biểu bì lá thài lài tía dưới kính hiển vi → `sgk-lib/sinh/11/bai-3/hinh-x05.png` — Bản đầy đủ có chú thích
- SH11_B04 — Sơ đồ hấp thụ, truyền năng lượng ánh sáng giữa các sắc tố quang hợp → `sgk-lib/sinh/11/bai-4/hinh-x15.png` — Bản đầy đủ có chú thích
- SH11_B04 — Sơ đồ hai pha quang hợp trong lục lạp: pha sáng, chu trình Can-vin → `sgk-lib/sinh/11/bai-4/hinh-x02.png` — Bản đầy đủ có chú thích
- SH11_B04 — Sơ đồ chu trình Can-vin ở thực vật xê ba: ru-bê-pê, ba pê-gờ-a, gờ-ba-pê → `sgk-lib/sinh/11/bai-4/hinh-x11.png` — Bản đầy đủ có chú thích
- SH11_B05 — Sơ đồ bình sắc kí: bản sắc kí, dung môi, vết sắc tố trên cùng → `sgk-lib/sinh/11/bai-5/hinh-x01.png` — Bản đầy đủ có chú thích
- SH11_B05 — Sơ đồ bản sắc kí: vạch xuất phát cách mép dưới hai xăng-ti-mét → `sgk-lib/sinh/11/bai-5/hinh-x07.png` — Bản đầy đủ có chú thích
- SH11_B05 — Sơ đồ quy trình thử tinh bột: để tối, bịt lá, đun cồn, nhỏ i-ốt → `sgk-lib/sinh/11/bai-5/hinh-x06.png` — Bản đầy đủ có chú thích
- SH11_B05 — Sơ đồ thí nghiệm thải ô-xi: cốc sáng có bọt khí, cốc tối không ô-xi → `sgk-lib/sinh/11/bai-5/hinh-x02.png` — Bản đầy đủ có chú thích
- SH11_B06 — Sơ đồ con đường hô hấp: đường phân, lên men, chu trình Crép, chuỗi ê-léc-tron → `sgk-lib/sinh/11/bai-6/hinh-6.2-3.png` — Bản đầy đủ có chú thích
- SH11_B06 — Sơ đồ quan hệ quang hợp hô hấp: lục lạp tạo glu-cô-zơ, ti thể tạo a tê pê → `sgk-lib/sinh/11/bai-6/hinh-6.2-2.png` — Bản đầy đủ có chú thích
- SH11_B06 — Bảng nhiệt độ nảy mầm: ngô, lúa, dưa hấu tối thiểu, tối ưu, tối đa → `sgk-lib/sinh/11/bai-6/hinh-6.2-6.png` — Bản đầy đủ có chú thích
- SH11_B07 — Hình hai chuông thuỷ tinh A, B: chuông A đĩa hạt nảy mầm, cốc nước vôi; chuông B chỉ cốc nước vôi → `sgk-lib/sinh/11/bai-7/hinh-x02.png` — Bản đầy đủ có chú thích
- SH11_B07 — Hình hai cốc nước vôi sau thí nghiệm: cốc A váng trắng đục, cốc B vẫn trong → `sgk-lib/sinh/11/bai-7/hinh-x01.png` — Bản đầy đủ có chú thích
- SH11_B08 — Hình các kiểu lấy thức ăn: trai ăn lọc, muỗi ăn hút, hổ ăn thức ăn rắn → `sgk-lib/sinh/11/bai-8/hinh-x10.png` — Bản đầy đủ có chú thích
- SH11_B08 — Hình tiêu hoá trong túi tiêu hoá ở thuỷ tức: miệng, túi tiêu hoá, tế bào thành túi → `sgk-lib/sinh/11/bai-8/hinh-x03.png` — Bản đầy đủ có chú thích
- SH11_B08 — Hình ống tiêu hoá và tuyến tiết dịch tiêu hoá ở người: miệng đến hậu môn → `sgk-lib/sinh/11/bai-8/hinh-x05.png` — Bản đầy đủ có chú thích
- SH11_B08 — Hình cấu tạo ruột non, lông ruột, tế bào niêm mạc ruột: vi nhung mao hấp thụ → `sgk-lib/sinh/11/bai-8/hinh-x02.png` — Bản đầy đủ có chú thích
- SH11_B09 — Hình các giai đoạn của quá trình hô hấp ở người và thú: Thông khí đến hô hấp tế bào → `sgk-lib/sinh/11/bai-9/hinh-9.6-16.png` — Bản đầy đủ có chú thích
- SH11_B09 — Hình trao đổi khí qua bề mặt cơ thể ở thuỷ tức, giun đất: Da mỏng, ẩm ướt → `sgk-lib/sinh/11/bai-9/hinh-9.6-10.png` — Bản đầy đủ có chú thích
- SH11_B09 — Hình cấu tạo mang cá xương, dòng chảy song song ngược chiều: Phiến mang, mao mạch → `sgk-lib/sinh/11/bai-9/hinh-9.6-15.png` — Bản đầy đủ có chú thích
- SH11_B09 — Hình hệ hô hấp người, phế nang, trao đổi khí ở phế nang: Mao mạch bao quanh → `sgk-lib/sinh/11/bai-9/hinh-9.6-8.png` — Bản đầy đủ có chú thích
- SH11_B10 — Hình 10.1. Hệ tuần hoàn hở và hệ tuần hoàn kín: Xoang cơ thể, mạch kín → `sgk-lib/sinh/11/bai-10/hinh-10.2-2.png` — Bản đầy đủ có chú thích
- SH11_B10 — Hình 10.2. Hệ tuần hoàn đơn ở cá xương và hệ tuần hoàn kép ở thú: Một vòng, hai vòng → `sgk-lib/sinh/11/bai-10/hinh-10.2-6.png` — Bản đầy đủ có chú thích
- SH11_B10 — Hình 10.3. Cấu tạo tim người và thú: Tâm nhĩ, tâm thất, van tim → `sgk-lib/sinh/11/bai-10/hinh-10.5-5.png` — Bản đầy đủ có chú thích
- SH11_B10 — Hình 10.9. Trao đổi chất giữa máu và tế bào cơ thể: Mao mạch, dịch mô → `sgk-lib/sinh/11/bai-10/hinh-10.9-6.png` — Bản đầy đủ có chú thích
- SH11_B11 — Hình bắt mạch cổ tay đếm nhịp tim: Ba ngón tay ở rãnh quay → `sgk-lib/sinh/11/bai-11/hinh-x05.png` — Bản đầy đủ có chú thích
- SH11_B11 — Hình đo huyết áp bằng huyết áp kế điện tử: Bọc cao su quanh cánh tay → `sgk-lib/sinh/11/bai-11/hinh-x01.png` — Bản đầy đủ có chú thích
- SH11_B11 — Hình buộc chỉ ngăn cách xoang tĩnh mạch với tim: Hạch xoang, tâm nhĩ, tâm thất → `sgk-lib/sinh/11/bai-11/hinh-x04.png` — Bản đầy đủ có chú thích
- SH11_B11 — Hình dây thần kinh giao cảm, đối giao cảm và điện cực kích thích tim ếch → `sgk-lib/sinh/11/bai-11/hinh-x06.png` — Bản đầy đủ có chú thích
- SH11_B12 — Hình kháng nguyên với các quyết định kháng nguyên và kháng thể A, B, C → `sgk-lib/sinh/11/bai-12/hinh-12.1-10.png` — Bản đầy đủ có chú thích
- SH11_B12 — Hình sơ đồ miễn dịch dịch thể và miễn dịch tế bào: Tế bào B, T hỗ trợ, T độc → `sgk-lib/sinh/11/bai-12/hinh-12.1-2.png` — Bản đầy đủ có chú thích
- SH11_B12 — Hình thụ thể kháng nguyên trên tế bào B, tế bào T và cấu tạo kháng thể → `sgk-lib/sinh/11/bai-12/hinh-12.1-6.png` — Bản đầy đủ có chú thích
- SH11_B12 — Hình cơ chế dị ứng: Dị nguyên, kháng thể IgE, dưỡng bào, hít-ta-min → `sgk-lib/sinh/11/bai-12/hinh-12.1.png` — Bản đầy đủ có chú thích
- SH11_B13 — Bảng các cơ quan bài tiết chủ yếu và sản phẩm bài tiết chính ở người → `sgk-lib/sinh/11/bai-13/hinh-x05.png` — Bản đầy đủ có chú thích
- SH11_B13 — Hình quá trình hình thành nước tiểu ở nê-phờ-rôn: Lọc, tái hấp thụ, tiết → `sgk-lib/sinh/11/bai-13/hinh-x03.png` — Bản đầy đủ có chú thích
- SH11_B13 — Hình thận điều hoà áp suất thẩm thấu của máu: Vùng dưới đồi, a đê hát, ống góp → `sgk-lib/sinh/11/bai-13/hinh-x13.png` — Bản đầy đủ có chú thích
- SH11_B13 — Hình gan điều hoà nồng độ glu-cô-zơ trong máu: In-su-lin, glu-ca-gôn, gli-cô-gen → `sgk-lib/sinh/11/bai-13/hinh-x06.png` — Bản đầy đủ có chú thích
- SH11_B14 — Hình cảm ứng ở thực vật và động vật: Lá trinh nữ cụp lại, tay rụt khi chạm gai xương rồng → `sgk-lib/sinh/11/bai-14/hinh-x01.png` — Bản đầy đủ có chú thích
- SH11_B15 — Sơ đồ các hình thức cảm ứng ở thực vật: Hướng động năm loại, ứng động hai loại → `sgk-lib/sinh/11/bai-15/hinh-x11.png` — Bản đầy đủ có chú thích
- SH11_B15 — Hình cơ chế hướng sáng: Auxin phân bố không đều, ngọn cong về ánh sáng → `sgk-lib/sinh/11/bai-15/hinh-x05.png` — Bản đầy đủ có chú thích
- SH11_B15 — Hình cây trinh nữ: Chỗ phình mất nước, lá chét cụp khi va chạm → `sgk-lib/sinh/11/bai-15/hinh-x15.png` — Bản đầy đủ có chú thích
- SH11_B15 — Hình hoa bồ công anh: Mặt trên, mặt dưới cụm hoa sinh trưởng lệch nhau → `sgk-lib/sinh/11/bai-15/hinh-x09.png` — Bản đầy đủ có chú thích
- SH11_B16 — Hình bố trí thí nghiệm hướng sáng: Hai cốc đậu, hộp đục lỗ mặt bên → `sgk-lib/sinh/11/bai-16/hinh-x03.png` — Bản đầy đủ có chú thích
- SH11_B16 — Hình bố trí hướng nước, trọng lực: Hạt ngô giấy thấm trong ống đong → `sgk-lib/sinh/11/bai-16/hinh-x06.png` — Bản đầy đủ có chú thích
- SH11_B16 — Hình bố trí thí nghiệm hướng hoá: Hạt ngô, phân bón một góc cốc → `sgk-lib/sinh/11/bai-16/hinh-x02.png` — Bản đầy đủ có chú thích
- SH11_B17 — Hình cấu tạo nơ-ron có bao mi-ê-lin: Thân, sợi nhánh, sợi trục, eo Ran-vi-ê → `sgk-lib/sinh/11/bai-17/hinh-x27.png` — Bản đầy đủ có chú thích
- SH11_B17 — Hình truyền tin qua xi-náp hoá học: Can-xi, bóng vỡ, thụ thể màng sau → `sgk-lib/sinh/11/bai-17/hinh-x31.png` — Bản đầy đủ có chú thích
- SH11_B17 — Hình cung phản xạ tuỷ: Thụ thể da, tuỷ sống, cơ xương đáp ứng → `sgk-lib/sinh/11/bai-17/hinh-x12.png` — Bản đầy đủ có chú thích
- SH11_B17 — Hình thí nghiệm Pa-vlốp: Chuông, thức ăn, chó tiết nước bọt có điều kiện → `sgk-lib/sinh/11/bai-17/hinh-x01.png` — Bản đầy đủ có chú thích
- SH11_B18 — Hình bướm tằm phe-rô-môn: Cái tiết cuối bụng, đực nhận trên râu → `sgk-lib/sinh/11/bai-18/hinh-x06.png` — Bản đầy đủ có chú thích
- SH11_B18 — Hình in vết ở vịt: Vịt con bám theo mẹ ngay sau khi nở → `sgk-lib/sinh/11/bai-18/hinh-x02.png` — Bản đầy đủ có chú thích
- SH11_B18 — Hình chim di cư bay thành đàn: Định hướng theo mùa tìm thức ăn → `sgk-lib/sinh/11/bai-18/hinh-x03.png` — Bản đầy đủ có chú thích
- SH11_B18 — Hình tập tính xã hội: Sói hợp tác săn mồi, hồng hạc sống bầy đàn → `sgk-lib/sinh/11/bai-18/hinh-x05.png` — Bản đầy đủ có chú thích
- SH11_B19 — Hình vòng đời ếch: Trứng thụ tinh, nòng nọc, ếch trưởng thành → `sgk-lib/sinh/11/bai-19/hinh-x01.png` — Ảnh gộp vòng đời ếch (a) và cây có hoa (b); thẻ hỏi ếch
- SH11_B19 — Hình vòng đời cây có hoa: Hạt nảy mầm, ra hoa, quả và hạt → `sgk-lib/sinh/11/bai-19/hinh-x01.png` — Ảnh gộp vòng đời ếch (a) và cây có hoa (b); thẻ hỏi cây
- SH11_B19 — Hình vòng đời đánh số ếch: Sáu giai đoạn nối tiếp thành vòng → `sgk-lib/sinh/11/bai-19/hinh-x02.png` — Bản đánh số gộp ếch (a) và cây (b); thẻ hỏi ếch
- SH11_B19 — Hình vòng đời đánh số cây: Bảy giai đoạn từ hạt đến quả → `sgk-lib/sinh/11/bai-19/hinh-x02.png` — Bản đánh số gộp ếch (a) và cây (b); thẻ hỏi cây
- SH11_B20 — Hình mô phân sinh đỉnh thân, rễ: Tăng chiều cao, dài rễ → `sgk-lib/sinh/11/bai-20/hinh-x06.png` — Bản đầy đủ có chú thích
- SH11_B20 — Hình mặt cắt thân gỗ: Tầng sinh mạch, vòng sinh trưởng → `sgk-lib/sinh/11/bai-20/hinh-x01.png` — Bản đầy đủ có chú thích
- SH11_B20 — Hình nuôi cấy mô ốc-xin, ki-nê-tin: Tỉ lệ quyết định rễ, chồi → `sgk-lib/sinh/11/bai-20/hinh-x03.png` — Bản đầy đủ có chú thích
- SH11_B20 — Hình giai đoạn cây ớt: Hạt, non trẻ, trưởng thành, sinh sản, già → `sgk-lib/sinh/11/bai-20/hinh-x08.png` — Bản đầy đủ có chú thích
- SH11_B21 — Hình vị trí bấm ngọn: Đốt thân, mặt cắt phía trên đốt → `sgk-lib/sinh/11/bai-21/hinh-x02.png` — Bản đầy đủ có chú thích
- SH11_B21 — Hình các bước tỉa cành: Cành cần tỉa, cắt, vệ sinh vết cắt → `sgk-lib/sinh/11/bai-21/hinh-x04.png` — Bản đầy đủ có chú thích
- SH11_B21 — Hình câm bấm ngọn: Số một mặt cắt, số hai đốt thân → `sgk-lib/sinh/11/bai-21/hinh-x03.png` — Bản câm/đánh số để điền
- SH11_B21 — Hình câm tỉa cành: Số một cành cần tỉa, số hai vệ sinh vết cắt → `sgk-lib/sinh/11/bai-21/hinh-x01.png` — Bản câm/đánh số để điền
- SH11_B22 — Hình phát triển phôi thai người: Trứng thụ tinh, phôi dâu, phôi nang, thai → `sgk-lib/sinh/11/bai-22/hinh-22.1-5.png` — Bản đầy đủ có chú thích
- SH11_B22 — Hình biến thái bướm, châu chấu: Nhộng, ấu trùng lột xác → `sgk-lib/sinh/11/bai-22/hinh-22.1-4.png` — Bản đầy đủ có chú thích
- SH11_B22 — Hình hormone ở người: Hormone sinh trưởng, thyroxine, estrogen, testosterone → `sgk-lib/sinh/11/bai-22/hinh-22.4.png` — Bản đầy đủ có chú thích
- SH11_B22 — Hình chiều cao theo tuổi: Một, sáu, mười hai, mười sáu, hai mươi tuổi → `sgk-lib/sinh/11/bai-22/hinh-22.1-6.png` — Bản đầy đủ có chú thích
- SH11_B24 — Bảng so sánh sinh sản vô tính, hữu tính: Vật chất di truyền, điều hoà → `sgk-lib/sinh/11/bai-24/hinh-x02.png` — Bản đầy đủ có chú thích
- SH11_B24 — Sơ đồ sinh sản ở người: Trứng, tinh trùng, thụ tinh, phôi, thai nhi → `sgk-lib/sinh/11/bai-24/hinh-x06.png` — Bản đầy đủ có chú thích
- SH11_B24 — Sơ đồ phân loại sinh sản ở sinh vật: Thực vật, động vật hai nhánh → `sgk-lib/sinh/11/bai-24/hinh-x04.png` — Bản đầy đủ có chú thích
- SH11_B24 — Sơ đồ điền khuyết phân loại sinh sản: Tám ô trống cần điền đúng → `sgk-lib/sinh/11/bai-24/hinh-x05.png` — Bản câm/đánh số để điền
- SH11_B25 — Hình sinh dưỡng tự nhiên: Thân củ, thân rễ, thân hành, lá, thân bò → `sgk-lib/sinh/11/bai-25/hinh-x05.png` — Bản đầy đủ có chú thích
- SH11_B25 — Hình cấu tạo hoa đầy đủ: Nhị, nhuỵ, cánh hoa, lá đài, đế hoa → `sgk-lib/sinh/11/bai-25/hinh-x09.png` — Bản đầy đủ có chú thích
- SH11_B25 — Sơ đồ thụ phấn, thụ tinh kép: Hạt phấn, ống phấn, hợp tử → `sgk-lib/sinh/11/bai-25/hinh-x01.png` — Bản đầy đủ có chú thích
- SH11_B25 — Hình hạt có, không nội nhũ: Đậu đen bổ dọc, ngô bổ dọc → `sgk-lib/sinh/11/bai-25/hinh-x12.png` — Bản đầy đủ có chú thích
- SH11_B26 — Hình quy trình giâm cành: Cắt vát, tỉa lá, kích thích ra rễ, cắm giá thể → `sgk-lib/sinh/11/bai-26/hinh-x01.png` — Bản đầy đủ có chú thích
- SH11_B26 — Hình thụ phấn cho ngô: Bông cờ bung phấn, cắt nhánh, chải râu → `sgk-lib/sinh/11/bai-26/hinh-x04.png` — Bản đầy đủ có chú thích
- SH11_B27 — Hình 27.1. Sinh sản bằng nảy chồi ở thuỷ tức: Chồi nhô ra, tách thành cá thể mới → `sgk-lib/sinh/11/bai-27/hinh-x06.png` — Bản đầy đủ có chú thích
- SH11_B27 — Hình 27.6. Quá trình thụ tinh hình thành hợp tử: Bốn bước tinh trùng vào trứng → `sgk-lib/sinh/11/bai-27/hinh-x08.png` — Bản đầy đủ có chú thích
- SH11_B27 — Hình 27.9. Sơ đồ cơ chế điều hoà sinh tinh: GnRH, FSH, LH, testosterone → `sgk-lib/sinh/11/bai-27/hinh-x11.png` — Bản đầy đủ có chú thích
- SH11_B27 — Hình 27.11. Một số biện pháp tránh thai ở người: Vòng kinh, bao cao su, dụng cụ tử cung → `sgk-lib/sinh/11/bai-27/hinh-x14.png` — Bản đầy đủ có chú thích
- SH11_B28 — Hình 28.1. Mối quan hệ giữa các quá trình sinh lí trong cơ thể thực vật: Thoát hơi nước, quang hợp → `sgk-lib/sinh/11/bai-28/hinh-x03.png` — Ảnh 28.1 gộp toàn bộ quan hệ sinh lí thực vật
- SH11_B28 — Hình 28.1. Vận chuyển trong mạch gỗ, mạch rây: Hô hấp ở rễ, hấp thụ khoáng → `sgk-lib/sinh/11/bai-28/hinh-x03.png` — Ảnh 28.1 gộp toàn bộ quan hệ sinh lí thực vật
- SH11_B28 — Hình 28.2. Mối quan hệ giữa các quá trình sinh lí trong cơ thể động vật: Tiêu hoá, hô hấp, tuần hoàn → `sgk-lib/sinh/11/bai-28/hinh-x04.png` — Ảnh 28.2 gộp toàn bộ quan hệ sinh lí động vật
- SH11_B28 — Hình 28.2. Bài tiết và tế bào: Lọc máu, thải nước tiểu, phân → `sgk-lib/sinh/11/bai-28/hinh-x04.png` — Ảnh 28.2 gộp toàn bộ quan hệ sinh lí động vật
- SH12_B01 — Hình 1.1. Mô hình cấu trúc DNA theo Watson và Crick, trang 6 → `sgk-lib/sinh/12/bai-1/hinh-x03.jpg` — Bản đầy đủ: xoắn kép DNA, nhãn nhóm phosphate/đường deoxyribose, 0,34/3,4/2 nm; bản câm hinh-x05.jpg đánh số 1-2.
- SH12_B01 — Hình 1.3. Quá trình tái bản DNA tại một chạc sao chép, trang 7 → `sgk-lib/sinh/12/bai-1/hinh-x04.jpg` — Bản đầy đủ: chạc sao chép, nhãn DNA polymerase/RNA polymerase/Okazaki/enzyme nối; bản câm hinh-x02.jpg.
- SH12_B02 — Hình 2.1. Cấu trúc chung của một gene mã hoá cho protein, trang 9 → `sgk-lib/sinh/12/bai-2/hinh-2.2-14.png` — Bản đầy đủ: gene gồm vùng điều hoà-vùng mã hoá-vùng kết thúc; bản câm hinh-2.2-12.png đánh số 1-3. Nhãn manifest 2.2 sai.
- SH12_B02 — Hình 2.3. Quá trình phiên mã và hoàn thiện mRNA ở sinh vật nhân thực, trang 12 → `sgk-lib/sinh/12/bai-2/hinh-2.2-3.png` — Bản đầy đủ, chú thích trong ảnh ghi Hình 2.3: phiên mã, cắt intron nối exon, mũ guanine, đuôi polyA. Nhãn manifest 2.2 sai.
- SH12_B03 — Hình 3.1. Sơ đồ hoạt động của operon lac khi môi trường không có lactose, trang 19 → `sgk-lib/sinh/12/bai-3/hinh-3.1.png` — Bản đầy đủ: không lactose, protein ức chế bám operator, RNA polymerase bị chặn; bản câm hinh-3.2.png.
- SH12_B03 — Hình 3.2. Sơ đồ hoạt động của operon lac khi môi trường có lactose, trang 20 → `sgk-lib/sinh/12/bai-3/hinh-3.1-2.png` — Bản đầy đủ: có lactose, operon hoạt động tạo beta-galactosidase/permease/transacetylase; bản câm hinh-3.2-2.png. Tên file gây nhầm.
- SH12_B04 — Hình 4.1. Đột biến thay thế cặp A – T bằng G – C do tác động của 5-bromouracil, trang 24 → `sgk-lib/sinh/12/bai-4/hinh-x01.png` — Bản đầy đủ: thay thế A-T thành G-C qua 5-bromouracil, nhãn các thế hệ; bản câm hinh-x02.png.
- SH12_B05 — Hình 5.1. Tóm tắt nguyên lí tạo DNA tái tổ hợp ở vi khuẩn E. coli và ứng dụng thực tiễn, trang 27 → `sgk-lib/sinh/12/bai-5/hinh-x04.png` — Bản đầy đủ: plasmid, gene chuyển, DNA tái tổ hợp đưa vào E. coli; bản câm hinh-x02.png. Ảnh cừu x01/x03 là hình khác.
- SH12_B06 — Hình 6.1. Quy trình tách chiết DNA từ các tế bào gan gà, trang 34 → `sgk-lib/sinh/12/bai-6/hinh-x01.png` — Bản đầy đủ: quy trình xay-lọc-kết tủa DNA bằng ethanol; bản câm hinh-x02.png.
- SH12_B07 — Hình 7.1: Cấu trúc siêu hiển vi của NST ở sinh vật nhân thực → `sgk-lib/sinh/12/bai-7/hinh-7.1-2.jpg` — Bản đầy đủ: nucleosome-sợi 10 nm-condensin-khung NST, kì trung gian/đầu/giữa; bản câm hinh-7.1.jpg.
- SH12_B07 — Hình 7.2: Vị trí của các gene trên cặp NST kép tương đồng → `sgk-lib/sinh/12/bai-7/hinh-7.2-2.png` — Bản đầy đủ: cặp NST tương đồng, locus A/B/D, allele, tâm động; bản câm hinh-7.2.png.
- SH12_B08 — Hình 8.1: Quy trình thí nghiệm lai và kết quả lai tính trạng màu hoa ở đậu Hà Lan của Mendel → `sgk-lib/sinh/12/bai-8/hinh-8.1.jpg` — Bản đầy đủ: lai hoa tím x hoa trắng, F1 100% tím, F2 75/25; bản câm hinh-8.1-2.jpg.
- SH12_B08 — Hình 8.3: Quy trình thí nghiệm, kết quả lai hai tính trạng ở đậu Hà Lan và cơ sở tế bào học của quy luật phân li độc lập → `sgk-lib/sinh/12/bai-8/hinh-8.3-2.jpg` — Bản đầy đủ: lai hai tính trạng hạt vàng/trơn x xanh/nhăn, bảng F2 9:3:3:1; bản câm hinh-8.3.jpg.
- SH12_B09 — Hình 9.1: Hiện tượng trội không hoàn toàn quy định màu hoa ở cây hoa mõm chó → `sgk-lib/sinh/12/bai-9/hinh-x01.png` — Bản đầy đủ: hoa đỏ x hoa trắng, F1 hoa hồng, F2 1:2:1; bản câm hinh-x02.png.
- SH12_B09 — Hình 9.3: Biểu đồ phân bố tần số người với các màu da khác nhau → `sgk-lib/sinh/12/bai-9/hinh-x04.png` — Bản đầy đủ: biểu đồ tần số màu da theo số allele trội 0-6, AaBbDd x AaBbDd; bản câm hinh-x06.png.
- SH12_B10 — Hình 10.1: NST X và Y ở người → `sgk-lib/sinh/12/bai-10/hinh-x05.png` — Bản đầy đủ: NST X/Y, PAR1/PAR2, gene SRY; bản câm hinh-x03.png.
- SH12_B10 — Hình 10.2: Sơ đồ phép lai khám phá quy luật di truyền liên kết với giới tính ở ruồi giấm → `sgk-lib/sinh/12/bai-10/hinh-x06.jpg` — Bản đầy đủ: hai phép lai mắt đỏ/trắng ruồi giấm, F1/F2 kèm tỉ lệ; bản câm hinh-x01.png.
- SH12_B11 — Hình 11.1: Sơ đồ thí nghiệm liên kết gene của Morgan trên đối tượng ruồi giấm → `sgk-lib/sinh/12/bai-11/hinh-x04.png` — Bản đầy đủ: lai phân tích liên kết, F2 50% xám/dài : 50% đen/cụt; bản câm hinh-x05.png.
- SH12_B11 — Hình 11.2: Sơ đồ thí nghiệm hoán vị gene của Morgan trên đối tượng ruồi giấm → `sgk-lib/sinh/12/bai-11/hinh-x02.jpg` — Bản đầy đủ: hoán vị, F2 41,5/41,5/8,5/8,5%, kiểu bố mẹ/tái tổ hợp; bản câm hinh-x01.jpg.
- SH12_B12 — Hình 12.1: Cơ chế phát sinh các dạng đột biến cấu trúc nhiễm sắc thể → `sgk-lib/sinh/12/bai-12/hinh-12.1.png` — Bản đầy đủ: mất đoạn/lặp đoạn/đảo đoạn/chuyển đoạn, vị trí đứt gãy và nối lại; bản câm hinh-12.1-2.png.
- SH12_B12 — Hình 12.2: Một số cơ chế phát sinh giao tử lệch bội → `sgk-lib/sinh/12/bai-12/hinh-12.3.png` — Bản đầy đủ: rối loạn giảm phân I/II tạo giao tử n+1/n-1 (lệch bội); bản câm hinh-12.3-2.png. Tên file 12.3 gây nhầm.
- SH12_B13 — Hình 13.1: Một số phả hệ ghi lại sự di truyền của bệnh bạch tạng, tật dính ngón tay và bệnh mù màu → `sgk-lib/sinh/12/bai-13/hinh-13.1-3.png` — Bản đầy đủ: ba phả hệ a/b/c kèm chú giải nam/nữ bình thường-bị bệnh; bản câm hinh-13.1.png.
- SH12_B13 — Hình 13.2: Bộ nhiễm sắc thể của người bình thường (nam giới) → `sgk-lib/sinh/12/bai-13/hinh-13.1-2.png` — Bộ NST người xếp cặp 1-22, cặp cuối X/Y (nam). Tên file gây nhầm.
- SH12_B14 — Hình 14.1: Ảnh chụp một bộ nhiễm sắc thể của người → `sgk-lib/sinh/12/bai-14/hinh-x01.png` — Ảnh bộ NST người, chú thích dưới ảnh ghi Hình 14.1.
- SH12_B15 — Bảng 15.1: Một số phép lai của Correns thực hiện ở cây hoa bốn giờ và kết quả → `sgk-lib/sinh/12/bai-15/hinh-x01.png` — Bản đầy đủ: bảng lai hoa bốn giờ, cột F1 đã điền; bản câm hinh-x05.png để trống F1.
- SH12_B15 — Hình 15.2: Sự phân chia ngẫu nhiên, không đồng đều các lục lạp cho các tế bào con → `sgk-lib/sinh/12/bai-15/hinh-x03.png` — Bản đầy đủ: lục lạp bình thường/đột biến phân chia ngẫu nhiên cho tế bào con; bản câm hinh-x06.png.
- SH12_B16 — Hình 16.1: Hoa phù dung đổi màu từ trắng buổi sáng sang hồng buổi chiều → `sgk-lib/sinh/12/bai-16/hinh-x01.png` — Hoa phù dung (a) trắng buổi sáng, (b) hồng buổi chiều.
- SH12_B16 — Hình 16.3: Gạo ST25 được công nhận là gạo ngon nhất thế giới năm 2019 → `sgk-lib/sinh/12/bai-16/hinh-x03.png` — Ảnh gạo ST25, chú thích trong ảnh ghi Hình 16.3.
- SH12_B18 — Bảng 18.2, trang 94 → `sgk-lib/sinh/12/bai-18/hinh-x01.png` — Bản đầy đủ: bảng Punnett Hardy-Weinberg p(A)=0,4 q(a)=0,6, AA/Aa/aa; bản câm hinh-x03.png trống và hinh-x05.png đánh số.
- SH12_B19 — Bảng 19.1, trang 99 → `sgk-lib/sinh/12/bai-19/hinh-x01.png` — Bản đầy đủ: bảng số amino acid khác người (tinh tinh 0 đến nấm men 40); bản câm hinh-x03.png để trống cột số.
- SH12_B20 — Hình 20.1, trang 102 → `sgk-lib/sinh/12/bai-20/hinh-x05.jpg` — Ba ảnh chim sẻ Galapagos (a)(b)(c) khác mỏ - quan sát loài trong tự nhiên, hình đầu bài.
- SH12_B21 — Hình 21.1, trang 107 → `sgk-lib/sinh/12/bai-21/hinh-x03.png` — Bản đầy đủ: quần thể bọ rùa bị hoả hoạn, cá thể sống sót - yếu tố ngẫu nhiên; bản câm hinh-x06.png.
- SH12_B23 — Đồ thị giới hạn sinh thái của một loài → `sgk-lib/sinh/12/bai-23/hinh-23.5-2.png` — Bản đầy đủ: đồ thị giới hạn sinh thái, khoảng ức chế/thuận lợi, điểm gây chết; bản câm hinh-23.5.png.
- SH12_B24 — Đồ thị tăng trưởng quần thể dạng chữ J và chữ S → `sgk-lib/sinh/12/bai-24/hinh-24.6-10.png` — Bản đầy đủ: đường (1) chữ J, (2) chữ S, sức chứa môi trường, điểm uốn; bản câm hinh-24.6-8.png.
- SH12_B24 — Tháp tuổi của quần thể đang phát triển, ổn định, suy thoái → `sgk-lib/sinh/12/bai-24/hinh-24.6-11.png` — Bản đầy đủ: ba tháp tuổi (a)(b)(c) kèm chú giải tuổi trước/sinh sản/sau sinh sản; bản câm hinh-24.6-9.png.
- SH12_B25 — Sơ đồ bố trí ô tiêu chuẩn trong khu vực nghiên cứu → `sgk-lib/sinh/12/bai-25/hinh-x01.png` — Sơ đồ lưới ô tiêu chuẩn đánh số 1-33 trong khu vực nghiên cứu.
- SH12_B26 — Sơ đồ các quan hệ sinh thái giữa các loài trong quần xã → `sgk-lib/sinh/12/bai-26/hinh-x10.jpg` — Bản đầy đủ: bảng quan hệ hỗ trợ/đối kháng kèm đặc điểm và ví dụ; bản câm hinh-x07.jpg để trống cột ví dụ.
- SH12_B28 — Sơ đồ cấu trúc hệ sinh thái: vô sinh và hữu sinh → `sgk-lib/sinh/12/bai-28/hinh-28.1-2.png` — Bản đầy đủ: sinh cảnh vô sinh + quần xã (sản xuất/tiêu thụ/phân giải); bản câm hinh-28.1.png.
- SH12_B28 — Hệ sinh thái tự nhiên và hệ sinh thái nhân tạo → `sgk-lib/sinh/12/bai-28/hinh-28.2.png` — Ảnh (a) hệ sinh thái tự nhiên và (c) thành phố nhân tạo; thiếu phần (b) trong file. Bản câm hinh-28.2-3.png.
- SH12_B29 — Chuỗi thức ăn, lưới thức ăn và chiều truyền năng lượng → `sgk-lib/sinh/12/bai-29/hinh-29.3.png` — Bản đầy đủ: lưới thức ăn cỏ-thỏ/chuột/cào cào/chim sẻ-cáo/cú; chuỗi riêng ở hinh-29.3-3.png, dòng năng lượng ở hinh-29.1-2.png.
- SH12_B29 — Tháp sinh thái: số lượng, sinh khối và năng lượng → `sgk-lib/sinh/12/bai-29/hinh-29.4-2.png` — Bản đầy đủ: tháp số lượng/sinh khối đồng cỏ, rừng, rạn san hô, đầm lầy kèm số liệu; bản đánh số hinh-29.4-6.png.
- SH12_B30 — Diễn thế nguyên sinh: từ đá trơ đến rừng ổn định → `sgk-lib/sinh/12/bai-30/hinh-30.1-2.png` — Bản đầy đủ phần (a): diễn thế nguyên sinh đá-địa y đến rừng đỉnh cực; bản câm hinh-30.1.png.
- SH12_B30 — Diễn thế thứ sinh: rừng sau cháy và nương rẫy bỏ hoang → `sgk-lib/sinh/12/bai-30/hinh-30.1-2.png` — Cùng file, phần (b): diễn thế thứ sinh sau cháy đến rừng đỉnh cực trên 150 năm; bản câm hinh-30.1.png.
- SH12_B31 — Chu trình cacbon: quang hợp, hô hấp và đốt nhiên liệu → `sgk-lib/sinh/12/bai-31/hinh-x04.png` — Bản đầy đủ: chu trình cacbon, CO2 khí quyển, quang hợp/hô hấp/đốt nhiên liệu; bản câm hinh-x09.png.
- SH12_B31 — Chu trình nitơ: cố định đạm và phản nitrat → `sgk-lib/sinh/12/bai-31/hinh-x08.png` — Bản đầy đủ: chu trình nitơ, vi khuẩn cố định/nitrite/nitrate hoá, phản nitrat; bản câm hinh-x07.png.
- SH12_B34 — Sơ đồ ba trụ cột của phát triển bền vững → `sgk-lib/sinh/12/bai-34/hinh-34.1-3.jpg` — Bản đầy đủ, chú thích Hình 34.1: ba trụ cột kinh tế-xã hội-môi trường; bản câm hinh-34.1-2.jpg.
