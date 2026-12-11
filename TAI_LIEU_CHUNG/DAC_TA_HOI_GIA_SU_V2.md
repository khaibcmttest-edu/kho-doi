# ĐẶC TẢ TRỌN GÓI — "HỎI GIA SƯ" v2 (thầy gửi 22:19 ngày 11/12/2026)

Thầy gửi nguyên văn trong chat chính, yêu cầu: xem ý tưởng và đưa ra cách giải quyết + hướng làm. Trạng thái: CHỜ THẦY CHỐT HƯỚNG LÀM — chưa triển khai. GĐ1 live BUILD 21:23 giữ nguyên; GĐ2 cũ đã revert về 21:23 tối 11/12/2026.

## 1. Vị trí & trải nghiệm mobile-first
- Ngay dưới bộ chọn Môn → Khối → Bài (theo thứ tự ưu tiên môn chuẩn của thầy): 2 tab lớn [Gia sư dò bài] | [Hỏi gia sư].
- Tab "Hỏi gia sư": tương tác 2 chiều bằng giọng nói hoặc chữ.
- Dải 5 nhóm thẻ gợi ý động (vuốt ngang, tự sinh theo đúng đề mục SGK Kết nối tri thức với cuộc sống của bài đang chọn):
  1. Chốt ý từng mục SGK: tên các mục lớn (I, II, III...) làm nút bấm (vd "Giảng kỹ mục I: ...", "Phân biệt A và B ở mục II...").
  2. Mổ xẻ hình vẽ / Sơ đồ SGK: "Giải thích sơ đồ Hình [số hiệu hình SGK] trong bài" — mô tả từng mũi tên, giai đoạn khớp SGK.
  3. Bẫy hay sai khi làm bài thi: "Những lỗi hay nhầm lẫn nhất ở bài này là gì thầy?" — chỉ thẳng 2–3 bẫy trắc nghiệm Đúng/Sai thường gặp.
  4. Luyện phản xạ Đúng/Sai tại chỗ: "Đố em 1 nhận định Đúng/Sai để kiểm tra độ hiểu bài" — Gia sư đưa nhận định bẫy, học sinh trả lời, được sửa ngay.
  5. Liên hệ thực tiễn địa phương / Đời sống: "Ứng dụng kiến thức bài này vào thực tế như thế nào?".
- Khu vực hỏi tự do: nút Micro lớn ở trung tâm màn hình (nhận diện giọng nói tiếng Việt vi-VN) + ô nhập chữ dự phòng bên dưới + khung hội thoại bong bóng có nút [Nghe lại] ở mỗi câu trả lời.

## 2. Quy tắc sư phạm 4 tình huống (system instruction)
- Khóa phạm vi bài học: nạp ngầm toàn bộ dữ liệu SGK của đúng bài đang chọn làm vùng kiến thức chuẩn; Gia sư tự xưng "thầy", gọi học sinh là "em".
- Tình huống 1 — Hỏi khái niệm / Cơ chế: cấu trúc 3 ý ngắn gọn (Định nghĩa chuẩn SGK → Bản chất dễ hiểu → 1 ví dụ thực tế), giới hạn 3–4 câu (~60–90 từ/lượt).
- Tình huống 2 — Đọc nguyên câu bài tập / Đề trắc nghiệm nhờ giải hộ: khóa đáp án cuối cùng, chia nhỏ thành 2 câu hỏi dẫn dắt từng bước để học sinh tự chốt kết quả (chống chép bài).
- Tình huống 3 — Học sinh hiểu nhầm / Nói sai bản chất: đính chính trực diện ngay câu đầu ("Chưa chính xác em nhé..."), giải thích lại đúng chuẩn SGK, hỏi ngược 1 câu kiểm tra ngắn.
- Tình huống 4 — Học sinh báo mất gốc / Chưa hiểu bài: chế độ "Giảng bài thu nhỏ" — chia bài thành từng ý nhỏ, giảng xong 1 ý dừng lại hỏi xác nhận rồi mới qua ý tiếp theo.
- Hỏi ngoài phạm vi bài/môn: nhắc nhẹ, kéo về đúng trọng tâm bài đang chọn.

## 3. Khóa giọng đọc 100% hệ giọng Thái Sơn
- Toàn bộ lời thoại giải đáp (cả chế độ AI lẫn Nội tại) chỉ dùng giọng nam Thái Sơn tự tạo trong hệ thống của thầy (tốc độ ~15 ký tự/giây, ngữ điệu thầy giáo ấm áp), tuyệt đối không gắn bộ chọn đổi giọng, không rơi sang giọng mặc định khác của thiết bị.
- Tự động chuẩn hóa phát âm ký hiệu/thuật ngữ khoa học trước khi đọc (ADN, mARN, tARN, ATP, CO2, H2O, O2, N2...).
- Cache audio vào IndexedDB, bắt buộc lưu đúng sampleRate (resample chuẩn về 24 kHz kèm tag phiên bản cache mới) để phát mượt, không chậm tiếng trên Safari iPhone và Android.

## 4. Cơ chế chạy song song (xoay vòng key AI + nội tại không key)
- Luồng 1 (có API Key Gemini): dùng chung danh sách nhiều key xoay vòng tự động (lưu cục bộ localStorage hoặc cấu hình Admin; tự chuyển key khi gặp lỗi 429/hết lượt, tự dò model Flash khả dụng theo từng key).
- Luồng 2 (Nội tại — không cần key / hết lượt key):
  - Dữ liệu từng bài SGK (đóng gói bảo vệ chống đọc thô) bổ sung trường `hoi_dap_chuyen_sau` gồm: `the_goi_y_dong` (5 nhóm thẻ), `giai_thich_tung_muc_sgk` (kèm mảng `tu_khoa_mo_rong` gồm cả từ đồng nghĩa/cách nói đời thường), `mo_xe_so_do`, `bay_sai_thi_cu`, `lien_he_thuc_tien`, `luyen_phan_xa_dung_sai`.
  - Không có key: bộ máy nội tại tách từ khóa câu hỏi, so khớp điểm cao nhất trong `hoi_dap_chuyen_sau` của bài, phát giọng Thái Sơn đọc câu trả lời chuẩn xác; không khớp từ khóa nào thì đọc phần tóm tắt trọng tâm kèm gợi ý 3 câu hỏi chính của bài, tuyệt đối không báo lỗi đứng app.

