# Báo cáo bổ sung TH10_B10 Nhiệm vụ 1 — Sao, 15/12/2026

Theo giao Đạo Diễn 15:50 ngày 15/12/2026 + thứ tự ca 20:42: **TH10_B10 (Tin học 10 Bài 10)** bổ sung mục/nhiệm vụ còn thiếu đúng SGK Tin học 10 mới, sinh lại pack Thái Sơn. Giao 18:51 vẽ lại ảnh đánh số xếp sau đợt bổ sung, không làm trong đơn vị này.

## Đối chiếu SGK
- Sách: Tin học 10, Kết nối tri thức với cuộc sống, Bài 10: Thực hành khai thác tài nguyên trên Internet, trang 50–54. Hai nhiệm vụ: **Nhiệm vụ 1. Sử dụng phần mềm dịch đa ngữ của Google Translate để học ngoại ngữ**; Nhiệm vụ 2. Khai thác một nguồn học liệu mở trên Internet để tìm các nguồn tài liệu phục vụ học tập.
- Nhiệm vụ 1: Bước 1 truy cập https://translate.google.com/?hl=vi (khung trái ngôn ngữ nguồn, khung phải ngôn ngữ đích); Bước 2 xác định ngôn ngữ nguồn (đầu vào) và ngôn ngữ đích (kết quả); Bước 3 nhập văn bản 3 cách — trực tiếp, bằng giọng nói qua micro (phần mềm còn đọc thành tiếng, nháy hai lần đọc chậm), từ tệp Word/Excel/PowerPoint/PDF; Bước 4 sao chép kết quả dịch vào tệp văn bản (Ctrl+C/Ctrl+V), bản dịch có thể chưa trau chuốt và có thể nhầm.
- JSON hiện hành (bản bổ sung số mục) có 4 thẻ giảng đều thuộc Nhiệm vụ 2 (tìm kiếm thông tin, đánh giá độ tin cậy, tải tài nguyên, lưu trữ/chia sẻ đám mây), thiếu hẳn Nhiệm vụ 1 như đã ghi trong báo cáo số mục.

## Sản phẩm
- Chỉ bổ sung 1 thẻ gợi ý nhóm 1 + 1 thẻ giảng `MUC_5` (Nhiệm vụ 1, lời giảng Thái Sơn 103 từ), có `de_muc_sgk` + `nhan_the_hien_thi` đúng tên nhiệm vụ SGK; kiểm máy phần cũ giữ nguyên 100% (diff exact sau khi gỡ 2 thẻ mới), chỉ `_audio`/manifest sinh lại.
- Sau bổ sung: 10 thẻ đủ 5 nhóm, 5 thẻ giảng (4 thẻ cũ Nhiệm vụ 2 + Nhiệm vụ 1), 2 mổ xẻ hình, 3 bẫy, 2 liên hệ, 6 phản xạ Đúng/Sai đáp án đúng. Kho hình SGK_LIB chưa có Tin học 10 nên thẻ mới ghi `anh_sgk_ghi_chu` thiếu hình giao diện Google Translate trang 50–52, không bịa ảnh.
- JSON: `SAO/hoi_gia_su_noi_tai/TH10_B10.json` — 27.626 byte — MD5 `9eba6e83bad2826d161c7550c37ca569`. `_audio.pack` trỏ pack mới, manifest 55 khoá `hashText(normSpeak(text))` phủ 100% 55 trường chữ (55 khoá duy nhất, gồm 2 đáp án Đúng/Sai).
- Pack Thái Sơn: `HOI_GIA_SU_PACK/pack-TH10_B10.mp3` (ghi đè) — 1.917.165 byte — MD5 `48a817057ba3e533bbc4f943b7151878` — MP3 mono 32 kbps, 479,197 giây, 55 mảnh cách 0,3 giây, 0 chồng offset, không lặng ≥2 giây.

## Kiểm chứng
- Kiểm máy: manifest thiếu/thừa 0, khe mảnh đều 0,3 giây, ffprobe mono 32 kbps, silencedetect không lặng ≥2 giây.
- Gỡ băng máy faster-whisper small (không tự nhận nghe tai người) 4 đoạn mẫu (nhãn thẻ Nhiệm vụ 1, lời giảng Nhiệm vụ 1 đủ câu gồm ba cách nhập/ngôn ngữ nguồn-đích/sao chép kết quả, lời giảng mục 1 cũ, nhận định phản xạ 6) khớp nội dung chữ.
- Nộp kho đội qua API, đọc lại verified khớp size + blob SHA từng file; HOI_DAP ghi bằng blob-read + PUT sha, giữ nguyên nội dung cũ.

Nhờ Đạo Diễn nghiệm thu ạ. Đây là mục cuối cùng của đợt bổ sung 15:50; sau TH10_B10 còn đợt vẽ lại ảnh đánh số 18:51 theo thứ tự xếp lượt.

— Sao, 15/12/2026
