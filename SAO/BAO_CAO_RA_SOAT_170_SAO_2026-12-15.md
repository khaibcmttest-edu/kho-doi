# Báo cáo rà soát 170 bài "Hỏi gia sư" — phần Sao (Địa lí 11–12, KTPL 10–12, Tin học 10, Tiếng Anh 10)

- Giao: Đạo diễn 11:35 ngày 15/12/2026. Sao rà 15/12/2026 trên dữ liệu hiện hành app Gia sư AI `hgs/<MA>.json` (tải đủ 170/170) + manifest kho hình SGK_LIB `https://khaibcmt.github.io/sgk-lib/manifest.json` (1.325 ảnh).
- Cách sửa (chỉ trường hiển thị/tham chiếu, không đổi chữ đọc): thẻ nhóm 1 và nhóm 2 bổ sung `ten_the_hien_thi` (đề mục SGK mục số + tên đề mục lấy từ `tieu_de_muc` của chính bài; Tiếng Anh lấy tên phần Language/Grammar/Reading–Skills theo cấu trúc SGK Anh); thẻ nhóm 2 + mục `mo_xe_so_do` bổ sung `tham_chieu_anh` {trang_thai, so_hieu_can_tim, ghi_chu}. App cần hiển thị `ten_the_hien_thi` (fallback `nhan_the`) và chỉ hiện ảnh khi `tham_chieu_anh` có đường ảnh thật.
- Kiểm chứng máy: hash cyrb53(norm_speak) của toàn bộ trường chữ đọc (ten_bai, tom_tat_sgk, nhan_the, cau_hoi_kich_hoat, tieu_de_muc, so_hieu_hinh, loi_giai_thich_thai_son, nhan_dinh, dap_an, giai_thich_chuan) trước/sau sửa khớp từng bài 170/170; đối chiếu `_audio.manifest` trong app khớp 169/170 (trừ TH10_B34 ghi dưới). Không bài nào bị đổi nội dung trả lời đã nghiệm thu.
- Điểm 1 (ảnh Hình/Bảng/sơ đồ): 259 thẻ/mục mổ xẻ (77 có số hiệu Hình/Bảng x.y, 182 gọi theo tên sơ đồ/bảng/ảnh không số hiệu). Manifest SGK_LIB hiện chỉ có Sinh học (687 ảnh) + Công nghệ nông nghiệp (638 ảnh), không có Địa lí/KTPL/Tin học/Tiếng Anh, nên 259/259 chưa có ảnh sạch đúng hình trong kho để gán; Sao ghi `tham_chieu_anh.trang_thai=thieu_trong_kho_hinh` kèm số hiệu/tên cần tìm từng mục, tuyệt đối không bịa/không lấy ảnh khác. Ảnh `qimg/` trong app (37 bài phần Sao) là ảnh câu hỏi có chấm đỏ đánh số, không phải hình SGK sạch nên không gán thay thế — Đạo diễn quyết nếu dùng tạm.
- Điểm 2 (đề mục trên tên thẻ giảng/chốt ý): 497 thẻ nhóm 1; nhãn cũ `nhan_the` đã chứa nguyên tên đề mục 284 thẻ, chưa chứa đủ 213 thẻ. Cả 497 thẻ nay có `ten_the_hien_thi` đủ mục số + tên đề mục (trừ 2 thẻ tổng hợp DL12_B18/DL12_B22 và phần Tiếng Anh ghi rõ dưới).
- Còn thiếu/chờ Đạo diễn quyết: (1) ảnh sạch cho 259 mục mổ xẻ liệt kê từng bài dưới — cần bổ sung kho hình cho Địa lí/KTPL/Tin học/Tiếng Anh hoặc chốt dùng ảnh qimg có chấm đỏ; (2) DL12_B18 thẻ tổng hợp "So sánh hai hình thức và định hướng phát triển" và DL12_B22 thẻ "Phân hoá lãnh thổ du lịch và phát triển bền vững" chưa chắc số mục SGK riêng, Sao giữ tên hiển thị theo `tieu_de_muc`, không bịa số; (3) TH10_B34 manifest `_audio` trong app thiếu 4 khoá (nhãn + tiêu đề mục 3, mục 4) so với trường chữ hiện hành — lệch có sẵn trước rà soát, Sao không tự đổi chữ đọc/sinh lại giọng, chờ Đạo diễn quyết; (4) Tiếng Anh 10: SGK không đánh số mục I/II/III, tên thẻ hiển thị theo phần Language/Grammar/Reading–Skills + nội dung, nếu thầy muốn số hoá đề mục Anh thì cần chốt chuẩn riêng.

## Danh sách đủ 170 bài

