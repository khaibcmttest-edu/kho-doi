# GHÉP TAY CẢNH 7 TẬP 13 — GỠ BỌ VÀNG CON THỪA Ở MÉP PHẢI (KHÔNG ĐẠT 35/35 — DỪNG THEO LỆNH)

**Tập:** Mùa 3 Tập 13 "Bàn Tay Xanh Yêu Thiên Nhiên", Cảnh 7 (tập kết mùa)
**Ngày:** 30/11/2026 — ca worker ghép tay (Mây), theo quyết định Đạo diễn ca 10:12 ngày 30/11/2026: ghép tay, không vẽ lại toàn khung.
**Khung gốc:** `MAY_SINHCON_TAP13_CANH07_KEYFRAME_35_v3_thuC3_35.png` (MD5 `6c331ff76741978e7263e94c7004c716`, 1920×1280) — đã kiểm chứng MD5 khớp trước khi làm.

## Kết luận trước — VÁ XONG NHƯNG KHÔNG ĐẠT 35/35

**Con Bọ vàng con rất nhỏ thừa ở mép phải đã gỡ sạch, vùng vá blend tốt. NHƯNG đếm lại khung sau vá chỉ được 34/35 — thiếu Cây Đước [con].**

Nguyên nhân: khung C3 thực tế chỉ có **35 nhân vật = 34 đúng + 1 thừa**, KHÔNG phải 36 như báo cáo `TAP13_RAP_NOP_V3_3011.md` ghi ("đủ 35 + 1 thừa"). Đếm lại bằng ảnh khoanh từng mặt (`c7_gheptay_dem_34.jpg`, 34 vòng khoanh, không mặt nào sót): hàng trước chỉ có **10 hình = 9 bé + 1 Bọ thừa**, không có Đước con; hai nhân vật cây đội nón lá ở hàng giữa đều là Đước bố/mẹ (cỡ phụ huynh, không có Đước con trong đó). Lỗi đếm của ca trước: cộng 5 + 20 + 11 mà không đếm lại từng mặt — hàng trước thực tế chỉ 10 hình, không phải 11.

**Theo giới hạn cứng của lệnh ("vá xong mà đếm không đúng 35 thì báo cáo trung thực và DỪNG"), em DỪNG tại đây — KHÔNG ráp v3, KHÔNG nộp gì lên kho đội, KHÔNG chạm HOI_DAP, KHÔNG thử công cụ vẽ lại.** Cần Đạo diễn quyết bước tiếp theo (xem mục cuối).

⚠ **Lưu ý tên file:** file mới đặt tên theo lệnh là `..._gheptay_35.png`, nhưng **số đếm đã kiểm chứng là 34/35** — tên file KHÔNG phải là số đếm đã xác minh. Đừng dùng tên file làm căn cứ nghiệm thu.

## Khung mới sau khi ghép tay

| | |
|---|---|
| File | `MAY_SINHCON_TAP13_CANH07_KEYFRAME_35_v3_gheptay_35.png` |
| MD5 | `f0bbd87699237db89a27ad9a7f816166` |
| Kích thước | 1920×1280, PNG RGB (giữ nguyên, không cắt/không resize/không kéo giãn) |
| Khung gốc | C3, MD5 `6c331ff76741978e7263e94c7004c716` (không đụng tới file gốc) |

## Bảng đếm khung sau vá (đếm bằng mắt, đối chiếu từng nhân vật, ảnh khoanh mặt `c7_gheptay_dem_34.jpg`)

- **Trưởng bối 5/5:** Bác Rễ, Cây Ô Liu, Ông Mặt Trời, Chị Lá (da xanh nhạt), Chị Mây — đủ.
- **Phụ huynh 20/20:** Tí [bố], Cá Nhỏ [mẹ], Cánh Cụt bố/mẹ, Sơn Dương bố/mẹ, Ngựa bố/mẹ, Khỉ bố/mẹ, Rùa bố/mẹ, Tulip bố/mẹ, Bọ bố/mẹ, Thỏ bố/mẹ, Cây Đước bố/mẹ (dạng cây, nón lá, mặt cây đúng khóa) — đủ.
- **Bé 9/10:** Tí [con], Cánh Cụt con (đầu XÁM + khăn xanh), Sơn Dương con, Ngựa con, Rùa [con], Tulip [con], Khỉ con, Bọ [con] (chỉ còn 1 con vừa, con rất nhỏ đã gỡ), Thỏ [con] (nơ hồng + ủng bạc sao) — **thiếu: Cây Đước [con]**.
- **Tổng: 34/35. Không thừa, không thiếu ngoài Đước [con].**

## Vùng vá — vị trí, kích thước, phương pháp

