# Kế hoạch series "Mỗi Ngày 1 Nguyên Tắc"

Video dọc 1080x1920 kiểu **Canvas Card V1**: nền lưới, thẻ trắng canvas, tiêu đề Anton đen/đỏ. Đăng Facebook Reels / YouTube Shorts.
Có 48 chủ đề, đã làm 2. Thư mục đăng: [upload/series-moi-ngay-1-nguyen-tac/](upload/series-moi-ngay-1-nguyen-tac/)

---

## 1. Khuôn cố định cho mọi tập

**Giao diện**
- Khung: chép từ `src/videos/SauChiecHu.tsx` (mẫu mới nhất). Thư viện dùng `src/lib/canvasCard.tsx`, **không dùng V2**.
- Tag đen: `MỖI NGÀY 1 NGUYÊN TẮC`. Ô bên cạnh ghi `NGUỒN: <tác giả / sách>`.
- Tiêu đề 2 dòng:
  - dòng 1 (đen) là tên nguyên tắc;
  - dòng 2 (đỏ) là lợi ích người xem nhận được;
  - mỗi dòng tối đa khoảng 24 ký tự.
- Khung 0 là thumbnail: cảnh so sánh hoặc sơ đồ tổng của tập.

**Khung kịch bản 7 phần** (theo bản "6 chiếc hũ" bạn viết)

| Phần | Nội dung | Gợi ý hình trong canvas |
|---|---|---|
| 1. Hook | So sánh hai người, hoặc hứa một lợi ích cụ thể có con số. Không mở bằng "Vì sao". | Người A đấu với người B, chip kết quả xanh và đỏ |
| 2. Nó là gì | Tên nguyên tắc, tác giả, một câu định nghĩa | Chip tác giả, khung chọn |
| 3. Vì sao hay | 3 điểm, mỗi điểm 1–2 câu | 3 ô số, chữ highlight, chữ gạch đỏ là lỗi thường gặp |
| 4. Cách làm | Các bước hoặc các phần | Hũ, ô, dây nối, chip chi tiết |
| 5. Ví dụ đời thường | Có con số (lương 10 triệu, 25 phút, 1%…) | Thanh chia, đếm số, đồ thị |
| 6. Lưu ý | Linh hoạt, điều chỉnh, sai lầm hay gặp | Hai phương án đặt cạnh nhau |
| 7. Kết tương tác | Xoay vòng 6 kiểu, không lặp kiểu ở 2 tập liền nhau | Câu hỏi + nút bình luận |

**Độ dài:** nên **45–75 giây** (khoảng 150–220 chữ ở tốc độ 1.2). Chỉ chủ đề nhiều phần như 6 hũ mới kéo tới khoảng 1 phút 40.
**Kiểu kết xoay vòng:** A/B → Con số → Gửi bạn bè → Nhá tập sau → Lưu mẹo → Đố vui → lặp lại.

**Thành phần canvas có sẵn:** `Jar`, `Tile`, `Chip`, `Wire`, `Select`, `Txt` (highlight / gạch), `SplitBar`, `Panel`, `Cursor`, `BigNum`, `Swatch`.
**Cần làm thêm khi tới tập tương ứng** (mỗi cái làm một lần rồi dùng lại):

| Thành phần | Dùng cho |
|---|---|
| `Timer` (đồng hồ đếm vòng) | Pomodoro, 2 phút, 5 giây, nghỉ giữa giờ |
| `Matrix2x2` | Eisenhower, chi phí cơ hội |
| `Curve` (đồ thị đường vẽ dần) | Lãi kép, 1% mỗi ngày, Ebbinghaus, Dunning-Kruger |
| `Calendar` (lưới ngày / giờ) | 21 ngày, Time Blocking, ngủ đều đặn |
| `Checklist` | 2 phút, 5S, KonMari, tối giản |
| `FlipCard` (thẻ lật) | Active Recall, Spaced Repetition, Feynman |

**Sản xuất theo lô 4 video:** viết 4 kịch bản → bạn duyệt → đọc giọng nối tiếp trong 1 lệnh → dựng TSX trong lúc chờ → render. Mặc định làm nhanh, nhưng **luôn đối chiếu bản ghi Whisper** để bắt nuốt chữ. Câu có dấu hai chấm hoặc nhiều vế số thì tách ngắn ngay từ đầu.

