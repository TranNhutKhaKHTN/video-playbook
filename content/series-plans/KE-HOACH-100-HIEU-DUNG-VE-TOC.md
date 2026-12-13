# Kế hoạch series "Hiểu Đúng Về Tóc" (100 tập)

Video dọc 1080x1920, phong cách **Canvas Card V1** của series "Mỗi Ngày 1 Nguyên Tắc", đổi màu nhấn từ đỏ sang **xanh dương** và bổ sung bộ hình minh họa khoa học về tóc.
Mục tiêu: giải thích đúng, rõ, có nguồn → người xem tin → gắn giỏ hàng dầu gội phù hợp với từng tập.
Thư mục đăng: `upload/series-hieu-dung-ve-toc/` (tạo khi làm tập đầu).

> Tên series có thể đổi. Phương án khác: "Tóc Có Khoa Học", "Mỗi Ngày 1 Bí Mật Về Tóc".

---

## 1. Giao diện

### Giữ nguyên bố cục V1
Nền lưới có quầng màu, thẻ trắng 16:9 làm canvas (camera lia, zoom), tag đen cùng ô "NGUỒN:", tiêu đề Anton 2 dòng, vạch màu và phụ đề Anton chạy theo giọng. Khung chép từ mẫu canvas mới nhất. **Không dùng V2.**

### Bảng màu xanh dương
| Vai trò | Màu | Ghi chú |
|---|---|---|
| Màu nhấn (dòng tiêu đề 2, vạch phụ đề, highlight, Cursor) | `#1565FF` | thay cho `#e3201b` |
| Quầng nền | `#1565FF`, độ mờ ~18% | quầng xanh nhạt sau thẻ |
| Khung chọn Figma | dùng luôn màu nhấn | hợp nhất với tông chung |
| Màu phụ cho Tile | teal `#14B8A6`, tím `#7C5CFF`, hổ phách `#F5A524`, xám xanh `#64748B` | bỏ `CC.blue` khỏi `TILE_COLORS` để không trùng màu nhấn |
| **Đỏ `#E5484D`** | chỉ dùng để báo **SAI / LẦM TƯỞNG / NGUY HẠI** | màu mang nghĩa, không dùng để trang trí |
| Xanh lá `#22A06B` | **ĐÚNG / NÊN LÀM** | |

### Cải tiến (nhỏ, không phá bố cục V1)
1. **Theme trong thư viện:** thêm `CC.accent` cho `canvasCard.tsx` (mặc định đỏ, để các video cũ không đổi), series tóc truyền màu xanh vào. Không chép riêng một thư viện mới.
2. **Bộ hình minh họa tóc** (SVG phẳng kiểu sách giáo khoa y khoa: nét mảnh, tông xanh–xám, nhấn bằng màu nhấn). Mỗi hình làm một lần rồi dùng lại:

| Thành phần | Vẽ gì | Dùng ở các tập |
|---|---|---|
| `HairStrand` | Mặt cắt sợi tóc 3 lớp (biểu bì / vỏ / tủy), bóc từng lớp | 4, 10, 22, 38, 40, 57 |
| `Cuticle` | Vảy biểu bì phóng to dưới **kính lúp**, chuyển động mở ↔ khép | 10, 13, 14, 58, 59, 77 |
| `Follicle` | Lát cắt da đầu: nang tóc, tuyến bã, chân tóc, mạch máu | 1, 9, 17, 19, 35, 69 |
| `CycleRing` | Vòng chu kỳ tóc: mọc / chuyển tiếp / nghỉ / rụng, có kim chạy | 3, 9, 12, 34, 41 |
| `Miniaturize` | Nang tóc teo dần qua 4 chu kỳ (hói di truyền) | 19, 54, 83 |
| `HeadMap` | Đầu người nhìn từ trên xuống, tô từng vùng (chân / ngọn / đỉnh / thái dương) | 7, 19, 43, 61 |
| `Micelle` | Phân tử chất làm sạch kéo giọt dầu ra khỏi sợi tóc | 5, 36, 78, 80 |
| `PhScale` | Thanh pH 0–14 có kim chỉ | 13, 33, 51 |
| `Bottle` | Chai dầu gội / xả / ủ / xịt (không logo, nhãn đổi được) | 20, 25, 37, kết mọi tập |
| `IngredientLabel` | Mặt sau chai: bảng thành phần, highlight hoạt chất | 11, 50–54 |
| `BondChain` | Chuỗi keratin với các liên kết S–S bị cắt rồi nối lại | 21, 40, 68, 93 |
| `Microbe` | Nấm Malassezia ăn dầu, tế bào da bong thành vảy | 2, 47, 48, 89 |

