---
name: econ-video
description: Làm video KINH TẾ ĐỜI THƯỜNG dọc 1080x1920 (40–60 giây) cho series "Tiền trong túi bạn" - giải thích giá cả, lương, thuế, vay, mua sắm bằng sân khấu hoạt hình sáng màu (chợ, quầy hàng, nhân vật sticker). Dùng khi người dùng nhờ "làm tập kinh tế", "tiền trong túi bạn", "giải thích vì sao giá X tăng", "video kinh tế đời thường", "làm tiếp series tiền". Không dùng cho bản đồ lịch sử (motion-video), xây kênh (xaykenh-video), nguyên tắc/tóc (card-video).
---

# Video kinh tế đời thường (series Tiền trong túi bạn)

Dự án `/Users/droppii/Documents/startup/motion-video`. Luôn nói tiếng Việt. Lệnh dài bọc `caffeinate -i`.
Kế hoạch 100 chủ đề: `KE-HOACH-100-TIEN-TRONG-TUI.md`. Bảng tập đã làm + kiểu hook/kết: `upload/series-tien-trong-tui-ban/README.md` (đọc vài dòng cuối bằng `tail`).

**Tiết kiệm token:** sao chép tập gần nhất cùng kiểu (`ls -t src/videos/*.tsx | xargs grep -l CasualStyle | head -3`; mẫu `GiaVang.tsx`, `BatPho.tsx`, `Mua1Tang1.tsx`). Không đọc nguyên file thư viện; tra props bằng `grep -n "export const Tên" src/lib/<file>.tsx`. Không đọc `Root.tsx`.

## Phong cách (đã chốt)
- **Giao diện bình dân**: `<AbsoluteFill className="casual">` + `<CasualStyle/>` (font Baloo 2), nền gradient sáng (`Grad`: vàng `#ffe7a8→#ffc65a`, xanh trời `#7cc8f0→#c4e9f8`, cam), không texture giấy. Baloo thiếu ÷ ↑ ✓ ≈ × → viết bằng chữ.
- Mỗi phần là một cảnh toàn màn hình mở bằng `CircleWipe`; tiêu đề trên cùng `Head`; phụ đề `Captions` (vùng y 1408–1560, không đặt gì quan trọng ở đó); nguồn `Sources` ở cuối.
- Nhân vật `Person` + `LOOKS` (hiện đại: `lan`, `cook`, `youth`, `hung` (nam), `hoa`). Đồ vật: `lib/market` (`Stall`, `MarketBg`, `PriceTag`, `Note`…), `lib/econ` (`Bread`, `PriceBoard`, `Truck`, `Piggy`…), `lib/econ2` (`Tag`, `Txt`, `Arrow`, `House`, `AppIcon`, `BigPhone`, `Coin`, `Grad`, `AskCard`), `lib/money`.
- Kết: xoay vòng 6 kiểu, không lặp kiểu ở 2 tập liền nhau: `AskCard` (A/B, `econ2`), `NumberCard`, `TagCard`, `NextCard`, `TipsCard`, `QuizCard` (`lib/endings`). Xem kiểu tập trước trong README series.
- Giọng `196284c3`, `speed 1.2`, `lead 0.1`, `takes 1`. Thumbnail: `<Thumbnail>` (`lib/thumb`) ở khung 0.

## Kịch bản
- Hook ≤ 2 giây (8–12 từ), mở bằng "bạn" / túi tiền / thiệt hại. KHÔNG mở bằng "Vì sao". 6 kiểu: bạn đang mất tiền / sự thật sốc / bí mật nghề / nghịch lý / câu chuyện / thách thức. Hình chốt (số, nhãn + `shake` + boom) bật trước 1,5 giây.
- Khuôn: hook → nhân vật quen → nhân quả 3–4 bước ("Vì thế / Chính điều này / Nhưng khi đã") → chốt → thẻ kết. Có 1 beat nhắc lại hook ở giữa và 1 câu đặt cược túi tiền người xem.
- **Tra số liệu bằng WebSearch** (giá, thuế, lãi suất thay đổi), sửa nhẹ chỗ phóng đại rồi báo. 150–190 chữ / 60 giây, beat < 20 chữ.
- "Làm tiếp N tập" thì làm luôn; nếu không, trình bày bảng kịch bản (đánh dấu hook / vòng lặp / chốt) và chờ duyệt.

## Quy trình
1. **Chế độ:** hỏi "Có cần kiểm tra lỗi không?" → "Không, làm nhanh" (đặt đầu). Bot / đã nói rõ thì mặc định làm nhanh.
2. **Script** `scripts/<slug>.json` (kiểm tra slug chưa có): `text` số bằng chữ, `sub` số bằng chữ số, `no_break`, `pause` 0.6–0.8 trước con số chốt.
3. **Giọng:** `curl -s 127.0.0.1:3900/health` → `caffeinate -i python3 tools/build.py scripts/<slug>.json > <scratchpad>/build-<slug>.log 2>&1`. Trong lúc chờ viết TSX. Mốc: `const { T, cueOr } = timing(TL)`, không gõ cứng giây.
4. **TSX** `src/videos/<Ten>.tsx`: cứ 2–4 giây một thay đổi thị giác; hook React không gọi trong điều kiện (dùng `pop(t, at)`).
5. **Đăng ký:** `python3 tools/register.py <slug> <Ten>` · `npx tsc --noEmit`.
6. **Render:** `caffeinate -i bash -c 'npx remotion render src/index.ts <slug> out/<slug>.mp4 --log=error && npx remotion still src/index.ts <slug> out/<slug>-thumb.png --frame=0 --log=error'`, `ffprobe`, `open`.
7. **Series (bắt buộc):** `cd upload/series-tien-trong-tui-ban && ln -f ../../out/<slug>.mp4 NN-<slug>.mp4 && ln -f ../../out/<slug>-thumb.png thumbnails/NN-<slug>.png`. Sao lưu rồi thêm mục `videos.json` theo mục cuối (`slug, file, thumbnail, title, description, hashtags, fb_description, pinned_comment`; title `<Tiêu Đề Viết Hoa> | Tiền Trong Túi Bạn #ChuDe #TaiChinh #YTShorts` ≤100; fb < 400 ký tự, ≤ 3 hashtag). Thêm dòng vào bảng README series. `python3 tools/series_check.py <slug>` → ✓.
8. **Báo cáo ngắn:** đường dẫn, thời lượng, title, series + số tập, số liệu đã sửa (kèm nguồn).
