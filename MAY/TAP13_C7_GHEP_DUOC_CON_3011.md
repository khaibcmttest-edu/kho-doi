# GHÉP TAY CÂY ĐƯỚC [CON] VÀO KHUNG CẢNH 7 TẬP 13 — ĐỦ ĐÚNG 35/35

**Tập:** Mùa 3 Tập 13 "Bàn Tay Xanh Yêu Thiên Nhiên", Cảnh 7 (tập kết mùa)
**Ngày:** 30/11/2026 — ca worker ghép tay (Mây), theo quyết định Đạo diễn ca 11:12 ngày 30/11/2026: chọn phương án (a) — bổ sung Cây Đước [con] bằng GHÉP TAY cho đủ đúng 35/35 (không chọn (b) chấp nhận 34/35).
**Khung gốc:** `MAY_SINHCON_TAP13_CANH07_KEYFRAME_35_v3_gheptay_35.png` (MD5 `f0bbd87699237db89a27ad9a7f816166`, 1920×1280) — 34/35, thiếu đúng Cây Đước [con]. **File gốc không đụng tới (MD5 giữ nguyên, đã kiểm chứng lại sau khi làm).**

## Kết luận trước — ĐẠT 35/35

**Cây Đước [con] đã ghép xong, đếm bằng mắt từng mặt: 5 trưởng bối + 20 phụ huynh + 10 bé = 35/35, không thừa không thiếu.**

| | |
|---|---|
| File mới | `MAY_SINHCON_TAP13_CANH07_KEYFRAME_35_v3_gheptay_35_duoccon.png` |
| MD5 | `03c31226096c4ab637e69a85c2cd6ff4` |
| Kích thước | 1920×1280, PNG RGB (giữ nguyên khung gốc, không cắt/không resize/không kéo giãn) |
| Ảnh khoanh đếm | `c7_gheptay_duoccon_dem_35.jpg` (35 vòng đỏ, mỗi vòng 1 mặt) |
| Ảnh cắt trước/sau vùng ghép | `c7_gheptay_duoccon_truoc.jpg` / `c7_gheptay_duoccon_sau.jpg` (vùng x 1600–1920, y 950–1280) |

## Nguồn hình Đước [con]

**Cắt từ khung Cảnh 7 Tập 12 đã đạt** — `MAY_SINHCON_TAP12_CANH07_KEYFRAME_2911_v3.png` (khung khóa cuối của Tập 12, đủ 13 nhân vật, đã nghiệm thu ĐẠT). Đước [con] ở hàng trước phía phải cùng trong khung đó: nón lá + đầu lá xanh + thân cây mảnh + váy lá + rễ chống — đúng khóa Đước [con] của series.

Lý do chọn nguồn này: cùng series Sinh con → Mẫu giáo, cùng phong cách 3D Pixar, cùng ánh sáng vườn ban ngày với khung Tập 13 (khung C7 Tập 11 là cảnh trong phòng ngủ, ánh sáng ấm trong nhà — lệch sáng nên không dùng). Kho nhân vật chung `KHO_NHAN_VAT_2911.zip` chỉ có dạng Đước trưởng thành (`cay_duoc/CHUAN_1/2/3.png` + `CAY_DUOC_TRUONG_THANH.webp`, đã kiểm tra — CHUAN_1 là cảnh cây Đước lớn bên sông, mặt người, không phải bản trẻ), **không có sheet Đước [con]** nên không lấy từ kho được.

## Phương pháp — ghép tay bằng PIL/NumPy, KHÔNG dùng công cụ sinh ảnh

1. **Tách Đước [con] khỏi khung Tập 12** (mask `mask_duoc3.npy` lưu local `/tmp`): polygon khóa giải phẫu (nón lá + đầu lá + tay + thân + váy lá + rễ) + phân loại màu theo vùng (hat/head/body/roots, palette riêng từng vùng, bias −5) + forced core (mặt + nón + thân) + dark rule cho rễ ngoài (rễ màu gần giống đất) + trim dải bóng dưới chân rễ. **Không fill_holes ở vùng rễ/váy lá** (đường mòn giữa các rễ phải giữ hở — fill sẽ biến rễ thành khối đặc). Mặt nạ cuối: bbox x 1612–1905, y 688–1177 (293×489), 59.855 điểm ảnh.
2. **Xóa sao vàng trên ngực:** sao là huy hiệu của Tập 12; các bé Tập 13 không đeo sao. Dò sao bằng luật màu vàng (R>160, G>115, B<140, R−B>45) trong vùng ngực → 453 điểm ảnh, bbox x 1716–1738, y 960–1001 → inpainting khuếch tán Laplace 1.500 vòng bằng màu thân/lá xung quanh. (Lần thử 1 chỉ dò lõi sáng 247 điểm ảnh nên sao còn sót viền — đã làm lại lần 2 dò đủ 453 điểm ảnh, soi zoom xác nhận ngực sạch sao.)
3. **Dán:** tăng sáng ×1,04 để khớp da Chị Lá (mặt Đước Tập 12 trung bình 184/194/137, mặt Chị Lá Tập 13 là 192/202/131); scale 0,45 → 132×220; dán tại (1717, 992) — chân rễ y 1212 (cùng đường chân với 9 bé còn lại), mặt ở (1780, 1075); viền alpha làm mờ 1,2 px; bóng đổ mềm (ellipse đen-xanh alpha 55, mờ 4 px) dưới chân rễ.

## Vị trí / tỉ lệ

