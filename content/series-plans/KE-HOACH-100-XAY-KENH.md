# Series "XÂY KÊNH TỪ SỐ 0" – 100 video

**Một chủ đề duy nhất:** cách xây kênh video ngắn (Facebook Reels, YouTube Shorts, TikTok) hiệu quả, cho người mới bắt đầu.

**Người xem:** người đang muốn làm kênh hoặc đã làm nhưng không lên. Họ không có máy xịn, không có ekip, nhiều người không muốn lộ mặt.

⚠️ Đăng ở **page/kênh riêng**, không trộn với "Tiền trong túi bạn" (mỗi kênh một ngách).

## Khuôn video (giống nhau cho cả 100 video)

1. **Hook (0–3s):** KHÔNG mở bằng "Vì sao". Dùng 1 trong 6 kiểu hook bên dưới.
2. **Nhân vật xuyên suốt: Minh**, một người mới làm kênh. Minh mắc lỗi, kênh đứng yên, rồi sửa lỗi và kênh đi lên. Người xem theo dõi Minh qua 100 tập, giống như theo dõi chính kênh của mình.
3. **Trước / sau:** cùng một video của Minh, làm sai thì ra kết quả này, làm đúng thì ra kết quả kia (bằng hình, không dùng thuật ngữ).
4. **Nguyên lý 3 bước:** vì sao cách đúng hiệu quả hơn (chuỗi nhân–quả).
5. **"Làm ngay hôm nay":** một việc cụ thể người xem làm được trong 10 phút.
6. **Thẻ kết** (xoay vòng 6 kiểu, không dùng một kiểu cho 2 video liền nhau).

## Nhân vật Minh (`src/lib/minh.tsx`)

Bảng thiết kế: `out/minh-cast.png` (composition `minh-cast`).

- **Ngoại hình nhận diện:** đầu to kiểu chibi, kính tròn, tóc bờm xờm có một sợi "ăng-ten" dựng đứng, áo hoodie cam có logo ▶ trên ngực, quần jean, giày trắng.
- **Tính cách:** chăm nhưng hay làm sai lúc đầu, tò mò, không bỏ cuộc. Minh mắc đúng những lỗi người xem đang mắc.
- **9 biểu cảm:** `smile` · `happy` · `proud` · `wink` · `neutral` · `think` · `worried` · `sad` · `shock`.
- **8 tư thế:** `stand` · `wave` (vẫy) · `point` (chỉ vào chữ hoặc biểu đồ) · `cheer` (ăn mừng) · `think` (chống cằm) · `facepalm` (úp mặt) · `shrug` (nhún vai) · `phone` (giơ điện thoại quay).
- **Lên level theo hành trình:** tập đầu Minh tay không. Các tập sau thêm `headphones` (tai nghe đeo cổ) và `hold="mic"`, để người xem thấy Minh tiến bộ.
- **Truyền `frame`:** Minh tự chớp mắt, tóc ăng-ten rung, tay vẫy khi `pose="wave"`.
- **Gợi ý dùng:** hook mở bằng Minh `shock`/`facepalm` (làm sai) → cuối video Minh `proud`/`cheer` (làm đúng). `MinhTag` là bảng tên, dùng khi giới thiệu Minh ở tập 1.

```tsx
import { Minh } from "../lib/minh";
<Sticker x={540} y={1400} scale={2.4}><Minh expr="shock" pose="facepalm" frame={frame} /></Sticker>
```

## 6 kiểu hook

| Kiểu | Công thức | Ví dụ |
|---|---|---|
| 💸 **Bạn đang mất** | "Mỗi lần bạn ___, bạn đang mất ___." | "Câu 'Xin chào các bạn' đang làm mất người xem của bạn." |
| 😱 **Sự thật gây sốc** | Một con số hoặc sự thật ngược trực giác. | "Kênh 5 nghìn người theo dõi có thể kiếm nhiều hơn kênh triệu view." |
| 🕵️ **Bí mật nghề** | "Kênh lớn không nói với bạn điều này." | "Kênh đăng mỗi ngày luôn có sẵn 10 video chưa đăng." |
| 🔄 **Nghịch lý** | Hai điều tưởng mâu thuẫn. | "Video càng ngắn, bạn càng phải viết lâu hơn." |
| 👤 **Câu chuyện** | Một người, một khoảnh khắc. | "Minh đăng đều 6 tháng. Kênh vẫn 200 người theo dõi." |
| 🎯 **Thách thức** | Đố hoặc thử thách người xem. | "Mở video gần nhất của bạn. Giây thứ 3 đang nói gì?" |