### 1. DL11_B01 — Bài 1: Sự khác biệt về trình độ phát triển kinh tế – xã hội của các nhóm nước
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Các nhóm nước"; "Giảng kỹ mục II: Sự khác biệt về kinh tế – xã hội của các nhóm nước".
- Nhóm 2/mổ xẻ (2 mục): "Hình 1.1" — thiếu ảnh sạch trong kho hình; "Bảng 1.1" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 2. DL11_B02 — Bài 2: Toàn cầu hoá và khu vực hoá kinh tế
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Toàn cầu hoá kinh tế"; "Giảng kỹ mục II: Khu vực hoá kinh tế".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 2" — thiếu ảnh sạch trong kho hình; "Hình 2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 3. DL11_B03 — Bài 3: Thực hành: Tìm hiểu về cơ hội, thách thức của toàn cầu hoá và khu vực hoá kinh tế
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung"; "Giảng kỹ mục II: Nguồn tư liệu và gợi ý cấu trúc báo cáo".
- Nhóm 2/mổ xẻ (2 mục): "Khung cấu trúc báo cáo" — thiếu ảnh sạch trong kho hình; "Hai nguồn tư liệu gợi ý" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 4. DL11_B04 — Bài 4: Một số tổ chức quốc tế và khu vực, an ninh toàn cầu
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Một số tổ chức quốc tế và khu vực"; "Giảng kỹ mục II: An ninh toàn cầu và bảo vệ hoà bình trên thế giới".
- Nhóm 2/mổ xẻ (2 mục): "Hình 4.1" — thiếu ảnh sạch trong kho hình; "Bốn tổ chức quốc tế và khu vực trong bài" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 5. DL11_B05 — Bài 5: Thực hành: Viết báo cáo về đặc điểm và biểu hiện của nền kinh tế tri thức
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung và nguồn tư liệu"; "Giảng kỹ mục II: Gợi ý cấu trúc báo cáo và thông tin tham khảo".
- Nhóm 2/mổ xẻ (2 mục): "Khung cấu trúc báo cáo" — thiếu ảnh sạch trong kho hình; "Thông tin tham khảo trang 21" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 6. DL11_B06 — Bài 6: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội khu vực Mỹ La tinh
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Vị trí địa lí, điều kiện tự nhiên và tài nguyên thiên nhiên"; "Giảng kỹ mục III: Dân cư và xã hội".
- Nhóm 2/mổ xẻ (2 mục): "Hình 6.1" — thiếu ảnh sạch trong kho hình; "Hình 6.4" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 7. DL11_B07 — Bài 7: Kinh tế khu vực Mỹ La tinh
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Tình hình phát triển kinh tế"; "Giảng kỹ mục II: Một số ngành kinh tế".
- Nhóm 2/mổ xẻ (2 mục): "Hình 7.1" — thiếu ảnh sạch trong kho hình; "Bảng 7.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 8. DL11_B08 — Bài 8: Thực hành: Viết báo cáo về tình hình phát triển kinh tế – xã hội ở Cộng hoà Liên bang Bra-xin
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung và nguồn tư liệu"; "Giảng kỹ mục II: Gợi ý cấu trúc báo cáo và thông tin tham khảo".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 8.1" — thiếu ảnh sạch trong kho hình; "Bảng 8.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 9. DL11_B09 — Bài 9: Liên minh châu Âu – Một liên kết kinh tế khu vực lớn
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Quy mô, mục tiêu và thể chế hoạt động của EU"; "Giảng kỹ mục II: Vị thế của EU và III. Hợp tác, liên kết trong EU".
- Nhóm 2/mổ xẻ (2 mục): "Hình 9.2" — thiếu ảnh sạch trong kho hình; "Bảng 9.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 10. DL11_B10 — Bài 10: Thực hành: Viết báo cáo về sự phát triển công nghiệp của Cộng hoà Liên bang Đức
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung và nguồn tư liệu"; "Giảng kỹ mục II: Gợi ý cấu trúc báo cáo và thông tin tham khảo".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 10" — thiếu ảnh sạch trong kho hình; "Hình 10" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 11. DL11_B11 — Bài 11: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội khu vực Đông Nam Á
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Phạm vi lãnh thổ và vị trí địa lí"; "Giảng kỹ mục II: Điều kiện tự nhiên và III. Dân cư và xã hội".
- Nhóm 2/mổ xẻ (2 mục): "Hình 11.1" — thiếu ảnh sạch trong kho hình; "Bảng 11.1" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 12. DL11_B12 — Bài 12: Kinh tế khu vực Đông Nam Á
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Tình hình phát triển kinh tế"; "Giảng kỹ mục II: Các ngành kinh tế".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 12.1" — thiếu ảnh sạch trong kho hình; "Hình 12.1" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 13. DL11_B13 — Bài 13: Hiệp hội các quốc gia Đông Nam Á (ASEAN)
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Mục tiêu và cơ chế hoạt động của ASEAN"; "Giảng kỹ mục II: Hợp tác, III. Thành tựu và thách thức, IV. Việt Nam trong ASEAN".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 13.1" — thiếu ảnh sạch trong kho hình; "Bảng 13.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 14. DL11_B14 — Bài 14: Thực hành: Tìm hiểu hoạt động kinh tế đối ngoại của khu vực Đông Nam Á
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Nội dung và 2. Nguồn tư liệu"; "Giảng kỹ mục 3: Gợi ý cấu trúc báo cáo và 4. Thông tin tham khảo".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 14" — thiếu ảnh sạch trong kho hình; "Bảng 12.3" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 15. DL11_B15 — Bài 15: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội khu vực Tây Nam Á
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Vị trí địa lí"; "Giảng kỹ mục II: Điều kiện tự nhiên và III. Dân cư, xã hội".
- Nhóm 2/mổ xẻ (2 mục): "Hình 15.1" — thiếu ảnh sạch trong kho hình; "Bảng 15.1" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 16. DL11_B16 — Bài 16: Kinh tế khu vực Tây Nam Á
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Tình hình phát triển kinh tế"; "Giảng kỹ mục II: Một số ngành kinh tế".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 16.1" — thiếu ảnh sạch trong kho hình; "Bảng 16.3" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 17. DL11_B17 — Bài 17: Thực hành: Viết báo cáo về vấn đề dầu khí của khu vực Tây Nam Á
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Nội dung và 2. Nguồn tư liệu"; "Giảng kỹ mục 3: Gợi ý cấu trúc báo cáo và 4. Thông tin tham khảo".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 17" — thiếu ảnh sạch trong kho hình; "Thông tin tham khảo trang 80" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 18. DL11_B18 — Bài 18: Vị trí địa lí, điều kiện tự nhiên và dân cư Hoa Kỳ
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Vị trí địa lí và II. Điều kiện tự nhiên và tài nguyên thiên nhiên"; "Giảng kỹ mục III: Dân cư".
- Nhóm 2/mổ xẻ (2 mục): "Hình 18.1" — thiếu ảnh sạch trong kho hình; "Hình 18.3" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 19. DL11_B19 — Bài 19: Kinh tế Hoa Kỳ
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nền kinh tế hàng đầu thế giới"; "Giảng kỹ mục II: Các ngành kinh tế và III. Sự phân hoá lãnh thổ kinh tế".
- Nhóm 2/mổ xẻ (2 mục): "Hình 19.1" — thiếu ảnh sạch trong kho hình; "Bảng 19.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 20. DL11_B20 — Bài 20: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Liên bang Nga
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Phạm vi lãnh thổ, vị trí địa lí và II. Điều kiện tự nhiên, tài nguyên"; "Giảng kỹ mục III: Dân cư và xã hội".
- Nhóm 2/mổ xẻ (2 mục): "Hình 20.1" — thiếu ảnh sạch trong kho hình; "Hình 20.7" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 21. DL11_B21 — Bài 21: Kinh tế Liên bang Nga
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Các ngành kinh tế"; "Giảng kỹ mục II: Một số vùng kinh tế".
- Nhóm 2/mổ xẻ (2 mục): "Hình 21.1" — thiếu ảnh sạch trong kho hình; "Hình 21.4" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 22. DL11_B22 — Bài 22: Thực hành: Tìm hiểu về công nghiệp khai thác dầu khí của Liên bang Nga
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Nội dung và 2. Nguồn tư liệu"; "Giảng kỹ mục 3: Thông tin tham khảo".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 22.1" — thiếu ảnh sạch trong kho hình; "Bảng 22.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 23. DL11_B23 — Bài 23: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Nhật Bản
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Vị trí địa lí"; "Giảng kỹ mục II: Điều kiện tự nhiên và III. Dân cư và xã hội".
- Nhóm 2/mổ xẻ (2 mục): "Hình 23.1" — thiếu ảnh sạch trong kho hình; "Bảng 23.1" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 24. DL11_B24 — Bài 24: Kinh tế Nhật Bản
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Tình hình phát triển kinh tế"; "Giảng kỹ mục II: Các ngành kinh tế và III. Các vùng kinh tế".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 24.1" — thiếu ảnh sạch trong kho hình; "Hình 24.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 25. DL11_B25 — Bài 25: Thực hành viết báo cáo về hoạt động kinh tế đối ngoại của Nhật Bản
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Nội dung và 2. Nguồn tư liệu"; "Giảng kỹ mục 3: Gợi ý cấu trúc báo cáo và 4. Thông tin tham khảo".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 25.1" — thiếu ảnh sạch trong kho hình; "Bảng 25.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 26. DL11_B26 — Bài 26: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Trung Quốc
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Phạm vi lãnh thổ, vị trí và II. Điều kiện tự nhiên"; "Giảng kỹ mục III: Dân cư và xã hội".
- Nhóm 2/mổ xẻ (2 mục): "Hình 26.1" — thiếu ảnh sạch trong kho hình; "Hình 26.4" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 27. DL11_B27 — Bài 27: Kinh tế Trung Quốc
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Đặc điểm chung"; "Giảng kỹ mục II: Các ngành kinh tế".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 27.1" — thiếu ảnh sạch trong kho hình; "Hình 27.1" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 28. DL11_B28 — Bài 28: Thực hành: Viết báo cáo về sự thay đổi của kinh tế vùng duyên hải Trung Quốc
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Nội dung và 2. Nguồn tư liệu"; "Giảng kỹ mục 3: Gợi ý cấu trúc báo cáo và 4. Thông tin tham khảo".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 28" — thiếu ảnh sạch trong kho hình; "Hình 28" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 29. DL11_B29 — Bài 29: Thực hành: Tìm hiểu về kinh tế của Ô-xtrây-li-a
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Nội dung và 2. Nguồn tư liệu"; "Giảng kỹ mục 3: Gợi ý cấu trúc báo cáo và 4. Thông tin tham khảo".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 29" — thiếu ảnh sạch trong kho hình; "Hình 29.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 30. DL11_B30 — Bài 30: Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Cộng hoà Nam Phi
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Vị trí địa lí"; "Giảng kỹ mục II: Điều kiện tự nhiên và III. Dân cư, xã hội".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 30.1" — thiếu ảnh sạch trong kho hình; "Bảng 30.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 31. DL11_B31 — Bài 31: Kinh tế Cộng hoà Nam Phi
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Tình hình phát triển kinh tế"; "Giảng kỹ mục II: Các ngành kinh tế".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 31.1" — thiếu ảnh sạch trong kho hình; "Hình 31.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 32. DL12_B01 — Bài 1: Vị trí địa lí và phạm vi lãnh thổ
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Vị trí địa lí, phạm vi lãnh thổ"; "Giảng kỹ mục II: Ảnh hưởng của vị trí địa lí, phạm vi lãnh thổ".
- Nhóm 2/mổ xẻ (2 mục): "Hình 1.1" — thiếu ảnh sạch trong kho hình; "Hình 1.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 33. DL12_B02 — Bài 2: Thiên nhiên nhiệt đới ẩm gió mùa
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Biểu hiện của thiên nhiên nhiệt đới ẩm gió mùa"; "Giảng kỹ mục II: Ảnh hưởng của thiên nhiên nhiệt đới ẩm gió mùa đến hoạt động sản xuất và đời sống".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 2.1" — thiếu ảnh sạch trong kho hình; "Hình 2.3" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 34. DL12_B03 — Bài 3: Sự phân hoá đa dạng của thiên nhiên
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Sự phân hoá đa dạng của thiên nhiên"; "Giảng kỹ mục II: Các miền địa lí tự nhiên; III. Ảnh hưởng đến phát triển kinh tế – xã hội".
- Nhóm 2/mổ xẻ (2 mục): "Hình 3.1" — thiếu ảnh sạch trong kho hình; "Hình 3.3" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 35. DL12_B04 — Bài 4: Thực hành: Viết báo cáo về sự phân hoá tự nhiên Việt Nam
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung; II. Nguồn tư liệu"; "Giảng kỹ mục III: Gợi ý thực hiện".
- Nhóm 2/mổ xẻ (2 mục): "Cấu trúc báo cáo" — thiếu ảnh sạch trong kho hình; "Mục III" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 36. DL12_B05 — Bài 5: Vấn đề sử dụng hợp lí tài nguyên thiên nhiên và bảo vệ môi trường
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 0/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Vấn đề sử dụng hợp lí tài nguyên thiên nhiên"; "Giảng kỹ mục II: Vấn đề bảo vệ môi trường".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 5" — thiếu ảnh sạch trong kho hình; "Hình 5" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 37. DL12_B06 — Bài 6: Thực hành: Tuyên truyền sử dụng hợp lí tài nguyên thiên nhiên hoặc bảo vệ môi trường ở địa phương
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung; II. Nguồn tư liệu"; "Giảng kỹ mục III: Gợi ý thực hiện".
- Nhóm 2/mổ xẻ (2 mục): "Đề cương tài nguyên" — thiếu ảnh sạch trong kho hình; "Đề cương môi trường" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 38. DL12_B07 — Bài 7: Dân số Việt Nam
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Đặc điểm dân số"; "Giảng kỹ mục II: Thế mạnh và hạn chế về dân số; III. Chiến lược dân số".
- Nhóm 2/mổ xẻ (2 mục): "Hình 7.1" — thiếu ảnh sạch trong kho hình; "Bảng 7" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 39. DL12_B08 — Bài 8: Lao động và việc làm
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Đặc điểm nguồn lao động"; "Giảng kỹ mục II: Sử dụng lao động; III. Vấn đề việc làm và hướng giải quyết".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 8.2" — thiếu ảnh sạch trong kho hình; "Hình 8.2" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 40. DL12_B09 — Bài 9: Đô thị hoá
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Đặc điểm đô thị hoá"; "Giảng kỹ mục II: Ảnh hưởng của đô thị hoá".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 9" — thiếu ảnh sạch trong kho hình; "Hình 9.1" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 41. DL12_B10 — Bài 10: Thực hành: Viết báo cáo về một chủ đề dân cư ở Việt Nam
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung; II. Nguồn tư liệu"; "Giảng kỹ mục III: Gợi ý thực hiện".
- Nhóm 2/mổ xẻ (2 mục): "Ba chủ đề dân cư" — thiếu ảnh sạch trong kho hình; "Bốn bước thực hiện" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 42. DL12_B11 — Bài 11: Chuyển dịch cơ cấu kinh tế
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Ý nghĩa của sự chuyển dịch cơ cấu kinh tế"; "Giảng kỹ mục II: Chuyển dịch cơ cấu kinh tế theo hướng công nghiệp hoá, hiện đại hoá".
- Nhóm 2/mổ xẻ (2 mục): "Hình 11. Cơ cấu tổng sản phẩm trong nước giai đoạn 2010 – 2024" — thiếu ảnh sạch trong kho hình; "Bảng 11. Cơ cấu tổng sản phẩm trong nước phân theo thành phần kinh tế 2010 – 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 43. DL12_B12 — Bài 12: Vấn đề phát triển ngành nông nghiệp
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 1/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Thế mạnh và hạn chế đối với phát triển nông nghiệp"; "Giảng kỹ mục II: Sự chuyển dịch cơ cấu nông nghiệp; III. Tình hình phát triển và phân bố nông nghiệp; IV. Xu hướng phát triển nông nghiệp".
- Nhóm 2/mổ xẻ (2 mục): "Hình 12.1. Cơ cấu giá trị sản xuất ngành nông nghiệp nước ta năm 2010 và năm 2024" — thiếu ảnh sạch trong kho hình; "Bảng 12.1, Hình 12.2, Bảng 12.2, Bảng 12.3 và Hình 12.3. Trồng trọt, chăn nuôi và bản đồ nông nghiệp Việt Nam năm 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 44. DL12_B13 — Bài 13: Vấn đề phát triển ngành lâm nghiệp và thuỷ sản
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Vấn đề phát triển ngành lâm nghiệp"; "Giảng kỹ mục II: Vấn đề phát triển ngành thuỷ sản".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 13.1 và Hình 13.1. Diện tích rừng, tỉ lệ che phủ và bản đồ lâm nghiệp Việt Nam năm 2024" — thiếu ảnh sạch trong kho hình; "Bảng 13.2 và Hình 13.2. Sản lượng thuỷ sản 2010 – 2024 và bản đồ thuỷ sản Việt Nam năm 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 45. DL12_B14 — Bài 14: Tổ chức lãnh thổ nông nghiệp
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Trang trại"; "Giảng kỹ mục II: Khu nông nghiệp công nghệ cao"; "Giảng kỹ mục III: Vùng chuyên canh".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 14. Số lượng trang trại và cơ cấu trang trại phân theo lĩnh vực hoạt động ở nước ta năm 2011 và năm 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 46. DL12_B15 — Bài 15: Thực hành: Tìm hiểu vai trò, tình hình phát triển và chuyển dịch cơ cấu ngành nông nghiệp, lâm nghiệp và thuỷ sản
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung"; "Giảng kỹ mục II: Gợi ý thực hiện".
- Nhóm 2/mổ xẻ (2 mục): "Bảng 15. Quy mô giá trị sản xuất ngành nông nghiệp, lâm nghiệp và thuỷ sản nước ta năm 2010 và năm 2024" — thiếu ảnh sạch trong kho hình; "Bảng 15. Cơ cấu giá trị sản xuất và biểu đồ tròn bán kính tỉ lệ" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 47. DL12_B16 — Bài 16: Chuyển dịch cơ cấu ngành công nghiệp
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Chuyển dịch cơ cấu công nghiệp theo ngành"; "Giảng kỹ mục II: Chuyển dịch cơ cấu công nghiệp theo thành phần kinh tế"; "Giảng kỹ mục III: Chuyển dịch cơ cấu công nghiệp theo lãnh thổ".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 16.1. Cơ cấu giá trị sản xuất công nghiệp theo nhóm ngành ở nước ta giai đoạn 2010 – 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 48. DL12_B17 — Bài 17: Một số ngành công nghiệp
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục một và mục hai: Khai thác than, dầu thô, khí tự nhiên và sản xuất điện"; "Giảng kỹ mục ba, bốn và năm: Điện tử, máy vi tính, thực phẩm và đồ uống"; "Giảng kỹ mục sáu và mục bảy: Dệt, trang phục và giày, dép".
- Nhóm 2/mổ xẻ (1 mục): "Hình 17.3. Sản lượng và cơ cấu nguồn điện sản xuất của nước ta năm 2010 và năm 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 49. DL12_B18 — Bài 18: Một số hình thức tổ chức lãnh thổ công nghiệp
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục một: Khu công nghiệp"; "Giảng kỹ mục hai: Khu công nghệ cao"; "Giảng kỹ So sánh hai hình thức và định hướng phát triển".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 18. Các khu công nghệ cao ở Việt Nam đến năm 2025" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 50. DL12_B19 — Bài 19: Thực hành: Vẽ biểu đồ, nhận xét và giải thích tình hình phát triển ngành công nghiệp
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung 1: Vẽ biểu đồ, nhận xét quy mô công nghiệp"; "Giảng kỹ mục I: Nội dung 2: Nhận xét chuyển dịch cơ cấu công nghiệp"; "Giảng kỹ mục II: Gợi ý thực hiện: Chọn biểu đồ, nhận xét, giải thích".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 19. Giá trị sản xuất ngành công nghiệp của nước ta giai đoạn 2010 – 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 51. DL12_B20 — Bài 20: Vai trò, các nhân tố ảnh hưởng đến sự phát triển và phân bố các ngành dịch vụ
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Vai trò của ngành dịch vụ"; "Giảng kỹ mục II: Nhân tố kinh tế, dân cư, lao động, thị trường"; "Giảng kỹ mục II: Nhân tố cơ sở vật chất, chính sách, vị trí, tự nhiên".
- Nhóm 2/mổ xẻ (1 mục): "Khung Em có biết trang 88: Tài nguyên mới cho dịch vụ" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 52. DL12_B21 — Bài 21: Giao thông vận tải và bưu chính viễn thông
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Đường bộ, đường sắt và đường thuỷ nội địa"; "Giảng kỹ mục I: Đường biển, đường hàng không và đường ống"; "Giảng kỹ mục II: Bưu chính viễn thông".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 21.1: Khối lượng hàng hoá vận chuyển phân theo ngành vận tải 2010 – 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 53. DL12_B22 — Bài 22: Thương mại và du lịch
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Thương mại: nội thương và ngoại thương"; "Giảng kỹ mục II: Du lịch: sự phát triển ngành du lịch"; "Giảng kỹ Phân hoá lãnh thổ du lịch và phát triển bền vững".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 22.1: Trị giá xuất khẩu, nhập khẩu hàng hoá 2010 – 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 54. DL12_B23 — Bài 23: Thực hành: Tìm hiểu sự phát triển một số ngành dịch vụ
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung: chọn một trong hai nội dung"; "Giảng kỹ mục II: Nguồn tư liệu"; "Giảng kỹ mục III: Gợi ý thực hiện".
- Nhóm 2/mổ xẻ (1 mục): "Khung gợi ý thực hiện: bốn ý đoạn văn quảng bá" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 55. DL12_B24 — Bài 24: Khai thác thế mạnh ở Trung du và miền núi phía Bắc
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Khái quát: vị trí, phạm vi lãnh thổ và dân số"; "Giảng kỹ mục II: Thế mạnh và khai thác khoáng sản, thuỷ điện"; "Giảng kỹ mục hai phần ba, bốn và mục ba: Cây trồng, chăn nuôi, quốc phòng".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 24: Số lượng trâu, bò của vùng và tỉ lệ so với cả nước 2010 đến 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 56. DL12_B25 — Bài 25: Phát triển kinh tế – xã hội ở Đồng bằng sông Hồng
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Khái quát: vị trí, phạm vi lãnh thổ và dân số"; "Giảng kỹ mục II: Các thế mạnh và hạn chế đối với phát triển kinh tế – xã hội"; "Giảng kỹ mục III: Một số vấn đề phát triển công nghiệp và dịch vụ".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 25: Một số tiêu chí về dân số và lao động 2010 và 2024" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 57. DL12_B26 — Bài 26: Thực hành: Tìm hiểu vấn đề phát triển kinh tế biển ở Đồng bằng sông Hồng
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung: thu thập thông tin kinh tế biển của vùng"; "Giảng kỹ mục II: Nguồn tư liệu: sách giáo khoa và thông tin thu thập"; "Giảng kỹ mục III: Gợi ý thực hiện: tiềm năng, thực trạng, định hướng".
- Nhóm 2/mổ xẻ (1 mục): "Tư liệu chính: ba đường dẫn tham khảo về kinh tế biển" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 58. DL12_B27 — Bài 27: Phát triển kinh tế – xã hội ở Bắc Trung Bộ
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Khái quát: vị trí, lãnh thổ và dân số"; "Giảng kỹ mục II: Phát triển nông nghiệp, lâm nghiệp và thuỷ sản"; "Giảng kỹ mục III: Phát triển du lịch: thế mạnh và tình hình".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 27.1, 27.2 và 27.3: lúa, gia súc gia cầm, thuỷ sản" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 59. DL12_B28 — Bài 28: Phát triển kinh tế – xã hội ở Duyên hải Nam Trung Bộ và Tây Nguyên (Nam Trung Bộ)
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Khái quát: vị trí, lãnh thổ và dân số"; "Giảng kỹ mục II: Thế mạnh và hạn chế phát triển kinh tế"; "Giảng kỹ mục III: Các ngành kinh tế của vùng".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 28.1, 28.2 và 28.3: cá biển, cây công nghiệp, gỗ" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 60. DL12_B29 — Bài 29: Thực hành: Phân tích ý nghĩa của phát triển kinh tế – xã hội đối với quốc phòng, an ninh ở Duyên hải Nam Trung Bộ và Tây Nguyên (Nam Trung Bộ)
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung: viết báo cáo phân tích ý nghĩa hai chiều"; "Giảng kỹ mục II: Nguồn tư liệu: sách báo và ba đường dẫn tham khảo"; "Giảng kỹ mục III: Gợi ý thực hiện: mở đầu và phân tích hai chiều".
- Nhóm 2/mổ xẻ (1 mục): "Tư liệu chính: ba đường dẫn tham khảo của Bài 29" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 61. DL12_B30 — Bài 30: Phát triển kinh tế – xã hội ở Đông Nam Bộ
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Khái quát: vị trí, lãnh thổ và dân số Đông Nam Bộ"; "Giảng kỹ mục II: Thế mạnh và hạn chế để phát triển kinh tế"; "Giảng kỹ mục III: Các ngành kinh tế và IV. Bảo vệ môi trường".
- Nhóm 2/mổ xẻ (1 mục): "Hình 30.1, 30.2, 30.3 và Bảng 30.1 đến 30.4: Đông Nam Bộ" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 62. DL12_B31 — Bài 31: Sử dụng hợp lí tự nhiên để phát triển kinh tế ở Đồng bằng sông Cửu Long
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Khái quát: vị trí, lãnh thổ và dân số"; "Giảng kỹ mục II: Sử dụng hợp lí tự nhiên"; "Giảng kỹ mục III: Lương thực, thực phẩm và IV. Du lịch".
- Nhóm 2/mổ xẻ (1 mục): "Hình 31.1, 31.2, 31.3 và Bảng 31.1 đến 31.3: Đồng bằng sông Cửu Long" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 63. DL12_B32 — Bài 32: Thực hành: Viết báo cáo về biến đổi khí hậu ở Đồng bằng sông Cửu Long
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung: viết báo cáo về biến đổi khí hậu"; "Giảng kỹ mục II: Nguồn tư liệu: tạp chí, sách báo và ba đường dẫn"; "Giảng kỹ mục III: Gợi ý cấu trúc: ảnh hưởng và giải pháp ứng phó".
- Nhóm 2/mổ xẻ (1 mục): "Khung báo cáo trang 162 và ba đường dẫn tham khảo của Bài 32" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 64. DL12_B33 — Bài 33: Phát triển kinh tế và đảm bảo quốc phòng, an ninh ở Biển Đông và các đảo, quần đảo
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Khái quát về Biển Đông và các đảo, quần đảo"; "Giảng kỹ mục II: Tài nguyên thiên nhiên vùng biển, đảo Việt Nam"; "Giảng kỹ mục III: Khai thác tổng hợp, IV. Bảo vệ môi trường và V. Ý nghĩa chiến lược".
- Nhóm 2/mổ xẻ (1 mục): "Hình 33.1, 33.2 và Bảng 33.1 đến 33.3: Kinh tế biển, đảo Việt Nam" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 65. DL12_B34 — Bài 34: Thực hành: Viết báo cáo tuyên truyền về bảo vệ chủ quyền biển, đảo của Việt Nam
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung: chọn một trong hai nội dung tuyên truyền"; "Giảng kỹ mục II: Nguồn tư liệu: sách giáo khoa, sách báo và Luật Biển"; "Giảng kỹ mục III: Gợi ý thực hiện: lựa chọn, sưu tầm, viết, trình bày".
- Nhóm 2/mổ xẻ (1 mục): "Khung trang 171: mục tiêu, hai nội dung, nguồn tư liệu, bốn bước" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 66. DL12_B35 — Bài 35: Thực hành: Tìm hiểu Địa lí địa phương
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục I: Nội dung: tìm hiểu địa lí địa phương cấp tỉnh theo chủ đề"; "Giảng kỹ mục II: Nguồn tư liệu: niên giám thống kê, cổng thông tin, bản đồ"; "Giảng kỹ mục III: Gợi ý cấu trúc báo cáo: chọn một trong bốn chủ đề".
- Nhóm 2/mổ xẻ (1 mục): "Khung trang 172 đến 173: mục tiêu, nội dung, tư liệu, bốn chủ đề" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 67. KTPL10_B01 — Bài 1: Các hoạt động kinh tế cơ bản trong đời sống xã hội
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Hoạt động sản xuất: tạo ra sản phẩm, quyết định các hoạt động khác"; "Giảng kỹ mục 2: Hoạt động phân phối – trao đổi: cầu nối sản xuất với tiêu dùng"; "Giảng kỹ mục 3: Hoạt động tiêu dùng: mục đích, động lực của sản xuất".
- Nhóm 2/mổ xẻ (1 mục): "Hình ảnh trang 7 đến 9: sản xuất ô tô, lúa; chợ phiên; tranh gạo" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 68. KTPL10_B02 — Bài 2: Các chủ thể của nền kinh tế
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Chủ thể sản xuất: đầu tư, cung cấp hàng hoá, dịch vụ"; "Giảng kỹ mục 2: Chủ thể tiêu dùng: định hướng, tạo động lực cho sản xuất"; "Giảng kỹ mục 3: Chủ thể trung gian và 4. Chủ thể Nhà nước".
- Nhóm 2/mổ xẻ (1 mục): "Tranh trang 12 đến 15: cổ đông, công nhân may, sữa, cá, việc làm" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 69. KTPL10_B03 — Bài 3: Thị trường
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm thị trường: tổng hoà các quan hệ kinh tế"; "Giảng kỹ mục 2: Các loại thị trường theo đối tượng, vai trò, phạm vi"; "Giảng kỹ mục 3: Các chức năng cơ bản của thị trường".
- Nhóm 2/mổ xẻ (1 mục): "Hình trang 19, 20: vật liệu xây dựng, bảng giá chứng khoán" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 70. KTPL10_B04 — Bài 4: Cơ chế thị trường
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm cơ chế thị trường: bàn tay vô hình tự điều chỉnh"; "Giảng kỹ mục 2: Ưu điểm, nhược điểm của cơ chế thị trường"; "Giảng kỹ mục 3: Giá cả thị trường: khái niệm và ba chức năng".
- Nhóm 2/mổ xẻ (1 mục): "Hình trang 24: xưởng dệt may Việt Nam" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 71. KTPL10_B05 — Bài 5: Ngân sách nhà nước
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm, đặc điểm của ngân sách nhà nước"; "Giảng kỹ mục 2: Vai trò của ngân sách nhà nước"; "Giảng kỹ mục 3: Quyền và nghĩa vụ của công dân về ngân sách".
- Nhóm 2/mổ xẻ (1 mục): "Hình 2 trang 30: Thu, chi ngân sách nhà nước quý một năm hai nghìn không trăm hai mươi sáu" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 72. KTPL10_B06 — Bài 6: Thuế
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Thuế và vai trò của thuế"; "Giảng kỹ mục 2: Một số loại thuế phổ biến"; "Giảng kỹ mục 3: Quyền và nghĩa vụ của công dân về thuế".
- Nhóm 2/mổ xẻ (1 mục): "Hình 1 trang 37: Biểu thuế lũy tiến thu nhập tiền lương, tiền công" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 73. KTPL10_B07 — Bài 7: Sản xuất kinh doanh và các mô hình sản xuất kinh doanh
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Vai trò của sản xuất kinh doanh"; "Giảng kỹ mục 2: Hộ sản xuất kinh doanh và hợp tác xã"; "Giảng kỹ mục 3: Mô hình doanh nghiệp".
- Nhóm 2/mổ xẻ (1 mục): "Ảnh trang 45: Hộ sản xuất kinh doanh" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 74. KTPL10_B08 — Bài 8: Tín dụng và vai trò của tín dụng trong đời sống
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm và đặc điểm của tín dụng"; "Giảng kỹ mục 2: Vai trò của tín dụng: luân chuyển nguồn vốn"; "Giảng kỹ mục 2: Vai trò của tín dụng: điều tiết và thúc đẩy phát triển".
- Nhóm 2/mổ xẻ (1 mục): "Ảnh trang 55: Giao dịch tín dụng tại ngân hàng" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 75. KTPL10_B09 — Bài 9: Dịch vụ tín dụng
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Tín dụng ngân hàng"; "Giảng kỹ mục 2: Tín dụng thương mại và 3. Tín dụng tiêu dùng"; "Giảng kỹ mục 4: Tín dụng nhà nước".
- Nhóm 2/mổ xẻ (1 mục): "Ảnh trang 63: Thẻ tín dụng ngân hàng" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 76. KTPL10_B10 — Bài 10: Lập kế hoạch tài chính cá nhân
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm kế hoạch tài chính cá nhân"; "Giảng kỹ mục 2: Các loại kế hoạch và 3. Tầm quan trọng của việc lập kế hoạch"; "Giảng kỹ mục 4: Các bước lập kế hoạch tài chính cá nhân".
- Nhóm 2/mổ xẻ (1 mục): "Biểu đồ tròn trang 73: Phân bổ thu nhập theo quy tắc tám mươi, mười ba, bảy" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 77. KTPL10_B11 — Bài 11: Khái niệm, đặc điểm và vai trò của pháp luật
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1a: Khái niệm pháp luật"; "Giảng kỹ mục 1b: Đặc điểm của pháp luật"; "Giảng kỹ mục 2: Vai trò của pháp luật trong đời sống xã hội".
- Nhóm 2/mổ xẻ (1 mục): "Khung chốt trang 79–80: Ba đặc điểm của pháp luật" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 78. KTPL10_B12 — Bài 12: Hệ thống pháp luật và văn bản pháp luật Việt Nam
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Hệ thống pháp luật Việt Nam"; "Giảng kỹ mục 2a: Văn bản quy phạm pháp luật"; "Giảng kỹ mục 2b: Văn bản áp dụng pháp luật".
- Nhóm 2/mổ xẻ (1 mục): "Sơ đồ trang 85: Hệ thống pháp luật Việt Nam" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 79. KTPL10_B13 — Bài 13: Thực hiện pháp luật
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm thực hiện pháp luật"; "Giảng kỹ mục 2a, 2b: Tuân thủ và thi hành pháp luật"; "Giảng kỹ mục 2c, 2d: Sử dụng và áp dụng pháp luật".
- Nhóm 2/mổ xẻ (1 mục): "Tranh trang 94: Toà tuyên án" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 80. KTPL10_B14 — Bài 14: Khái niệm, đặc điểm, vị trí của Hiến pháp
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1a: Khái niệm Hiến pháp"; "Giảng kỹ mục 1b: Đặc điểm của Hiến pháp"; "Giảng kỹ mục 2: Vị trí của Hiến pháp".
- Nhóm 2/mổ xẻ (1 mục): "Bảng trang 100: Đặc điểm của Hiến pháp" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 81. KTPL10_B15 — Bài 15: Nội dung cơ bản của Hiến pháp về chế độ chính trị
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Chủ quyền, lãnh thổ, Quốc kì, Quốc huy, Quốc ca, Quốc khánh, Thủ đô"; "Giảng kỹ mục 2: Hình thức chính thể, bản chất Nhà nước và tổ chức quyền lực"; "Giảng kỹ mục 3: Chính sách dân tộc và đường lối đối ngoại".
- Nhóm 2/mổ xẻ (1 mục): "Bảng trang 107: Quy định của Hiến pháp về chế độ chính trị" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 82. KTPL10_B16 — Bài 16: Nội dung cơ bản của Hiến pháp về quyền con người, quyền và nghĩa vụ cơ bản của công dân
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Nội dung cơ bản của Hiến pháp về quyền con người"; "Giảng kỹ mục 2: Quyền cơ bản của công dân về dân sự, chính trị, kinh tế, văn hoá, xã hội"; "Giảng kỹ mục 3: Nghĩa vụ cơ bản của công dân gắn với quyền công dân".
- Nhóm 2/mổ xẻ (1 mục): "Bảng trang 113: Nhóm quyền, nghĩa vụ theo Hiến pháp" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 83. KTPL10_B17 — Bài 17: Nội dung cơ bản của Hiến pháp về kinh tế, văn hoá, xã hội, giáo dục, khoa học, công nghệ, môi trường
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Nội dung cơ bản của Hiến pháp về kinh tế"; "Giảng kỹ mục 2: Nội dung cơ bản của Hiến pháp về xã hội, văn hoá và giáo dục"; "Giảng kỹ mục 3: Nội dung cơ bản của Hiến pháp về khoa học, công nghệ và môi trường".
- Nhóm 2/mổ xẻ (1 mục): "Bảng trang 119: Nội dung, quy định của Hiến pháp, hành vi thực hiện tốt" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 84. KTPL10_B18 — Bài 18: Đặc điểm, cấu trúc và nguyên tắc hoạt động của hệ thống chính trị nước Cộng hoà xã hội chủ nghĩa Việt Nam
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Đặc điểm và cấu trúc của hệ thống chính trị nước Cộng hoà xã hội chủ nghĩa Việt Nam"; "Giảng kỹ mục 2: Nguyên tắc hoạt động của hệ thống chính trị nước Cộng hoà xã hội chủ nghĩa Việt Nam"; "Giảng kỹ mục 3: Vai trò và mối quan hệ của các tổ chức trong hệ thống chính trị".
- Nhóm 2/mổ xẻ (1 mục): "Sơ đồ trang 122: Cấu trúc hệ thống chính trị nước Cộng hoà xã hội chủ nghĩa Việt Nam" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 85. KTPL10_B19 — Bài 19: Quốc hội, Chủ tịch nước và Chính phủ nước Cộng hoà xã hội chủ nghĩa Việt Nam
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Chức năng, nhiệm vụ của Quốc hội nước Cộng hoà xã hội chủ nghĩa Việt Nam"; "Giảng kỹ mục 2: Chức năng, nhiệm vụ của Chủ tịch nước Cộng hoà xã hội chủ nghĩa Việt Nam"; "Giảng kỹ mục 3: Chức năng, nhiệm vụ của Chính phủ nước Cộng hoà xã hội chủ nghĩa Việt Nam".
- Nhóm 2/mổ xẻ (1 mục): "Bảng trang 131: Chức năng, nhiệm vụ của Quốc hội" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 86. KTPL10_B20 — Bài 20: Toà án nhân dân và Viện kiểm sát nhân dân
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Chức năng, nhiệm vụ của Toà án nhân dân"; "Giảng kỹ mục 2: Chức năng, nhiệm vụ của Viện kiểm sát nhân dân: thực hành quyền công tố"; "Giảng kỹ mục 2: Chức năng, nhiệm vụ của Viện kiểm sát nhân dân: kiểm sát hoạt động tư pháp".
- Nhóm 2/mổ xẻ (1 mục): "Khung Em có biết trang 138: Điều 46 nhiệm vụ, quyền hạn của Toà án nhân dân tối cao" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 87. KTPL10_B21 — Bài 21: Hội đồng nhân dân và Uỷ ban nhân dân
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Chức năng, nhiệm vụ của Hội đồng nhân dân: chức năng"; "Giảng kỹ mục 1: Chức năng, nhiệm vụ của Hội đồng nhân dân: nhiệm vụ"; "Giảng kỹ mục 2: Chức năng, nhiệm vụ của Uỷ ban nhân dân".
- Nhóm 2/mổ xẻ (1 mục): "Bảng trang 145: Ba chức năng của Hội đồng nhân dân" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 88. KTPL10_B22 — Bài 22: Tòa án nhân dân và Viện kiểm sát nhân dân
- Nhóm 1 (6 thẻ): nhãn cũ đủ tên đề mục 0/6; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ phần Chức năng của Tòa án nhân dân: Cơ quan xét xử, quyền tư pháp"; "Giảng kỹ phần Cơ cấu tổ chức Tòa án nhân dân: Năm cấp tòa án"; "Giảng kỹ phần Hoạt động xét xử: Công khai, tập thể, quyết định đa số"; "Giảng kỹ phần Thực hành quyền công tố: Buộc tội của Nhà nước"; "Giảng kỹ phần Kiểm sát hoạt động tư pháp: Kiểm sát tính hợp pháp"; "Giảng kỹ phần Cơ cấu Viện kiểm sát nhân dân: Viện trưởng lãnh đạo thống nhất".
- Nhóm 2/mổ xẻ (4 mục): "Sơ đồ cơ cấu tổ chức Tòa án nhân dân: Từ tối cao đến cấp huyện, quân sự" — thiếu ảnh sạch trong kho hình; "Ảnh phiên tòa xét xử sơ thẩm: Xét xử công khai, tập thể, đa số" — thiếu ảnh sạch trong kho hình; "Sơ đồ chức năng Viện kiểm sát: Công tố và kiểm sát hoạt động tư pháp" — thiếu ảnh sạch trong kho hình; "Sơ đồ hệ thống Viện kiểm sát nhân dân: Viện trưởng lãnh đạo thống nhất" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (65 khoá; manifest app 65 khoá, khớp).