## 5. Minh chứng & quản trị chuẩn trochoi
- Nút "Lưu ảnh phiếu tự học" xuất file PNG có Watermark mờ chéo (Họ tên, Lớp, Bài, Số câu đã hỏi, Chế độ AI/Nội tại, Giờ học, Mã máy) để nộp vào nhóm Zalo lớp.
- Đồng bộ thống kê các mục/câu hỏi học sinh hỏi nhiều nhất lên Firebase `edumaster-online` (giữ nguyên rules mở hiện tại) để giáo viên xem trên Panel Admin 2 tầng và điều chỉnh nội dung giảng trên lớp.

## 6. Cấu trúc JSON mẫu (Đạo diễn nhân bản cho tất cả các môn)
- `ma_bai` (vd "SH11_B01"), `ten_bai`, `tom_tat_sgk`, `hoi_dap_chuyen_sau`:
  - `the_goi_y_dong`: 5 mục, mỗi mục {nhom 1–5, loai, nhan_the, cau_hoi_kich_hoat}.
  - `giai_thich_tung_muc_sgk`: [{ma_muc ("MUC_I"), tieu_de_muc, tu_khoa_mo_rong [...], loi_giai_thich_thai_son}].
  - `mo_xe_so_do`: [{so_hieu_hinh ("Hình 1.1 & Hình 1.2"), tu_khoa_mo_rong [...], loi_giai_thich_thai_son}].
  - `bay_sai_thi_cu`: [{tu_khoa_mo_rong [...], loi_giai_thich_thai_son}].
  - `lien_he_thuc_tien`: [{tu_khoa_mo_rong [...], loi_giai_thich_thai_son}].
  - `luyen_phan_xa_dung_sai`: [{id ("SH11_B1_PX1"), nhan_dinh, tu_khoa_dap_an [...], giai_thich_chuan}].

## Hướng làm Đạo diễn đề xuất (gửi thầy 22:19 ngày 11/12/2026, chờ thầy chốt)
- Nấc 1 — Làm mẫu 1 bài SH11_B01 đúng khung trên: viết đủ JSON + sinh gói giọng Thái Sơn cho toàn bộ chữ cố định + dựng giao diện mới (2 tab, 5 nhóm thẻ vuốt ngang, mic lớn, bong bóng chat + Nghe lại, đố Đúng/Sai tương tác). Thầy nghe thử trên điện thoại rồi chốt mẫu mới nhân bản.
- Nấc 2 — Chế độ Nội tại hoàn thiện (không cần key): khớp từ khóa mở rộng, đọc câu trả lời Thái Sơn đã gói; không khớp thì đọc tóm tắt trọng tâm + gợi 3 câu hỏi, không đứng app. Cache IndexedDB resample 24kHz + tag phiên bản. Xong 1 môn rồi chia đội viết cho 849 bài (5 bạn + tro_ly viết chữ).
- Nấc 3 — Chế độ AI: Gemini viết câu trả lời theo đúng 4 tình huống, key xoay vòng, hết lượt về nội tại. Giọng đọc cho câu AI là nút thắt (xem ghi chú dưới): làm thử 2 phương án rồi để thầy nghe và chọn; tạm thời không dùng giọng máy trình duyệt, không dùng Charon.
- Nấc 4 — Minh chứng & quản trị: phiếu tự học PNG watermark + thống kê Firebase lên Panel Admin.
- Nút thắt phải nói thẳng: giọng Thái Sơn sinh bằng VieNeu trên máy tính, không chạy trực tiếp trên điện thoại học sinh; Gemini TTS chỉ có giọng Charon chứ không có Thái Sơn. Nên câu trả lời AI sinh ra (văn bản mới mỗi lần) muốn đọc bằng giọng Thái Sơn thì chỉ có 2 đường: (1) ráp từ các mảnh Thái Sơn đã gói sẵn — chỉ được khi câu nằm trong kho; (2) chạy VieNeu ngay trên máy học sinh — được mọi câu chữ nhưng file model nặng, phải thử thật trên điện thoại xem có mượt không.

## CHỐT BỔ SUNG (thầy chốt 22:23 ngày 11/12/2026)
- Giọng đọc: NỘI TẠI = Thái Sơn; AI = giọng miền Nam là được (nới chốt 100% Thái Sơn ở chế độ AI trong đặc tả v2 — nút thắt giọng AI coi như gỡ, không cần ráp mảnh hay VieNeu trên máy cho AI nữa).
- Thứ tự làm: làm mẫu bài SH11_B01 (thầy duyệt hướng) → LÀM NỘI TẠI TRƯỚC, GIAO ĐỘI LÀM NỘI TẠI → sau đó nghiên cứu gắn key như thế nào rồi làm AI.
- Lỗi thầy báo cùng lúc: GĐ1 thiếu môn Tiếng Anh trong ô chọn môn dù kho đã có đủ 30 Unit — đã sửa (thêm "Tiếng Anh" vào SUBJECTS, trước CNCN) + gỡ các dòng ghi chú trên trang chủ theo luật không ghi chú, cùng 1 bản đẩy.