## 6 kiểu kết (dùng lại component ở `src/lib/endings.tsx`)

| Kiểu | Component | Ví dụ cho series này |
|---|---|---|
| 🅰️ **Chọn A/B** | `AskCard` | "Bạn làm kênh lộ mặt hay không lộ mặt?" |
| 🔢 **Bình luận con số** | `NumberCard` | "Kênh bạn đang có bao nhiêu người theo dõi?" |
| 📤 **Gửi cho bạn bè** | `TagCard` | "Gửi cho người bạn đang ấp ủ làm kênh" |
| ⏭️ **Nhá tập sau** | `NextCard` | "Tập sau: 3 con số quyết định video tiếp theo" |
| ✅ **Lưu checklist** | `TipsCard` | "3 việc kiểm tra trước khi bấm đăng" |
| ❓ **Đố vui** | `QuizCard` | "Đố bạn: người xem quyết định lướt đi sau mấy giây? A/B/C" |

**Luật hook:** đọc trong 3 giây (khoảng 15 chữ trở xuống) · có chữ "bạn" hoặc một con số · hình ở frame đầu phải khớp với câu hook.
**Luật số liệu:** điều kiện kiếm tiền, chính sách nền tảng và thuế **thay đổi thường xuyên**, nên phải kiểm tra lại lúc viết kịch bản. Không bịa con số "tăng gấp X lần". Nếu chưa có nguồn thì nói "có thể", "nhiều kênh".
**Lợi thế riêng:** mỗi bài học có thể lấy ví dụ thật từ series "Tiền trong túi bạn" (hook, frame đầu, số liệu giữ chân). Người xem tin hơn khi bạn chứng minh bằng kênh thật của mình.

⭐ = làm trước (20 video).

---

## 1. Tư duy & chọn ngách (15)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 1 ⭐ | Chọn ngách hẹp | "Kênh nói về mọi thứ là kênh không ai cần theo dõi." |
| 2 ⭐ | Nói với một người | "Video của bạn đang nói với tất cả – nên không ai nghe." |
| 3 | Ngách đông vs ngách có tiền | "Ngách triệu người xem có thể kiếm ít hơn ngách mười nghìn." |
| 4 | Đam mê vs nhu cầu | "Làm thứ bạn thích chưa đủ. Phải có người cần nó." |
| 5 | Kênh không lộ mặt | "Không lộ mặt, bạn vẫn xây được kênh lớn." |
| 6 | Học từ kênh khác thông minh | "Kênh lớn nào cũng từng bắt chước. Khác ở chỗ họ bắt chước gì." |
| 7 | Định vị kênh trong 1 câu | "Bạn không nói được kênh mình là gì trong 5 giây? Người xem cũng vậy." |
| 8 | Tên kênh, avatar, trang kênh | "Người lạ quyết định theo dõi bạn chỉ sau vài giây nhìn trang kênh." |
| 9 | Làm series thay vì video lẻ | "Một video hay được xem một lần. Một series được chờ đợi." |
| 10 | Đối thủ là người thầy | "Mở 10 video top của đối thủ – bạn có ngay kế hoạch một tháng." |
| 11 | Chấp nhận video đầu dở | "Video thứ 1 của bạn sẽ dở. Video thứ 100 thì khác." |
| 12 | Kiên trì sai cách | "Minh đăng đều một năm. Kênh vẫn đứng yên – vì một lỗi lặp lại." |
| 13 | Xác định mục tiêu kênh | "Bạn muốn view, follow hay tiền? Mỗi thứ cần một kiểu video khác." |
| 14 | Trend vs nội dung sống lâu | "Video bắt trend sống 3 ngày. Loại video này sống 3 năm." |
| 15 | Con người hơn logo | "Người ta theo dõi một con người, không theo dõi một logo." |

