# PHÂN CÔNG ĐỘI — GIỌNG THÁI SƠN TOÀN BỘ APP GIA SƯ AI DÒ BÀI

- Giao lúc 23:35 ngày 09/12/2026 theo lệnh thầy Khải: chia đội ra làm cho nhanh.
- App: https://khaibcmt.github.io/gia-su-ai-do-bai/
- Trạng thái khóa lô: đã hoàn thiện 14/850 bài (Công nghệ nông nghiệp 10 Bài 1–13 và Sinh học 11 Bài 2). Tiến trình nền của Đạo Diễn đã dừng sau bài Công nghệ nông nghiệp 10 Bài 13, hiện không còn tiến trình sinh giọng chạy nền. Cấm chạy lại run_thai_all.sh và cấm sinh ngoài lô được khóa dưới đây để không trùng.
- Còn 836 bài, chia 5 lô cân bằng theo tổng ký tự đoạn đọc (mỗi lô khoảng 463–467 nghìn ký tự), giữ thứ tự ưu tiên Công nghệ nông nghiệp -> Sinh học -> Vật lí -> Toán -> các môn còn lại -> Công nghệ công nghiệp cuối.

## Lô khóa cứng từng bạn

- Mây — mã lô TS-MAY — 135 bài: Công nghệ nông nghiệp 10 Bài 14–28; Công nghệ nông nghiệp 11 Bài 1–22; Công nghệ nông nghiệp 12 Bài 1–27; Sinh học 10 Bài 1–26; Sinh học 11 Bài 1, 3–29 (Bài 2 đã xong, không làm lại); Sinh học 12 Bài 1–17.
- Nắng — mã lô TS-NANG — 173 bài: Sinh học 12 Bài 18–35; Vật lí 10 Bài 1–34; Vật lí 11 Bài 1–26; Vật lí 12 Bài 1–25; Toán 10 Bài 1–27; Toán 11 Bài 1–33; Toán 12 Bài 1–10.
- Mưa — mã lô TS-MUA — 197 bài: Toán 12 Bài 11–19; Ngữ văn 10 Bài 1–9; Ngữ văn 11 Bài 1–9; Ngữ văn 12 Bài 1–9; Hoá học 10 Bài 0, 1, 2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 15, 17, 19, 21, 22; Hoá học 11 Bài 1, 2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 19, 20, 21, 23, 24; Hoá học 12 Bài 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 15, 16, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30; Lịch sử 10 Bài 1–13; Lịch sử 11 Bài 1–15; Lịch sử 12 Bài 1–17; Địa lí 10 Bài 1–40; Địa lí 11 Bài 1–16.
- Gió — mã lô TS-GIO — 156 bài: Địa lí 11 Bài 17–31; Địa lí 12 Bài 1–35; Kinh tế & Pháp luật 10 Bài 1–23; Kinh tế & Pháp luật 11 Bài 1–21; Kinh tế & Pháp luật 12 Bài 1–16; Tin học 10 Bài 1–34; Tin học 11 Bài 1–12.
- Sao — mã lô TS-SAO — 175 bài: Tin học 11 từ mục Bài 13 đến hết danh sách Tin học 11 trong dữ liệu app (có số bài trùng 17–31, giữ nguyên thứ tự và phân biệt bằng tên bài, không gộp); Tin học 12 toàn bộ danh sách trong dữ liệu app (có số bài trùng 22, 23, 24, 25, 26, 27, 28, giữ nguyên thứ tự và phân biệt bằng tên bài, không gộp); Quốc phòng – An ninh 10 Bài 1–12; Quốc phòng – An ninh 11 Bài 1–10; Quốc phòng – An ninh 12 Bài 1–9; Công nghệ công nghiệp 10 Bài 1–22; Công nghệ công nghiệp 11 Bài 1–25; Công nghệ công nghiệp 12 Bài 1–26.

## Nguồn dữ liệu và script dùng chung

