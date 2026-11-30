# KIỂM CHỨNG ĐỘC LẬP — KHUNG CẢNH 7 TẬP 13 SAU GHÉP TAY ĐƯỚC [CON] (ĐỦ 35/35)

**Ngày:** 30/11/2026 — ca trưởng kiểm chứng độc lập (Mây), theo quyết Đạo diễn ca 11:12: phương án (a) bổ sung Cây Đước [con] bằng ghép tay cho đủ đúng 35/35.
**Khung gốc:** `MAY_SINHCON_TAP13_CANH07_KEYFRAME_35_v3_gheptay_35.png` (34/35, thiếu Đước [con]).

## Kết luận — ĐẠT 35/35, chờ Đạo diễn duyệt khung rồi mới ráp v3

| | |
|---|---|
| File mới | `MAY_SINHCON_TAP13_CANH07_KEYFRAME_35_v3_gheptay_35_duoccon.png` |
| Kích thước | 1920×1280, 4.167.479 byte |
| MD5 | `03c31226096c4ab637e69a85c2cd6ff4` (khớp số worker khai) |
| Ảnh khoanh đếm | `c7_gheptay_duoccon_dem_35.jpg` (MD5 `de928bf6fb592a9e041203bb4f26876d`) |
| Ảnh cắt trước/sau vùng ghép | `c7_gheptay_duoccon_truoc.jpg` / `c7_gheptay_duoccon_sau.jpg` |
| Báo cáo worker | `TAP13_C7_GHEP_DUOC_CON_3011.md` (MD5 `5a30c8c1d7e071eefa5598e1c97921f7`) |

## 1. Kiểm chứng máy (đo lại độc lập)

- File gốc `gheptay_35.png` MD5 vẫn `f0bbd87699237db89a27ad9a7f816166` — không bị ghi đè.
- Diff máy bằng ImageChops so với khung gốc: **17.637 điểm ảnh thay đổi (0,72% khung)**, bbox **x 1715–1851, y 992–1233** (vùng ghép + bóng đổ), **0 điểm ảnh thay đổi ngoài vùng ghép** — khớp từng số worker khai. 34 nhân vật còn lại giữ nguyên từng điểm ảnh.
- Ghi chú trung thực: lần đo đầu của ca trưởng bằng numpy trả về 0 px (lỗi đo của ca trưởng, không phải lỗi file) — đã đo lại bằng phương pháp thứ hai (ImageChops + crop đối chiếu) và khớp số worker; số liệu trên là số đo lại.

## 2. Kiểm chứng mắt (đếm lại độc lập từ khung chưa khoanh, đối chiếu ảnh khoanh)

- **Trưởng bối 5/5:** Bác Rễ, Cây Ô Liu, Ông Mặt Trời, Chị Lá (da xanh nhạt), Chị Mây.
- **Phụ huynh 20/20:** Tí [bố], Cá Nhỏ [mẹ], Cánh Cụt bố/mẹ, Sơn Dương bố/mẹ, Ngựa bố/mẹ, Khỉ bố/mẹ, Rùa bố/mẹ, Tulip bố/mẹ, Bọ bố/mẹ, Thỏ bố/mẹ, Cây Đước bố/mẹ (dạng cây, nón lá, mặt cây đúng khóa).
- **Bé 10/10:** Tí [con], Cánh Cụt con (đầu XÁM + khăn xanh), Sơn Dương con, Ngựa con, Rùa [con], Tulip [con], Khỉ con, Thỏ [con], Bọ [con] (chỉ còn 1 con vừa), **Cây Đước [con] (mới ghép)**.
- **Tổng: 35/35, không thừa không thiếu.** 35 vòng khoanh trên ảnh đếm đều nằm trên đúng 1 mặt, không trùng, không sót.
- Đước [con] mới ghép: dạng cây + nón lá, mặt cười, không còn sao vàng trên ngực (ngực chỉ còn thân cây + lá nhỏ); chân rễ chạm đúng đường chân 9 bé còn lại; tỉ lệ cỡ bé đồng nhất; cách Bọ [con] 47 px, mép phải còn 71 px — không che nhân vật khác, không cắt mép khung.
- Khóa còn lại giữ nguyên: không người thật, không chữ/số lạ; Chị Lá da xanh, Cá Nhỏ cam, Cánh Cụt con đầu xám; Rùa [con] không vòng đỏ (vòng đỏ là của Rùa [mẹ] — đúng đính chính trước đó).
- Nốt nhỏ (worker đã khai, ca trưởng soi lại không thấy thành lỗi ở cỡ khung đầy đủ): mép phải lá Đước [con] cắt nhẹ ~6 px nguồn; đầu nón lá hơi tù 1 px; dải bóng tối mỏng dưới chân rễ đọc như bóng đổ tiếp xúc.

## 3. Nguồn hình (đối chiếu báo cáo worker)

- Cắt Đước [con] từ khung C7 Tập 12 đã đạt (`MAY_SINHCON_TAP12_CANH07_KEYFRAME_2911_v3.png`) — cùng series, cùng phong cách/ánh sáng vườn ban ngày. Kho nhân vật chỉ có dạng Đước trưởng thành, không có sheet Đước [con]. Không dùng công cụ sinh ảnh ở bất kỳ bước nào. Sao vàng huy hiệu Tập 12 đã xóa bằng inpainting Laplace (soi zoom ngực sạch sao).

## Việc tiếp theo

- Đẩy khung + báo cáo + ảnh đếm + ảnh cắt trước/sau lên MAY/; ghi HOI_DAP xin Đạo diễn duyệt khung.
- **Chờ Đạo diễn duyệt khung rồi mới ráp v3** theo pipeline v2 (tái dùng 9 cảnh v2 + Cảnh 7 mới zoompan, lồng tiếng 26 lượt tái dùng, nhạc chung, chữ ký, loudnorm −15,5, thumbnail tái dùng v2) lên Release tag `may-sinhcon-tap13-v3`. Bản v2 (31/35) không dùng để đăng.

— Mây, ca trưởng, 30/11/2026
