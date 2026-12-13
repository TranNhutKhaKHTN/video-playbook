# Kế hoạch series "Tâm Linh Dân Gian" – Giải thích hiện tượng tâm linh

Video dọc 1080x1920, đăng FB Reels / YouTube Shorts trên page Tâm linh.
Series này chỉ làm dạng **"hiện tượng X là gì, dân gian giải thích ra sao"**, nối tiếp các tập 01–06 đã làm (Vía, Ma dắt, Chó tru đêm, Giật mắt, Ma da, Chạng vạng).
Các chủ đề **kiêng kỵ** ("Vì sao không nên…") thuộc dòng khác ([video-tam-linh/](../video-tam-linh/)), nên không đưa vào đây.

Thư mục đăng: [upload/series-tam-linh/](upload/series-tam-linh/). Số tập đi tiếp từ **17**.
Có 40 chủ đề, đánh dấu ⭐ là làm trước.

---

## 1. Khuôn cố định cho mọi tập

**Giao diện:** chép khung từ `src/videos/ViaLaGi.tsx` (các tập mới nhất có thể lấy `MaDat.tsx`, `ChangVang.tsx` làm mẫu).
- Cảnh trời đêm xanh đen, trăng tròn, sương mù, vignette. Ma là bóng trắng mờ, người là bóng đen SVG, **không dùng sticker viền trắng**.
- Tiêu đề font Anton: dòng màu kem + cụm chữ đỏ `#e0141e` in nghiêng.
- Nhạc nền "Midnight in the Empty Village".
- Khung 0 là thumbnail.

**Giọng:** `21c5900a`, tốc độ **1.1**, mỗi tập 1 giọng, có vietsub.

**Khung kịch bản 6 phần** (dài 45–70 giây):

| Phần | Nội dung | Lưu ý |
|---|---|---|
| 1. Hook (≤2s) | 8–12 từ, **mở bằng "Bạn…"** và là trải nghiệm của chính người xem | `lead 0.1`, cảnh và chữ to hiện ngay từ khung 1, có cú đập (rung + boom) trước 1,5s |
| 2. Nó là gì | Tên gọi dân gian, mỗi vùng gọi ra sao | Chip tên gọi |
| 3. Dân gian giải thích | 2–3 lớp giải thích (hồn vía, âm khí, người khuất…) | **Không chèn phần "khoa học nói gì"** |
| 4. Câu chuyện / dấu hiệu | Một chuyện kể ngắn hoặc 3 dấu hiệu nhận biết | Lúc này mới hiện ma hoặc bóng trắng |
| 5. Ông bà dặn | Cách hóa giải hay phòng tránh theo dân gian | Giữ được lời dặn an toàn (không đi một mình…) |
| 6. Kết | "Dù tin hay không…" | KHÔNG thêm câu hỏi/thẻ tương tác cuối (user bỏ từ 2026-12-11) |

**Kết (từ 2026-12-11):** chỉ kết bằng câu "Dù tin hay không…", KHÔNG có câu hỏi A/B, đố vui hay thẻ tương tác. Cột "Kết" bên dưới là kế hoạch cũ, bỏ qua.

**Tiêu đề:** `Tiêu Đề Viết Hoa | Tâm Linh Dân Gian #ChuDe #TamLinh #YTShorts`, tối đa 100 ký tự.

**Tránh:** ma gà, ma Hời, gắn ma lai với một dân tộc cụ thể, hướng dẫn làm bùa ngải hay gọi hồn.

---

## 2. Danh sách 40 chủ đề

Mỗi dòng gồm tên tập, câu hook, hình chính và kiểu kết. Kiểu kết ghi sẵn theo thứ tự làm nên khi đổi thứ tự thì xoay lại.

### A. Trên cơ thể và giấc ngủ (10)