## 2. Hook & giữ chân (20)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 16 ⭐ | 3 giây đầu quyết định | "Bạn chỉ có 3 giây. Hầu hết người xem lướt đi trước đó." |
| 17 ⭐ | Bỏ câu chào hỏi | "Câu 'Xin chào các bạn' đang làm mất người xem của bạn." |
| 18 ⭐ | 6 kiểu câu mở đầu | "Có 6 kiểu câu mở đầu giữ người xem. Bạn đang dùng mấy kiểu?" |
| 19 | Frame đầu tiên | "Người xem thấy hình trước khi nghe lời. Frame đầu của bạn nói gì?" |
| 20 | Nói về "bạn", không về "tôi" | "Một câu có chữ 'bạn' giữ chân hơn một câu về chính bạn." |
| 21 | Giấu câu trả lời | "Đừng trả lời ngay. Giấu đáp án đến giây 30." |
| 22 | Nhịp cắt cảnh | "Một cảnh đứng yên quá lâu là một cái cớ để lướt đi." |
| 23 ⭐ | Đọc biểu đồ giữ chân | "Có một biểu đồ chỉ đúng giây người xem bỏ bạn đi." |
| 24 | Hook hứa gì, video trả nấy | "Hook hứa một đằng, video nói một nẻo – bạn mất luôn người theo dõi." |
| 25 | Clickbait vs hook tốt | "Clickbait lấy được 1 lượt xem. Hook tốt lấy được 1 người theo dõi." |
| 26 | Thay đổi liên tục | "Cứ vài giây, hãy cho người xem một lý do để không lướt." |
| 27 | Cắt giây thừa | "Cắt 10 giây thừa – nhiều người xem hết video của bạn hơn." |
| 28 | Kết nối vào đầu (loop) | "Câu cuối nối vào câu đầu – người xem vô tình xem lại lần hai." |
| 29 | Phụ đề | "Rất nhiều người lướt video khi tắt tiếng. Không phụ đề, bạn mất họ." |
| 30 | Con số cụ thể | "'Nhiều tiền' không ai nhớ. '3 triệu một tháng' thì có." |
| 31 | Mở bằng con người | "Bắt đầu bằng một con người, đừng bắt đầu bằng định nghĩa." |
| 32 | Bỏ câu hỏi "Vì sao" | "Mở video bằng 'Vì sao…' nghe như bài giảng. Thử cách này." |
| 33 | Nghịch lý là cái móc | "Hai điều tưởng ngược nhau là cái móc mạnh nhất cho não bạn." |
| 34 | Thử nhiều hook | "Cùng một video, đổi câu đầu – lượt xem có thể chênh rất xa." |
| 35 | Kết đúng lúc | "Người xem thấy 'đủ rồi' sớm hơn bạn nghĩ. Hãy kết trước lúc đó." |

## 3. Kịch bản & kể chuyện (15)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 36 ⭐ | Khuôn kịch bản 5 bước | "Video giải thích hay nào cũng đi theo 5 bước này." |
| 37 ⭐ | Nối nhân–quả, đừng liệt kê | "Đừng liệt kê. A dẫn đến B dẫn đến C – người xem không rời mắt." |
| 38 | Viết như nói | "Đọc to kịch bản lên. Chỗ nào bạn vấp, người xem lướt." |
| 39 | Bỏ thuật ngữ | "Mỗi từ chuyên môn trong video có thể làm bạn mất một người xem." |
| 40 | Ví dụ cụ thể | "'Giá tăng' không ai cảm thấy. 'Bát phở 50 nghìn' thì ai cũng thấy." |
| 41 | Một video, một ý | "Nhồi 5 ý vào 60 giây, người xem nhớ được 0 ý." |
| 42 | Nhân vật quen thuộc | "Anh shipper, chị bán hàng – người xem thấy chính mình trong đó." |
| 43 | Câu chốt cuối video | "Người xem nhớ câu cuối nhiều nhất. Bạn đang bỏ phí nó." |
| 44 | Kiểm tra số liệu | "Một con số sai – cả phần bình luận chỉ nói về nó." |
| 45 | Chọn giọng đọc | "Cùng kịch bản, khác giọng đọc – thời gian xem khác hẳn." |
| 46 | Độ dài kịch bản | "Video 60 giây chỉ chứa khoảng 150–200 chữ. Bạn đang viết bao nhiêu?" |
| 47 | Bình luận là kho ý tưởng | "Phần bình luận của bạn là kho ý tưởng chưa ai mở." |
| 48 | Kể bằng hình | "Tắt tiếng mà vẫn hiểu – video của bạn đã đúng." |
| 49 | Câu hỏi kéo bình luận | "Một câu hỏi A/B kéo bình luận hơn mười lời xin like." |
| 50 | Viết kịch bản bằng AI | "AI viết kịch bản trong 10 giây. Nhưng bạn phải sửa chỗ này." |