### 89. KTPL10_B23 — Bài 23: Hội đồng nhân dân và Ủy ban nhân dân
- Nhóm 1 (6 thẻ): nhãn cũ đủ tên đề mục 0/6; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ phần Chức năng của Hội đồng nhân dân: Cơ quan quyền lực ở địa phương"; "Giảng kỹ phần Cơ cấu tổ chức Hội đồng nhân dân: Thường trực, các Ban, Tổ đại biểu"; "Giảng kỹ phần Hoạt động của Hội đồng nhân dân: Kì họp, biểu quyết đa số"; "Giảng kỹ phần Chức năng của Ủy ban nhân dân: Cơ quan chấp hành, hành chính"; "Giảng kỹ phần Cơ cấu tổ chức Ủy ban nhân dân: Chủ tịch, Phó Chủ tịch, Ủy viên"; "Giảng kỹ phần Hoạt động của Ủy ban nhân dân: Phiên họp tập thể, Chủ tịch điều hành".
- Nhóm 2/mổ xẻ (4 mục): "Sơ đồ cơ cấu tổ chức Hội đồng nhân dân: Thường trực, các Ban, Tổ đại biểu" — thiếu ảnh sạch trong kho hình; "Ảnh kì họp Hội đồng nhân dân: Thảo luận, biểu quyết thông qua nghị quyết" — thiếu ảnh sạch trong kho hình; "Sơ đồ chức năng Ủy ban nhân dân: Chấp hành nghị quyết, thi hành pháp luật" — thiếu ảnh sạch trong kho hình; "Sơ đồ cơ cấu Ủy ban nhân dân: Sở cấp tỉnh, Phòng cấp huyện, Ủy viên chuyên môn" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (65 khoá; manifest app 65 khoá, khớp).