| # | Chủ đề | Hook | Hình chính | Kết |
|---|---|---|---|---|
| 17 ⭐ | **Bóng Đè Là Gì?** | "Bạn tỉnh giữa đêm, mở mắt được mà không cử động nổi." | Bóng đen ngồi trên ngực người nằm | A/B: đã từng bị chưa? |
| 18 ⭐ | **Nóng Tai Là Có Người Nhắc?** | "Bạn bỗng nóng ran một bên tai, đang có người nhắc bạn." | Tai đỏ rực, sóng âm từ xa | Con số: bên trái hay phải? |
| 19 ⭐ | **Trẻ Nhỏ Nhìn Chằm Chằm Vào Góc Nhà** | "Bạn có thấy em bé cứ nhìn vào góc nhà rồi cười?" | Nôi, góc tối có bóng trắng | Gửi bạn bè có con nhỏ |
| 20 | **Ớn Lạnh Sống Lưng Không Lý Do** | "Bạn đang đứng yên thì sống lưng bỗng lạnh toát." | Luồng sương lạnh lướt sau lưng | Tập sau |
| 21 | **Déjà Vu – Cảnh Này Mình Đã Thấy Rồi?** | "Bạn chắc chắn mình đã đứng ở đây, nói câu này rồi." | Hai cảnh chồng mờ lên nhau | Đố vui |
| 22 | **Hắt Hơi Mấy Cái Là Điềm Gì?** | "Bạn hắt hơi liền ba cái, ông bà bảo là có điềm." | 1–2–3 cái hắt hơi, mỗi cái một nghĩa | Lưu mẹo |
| 23 | **Ngứa Lòng Bàn Tay Là Sắp Có Tiền?** | "Bạn ngứa tay trái thì đừng vội gãi." | Bàn tay phát sáng, đồng xu | A/B: tay trái hay phải? |
| 24 | **Vết Bầm Không Rõ Nguyên Nhân – Ma Cấu?** | "Bạn ngủ dậy thấy vết bầm mà không nhớ va vào đâu." | Vết tím trên tay, bàn tay ma mờ | Con số |
| 25 | **Giật Mình Như Bị Rơi Khi Ngủ** | "Bạn đang ngủ bỗng giật bắn như vừa rơi xuống vực." | Hồn vía tách khỏi thân rồi rơi lại | Gửi bạn bè |
| 26 | **Mộng Du – Hồn Đi Chơi Đêm?** | "Bạn có từng tỉnh dậy ở chỗ khác với lúc đi ngủ?" | Bóng người đi trong hành lang, mắt nhắm | Tập sau |

### B. Trong nhà (10)

| # | Chủ đề | Hook | Hình chính | Kết |
|---|---|---|---|---|
| 27 ⭐ | **Bướm Đen Bay Vào Nhà – Người Khuất Về Thăm?** | "Bạn thấy con bướm đen đậu mãi trên bàn thờ không đi." | Bướm đen, khói hương | Gửi bạn bè |
| 28 ⭐ | **Hương Cháy Lệch, Tàn Hương Cong Là Điềm Gì?** | "Bạn thắp ba nén hương, một nén cháy nhanh bất thường." | Ba nén hương cháy không đều | Lưu mẹo: cách đọc tàn hương |
| 29 | **Nến Nổ Hoa Đèn** | "Bạn thấy ngọn nến nổ lách tách thành hoa, nghĩa là gì?" | Bấc nến nở hoa đỏ | Đố vui |
| 30 ⭐ | **Tiếng Gõ Cửa Lúc Nửa Đêm** | "Bạn nghe ba tiếng gõ cửa lúc nửa đêm, đừng mở vội." | Cửa gỗ, bóng dưới khe cửa | A/B: mở hay không? |
| 31 | **Đồng Hồ Dừng Đúng Lúc Người Mất** | "Bạn có tin chiếc đồng hồ biết khi chủ nó ra đi?" | Đồng hồ treo tường đứng kim | Con số |
| 32 | **Gương Tự Nhiên Nứt Vỡ** | "Bạn chẳng đụng vào mà chiếc gương tự nứt một đường." | Vết nứt lan trên gương, bóng phản chiếu lạ | Tập sau |
| 33 | **Ma Xó – Tiếng Động Trong Bếp** | "Bạn nghe tiếng xoong nồi lục cục trong bếp lúc khuya." | Góc bếp tối, bóng nhỏ | Nhá truyện "Ma xó trong bếp" |
| 34 | **Mèo, Chó Nhìn Vào Khoảng Không** | "Bạn có thấy con mèo cứ nhìn trừng vào chỗ không có ai?" | Mèo dựng lông, khoảng không có bóng mờ | Gửi bạn bè |
| 35 | **Chim Lạ Bay Vào Nhà** | "Bạn thấy chim lạ bay vào nhà, ông bà bảo là có điềm." | Chim đậu trên xà nhà | A/B: lành hay dữ? |
| 36 | **Tắc Kè Kêu Đếm Tiếng** | "Bạn nghe tắc kè kêu, đã bao giờ đếm thử chưa?" | Tắc kè trên tường, số đếm | Đố vui |

### C. Ngoài đường và thiên nhiên (10)