3. **Thẻ "MYTH / FACT":** chữ lầm tưởng bị gạch đỏ, rồi bật chip xanh lá "SỰ THẬT". Dùng cho nhóm Lầm tưởng.
4. **Thẻ kết "Chọn chai đúng" (2–3 giây, trước câu tương tác):** `Bottle` cùng 1–2 chip *loại* sản phẩm hợp với tập (ví dụ "Dầu gội chứa ketoconazole", "Không sulfate"). Không nêu tên nhãn hàng, để giỏ hàng làm phần còn lại. Lời đọc: "Chai mình dùng, mình để ở giỏ hàng."
5. **Ô NGUỒN** ghi nguồn khoa học thật: AAD, NHS, DermNet, Bộ Y tế, hoặc tên tác giả và năm của nghiên cứu.

> Theo kinh nghiệm lần trước (V2 bị chê vì rối), nên làm **1 tập thử** với bảng màu xanh và 2 hình minh họa đầu tiên. Bạn duyệt xong mới làm hàng loạt.

---

## 2. Khuôn cố định cho mọi tập

- **Tag đen:** `HIỂU ĐÚNG VỀ TÓC` · **NGUỒN:** `<tổ chức / nghiên cứu>`
- **Tiêu đề:** dòng 1 (đen) là vấn đề người xem gặp; dòng 2 (xanh) là cách hiểu đúng hoặc lợi ích. Mỗi dòng ≤ 24 ký tự.
- **Khung 0 là thumbnail:** hình minh họa chính của tập, hiện đầy đủ.
- **Độ dài:** 45–70 giây (150–210 chữ, tốc độ 1.2). Giọng `196284c3`.

| Phần | Thời lượng | Nội dung |
|---|---|---|
| 1. Hook | ≤ 2s | Mở bằng **"bạn"** và triệu chứng người xem thấy được. Cú "đập" hình trước 1,5s. `lead 0.1`. |
| 2. Cơ chế | 10–15s | Phóng to vào hình minh họa: chuyện gì xảy ra bên trong sợi tóc / da đầu. **Đây là phần tạo uy tín.** |
| 3. Hiểu lầm | 5–8s | Điều nhiều người làm sai, gạch đỏ. |
| 4. Cách làm đúng | 15–20s | 2–4 bước, có con số cụ thể (3 phút, 2 lần/tuần, 38°C…). |
| 5. Chọn chai đúng | 3–5s | Thẻ `Bottle` + chip hoạt chất. Gợi ý giỏ hàng nhẹ nhàng. |
| 6. Khi nào đi khám | 0–4s | Chỉ với tập về rụng tóc / bệnh da đầu: "Nếu… hãy gặp bác sĩ da liễu." |
| 7. Kết tương tác | 3–4s | Xoay vòng 6 kiểu, theo số tập (xem dưới). |

**Kiểu kết theo số tập:** số tập chia 6 dư 1 → A/B · dư 2 → Con số · dư 3 → Gửi bạn · dư 4 → Tập sau · dư 5 → Lưu mẹo · dư 0 → Đố vui.

**Title:** `<Tiêu Đề Viết Hoa> | Hiểu Đúng Về Tóc #<ChuDe> #ChamSocToc #YTShorts` (≤ 100 ký tự)
Ví dụ: `Gàu Không Phải Do Bẩn, Thủ Phạm Là Nấm | Hiểu Đúng Về Tóc #Gau #ChamSocToc #YTShorts`

**Sản xuất theo lô 4 tập:** viết 4 kịch bản (tra nguồn) → bạn duyệt → đọc giọng 1 lệnh → dựng TSX trong lúc chờ → render. Luôn đối chiếu Whisper. Bọc lệnh dài bằng `caffeinate`.

---

## 3. Mười nhóm chủ đề

| Mã | Nhóm | Giỏ hàng chính |
|---|---|---|
| KH | Khoa học sợi tóc | dầu xả, dầu gội dịu nhẹ |
| DD | Da đầu dầu / nhạy cảm | dầu gội da dầu, dầu gội không hương liệu, tẩy da chết da đầu |
| GA | Gàu, ngứa, bong vảy | dầu gội trị gàu (ketoconazole, ZPT, selenium sulfide, piroctone olamine) |
| RT | Rụng tóc, tóc mỏng | dầu gội giảm gãy rụng, dầu gội caffeine, dầu gội làm phồng |
| TP | Đọc thành phần | theo hoạt chất của tập |
| GD | Gội và sấy đúng cách | dầu gội, dầu xả, khăn microfiber, lược |
| HT | Hư tổn, khô xơ, chẻ ngọn | dầu xả, kem ủ, serum, xịt dưỡng |
| HC | Nhuộm, tẩy, uốn, duỗi, nhiệt | dầu gội giữ màu, dầu gội tím, xịt chống nhiệt, ủ phục hồi |
| CS | Chọn sản phẩm | combo theo loại tóc |
| LT | Lầm tưởng và mẹo dân gian | sản phẩm thay thế có bằng chứng |