### 90. KTPL11_B01 — Bài 1: Cạnh tranh trong nền kinh tế thị trường
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm cạnh tranh"; "Giảng kỹ mục 2: Nguyên nhân dẫn đến cạnh tranh"; "Giảng kỹ 3 và 4. Vai trò của cạnh tranh và cạnh tranh không lành mạnh".
- Nhóm 2/mổ xẻ (1 mục): "Hộp Em có biết trang 9: Hành vi cạnh tranh không lành mạnh" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 91. KTPL11_B02 — Bài 2: Cung – cầu trong nền kinh tế thị trường
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Cung và các nhân tố ảnh hưởng đến cung"; "Giảng kỹ mục 2: Cầu và các nhân tố ảnh hưởng đến cầu"; "Giảng kỹ mục 3: Mối quan hệ cung – cầu và vai trò của quan hệ cung – cầu".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 14: Vai trò của quan hệ cung – cầu" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 92. KTPL11_B03 — Bài 3: Lạm phát
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm và các loại hình lạm phát"; "Giảng kỹ mục 2: Nguyên nhân dẫn đến lạm phát"; "Giảng kỹ mục 3: Hậu quả của lạm phát và vai trò của Nhà nước".
- Nhóm 2/mổ xẻ (1 mục): "Biểu đồ trang 17: Tốc độ tăng chỉ số giá tiêu dùng giai đoạn hai nghìn mười sáu đến hai nghìn hai mươi mốt" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 93. KTPL11_B04 — Bài 4: Thất nghiệp
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm thất nghiệp và các loại hình thất nghiệp"; "Giảng kỹ mục 2: Nguyên nhân dẫn đến thất nghiệp"; "Giảng kỹ mục 3: Hậu quả của thất nghiệp và vai trò của Nhà nước".
- Nhóm 2/mổ xẻ (1 mục): "Hình ảnh trang 27: Phòng bảo hiểm thất nghiệp" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 94. KTPL11_B05 — Bài 5: Thị trường lao động và việc làm
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Lao động và thị trường lao động"; "Giảng kỹ mục 2: Việc làm và thị trường việc làm"; "Giảng kỹ mục 3: Mối quan hệ giữa hai thị trường và xu hướng tuyển dụng".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 34: Bốn xu hướng thị trường lao động" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 95. KTPL11_B06 — Bài 6: Ý tưởng, cơ hội kinh doanh và các năng lực cần thiết của người kinh doanh
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm và tầm quan trọng của việc xây dựng ý tưởng kinh doanh, các nguồn giúp tạo ý tưởng kinh doanh"; "Giảng kỹ mục 2: Khái niệm cơ hội kinh doanh và tầm quan trọng của việc xác định, đánh giá các cơ hội kinh doanh"; "Giảng kỹ mục 3: Các năng lực cần thiết của người kinh doanh".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 40: Bốn năng lực cần thiết của người kinh doanh" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 96. KTPL11_B07 — Bài 7: Đạo đức kinh doanh
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quan niệm về đạo đức kinh doanh"; "Giảng kỹ mục 2: Biểu hiện của đạo đức kinh doanh"; "Giảng kỹ mục 3: Vai trò của đạo đức kinh doanh".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 43: Năm phẩm chất đạo đức trong kinh doanh" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 97. KTPL11_B08 — Bài 8: Văn hoá tiêu dùng
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Vai trò của tiêu dùng đối với sự phát triển kinh tế"; "Giảng kỹ mục 2: Khái niệm và vai trò của văn hoá tiêu dùng"; "Giảng kỹ mục 3: Đặc điểm văn hoá tiêu dùng Việt Nam và biện pháp xây dựng văn hoá tiêu dùng".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 49: Bốn đặc điểm văn hoá tiêu dùng Việt Nam" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 98. KTPL11_B09 — Bài 9: Quyền bình đẳng của công dân trước pháp luật
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Công dân bình đẳng về quyền và nghĩa vụ"; "Giảng kỹ mục 2: Công dân bình đẳng về trách nhiệm pháp lí"; "Giảng kỹ mục 3: Ý nghĩa quyền bình đẳng của công dân trước pháp luật".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận mục một: Bình đẳng về quyền, nghĩa vụ và trách nhiệm pháp lí" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 99. KTPL11_B10 — Bài 10: Bình đẳng giới trong các lĩnh vực
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Bình đẳng giới trong lĩnh vực chính trị và kinh tế"; "Giảng kỹ mục 2: Bình đẳng giới trong lao động, giáo dục và gia đình"; "Giảng kỹ mục 3: Ý nghĩa của bình đẳng giới đối với đời sống và xã hội".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 64–65: Năm lĩnh vực bình đẳng giới" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 100. KTPL11_B11 — Bài 11: Quyền bình đẳng giữa các dân tộc
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Bình đẳng giữa các dân tộc về chính trị và kinh tế"; "Giảng kỹ mục 2: Bình đẳng giữa các dân tộc về văn hoá, giáo dục"; "Giảng kỹ mục 3: Ý nghĩa của quyền bình đẳng giữa các dân tộc".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 72: Ba lĩnh vực bình đẳng dân tộc" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 101. KTPL11_B12 — Bài 12: Quyền bình đẳng giữa các tôn giáo
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Bình đẳng giữa các tôn giáo về quyền"; "Giảng kỹ mục 2: Bình đẳng về nghĩa vụ và trách nhiệm pháp lí"; "Giảng kỹ mục 3: Ý nghĩa của quyền bình đẳng giữa các tôn giáo".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 78: Ba nội dung bình đẳng tôn giáo" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 102. KTPL11_B13 — Bài 13: Quyền và nghĩa vụ của công dân trong tham gia quản lí nhà nước và xã hội
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền của công dân trong tham gia quản lí nhà nước và xã hội"; "Giảng kỹ mục 2: Nghĩa vụ của công dân trong tham gia quản lí nhà nước và xã hội"; "Giảng kỹ mục 3: Hậu quả của hành vi vi phạm quyền và nghĩa vụ của công dân".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 84: Hậu quả vi phạm quyền và nghĩa vụ công dân" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 103. KTPL11_B14 — Bài 14: Quyền và nghĩa vụ của công dân về bầu cử và ứng cử
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền của công dân về bầu cử"; "Giảng kỹ mục 2: Quyền của công dân về ứng cử và nghĩa vụ về bầu cử, ứng cử"; "Giảng kỹ mục 3: Hậu quả của hành vi vi phạm quyền và nghĩa vụ của công dân về bầu cử và ứng cử".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 92: Hậu quả vi phạm quyền và nghĩa vụ về bầu cử và ứng cử" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 104. KTPL11_B15 — Bài 15: Quyền và nghĩa vụ của công dân về khiếu nại, tố cáo
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền của công dân về khiếu nại"; "Giảng kỹ mục 2: Quyền của công dân về tố cáo và nghĩa vụ về khiếu nại, tố cáo"; "Giảng kỹ mục 3: Hậu quả của hành vi vi phạm quyền và nghĩa vụ của công dân về khiếu nại, tố cáo".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 100: Hậu quả vi phạm quyền và nghĩa vụ về khiếu nại, tố cáo" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 105. KTPL11_B16 — Bài 16: Quyền và nghĩa vụ của công dân về bảo vệ Tổ quốc
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền của công dân về bảo vệ Tổ quốc"; "Giảng kỹ mục 2: Nghĩa vụ của công dân về bảo vệ Tổ quốc"; "Giảng kỹ mục 3: Hậu quả của hành vi vi phạm quyền và nghĩa vụ của công dân về bảo vệ Tổ quốc".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận trang 106: Hậu quả vi phạm quyền và nghĩa vụ về bảo vệ Tổ quốc" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 106. KTPL11_B17 — Bài 17: Quyền bất khả xâm phạm về thân thể và quyền được pháp luật bảo hộ về tính mạng, sức khoẻ, danh dự, nhân phẩm của công dân
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền bất khả xâm phạm về thân thể của công dân"; "Giảng kỹ mục 2: Quyền được pháp luật bảo hộ về tính mạng, sức khoẻ, danh dự và nhân phẩm của công dân"; "Giảng kỹ mục 3: Trách nhiệm của học sinh trong việc thực hiện quyền bất khả xâm phạm về thân thể và quyền được pháp luật bảo hộ về tính mạng, sức khoẻ, danh dự, nhân phẩm của công dân".
- Nhóm 2/mổ xẻ (1 mục): "Bốn bức tranh trang 114: Trách nhiệm của học sinh" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 107. KTPL11_B18 — Bài 18: Quyền bất khả xâm phạm về chỗ ở của công dân
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Một số quy định cơ bản của pháp luật về quyền bất khả xâm phạm về chỗ ở của công dân"; "Giảng kỹ mục 2: Hậu quả của hành vi vi phạm quyền bất khả xâm phạm về chỗ ở của công dân"; "Giảng kỹ mục 3: Trách nhiệm của học sinh trong việc thực hiện quyền bất khả xâm phạm về chỗ ở của công dân".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận hậu quả vi phạm quyền bất khả xâm phạm về chỗ ở" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 108. KTPL11_B19 — Bài 19: Quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín của công dân
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Một số quy định cơ bản của pháp luật về quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín của công dân"; "Giảng kỹ mục 2: Hậu quả của hành vi vi phạm quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín của công dân"; "Giảng kỹ mục 3: Trách nhiệm của học sinh trong việc thực hiện quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín của công dân".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận hậu quả vi phạm quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 109. KTPL11_B20 — Bài 20: Quyền và nghĩa vụ của công dân về tự do ngôn luận, báo chí và tiếp cận thông tin
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ của công dân về tự do ngôn luận, báo chí và tiếp cận thông tin"; "Giảng kỹ mục 2: Hậu quả của hành vi vi phạm quyền và nghĩa vụ của công dân về tự do ngôn luận, báo chí và tiếp cận thông tin"; "Giảng kỹ mục 3: Trách nhiệm của học sinh trong việc thực hiện quyền và nghĩa vụ của công dân về tự do ngôn luận, báo chí và tiếp cận thông tin".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận hậu quả vi phạm quyền và nghĩa vụ của công dân về tự do ngôn luận, báo chí và tiếp cận thông tin" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 110. KTPL11_B21 — Bài 21: Quyền và nghĩa vụ của công dân về tự do tín ngưỡng và tôn giáo
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Một số quy định cơ bản của pháp luật về quyền và nghĩa vụ của công dân về tự do tín ngưỡng và tôn giáo"; "Giảng kỹ mục 2: Hậu quả của hành vi vi phạm quyền và nghĩa vụ của công dân về tự do tín ngưỡng và tôn giáo"; "Giảng kỹ mục 3: Trách nhiệm của học sinh trong việc thực hiện quyền và nghĩa vụ của công dân về tự do tín ngưỡng và tôn giáo".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận hậu quả vi phạm quyền và nghĩa vụ của công dân về tự do tín ngưỡng và tôn giáo" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 111. KTPL12_B01 — Bài 1: Tăng trưởng và phát triển kinh tế
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Tăng trưởng kinh tế"; "Giảng kỹ mục 2: Phát triển kinh tế"; "Giảng kỹ mục 3: Mối quan hệ giữa tăng trưởng kinh tế và phát triển bền vững".
- Nhóm 2/mổ xẻ (1 mục): "Hộp kết luận phân biệt tăng trưởng kinh tế và phát triển kinh tế" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 112. KTPL12_B02 — Bài 2: Hội nhập kinh tế quốc tế
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm và sự cần thiết hội nhập kinh tế quốc tế"; "Giảng kỹ mục 2: Các hình thức hội nhập kinh tế quốc tế"; "Giảng kỹ mục 3: Đường lối, chính sách hội nhập kinh tế quốc tế của Việt Nam".
- Nhóm 2/mổ xẻ (1 mục): "Biểu đồ 1. Mức độ đóng góp của khu vực đầu tư trực tiếp nước ngoài vào tổng sản phẩm quốc nội của Việt Nam giai đoạn hai nghìn mười đến hai nghìn hai mươi mốt" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 113. KTPL12_B03 — Bài 3: Bảo hiểm
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Bảo hiểm và một số loại hình bảo hiểm"; "Giảng kỹ mục 1: Bảo hiểm thương mại: tài sản, con người, trách nhiệm dân sự"; "Giảng kỹ mục 2: Vai trò của bảo hiểm".
- Nhóm 2/mổ xẻ (1 mục): "Bảng 1. Một số số liệu của ngành Bảo hiểm Việt Nam giai đoạn hai nghìn mười tám đến hai nghìn hai mươi mốt" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 114. KTPL12_B04 — Bài 4: An sinh xã hội
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: An sinh xã hội, hỗ trợ việc làm và chính sách về bảo hiểm"; "Giảng kỹ mục 1: Trợ giúp xã hội và bảo đảm các dịch vụ xã hội cơ bản"; "Giảng kỹ mục 2: Vai trò của an sinh xã hội".
- Nhóm 2/mổ xẻ (1 mục): "Thông tin kết quả thực hiện các chính sách an sinh xã hội của Việt Nam trong bài" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 115. KTPL12_B05 — Bài 5: Lập kế hoạch kinh doanh
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Kế hoạch kinh doanh và sự cần thiết phải lập kế hoạch kinh doanh"; "Giảng kỹ mục 2: Các bước lập kế hoạch kinh doanh: xác định ý tưởng và mục tiêu"; "Giảng kỹ mục 2: Các bước lập kế hoạch kinh doanh: điều kiện, chiến lược, cơ hội rủi ro".
- Nhóm 2/mổ xẻ (1 mục): "Thông tin nội dung cơ bản của kế hoạch kinh doanh trong bài" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 116. KTPL12_B06 — Bài 6: Trách nhiệm xã hội của doanh nghiệp
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm trách nhiệm xã hội của doanh nghiệp"; "Giảng kỹ mục 1: Các hình thức thực hiện trách nhiệm xã hội của doanh nghiệp"; "Giảng kỹ mục 2: Ý nghĩa của việc thực hiện trách nhiệm xã hội của doanh nghiệp".
- Nhóm 2/mổ xẻ (1 mục): "Sơ đồ bốn hình thức trách nhiệm xã hội của doanh nghiệp trong bài" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 117. KTPL12_B07 — Bài 7: Quản lí thu, chi trong gia đình
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quản lí thu, chi và sự cần thiết phải quản lí thu, chi trong gia đình"; "Giảng kỹ mục 2: Xây dựng kế hoạch: mục tiêu tài chính và nguồn thu nhập"; "Giảng kỹ mục 2: Xây dựng kế hoạch: phân chia khoản chi và thực hiện kế hoạch".
- Nhóm 2/mổ xẻ (1 mục): "Sơ đồ năm bước xây dựng kế hoạch quản lí thu, chi trong gia đình" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 118. KTPL12_B08 — Bài 8: Quyền và nghĩa vụ của công dân về kinh doanh và nộp thuế
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền cơ bản của công dân về kinh doanh"; "Giảng kỹ mục 1: Nghĩa vụ cơ bản của công dân về kinh doanh"; "Giảng kỹ mục 2: Quyền và nghĩa vụ cơ bản của công dân về nộp thuế".
- Nhóm 2/mổ xẻ (1 mục): "Thông tin Điều 7, Điều 8 Luật Doanh nghiệp năm 2020 về quyền, nghĩa vụ doanh nghiệp" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 119. KTPL12_B09 — Bài 9: Quyền và nghĩa vụ của công dân về sở hữu tài sản và tôn trọng tài sản của người khác
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền cơ bản của công dân về sở hữu tài sản"; "Giảng kỹ mục 1: Nghĩa vụ cơ bản của công dân về sở hữu tài sản"; "Giảng kỹ mục 2: Nghĩa vụ tôn trọng tài sản của người khác".
- Nhóm 2/mổ xẻ (1 mục): "Thông tin Điều 32 Hiến pháp năm 2013 và Điều 158 Bộ luật Dân sự năm 2015 về quyền sở hữu" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 120. KTPL12_B10 — Bài 10: Quyền và nghĩa vụ của công dân trong hôn nhân và gia đình
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền và nghĩa vụ của công dân trong hôn nhân"; "Giảng kỹ mục 2: Quyền và nghĩa vụ giữa vợ và chồng"; "Giảng kỹ mục 2: Quyền và nghĩa vụ giữa cha mẹ và con, giữa các thành viên khác trong gia đình".
- Nhóm 2/mổ xẻ (1 mục): "Thông tin Điều 36 Hiến pháp năm 2013 và Điều 5 Luật Hôn nhân và Gia đình năm 2014 về bảo vệ chế độ hôn nhân" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 121. KTPL12_B11 — Bài 11: Quyền và nghĩa vụ của công dân trong học tập
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền của công dân trong học tập: bình đẳng về cơ hội và ưu tiên trong giáo dục"; "Giảng kỹ mục 1: Quyền của công dân trong học tập: học không hạn chế, chọn ngành nghề, học suốt đời"; "Giảng kỹ mục 2: Nghĩa vụ của công dân trong học tập".
- Nhóm 2/mổ xẻ (1 mục): "Thông tin Điều 39 Hiến pháp năm 2013 và Điều 83 Luật Giáo dục năm 2019 về quyền của người học" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 122. KTPL12_B12 — Bài 12: Quyền và nghĩa vụ của công dân trong bảo vệ, chăm sóc sức khoẻ và bảo đảm an sinh xã hội
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền và nghĩa vụ của công dân trong bảo vệ, chăm sóc sức khoẻ: quyền của công dân"; "Giảng kỹ mục 1: Quyền và nghĩa vụ của công dân trong bảo vệ, chăm sóc sức khoẻ: nghĩa vụ của công dân"; "Giảng kỹ mục 2: Quyền và nghĩa vụ của công dân trong bảo đảm an sinh xã hội".
- Nhóm 2/mổ xẻ (1 mục): "Em có biết Luật Khám bệnh, chữa bệnh năm 2023 Điều 9, 10, 11 về quyền của người bệnh" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 123. KTPL12_B13 — Bài 13: Quyền và nghĩa vụ của công dân trong bảo vệ di sản văn hoá, môi trường và tài nguyên thiên nhiên
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Quyền và nghĩa vụ của công dân trong bảo vệ di sản văn hoá"; "Giảng kỹ mục 2: Quyền và nghĩa vụ của công dân trong bảo vệ môi trường và tài nguyên thiên nhiên: quyền của công dân"; "Giảng kỹ mục 2: Quyền và nghĩa vụ của công dân trong bảo vệ môi trường và tài nguyên thiên nhiên: nghĩa vụ của công dân".
- Nhóm 2/mổ xẻ (1 mục): "Em có biết Luật Bảo vệ môi trường năm 2020 Điều 4, 6, 60 về nguyên tắc, hành vi nghiêm cấm và trách nhiệm hộ gia đình" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 124. KTPL12_B14 — Bài 14: Một số vấn đề chung về pháp luật quốc tế
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm và vai trò của pháp luật quốc tế"; "Giảng kỹ mục 2: Các nguyên tắc cơ bản của pháp luật quốc tế"; "Giảng kỹ mục 3: Mối quan hệ giữa pháp luật quốc tế và luật quốc gia".
- Nhóm 2/mổ xẻ (1 mục): "Em có biết khoản 1 Điều 6 Luật Điều ước quốc tế năm 2016 về áp dụng điều ước quốc tế" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 125. KTPL12_B15 — Bài 15: Công pháp quốc tế về dân cư, lãnh thổ và chủ quyền quốc gia
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Công pháp quốc tế về dân cư"; "Giảng kỹ mục 2: Công pháp quốc tế về lãnh thổ và biên giới quốc gia"; "Giảng kỹ mục 3: Công pháp quốc tế về các vùng biển thuộc chủ quyền và quyền chủ quyền của quốc gia".
- Nhóm 2/mổ xẻ (1 mục): "Em có biết đi qua không gây hại trong vùng lãnh hải của quốc gia ven biển" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 126. KTPL12_B16 — Bài 16: Nguyên tắc cơ bản của Tổ chức Thương mại thế giới và hợp đồng thương mại quốc tế
- Nhóm 1 (2 thẻ): nhãn cũ đủ tên đề mục 2/2; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Nguyên tắc cơ bản của Tổ chức Thương mại thế giới"; "Giảng kỹ mục 2: Nguyên tắc cơ bản của hợp đồng thương mại quốc tế".
- Nhóm 2/mổ xẻ (2 mục): "Em có biết Hiệp định chung về thuế quan và thương mại G A T T một nghìn chín trăm bốn mươi bảy" — thiếu ảnh sạch trong kho hình; "Em có biết Luật Thương mại Việt Nam năm hai nghìn lẻ năm về tự do thoả thuận" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 127. TH10_B01 — Bài 1: Thông tin và xử lí thông tin
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Thông tin và dữ liệu"; "Giảng kỹ mục 2: Đơn vị lưu trữ dữ liệu"; "Giảng kỹ mục 3: Lưu trữ, xử lí và truyền thông tin bằng thiết bị số".
- Nhóm 2/mổ xẻ (1 mục): "Hình 1.1. Quá trình xử lí thông tin, dữ liệu bằng máy tính" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 128. TH10_B02 — Bài 2: Vai trò của thiết bị thông minh và tin học đối với xã hội
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1a: Thiết bị thông minh là một hệ thống xử lí thông tin"; "Giảng kỹ mục 1b: Vai trò của thiết bị thông minh đối với xã hội trong cuộc cách mạng công nghiệp lần thứ tư"; "Giảng kỹ mục 2: Các thành tựu của tin học".
- Nhóm 2/mổ xẻ (1 mục): "Hình 2.2. Các thời kì của cách mạng công nghiệp" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 129. TH10_B03 — Bài 3: Một số kiểu dữ liệu và dữ liệu văn bản
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Phân loại và biểu diễn thông tin trong máy tính"; "Giảng kỹ mục 2a: Bảng mã ASCII"; "Giảng kỹ mục 2b: Bảng mã Unicode và tiếng Việt trong Unicode; 2c. Số hoá văn bản".
- Nhóm 2/mổ xẻ (1 mục): "Hình 3.2. Sơ đồ phân loại các kiểu dữ liệu" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 130. TH10_B04 — Bài 4: Hệ nhị phân và dữ liệu số nguyên
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1a: Hệ nhị phân; 1b. Đổi biểu diễn số nguyên dương từ hệ thập phân sang hệ nhị phân"; "Giảng kỹ mục 1c: Biểu diễn số nguyên trong máy tính"; "Giảng kỹ mục 2: Các phép tính số học trong hệ nhị phân".
- Nhóm 2/mổ xẻ (1 mục): "Hình 4.1. Đổi số mười chín sang hệ nhị phân" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 131. TH10_B05 — Bài 5: Dữ liệu lôgic
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1a: Lôgic mệnh đề"; "Giảng kỹ mục 1b: Các phép toán lôgic cơ bản"; "Giảng kỹ mục 2: Biểu diễn dữ liệu lôgic".
- Nhóm 2/mổ xẻ (1 mục): "Hình 5.2. Hình vuông biểu diễn bằng biểu thức lôgic" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 132. TH10_B06 — Bài 6: Dữ liệu âm thanh và hình ảnh
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1a: Số hoá âm thanh"; "Giảng kỹ mục 1b: Các định dạng lưu trữ âm thanh"; "Giảng kỹ mục 2: Biểu diễn hình ảnh".
- Nhóm 2/mổ xẻ (1 mục): "Hình 6.3. Xấp xỉ tín hiệu tương tự bằng tín hiệu số" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 133. TH10_B07 — Bài 7: Thực hành sử dụng thiết bị số thông dụng
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 3/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Trợ thủ số cá nhân"; "Giảng kỹ mục 2: Nhiệm vụ một, hai: nút bấm và màn hình chính"; "Giảng kỹ mục 2: Nhiệm vụ ba, bốn: ứng dụng và quản lí tệp".
- Nhóm 2/mổ xẻ (1 mục): "Hình 7.3. Màn hình chính" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (43 khoá; manifest app 43 khoá, khớp).

