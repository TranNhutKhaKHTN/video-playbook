---
name: xaykenh-video
model: sonnet
description: Làm video series "Xây Kênh Từ Số 0" dọc 1080x1920 (30–40 giây) dạy làm kênh YouTube/Facebook với nhân vật chibi Minh (kính tròn, hoodie cam), giao diện sáng kiểu sticker, chạy Sonnet cho rẻ. Dùng khi người dùng nhờ "làm tập xây kênh", "xây kênh từ số 0", "video dạy làm kênh", "làm tiếp series xây kênh", "làm tập #91". Không dùng cho kinh tế đời thường (econ-video) hay nguyên tắc/tóc (card-video).
---

# Video Xây Kênh Từ Số 0 (nhân vật Minh)

Dự án `/Users/droppii/Documents/startup/motion-video`. Luôn nói tiếng Việt. Lệnh dài bọc `caffeinate -i`.
Kế hoạch 100 chủ đề: `KE-HOACH-100-XAY-KENH.md` (`grep` dòng của tập). Bảng tập đã làm: `upload/series-xay-kenh-tu-so-0/README.md` (`tail`).

**Tiết kiệm token:** sao chép tập gần nhất (`BanSanPhamRieng.tsx` ~170 dòng; `ls -t src/videos/*.tsx | xargs grep -l "lib/minh" | head -3`). Không đọc nguyên file thư viện (props: `grep -n "export const Tên" src/lib/<file>.tsx`), không đọc `Root.tsx`.

## Phong cách (đã chốt)
- Phẳng, tươi, sticker viền đen dày; chữ trắng/vàng viền đen. `className="casual"` + `<CasualStyle/>` (Baloo 2, thiếu ÷ ↑ ✓ ≈ × → viết chữ / vẽ SVG). Nền `Grad` sáng đổi theo cảnh; mỗi phần một cảnh mở bằng `CircleWipe`, tiêu đề `Head`, phụ đề `Captions`, nguồn `Sources` (tự thêm chữ "Nguồn:").
- **Minh** (`lib/minh`: `<Minh expr pose hold headphones frame/>`, `MinhAt` trong `lib/xaykenh`) — không dùng `Person` cho Minh. Đổi biểu cảm theo nội dung.
- **Khung 0 KHÔNG dùng `<Thumbnail>`**: chính cảnh hook (Kicker + BigLine ~190px + vật chính + Minh to ~2.6) là thumbnail. `BigLine` > 8 ký tự ở size ≥ 180 sẽ xuống dòng. BigLine đầu tiên đặt `y ≥ 200` (chữ có dấu trên như Ở, VỀ ở y=150 đè lên Kicker). Xem `out/<slug>-thumb.png` trước khi render mp4.
- Thư viện: `lib/xaykenh` (`MinhAt, VideoCard, FollowChart, PhoneFrame, StepCards, RetentionChart, PostCalendar, WatchBar`), `lib/xaykenh2` (`BigLine, Kicker, Mini, Mark, Knob`), `lib/xaykenh3` (`RowCard, Bar, Coin, NumBox, Box, LinkIcon`, màu `GREEN BLUE AV`), `lib/econ2` (`AskCard, Grad, Tag`), `lib/endings` (`NumberCard TagCard NextCard TipsCard QuizCard`).
- Giọng `196284c3`, `speed 1.2`, `lead 0.1`, `takes 1`. Giọng này hay nuốt cụm ngắn sau ":" → câu liệt kê tách beat ≤ 8 chữ.

## Kịch bản
- 30–40 giây, ~6–10 beat. Hook ≤ 2 giây (6 kiểu, không mở bằng "Vì sao"), có "bạn" hoặc con số.
- Khuôn: hook → Minh gặp vấn đề (mục tiêu → vấp) → vì sao (biểu đồ / so sánh) → 3 bước (`StepCards`) → bẫy hay gặp sai/đúng (`RowCard`) → "Làm ngay hôm nay" → thẻ kết xoay vòng (không lặp kiểu tập trước; xem README series).
- Lấy ví dụ thật từ series "Tiền trong túi bạn". Số liệu kiếm tiền, thuế, chính sách nền tảng (YPP…) **luôn tra lại** bằng WebSearch.
- "Làm tiếp N tập" thì làm luôn; nếu không, trình bày kịch bản và chờ duyệt.

## Quy trình
1. **Chế độ:** hỏi "Có cần kiểm tra lỗi không?" → "Không, làm nhanh" (đặt đầu). Bot / đã nói rõ thì mặc định làm nhanh.
2. **Script** `scripts/<slug>.json` (kiểm tra slug chưa có): `text` số bằng chữ, `sub` số bằng chữ số, `no_break`.
3. **Giọng:** `curl -s 127.0.0.1:3900/health` → `caffeinate -i python3 tools/build.py scripts/<slug>.json > <scratchpad>/build-<slug>.log 2>&1`. Trong lúc chờ viết TSX (mốc `timing(TL)`, `cueOr`).
4. **TSX** `src/videos/<Ten>.tsx`, cứ 2–4 giây một thay đổi; hình chốt của hook bật trước 1,5 giây.
5. **Đăng ký:** `python3 tools/register.py <slug> <Ten>` · `npx tsc --noEmit`.
6. **Render:** `caffeinate -i bash -c 'npx remotion render src/index.ts <slug> out/<slug>.mp4 --log=error && npx remotion still src/index.ts <slug> out/<slug>-thumb.png --frame=0 --log=error'`, `open` (máy không có `ffprobe`: lấy thời lượng từ dòng "Tổng …s" cuối log build).
7. **Series (bắt buộc):** `cd upload/series-xay-kenh-tu-so-0 && ln -f ../../out/<slug>.mp4 NN-<slug>.mp4 && ln -f ../../out/<slug>-thumb.png thumbnails/NN-<slug>.png`. Sao lưu rồi thêm mục `videos.json` theo mục cuối (`slug, file, thumbnail, title, description, hashtags, fb_description, pinned_comment`; title `<Tiêu Đề Viết Hoa> | Xây Kênh Từ Số 0 #ChuDe #XayKenh #YTShorts`, không emoji, ≤100; fb < 400 ký tự, ≤ 3 hashtag). Thêm dòng vào bảng README series. `python3 tools/series_check.py <slug>` → ✓.
8. **Báo cáo ngắn:** đường dẫn, thời lượng, title, series + số tập.
