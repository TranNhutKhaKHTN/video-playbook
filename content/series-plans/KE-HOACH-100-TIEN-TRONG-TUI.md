# Series "TIỀN TRONG TÚI BẠN" – 100 video

**Một chủ đề duy nhất:** giải thích kinh tế đời thường cho người bình thường.

## Khuôn video (giống nhau cho cả 100 video)

1. **Hook (0–3s):** KHÔNG hỏi "Vì sao". Dùng 1 trong 6 kiểu hook bên dưới.
2. **Nhân vật quen:** một người bình thường (anh shipper, chị bán hàng, bạn sinh viên…) gặp chuyện.
3. **Chuỗi nhân–quả 3–4 bước:** A → B → C → giá/tiền thay đổi (bằng hình, không thuật ngữ).
4. **Chốt:** "Vậy nên lần sau khi bạn ___, hãy nhớ ___."
5. **Câu hỏi A/B cuối video** mời bình luận.

## 6 kiểu hook

| Kiểu | Công thức | Ví dụ |
|---|---|---|
| 💸 **Bạn đang mất tiền** | "Mỗi lần bạn ___, bạn đang mất ___." | "Mỗi lần bấm freeship, bạn vẫn đang trả tiền ship." |
| 😱 **Sự thật gây sốc** | Một con số/sự thật ngược trực giác. | "Một chiếc ô tô ở VN, mua được gần 2 chiếc ở Mỹ." |
| 🕵️ **Bí mật nghề** | "Chủ ___ không muốn bạn biết điều này." | "Siêu thị cố tình để sữa ở góc xa nhất." |
| 🔄 **Nghịch lý** | Hai điều tưởng mâu thuẫn. | "Không ai mua nhà, nhưng giá nhà không hề giảm." |
| 👤 **Mở bằng câu chuyện** | Một người, một khoảnh khắc. | "Anh Tuấn gửi ngân hàng 100 triệu. 10 năm sau, anh mất trắng 40 triệu." |
| 🎯 **Thách thức** | Đố / thử thách người xem. | "Đoán xem: 1 ly trà sữa 30 nghìn, chủ quán lời được bao nhiêu?" |

## 6 kiểu kết (xoay vòng, không dùng một kiểu 2 video liền nhau)

| Kiểu | Component | Mục tiêu | Ví dụ |
|---|---|---|---|
| 🅰️ **Chọn A/B** | `AskCard` | bình luận | "Giữ tiền bằng vàng hay gửi ngân hàng?" |
| 🔢 **Bình luận con số** | `NumberCard` | bình luận | "Bạn cần bao nhiêu NĂM để mua nhà?" |
| 📤 **Gửi cho bạn bè** | `TagCard` | chia sẻ | "Gửi cho người bạn đang ở trọ thành phố" |
| ⏭️ **Nhá tập sau** | `NextCard` | theo dõi | "Tập sau: ly cà phê 50K sao quán vẫn khó sống?" |
| ✅ **Lưu 3 mẹo** | `TipsCard` | lưu video | "3 mẹo không bị app vay tiền lừa" |
| ❓ **Đố vui** | `QuizCard` | bình luận + ghim | "Đố bạn: 100 triệu năm 2015 giờ còn bao nhiêu? A/B/C" |

Các component ở `src/lib/endings.tsx` (AskCard ở `econ2.tsx`).

**Luật hook:** dưới 15 từ · có chữ "bạn" hoặc một con số · hình ảnh frame đầu phải khớp câu hook.
**Luật số liệu:** mọi con số trong hook phải kiểm tra lúc viết kịch bản; sai/phóng đại thì sửa hook.

⭐ = làm trước. Đã bỏ các chủ đề đã làm (giá xăng, lãi suất, in tiền, USD, iPhone, app miễn phí, thuế quan, đất hiếm).

---