**Lịch đăng:** 1 video/ngày, khoảng 7 tuần. Thứ tự dưới đây **xen kẽ 8 nhóm** để thử xem nhóm nào được xem nhiều. Sau 2 tuần, xem số liệu rồi dồn tiếp các chủ đề của nhóm tốt nhất lên trước.

**Hashtag chung theo nhóm** (title: `Tiêu Đề | Mỗi Ngày 1 Nguyên Tắc #ChuDe #Nhom #YTShorts`):

| Nhóm | Hashtag |
|---|---|
| Tài chính cá nhân | #TaiChinh |
| Quản lý thời gian | #QuanLyThoiGian |
| Phát triển bản thân | #PhatTrienBanThan |
| Tâm lý & giao tiếp | #TamLy |
| Mẹo cuộc sống | #MeoVat |
| Sức khỏe | #SucKhoe |
| Tư duy & quyết định | #TuDuy |
| Học tập & ghi nhớ | #HocTap |

---

## 2. Danh sách 48 tập (thứ tự đăng đề xuất)

Ký hiệu nhóm: TC tài chính · TG thời gian · PT phát triển · TL tâm lý · MV mẹo · SK sức khỏe · TD tư duy · HT học tập.

| # | Chủ đề | Nhóm | Hook gợi ý | Hình chủ đạo trong canvas | Kết | Trạng thái |
|---|---|---|---|---|---|---|
| 01 | Nguyên tắc 6 chiếc hũ | TC | Cùng 10 triệu, người còn tiết kiệm, người hết sạch | 6 hũ thủy tinh | A/B | ✅ Đã làm |
| 02 | Quy tắc 50/30/20 | TC | Lương 10 triệu, mới ngày 25 đã hết sạch | 3 ô 50/30/20, thanh chia | Con số | ✅ Đã làm |
| 03 | Pomodoro | TG | Bạn không thiếu thời gian, bạn thiếu tập trung | Đồng hồ cà chua 25/5, 4 bước | Câu hỏi 1-2-3 | ✅ Đã làm |
| 04 | 1% mỗi ngày | PT | Mỗi ngày tốt hơn 1%, sau một năm thay đổi đến mức nào? | Đồ thị 1,01 mũ 365 đấu với 0,99 mũ 365, bậc tiến bộ | Câu hỏi 3 lựa chọn | ✅ Đã làm |
| 05 | Hiệu ứng hào quang | TL | 7 giây đầu, người ta đã chấm điểm bạn | Panel người đẹp và người luộm thuộm, chip đánh giá | Lưu mẹo | ✅ |
| 06 | Quy tắc 10-10-10 | TD | Quyết định khó? Hỏi mình 3 câu: 10 phút, 10 tháng, 10 năm | 3 cột thời gian, dây nối | Đố | ✅ |
| 07 | Phương pháp Feynman | HT | Không giải thích được cho trẻ 12 tuổi là bạn chưa hiểu | 4 bước, FlipCard | A/B | ✅ |
| 08 | Quy tắc 24 giờ trước khi mua | TC | Món đồ bạn thèm hôm nay, ngày mai bạn sẽ quên | Giỏ hàng + Timer 24h, chip "còn muốn?" | Con số | ✅ |
| 09 | Ma trận Eisenhower | TG | Bạn bận cả ngày mà việc quan trọng vẫn chưa làm | Matrix2x2 kéo việc vào ô | Gửi bạn | ✅ |
| 10 | Quy tắc 1 vào 1 ra | MV | Tủ đồ của bạn sẽ không bao giờ đầy lại | Tủ đồ: 1 món vào, 1 món ra | Tập sau | ✅ |
| 11 | Hiệu ứng Dunning-Kruger | TL | Người biết ít thường tự tin nhất | Curve (ghi chú bên dưới) | Đố | ✅ |
| 12 | Lãi kép | TC | 1 triệu mỗi tháng, 30 năm sau thành bao nhiêu? | Curve tăng dốc, BigNum đếm | Con số | ✅ |
| 13 | Quy tắc 2 phút | TG | Việc dưới 2 phút? Làm ngay, đừng ghi chép | Checklist + Timer 2 phút | Lưu mẹo | ✅ |
| 14 | 21 ngày tạo thói quen | PT | 21 ngày tạo thói quen? Nghiên cứu nói khác | Calendar 21 ô rồi mở rộng ra 66 ô | A/B | ✅ |
| 15 | Ánh sáng buổi sáng | SK | 10 phút nắng sáng giúp tối bạn dễ ngủ hơn | Đồng hồ sinh học, mặt trời và mặt trăng | Gửi bạn | ✅ |
| 16 | Chi phí cơ hội | TD | Ly cà phê 50K mỗi ngày không chỉ tốn 50K | Hai nhánh lựa chọn, nhánh bị bỏ gạch đỏ | Tập sau | ✅ |
| 17 | Spaced Repetition | HT | Học 1 lần nhớ 1 tuần, học đúng lúc nhớ cả năm | Calendar ôn ngày 1-3-7-14-30 | Lưu mẹo | ✅ |
| 18 | Trả tiền cho bản thân trước | TC | Bạn trả cho chủ nhà, cho quán, còn mình thì sao? | Thứ tự chi tiêu đảo ngược, Jar tiết kiệm | Đố | ✅ |
| 19 | Pareto 80/20 | TG | 20% việc bạn làm tạo ra 80% kết quả | SplitBar 20/80, Tile | A/B | ✅ |
| 20 | Đặt câu hỏi mở | TL | Đổi 1 chữ trong câu hỏi, người ta kể cho bạn cả chuyện | Bong bóng chat: câu đóng và câu mở | Con số | ✅ |
| 21 | KonMari | MV | Giữ lại món nào làm bạn vui, bỏ hết phần còn lại | Checklist 5 nhóm đồ theo thứ tự | Gửi bạn | ✅ |
| 22 | Tư duy ngược | TD | Muốn thành công, hãy hỏi làm sao để thất bại | Mũi tên đảo chiều, danh sách "tránh" | Tập sau | ✅ |
| 23 | Active Recall | HT | Đọc lại 5 lần không bằng tự hỏi 1 lần | FlipCard hỏi và đáp | Lưu mẹo | ✅ |
| 24 | Tác dụng của đi bộ | SK | Đi bộ bao nhiêu bước là đủ? Không phải 10.000 | BigNum số bước, Curve lợi ích | Đố || ✅ |
| 25 | Snowball trả nợ | TC | Có 4 khoản nợ? Trả khoản nhỏ nhất trước | Quả cầu tuyết lăn qua 4 thẻ nợ | A/B || ✅ |
| 26 | Ăn con ếch | TG | Việc bạn ngại nhất, hãy làm đầu tiên | Danh sách việc, việc khó lên đầu | Con số || ✅ |
| 27 | Kaizen | PT | Thay đổi nhỏ đến mức không thể thất bại | Bậc thang nhỏ dần lên | Gửi bạn || ✅ |
| 28 | Hiệu ứng Benjamin Franklin | TL | Muốn ai đó quý bạn? Hãy nhờ họ giúp | 2 nhân vật, mũi tên nhờ giúp | Tập sau || ✅ |
| 29 | Dao cạo Occam | TD | Lời giải đơn giản nhất thường là lời giải đúng | 3 giả thuyết, cắt bớt còn 1 | Đố || ✅ |
| 30 | Đường cong lãng quên | HT | Học xong 1 ngày, bạn đã quên phần lớn | Curve Ebbinghaus, nhấp ôn tập | Lưu mẹo || ✅ |
| 31 | Nghỉ ngơi giữa giờ | SK | Ngồi liền 3 tiếng, năng suất bạn tụt dần | Timer + thanh năng lượng | A/B | |
| 32 | Time Blocking | TG | Lịch trống thì việc khác sẽ lấp vào | Calendar giờ, kéo khối màu | Con số | |
| 33 | Atomic Habits | PT | Đừng đặt mục tiêu, hãy xây hệ thống | 4 luật, 4 Tile | Gửi bạn | |
| 34 | Lắng nghe chủ động | TL | Bạn đang nghe hay chỉ chờ tới lượt nói? | Bong bóng chat, 3 kỹ thuật | Tập sau | |
| 35 | Quy tắc 5S | MV | 5 chữ S của người Nhật cho bàn làm việc | 5 Tile, Checklist | Đố | |
| 36 | Vòng tròn ảnh hưởng | TD | Bạn đang lo những việc mình không thay đổi được | 2 vòng tròn lồng nhau, chip lo lắng | Lưu mẹo | |
| 37 | Cornell Notes | HT | Chia trang giấy thành 3 phần, học nhớ lâu hơn | Trang giấy chia ô | A/B | |
| 38 | Ngủ đều đặn | SK | Ngủ đủ mà vẫn mệt? Có thể do giờ ngủ thất thường | Calendar giờ ngủ lệch và đều | Con số | |
| 39 | Quy tắc 5 giây | TG | Đếm 5-4-3-2-1 rồi làm, trước khi não kịp ngăn | Timer đếm ngược | Gửi bạn | |
| 40 | Vòng lặp thói quen | PT | Mọi thói quen đều chạy theo 1 vòng 4 bước | Vòng 4 nút nối dây | Tập sau | |
| 41 | Không phán xét | TL | Người ta mở lòng khi thấy mình không bị đánh giá | Chip phán xét bị gạch, chip hỏi | Đố | |
| 42 | Sơ đồ tư duy | MV | Ghi 1 trang thay vì 10 trang | Node trung tâm, nhánh nối dây | Lưu mẹo | |
| 43 | Tư duy dài hạn | TD | Người giàu nghĩ theo năm, người vội nghĩ theo ngày | Đường thời gian, Curve | A/B | |
| 44 | Học bằng thực hành | HT | Nghe nhớ ít, làm nhớ nhiều | Thanh so sánh các cách học | Con số | |
| 45 | Ăn uống cân bằng | SK | Một đĩa ăn chia 4 phần là đủ | Đĩa ăn chia phần (SplitBar tròn) | Gửi bạn | |
| 46 | Quy tắc 5 phút | PT | Lười? Chỉ hứa với mình làm 5 phút | Timer 5 phút kéo dài thành 30 | Tập sau | |
| 47 | Nguyên tắc tối giản | MV | Bạn chỉ dùng 20% đồ mình có | Tủ đồ, gạch bớt món | Đố | |
| 48 | Sắp xếp công việc cá nhân | MV | Mỗi sáng chỉ chọn 3 việc quan trọng nhất | Checklist 3 việc | Lưu mẹo | |

