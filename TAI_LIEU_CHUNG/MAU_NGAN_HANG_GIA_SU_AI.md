# Mẫu ngân hàng câu hỏi Gia sư AI dò bài — chuẩn nộp bài

Mỗi bài = 1 file JSON, tên file: `<MÔN><KHỐI>_BAI<ss>.json` (vd `VAN11_BAI7.json`,
`ANH10_UNIT1.json`, `HOA12_BAI26.json`). Đặt file vào thư mục của mình trên kho đội,
thư mục con `NGAN_HANG_TU_LIEU/`. Xong bài nào ghi vào HOI_DAP.md của mình bài đó để
Đạo diễn nghiệm thu.

## Cấu trúc 1 file (đúng y hệt mẫu này)

```json
{
  "mon": "Ngữ văn",
  "khoi": 11,
  "so": "7",
  "ten": "Ghi chép và tưởng tượng trong kí",
  "mc": [
    ["Câu hỏi trắc nghiệm...", ["Phương án A.", "Phương án B.", "Phương án C.", "Phương án D."], 2],
    ["...", ["...", "...", "...", "..."], 0]
  ],
  "tf": ["Tình huống ... Xét tính đúng/sai của mỗi ý sau:",
    ["Ý a.", "Ý b.", "Ý c.", "Ý d."],
    [true, false, true, false]],
  "tf2": ["Tình huống khác ... Xét tính đúng/sai của mỗi ý sau:",
    ["Ý a.", "Ý b.", "Ý c.", "Ý d."],
    [true, true, false, false]],
  "sa": [["Câu trả lời ngắn...", "Đáp án ngắn..."], ["...", "..."]]
}
```

- `mc`: ĐÚNG 6 câu, mỗi câu 4 lựa chọn, số thứ 3 là vị trí đáp án đúng (0=A, 1=B, 2=C, 3=D).
  Đáp án đúng rải đều A/B/C/D trong 6 câu (không dồn 1 đáp án quá 2 lần, không để
  đáp án đúng toàn ở 1 vị trí). Câu hỏi lấy từ nội dung SGK đúng bài đó.
- `tf`, `tf2`: mỗi chùm 1 tình huống + 4 ý Đúng/Sai. 4 ý KHÔNG được cùng Đúng hoặc cùng
  Sai (chuẩn: 2 Đúng 2 Sai, hoặc 3–1). Hai chùm khác tình huống nhau.
- `sa`: 2 câu trả lời ngắn kèm đáp án ngắn. Bài nào không hợp thì để `"sa": []`.
- `img`: không cần nộp (Đạo diễn tự nối hình SGK sau).

## Ví dụ thật đã chạy trong app (CNNN 10 Bài 1) — chép đúng cấu trúc này

```json
{
  "mon": "Công nghệ nông nghiệp", "khoi": 10, "so": "1",
  "ten": "Giới thiệu về trồng trọt",
  "mc": [
    ["Quan sát hình một số hoạt động cơ giới hoá trong trồng trọt ở Việt Nam (Hình 1.5 SGK), chú thích số 3 là hoạt động nào?",
     ["Làm đất bằng máy cày, bừa.", "Cấy lúa bằng máy cấy.",
      "Phun thuốc trừ sâu bằng máy bay không người lái.",
      "Thu hoạch lúa bằng máy gặt, đập liên hợp."], 2]
  ],
  "tf": ["Nhóm học sinh lớp 10A tìm hiểu về trồng trọt ứng dụng công nghệ cao tại địa phương. Xét tính đúng/sai của mỗi ý sau:",
    ["Trồng trọt có vai trò đảm bảo an ninh lương thực.",
     "Nông nghiệp 4.0 chỉ thay đổi phương thức sản xuất từ truyền thống sang hiện đại mà không thay đổi cách thức quản lí nông nghiệp.",
     "Tưới nhỏ giọt, tưới phun sương, tưới phun mưa là ba phương pháp tưới nước tự động, tiết kiệm đang được áp dụng phổ biến trong trồng trọt.",
     "Công nghệ nhà kính làm tăng việc sử dụng thuốc bảo vệ thực vật trong trồng trọt."],
    [true, false, true, false]],
  "tf2": ["Một hợp tác xã đầu tư hệ thống tưới nhỏ giọt và nhà lưới cho vườn cây ăn quả. Xét tính đúng/sai của mỗi ý sau:",
    ["Tưới nhỏ giọt thuộc nhóm phương pháp tưới nước tự động, tiết kiệm đang được áp dụng phổ biến trong trồng trọt.",
     "Cơ giới hoá trồng trọt mới được áp dụng ở khâu thu hoạch, chưa được áp dụng ở các khâu làm đất, gieo trồng và chăm sóc.",
     "Công nghệ nhà kính khiến cây trồng phụ thuộc hoàn toàn vào thời tiết bên ngoài.",
     "Người lao động trong trồng trọt cần có khả năng sử dụng, vận hành các thiết bị, máy móc trong trồng trọt."],
    [true, false, false, true]],
  "sa": []
}
```

## Riêng môn Văn (SGK Ngữ văn, Kết nối tri thức)

- Câu hỏi bám đúng bài: tác giả, thể loại, đặc điểm thể loại, chi tiết trong tác phẩm,
  biện pháp nghệ thuật, ý nghĩa, cách ghi chép/tưởng tượng (với bài kí)...
- Đáp án lấy từ SGK/bài học, KHÔNG bịa. Chỗ nào SGK không nói rõ thì bỏ câu đó,
  không tự suy ra đáp án. Giáo viên là cao nhất về đáp án.

## Riêng môn Tiếng Anh (SGK Global Success)

- Câu hỏi và đáp án HOÀN TOÀN bằng tiếng Anh (kể cả tình huống tf/tf2).
- Bám đúng Unit: từ vựng, ngữ pháp, phát âm, đọc hiểu của Unit đó.
- File ngân hàng thô 2.400 câu (en_bank.json) chỉ là nguyên liệu tham khảo — phải xếp
  đúng Unit, câu nào không rõ thuộc Unit nào thì bỏ, không gán bừa.
- Tên Unit đối chiếu đúng SGK Global Success (không nhớ thì mở SGK ra xem, kho SGK
  trên kho đội đã có đủ 3 khối).

## Riêng 2 bài Hoá ôn tập

- Hoá 12 Bài 26 (Ôn tập chương 7) và Bài 30 (Ôn tập chương 8): 6 câu mc tổng hợp
  kiến thức cả chương, tf/tf2 là tình huống vận dụng kiến thức chương đó.