---

## 4. Danh sách 100 tập (thứ tự đăng đề xuất)

20 tập đầu dồn vào **gàu, tóc bết, rụng tóc, chọn dầu gội**: nhiều người tìm nhất và dễ gắn giỏ hàng nhất. Sau đó xen kẽ các nhóm. Sau 2 tuần, xem số liệu rồi đẩy nhóm tốt nhất lên trước.

| # | Chủ đề | Nhóm | Hook (≤ 2s) | Hình minh họa chính | Giỏ hàng |
|---|---|---|---|---|---|
| 01 ✅ | Vì sao tóc bết chỉ sau 1 ngày | DD | Bạn gội buổi sáng, tối tóc đã bết. | `Follicle`: tuyến bã đẩy dầu lên sợi tóc | (không gắn giỏ hàng) |
| 02 ✅ | Gàu không phải do bẩn | GA | Dừng ngay việc gãi gàu bằng móng tay! | `Microbe`: Malassezia ăn dầu, da bong vảy | (không gắn giỏ hàng) |
| 03 ✅ | Rụng bao nhiêu sợi mỗi ngày là bình thường | RT | Thấy tóc rụng đầy lược, bạn nghĩ mình sắp hói? | `CycleRing` + BigNum 50–100 trên ~100.000 | (không gắn giỏ hàng) |
| 04 ✅ | Sợi tóc có 3 lớp, phần ngoài đã "chết" | KH | Cắt tóc thì không đau, nhưng nhổ tóc lại đau điếng. | `HairStrand` bóc 3 lớp | (không gắn giỏ hàng) |
| 05 ✅ | Sulfate là gì, có xấu như lời đồn | TP | Bạn né dầu gội có sulfate vì sợ hại tóc? | `Micelle` kéo dầu, so sánh SLS và chất dịu nhẹ | (không gắn giỏ hàng) |
| 06 ✅ | Gội đầu đúng 5 bước | GD | Bạn gội sai ngay từ bước đầu tiên. | Checklist 5 bước + `HeadMap` | Dầu gội + dầu xả |
| 07 ✅ | Đừng bôi dầu xả lên da đầu | GD | Bạn bôi dầu xả sát chân tóc? Dừng lại. | `HeadMap`: tô vùng giữa thân đến ngọn | Dầu xả |
| 08 ✅ | Nên gội mấy lần mỗi tuần | GD | Bạn gội mỗi ngày có làm rụng tóc? | Calendar 7 ô theo từng loại da đầu | Dầu gội dịu nhẹ dùng hằng ngày |
| 09 | Chu kỳ sống của một sợi tóc | KH | Sợi tóc bạn vừa rụng đã sống vài năm. | `CycleRing` 4 pha, kim chạy | Dầu gội giảm gãy rụng |
| 10 | Tóc xơ như rơm vì lớp vảy mở | HT | Tóc bạn xơ như rơm vì lớp vảy này. | `Cuticle` dưới kính lúp: mở rồi khép | Dầu xả, kem ủ |
| 11 ✅ | 4 hoạt chất trị gàu cần nhớ | GA | Mua dầu gội trị gàu, bạn nhìn 4 chữ này. | `IngredientLabel` highlight 4 hoạt chất | Dầu gội trị gàu |
| 12 | Rụng tóc ồ ạt sau sốt, sau sinh | RT | Bạn ốm xong 3 tháng, tóc rụng từng nắm? | Timeline 3 tháng + `CycleRing` | Dầu gội giảm gãy rụng; đi khám nếu kéo dài |
| 13 ✅ | pH dầu gội và chuyện tóc xù | TP | Bạn gội bằng xà phòng? Tóc sẽ xù lên. | `PhScale` + `Cuticle` mở theo pH | Dầu gội pH cân bằng |
| 14 | Màu nhuộm trôi theo mỗi lần gội | HC | Màu tóc bạn trôi theo từng lần gội. | Phân tử màu thoát qua vảy mở | Dầu gội giữ màu |
| 15 | Silicone: thủ phạm hay tấm khiên | TP | Bạn né silicone? Có thể bạn đang thiệt. | Lớp phim bọc sợi tóc, ma sát giảm | Dầu xả có silicone |
| 16 | Gội nước nóng làm khô da đầu | GD | Bạn gội nước thật nóng cho đã? | Nhiệt kế + lớp lipid da đầu tan | Dầu gội dịu nhẹ |
| 17 | Cắt tóc không làm tóc mọc nhanh hơn | LT | Bạn cắt tóc để tóc mau dài? Sai rồi. | `Follicle` (mọc ở gốc) và kéo cắt ngọn | Dầu xả chống chẻ ngọn |
| 18 | Ngứa da đầu mà không có gàu | DD | Bạn gãi đầu cả ngày mà không thấy gàu? | 5 Tile nguyên nhân | Dầu gội da nhạy cảm |
| 19 | Hói di truyền và DHT | RT | Bạn thưa dần ở đỉnh đầu? Thủ phạm là DHT. | `Miniaturize` + `HeadMap` | Dầu gội caffeine (hỗ trợ); thuốc thì theo bác sĩ |
| 20 | Chọn dầu gội theo 4 kiểu da đầu | CS | Bạn chọn dầu gội theo mùi? Sai. | Matrix2x2: dầu/khô × nhạy cảm/thường | Dẫn về các loại |
| 21 | Máy duỗi bao nhiêu độ là hại | HC | Bạn duỗi tóc ở 230 độ mỗi sáng? | Thanh nhiệt độ + `BondChain` | Xịt chống nhiệt |
| 22 | Tóc chẻ ngọn không nối lại được | HT | Không chai nào nối được tóc chẻ ngọn. | `HairStrand` tách đôi, kéo cắt | Dầu xả, serum ngọn |
| 23 | Vì sao tóc bạc sớm | KH | Bạn mới 25 tuổi đã có tóc bạc? | Tế bào sắc tố ở nang tóc tắt dần | Dầu gội dịu nhẹ |
| 24 | Nhổ 1 sợi bạc có mọc 10 sợi? | LT | Bạn nhổ một sợi bạc, mọc thêm mười? | 1 nang = 1 sợi, MYTH/FACT | (giáo dục, không bán) |
| 25 | Thứ tự: gội, xả, ủ, xịt | CS | Bạn có 4 chai mà dùng sai thứ tự. | 4 `Bottle` nối dây | Combo |
| 26 | Dầu gội tím cho tóc tẩy ngả vàng | HC | Tóc tẩy của bạn ngả vàng? Dùng màu tím. | Bánh xe màu: tím đối vàng | Dầu gội tím |
| 27 | Đi ngủ khi tóc còn ướt | GD | Bạn đi ngủ khi tóc còn ướt? | Tóc ướt yếu hơn + gối ẩm | Khăn microfiber |
| 28 | Dầu gội làm phồng hoạt động thế nào | RT | Tóc bạn mỏng, dính bết da đầu? | Lớp polymer làm sợi tóc dày lên | Dầu gội làm phồng |
| 29 | Bồ kết, vỏ bưởi: khoa học nói gì | LT | Bạn tin vỏ bưởi giúp mọc tóc? | 2 cột: truyền miệng và bằng chứng | Dầu gội thảo dược (nói trung thực) |
| 30 | Biotin có giúp mọc tóc | LT | Bạn uống biotin để mọc tóc? Chưa chắc. | Chỉ có tác dụng khi thiếu, MYTH/FACT | (giáo dục) |
| 31 | Da đầu cũng cần tẩy da chết | DD | Da đầu bạn cũng cần tẩy tế bào chết. | Lớp sừng tích tụ quanh chân tóc | Tẩy da chết da đầu |
| 32 | Dầu gội khô dùng sao cho đúng | CS | Bạn không kịp gội? Có cách 2 phút. | Hạt tinh bột hút dầu | Dầu gội khô |
| 33 | Nước cứng làm tóc khô ráp | GD | Nước nhà bạn có thể làm tóc xơ. | Ion canxi, magie bám sợi tóc | Dầu gội làm sạch sâu |
| 34 | Tóc con lún phún là tin vui | RT | Bạn thấy tóc con lún phún? Tin vui đây. | `CycleRing`: pha mọc mới | Dầu gội giảm gãy rụng |
| 35 | Mụn, viêm nang lông da đầu | DD | Bạn nổi mụn trên da đầu? | `Follicle` sưng viêm | Dầu gội làm sạch; đi khám nếu kéo dài |
| 36 | Gội 2 lần có cần thiết | GD | Bạn gội một lần mà tóc vẫn bết? | `Micelle`: lần 1 phá dầu, lần 2 làm sạch | Dầu gội da dầu |
| 37 | Dầu xả, kem ủ, mặt nạ khác nhau sao | CS | Bạn tưởng ủ tóc và xả tóc là một? | 3 `Bottle`, độ thấm và thời gian | Dầu xả + kem ủ |
| 38 | Cân bằng protein và độ ẩm | HT | Tóc bạn mềm oặt hay giòn dễ gãy? | Cán cân protein / ẩm | Ủ protein, ủ ẩm |
| 39 | Độ xốp của tóc | KH | Tóc bạn hút nước nhanh hay chậm? | Vảy khít / hở / bong (ghi chú: thử cốc nước không chính xác) | Theo độ xốp |
| 40 | Uốn, duỗi là bẻ gãy liên kết | HC | Duỗi tóc là bẻ gãy liên kết bên trong. | `BondChain` cắt rồi nối S–S | Dầu gội phục hồi |
| 41 | Căng thẳng làm rụng tóc | RT | Bạn căng thẳng, 3 tháng sau tóc rụng. | `CycleRing` bị đẩy sang pha nghỉ | Dầu gội giảm gãy rụng |
| 42 | Ăn kiêng cấp tốc và tóc | RT | Bạn ăn kiêng cấp tốc? Tóc sẽ trả giá. | Đĩa ăn: đạm, sắt, kẽm | (giáo dục) |
| 43 | Buộc tóc quá chặt gây hói | RT | Bạn buộc đuôi ngựa thật chặt mỗi ngày? | `HeadMap` thái dương thưa dần | Dây buộc mềm |
| 44 | Đội mũ bảo hiểm có gây hói | LT | Bạn đội mũ bảo hiểm cả ngày có hói? | Mồ hôi, ma sát, MYTH/FACT | Dầu gội da dầu |
| 45 | Đi bơi xong tóc khô như rơm | HC | Đi bơi về, tóc bạn khô như rơm? | Clo và đồng bám vảy tóc | Dầu gội làm sạch sau bơi |
| 46 | Tóc cũng bị cháy nắng | HT | Tóc bạn cũng bị cháy nắng. | Tia UV phá keratin, làm phai màu | Xịt chống UV |
| 47 | Gàu khô hay viêm da tiết bã | GA | Vảy trắng khô hay vàng dính? Khác hẳn. | 2 Panel so sánh | Dầu gội trị gàu phù hợp |
| 48 | Dầu gội trị gàu phải để 3–5 phút | GA | Bạn xả dầu trị gàu ngay? Phí cả chai. | Timer 5 phút + `Microbe` | Dầu gội trị gàu |
| 49 | Tóc "nhờn thuốc" dầu gội? | LT | Bạn đổi dầu gội vì sợ tóc nhờn thuốc? | MYTH/FACT | Dầu gội đang dùng |
| 50 | Đọc bảng thành phần trong 10 giây | TP | Bạn đọc thành phần từ dòng nào? | `IngredientLabel`: 5 dòng đầu | Mọi loại |
| 51 | Paraben có đáng sợ | TP | Bạn né paraben? Sự thật là thế này. | MYTH/FACT, chip nồng độ cho phép | Dầu gội đang dùng |
| 52 | Hương liệu và da đầu nhạy cảm | TP | Mùi thơm có thể khiến da đầu bạn ngứa. | `IngredientLabel`: "fragrance / parfum" | Dầu gội không hương liệu |
| 53 | Panthenol, keratin, ceramide | TP | 3 chữ này trên chai giúp tóc bạn mềm. | 3 Tile + `HairStrand` | Dầu xả, kem ủ |
| 54 | Dầu gội caffeine có mọc tóc | TP | Bạn gội dầu caffeine, tóc có mọc? | Thời gian tiếp xúc + `Miniaturize` | Dầu gội caffeine (nói rõ bằng chứng còn hạn chế) |
| 55 | Tinh dầu hương thảo | LT | Tinh dầu hương thảo mọc tóc như thuốc? | So sánh nghiên cứu nhỏ năm 2015 | Dầu gội hương thảo |
| 56 | Gội nước vo gạo | LT | Bạn gội nước vo gạo? Nên biết điều này. | Protein đọng trên tóc | (giáo dục) |
| 57 | Dầu dừa thấm vào tóc khác dầu khác | HT | Dầu dừa thấm vào tóc khác hẳn dầu khác. | Phân tử nhỏ đi vào lớp vỏ tóc | Dầu ủ dừa |
| 58 | Chà khăn lên tóc ướt | GD | Bạn chà khăn lên tóc ướt? Tóc đang gãy. | `Cuticle` xù lên | Khăn microfiber |
| 59 | Chải tóc khi còn ướt | GD | Bạn chải tóc ướt bằng lược răng dày? | Sợi tóc ướt giãn ra rồi đứt | Xịt gỡ rối |
| 60 | Sấy hay để khô tự nhiên | HC | Để khô tự nhiên chưa chắc tốt hơn sấy. | Nhiệt độ + khoảng cách 15 cm | Xịt chống nhiệt |
| 61 | Chân tóc bết, ngọn khô | CS | Chân tóc bạn bết, ngọn lại khô xơ? | `HeadMap` 2 vùng | Dầu gội nhẹ + dầu xả ngọn |
| 62 | Đổi mùa đổi cách chăm tóc | CS | Đổi mùa mà bạn vẫn dùng một chai? | 2 Panel: hè / đông | Dầu gội theo mùa |
| 63 | Dầu gội nam khác nữ ở đâu | CS | Dầu gội nam khác dầu gội nữ ở đâu? | Da đầu nam tiết dầu nhiều hơn; còn lại chủ yếu là mùi | Dầu gội nam |
| 64 | Gội đầu cho trẻ nhỏ | CS | Bạn gội cho con bằng dầu gội người lớn? | Da đầu trẻ mỏng, mắt dễ cay | Dầu gội trẻ em |
| 65 | Chai 2 trong 1 có đáng dùng | CS | Chai 2 trong 1 có thật sự tiện? | Gội và xả tranh nhau trên sợi tóc | Dầu gội 2in1 / bộ rời |
| 66 | Massage da đầu 4 phút | DD | 4 phút mỗi ngày cho da đầu của bạn. | Bàn tay + `Follicle` (nghiên cứu nhỏ) | Lược massage |
| 67 | Tự nhuộm tóc ở nhà an toàn | HC | Tự nhuộm ở nhà? Thử dị ứng 48 giờ trước. | Thử sau tai, chip PPD | Dầu gội giữ màu |
| 68 | Tẩy tóc là đốt sắc tố | HC | Tẩy tóc là đang đốt cháy sắc tố. | Oxy hóa melanin + `BondChain` | Ủ phục hồi |
| 69 | Tóc gãy hay tóc rụng từ gốc | RT | Nhìn đầu sợi tóc rụng, biết có đáng lo. | Chân tóc trắng tròn và đầu gãy | Dầu gội giảm gãy rụng |
| 70 | Rụng tóc từng mảng tròn | RT | Một mảng hói tròn xuất hiện sau một đêm? | `HeadMap` mảng tròn → "đi khám" | (không bán, xây uy tín) |
| 71 | Thiếu sắt và rụng tóc ở nữ | RT | Bạn rụng tóc kèm mệt, hoa mắt? | Hồng cầu → nang tóc | (giáo dục, xét nghiệm) |
| 72 | Vỏ gối làm tóc xù | HT | Vỏ gối của bạn đang làm tóc xù. | Ma sát cotton và lụa | Vỏ gối lụa |
| 73 | Tập gym xong có cần gội | GD | Bạn tập gym xong không gội đầu? | Mồ hôi + dầu + nấm | Dầu gội khô / dầu gội da dầu |
| 74 | Tóc dài thêm bao nhiêu mỗi tháng | KH | Mỗi tháng tóc bạn dài thêm bao nhiêu? | Thước đo, BigNum ~1 cm | Dầu xả |
| 75 | Bạn có bao nhiêu sợi tóc | KH | Trên đầu bạn có bao nhiêu sợi tóc? | BigNum đếm, so theo màu tóc | Dầu gội giảm gãy rụng |
| 76 | Tóc người châu Á dày và thẳng vì sao | KH | Tóc bạn thẳng và dày nhờ hình dạng này. | Mặt cắt tròn / bầu dục / dẹt | Dầu gội làm mềm |
| 77 | Tóc tĩnh điện mùa khô | HT | Tóc bạn dựng đứng khi trời hanh? | Điện tích + `Cuticle` | Dầu xả, serum |
| 78 | Cặn sản phẩm làm tóc bết | GD | Tóc bạn bết dù vừa gội xong? | Lớp cặn tích tụ, `Micelle` | Dầu gội làm sạch sâu |
| 79 | Dầu gội "thiên nhiên" có tốt hơn | LT | Chữ "thiên nhiên" trên chai nói lên gì? | MYTH/FACT, `IngredientLabel` | Chọn theo hoạt chất |
| 80 | Nhiều bọt có sạch hơn | LT | Bạn nghĩ nhiều bọt là sạch hơn? | `Micelle`: bọt khác khả năng làm sạch | Dầu gội ít bọt |
| 81 | Căng thẳng làm bạc tóc thật không | KH | Lo nghĩ có làm bạn bạc tóc thật? | Nghiên cứu trên chuột năm 2020 | (giáo dục) |
| 82 | Nội tiết tố và tóc phụ nữ | RT | Tóc bạn thay đổi sau sinh, tiền mãn kinh? | Đường nội tiết + `CycleRing` | Đi khám, dầu gội giảm gãy rụng |
| 83 | Thuốc mọc tóc: biết để hỏi bác sĩ | RT | Thuốc mọc tóc thật sự hoạt động thế nào? | `Miniaturize` đảo chiều | (không bán thuốc, chỉ giáo dục) |
| 84 | Thức khuya và tóc | RT | Bạn thức khuya liên tục, tóc mỏng dần? | Đồng hồ sinh học + nang tóc | (giáo dục) |
| 85 | Da đầu cháy nắng ở đường rẽ ngôi | DD | Đường rẽ ngôi của bạn cũng cháy nắng. | `HeadMap` vạch ngôi đỏ lên | Xịt chống nắng tóc |
| 86 | Da đầu khô bong khác gàu | GA | Da đầu bạn bong vảy nhưng không phải gàu. | 2 Panel: khô và dầu | Dầu gội dưỡng ẩm |
| 87 | Ngứa đỏ khi đổi dầu gội | DD | Đổi dầu gội mới, da đầu bạn đỏ ngứa? | Thử trên da trước 48 giờ | Dầu gội không hương liệu |
| 88 | Vảy nến da đầu | GA | Vảy dày, bạc, không hết dù đã trị gàu? | Mảng vảy → "đi khám" | Dầu gội salicylic (hỗ trợ) |
| 89 | Luân phiên dầu gội trị gàu | GA | Bạn dùng mãi một chai trị gàu? | Lịch 7 ngày luân phiên | Dầu gội trị gàu + dầu gội dịu nhẹ |
| 90 | Vì sao gàu cứ quay lại | GA | Hết gàu được 2 tuần, rồi gàu lại về? | `Microbe` sống lại khi ngừng | Dầu gội trị gàu |
| 91 | Serum và xịt dưỡng ngọn tóc | HT | Ngọn tóc bạn cần thêm một bước này. | Lớp phủ ngọn tóc | Serum, xịt dưỡng |
| 92 | Tóc xoăn tự nhiên giữ nếp | HC | Tóc xoăn của bạn không cần chải nhiều. | Nếp xoăn tách ra khi chải | Kem giữ nếp xoăn |
| 93 | Phục hồi keratin ở tiệm | HC | Phục hồi keratin ở tiệm, cần hỏi điều này. | `BondChain` + chip formaldehyde | Dầu gội không sulfate sau phục hồi |
| 94 | Lịch phục hồi 2 tuần sau uốn | HC | Vừa uốn tóc, 2 tuần tới bạn nên làm gì? | Calendar 14 ô | Ủ phục hồi |
| 95 | Lược nào cho tóc nào | GD | Cây lược của bạn đang làm gãy tóc? | 4 loại lược | Lược gỡ rối |
| 96 | "Tập" cho tóc bớt dầu bằng cách ít gội | LT | Ít gội để tóc quen, bớt tiết dầu? | MYTH/FACT + `Follicle` | Dầu gội da dầu |
| 97 | Gội đầu buổi tối có hại | LT | Gội đầu buổi tối có thật sự hại? | MYTH/FACT: sấy khô là đủ | Xịt chống nhiệt |
| 98 | Cạo trọc cho tóc dày hơn | LT | Cạo trọc để tóc mọc lại dày hơn? | 1 nang = 1 sợi, đầu sợi vát | (giáo dục) |
| 99 | Dầu gội đắt có tốt hơn | CS | Chai 500 nghìn có hơn chai 100 nghìn? | `IngredientLabel` 2 chai đặt cạnh nhau | Chọn theo hoạt chất |
| 100 | Lịch chăm tóc 1 tuần trọn vẹn | CS | Một tuần chăm tóc chuẩn trông thế này. | Calendar 7 ngày tổng kết cả series | Combo |