### 134. TH10_B08 — Bài 8: Mạng máy tính trong cuộc sống hiện đại
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Mạng máy tính là gì"; "Giảng kỹ mục 2: Mạng LAN và Internet"; "Giảng kỹ mục 3: Các thiết bị mạng cơ bản"; "Giảng kỹ mục 4: Ứng dụng của mạng trong cuộc sống".
- Nhóm 2/mổ xẻ (2 mục): "Hình mạng LAN trong trường học" — thiếu ảnh sạch trong kho hình; "Ví dụ ngôi nhà thông minh kết nối Internet vạn vật" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 135. TH10_B09 — Bài 9: An toàn trên không gian mạng
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Nguy cơ trên không gian mạng"; "Giảng kỹ mục 2: Phần mềm độc hại và cách phòng tránh"; "Giảng kỹ mục 3: Bảo vệ dữ liệu cá nhân và tài khoản"; "Giảng kỹ mục 4: Sao lưu dữ liệu và ứng phó sự cố".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ thư điện tử lừa đảo giả mạo" — thiếu ảnh sạch trong kho hình; "Hình các lớp bảo vệ tài khoản" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 136. TH10_B10 — Bài 10: Thực hành khai thác tài nguyên trên Internet
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Tìm kiếm thông tin trên Internet"; "Giảng kỹ mục 2: Đánh giá độ tin cậy của thông tin"; "Giảng kỹ mục 3: Tải tài nguyên về máy"; "Giảng kỹ mục 4: Lưu trữ và chia sẻ tài nguyên trên đám mây".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ tìm kiếm tài liệu học tập bằng từ khoá" — thiếu ảnh sạch trong kho hình; "Hình thư mục lưu trữ đám mây của lớp" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 137. TH10_B11 — Bài 11: Ứng xử trên môi trường số. Nghĩa vụ tôn trọng bản quyền
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Ứng xử văn minh trên môi trường số"; "Giảng kỹ mục 2: Bản quyền đối với sản phẩm số"; "Giảng kỹ mục 3: Giấy phép sử dụng và phần mềm nguồn mở"; "Giảng kỹ mục 4: Đạo văn và trách nhiệm pháp lí".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ trích dẫn nguồn trong bài thuyết trình" — thiếu ảnh sạch trong kho hình; "Hình biểu tượng giấy phép sử dụng" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 138. TH10_B12 — Bài 12: Phần mềm thiết kế đồ họa
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Đồ họa vector và đồ họa bitmap"; "Giảng kỹ mục 2: Phần mềm Inkscape và giao diện làm việc"; "Giảng kỹ mục 3: Các đối tượng đồ họa cơ bản"; "Giảng kỹ mục 4: Màu sắc và xuất bản sản phẩm".
- Nhóm 2/mổ xẻ (2 mục): "Hình giao diện phần mềm Inkscape" — thiếu ảnh sạch trong kho hình; "Ví dụ vẽ logo bằng các hình cơ bản" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 139. TH10_B13 — Bài 13: Bổ sung các đối tượng đồ họa
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Các đối tượng hình khối"; "Giảng kỹ mục 2: Thiết lập màu tô, màu vẽ và tô màu cho đối tượng"; "Giảng kỹ mục 3: Các phép ghép đối tượng đồ họa"; "Giảng kỹ mục 4: Sao chép, nhân bản và thứ tự lớp của đối tượng".
- Nhóm 2/mổ xẻ (2 mục): "Hình miếng dưa hấu và thứ tự các lớp" — thiếu ảnh sạch trong kho hình; "Ví dụ vẽ đám mây bằng phép hợp" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 140. TH10_B14 — Bài 14: Làm việc với đối tượng đường và văn bản
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Làm quen với đối tượng dạng đường"; "Giảng kỹ mục 2: Sử dụng công cụ tinh chỉnh đường"; "Giảng kỹ mục 3: Đối tượng văn bản"; "Giảng kỹ mục 4: Đặt văn bản theo đường".
- Nhóm 2/mổ xẻ (2 mục): "Hình đường cong với điểm neo và điểm chỉ hướng" — thiếu ảnh sạch trong kho hình; "Ví dụ vẽ chiếc lá bằng đối tượng đường" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 141. TH10_B15 — Bài 15: Hoàn thiện hình ảnh đồ họa
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Phân tích bố cục và các nhóm đối tượng của sản phẩm"; "Giảng kỹ mục 2: Vẽ nền và các chi tiết trang trí bằng phép ghép"; "Giảng kỹ mục 3: Nhóm đối tượng, căn chỉnh và phân bố"; "Giảng kỹ mục 4: Hoàn thiện và xuất hình ảnh".
- Nhóm 2/mổ xẻ (2 mục): "Hình tờ rơi hội chợ sách hoàn chỉnh" — thiếu ảnh sạch trong kho hình; "Ví dụ thiết kế thiệp chúc mừng" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 142. TH10_B16 — Bài 16: Ngôn ngữ lập trình bậc cao và Python
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Ngôn ngữ máy và ngôn ngữ lập trình bậc cao"; "Giảng kỹ mục 2: Chương trình dịch"; "Giảng kỹ mục 3: Ngôn ngữ lập trình Python"; "Giảng kỹ mục 4: Môi trường lập trình và hai chế độ làm việc".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ gõ lệnh trực tiếp trong môi trường Python" — thiếu ảnh sạch trong kho hình; "Hình môi trường soạn thảo chương trình" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 143. TH10_B17 — Bài 17: Biến và lệnh gán
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Biến và lệnh gán"; "Giảng kỹ mục 2: Quy tắc đặt tên biến và từ khoá"; "Giảng kỹ mục 3: Kiểu dữ liệu và các phép toán"; "Giảng kỹ mục 4: Gán biểu thức và gán đồng thời nhiều biến".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ gán giá trị và tính biểu thức với biến" — thiếu ảnh sạch trong kho hình; "Ví dụ hoán đổi hai biến bằng gán đồng thời" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 144. TH10_B18 — Bài 18: Các lệnh vào ra đơn giản
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Lệnh print() đưa dữ liệu ra màn hình"; "Giảng kỹ mục 2: Lệnh input() đưa dữ liệu vào từ bàn phím"; "Giảng kỹ mục 3: Chuyển đổi kiểu dữ liệu khi nhập số"; "Giảng kỹ mục 4: Chương trình đơn giản nhập, tính và in kết quả".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ in nhiều giá trị bằng lệnh print" — thiếu ảnh sạch trong kho hình; "Ví dụ nhập dữ liệu và tính toán trong bài" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 145. TH10_B19 — Bài 19: Câu lệnh rẽ nhánh if
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Câu lệnh if dạng thiếu"; "Giảng kỹ mục 2: Câu lệnh if-else dạng đầy đủ"; "Giảng kỹ mục 3: Câu lệnh if-elif-else nhiều nhánh"; "Giảng kỹ mục 4: Khối lệnh và thụt lề trong câu lệnh rẽ nhánh".
- Nhóm 2/mổ xẻ (2 mục): "Sơ đồ khối câu lệnh rẽ nhánh trong bài" — thiếu ảnh sạch trong kho hình; "Ví dụ xếp loại học lực trong bài" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 146. TH10_B20 — Bài 20: Câu lệnh lặp for
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Cấu trúc câu lệnh lặp for"; "Giảng kỹ mục 2: Hàm range tạo dãy số"; "Giảng kỹ mục 3: Dùng biến chạy trong khối lệnh lặp"; "Giảng kỹ mục 4: Lặp lồng nhau và lưu ý thụt lề".
- Nhóm 2/mổ xẻ (2 mục): "Sơ đồ khối vòng lặp for trong bài" — thiếu ảnh sạch trong kho hình; "Ví dụ tính tổng bằng vòng lặp for" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 147. TH10_B21 — Bài 21: Câu lệnh lặp while
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Cấu trúc câu lệnh lặp while"; "Giảng kỹ mục 2: Cập nhật biến điều kiện tránh lặp vô hạn"; "Giảng kỹ mục 3: Ứng dụng nhập dữ liệu đến khi hợp lệ"; "Giảng kỹ mục 4: Lệnh break, continue và chọn for hay while".
- Nhóm 2/mổ xẻ (2 mục): "Sơ đồ khối vòng lặp while trong bài" — thiếu ảnh sạch trong kho hình; "Ví dụ cộng dồn đến khi vượt giới hạn" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 148. TH10_B22 — Bài 22: Kiểu dữ liệu danh sách
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khởi tạo danh sách"; "Giảng kỹ mục 2: Truy cập phần tử và độ dài danh sách"; "Giảng kỹ mục 3: Duyệt và thay đổi phần tử trong danh sách"; "Giảng kỹ mục 4: Thêm và xoá phần tử của danh sách".
- Nhóm 2/mổ xẻ (2 mục): "Hình minh hoạ danh sách và chỉ mục trong bài" — thiếu ảnh sạch trong kho hình; "Ví dụ nhập và xử lí danh sách điểm" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 149. TH10_B23 — Bài 23: Một số lệnh làm việc với dữ liệu danh sách
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Thêm phần tử vào danh sách bằng append và insert"; "Giảng kỹ mục 2: Xoá phần tử khỏi danh sách bằng remove và pop"; "Giảng kỹ mục 3: Sắp xếp danh sách bằng sort và reverse"; "Giảng kỹ mục 4: Lưu ý khi dùng các lệnh với danh sách".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ thêm và xoá phần tử trong danh sách điểm" — thiếu ảnh sạch trong kho hình; "Ví dụ sắp xếp danh sách điểm" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 150. TH10_B24 — Bài 24: Xâu kí tự
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm xâu kí tự"; "Giảng kỹ mục 2: Chỉ số và độ dài của xâu"; "Giảng kỹ mục 3: Cắt xâu con, nối xâu và lặp xâu"; "Giảng kỹ mục 4: Xâu không sửa trực tiếp được từng kí tự".
- Nhóm 2/mổ xẻ (2 mục): "Hình minh hoạ chỉ số của các kí tự trong xâu" — thiếu ảnh sạch trong kho hình; "Ví dụ cắt xâu con và nối xâu" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 151. TH10_B25 — Bài 25: Một số lệnh làm việc với xâu kí tự
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Chuyển đổi chữ hoa, chữ thường bằng upper và lower"; "Giảng kỹ mục 2: Tìm và đếm xâu con bằng find và count"; "Giảng kỹ mục 3: Tách và nối xâu bằng split và join"; "Giảng kỹ mục 4: Thay thế và cắt khoảng trắng bằng replace và strip".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ tách một câu thành các từ" — thiếu ảnh sạch trong kho hình; "Ví dụ chuẩn hoá dữ liệu nhập vào" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 152. TH10_B26 — Bài 26: Hàm trong Python
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Khái niệm và lợi ích của hàm"; "Giảng kỹ mục 2: Khai báo hàm bằng từ khoá def"; "Giảng kỹ mục 3: Gọi hàm"; "Giảng kỹ mục 4: Lệnh return và giá trị trả về".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ hàm tính diện tích hình chữ nhật" — thiếu ảnh sạch trong kho hình; "Ví dụ hàm in thông báo không trả về giá trị" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 153. TH10_B27 — Bài 27: Tham số của hàm
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Tham số và đối số"; "Giảng kỹ mục 2: Truyền đối số theo vị trí"; "Giảng kỹ mục 3: Truyền đối số theo tên tham số"; "Giảng kỹ mục 4: Giá trị mặc định của tham số".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ hàm chào có tham số tên và lời chào mặc định" — thiếu ảnh sạch trong kho hình; "Ví dụ truyền đối số theo tên" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 154. TH10_B28 — Bài 28: Phạm vi của biến
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Biến toàn cục"; "Giảng kỹ mục 2: Biến cục bộ"; "Giảng kỹ mục 3: Biến cùng tên và từ khoá global"; "Giảng kỹ mục 4: Lưu ý khi dùng biến trong hàm".
- Nhóm 2/mổ xẻ (2 mục): "Sơ đồ phạm vi biến trong bài" — thiếu ảnh sạch trong kho hình; "Ví dụ chương trình có biến cùng tên" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 155. TH10_B29 — Bài 29: Nhận biết lỗi chương trình
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Lỗi cú pháp"; "Giảng kỹ mục 2: Lỗi ngoại lệ"; "Giảng kỹ mục 3: Lỗi lôgic"; "Giảng kỹ mục 4: Đọc thông báo lỗi".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ chương trình báo lỗi cú pháp" — thiếu ảnh sạch trong kho hình; "Ví dụ chương trình chạy ra kết quả sai" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 156. TH10_B30 — Bài 30: Kiểm thử và gỡ lỗi chương trình
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Kiểm thử chương trình"; "Giảng kỹ mục 2: Chọn bộ dữ liệu kiểm thử"; "Giảng kỹ mục 3: Gỡ lỗi chương trình"; "Giảng kỹ mục 4: Kiểm thử lại sau khi sửa".
- Nhóm 2/mổ xẻ (2 mục): "Bảng bộ dữ liệu kiểm thử trong bài" — thiếu ảnh sạch trong kho hình; "Ví dụ gỡ lỗi bằng lệnh in trung gian" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 157. TH10_B31 — Bài 31: Thực hành viết chương trình đơn giản
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Phân tích bài toán"; "Giảng kỹ mục 2: Thiết kế thuật toán và hàm"; "Giảng kỹ mục 3: Viết chương trình"; "Giảng kỹ mục 4: Kiểm thử và hoàn thiện".
- Nhóm 2/mổ xẻ (2 mục): "Ví dụ chương trình mẫu trong bài" — thiếu ảnh sạch trong kho hình; "Các nhiệm vụ thực hành trong bài" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 158. TH10_B32 — Bài 32: Ôn tập lập trình Python
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Biến, kiểu dữ liệu, nhập và xuất"; "Giảng kỹ mục 2: Câu lệnh rẽ nhánh và câu lệnh lặp"; "Giảng kỹ mục 3: Xâu, danh sách và hàm"; "Giảng kỹ mục 4: Lỗi, kiểm thử và gỡ lỗi".
- Nhóm 2/mổ xẻ (2 mục): "Sơ đồ hệ thống kiến thức ôn tập" — thiếu ảnh sạch trong kho hình; "Bài tập tổng hợp cuối bài ôn tập" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 159. TH10_B33 — Bài 33: Nghề thiết kế đồ hoạ máy tính
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Công việc của nghề thiết kế đồ hoạ máy tính"; "Giảng kỹ mục 2: Sản phẩm và công cụ của nghề"; "Giảng kỹ mục 3: Phẩm chất và năng lực cần có"; "Giảng kỹ mục 4: Định hướng học tập và rèn luyện".
- Nhóm 2/mổ xẻ (2 mục): "Hình ảnh sản phẩm đồ hoạ trong bài" — thiếu ảnh sạch trong kho hình; "Hình ảnh người thiết kế làm việc" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 49 khoá, khớp).