---

## 3. Lưu ý số liệu (tra lại bằng WebSearch trước khi viết kịch bản)

- **#14 "21 ngày":** đây là quan niệm phổ biến, bắt nguồn từ Maxwell Maltz. Nghiên cứu của Lally và cộng sự (2009) cho trung bình khoảng 66 ngày, dao động 18–254 ngày. Nên làm dạng "sự thật về 21 ngày", tránh khẳng định 21 ngày là đúng.
- **#04 "1%":** 1,01 mũ 365 ≈ 37,8 và 0,99 mũ 365 ≈ 0,03 là phép tính minh họa trong *Atomic Habits*, không phải đo thực tế.
- **#11 Dunning-Kruger:** đường cong "đỉnh ngu ngốc / thung lũng tuyệt vọng" hay thấy trên mạng không nằm trong bài nghiên cứu năm 1999. Nếu vẽ thì ghi rõ là minh họa phổ biến.
- **#12 Lãi kép:** câu "Einstein nói lãi kép là kỳ quan thứ 8" là giai thoại không có nguồn, không dùng. Tính ví dụ bằng lãi suất giả định và ghi rõ là giả định.
- **#24 Đi bộ:** mốc 10.000 bước có gốc từ quảng cáo máy đếm bước ở Nhật. Cần tra các phân tích gần đây về số bước có lợi trước khi đưa con số.
- **#13 / #46:** "Quy tắc 2 phút" có hai nghĩa: theo David Allen (GTD) là việc dưới 2 phút thì làm ngay; theo James Clear là bắt đầu thói quen bằng phiên bản 2 phút. Chọn một nghĩa, và để #46 khác #13.
- **#26 Ăn con ếch:** câu Mark Twain gắn với ý này là giai thoại; nguồn chính là sách của Brian Tracy.
- **#30 Ebbinghaus:** tỉ lệ quên như "70% sau 24 giờ" mỗi nguồn ghi một khác. Nói "phần lớn", đừng nói con số tuyệt đối.
- **#15, #24, #31, #38, #45 (sức khỏe):** chỉ nói ở mức thói quen chung, dẫn nguồn uy tín (WHO, Bộ Y tế, Viện Dinh dưỡng), không khuyên chữa bệnh.
- **#48:** chủ đề hơi chung. Đề xuất cụ thể hóa thành "3 việc quan trọng nhất mỗi ngày" (MIT) như trong bảng.
- **Trùng ý:** #33 Atomic Habits với #40 Vòng lặp thói quen và #04 1% (cùng sách). Nên tách góc: #04 nói về con số, #33 nói về 4 luật, #40 nói về vòng lặp và cách phá thói quen xấu.