## 4. Hình ảnh, âm thanh, dựng (10)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 51 ⭐ | Không cần máy xịn | "Chiếc điện thoại trong túi bạn đủ để làm kênh." |
| 52 | Âm thanh hơn hình ảnh | "Người xem tha thứ hình xấu. Họ không tha thứ tiếng rè." |
| 53 | Ảnh bìa / frame 0 | "Ảnh bìa là quảng cáo miễn phí duy nhất của video bạn." |
| 54 | Chữ trên màn hình | "Chữ quá nhỏ, quá nhiều – điện thoại người xem không đọc kịp." |
| 55 | Nhận diện kênh | "Lướt qua 1 giây, người xem phải nhận ra: 'À, kênh này.'" |
| 56 | Hiệu ứng âm thanh | "Một tiếng 'ting' đúng lúc giữ mắt người xem hơn cả câu chữ." |
| 57 | Nhạc bản quyền | "Một bài nhạc nền sai có thể khiến video của bạn bị tắt tiếng." |
| 58 | Làm khuôn dùng lại | "Kênh đăng mỗi ngày không làm lại từ đầu. Họ có khuôn." |
| 59 | Vùng an toàn khung dọc | "Chữ của bạn đang bị nút like che mất – bạn có để ý không?" |
| 60 | Video hoạt hình không quay | "Không quay phim, không lộ mặt – vẫn làm được video giữ chân." |

## 5. Thuật toán & phân phối (15)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 61 ⭐ | Thuật toán làm theo người xem | "Thuật toán không ghét bạn. Nó chỉ làm theo người xem." |
| 62 ⭐ | Tỉ lệ xem hết | "Lượt xem không quan trọng bằng con số này." |
| 63 | Chia sẻ quý hơn like | "Một lượt chia sẻ đáng giá hơn rất nhiều lượt like." |
| 64 | Bình luận ghim | "Bình luận ghim đầu tiên có thể giúp video bạn sống lâu hơn." |
| 65 | Giờ đăng | "Đăng lúc người xem của bạn đang ngủ – video bắt đầu từ con số 0." |
| 66 | Hashtag | "Gắn 30 hashtag không giúp gì. Vài cái đúng thì có." |
| 67 | Đăng nhiều nền tảng | "Một video, ba nền tảng – nhưng đừng đăng y hệt nhau." |
| 68 | Video flop | "Video flop chưa chắc do bị bóp. Kiểm tra 3 điều này trước." |
| 69 | Viral rồi chìm | "Một video triệu view, các video sau chỉ vài trăm. Chuyện gì xảy ra?" |
| 70 | Đừng vội xóa video | "Đừng vội xóa video ít view. Nó có thể nổ sau vài tuần." |
| 71 | Reels vs Shorts vs TikTok | "Cùng một video, ba nền tảng đối xử rất khác nhau." |
| 72 | Mua follow | "Mua 10 nghìn follow là cách nhanh nhất để giết kênh của bạn." |
| 73 | Vi phạm cộng đồng | "Một video vi phạm có thể khóa cả kênh bạn xây hai năm." |
| 74 | Reup video người khác | "Reup video người khác – lên nhanh, chết cũng nhanh." |
| 75 | Tiêu đề để được tìm thấy | "Người ta tìm trên YouTube như tìm trên Google. Video bạn có hiện ra?" |

## 6. Đăng bài, lịch, số liệu (10)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 76 ⭐ | Đăng đều hơn đăng nhiều | "Đăng 7 video một ngày rồi nghỉ cả tháng – người xem quên bạn." |
| 77 ⭐ | Kho video dự trữ | "Kênh đăng đều có một bí mật: luôn sẵn 10 video chưa đăng." |
| 78 ⭐ | Đăng trước, hoàn hảo sau | "33 video nằm trong máy bạn – kiếm được đúng 0 lượt xem." |
| 79 ⭐ | 3 con số cần nhìn | "Chỉ cần 3 con số để biết video tiếp theo nên làm gì." |
| 80 | Mỗi lần đổi một thứ | "Đổi một thứ mỗi lần – bạn mới biết thứ nào hiệu quả." |
| 81 | Bảng quản lý kênh | "Không ghi lại, bạn sẽ lặp đúng lỗi của tuần trước." |
| 82 | Làm theo lô | "Làm 7 video trong 1 ngày nhanh hơn làm mỗi ngày 1 video." |
| 83 | Trả lời bình luận sớm | "Trả lời bình luận trong giờ đầu – video của bạn có thêm một cú đẩy." |
| 84 | Bắt tin nóng | "Tin nóng sáng nay có thể là video nhiều view tối nay – nếu bạn đủ nhanh." |
| 85 | Làm lại video cũ | "Video cũ ít view – thay hook mới, nó có thể nổ." |