### 160. TH10_B34 — Bài 34: Nghề phát triển phần mềm
- Nhóm 1 (4 thẻ): nhãn cũ đủ tên đề mục 4/4; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ mục 1: Công việc phát triển phần mềm"; "Giảng kỹ mục 2: Các vị trí trong nhóm phát triển phần mềm"; "Giảng kỹ mục 3: Phẩm chất và năng lực cần có"; "Giảng kỹ mục 4: Định hướng học tập và rèn luyện".
- Nhóm 2/mổ xẻ (2 mục): "Sơ đồ quy trình phát triển phần mềm" — thiếu ảnh sạch trong kho hình; "Hình ảnh nhóm phát triển phần mềm làm việc" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (49 khoá; manifest app 45 khoá, LỆCH có sẵn — xem mục chờ Đạo diễn).

### 161. ANH10_UNIT01 — Unit 1: Family Life
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ Language: Cụm phụ âm /br/, /kr/, /tr/ và từ vựng việc nhà"; "Giảng kỹ Grammar: Present simple và Present continuous"; "Giảng kỹ Reading và Skills: Lợi ích làm việc nhà, family routines".
- Nhóm 2/mổ xẻ (2 mục): "Bảng cụm phụ âm /br/, /kr/, /tr/ trong phần Language" — thiếu ảnh sạch trong kho hình; "Sơ đồ lợi ích của việc làm việc nhà trong phần Reading" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).