| # | Chủ đề | Hook | Hình chính | Kết |
|---|---|---|---|---|
| 37 ⭐ | **Ma Giấu – Trẻ Mất Tích Rồi Tìm Thấy Chỗ Lạ** | "Bạn có nghe chuyện đứa trẻ mất tích, tìm thấy trong bụi tre?" | Bụi tre, đứa trẻ ngồi im, bóng trắng | Gửi bạn bè |
| 38 ⭐ | **Ma Trơi Là Gì?** | "Bạn đi đêm qua nghĩa địa, thấy đốm lửa xanh bay theo." | Đốm lửa xanh lơ lửng trên cánh đồng | Nhá truyện "Ma trơi" |
| 39 | **Gió Lốc Xoáy Giữa Trưa – Cô Hồn Đi Qua?** | "Bạn thấy cơn gió xoáy nhỏ cuốn lá giữa trưa nắng." | Cột lá xoáy trên đường đất | Lưu mẹo |
| 40 | **Vì Đâu Cây Đa, Cây Gạo Có Ma?** | "Bạn có dám đi qua gốc đa đầu làng lúc nửa đêm?" | Cây đa, rễ buông, bóng trắng | A/B: có dám không? |
| 41 | **Ngã Ba, Ngã Tư – Nơi Âm Khí Tụ** | "Bạn có để ý người ta hay đốt vàng mã ở ngã ba?" | Ngã ba đường, tàn vàng mã | Đố vui |
| 42 | **Khúc Cua Tử Thần** | "Bạn có biết đoạn đường nào gần nhà hay có tai nạn lặp lại?" | Khúc cua, bia nhỏ ven đường | Con số |
| 43 | **Gấu Ăn Trăng – Vì Sao Gõ Nồi Khi Nguyệt Thực?** | "Bạn thấy trăng đang tròn bỗng bị nuốt dần." | Trăng bị khuyết, người gõ mâm | Tập sau |
| 44 | **Ma Trành – Hồn Người Bị Hổ Vồ** | "Bạn nghe tiếng người quen gọi trong rừng, đừng trả lời." | Rừng đêm, mắt hổ, bóng người | Nhá truyện "Ma trành" |
| 45 | **Mưa Giữa Trời Nắng Có Điềm Gì?** | "Bạn đang đứng giữa nắng chang chang thì trời đổ mưa." | Nắng và mưa cùng lúc, cầu vồng mờ | A/B |
| 46 | **Đom Đóm Bay Vào Nhà – Hồn Người Khuất?** | "Bạn thấy con đom đóm bay vào nhà đúng đêm giỗ." | Đốm sáng vàng trên bàn thờ | Gửi bạn bè |

### D. Sinh tử và hồn vía (10)

| # | Chủ đề | Hook | Hình chính | Kết |
|---|---|---|---|---|
| 47 ⭐ | **Hồi Quang Phản Chiếu** | "Bạn có biết người sắp mất thường khỏe lại bất ngờ?" | Ngọn đèn dầu bùng sáng rồi tắt | Gửi bạn bè |
| 48 ⭐ | **Vì Sao Hồn Người Mất Ở Lại 49 Ngày?** | "Bạn có biết 49 ngày đầu, người mất vẫn còn trong nhà?" | Bóng trắng đứng ở ngưỡng cửa, lịch 49 ngày | Con số |
| 49 | **Báo Mộng – Người Khuất Về Trong Giấc Mơ** | "Bạn mơ thấy người thân đã mất về dặn một điều." | Giấc mơ khung sương mù | A/B: từng mơ chưa? |
| 50 | **Người Sắp Mất Thấy Người Thân Đến Đón** | "Bạn có nghe người hấp hối nói ông bà đã đến đón?" | Bóng người đứng đầu giường | Tập sau |
| 51 | **Trùng Tang Là Gì?** | "Bạn có biết vì sao có nhà liên tiếp có người mất?" | Ba ngôi mộ nối nhau | Lưu mẹo |
| 52 | **Quỷ Nhập Tràng – Vì Sao Phải Canh Mèo?** | "Bạn có biết vì sao nhà có tang phải nhốt mèo?" | Mèo đen nhảy qua quan tài | Nhá truyện "Quỷ nhập tràng" |
| 53 | **Thần Giữ Của** | "Bạn đào được hũ vàng dưới đất, đừng vội mang về." | Chum vàng, bóng người canh | Đố vui |
| 54 | **Mắt Âm Dương – Người Nhìn Thấy Ma** | "Bạn có quen ai nói nhìn thấy những thứ người khác không thấy?" | Một con mắt phát sáng nửa xanh nửa vàng | A/B |
| 55 | **Vết Bớt Là Dấu Vết Kiếp Trước?** | "Bạn có vết bớt từ lúc mới sinh, ông bà kể là có lý do." | Vết bớt, bóng kiếp trước mờ | Con số: bớt ở đâu? |
| 56 | **Đứa Trẻ Nhớ Kiếp Trước** | "Bạn có tin đứa trẻ ba tuổi kể đúng tên làng nó chưa từng tới?" | Đứa trẻ chỉ về ngôi làng xa | Gửi bạn bè |

