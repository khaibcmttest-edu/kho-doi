# Kế hoạch giọng Thái Sơn toàn bộ app Gia sư AI dò bài

- Phạm vi nội tại: 850 bài, 32.901 lượt đoạn đọc theo đúng qParts/aParts của 3 mức, 28.121 đoạn duy nhất, 2.245.513 ký tự.
- Ước tính tiếng: khoảng 41,6 giờ; MP3 32 kbps khoảng 0,60 GB toàn kho, trung bình khoảng 0,70 MB/bài, tải theo gói từng bài nên điện thoại không tải toàn bộ.
- Tốc độ sinh đo thật: hai gói đầu 84 đoạn trong khoảng 9 phút; thử batch 12 đoạn mất 123,6 giây. Toàn bộ ước tính 50-80 giờ máy một luồng tùy độ dài đoạn, chưa kể kiểm chứng.
- Thứ tự lô: Công nghệ nông nghiệp, Sinh học, Vật lí, Toán, Ngữ văn, Hoá học, Lịch sử, Địa lí, Kinh tế & Pháp luật, Tin học, Quốc phòng – An ninh, Công nghệ công nghiệp cuối.
- Cách chạy tiếp: dùng gen_thai_batch.py với venv vieneu_spike; cache đoạn theo hash để tái dùng đoạn trùng; chỉ ghi bài vào audio/packs.json khi đủ mọi đoạn và pack đã dựng; đẩy pack + manifest + packs.json từng lô, đối chiếu raw/live.
- App không dùng giọng máy: đã gỡ nút chọn/nghe thử và speechSynthesis; bài chưa đủ gói ghi rõ chưa hoàn thiện; phần AI động không đọc bằng giọng máy.