### 162. ANH10_UNIT02 — Unit 2: Humans and the Environment
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ Language: Cụm phụ âm /kl/, /pl/, /gr/, /pr/ và từ vựng môi trường"; "Giảng kỹ Grammar: will và be going to, passive voice"; "Giảng kỹ Reading và Skills: Green living và đề xuất cải thiện môi trường".
- Nhóm 2/mổ xẻ (2 mục): "Bảng cụm phụ âm /kl/, /pl/, /gr/, /pr/ trong phần Language" — thiếu ảnh sạch trong kho hình; "Sơ đồ lối sống xanh trong phần Reading Green living" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).

### 163. ANH10_UNIT03 — Unit 3: Music
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ Language: Trọng âm từ hai âm tiết và từ vựng âm nhạc"; "Giảng kỹ Grammar: Compound sentences, to-infinitive và bare infinitive"; "Giảng kỹ Reading và Skills: American Idol, blog trải nghiệm âm nhạc".
- Nhóm 2/mổ xẻ (2 mục): "Bảng trọng âm từ hai âm tiết trong phần Language" — thiếu ảnh sạch trong kho hình; "Sơ đồ các vòng thi American Idol trong phần Reading" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).

### 164. ANH10_UNIT04 — Unit 4: For a Better Community
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ Language: Trọng âm từ cùng cách viết và từ vựng cộng đồng"; "Giảng kỹ Grammar: Past simple và Past continuous với when, while"; "Giảng kỹ Reading và Skills: Tình nguyện, thư xin làm tình nguyện viên".
- Nhóm 2/mổ xẻ (2 mục): "Bảng trọng âm từ hai âm tiết cùng cách viết trong phần Language" — thiếu ảnh sạch trong kho hình; "Sơ đồ các hoạt động tình nguyện phổ biến của thanh thiếu niên" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).