## 1. Đi chợ – giá cả hằng ngày (20)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 1 ⭐ | Giá vàng VN cao hơn thế giới | "Mỗi chỉ vàng bạn mua, có cả triệu đồng không phải giá của vàng." |
| 2 ⭐ | Bát phở 5 nghìn lên 50 nghìn | "Bát phở không ngon hơn 10 lần. Nhưng bạn đang trả gấp 10 lần." |
| 3 ⭐ | Hàng Trung Quốc rẻ vô lý | "Chiếc áo này đi 3.000 km đến tay bạn – rẻ hơn tiền gửi xe." |
| 4 | Giá thịt heo thất thường | "Năm ngoái người nuôi heo bỏ chuồng. Năm nay họ giàu to." |
| 5 | Rau chợ vs siêu thị | "Cùng một bó rau, đi qua 4 người là giá gấp đôi." |
| 6 | Nông dân đổ bỏ dưa hấu | "Ngoài vườn dưa đổ cho bò ăn. Ngoài chợ bạn vẫn mua 20 nghìn một ký." |
| 7 | Gạo VN rẻ hơn gạo Thái | "Gạo VN từng đoạt giải ngon nhất thế giới – vẫn bán rẻ hơn gạo Thái." |
| 8 | Cà phê xuất khẩu, nông dân nghèo | "Ly cà phê 70 nghìn ở Mỹ – người trồng ở VN nhận được bao nhiêu?" |
| 9 | Bánh kẹo nhỏ dần, giá giữ nguyên | "Gói snack của bạn đang teo lại – và bạn không hề để ý." |
| 10 | Nước sân bay giá gấp 3 | "Qua cửa an ninh, chai nước 10 nghìn biến thành 40 nghìn." |
| 11 | Đồ ăn giao tận nhà đắt | "Món ăn bạn đặt qua app, quán phải chia gần một phần ba cho người khác." |
| 12 | Hóa đơn điện mùa hè | "Bật thêm 1 tiếng điều hòa – hóa đơn điện của bạn không tăng 1 bậc mà nhảy 2 bậc." |
| 13 | Trứng gà rẻ hơn 20 năm trước | "Có một món đồ ăn ngày càng rẻ đi – bạn ăn nó mỗi tuần." |
| 14 | Sầu riêng thành "vàng xanh" | "Nông dân miền Tây chặt cây lúa, trồng một thứ trái có mùi kinh khủng – và giàu lên." |
| 15 | Sữa VN đắt hơn Mỹ | "Lương bằng 1/10 người Mỹ, nhưng bạn mua sữa đắt hơn họ." |
| 16 | Giá tăng không bao giờ giảm | "Giá xăng giảm rồi. Bát bún của bạn thì không." |
| 17 | Tết cái gì cũng đắt | "Cùng một cành đào – 27 Tết giá 2 triệu, 30 Tết cho không ai lấy." |
| 18 | Tạp hóa vẫn sống | "Bách Hóa Xanh mở khắp nơi – tiệm tạp hóa đầu hẻm vẫn không chết. Bí mật ở cuốn sổ nợ." |
| 19 | Trái cây nhập rẻ hơn trái cây VN | "Táo bay nửa vòng trái đất – vẫn rẻ hơn ổi Việt Nam." |
| 20 | Xăng giảm, đồ ăn không giảm | "Giá cả đi lên bằng thang máy, nhưng đi xuống bằng thang bộ." |

## 2. Nhà cửa – xe cộ (15)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 21 ⭐ | Nhà HN/SG đắt hơn Tokyo (so với lương) | "Lương 15 triệu, không ăn không tiêu – bạn cần mấy chục năm để mua một căn chung cư." |
| 22 ⭐ | BĐS đóng băng giá không giảm | "Không ai mua, nhưng giá nhà không hề giảm. Đây là lý do." |
| 23 | Thuê hay mua nhà | "Người thuê nhà có thể giàu hơn người mua nhà. Đây là phép tính." |
| 24 | Chung cư 50 năm vẫn có người mua | "Bạn bỏ 3 tỷ cho một căn nhà… có hạn sử dụng." |
| 25 | Đất nền tỉnh sốt rồi chết | "Một bãi cỏ giá tăng gấp 5 trong 6 tháng. Rồi không ai thèm mua." |
| 26 | Ô tô VN đắt gấp đôi Mỹ | "Một chiếc ô tô ở VN, mua được gần 2 chiếc ở Mỹ." |
| 27 | Xe máy cũ giữ giá | "Chạy 3 năm rồi bán – bạn gần như không mất đồng nào." |
| 28 | Mặt bằng phố cổ trăm triệu | "Một mặt tiền rộng 3 mét – tiền thuê mỗi tháng bằng lương cả năm của bạn." |
| 29 | Nhà mặt phố bỏ hoang | "Treo biển cho thuê 2 năm, không hạ giá. Chủ nhà không hề điên." |
| 30 | Vay mua nhà trả gấp đôi | "Vay 2 tỷ mua nhà – 20 năm sau bạn trả cho ngân hàng gần 4 tỷ." |
| 31 | Lướt sóng đất bị kẹt | "Anh Hùng vay 3 tỷ mua đất để bán lại sau 3 tháng. Đã 2 năm trôi qua." |
| 32 | Xe điện rẻ dần | "Có một loại xe càng ngày càng rẻ – và hãng xe xăng đang sợ." |
| 33 | Phí gửi xe tăng mãi | "Ở thành phố, chỗ để xe của bạn còn đắt hơn chỗ ngủ." |
| 34 | Vật liệu xây nhà biến động | "Xây nhà chậm 6 tháng – bạn có thể mất thêm vài trăm triệu tiền thép." |
| 35 | Nhà ống hẹp mà sâu | "Ngôi nhà Việt Nam có hình dạng kỳ lạ nhất thế giới – vì một loại thuế." |