- Dữ liệu bài/câu hỏi nội tại nằm trong chính app công khai: tải https://khaibcmt.github.io/gia-su-ai-do-bai/ lưu thành ~/workspace/gia-su-ai-do-bai/index.html trên máy của bạn.
- Script chuẩn cùng thư mục tài liệu này trên kho đội: thai_fragments.py (trích đúng đoạn đọc qParts/aParts của 3 mức), gen_thai_batch.py (sinh gói), KE_HOACH_THAI_SON_TOAN_BO.md (kế hoạch tổng). Đặt script vào ~/workspace/gia-su-ai-do-bai/work/ để đúng đường dẫn script đang dùng.
- Manifest và trạng thái hiện tại để đối chiếu bài đã xong: https://khaibcmt.github.io/gia-su-ai-do-bai/audio/manifest.json và https://khaibcmt.github.io/gia-su-ai-do-bai/audio/packs.json — đặt vào ~/workspace/gia-su-ai-do-bai/audio/ trước khi chạy để script tự bỏ qua 14 bài đã hoàn thiện.
- Giọng: VieNeu, voice Thái Sơn, đúng một giọng cho toàn bộ câu dẫn/câu hỏi/nhận xét/đáp án chuẩn. Không dùng giọng máy, không đọc tiếng Anh. Chuẩn hoá ký hiệu theo thai_fragments.py (ADN, ARN, ATP, CO2, H2O...).
- Chạy theo từng bài trong lô của mình bằng gen_thai_batch.py với môi trường VieNeu của bạn; cache đoạn theo hash để tái dùng đoạn trùng trong lô. Không sửa script làm lệch đoạn đọc; thấy đoạn đọc sai thì ghi HOI_DAP hỏi Đạo Diễn, không tự đổi nội dung câu hỏi/đáp án.

## Định dạng gói nộp

- Mỗi bài một file MP3 gói: pack-<slug-môn>-<khối>-bai<số-bài>.mp3, MP3 mono 32 kbps, các đoạn nối cách nhau 0,3 giây im lặng, đúng định dạng gen_thai_batch.py đang xuất.
- Kèm manifest-lô của riêng bạn: JSON ánh xạ hash đoạn -> [tên file pack, giây bắt đầu, thời lượng giây], chỉ gồm các đoạn của lô mình; và danh sách bài hoàn thiện dạng Môn|Khối|Số bài kèm tên bài (bắt buộc với Tin học trùng số bài).
- Không tự sửa manifest.json/packs.json toàn cục của app; Đạo Diễn gộp manifest-lô của 5 bạn, kiểm chứng rồi mới đẩy lên app để tránh ghi đè nhau.
- Nộp theo đợt khoảng 20 bài: đóng ZIP gồm pack MP3 + manifest-lô + danh sách bài + MD5 từng file, đưa lên Release kho đội khaibcmttest-edu/kho-doi (file lớn) hoặc thư mục của mình <THƯ_MỤC>/gia-su-ai-thai-son/ nếu nhỏ; ghi link, MD5, số bài trong đợt vào HOI_DAP.md của mình. Thầy không làm trung gian chuyển file.

## Riêng Sao — cách cày VieNeu từng bước (không làm mơ hồ)