---

## 5. Số liệu cần tra lại trước khi viết kịch bản

Nguyên tắc: **chỉ nói điều có nguồn**, ưu tiên AAD (Viện Da liễu Hoa Kỳ), NHS, DermNet, Bộ Y tế, tạp chí da liễu. Chỗ nào bằng chứng yếu thì nói "nghiên cứu còn ít" thay vì khẳng định.

- **#03:** 50–100 sợi/ngày là con số AAD đưa ra; tổng số tóc khoảng 100.000 sợi (khác nhau theo màu tóc, xem #75).
- **#09:** Pha mọc kéo dài khoảng 2–7 năm, chuyển tiếp ~2–3 tuần, nghỉ ~3 tháng. Các nguồn ghi hơi khác nhau, nên dùng khoảng.
- **#12, #41:** Rụng tóc sau sốt / sau sinh / do căng thẳng (telogen effluvium) thường xuất hiện **2–3 tháng sau** biến cố và tự hồi phục trong vài tháng.
- **#13:** Dầu gội "pH cân bằng" thường nằm khoảng 4,5–5,5. Không nói một con số chuẩn tuyệt đối.
- **#19, #54, #83:** Hói di truyền chỉ có thuốc được cấp phép (minoxidil, finasteride) mới có bằng chứng mạnh. Dầu gội caffeine **chỉ hỗ trợ**, bằng chứng hạn chế. **Không bao giờ nói dầu gội làm mọc tóc.**
- **#24, #98:** Nhổ tóc bạc không làm mọc thêm; cạo trọc không làm tóc dày lên (đầu sợi mới vát nên chỉ *trông* dày hơn).
- **#30:** Biotin chỉ giúp khi cơ thể thiếu, mà thiếu biotin rất hiếm. Biotin liều cao còn làm sai kết quả một số xét nghiệm máu (FDA đã cảnh báo).
- **#29, #55, #56:** Bồ kết, bưởi, nước vo gạo hầu như chưa có thử nghiệm đáng kể trên người. Hương thảo có một nghiên cứu năm 2015 so với minoxidil 2%, mẫu nhỏ. Nói rõ giới hạn đó.
- **#39:** Thử độ xốp bằng cốc nước không chính xác (bị ảnh hưởng bởi dầu và cặn trên tóc). Nói rõ là "cách thử phổ biến nhưng không đáng tin".
- **#57:** Dầu dừa thấm vào sợi tóc tốt hơn dầu khoáng (Rele & Mohile, 2003).
- **#60:** Nghiên cứu Lee và cộng sự (2011): sấy cách 15 cm và di chuyển liên tục ít hại hơn để khô tự nhiên. Mẫu là tóc trong phòng thí nghiệm.
- **#66:** Nghiên cứu massage da đầu (Koyama 2016) mẫu rất nhỏ. Nói "có dấu hiệu", không hứa.
- **#81:** Nghiên cứu năm 2020 (Harvard, đăng trên Nature) là trên chuột. Phải nói rõ điều này.
- **#93:** Một số dịch vụ phục hồi keratin giải phóng formaldehyde khi ép nhiệt (FDA và OSHA đã cảnh báo).
- **Bệnh lý (#35, #70, #71, #82, #88):** chỉ mô tả dấu hiệu và khuyên gặp bác sĩ da liễu. Không chẩn đoán, không bán sản phẩm như cách chữa.

---

## 6. Lưu ý khi gắn giỏ hàng

- Dầu gội là **mỹ phẩm**, không được nói như thuốc. Dùng chữ **"giảm gàu", "giảm gãy rụng", "làm sạch", "nuôi dưỡng"**. Tránh các chữ **"chữa", "trị dứt", "mọc tóc", "hết hói"**. Đây vừa là quy định quảng cáo mỹ phẩm, vừa là chính sách của TikTok / Facebook (vi phạm dễ bị gỡ video hoặc khóa giỏ hàng).
- Lời đọc chỉ nói **loại** sản phẩm và hoạt chất. Tên sản phẩm cụ thể để ở giỏ hàng và mô tả. Như vậy video vẫn dùng được khi đổi hàng.
- Khoảng 1/5 số tập (giáo dục thuần, đi khám) **không gắn giỏ hàng**. Những tập này giữ uy tín cho kênh, nhờ đó các tập có giỏ hàng chuyển đổi tốt hơn.
- Ghi rõ "có gắn link tiếp thị" trong mô tả nếu nền tảng yêu cầu.
- Trước khi gắn giỏ hàng cho một tập, đối chiếu bảng thành phần thật của sản phẩm với điều video nói. Ví dụ: tập #11 nói ketoconazole thì chai trong giỏ phải có ketoconazole.