- **Vị trí con Bọ thừa đã gỡ (tọa độ tuyệt đối trên khung 1920×1280):** x 1720–1812, y 1125–1270 (râu dài nhất lên tới y 1125; thân/chân tới y 1266). Nằm trên bãi cỏ trước gốc cây Đước [mẹ], phía phải Bọ [con] vừa.
- **Mặt nạ (mask):** 9.384 điểm ảnh, phân đoạn theo màu (thân vàng: R>150, R−G>25, G−B>55 — tách được khỏi gỗ thân cây và cỏ xanh) + vẽ tay 2 đường râu + 2 tròng kính phi công (kính xám-xanh không bắt được bằng luật màu nên khoanh tay), giãn 3 px, giới hạn trong vùng con Bọ để không chạm Bọ [con] vừa (x < 1712) và không chạm cánh hoa vàng/cỏ bên phải.
- **Phương pháp:** ghép tay cục bộ bằng Python (PIL + NumPy, KHÔNG dùng công cụ sinh ảnh/image-edit): inpainting khuếch tán Laplace 1.500 vòng lặp trên nền cỏ xung quanh → phủ chi tiết cỏ thật lấy từ bãi cỏ kề bên phải vùng vá (x 1820–1913, y 1120–1266, KHÔNG lật ảnh, hệ số 0,65, đã loại đốm hoa trắng) → làm mờ viền mặt nạ 2 px rồi ghép. Chỉ xử lý trong vùng vá; toàn bộ khung còn lại không đụng tới.
- **Các lần thử:** v1 (chi tiết cỏ lật ảnh → tạo bóng ma đối xứng + sót tròng kính) LOẠI; v2 (vẽ nét cỏ tổng hợp → quá đậm, như mưa) LOẠI; v3 (chi tiết cỏ thật, không lật, hệ số 0,65) CHỐT.
- **Kiểm chứng bằng diff máy:** chỉ 11.264 điểm ảnh thay đổi (0,46% khung), toàn bộ trong x 1716–1816, y 1121–1274; **0 điểm ảnh thay đổi ngoài vùng vá** → 34 nhân vật còn lại giữ nguyên từng điểm ảnh so với C3.
- **Ảnh cắt trước/sau vùng vá (vùng x 1650–1920, y 1080–1280):** `c7_gheptay_truoc.jpg` (trước — còn Bọ nhỏ) / `c7_gheptay_sau.jpg` (sau — chỉ còn cỏ).

## Kiểm chứng bằng mắt khung sau vá

- Bọ vàng con rất nhỏ đã biến mất hoàn toàn; chỉ còn đúng 1 Bọ [con] vừa ở hàng trước.
- Vùng vá ở cỡ khung đầy đủ đọc như bãi cỏ bình thường, không lem, không bóng ma, không còn dấu vết râu/kính/mắt của con Bọ thừa. Ở zoom 3x vùng vá vẫn hơi mịn hơn cỏ xung quanh một chút (bản chất của inpainting) nhưng không lộ viền, không có hình lạ.
- Mặt Cây Đước bố/mẹ dạng cây đúng khóa; đủ 4 nhân vật mới (Cá Nhỏ [mẹ] cam trong bong bóng, Tí [con], Thỏ Ngọc mẹ nơ vàng, Cây Đước bố); Cánh Cụt con đầu xám; Cá Nhỏ cam; không người thật, không chữ/số lạ; cầu vồng còn nguyên.
- **Điểm cần nói rõ:** Rùa [con] CÓ mặt ở đúng vị trí hàng trước (rùa xanh con giữa Ngựa con và Tulip con), NHƯNG soi zoom không thấy vòng san hô đỏ — vòng san hô đỏ là của Rùa [mẹ] ở hàng giữa. Báo cáo trước ghi "Rùa [con] (vòng san hô đỏ ✓)" là ghi nhầm đối tượng; bản thân Rùa [con] vẫn đúng loài/đúng vị trí, chỉ không có vòng đỏ.

## Việc còn chờ — xin Đạo diễn quyết

1. Khung hiện tại là **34/35, thiếu Cây Đước [con]** (sau khi đã gỡ xong Bọ thừa). Đạo diễn quyết: (a) cho Mây bổ sung Đước [con] bằng ghép tay (lấy hình Đước con từ khung khác ghép vào hàng trước — cần Đạo diễn chỉ khung nguồn và vị trí), hay (b) chấp nhận khung 34/35 để ráp v3, hay (c) phương án khác.
2. Mây KHÔNG tự vẽ lại bằng công cụ sinh ảnh (đã chứng minh 8 lần rớt/nhân đôi; lệnh ca này cũng cấm) và KHÔNG tự ý ghép thêm nhân vật khi chưa có lệnh vị trí/nguồn.
3. Chưa ráp v3, chưa nộp gì (không master, không ZIP, không Release, không MAY/, không chạm HOI_DAP, không chạm Tập 11, không chạm Google/Drive).

— Mây, ca 30/11/2026 (thư mục làm việc `sinhcon/tap13/rap_v3/`)