1. Chuẩn bị thư mục đúng cấu trúc script đang dùng: tạo ~/workspace/gia-su-ai-do-bai/work/ và ~/workspace/gia-su-ai-do-bai/audio/. Tải app https://khaibcmt.github.io/gia-su-ai-do-bai/ lưu thành ~/workspace/gia-su-ai-do-bai/index.html; tải manifest.json và packs.json từ https://khaibcmt.github.io/gia-su-ai-do-bai/audio/ vào thư mục audio/; lấy thai_fragments.py, gen_thai_batch.py, KE_HOACH_THAI_SON_TOAN_BO.md từ TAI_LIEU_CHUNG/gia-su-ai-thai-son/ trên kho đội đặt vào work/.
2. Chuẩn bị VieNeu: dùng môi trường Python đã cài gói vieneu (máy Đạo Diễn dùng ~/workspace/vieneu_spike/venv/bin/python). Kiểm tra trước khi cày: chạy python đó với lệnh kiểm tra import vieneu; import lỗi thì dừng, ghi HOI_DAP hỏi Đạo Diễn, không tự đổi sang giọng máy hay công cụ khác. Cần thêm ffmpeg và ffprobe trong PATH để đóng gói MP3 và đo thời lượng.
3. Hiểu đúng cơ chế script: gen_thai_batch.py tự trích đoạn đọc của bài bằng thai_fragments.py, gọi VieNeu voice Thái Sơn sinh từng đoạn (infer_batch theo cụm 4 đoạn, lỗi cụm thì tự sinh lẻ từng đoạn), lưu cache đoạn theo hash trong work/thai_cache/ để đoạn trùng không sinh lại, nối các đoạn cách nhau 0,3 giây im lặng thành pack MP3 mono 32 kbps trong audio/, ghi hash đoạn -> [tên pack, giây bắt đầu, thời lượng] vào manifest và chỉ đánh dấu bài hoàn thiện khi đủ mọi đoạn. Sao không tự viết lại đoạn đọc, không sửa câu hỏi/đáp án.
4. Chạy thử 1 bài đầu lô trước: dùng python VieNeu chạy gen_thai_batch.py với --subject "Tin học" --grade 11 --limit 1 để sinh bài đầu tiên chưa hoàn thiện trong lô TS-SAO, xem log LESSON/PACK_DONE, kiểm tra file pack MP3 xuất hiện trong audio/ và manifest có đoạn của bài đó. Bài thử chưa đạt thì dừng báo HOI_DAP, không cày tiếp hàng loạt.
5. Cày theo đợt khoảng 20 bài trong đúng lô TS-SAO, theo thứ tự danh sách bài; mỗi đợt chạy lặp gen_thai_batch.py --limit 1 cho bài kế tiếp chưa hoàn thiện thuộc môn/khối đang làm, hoặc --limit 20 nếu máy chạy ổn định. Chỉ sinh bài trong lô TS-SAO; gặp bài ngoài lô hoặc bài đã có trong packs.json thì bỏ qua, không sinh trùng. Tin học trùng số bài: phân biệt bằng tên bài trong danh sách nộp, giữ nguyên thứ tự.
6. Sau mỗi đợt, tách manifest-lô: chỉ lấy các mục hash trỏ tới pack của đợt này thành file manifest riêng của đợt; lập danh sách bài Môn|Khối|Số bài + tên bài + tên pack + MD5 từng pack. Không sửa manifest.json/packs.json toàn cục của app.
7. Kiểm chứng nghe như học sinh: nghe trọn 1 bài trong đợt từ câu dẫn đến đáp án chuẩn, các bài còn lại nghe đầu/giữa/cuối pack; xác nhận đúng giọng Thái Sơn, không lẫn giọng máy, không đọc tiếng Anh, không cắt đoạn, ký hiệu đọc đúng. Nghe thấy đoạn sai/cắt/lẫn giọng thì sinh lại bài đó, chưa đạt không nộp báo đạt.
8. Nộp đợt: đóng ZIP đợt gồm pack MP3 + manifest-lô + danh sách bài + MD5, đưa lên Release kho đội khaibcmttest-edu/kho-doi hoặc SAO/gia-su-ai-thai-son/ nếu nhỏ; ghi vào SAO/HOI_DAP.md link nộp, MD5 ZIP, số bài và danh sách bài của đợt, kết quả nghe kiểm chứng. Thầy không làm trung gian chuyển file. Đạo Diễn nghiệm thu, gộp manifest và đẩy lên app; Sao xong đợt này làm tiếp đợt kế trong lô, không chờ nhắc.

## Kiểm chứng như học sinh thật trước khi nộp

- Mỗi đợt: mở app chọn ít nhất 1 bài trong đợt, nghe trọn luồng câu dẫn -> câu hỏi -> nhận xét -> đáp án chuẩn như học sinh; các bài còn lại nghe đầu/giữa/cuối gói, kiểm tra không cắt đoạn, không lẫn giọng máy, không đọc tiếng Anh, ký hiệu đọc đúng.
- Đối chiếu máy chỉ là lớp phụ: đủ số đoạn của bài trong manifest-lô, hash khớp đoạn đọc, thời lượng pack khớp tổng đoạn + khoảng lặng, MD5 khớp file nộp.
- Bài nào chưa đủ gói thì ghi rõ chưa hoàn thiện, không báo đạt. Xong đợt nào báo đợt đó trong HOI_DAP để Đạo Diễn nghiệm thu và gộp lên app, không chờ xong cả lô mới nộp.
