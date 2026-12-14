---
name: tamlinh-video
description: Làm video TÂM LINH 2D dọc 1080x1920 (40–60 giây) giải thích hiện tượng / kiêng kỵ dân gian, tông tối (trời đêm, trăng, sương, bóng đen, ma trắng mờ), series "Tâm Linh Dân Gian". Dùng khi người dùng nhờ "làm tập tâm linh", "video X là điềm gì", "hiện tượng tâm linh", "kiêng kỵ dân gian", "làm tiếp series tâm linh", "làm tập #36 tắc kè". Không dùng cho truyện ma kể chuyện 16:9 (đó là story-video).
---

# Video tâm linh 2D (series Tâm Linh Dân Gian)

Dự án `/Users/droppii/Documents/startup/motion-video`. Luôn nói tiếng Việt. Lệnh dài bọc `caffeinate -i`.
Kế hoạch 40 tập + bảng tiến độ: `KE-HOACH-TAM-LINH-HIEN-TUONG.md` (chỉ `grep` dòng của tập). Đăng vào `upload/series-tam-linh/`.

**Tiết kiệm token:** sao chép tập gần nhất (`ChimLaVaoNha.tsx`, `MeoNhinKhoangKhong.tsx`, `MaXoLaGi.tsx` ~150–170 dòng) rồi thay nội dung. KHÔNG đọc `src/lib/tamlinh.tsx` (đã liệt kê dưới), `Root.tsx` hay SKILL.md của motion-video. Output lệnh gọn.

## Phong cách (đã chốt, không hỏi lại)
- Trời đêm xanh đen, trăng tròn, sương, viền tối; làng / rừng bóng đen; cửa sổ vàng ấm. Người là **bóng đen SVG** (`Person`), không dùng nhân vật sticker. Ma trắng mờ (`Ghost`), ma trơi (`Wisp`), nhang (`Incense`), bàn tay trắng (`PaleHand`).
- Tiêu đề Anton: dòng kem + cụm chữ **đỏ #e0141e** to hơn (`Title`). Rung màn hình ở cú hù (`shake` trong `lib/scene`).
- Giọng **`21c5900a`**, `speed 1.1`, `gap 0.3`, `lead 0.1`, `takes 1`. Nhạc: `TamLinhAudio` cần `public/<slug>/music.mp3` → `cp public/deja-vu-la-gi/music.mp3 public/<slug>/`.
- `src/lib/tamlinh.tsx`: `TC` (màu), `win(t,a,b)` (hiện trong khoảng), `NightSky`, `Village`, `Forest`, `Fog`, `Person`, `Ghost`, `Wisp`, `IconBadge`, `Title`, `Tag`, `DarkCaptions`, `DarkSources`, `TamLinhAudio`, `Incense`, `PaleHand`. Mốc thời gian dùng `cueOr("chữ", "beat", off)` của `timing(TL)`.

## Nội dung
1. Hook ≤ 2 giây mở bằng "Bạn…" (hiện tượng ai cũng từng gặp), không mở bằng "Vì sao", câu 2 mở vòng ("Nhưng lành hay dữ, phải nhìn…").
2. Dân gian gọi là gì → giải thích 2–3 lớp, càng về sau càng rợn → "Ông bà dặn" 2 việc nên làm (lời dặn an toàn kiểu dân gian giữ được).
3. Kết bằng **"Dù tin hay không, …"** rồi HẾT. **Không** thẻ hỏi / tương tác cuối. **Không** chèn "khoa học nói gì".
4. ~12 beat, 40–60 giây. 1–2 lượt WebSearch để mô tả đúng tín ngưỡng. Không gắn điềm xấu với dân tộc / vùng cụ thể.
5. "Làm tiếp N tập" thì viết rồi làm; nếu không, trình bày kịch bản và chờ duyệt.

## Quy trình
1. **Chế độ:** hỏi "Có cần kiểm tra lỗi không?" → "Không, làm nhanh" (đặt đầu). Bot / đã nói rõ thì mặc định làm nhanh.
2. **Script** `scripts/<slug>.json` (kiểm tra slug chưa có; mẫu `scripts/chim-la-vao-nha.json`): `text` số viết bằng chữ, `sub` sạch, `no_break` các cụm "ông bà", "tin hay không"…
3. **Giọng:** `curl -s 127.0.0.1:3900/health` → `caffeinate -i python3 tools/build.py scripts/<slug>.json > <scratchpad>/build-<slug>.log 2>&1`. Trong lúc chờ viết TSX.
4. **TSX** `src/videos/<Ten>.tsx`: khung 0 là thumbnail (`THUMB_UNTIL`, `Title force` + cảnh đầu đầy đủ). Mỗi beat một cảnh/hình, cứ 2–4 giây có thay đổi.
5. **Đăng ký:** `cp public/deja-vu-la-gi/music.mp3 public/<slug>/` · `python3 tools/register.py <slug> <Ten>` · `npx tsc --noEmit`.
6. **Render:** `caffeinate -i bash -c 'npx remotion render src/index.ts <slug> out/<slug>.mp4 --log=error'`, kiểm tra `ffprobe`, `open`.
7. **Series (bắt buộc):** `cd upload/series-tam-linh && ln -f ../../out/<slug>.mp4 NN-<slug>.mp4` (NN = số tập trong kế hoạch). Sao lưu rồi thêm mục `videos.json` theo đúng mục cuối: `slug` = `NN-<slug>`, `title` = `<Tiêu Đề Viết Hoa> | Tâm Linh Dân Gian #ChuDe #TamLinh #YTShorts` (≤100), `description` (hook không lộ hết + `📚 Series "Chuyện tâm linh dân gian"` + hashtag), `hashtags`, `fb_description` (<400 ký tự, ≤3 hashtag, câu 💬 "Bạn đã từng gặp chuyện này chưa?…"). `python3 tools/series_check.py <slug>` → ✓. Cập nhật bảng tiến độ trong kế hoạch.
8. **Báo cáo ngắn:** đường dẫn, thời lượng, title, series + số tập.