## 3. Lương – việc làm (15)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 36 ⭐ | Lương 10 triệu sống ở đâu dư dả | "Cùng 10 triệu – ở tỉnh này bạn dư, ở tỉnh kia bạn nợ." |
| 37 ⭐ | Đi XKLĐ Nhật, Hàn | "Có những ngôi làng mà nhà nào cũng có một người ở Nhật." |
| 38 | Lương tăng vẫn thấy nghèo | "Lương bạn tăng 10% – nhưng thực ra bạn vừa bị giảm lương." |
| 39 | Shipper thu nhập hơn văn phòng | "Anh shipper chở đồ cho bạn có thể kiếm nhiều hơn sếp của bạn." |
| 40 | Bác sĩ, giáo viên lương thấp | "Học 6 năm, làm bác sĩ – lương khởi điểm bằng chị bán trà sữa." |
| 41 | Công nhân bỏ phố về quê | "Hàng trăm nghìn người rời khu công nghiệp – và không quay lại." |
| 42 | IT lương cao | "Một người gõ phím ở nhà, nhận lương từ công ty bên Mỹ." |
| 43 | BHXH đóng 20 năm nhận bao nhiêu | "Mỗi tháng có một khoản tiền rời khỏi lương bạn – bạn có biết nó đi đâu?" |
| 44 | Lương Singapore gấp 10 VN | "Cùng một công việc, qua bên kia biển, lương gấp 10 lần." |
| 45 | Thuế TNCN lương 20 triệu | "Lương 20 triệu – có một phần bạn chưa bao giờ được cầm." |
| 46 | Thất nghiệp mà vẫn thiếu thợ | "Hàng triệu người tìm việc – nhưng không ai tìm được thợ hàn." |
| 47 | ĐBSCL người bỏ đi nhiều nhất | "Vùng làm ra nhiều gạo nhất nước – người trẻ lại bỏ đi nhiều nhất." |
| 48 | Lương thử việc 85% | "Hai tháng đầu, công ty trả bạn 85%. Đây là lý do họ làm vậy." |
| 49 | Samsung chọn VN | "Rất nhiều chiếc điện thoại Samsung trên thế giới được làm ở Bắc Ninh." |
| 50 | AI lấy việc của bạn | "Có những công việc sẽ biến mất trong 5 năm tới. Việc của bạn có trong đó không?" |