- Hàng trước (hàng bé), khoảng trống bãi cỏ phía phải Bọ [con], trước gốc Đước [mẹ] — đúng vùng vừa vá x 1720–1812, y 1125–1270 (vùng vá chứa chân rễ; đã nới vùng lên trên cho vừa tỉ lệ bé theo đúng lệnh).
- Cỡ bé đồng nhất với 9 bé còn lại: cao 220 px (Bọ [con] ~200, Thỏ [con] ~220, Tí [con] ~240); mặt ngang hàng mặt các bé (~y 1075–1100); khoảng cách Bọ [con] → Đước [con] 47 px, tương đương khoảng cách các bé khác (50 px).
- Không che nhân vật khác (mép trái cách Bọ [con] 47 px), không cắt mép khung (mép phải còn 71 px).

## Bảng đếm khung mới (đếm bằng mắt từng mặt, ảnh khoanh `c7_gheptay_duoccon_dem_35.jpg`)

- **Trưởng bối 5/5:** ① Bác Rễ, ② Cây Ô Liu, ③ Ông Mặt Trời, ④ Chị Lá (da xanh nhạt), ⑤ Chị Mây — đủ.
- **Phụ huynh 20/20:** ⑥ Tí [bố], ⑦ Cá Nhỏ [mẹ], ⑧ Cánh Cụt bố, ⑨ Cánh Cụt mẹ, ⑩ Sơn Dương bố, ⑪ Sơn Dương mẹ, ⑫ Ngựa bố, ⑬ Ngựa mẹ, ⑭ Khỉ bố, ⑮ Khỉ mẹ, ⑯ Rùa bố, ⑰ Rùa mẹ, ⑱ Tulip bố, ⑲ Tulip mẹ, ⑳ Bọ bố, ㉑ Bọ mẹ, ㉒ Thỏ bố, ㉓ Thỏ mẹ, ㉔ Cây Đước bố, ㉕ Cây Đước mẹ (dạng cây, nón lá, mặt cây đúng khóa) — đủ.
- **Bé 10/10:** ㉖ Tí [con], ㉗ Cánh Cụt con (đầu XÁM + khăn xanh), ㉘ Sơn Dương con, ㉙ Ngựa con, ㉚ Rùa [con], ㉛ Tulip [con], ㉜ Khỉ con, ㉝ Thỏ [con] (nơ hồng + ủng bạc sao), ㉞ Bọ [con] (chỉ còn 1 con vừa), **㉟ Cây Đước [con] (mới ghép)** — đủ.
- **Tổng: 35/35. Không thừa, không thiếu.**

## Kiểm chứng bằng diff máy (so với khung gốc gheptay_35.png)

- Chỉ **17.637 điểm ảnh thay đổi (0,72% khung)**, toàn bộ trong bbox **x 1715–1851, y 992–1233** (nhân vật ghép x 1717–1849, y 992–1212 + bóng đổ tới y 1233); **0 điểm ảnh thay đổi ngoài vùng ghép** → 34 nhân vật còn lại giữ nguyên từng điểm ảnh so với khung gốc.
- File gốc `gheptay_35.png` MD5 vẫn `f0bbd876…` (kiểm chứng lại sau khi làm).

## Kiểm chứng bằng mắt khung mới

- Đước [con] đứng vững trên bãi cỏ, chân rễ chạm đúng đường chân các bé; mặt cười, mắt to, nón lá ngay ngắn; không còn sao vàng trên ngực (ngực chỉ còn thân cây + lá nhỏ).
- Không người thật, không chữ/số lạ; cầu vồng, cây Đước bố/mẹ dạng cây, Cá Nhỏ cam, Cánh Cụt con đầu xám giữ nguyên.
- **Điểm cần nói rõ (trung thực):** mép phải lá Đước [con] cắt nhẹ ~6 px nguồn (lá chạm mép khung Tập 12, đã cắt gọn); đầu nón lá hơi tù 1 px do erosion mặt nạ; dưới chân rễ có dải bóng tối mỏng (đọc như bóng đổ tiếp xúc, đã có bóng mềm phủ thêm nên không lộ).

## Các lần thử (trung thực, không khai khống)

- **Tách mask:** 5 lượt tinh chỉnh — v1 flood-fill theo biên gradient hỏng (nền nhiều vân, hạt giống bị chặn); v2 polygon + bias +15 lọt nền (nấm, hoa, đường mòn); v3 polygon chặt + phân loại theo vùng (sạch phần lớn, rễ ngoài còn thiếu); v4 nới polygon rễ + dark rule (rễ đủ nhưng fill_holes biến rễ thành khối đặc + dải bóng); v5 bỏ fill_holes vùng rễ/váy (rễ rời rõ từng sợi) — CHỐT.
- **Ghép:** lần 1 sao vàng còn sót viền (chỉ inpaint lõi sáng 247 px) — LOẠI, làm lại; lần 2 inpaint toàn sao 453 px — CHỐT (soi zoom ngực sạch sao).
- Tổng số lần thử ghép: 2 (trong giới hạn 3 lần của lệnh). Không dùng công cụ sinh ảnh ở bất kỳ bước nào.

## Việc còn chờ — ca trưởng

- Khung mới đủ đúng 35/35 theo quyết Đạo diễn ca 11:12. **Chưa đẩy MAY/, chưa chạm HOI_DAP, chưa ráp v3** — chờ ca trưởng kiểm chứng độc lập (đếm lại 35 mặt + diff máy) rồi nộp + ráp v3 theo pipeline v2 (tái dùng 9 cảnh v2 + Cảnh 7 mới zoompan, lồng tiếng 26 lượt tái dùng, nhạc chung, chữ ký, loudnorm −15,5, thumbnail tái dùng v2) lên Release tag `may-sinhcon-tap13-v3`.

— Mây, ca 30/11/2026 (thư mục làm việc `sinhcon/tap13/rap_v3/`)