## 7. Kiếm tiền & phát triển (10)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 86 ⭐ | Điều kiện bật kiếm tiền | "Bao nhiêu người theo dõi thì kênh bắt đầu ra tiền? Con số thật." |
| 87 | Tiền quảng cáo ít hơn bạn nghĩ | "Một triệu lượt xem video ngắn – tiền về có thể ít hơn bạn tưởng." |
| 88 | Tiếp thị liên kết | "Kênh 5 nghìn người theo dõi vẫn kiếm được tiền nhờ một đường link." |
| 89 | Nhãn hàng tìm kênh đúng | "Nhãn hàng không chỉ tìm kênh lớn. Họ tìm kênh đúng người xem." |
| 90 | Bán sản phẩm riêng | "Kênh nhỏ bán sản phẩm riêng – có khi lời hơn kênh triệu view." |
| 91 | 1.000 người hâm mộ thật | "Bạn không cần triệu người theo dõi. 1.000 người thật lòng là đủ bắt đầu." |
| 92 | Xây cộng đồng | "Người theo dõi có thể lướt qua. Thành viên nhóm thì ở lại." |
| 93 | Nhiều nguồn thu | "Kênh sống bằng một nguồn tiền – nền tảng đổi luật là về 0." |
| 94 | Hợp tác kênh khác | "Kênh nhỏ lớn nhanh nhất khi đứng cạnh một kênh lớn hơn." |
| 95 | Thuế thu nhập từ kênh | "Tiền Facebook, YouTube về tài khoản – bạn có phải đóng thuế?" |

## 8. Tâm lý người làm kênh (5)

| # | Chủ đề | Hook 3 giây |
|---|---|---|
| 96 | Đừng so sánh | "Kênh người ta 6 tháng lên 100 nghìn. Họ không kể cho bạn phần này." |
| 97 | Bình luận chê | "Một bình luận chê làm bạn buồn cả ngày. Hãy đọc nó theo cách khác." |
| 98 | Kiệt sức | "Nhiều kênh không chết vì ít view. Chúng chết vì chủ kênh kiệt sức." |
| 99 | Giai đoạn đi ngang | "Đi ngang 3 tháng chưa phải thất bại. Kênh nào cũng qua đoạn này." |
| 100 | Bản đồ 0 → 10 nghìn | "Từ 0 đến 10 nghìn người theo dõi: đây là bản đồ từng chặng." |

---

## Cần kiểm tra số liệu khi viết kịch bản

- **#86, #87:** điều kiện kiếm tiền của YouTube, Facebook, TikTok tại VN và mức thu nhập thực tế (thay đổi theo thời gian, phải lấy nguồn chính thức mới nhất).
- **#95:** quy định thuế thu nhập cá nhân với người làm nội dung tại VN năm 2026–2027.
- **#29, #57, #59, #71:** hành vi tắt tiếng, chính sách nhạc bản quyền, vùng che giao diện của từng nền tảng. Kiểm tra lại, đừng nói theo trí nhớ.
- **#16, #34, #63:** đừng nêu tỉ lệ % cụ thể nếu không có nguồn. Dùng số liệu thật từ kênh "Tiền trong túi bạn" thì thuyết phục hơn.

## Lịch đăng

- **1 video/ngày, cố định một khung giờ.** Luôn giữ kho ít nhất 7 video.
- 4 tuần đầu: làm 20 mục ⭐ theo thứ tự hành trình của Minh (chọn ngách → hook → kịch bản → đăng → đọc số liệu).
- Sau đó xoay vòng nhóm 1 → 8 để không bị lặp cảm giác.
- 2 tuần đầu: dùng đủ 6 kiểu hook, mỗi kiểu ít nhất 2 lần, để có dữ liệu so sánh. Sau 14 ngày, tăng kiểu hook giữ chân tốt nhất.
- Nền tảng đổi luật (kiếm tiền, thuật toán) → làm ngay, chen lên trước.