## 4. Tiết kiệm – ngân hàng – đầu tư (15)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 51 ⭐ | Người Việt thích tích vàng | "Bà bạn giấu vàng trong tủ không phải vì lạc hậu. Bà đã đúng." |
| 52 ⭐ | Lạm phát ăn tiền tiết kiệm | "100 triệu bạn cất năm 2015 – giờ chỉ mua được một phần của những gì nó từng mua." |
| 53 | Ngân hàng cho vay tiền người khác | "Tiền bạn vừa gửi ngân hàng, 5 phút sau đã nằm trong túi người khác." |
| 54 | Gửi tiết kiệm vẫn lỗ | "Gửi ngân hàng, nhận lãi đều đặn – mà vẫn lỗ. Chuyện thật." |
| 55 | F0 chứng khoán thua lỗ | "Năm 2021 cả nước mở tài khoản chứng khoán. Năm 2022, phần lớn ôm lỗ." |
| 56 | Người giàu vay nợ, người nghèo sợ nợ | "Người nghèo trốn nợ. Người giàu đi tìm nợ." |
| 57 | Thẻ tín dụng miễn lãi | "Chiếc thẻ 'miễn lãi 45 ngày' – ngày thứ 46 là cái bẫy." |
| 58 | App vay tiền nhanh | "Vay 3 triệu trong 5 phút. 3 tháng sau, cả danh bạ của bạn nhận tin nhắn đòi nợ." |
| 59 | Chơi hụi vỡ | "Cả xóm góp tiền cho một người giữ. Một sáng, người đó biến mất." |
| 60 ✅ | Shark Thủy: cổ phần trên giấy, hứa mua lại (thay "Đa cấp lãi cao sụp") | "Hơn 10.000 người mất gần 8.500 tỷ vì tin một Shark." — đã dựng: `shark-thuy` |
| 61 | Bitcoin như tàu lượn | "Có người mua 2 cái pizza bằng 10.000 Bitcoin. Giờ số đó đáng giá hàng trăm triệu đô." |
| 62 | Ngân hàng phá sản | "Nếu mọi người cùng rút tiền một lúc – không ngân hàng nào trả nổi." |
| 63 | Tỷ giá tăng bạn nghèo đi | "Bạn không cầm đồng đô nào – nhưng đồng đô vẫn móc túi bạn." |
| 64 | Bảo hiểm nhân thọ bị ghét | "Đóng 5 năm, muốn rút ra – bạn nhận lại chưa được một nửa." |
| 65 | Lãi kép | "Hai người cùng tiết kiệm. Người bắt đầu sớm 10 năm giàu gấp đôi." |

## 5. Mua sắm – kinh doanh quanh ta (20)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 66 ⭐ | Shopee, Grab lỗ vẫn sống | "Lỗ nhiều năm liền – nhưng các nhà đầu tư vẫn tiếp tục đổ tiền vào. Họ đang chờ một thứ." |
| 67 ⭐ | Trà sữa mọc rồi biến mất | "Một ly trà sữa 30 nghìn – chủ quán lời được bao nhiêu? Bạn sẽ bất ngờ." |
| 68 | Siêu thị để sữa ở cuối | "Siêu thị cố tình để sữa và trứng ở góc xa nhất. Đây là lý do." |
| 69 | Giá 99.000 | "99 nghìn và 100 nghìn – não bạn thấy chúng khác nhau rất xa." |
| 70 | Mua 1 tặng 1 vẫn lời | "Mua 1 tặng 1 – người thắng chưa bao giờ là bạn." |
| 71 | Flash sale 0 đồng | "Món hàng 0 đồng bạn vừa giành được đã được tính sẵn trong giá món khác." |
| 72 | Quán cà phê 50k khó sống | "Một ly cà phê 50 nghìn – chủ quán chỉ giữ lại một phần nhỏ." |
| 73 | Livestream bán hàng | "Một buổi livestream vài tiếng bán bằng cả cửa hàng bán cả năm." |
| 74 | Freeship không miễn phí | "Mỗi lần bấm freeship, bạn vẫn đang trả tiền ship." |
| 75 | Vé máy bay Tết gấp 3 | "Cùng chuyến bay, cùng chiếc ghế – mua sớm hay muộn chênh nhau gấp 3." |
| 76 | Bắp nước rạp phim | "Rạp phim không sống nhờ bán vé. Họ sống nhờ bịch bắp trong tay bạn." |
| 77 | Starbucks thua cà phê Việt | "Đế chế cà phê lớn nhất thế giới đến VN – và không thắng nổi." |
| 78 | 7-Eleven ở VN | "Ở Thái Lan 7-Eleven có mặt khắp phố. Ở VN, họ không thắng được quán cóc vỉa hè." |
| 79 | Nhượng quyền dễ mở khó lời | "Bỏ 500 triệu mua thương hiệu nổi tiếng – một năm sau dán giấy sang quán." |
| 80 | Hàng hiệu càng đắt càng bán | "Có những món đồ càng tăng giá, người ta càng xếp hàng mua." |
| 81 | Bán online bị siết thuế | "Chị bán quần áo online mỗi tối – sắp nhận một tin nhắn từ cơ quan thuế." |
| 82 | Điện thoại mất giá nhanh | "Bạn vừa mở hộp chiếc điện thoại mới – nó đã mất giá ngay lúc đó." |
| 83 | Quán vắng không đóng cửa | "Quán ăn vắng tanh suốt cả năm mà vẫn mở. Chủ quán đang kiếm tiền bằng cách khác." |
| 84 | Cước "không giới hạn" | "Gói cước 'không giới hạn' – có một giới hạn bạn không đọc thấy." |
| 85 | Thời trang nhanh | "Chiếc áo 99 nghìn – bạn mặc 3 lần rồi bỏ. Thật ra bạn đã trả đắt hơn áo 500 nghìn." |