### 165. ANH10_UNIT05 — Unit 5: Inventions
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ Language: Trọng âm danh từ ba âm tiết và từ vựng phát minh"; "Giảng kỹ Grammar: Present perfect, gerund và to-infinitive"; "Giảng kỹ Reading và Skills: Artificial Intelligence và công dụng phát minh".
- Nhóm 2/mổ xẻ (2 mục): "Bảng trọng âm danh từ ba âm tiết trong phần Language" — thiếu ảnh sạch trong kho hình; "Sơ đồ ứng dụng của trí tuệ nhân tạo trong phần Reading" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).

### 166. ANH10_UNIT06 — Unit 6: Gender Equality
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ Language: Trọng âm ba âm tiết và từ vựng bình đẳng giới"; "Giảng kỹ Grammar: Câu bị động với động từ khuyết thiếu"; "Giảng kỹ Reading: For an equal world và ba thách thức của phụ nữ".
- Nhóm 2/mổ xẻ (2 mục): "Bảng chuyển câu chủ động sang bị động với modal, Unit 6" — thiếu ảnh sạch trong kho hình; "Sơ đồ ba thách thức đối với phụ nữ trong Reading, Unit 6" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).

### 167. ANH10_UNIT07 — Unit 7: Viet Nam and International Organisations
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ Language: Trọng âm từ dài và từ vựng tổ chức quốc tế"; "Giảng kỹ Grammar: So sánh hơn và so sánh nhất của tính từ"; "Giảng kỹ Reading: UNICEF và các chương trình ở Việt Nam".
- Nhóm 2/mổ xẻ (2 mục): "Bảng so sánh hơn và so sánh nhất của tính từ, Unit 7" — thiếu ảnh sạch trong kho hình; "Sơ đồ các tổ chức quốc tế và mốc Việt Nam tham gia, Unit 7" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).

### 168. ANH10_UNIT08 — Unit 8: New Ways to Learn
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 1/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ Language: Trọng âm câu và từ vựng cách học mới"; "Giảng kỹ Grammar: Mệnh đề quan hệ xác định và không xác định"; "Giảng kỹ Reading: Laura và Kim bàn học trực tuyến, trực tiếp".
- Nhóm 2/mổ xẻ (2 mục): "Bảng đại từ quan hệ who, which, that, whose, Unit 8" — thiếu ảnh sạch trong kho hình; "Sơ đồ đối chiếu học trực tuyến và học trực tiếp, Unit 8" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).

### 169. ANH10_UNIT09 — Unit 9: Protecting the Environment
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 2/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ Language: Nhịp điệu câu và từ vựng môi trường"; "Giảng kỹ Grammar: Câu tường thuật reported speech"; "Giảng kỹ Reading: Bốn vấn đề môi trường lớn".
- Nhóm 2/mổ xẻ (2 mục): "Bảng lùi thì và đổi trạng từ trong câu tường thuật, Unit 9" — thiếu ảnh sạch trong kho hình; "Sơ đồ nguyên nhân, hậu quả bốn vấn đề môi trường, Unit 9" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).

### 170. ANH10_UNIT10 — Unit 10: Ecotourism
- Nhóm 1 (3 thẻ): nhãn cũ đủ tên đề mục 0/3; đã bổ sung `ten_the_hien_thi`: "Giảng kỹ Language: Ngữ điệu câu và từ vựng du lịch sinh thái"; "Giảng kỹ Grammar: Câu điều kiện loại một và loại hai"; "Giảng kỹ Reading: Bốn tờ rơi tour du lịch sinh thái".
- Nhóm 2/mổ xẻ (2 mục): "Bảng câu điều kiện loại một và loại hai, Unit 10" — thiếu ảnh sạch trong kho hình; "Sơ đồ hành vi của khách du lịch sinh thái, Unit 10" — thiếu ảnh sạch trong kho hình. Đã ghi `tham_chieu_anh` chờ ảnh đúng hình, không thay ảnh khác.
- Hash trường đọc trước/sau khớp (45 khoá; manifest app 45 khoá, khớp).