---

## 3. Lịch làm và đăng

- **Nhịp đăng:** 1 tập/ngày, buổi tối (19h–21h) trên page Tâm linh, để xen với dòng kiêng kỵ và truyện ma.
- **Nhịp làm:** mỗi lượt làm 3 tập theo chế độ làm nhanh (takes 1, soát một ảnh ghép rồi render).
- **Thứ tự đợt đầu (10 tập ⭐):** 17 Bóng đè → 27 Bướm đen → 47 Hồi quang → 30 Gõ cửa nửa đêm → 18 Nóng tai → 38 Ma trơi → 48 Hồn 49 ngày → 19 Trẻ nhìn góc nhà → 37 Ma giấu → 28 Hương cháy lệch.
  Thứ tự này xen kẽ bốn nhóm để không bị lặp cảnh.
- **Kéo người xem sang truyện ma:** các tập 33, 38, 44, 52 trùng chủ đề với truyện ma 2.5D đã làm (Ma xó trong bếp, Ma trơi, Ma trành, Quỷ nhập tràng). Ở các tập này, kết bằng "Nhá truyện" và ghim link truyện vào bình luận.
- **Sau 10 tập đầu:** xem số liệu giữ chân ở giây thứ 3. Nhóm nào tốt hơn thì làm tiếp nhóm đó trước.

## 4. Theo dõi tiến độ

| # | Chủ đề | Kịch bản | Video | Đã đăng |
|---|---|---|---|---|
| 01–06 | Vía, Ma dắt, Chó tru đêm, Giật mắt, Ma da, Chạng vạng | ✅ | ✅ | |
| 17 | Bóng đè | ✅ | ✅ `out/bong-de.mp4` | |
| 27 | Bướm đen | ✅ | ✅ `out/buom-den.mp4` | |
| 47 | Hồi quang phản chiếu | ✅ | ✅ `out/hoi-quang.mp4` | |
| 30 | Gõ cửa nửa đêm | ✅ | ✅ `out/go-cua-nua-dem.mp4` | |
| 18 | Nóng tai | ✅ | ✅ `out/nong-tai.mp4` | |
| 38 | Ma trơi | ✅ | ✅ `out/ma-troi-la-gi.mp4` | |
| 48 | Hồn ở lại 49 ngày | ✅ | ✅ `out/hon-49-ngay.mp4` | |
| 19 | Trẻ nhìn góc nhà | ✅ | ✅ `out/tre-nhin-goc-nha.mp4` | |
| 37 | Ma giấu | ✅ | ✅ `out/ma-giau.mp4` | |
| 28 | Hương cháy lệch | ✅ | ✅ `out/huong-chay-lech.mp4` | |
| 20 | Ớn lạnh sống lưng | ✅ | ✅ `out/on-lanh-song-lung.mp4` | |
| 29 | Nến nổ hoa đèn | ✅ | ✅ `out/nen-no-hoa-den.mp4` | |
| 21 | Déjà vu | ✅ | ✅ `out/deja-vu-la-gi.mp4` | |
| 22 | Hắt hơi | ✅ | ✅ `out/hat-hoi-la-diem-gi.mp4` | |
| 23 | Ngứa lòng bàn tay | ✅ | ✅ `out/ngua-long-ban-tay.mp4` | |
| 24 | Vết bầm – ma cấu | ✅ | ✅ `out/vet-bam-ma-cau.mp4` | |
| 25 | Giật mình như rơi | ✅ | ✅ `out/giat-minh-roi.mp4` | |
| 26 | Mộng du | ✅ | ✅ `out/mong-du-la-gi.mp4` | |
| 31 | Đồng hồ dừng | ✅ | ✅ `out/dong-ho-dung.mp4` | |
| 32 | Gương tự nứt | ✅ | ✅ `out/guong-tu-nut.mp4` | |
| 33 | Ma xó | ✅ | ✅ `out/ma-xo-la-gi.mp4` | |
| 34 | Mèo chó nhìn khoảng không | ✅ | ✅ `out/meo-nhin-khoang-khong.mp4` | |
| 35 | Chim lạ bay vào nhà | ✅ | ✅ `out/chim-la-vao-nha.mp4` | |