## 6. Thế giới tác động lên ví bạn (15)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 86 ⭐ | Chiến tranh ở xa, xăng VN tăng | "Một quả tên lửa bắn ở nửa kia trái đất – bình xăng của bạn đắt lên." |
| 87 ⭐ | VN đuổi kịp Thái Lan ✅ | "Năm 1990, người Thái giàu gấp 15 lần người Việt. Giờ chỉ còn 1,6 lần." (đã sửa: hook cũ "xuất phát ngang nhau" là SAI) |
| 88 | Mỹ tăng lãi suất, tiền VN mất giá | "Một người đàn ông ở Mỹ nói một câu – tiền trong ví bạn mất giá." |
| 89 | TQ chậm lại, VN ảnh hưởng | "Trung Quốc hắt hơi – nông dân trồng thanh long ở VN bị cảm." |
| 90 | Thiếu container, đồ đắt | "Một chiếc thùng sắt bị kẹt ở cảng – giá đồ trong nhà bạn tăng." |
| 91 | Nhật tụt dốc 30 năm | "Từng có lúc khu đất quanh hoàng cung Tokyo được đồn là đắt hơn cả bang California. Rồi bong bóng vỡ." |
| 92 | Hàn Quốc từ nghèo thành giàu | "Năm 1960 Hàn Quốc nghèo hơn cả nhiều nước châu Phi. Giờ bạn đang cầm điện thoại của họ." |
| 93 | Singapore giàu không tài nguyên | "Một hòn đảo phải mua cả nước ngọt từ nước khác – giờ giàu nhất châu Á." |
| 94 | Campuchia dùng đô la Mỹ | "Đi chợ ở Phnom Penh, người ta thối tiền cho bạn bằng đô la Mỹ." |
| 95 | Kiều hối xây nhà cả làng | "Một ngôi làng toàn biệt thự – nhưng gần như không có đàn ông trẻ." |
| 96 | Dịch bệnh nước khác, VN thiếu hàng | "Một nhà máy ở nước khác đóng cửa – tiệm sửa xe gần nhà bạn hết phụ tùng." |
| 97 | Chip Đài Loan quyết định giá điện thoại | "Phần lớn chip tiên tiến nhất thế giới được làm trên một hòn đảo." |
| 98 | Hạn hán Ấn Độ, gạo VN tăng | "Ấn Độ ngừng bán gạo – nông dân VN bỗng trúng lớn." |
| 99 | VinFast đấu Tesla | "Một hãng xe VN chưa đầy 10 tuổi rung chuông trên sàn chứng khoán Mỹ." |
| 100 | Dầu thế giới giảm, xăng VN giảm chậm | "Giá dầu thế giới lao dốc – nhưng cây xăng gần nhà bạn vẫn giữ giá." |

---

## Lịch đăng (50 ngày, 2 video/ngày)

- Tuần 1–2: làm hết 20 mục ⭐ trước.
- Sau đó xoay vòng nhóm 1 → 2 → 3 → 4 → 5 → 6 để không bị lặp cảm giác.
- Có tin nóng (giá vàng, tỷ giá, giá điện…) → làm ngay, chen lên trước.
- Sau 7 ngày: xem kiểu hook nào (💸😱🕵️🔄👤🎯) giữ chân tốt nhất → dùng kiểu đó nhiều hơn.
- Số liệu trong mọi hook/kịch bản phải kiểm tra lúc viết, không phóng đại.
