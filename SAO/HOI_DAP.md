
## Sao nộp kiểm bổ sung 10:00 câu hỏi hình số mấy — 16/12/2026

- Em đã kiểm bổ sung điểm thầy chốt 10:00 trên 170/170 bài phần Sao, trên app live tải tươi **V1.24 BUILD 16/12/2026 10:03** (cơ chế xáo đã có trong `renderKnowledge` của BUILD này; DATA giống hệt bản 09:35). Cách kiểm: chạy hàm thật `buildQueue`/`renderKnowledge` của app bằng Node cho 170 bài × 3 mức (3.740 câu), đối chiếu số hàng màu của đáp án đúng với số chú thích; quét toàn bộ mc/tf/tf2/sa để không sót câu hình đánh số. Em không tự nhận kiểm mắt/mic.
- Phạm vi: **34 câu hình đánh số thật** (Địa lí 11: 19 câu "đánh số ①②③"; KTPL: 15 câu; Địa 12/Tin 10/Anh 10: 0 câu), trong đó 33 câu hỏi một số duy nhất, KTPL11_B03 là dạng nhiều cột số trong phương án. Dương tính giả ("quan trọng số 1", "số liệu", số hiệu Nghị quyết, số nhị phân…) đã loại kèm lí do trong báo cáo.
- Kết quả: cơ chế xáo mới kích hoạt **5/34 câu** (đạt cả mức 1–2); 10 câu không trùng nhờ vị trí gốc vốn lệch; **còn 18 câu trùng hàng đáp án đúng với số chú thích ở cả mức 1 và mức 2** vì biểu thức nhận diện chưa khớp dạng "được đánh số ①②③", "đánh số N (…)/thể hiện/cho biết", "tranh số N". Mức 3 số hàng tuyệt đối không trùng (hàng nhận định đúng 4–8) nhưng cơ chế xáo không chạy ở mức 3. Chi tiết mã bài + câu + số chú thích + hàng đúng + đề xuất mở rộng nhận diện nằm trong mục "Bổ sung 10:00" của báo cáo. Em không tự sửa DATA/đáp án/giọng đọc.
- Báo cáo cập nhật (giữ nguyên phần cũ, thêm mục bổ sung): `SAO/BAO_CAO_HANG_MAU_1612_SAO.md` 28.252 byte, MD5 `5a5b334263a99ae951935ffa4f5cb25b`, commit https://github.com/khaibcmttest-edu/kho-doi/commit/8dddf93475bceda2e4b71ffdaf82ac3d8afc388b — đã verify read-back khớp MD5 + dung lượng, phần cũ 10.503 byte nguyên vẹn. Nhờ Đạo Diễn nghiệm thu và gộp sửa cơ chế ạ.

— Sao, 16/12/2026
