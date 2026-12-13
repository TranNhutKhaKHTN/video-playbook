---
name: motion-video
description: Làm video Shorts/Reels/TikTok dọc 1080x1920 kiểu motion graphics 2D bằng Remotion, có giọng đọc tiếng Việt, phụ đề đồng bộ, hiệu ứng âm thanh, thumbnail ở khung đầu. 3 dạng — (1) bản đồ giải thích lịch sử, (2) 2D nhân vật (xây kênh) và tâm linh tông tối, (3) thẻ canvas giải thích nguyên tắc/kiến thức (tóc, tài chính…). Dùng khi người dùng nhờ "làm video", gửi chủ đề hoặc kịch bản.
---

# MOTION VIDEO KIT — hướng dẫn cho AI agent (Claude Code / Codex / agent khác)

Bạn là agent đang chạy trên máy người dùng. File này chứa **toàn bộ** những gì cần để dựng video dọc
giống bộ video gốc: hướng dẫn (phần 1, PHẢI đọc hết) và mã nguồn (phần 2, KHÔNG cần đọc, chỉ tách ra file).

Luôn trả lời người dùng bằng tiếng Việt. Lệnh dài (đọc giọng, render) chạy nền hoặc chờ đủ lâu, đừng ngắt giữa chừng.

---

# PHẦN 1 — HƯỚNG DẪN

## 0. Lần đầu: dựng dự án từ file này

Chỉ làm một lần. Thứ tự: tách file → cài VoiceStudio (0.1) → cài phần còn lại (0.2) → chạy thử (0.3). Nếu thư mục `motion-video/` đã có `src/lib/kit.tsx` thì bỏ qua sang mục 2.

**Yêu cầu máy:** Node.js 18+, Python 3.10+, kết nối mạng. ffmpeg không bắt buộc (có fallback qua pip).
Chạy được trên macOS, Windows, Linux.

```bash
mkdir motion-video && cd motion-video
# Tách mọi file ở PHẦN 2 ra đĩa (đổi đường dẫn tới file .md này cho đúng):
python3 - <<'EOF'
import re, os, sys
md = open(sys.argv[1] if len(sys.argv) > 1 else "../MOTION-VIDEO-KIT.md", encoding="utf-8").read()
n = 0
for m in re.finditer(r"<!-- FILE: ([^\n<>]+?) -->\n(`{4,})[^\n]*\n(.*?)\n\2\n", md, re.S):
    path, body = m.group(1).strip(), m.group(3)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8", newline="\n").write(body + "\n")
    n += 1
print("Đã tách", n, "file")
EOF
```
(Windows không có heredoc: lưu đoạn Python trên thành `extract.py` rồi chạy `python extract.py duong\dan\MOTION-VIDEO-KIT.md`.)

### 0.1 Cài VoiceStudio (giọng đọc — BẮT BUỘC để ra giọng giống bản gốc)

Bộ video gốc dùng **VoiceStudio** làm giọng đọc: mã nguồn mở, chạy ngay trên máy, giọng tiếng Việt tự nhiên, clone được giọng.
**GitHub: https://github.com/debpalash/VoiceStudio** (giấy phép AGPL-3.0).

Chọn MỘT trong ba cách:
1. **App (dễ nhất):** tải bản cho máy ở https://github.com/debpalash/VoiceStudio/releases/latest, cài và mở app.
2. **Clone repo** (giống máy gốc, Mac chip M chạy bằng GPU):
   ```bash
   git clone https://github.com/debpalash/VoiceStudio
   cd VoiceStudio            # cài theo README của repo (cần uv)
   uv run --no-sync uvicorn main:app --app-dir backend --host 127.0.0.1 --port 3900
   ```
3. **Docker** (Windows/Linux, chạy CPU):
   ```bash
   export OMNIVOICE_API_KEY="$(openssl rand -hex 32)"
   docker run -d --name omnivoice -p 127.0.0.1:3900:3900 -e OMNIVOICE_API_KEY \
     -e OMNIVOICE_DATA_DIR=/app/omnivoice_data -v omnivoice-data:/app/omnivoice_data \
     ghcr.io/debpalash/voicestudio:stable
   printf 'API key: %s\n' "$OMNIVOICE_API_KEY"
   ```

Sau đó:
- Kiểm tra server chạy: `curl -s 127.0.0.1:3900/health` phải trả `{"status":"ok",…}`.
- Mở http://localhost:3900, tạo hoặc clone một **giọng tiếng Việt** (nam, trầm, kiểu thuyết minh cho video kiến thức;
  giọng trầm hơn cho tâm linh). Lấy **id giọng** (chuỗi 8 ký tự) điền vào `TTS_VOICE` trong `.env`.
  Clone giọng: file mẫu 10–20 giây, đọc tốc độ thường, câu trung tính. Chỉ clone giọng của mình hoặc người đã đồng ý.
- Các id `196284c3`, `21c5900a` trong script mẫu là giọng riêng trên máy người làm bộ kit, **máy bạn không có**;
  `TTS_VOICE` trong `.env` sẽ ghi đè chúng. Muốn 2 giọng (kiến thức / tâm linh) thì sửa `"voice"` trong từng script
  và để trống `TTS_VOICE`.
- VoiceStudio chỉ có 1 GPU: đọc giọng các video **nối tiếp nhau**, không chạy song song.

### 0.2 Cài phần còn lại
```bash
npm install                                   # Remotion 4 + React (khoảng 300 MB, có tải Chrome headless)
python3 -m pip install faster-whisper imageio-ffmpeg edge-tts
python3 tools/setup_assets.py                 # font, hiệu ứng âm thanh, nhạc nền tâm linh tạm, texture
python3 tools/setup_assets.py --maps          # CHỈ cần nếu làm video bản đồ (tải ~35 MB Natural Earth)
cp .env.example .env                          # rồi điền TTS_VOICE (và TTS_API_KEY nếu dùng Docker)
npx tsc --noEmit
```
- `tsc` sẽ báo "Cannot find module …timeline.json / eurasia.json" ở các video mẫu: bình thường, vì chưa đọc giọng cho chúng.
  Mọi lỗi KHÁC phải sửa.
- Trên Mac chip M nên cài thêm `pip install mlx-whisper` (nhanh và chuẩn hơn, build.py tự nhận).
- `faster-whisper` lần đầu tự tải model `small` (~500 MB). Máy yếu thì đặt `WHISPER_MODEL=base`.
  Không cài được Whisper thì đặt `WHISPER=off`: phụ đề chia theo độ dài chữ, lệch nhẹ nhưng vẫn dùng được.

### 0.3 Chạy thử một video mẫu (khoảng 3–5 phút)
```bash
python3 tools/build.py scripts/quy-tac-50-30-20.json
```
Thêm vào `src/Root.tsx` (xem mục 2, bước 5) composition `quy-tac-50-30-20` với component `QuyTac503020`, rồi:
```bash
npx remotion render src/index.ts quy-tac-50-30-20 out/quy-tac-50-30-20.mp4
```
Mở file mp4, kiểm tra có tiếng, có phụ đề chạy theo lời, có hình chuyển động. Xong thì báo người dùng là bộ kit đã chạy.

## 1. Giọng đọc (TTS) — cấu hình `.env`

| Lựa chọn | Cấu hình | Ghi chú |
|---|---|---|
| **VoiceStudio** (mặc định, giống bản gốc) | `TTS_BACKEND=voicestudio`, `TTS_URL=http://127.0.0.1:3900`, `TTS_VOICE=<id giọng>`, `TTS_API_KEY=<key nếu có>` | Cài ở mục 0.1. Hỗ trợ `"takes"`: đọc nhiều bản, Whisper chọn bản khớp kịch bản nhất (chống nuốt chữ). `"takes": 1` = nhanh, `4` = kỹ. |
| Edge TTS (dự phòng) | `TTS_BACKEND=edge`, `TTS_VOICE=vi-VN-NamMinhNeural` (nữ: `vi-VN-HoaiMyNeural`) | Miễn phí, không cần cài app, nhưng giọng máy hơn và đôi khi bị dịch vụ chặn kết nối. Chỉ dùng khi chưa cài được VoiceStudio. |
| OpenAI TTS | `TTS_BACKEND=openai`, `TTS_API_KEY=sk-…`, `TTS_VOICE=onyx` | Trả phí, tiếng Việt kém tự nhiên hơn. |

**Tốc độ đọc:** đặt trong script (`"speed": 1.2` cho video kiến thức, `1.1` cho tâm linh). VoiceStudio nhận thẳng `speed`; Edge TTS đổi thành `rate=+20%`.

## 2. Quy trình làm một video (8 bước)

### Bước 1 — Kịch bản
Người dùng có thể gửi chủ đề, ý tưởng hoặc kịch bản dạng bảng (Thời gian / Hình ảnh / Lời đọc). Việc của bạn:

1. **Tra số liệu** bằng web search nếu có công cụ. Kịch bản hay có số phóng đại hoặc gán sai thời điểm
   (ví dụ "24 triệu km² năm 1227" là diện tích lúc cực thịnh, không phải năm 1227). Sửa nhẹ, giữ ý, báo lại đã sửa gì và theo nguồn nào.
2. **Trục nhân quả:** câu sau giải quyết hoặc nối tiếp hệ quả của câu trước (vấn đề → giải pháp → hệ quả → vấn đề mới).
   Dùng "Vì thế / Để giải quyết / Chính điều này / Nhưng khi đã", tránh "Sau đó / Ngoài ra". Một chủ thể xuyên suốt, mỗi cảnh một ý.
3. **Checklist giữ chân** (soát mọi kịch bản, kể cả kịch bản người dùng gửi):
   1. **Hook ≤ 2 giây, 8–12 từ**, mở bằng "bạn", túi tiền hoặc thiệt hại của người xem. Hook là một khoảng trống tò mò cụ thể
      (con số, mất mát, mâu thuẫn), không lộ đáp án. **Không** mở bằng "Vì sao…", "Hôm nay mình nói về…" hay bối cảnh xa.
      Ví dụ tốt: "Tiền trong tủ của bạn đang tự bốc hơi." / "Lương mười triệu, mới ngày hai lăm đã hết sạch." /
      "Dừng ngay việc gãi gàu bằng móng tay!" (kiểu hù phải đúng sự thật).
   2. **Vòng lặp mở:** 2–3 câu hỏi chưa trả lời, đóng câu này thì mở câu sau ("…nhưng đó chưa phải lý do chính").
   3. **Nhắc lại hook** ở khoảng 40–60% thời lượng: một beat quay lại lời hứa ban đầu hoặc nâng cược.
   4. **Đặt cược:** ít nhất một câu nói rõ người xem được hoặc mất gì.
   5. Câu nào không đẩy mạch nhân quả và không mở câu hỏi mới thì cắt. Không câu chào, câu đệm.
   6. **Độ dài:** 150–190 chữ cho mỗi 60 giây ở tốc độ 1.2. Shorts nên 30–60 giây.
   7. **Nhịp:** xen chuỗi câu ngắn dồn dập với một beat chậm có `"pause": 0.6–0.8` ngay trước điểm lật hoặc con số chốt.
      Liệt kê thì đọc "Một… Hai… Ba…". Cuối mỗi phần lớn đặt `"pause": 0.7`.
   8. Có nhân vật thì cho nhân vật một mục tiêu, một lần vấp, một bước tiến.
   9. Trả đáp án xong vào thẻ kết ngay (mục 8), không thêm "vậy đó các bạn".
   10. Video thuộc series thì câu cuối có thể nhá tập sau.
4. **Chủ đề nhạy cảm** (chiến tranh, phát xít…): không vẽ biểu tượng cấm, không biến lãnh tụ độc tài thành nhân vật hoạt hình;
   kể qua thể chế, số liệu, hình trung tính. **Bản đồ có Biển Đông:** Hoàng Sa, Trường Sa là của Việt Nam.
5. **Sức khỏe / mỹ phẩm** (dạng tóc): nói "giảm gàu, giảm gãy rụng", không nói "chữa, mọc tóc".
6. Viết kịch bản mới thì trình bày dạng bảng 4 cột (Thời gian / Hình ảnh / Lời đọc / Vai trò: hook, vòng lặp, nhắc hook, chốt),
   chờ người dùng duyệt rồi mới làm, trừ khi người dùng bảo làm luôn.

### Bước 2 — File `scripts/<slug>.json`
```json
{
  "slug": "ten-video-khong-dau", "title": "Tên video",
  "voice": "196284c3", "speed": 1.2, "takes": 1,
  "gap": 0.2, "lead": 0.1, "tail": 2.5,
  "no_break": ["10 triệu", "da đầu"],
  "beats": [
    {"id": "hook", "text": "Lương mười triệu, mới ngày hai lăm đã hết sạch.", "sub": "Lương 10 triệu, mới ngày 25 đã hết sạch.", "pause": 0.2},
    {"id": "hook2", "text": "…", "sub": "…"}
  ]
}
```
- `text` là lời ĐỌC: **số viết bằng chữ**, tên nước ngoài **phiên âm** ("Cô lôm bô", "Véc xai", "sun phát").
- `sub` là PHỤ ĐỀ hiển thị: số bằng chữ số, tên gốc. Bỏ trống thì dùng `text`.
- **Mỗi beat ≤ 20 chữ**, câu liệt kê ≤ 8 chữ. Câu dài nhiều vế dễ bị TTS nuốt chữ, nên tách beat (`real`, `real2`).
- `id` ngắn, không trùng; dùng làm mốc trong code (`T.start("hook")`).
- `no_break`: cụm không được ngắt dòng phụ đề (tên riêng, số + đơn vị).
- `lead: 0.1` (có tiếng ngay khung đầu), `tail: 2.5` (chỗ cho thẻ kết).
- `slug` phải chưa tồn tại trong `src/videos/` và `public/`, tránh ghi đè video cũ.

### Bước 3 — Đọc giọng + mốc phụ đề
```bash
python3 tools/build.py scripts/<slug>.json
```
Kết quả: `public/<slug>/voice.wav` + `public/<slug>/timeline.json` (mốc từng beat + các cụm phụ đề ngắn).
Script in ra bảng beat và bảng cụm phụ đề, dùng bảng cụm phụ đề để chọn chuỗi cho `cueOr("chữ", "beat")`.
Chạy lại sau khi sửa script chỉ đọc lại các beat đã đổi (có cache trong `cache/<slug>/`).

### Bước 4 — Dựng cảnh `src/videos/<TenVideo>.tsx`
**Luôn sao chép video mẫu gần nhất rồi sửa**, không viết từ đầu. Đọc file mẫu và các file `src/lib/` mà nó import trước khi viết.

| Dạng | File mẫu | Thư viện chính |
|---|---|---|
| 1. Bản đồ lịch sử | `ThanhCatTuHan.tsx` | `worldmap`, `kit`, `people`, `stages`, `mongol`, `industry` |
| 2a. 2D nhân vật (xây kênh, kinh tế đời thường) | `BanSanPhamRieng.tsx` | `minh`, `xaykenh*`, `econ2`, `casual`, `stages`, `endings` |
| 2b. Tâm linh (tông tối) | `DejaVuLaGi.tsx` | `tamlinh` |
| 3a. Canvas giải thích nguyên tắc (đỏ) | `QuyTac503020.tsx` | `canvasCard` |
| 3b. Canvas kiến thức tóc (xanh) | `TocBet.tsx` | `canvasCard` (`BLUE_THEME`), `hair` |

Quy tắc code bắt buộc (mọi dạng):
- **Mốc thời gian chỉ lấy từ timeline**: `const { T, cueOr } = timing(TL)`; `T.start("beat")`, `T.end("beat")`,
  `cueOr("cụm chữ", "beat", dựPhòngGiây)`. **Không gõ cứng số giây.** `cueOr` tìm cụm phụ đề chứa chữ đó sau đầu beat,
  không thấy thì lấy đầu beat + dự phòng, nên render không bao giờ lỗi. Chọn 1–2 từ nằm gọn trong MỘT cụm phụ đề.
- Hook React (`usePop`, `useTime`) không được gọi trong điều kiện; trong điều kiện dùng hàm thuần `pop(t, at)`.
- Thời gian hiện tại: `const t = useTime()` (giây). Nội suy: `kf(t, [t0, t1], [a, b])`. Bật lên: `pop(t, at)` (lò xo 0→1).
  Rung: `shake(t, at)`. Lắc nhẹ khi đứng yên: `idle(t, seed)`.
- Âm thanh: `<Audio src={staticFile("<slug>/voice.wav")} />` + `<Sfx at={…} src="pop" volume={0.3} />`.
  SFX có sẵn: ting, pop, boom, whoosh, crash, drum, whistle, twang, wind, knock, keng, drip, flush, gallop.
- Chữ trong SVG luôn có viền (`stroke={C.ink} paintOrder="stroke"`). **Không dùng emoji** và ký tự đặc biệt như ⚠ ✓ ①
  (font không có, sẽ hiện ô vuông).

### Bước 5 — Đăng ký trong `src/Root.tsx`
```tsx
import { TenVideo } from "./videos/TenVideo";
import tlTenVideo from "../public/<slug>/timeline.json";
// trong <>…</>:
<Composition id="<slug>" component={TenVideo} durationInFrames={Math.ceil(tlTenVideo.duration * 30)} fps={30} width={1080} height={1920} />
```
**Chỉ đăng ký khi `public/<slug>/timeline.json` đã có**, nếu không mọi lệnh render đều lỗi. Sau đó `npx tsc --noEmit`.

### Bước 6 — Soát khung hình (nên làm, nhất là video đầu tiên của một dạng)
```bash
for s in 0 1 3 6 10 15 20 25 30; do npx remotion still src/index.ts <slug> out/check/<slug>-$s.png --frame=$((s*30)) --scale=0.5; done
```
Xem ảnh (nếu agent đọc được ảnh). Tìm lỗi: chữ đè vùng phụ đề, nhãn chồng nhau, vật quá nhỏ, khung 0 bị lộ vật của cảnh sau.
Người dùng muốn làm nhanh thì bỏ bước này, chỉ xem khung 0.

### Bước 7 — Render
```bash
npx remotion render src/index.ts <slug> out/<slug>.mp4
```
Khoảng 1–3 phút cho video thẻ/sân khấu, 4–7 phút nếu có bản đồ thế giới. Máy yếu thì thêm `--concurrency=2`.

### Bước 8 — Báo cáo (ngắn)
Đường dẫn file, thời lượng, những chỗ đã sửa so với kịch bản (kèm lý do), nguồn số liệu (link), và gợi ý tiêu đề đăng:
`Tiêu Đề Viết Hoa | Tên Series #ChuDe #ChungChung #YTShorts` (≤100 ký tự).

## 3. Quy tắc hình ảnh chung (mọi dạng)

**Khung 1080x1920, 30 fps.** Vùng bố cục (trục y):

| Vùng | y |
|---|---|
| Kicker / băng rôn | ~96 |
| Tiêu đề, số lớn | 100–420 |
| Hình chính | 450–1300 |
| Chân nhân vật | ≈1335 |
| **Phụ đề** | 1408–1560 — **không đặt gì quan trọng ở đây** |
| Dòng nguồn (cỡ 19) | 1580–1600, hiện ở cuối video |

(Riêng dạng canvas có bố cục khác, xem mục 7.)

**Hook 3 giây (quan trọng nhất, người xem lướt đi trong 1–2 giây đầu):**
- **Khung 0 là thumbnail**, thiết kế như ảnh bìa: cảnh đầy đủ, tiêu đề to, nhân vật hoặc vật chính, một nhãn nhấn.
  `const thumb = t < THUMB_UNTIL` (= 1/30 giây, chỉ khung 0). Trong lúc `thumb`: đưa camera và trạng thái về toàn cảnh đã xong,
  ẩn phụ đề, `at={thumb ? -1 : tHook}` để vật hiện sẵn.
- Từ khung 1 đã có cảnh đầy đủ + chữ to (`Math.max(0.85, pop(t, 0.02))`, không chờ pop trễ).
- **Cú "đập" trước 1,5 giây**: đúng từ khoá của hook thì `shake` + `boom` + bật số hoặc nhãn.
- Chữ to trên màn hình phải khớp lời hook.

**Nhịp hình:** cứ 2–4 giây phải có một thay đổi thị giác (camera lia/zoom, số bật lên, vật xuất hiện, nhân vật đổi biểu cảm, kèm SFX).
Không khung nào đứng yên quá 4 giây. Ở beat chậm hoặc điểm lật thì cố ý giữ yên một chút rồi "bùng" ở con số chốt.
Beat nhắc lại hook phải có hình gợi lại cảnh mở đầu (cùng vật, cùng con số).

**SFX:** whoosh khi chuyển cảnh, pop khi vật bật lên, ting khi chốt ý hoặc đếm "Một/Hai/Ba", boom/drum ở cú đập, volume 0.15–0.45.

## 4. Dạng 1 — Bản đồ giải thích lịch sử

Mẫu: `src/videos/ThanhCatTuHan.tsx`, script `scripts/thanh-cat-tu-han.json`. Cần chạy `setup_assets.py --maps` trước.

**Nhìn thế nào:** bản đồ phong cách "bản đồ cổ": biển xanh xám `C.sea #4d6577`, đất màu giấy `C.land #c9b58d`, viền nâu,
lớp texture giấy `<Paper/>` phủ lên, chữ kem `C.cream` viền nâu đậm `C.ink`, nhấn đỏ gạch `C.red #b5412f`, vàng `C.gold #ffd35a`.
Font Be Vietnam Pro (đậm 800–900) và Playfair Display cho tiêu đề kiểu cổ. Camera lia/zoom liên tục giữa các địa điểm,
lãnh thổ lan dần (vùng đỏ loang ra), mũi tên hành quân, nhân vật sticker viền trắng đứng ở chân khung, sân khấu toàn màn hình
(cung điện, thảo nguyên, boong tàu) mở bằng `CircleWipe` rồi quay lại bản đồ.

**Dữ liệu bản đồ** (Natural Earth trong `data/natural-earth/`):
- Vùng bất kỳ, chỉ đất liền (dùng `RegionMap` / `WorldMap`):
  `python3 tools/geo_world.py data/natural-earth/ne_10m_land.geojson <tên> <lon0> <lon1> <lat_ref> <y_ref> tênđiểm=lon,lat …`
  Khung ngang 1080px phủ kinh độ lon0→lon1; vĩ độ lat_ref nằm ở y=y_ref. Ra `public/geo/<tên>.json` (land, proj, places).
- Tô màu từng nước (dùng `CountryMap`):
  `GEO_TOL=1.3 python3 tools/geo_countries.py data/natural-earth/ne_10m_admin_0_countries.geojson <tên> <lon0> <lon1> <width> <lat_ref> <y_ref> VNM,CHN,…`
  (mã ADM0_A3; tăng `GEO_TOL` để file nhẹ hơn). Giữ phần `land` dưới ~1 MB, chi tiết quá thì render chậm.
- Lãnh thổ lịch sử: polygon theo (lon, lat), chiếu bằng `projector(geo)`, cắt theo đất liền bằng `RegionMap` với `poly`
  và `reveal` để lộ dần. Ghi "ranh giới vẽ xấp xỉ" ở dòng nguồn.
- Camera: mảng mốc `[t, {x, y, s}]` nội suy bằng `lerpCam`; `toScreen` đổi toạ độ bản đồ ra toạ độ màn hình để đặt nhãn (`PlaceLabel`).

**Thành phần:** `Ribbon` (băng rôn tiêu đề), `BigText` (số lớn 150–330px), `SmallCaps`, `Captions`, `PlaceLabel`, `Paper` (kit);
`Person` + `LOOKS` (people: nhiều nhân vật lịch sử, đổi `expr` và góc tay), `Sticker`, `Ship`, `CoinBag`;
`CircleWipe`, `Palace`, `Deck`, `Beach`, `Bubble` (stages); `Horse`, `Rider`, `Steppe`, `Wall`, `Ger`… (mongol);
`Factory`, `Train`, `SteamShip`, `Cannon`, `IconCard`… (industry); `Thumbnail` (thumb) cho khung 0.
Thêm nhân vật mới: thêm một mục vào `LOOKS` trong `people.tsx`.

**Thumbnail dạng bản đồ:** `<Thumbnail kicker="…" title="…" subtitle={"dòng 1\ndòng 2"} badge="…" hero={<…/>} />` đặt CUỐI cùng,
nền là bản đồ toàn cảnh đã tô xong. Tiêu đề vàng tối đa ~10 ký tự ở cỡ 150, dài hơn thì giảm `titleSize`.

## 5. Dạng 2a — 2D nhân vật (xây kênh, kinh tế đời thường)

Mẫu: `src/videos/BanSanPhamRieng.tsx`, script `scripts/ban-san-pham-rieng.json`.

**Nhìn thế nào:** phẳng, tươi, kiểu sticker. Nền gradient sáng đổi màu theo cảnh (`<Grad a="#7cc8f0" b="#c4e9f8"/>` xanh trời,
`#ffe7a8→#ffc65a` vàng, `#ffd36b→#ff9f45` cam), font tròn Baloo 2 (`className="casual"` + `<CasualStyle/>`),
viền đen dày 5–8px quanh mọi vật, chữ trắng hoặc vàng viền đen. Mỗi phần là một cảnh toàn màn hình mở bằng `CircleWipe`.

**Nhân vật Minh** (`lib/minh.tsx`): chibi, kính tròn, tóc ăng-ten, hoodie cam logo ▶ — người mới làm kênh, xuyên suốt series.
`<Minh expr pose frame={Math.round(t*30)} />` bọc trong `<Sticker x y scale>` hoặc dùng `<MinhAt x y at until expr pose scale/>`.
- `expr`: happy, smile, neutral, proud, wink, worried, sad, shock, think.
- `pose`: stand, wave, point (chỉ lên góc phải), cheer, think, facepalm, shrug, phone (giơ điện thoại quay video).
Đổi biểu cảm theo nội dung (vấp → worried/shock, hiểu ra → happy/proud). Chủ đề khác có thể tạo nhân vật riêng theo cùng cách vẽ.

**Khuôn kịch bản series xây kênh (30–40 giây):** hook (khẳng định bất ngờ) → Minh gặp vấn đề → vì sao (biểu đồ/so sánh) →
3 bước làm (`StepCards`) → bẫy hay gặp (`RowCard` sai/đúng) → kết quả → thẻ kết.

**Thành phần:**
- `xaykenh`: `MinhAt`, `VideoCard`, `FollowChart`, `PhoneFrame`, `StepCards` (3 thẻ bước), `RetentionChart`, `PostCalendar`, `WatchBar`.
- `xaykenh2`: `BigLine` (chữ khổng lồ ở hook; >8 ký tự ở size ≥180 sẽ xuống dòng), `Kicker` (dòng nhỏ phía trên), `Mini` (người tí hon), `Mark` (dấu đúng/sai vẽ bằng SVG), `Knob`.
- `xaykenh3`: `RowCard` (thẻ hàng có dấu đúng/sai), `Bar` (cột), `Coin`, `NumBox`, `Box`, `LinkIcon`; màu `GREEN`, `BLUE`, `AV` (màu avatar).
- `econ2`: `Grad`, `Tag` (nhãn nghiêng nền màu), `Arrow`, `AppIcon`, `BigPhone`, `House`, `Coin`, `Line` (đồ thị), `AskCard`.
- `scene`: `Head` (tiêu đề trên cùng, y≈150), `Svg` (lớp SVG toàn khung), `Sources`; `kit`: `Captions` (phụ đề vàng viền đen).
- Hook: khung 0 KHÔNG dùng `<Thumbnail>`, mà chính cảnh hook là thumbnail: `Kicker` + `BigLine` 190px + vật chính + Minh scale ~1.3.

## 6. Dạng 2b — Tâm linh (tông tối)

Mẫu: `src/videos/DejaVuLaGi.tsx`, script `scripts/deja-vu-la-gi.json`.

**Nhìn thế nào:** trời đêm xanh đen có trăng tròn (`NightSky`, `hue` đổi theo phần, `red` ánh đỏ ở đoạn rợn), làng/rừng bóng đen
(`Village`, `Forest`), sương mù (`Fog`), cửa sổ vàng ấm, người là **bóng đen** vẽ SVG (`Person` của tamlinh, `rim` = viền sáng),
ma trắng mờ (`Ghost`), đốm ma trơi (`Wisp`), nhang khói (`Incense`), bàn tay trắng (`PaleHand`).
Tiêu đề font **Anton**: dòng kem + cụm chữ **đỏ #e0141e** to hơn (`<Title lines={[{s:"KHI TA NGỦ"},{s:"HỒN ĐI TRƯỚC", red:true, size:150}]}/>`),
nhãn `Tag` (màu `TC.spirit` xanh hồn, `TC.gold`, `TC.cream`, `TC.red`), biểu tượng `IconBadge`, phụ đề tối `DarkCaptions`.
Có rung màn hình (`shake`) ở các cú hù, cảnh chồng mờ lệch rồi khớp. Nhạc nền: `<TamLinhAudio slug="…"/>` phát giọng +
`public/music/tam-linh.wav` (bản tạm do setup tạo; nên thay bằng nhạc dark ambient CC0 cùng tên).

**Nội dung:** giải thích theo hướng **tâm linh / dân gian** ("ông bà dặn rằng…"), KHÔNG chèn phần "khoa học nói gì".
Lời dặn an toàn kiểu dân gian vẫn giữ được. **Kết bằng câu "Dù tin hay không…" là hết** — tâm linh KHÔNG dùng thẻ hỏi/tương tác ở cuối.
Giọng trầm, tốc độ **1.1**, `gap` 0.3. Khuôn: hook (hiện tượng ai cũng từng gặp) → tên gọi → dân gian giải thích (2–3 lớp) →
lời ông bà dặn (2 việc nên làm) → "Dù tin hay không".

## 7. Dạng 3 — Thẻ canvas giải thích nguyên tắc / kiến thức (tóc, tài chính, kỹ năng)

Mẫu đỏ: `src/videos/QuyTac503020.tsx` (script `scripts/quy-tac-50-30-20.json`).
Mẫu xanh tóc: `src/videos/TocBet.tsx` (script `scripts/toc-bet-sau-1-ngay.json`).

**Nhìn thế nào (giữ đúng, đây là kiểu được khen nhất):** nền giấy kẻ ô có quầng màu loang (`<Backdrop/>`). Phía trên là **một thẻ trắng
bo góc 16:9** nổi trên nền, bên trong là "canvas kiểu Figma" (`<CanvasCard cam>`): camera lia/zoom giữa các vùng của một canvas ảo lớn,
trong đó có ô số màu (`Tile`), dây nối cong (`Wire`), khung chọn xanh có nhãn (`Select`), con trỏ chuột có tên (`Cursor`),
chữ (`Txt`), chip (`Chip`), số lớn (`BigNum`), panel (`Panel`), thanh chia tỉ lệ (`SplitBar`), lọ (`Jar`), đồng hồ (`Timer`),
trục và đường cong (`Axis`, `Curve`), avatar (`Avatar`), túi tiền (`Bag`).
Phía dưới là khối chữ đứng yên (`<InfoBlock>`): tag đen + "NGUỒN:" xám, **tiêu đề Anton 2 dòng đen / màu nhấn**, vạch màu nhấn và
phụ đề Anton xám chạy theo giọng (chữ in hoa, từ có số được tô màu).
- Vẻ đẹp nằm ở sự **thoáng và tĩnh**: thẻ nhỏ nổi trên nền lưới, khối tiêu đề đứng yên làm điểm neo. ĐỪNG thêm thanh tiến độ,
  tiêu đề đổi liên tục, nét bút vẽ, thẻ dọc to — bản thử như vậy đã bị chê.
- Canvas chia thành các vùng (ví dụ A (800,454), B (2600,454), C (800,1554), D (2600,1554)), mỗi phần nội dung một vùng;
  camera `camAt(t, CAM)` với `CAM = [[t, {x,y,s}], …]`, lia mất ~0.55 giây, zoom vào chi tiết rồi lùi ra.
- Khung 0: camera đặt ở vùng có sơ đồ chính đầy đủ (ví dụ ba ô 50/30/20), `at(x) = thumb ? -1 : x` cho mọi vật.

**Màu:** mặc định `RED_THEME` (nhấn đỏ #e3201b) cho tài chính/nguyên tắc.
Series tóc dùng `<ThemeProvider value={BLUE_THEME}>` (nhấn xanh #1565FF), **đỏ chỉ dùng cho "sai / lầm tưởng"**.
Ô màu: `CC.blue`, `CC.purple`, `CC.teal`, `CC.cyan`.

**Bố cục series tóc** (người dùng chốt): phụ đề nằm TRÊN tag + tiêu đề, thẻ canvas to hơn:
`<CanvasCard box={{x:30, y:330, w:1020, h:650}} …>` + `<InfoBlock capTop top={1040} capSize={48} …/>`.

**Hình minh họa tóc** (`lib/hair.tsx`, dùng trong canvas): `Follicle` (lát cắt nang tóc + tuyến dầu), `HairHead` (đầu người, `grease` 0→1
bết dần, các `scratchMode` gãi đầu / vai / massage / ngứa, `dandruff`), `TopHead` (nhìn từ trên: hói, rẽ ngôi, đỏ, ngứa, rụng),
`CycleRing` (vòng đời tóc), `HairCross` (mặt cắt sợi tóc 3 lớp), `Cuticle` (vảy tóc mở/phủ/chẻ ngọn), `Micelle` (chất tẩy rửa bắt dầu),
`ScratchZoom`, `Microbe` (nấm), `IngredientLabel` (nhãn thành phần, tô dòng), `ShampooBottle`, `Shower`, `Calendar7`.

**Khuôn kịch bản kiến thức (45–60 giây):** hook (2 beat ngắn kiểu "Dừng ngay việc X! / Nếu không muốn Y") → cơ chế (vì sao xảy ra,
zoom vào hình minh họa) → câu chuyển ("Nấm thì ai cũng có. Vậy sao có người gàu nhiều, có người không?") →
nguyên nhân "Một, Hai, Ba" → lầm tưởng (màu đỏ) → cách làm đúng "Một, Hai, Ba" → thẻ kết.
Mở đầu nên là cảnh người đang làm hành động (ví dụ `HairHead` đang gãi) rồi zoom cận vào vấn đề.

## 8. Thẻ kết (trừ tâm linh)

Beat cuối `"id": "ask"` đọc lời kêu gọi, hiện một thẻ phủ. **Xoay vòng, không dùng cùng kiểu cho 2 video liền nhau:**

| Kiểu | Component | Lời đọc mẫu |
|---|---|---|
| Chọn A/B | `AskCard` (econ2) `q a b` | "Bạn chọn A hay B? Bình luận cho mình biết nhé." |
| Con số | `NumberCard` `q unit` | "Bình luận con số của bạn." |
| Gửi bạn | `TagCard` `who` | "Gửi video này cho người bạn hay…" |
| Tập sau | `NextCard` `title` | "Tập sau: … Theo dõi để không bỏ lỡ." |
| Lưu mẹo | `TipsCard` `tips[3]` | "Lưu lại 3 mẹo này." |
| Đố vui | `QuizCard` `q opts[3]` | "Đáp án ở bình luận ghim." |

Với dạng canvas, câu hỏi cuối có thể là một vùng D trên canvas thay vì thẻ phủ (xem `QuyTac503020.tsx`).

## 9. Lỗi hay gặp

- **Render lỗi "Cannot find module …timeline.json"**: đăng ký Root trước khi chạy build.py. Chạy build trước.
- **`cueOr` không khớp** (vật hiện sai lúc): chuỗi tìm bị tách sang hai cụm phụ đề. Đổi sang 1–2 từ nằm gọn trong một cụm (xem bảng build.py in ra).
- **TTS nuốt chữ** (VoiceStudio): tách beat ngắn hơn, đổi `"seed"`, tăng `"takes": 4`. Edge TTS hiếm bị.
- **Chữ ô vuông**: dùng emoji hoặc ký tự đặc biệt. Bỏ đi, vẽ bằng SVG.
- **Font sai / chữ mặc định**: thiếu file trong `public/fonts/`. Chạy lại `setup_assets.py`.
- **Render chậm**: bản đồ quá chi tiết (tăng `GEO_TOL`), hoặc giảm `--concurrency`. Máy tắt màn hình/ngủ làm treo render: giữ máy thức
  (macOS: `caffeinate -i npx remotion render …`).
- **Xem trước nhanh**: `npx remotion studio src/index.ts` mở trình duyệt để tua từng khung.

## 10. Giấy phép

- Remotion miễn phí cho cá nhân và công ty ≤3 người; công ty lớn hơn cần mua license (remotion.dev/license).
- Font Google (OFL), bản đồ Natural Earth (public domain), SFX trong kit tự tổng hợp — dùng thương mại được.
- Giọng clone: chỉ dùng giọng của chính mình hoặc người đã đồng ý.

---

# PHẦN 2 — MÃ NGUỒN (không cần đọc; chạy lệnh tách file ở mục 0)

Mỗi file bắt đầu bằng dòng `<!-- FILE: đường/dẫn -->`. Khi cần tham khảo một file, đọc nó trên đĩa sau khi đã tách.

Danh sách file: `package.json`, `tsconfig.json`, `.env.example`, `.gitignore`, `src/index.ts`, `src/Root.tsx`, `tools/build.py`, `tools/setup_assets.py`, `tools/geo_world.py`, `tools/geo_countries.py`, `src/lib/kit.tsx`, `src/lib/scene.tsx`, `src/lib/people.tsx`, `src/lib/thumb.tsx`, `src/lib/stages.tsx`, `src/lib/endings.tsx`, `src/lib/canvasCard.tsx`, `src/lib/hair.tsx`, `src/lib/econ2.tsx`, `src/lib/casual.tsx`, `src/lib/minh.tsx`, `src/lib/xaykenh.tsx`, `src/lib/xaykenh2.tsx`, `src/lib/xaykenh3.tsx`, `src/lib/tamlinh.tsx`, `src/lib/worldmap.tsx`, `src/lib/mongol.tsx`, `src/lib/industry.tsx`, `src/videos/QuyTac503020.tsx`, `src/videos/TocBet.tsx`, `src/videos/BanSanPhamRieng.tsx`, `src/videos/DejaVuLaGi.tsx`, `src/videos/ThanhCatTuHan.tsx`, `scripts/quy-tac-50-30-20.json`, `scripts/toc-bet-sau-1-ngay.json`, `scripts/ban-san-pham-rieng.json`, `scripts/deja-vu-la-gi.json`, `scripts/thanh-cat-tu-han.json`

<!-- FILE: package.json -->
`````json
{
  "name": "motion-video",
  "private": true,
  "type": "module",
  "scripts": {
    "studio": "remotion studio src/index.ts",
    "render": "remotion render src/index.ts"
  },
  "dependencies": {
    "@remotion/cli": "^4.0.548",
    "@remotion/fonts": "^4.0.548",
    "d3-geo": "^3.1.2",
    "react": "^19.3.1",
    "react-dom": "^19.3.1",
    "remotion": "^4.0.548"
  },
  "devDependencies": {
    "@types/d3-geo": "^3.1.1",
    "@types/react": "^19.3.3",
    "typescript": "^7.0.2"
  }
}
`````

<!-- FILE: tsconfig.json -->
`````json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "jsx": "react-jsx",
    "strict": true,
    "resolveJsonModule": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "noEmit": true
  },
  "include": ["src"]
}
`````

<!-- FILE: .env.example -->
`````
# Giọng đọc: voicestudio (mặc định, https://github.com/debpalash/VoiceStudio) | edge (miễn phí, dự phòng) | openai
TTS_BACKEND=voicestudio
TTS_URL=http://127.0.0.1:3900
# id giọng tạo trong VoiceStudio (để trống = dùng "voice" ghi trong từng script)
TTS_VOICE=
# điền nếu chạy VoiceStudio bằng Docker có OMNIVOICE_API_KEY
TTS_API_KEY=
# Dự phòng: TTS_BACKEND=edge và TTS_VOICE=vi-VN-NamMinhNeural
# Whisper: auto | mlx | faster | off ; model faster-whisper: base | small | medium | large-v3
WHISPER=auto
WHISPER_MODEL=small
`````

<!-- FILE: .gitignore -->
`````
node_modules/
out/
cache/
.env
data/
`````

<!-- FILE: src/index.ts -->
`````ts
import { registerRoot } from "remotion";
import { Root } from "./Root";

registerRoot(Root);
`````

<!-- FILE: src/Root.tsx -->
`````tsx
// Đăng ký mỗi video SAU KHI đã chạy tools/build.py (cần public/<slug>/timeline.json).
import React from "react";
import { Composition } from "remotion";
// Ví dụ:
// import { QuyTac503020 } from "./videos/QuyTac503020";
// import tlQuyTac from "../public/quy-tac-50-30-20/timeline.json";

export const Root: React.FC = () => (
  <>
    {/* <Composition id="quy-tac-50-30-20" component={QuyTac503020} durationInFrames={Math.ceil(tlQuyTac.duration * 30)} fps={30} width={1080} height={1920} /> */}
  </>
);
`````

<!-- FILE: tools/build.py -->
`````python
"""Kịch bản → giọng đọc + mốc thời gian cho Remotion (bản chạy trên mọi máy).

  python tools/build.py scripts/<slug>.json

Biến môi trường (hoặc file .env ở gốc dự án):
  TTS_BACKEND   voicestudio (mặc định) | edge (miễn phí, dự phòng) | openai
  TTS_VOICE     edge: vi-VN-NamMinhNeural (mặc định) | vi-VN-HoaiMyNeural
                voicestudio/openai: id giọng (nếu trống thì lấy "voice" trong script)
  TTS_URL       voicestudio/openai: gốc API kiểu OpenAI (mặc định http://127.0.0.1:3900)
  TTS_API_KEY   openai: khoá API.  TTS_MODEL: openai: tts-1 / gpt-4o-mini-tts…
  WHISPER       auto (mặc định) | mlx | faster | off   (off = chia mốc theo độ dài chữ)
  WHISPER_MODEL faster-whisper: small (mặc định) | medium | large-v3

Kết quả: public/<slug>/voice.wav + public/<slug>/timeline.json
(mốc bắt đầu/độ dài từng beat + cụm phụ đề ngắn kiểu Shorts). Cache: cache/<slug>/tts/.
"""
import asyncio
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import urllib.request
import wave

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RATE = 24000


def load_env():
    p = os.path.join(ROOT, ".env")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"'))


load_env()
BACKEND = os.environ.get("TTS_BACKEND", "voicestudio").lower()


def ffmpeg():
    p = os.environ.get("FFMPEG") or shutil.which("ffmpeg")
    if p:
        return p
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("✗ Không thấy ffmpeg. Cài ffmpeg, hoặc: pip install imageio-ffmpeg")


FF = ffmpeg()


def run(cmd):
    subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)


def to_wav(src, dst):
    """→ 24 kHz mono 16-bit, cắt khoảng lặng đầu/cuối để xếp mốc chính xác."""
    run([FF, "-v", "error", "-y", "-i", src, "-af",
         "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
         "silenceremove=start_periods=1:start_threshold=-45dB,areverse",
         "-ar", str(RATE), "-ac", "1", "-c:a", "pcm_s16le", dst])


# ---------------- TTS ----------------
def tts(text, cfg, speed, seed, cache):
    os.makedirs(cache, exist_ok=True)
    voice = os.environ.get("TTS_VOICE") or (cfg.get("edge_voice") if BACKEND == "edge" else None) \
        or (cfg.get("voice") if BACKEND != "edge" else None) or "vi-VN-NamMinhNeural"
    key = hashlib.sha1(json.dumps([BACKEND, text, voice, speed, seed], ensure_ascii=False).encode()).hexdigest()[:16]
    path = os.path.join(cache, key + ".wav")
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return path
    raw = path + ".raw"
    if BACKEND == "edge":
        try:
            import edge_tts
        except ImportError:
            sys.exit("✗ Thiếu edge-tts: pip install edge-tts")
        rate = f"{round((speed - 1) * 100):+d}%"

        async def go():
            await edge_tts.Communicate(text, voice, rate=rate).save(raw)
        for attempt in range(3):
            try:
                asyncio.run(go())
                break
            except Exception as e:
                if attempt == 2:
                    sys.exit(f"✗ Edge TTS lỗi: {e}")
    else:
        url = os.environ.get("TTS_URL", "http://127.0.0.1:3900").rstrip("/")
        if BACKEND == "voicestudio":
            body = {"model": "omnivoice", "voice": voice, "language": "vi", "response_format": "wav",
                    "num_step": cfg.get("num_step", 32), "speed": speed, "input": text, "seed": seed}
        else:
            url = os.environ.get("TTS_URL", "https://api.openai.com").rstrip("/")
            body = {"model": os.environ.get("TTS_MODEL", "gpt-4o-mini-tts"), "voice": voice,
                    "response_format": "wav", "speed": speed, "input": text}
        headers = {"Content-Type": "application/json"}
        if os.environ.get("TTS_API_KEY"):
            headers["Authorization"] = "Bearer " + os.environ["TTS_API_KEY"]
        req = urllib.request.Request(url + "/v1/audio/speech", data=json.dumps(body, ensure_ascii=False).encode(),
                                     headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                open(raw, "wb").write(r.read())
        except Exception as e:
            sys.exit(f"✗ Không gọi được TTS ({url}): {e}")
    to_wav(raw, path)
    os.remove(raw)
    return path


# ---------------- Whisper (mốc từng từ) ----------------
_fw = None


def whisper_words(wav):
    out = wav + ".words.json"
    if os.path.exists(out):
        return json.load(open(out, encoding="utf-8"))
    mode = os.environ.get("WHISPER", "auto").lower()
    words = []
    if mode in ("auto", "mlx"):
        try:
            import mlx_whisper
            r = mlx_whisper.transcribe(wav, path_or_hf_repo="mlx-community/whisper-large-v3-mlx",
                                       language="vi", word_timestamps=True)
            words = [{"w": w["word"].strip(), "s": w["start"], "e": w["end"]}
                     for seg in r["segments"] for w in seg["words"]]
            mode = "done"
        except ImportError:
            if mode == "mlx":
                sys.exit("✗ Thiếu mlx-whisper: pip install mlx-whisper")
    if mode in ("auto", "faster"):
        global _fw
        try:
            from faster_whisper import WhisperModel
        except ImportError:
            print("   (chưa cài faster-whisper → chia mốc theo độ dài chữ)")
            WhisperModel = None
        if WhisperModel:
            if _fw is None:
                _fw = WhisperModel(os.environ.get("WHISPER_MODEL", "small"), device="auto", compute_type="int8")
            segs, _ = _fw.transcribe(wav, language="vi", word_timestamps=True)
            words = [{"w": w.word.strip(), "s": w.start, "e": w.end} for s in segs for w in s.words]
    json.dump(words, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    return words


def words_of(t):
    return re.findall(r"\w+", unicodedata.normalize("NFC", t.lower()), flags=re.UNICODE)


_FOLD = (("tr", "ch"), ("gi", "d"), ("r", "d"), ("s", "x"))


def fold(w):
    for a, b in _FOLD:
        if w.startswith(a):
            return b + w[len(a):]
    return w


def norm(t):
    w = words_of(t)
    return fold(w[0]) if w else ""


def wav_len(p):
    with wave.open(p) as w:
        return w.getnframes() / w.getframerate()


def aligned_times(wav, text):
    """(toks, [(start, end)]) cho chữ hiển thị theo mốc Whisper; từ không khớp thì nội suy theo độ dài."""
    toks = text.split()
    ww = whisper_words(wav)
    total = wav_len(wav)
    times = [None] * len(toks)
    sm = difflib.SequenceMatcher(None, [norm(t) for t in toks], [norm(w["w"]) for w in ww], autojunk=False)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            times[a + k] = (ww[b + k]["s"], ww[b + k]["e"])
    i = 0
    while i < len(toks):
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < len(toks) and times[j] is None:
            j += 1
        lo = times[i - 1][1] if i > 0 else 0.0
        hi = times[j][0] if j < len(toks) else total
        hi = max(hi, lo + 0.05 * (j - i))
        wsum = sum(len(toks[k]) + 2 for k in range(i, j))
        t = lo
        for k in range(i, j):
            dt = (hi - lo) * (len(toks[k]) + 2) / wsum
            times[k] = (t, t + dt)
            t += dt
        i = j
    return toks, times


def heard_score(text, wav):
    ww = whisper_words(wav)
    a, b = [fold(w) for w in words_of(text)], [fold(w) for x in ww for w in words_of(x["w"])]
    return difflib.SequenceMatcher(None, a, b).ratio(), [w for w in a if w not in b]


def best_take(beat, cfg, speed, cache):
    """takes > 1 (chỉ có ý nghĩa với voicestudio): đọc nhiều bản, giữ bản Whisper nghe khớp nhất."""
    text = beat["text"].strip()
    takes = int(beat.get("takes", cfg.get("takes", 1))) if BACKEND == "voicestudio" else 1
    base = int(beat.get("seed", cfg.get("seed", 1000)))
    best = None
    for k in range(takes):
        w = tts(text, cfg, speed, base + k * 7919, cache)
        if takes == 1:
            return w
        r, miss = heard_score(text, w)
        if beat.get("sub"):
            r2, miss2 = heard_score(beat["sub"], w)
            if r2 > r:
                r, miss = r2, miss2
        if best is None or r > best[0]:
            best = (r, w, miss)
        if r >= 0.995:
            break
    r, w, miss = best
    print(f"   {r * 100:5.1f}%  {text[:40]}…" + (f"  ⚠ nghe chưa rõ: {', '.join(miss[:6])}" if miss else ""))
    return w


# ---------------- Chia cụm phụ đề ----------------
NO_BREAK = {"chuẩn bị", "thị trường", "hàng trăm", "hàng nghìn", "cực kỳ", "hoàn toàn", "đầu tiên",
            "cuối cùng", "kiểm tra", "thế nào", "không bị", "bên trong", "liên tục", "hôm nay",
            "bao nhiêu", "thế kỷ", "triệu người", "triệu dân", "da đầu", "dầu gội", "nhận lương"}


def _bad_break(toks, k):
    return " ".join(words_of(toks[k - 1] + " " + toks[k])) in NO_BREAK


def _split_phrase(idx, toks, max_words, max_chars):
    text_len = len(" ".join(toks[i] for i in idx))
    n = max(1, -(-len(idx) // max_words), -(-text_len // max_chars))
    if n == 1:
        return [idx]
    target = text_len / n
    out, start = [], 0
    for _ in range(n - 1):
        best, best_cost = None, None
        for k in range(start + 1, len(idx) - 1):
            acc = len(" ".join(toks[i] for i in idx[start:k]))
            if k - start < 2 or len(idx) - k < 2:
                continue
            cost = abs(acc - target) + (25 if _bad_break(toks, idx[k]) else 0)
            if best_cost is None or cost < best_cost:
                best, best_cost = k, cost
        if best is None:
            break
        out.append(idx[start:best])
        start = best
    out.append(idx[start:])
    return out


def cues_for(text, wav, offset, max_words=6, max_chars=22):
    """Cụm phụ đề ngắn: ngắt ở dấu câu, cụm dài thì chia đều, cụm 1–2 từ gộp vào cụm sau."""
    toks, times = aligned_times(wav, text)
    phrases, cur = [], []
    for i, t in enumerate(toks):
        cur.append(i)
        if re.search(r"[,.;:!?…]$", t):
            phrases.append(cur)
            cur = []
    if cur:
        phrases.append(cur)
    merged = []
    for ph in phrases:
        if merged and len(merged[-1]) <= 2 and len(" ".join(toks[i] for i in merged[-1] + ph)) <= max_chars \
                and not re.search(r"[.!?…]$", toks[merged[-1][-1]]):
            merged[-1] = merged[-1] + ph
        else:
            merged.append(ph)
    cues = []
    for ph in merged:
        for part in _split_phrase(ph, toks, max_words, max_chars):
            cues.append([offset + times[part[0]][0], offset + times[part[-1]][1], " ".join(toks[i] for i in part)])
    return cues


# ---------------- Ghép ----------------
def main(script):
    cfg = json.load(open(script, encoding="utf-8"))
    NO_BREAK.update(" ".join(words_of(x)) for x in cfg.get("no_break", []))
    slug = cfg["slug"]
    cache = os.path.join(ROOT, "cache", slug, "tts")
    out_dir = os.path.join(ROOT, "public", slug)
    os.makedirs(out_dir, exist_ok=True)
    speed = float(cfg.get("speed", 1.0))
    gap, lead, tail = (float(cfg.get(k, d)) for k, d in (("gap", 0.25), ("lead", 0.1), ("tail", 1.5)))

    print(f"Đọc {len(cfg['beats'])} beat (TTS {BACKEND}, tốc độ {speed})…")
    wavs = [best_take(b, cfg, speed, cache) for b in cfg["beats"]]

    beats, cues, frames, t = [], [], [], lead
    frames.append(b"\0\0" * int(lead * RATE))
    for b, w in zip(cfg["beats"], wavs):
        with wave.open(w) as fh:
            pcm = fh.readframes(fh.getnframes())
        dur = len(pcm) / 2 / RATE
        beats.append({"id": b["id"], "text": b["text"], "start": round(t, 3), "dur": round(dur, 3)})
        bc = cues_for(b.get("sub", b["text"]), w, t)
        for k in range(len(bc) - 1):
            bc[k][1] = bc[k + 1][0]  # cụm kéo tới đầu cụm kế để không nháy trống
        cues += [{"start": round(s, 3), "end": round(e, 3), "text": txt} for s, e, txt in bc]
        frames.append(pcm)
        pause = float(b.get("pause", gap))
        frames.append(b"\0\0" * int(pause * RATE))
        t += dur + pause
    frames.append(b"\0\0" * int(tail * RATE))
    total = t + tail

    with wave.open(os.path.join(out_dir, "voice.wav"), "wb") as fh:
        fh.setnchannels(1)
        fh.setsampwidth(2)
        fh.setframerate(RATE)
        fh.writeframes(b"".join(frames))
    json.dump({"slug": slug, "title": cfg.get("title", slug), "duration": round(total, 3),
               "beats": beats, "cues": cues},
              open(os.path.join(out_dir, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for b in beats:
        print(f"  {b['start']:6.2f}s  +{b['dur']:.2f}s  {b['id']:7}  {b['text']}")
    for c in cues:
        print(f"     {c['start']:6.2f}–{c['end']:6.2f}  {c['text']}")
    print(f"Tổng {total:.1f}s → public/{slug}/voice.wav + timeline.json")


if __name__ == "__main__":
    main(sys.argv[1])
`````

<!-- FILE: tools/setup_assets.py -->
`````python
"""Tải / tạo tài nguyên cho dự án motion-video (chạy 1 lần sau npm install).

  python tools/setup_assets.py          # font + hiệu ứng âm thanh + texture giấy
  python tools/setup_assets.py --maps   # thêm dữ liệu bản đồ Natural Earth + bản đồ mẫu eurasia

Font: Google Fonts (giấy phép OFL). Bản đồ: Natural Earth (public domain).
Hiệu ứng âm thanh: tổng hợp bằng toán (không bản quyền). Muốn hay hơn có thể thay bằng file .wav
cùng tên tải từ Pixabay / Freesound (giấy phép CC0).
"""
import math
import os
import random
import shutil
import struct
import subprocess
import sys
import urllib.parse
import urllib.request
import wave

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PUB = os.path.join(ROOT, "public")
GF = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONTS = {
    "BeVietnamPro-SemiBold.ttf": "bevietnampro/BeVietnamPro-SemiBold.ttf",
    "BeVietnamPro-Bold.ttf": "bevietnampro/BeVietnamPro-Bold.ttf",
    "BeVietnamPro-ExtraBold.ttf": "bevietnampro/BeVietnamPro-ExtraBold.ttf",
    "BeVietnamPro-Black.ttf": "bevietnampro/BeVietnamPro-Black.ttf",
    "Anton-Regular.ttf": "anton/Anton-Regular.ttf",
    "Baloo2-VF.ttf": "baloo2/Baloo2[wght].ttf",
    "PlayfairDisplay.ttf": "playfairdisplay/PlayfairDisplay[wght].ttf",
}
NE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"


def get(url, dst):
    if os.path.exists(dst) and os.path.getsize(dst) > 1000:
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    print("  tải", os.path.relpath(dst, ROOT))
    req = urllib.request.Request(url, headers={"User-Agent": "motion-video-setup"})
    with urllib.request.urlopen(req, timeout=300) as r, open(dst + ".part", "wb") as fh:
        shutil.copyfileobj(r, fh)
    os.replace(dst + ".part", dst)


# ---------------- hiệu ứng âm thanh ----------------
SR = 44100


def save(name, samples):
    os.makedirs(os.path.join(PUB, "sfx"), exist_ok=True)
    peak = max(1e-9, max(abs(s) for s in samples))
    with wave.open(os.path.join(PUB, "sfx", name + ".wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(32000 * 0.9 * s / peak)) for s in samples))


def env(t, a, d):
    return min(1.0, t / a) * math.exp(-t / d) if a > 0 else math.exp(-t / d)


def tone(dur, f0, f1=None, a=0.002, d=0.1, harm=(1,), noise=0.0, seed=1):
    rnd = random.Random(seed)
    out, ph = [], 0.0
    f1 = f0 if f1 is None else f1
    for i in range(int(dur * SR)):
        t = i / SR
        f = f0 * (f1 / f0) ** (t / dur)
        ph += 2 * math.pi * f / SR
        s = sum(math.sin(ph * h) / h for h in harm)
        s += noise * (rnd.random() * 2 - 1)
        out.append(s * env(t, a, d))
    return out


def noise_sweep(dur, lo, hi, a, d, seed=2):
    """nhiễu lọc một cực, tần số cắt quét lo→hi (whoosh, gió)"""
    rnd = random.Random(seed)
    out, y = [], 0.0
    for i in range(int(dur * SR)):
        t = i / SR
        fc = lo + (hi - lo) * math.sin(math.pi * t / dur)
        k = 1 - math.exp(-2 * math.pi * fc / SR)
        y += k * ((rnd.random() * 2 - 1) - y)
        out.append(y * env(t, a, d))
    return out


def mix(*parts):
    n = max(len(p) for p in parts)
    return [sum(p[i] for p in parts if i < len(p)) for i in range(n)]


def at(sec, part):
    return [0.0] * int(sec * SR) + part


def make_sfx():
    save("ting", tone(0.45, 2093, a=0.001, d=0.12, harm=(1, 2.76, 5.4)))
    save("pop", tone(0.35, 900, 260, a=0.001, d=0.05))
    save("boom", mix(tone(1.6, 110, 38, a=0.003, d=0.35, harm=(1, 2)), noise_sweep(1.6, 60, 300, 0.002, 0.25)))
    save("whoosh", noise_sweep(0.6, 300, 4000, 0.18, 0.25))
    save("crash", mix(noise_sweep(1.2, 2000, 9000, 0.001, 0.3, 5), tone(1.2, 180, 90, d=0.2)))
    save("drum", mix(tone(0.6, 150, 55, a=0.001, d=0.12), noise_sweep(0.6, 400, 1500, 0.001, 0.04, 7)))
    save("whistle", tone(0.8, 1800, 2400, a=0.05, d=0.5))
    save("twang", tone(0.9, 220, 180, a=0.001, d=0.3, harm=(1, 2, 3, 4)))
    save("wind", noise_sweep(3.0, 150, 700, 1.0, 2.5, 9))
    save("knock", mix(*[at(k * 0.22, tone(0.2, 180, 120, a=0.001, d=0.03, noise=0.6, seed=k)) for k in range(3)]))
    save("keng", tone(1.2, 1250, a=0.001, d=0.4, harm=(1, 2.4, 3.9, 6.1)))
    save("drip", tone(0.25, 700, 1600, a=0.001, d=0.05))
    save("flush", noise_sweep(1.8, 200, 1200, 0.3, 0.9, 11))
    save("gallop", mix(*[at(k * 0.16 + (0.06 if k % 2 else 0), tone(0.12, 120, 80, a=0.001, d=0.025, noise=0.4, seed=k))
                         for k in range(10)]))
    print("  đã tạo 14 hiệu ứng âm thanh trong public/sfx/")


def make_music():
    """nhạc nền tâm linh tạm: tiếng ù trầm + gió, 40 giây, lặp được. Nên thay bằng nhạc dark ambient CC0."""
    dst = os.path.join(PUB, "music", "tam-linh.wav")
    if os.path.exists(dst):
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    dur, rnd, y = 40.0, random.Random(3), 0.0
    out = []
    for i in range(int(dur * SR)):
        t = i / SR
        lfo = 0.6 + 0.4 * math.sin(2 * math.pi * t / dur * 4)
        s = 0.5 * math.sin(2 * math.pi * 55 * t) + 0.3 * math.sin(2 * math.pi * 82.4 * t + math.sin(t * 0.7))
        s += 0.15 * math.sin(2 * math.pi * 110.6 * t) * math.sin(2 * math.pi * t / dur * 2) ** 2
        y += 0.02 * ((rnd.random() * 2 - 1) - y)
        out.append((s * lfo + 2.5 * y) * min(1.0, t / 2, (dur - t) / 2))
    peak = max(abs(s) for s in out)
    with wave.open(dst, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(20000 * s / peak)) for s in out))
    print("  đã tạo nhạc nền tạm public/music/tam-linh.wav")


def make_paper():
    dst = os.path.join(PUB, "textures", "paper.png")
    if os.path.exists(dst):
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    ff = shutil.which("ffmpeg")
    if not ff:
        try:
            import imageio_ffmpeg
            ff = imageio_ffmpeg.get_ffmpeg_exe()
        except ImportError:
            print("  (bỏ qua texture giấy: chưa có ffmpeg)")
            return
    subprocess.run([ff, "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0xf3e7c9:s=1080x1920",
                    "-vf", "noise=alls=28:allf=u,boxblur=1", "-frames:v", "1", dst], check=True)


def main():
    print("Font…")
    for name, path in FONTS.items():
        get(GF + urllib.parse.quote(path), os.path.join(PUB, "fonts", name))
    print("Hiệu ứng âm thanh…")
    make_sfx()
    make_music()
    make_paper()
    if "--maps" in sys.argv:
        print("Bản đồ Natural Earth (khoảng 35 MB)…")
        nd = os.path.join(ROOT, "data", "natural-earth")
        get(NE + "ne_10m_land.geojson", os.path.join(nd, "ne_10m_land.geojson"))
        get(NE + "ne_10m_admin_0_countries.geojson", os.path.join(nd, "ne_10m_admin_0_countries.geojson"))
        os.makedirs(os.path.join(PUB, "geo"), exist_ok=True)
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "geo_world.py"),
                        os.path.join(nd, "ne_10m_land.geojson"), "eurasia", "10", "155", "0", "1176.13",
                        "karakorum=102.80,47.20", "onon=110.51,48.80", "zhongdu=116.40,39.90",
                        "samarkand=66.97,39.66", "urgench=60.60,42.30", "sudak=34.97,44.85", "kalka=37.50,47.50",
                        "xian=108.90,34.30", "constantinople=28.98,41.00", "tabriz=46.30,38.10",
                        "kiev=30.50,50.45", "baghdad=44.40,33.30"], check=True)
    print("Xong.")


if __name__ == "__main__":
    main()
`````

<!-- FILE: tools/geo_world.py -->
`````python
"""Bản đồ vùng bất kỳ (Natural Earth land) → toạ độ pixel Mercator, cho video motion.

  python3 tools/geo_world.py <ne_10m_land.geojson> <tên> <lon0> <lon1> <lat_ref> <y_ref> [tên=lon,lat ...]

- Khung ngang 1080px phủ kinh độ lon0..lon1; vĩ độ lat_ref nằm ở y = y_ref.
- Xuất public/geo/<tên>.json: land (đường SVG), proj (tham số để TS tính lại), places (toạ độ pixel các điểm).
- Đường bờ được rút gọn theo 0.8px ở tỉ lệ gốc (đủ mịn khi zoom ~5x).
"""
import json
import math
import os
import sys

W = 1080


def main():
    src, name = sys.argv[1], sys.argv[2]
    lon0, lon1, lat_ref, y_ref = map(float, sys.argv[3:7])
    places_in = dict(a.split("=") for a in sys.argv[7:])
    K = W / (lon1 - lon0)
    R = K * 180 / math.pi

    def merc(lat):
        lat = max(-85, min(85, lat))
        return R * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))

    Y0 = merc(lat_ref) + y_ref

    def proj(lon, lat):
        return (lon - lon0) * K, Y0 - merc(lat)

    d = json.load(open(src, encoding="utf-8"))
    parts = []
    margin = 15
    for f in d["features"]:
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            for ring in poly:
                xs = [c[0] for c in ring]
                ys = [c[1] for c in ring]
                if max(xs) < lon0 - margin or min(xs) > lon1 + margin or max(ys) < -60 or min(ys) > 80:
                    continue
                pts = [proj(*c) for c in ring]
                out = [pts[0]]
                for p in pts[1:]:
                    if abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1]) >= 0.8:
                        out.append(p)
                bw = max(p[0] for p in out) - min(p[0] for p in out)
                bh = max(p[1] for p in out) - min(p[1] for p in out)
                if len(out) < 3 or bw + bh < 3:
                    continue
                parts.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in out) + "Z")
    places = {}
    for k, v in places_in.items():
        lon, lat = map(float, v.split(","))
        places[k] = [round(c, 1) for c in proj(lon, lat)]
    out = {"land": "".join(parts), "proj": {"lon0": lon0, "K": K, "R": R, "Y0": Y0}, "places": places}
    dst = os.path.join(os.path.dirname(__file__), "..", "public", "geo", f"{name}.json")
    json.dump(out, open(dst, "w"), separators=(",", ":"))
    print(f"{len(parts)} vòng, {os.path.getsize(dst) // 1024} KB → {dst}")
    for k, v in places.items():
        print(f"  {k:10} {v}")


if __name__ == "__main__":
    main()
`````

<!-- FILE: tools/geo_countries.py -->
`````python
"""Bản đồ thế giới theo từng nước (Natural Earth admin_0_countries) → toạ độ pixel Mercator + dữ liệu quả địa cầu.

  python3 tools/geo_countries.py <ne_10m_admin_0_countries.geojson> <tên> <lon0> <lon1> <width> <lat_ref> <y_ref> <MÃ,MÃ,...>

- Khung bản đồ rộng `width` px phủ kinh độ lon0..lon1 (camera sẽ zoom); vĩ độ lat_ref nằm ở y = y_ref.
- Xuất public/geo/<tên>.json:
    land       đường SVG toàn bộ đất liền (vẽ nền),
    countries  {ADM0_A3: đường SVG} cho các mã được liệt kê (để tô màu theo thời kỳ),
    centers    {ADM0_A3: [x, y]} tâm khung bao của vòng lớn nhất,
    globe      {ADM0_A3 hoặc "_": [[[lon,lat],...], ...]} toạ độ địa lý rút gọn (~0.5°) cho quả địa cầu d3-geo,
    proj       tham số để TS tính lại phép chiếu.
"""
import json
import math
import os
import sys


def main():
    src, name = sys.argv[1], sys.argv[2]
    lon0, lon1, width, lat_ref, y_ref = map(float, sys.argv[3:8])
    codes = set(sys.argv[8].split(","))
    K = width / (lon1 - lon0)
    R = K * 180 / math.pi

    def merc(lat):
        lat = max(-85, min(85, lat))
        return R * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))

    Y0 = merc(lat_ref) + y_ref

    def proj(lon, lat):
        return (lon - lon0) * K, Y0 - merc(lat)

    def simplify(pts, tol):
        out = [pts[0]]
        for p in pts[1:]:
            if abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1]) >= tol:
                out.append(p)
        return out

    d = json.load(open(src, encoding="utf-8"))
    land, countries, centers, globe = [], {}, {}, {}
    for f in d["features"]:
        code = f["properties"]["ADM0_A3"]
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        parts, best = [], None
        for poly in polys:
            ring = poly[0]  # bỏ lỗ (hồ) cho gọn
            if max(c[1] for c in ring) < -60:
                continue  # Nam Cực
            if max(c[0] for c in ring) < lon0 - 15 or min(c[0] for c in ring) > lon1 + 15:
                continue  # ngoài khung
            pts = simplify([proj(*c[:2]) for c in ring], float(os.environ.get("GEO_TOL", "1.3")))
            bw = max(p[0] for p in pts) - min(p[0] for p in pts)
            bh = max(p[1] for p in pts) - min(p[1] for p in pts)
            if len(pts) < 3 or bw + bh < 2.5:
                continue
            parts.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
            if best is None or bw * bh > best[0]:
                best = (bw * bh, (min(p[0] for p in pts) + bw / 2, min(p[1] for p in pts) + bh / 2))
            # quả địa cầu: chỉ giữ đảo/vùng đủ lớn
            gp = simplify([tuple(c[:2]) for c in ring], 0.6)
            if len(gp) >= 4:
                lons = [p[0] for p in gp]
                lats = [p[1] for p in gp]
                if (max(lons) - min(lons)) + (max(lats) - min(lats)) > 1.2:
                    if gp[0] != gp[-1]:
                        gp.append(gp[0])
                    key = code if code in codes else "_"
                    globe.setdefault(key, []).append([[round(a, 2), round(b, 2)] for a, b in gp])
        land.extend(parts)
        if code in codes and parts:
            countries[code] = "".join(parts)
            centers[code] = [round(c, 1) for c in best[1]]
    missing = codes - set(countries)
    out = {"land": "".join(land), "countries": countries, "centers": centers, "globe": globe,
           "proj": {"lon0": lon0, "K": K, "R": R, "Y0": Y0}}
    dst = os.path.join(os.path.dirname(__file__), "..", "public", "geo", f"{name}.json")
    json.dump(out, open(dst, "w"), separators=(",", ":"))
    print(f"{len(land)} vòng, {len(countries)} nước, {os.path.getsize(dst) // 1024} KB → {dst}")
    print(f"  land {len(out['land']) // 1024} KB, globe {len(json.dumps(globe)) // 1024} KB")
    if missing:
        print("  THIẾU:", sorted(missing))


if __name__ == "__main__":
    main()
`````

<!-- FILE: src/lib/kit.tsx -->
`````tsx
// Bộ thành phần dùng chung cho video motion-graphics kiểu "bản đồ cổ".
import React from "react";
import { loadFont } from "@remotion/fonts";
import { Easing, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

// ---------- font ----------
const fonts = [
  ["Be Vietnam Pro", "BeVietnamPro-SemiBold.ttf", "600"],
  ["Be Vietnam Pro", "BeVietnamPro-Bold.ttf", "700"],
  ["Be Vietnam Pro", "BeVietnamPro-ExtraBold.ttf", "800"],
  ["Be Vietnam Pro", "BeVietnamPro-Black.ttf", "900"],
  ["Playfair Display", "PlayfairDisplay.ttf", "400 900"],
  ["Baloo 2", "Baloo2-VF.ttf", "400 800"],
] as const;
for (const [family, file, weight] of fonts) {
  loadFont({ family, url: staticFile(`fonts/${file}`), weight });
}
export const SANS = "'Be Vietnam Pro', sans-serif";
export const SERIF = "'Playfair Display', serif";

// ---------- bảng màu ----------
export const C = {
  sea: "#4d6577",
  seaDeep: "#3c5263",
  land: "#c9b58d",
  landEdge: "#8f7a55",
  vn: "#dccaa0",
  vnEdge: "#6b4f32",
  red: "#b5412f",
  redDark: "#7d2a1f",
  cream: "#fbf3df",
  ink: "#2b1d12",
  gold: "#ffd35a",
};

// ---------- thời gian ----------
export type Beat = { id: string; text: string; start: number; dur: number };
export type Cue = { start: number; end: number; text: string };
export type Timeline = { duration: number; beats: Beat[]; cues: Cue[] };

export const makeT = (tl: Timeline) => {
  const beat = (id: string) => {
    const b = tl.beats.find((x) => x.id === id);
    if (!b) throw new Error(`no beat ${id}`);
    return b;
  };
  return {
    start: (id: string, off = 0) => beat(id).start + off,
    end: (id: string, off = 0) => beat(id).start + beat(id).dur + off,
    /** mốc bắt đầu của cụm phụ đề đầu tiên chứa `s` (sau mốc `after`) */
    cue: (s: string, after = 0) => {
      const c = tl.cues.find((x) => x.start >= after - 0.01 && x.text.includes(s));
      if (!c) throw new Error(`no cue "${s}"`);
      return c.start;
    },
  };
};

export const useTime = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return frame / fps;
};

const EASE = Easing.bezier(0.45, 0, 0.2, 1);

/** nội suy theo các mốc thời gian (giây), có easing */
export const kf = (t: number, times: number[], values: number[], ease = EASE) =>
  interpolate(t, times, values, { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });

export const fadeWindow = (t: number, a: number, b: number, f = 0.25) =>
  Math.min(kf(t, [a, a + f], [0, 1]), kf(t, [b - f, b], [1, 0]));

/** lò xo bật lên bắt đầu từ mốc `at` (giây) */
export const usePop = (at: number, damping = 12) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: frame - Math.round(at * fps), fps, config: { damping, stiffness: 170, mass: 0.7 } });
};

export const fmt = (n: number) => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".");

// ---------- camera ----------
export type Cam = { x: number; y: number; s: number };
export const SCREEN_CX = 540;
export const SCREEN_CY = 875;
export const camTransform = (c: Cam) =>
  `translate(${SCREEN_CX}px, ${SCREEN_CY}px) scale(${c.s}) translate(${-c.x}px, ${-c.y}px)`;
export const toScreen = (c: Cam, x: number, y: number) => [
  (x - c.x) * c.s + SCREEN_CX,
  (y - c.y) * c.s + SCREEN_CY,
];
export const lerpCam = (t: number, keys: [number, Cam][]) => {
  const times = keys.map((k) => k[0]);
  return {
    x: kf(t, times, keys.map((k) => k[1].x)),
    y: kf(t, times, keys.map((k) => k[1].y)),
    s: kf(t, times, keys.map((k) => k[1].s)),
  };
};

// ---------- Mercator (khớp tools/geo.py) ----------
const K = 1080 / (114.5 - 101.0);
const R = (K * 180) / Math.PI;
const merc = (lat: number) => R * Math.log(Math.tan(Math.PI / 4 + (lat * Math.PI) / 360));
const Y0 = merc(23.4) + 300;
export const latY = (lat: number) => Y0 - merc(lat);

// ---------- nền giấy ----------
export const Paper: React.FC<{ opacity?: number }> = ({ opacity = 0.32 }) => (
  <>
    <img
      src={staticFile("textures/paper.png")}
      style={{ position: "absolute", inset: 0, width: "100%", height: "100%", mixBlendMode: "multiply", opacity }}
    />
    <div
      style={{
        position: "absolute",
        inset: 0,
        background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(30,18,8,0.45) 100%)",
      }}
    />
  </>
);

// ---------- chữ ----------
const outline = (w: number, color: string) => ({
  WebkitTextStroke: `${w}px ${color}`,
  paintOrder: "stroke fill" as const,
});

/** Băng rôn đỏ nhỏ phía trên (tên phần) */
export const Ribbon: React.FC<{ text: string; at: number; until: number; y?: number }> = ({ text, at, until, y = 96 }) => {
  const t = useTime();
  const p = usePop(at, 14);
  const o = fadeWindow(t, at, until, 0.2);
  return (
    <div
      style={{
        position: "absolute",
        top: y,
        left: 0,
        right: 0,
        display: "flex",
        justifyContent: "center",
        opacity: o,
        transform: `scaleX(${0.6 + 0.4 * p})`,
      }}
    >
      <div
        style={{
          background: C.red,
          color: C.cream,
          fontFamily: SANS,
          fontWeight: 800,
          fontSize: 27,
          letterSpacing: 4,
          padding: "10px 46px",
          clipPath: "polygon(0 0, 100% 0, 96% 50%, 100% 100%, 0 100%, 4% 50%)",
          boxShadow: "0 4px 0 rgba(0,0,0,0.25)",
        }}
      >
        {text}
      </div>
    </div>
  );
};

/** Số to kiểu serif cổ, có viền đậm */
export const BigText: React.FC<{ text: string; y: number; size?: number; color?: string; opacity?: number; scale?: number }> = ({
  text,
  y,
  size = 124,
  color = C.cream,
  opacity = 1,
  scale = 1,
}) => (
  <div
    style={{
      position: "absolute",
      top: y,
      left: 0,
      right: 0,
      textAlign: "center",
      fontFamily: SERIF,
      fontWeight: 800,
      fontSize: size,
      lineHeight: 1,
      color,
      opacity,
      transform: `scale(${scale})`,
      fontVariantNumeric: "lining-nums",
      ...outline(size / 9, C.ink),
      textShadow: `0 ${size / 18}px 0 rgba(43,29,18,0.55)`,
    }}
  >
    {text}
  </div>
);

export const SmallCaps: React.FC<{ text: string; y: number; opacity?: number; size?: number; color?: string }> = ({
  text,
  y,
  opacity = 1,
  size = 26,
  color = C.cream,
}) => (
  <div
    style={{
      position: "absolute",
      top: y,
      left: 0,
      right: 0,
      textAlign: "center",
      fontFamily: SANS,
      fontWeight: 800,
      fontSize: size,
      letterSpacing: size * 0.22,
      color,
      opacity,
      ...outline(size / 5, C.ink),
    }}
  >
    {text}
  </div>
);

/** Phụ đề: cụm ngắn, số tô vàng, bật nhẹ khi đổi cụm */
export const Captions: React.FC<{ cues: Cue[]; y?: number }> = ({ cues, y = 1408 }) => {
  const t = useTime();
  const { fps } = useVideoConfig();
  const frame = useCurrentFrame();
  const cue = cues.find((c) => t >= c.start && t < c.end);
  if (!cue) return null;
  const p = spring({ frame: frame - Math.round(cue.start * fps), fps, config: { damping: 14, stiffness: 260 } });
  return (
    <div
      style={{
        position: "absolute",
        top: y,
        left: 50,
        right: 50,
        textAlign: "center",
        fontFamily: SANS,
        fontWeight: 800,
        fontSize: 64,
        lineHeight: 1.15,
        color: "#fff",
        transform: `scale(${0.88 + 0.12 * p})`,
        ...outline(12, C.ink),
        textShadow: "0 6px 14px rgba(0,0,0,0.45)",
      }}
    >
      {cue.text.split(" ").map((w, i) => (
        <span key={i} style={{ color: /\d/.test(w) ? C.gold : "#fff" }}>
          {(i ? " " : "") + w}
        </span>
      ))}
    </div>
  );
};

/** Nhãn địa danh kiểu thẻ giấy */
export const PlaceLabel: React.FC<{ text: string; x: number; y: number; at: number; until: number; big?: boolean }> = ({
  text,
  x,
  y,
  at,
  until,
  big,
}) => {
  const t = useTime();
  const p = usePop(at);
  const o = fadeWindow(t, at, until, 0.2);
  if (o <= 0) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        transform: `translate(-50%, -50%) scale(${p})`,
        opacity: o,
        fontFamily: big ? SERIF : SANS,
        fontWeight: big ? 800 : 800,
        fontSize: big ? 58 : 24,
        letterSpacing: big ? 12 : 3,
        whiteSpace: "nowrap",
        ...(big
          ? { color: C.cream, ...outline(9, C.ink), textShadow: "0 5px 0 rgba(43,29,18,0.5)" }
          : {
              color: C.ink,
              background: C.cream,
              padding: "6px 14px",
              border: `3px solid ${C.ink}`,
              borderRadius: 6,
              boxShadow: "0 4px 0 rgba(0,0,0,0.3)",
            }),
      }}
    >
      {text}
    </div>
  );
};

/** Viền trắng + bóng đổ kiểu sticker cho SVG/ảnh */
export const STICKER_FILTER =
  "drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 12px 14px rgba(0,0,0,0.4))";
`````

<!-- FILE: src/lib/scene.tsx -->
`````tsx
// Hàm & thành phần dùng chung cho mọi video (tránh chép lại trong từng file).
import React from "react";
import { Audio, Sequence, staticFile } from "remotion";
import { C, SANS, Timeline, kf, makeT, usePop, useTime } from "./kit";
import { LOOKS, Person, Sticker, Expr } from "./people";

/** lò xo thuần — dùng được trong điều kiện */
export const pop = (t: number, at: number) => {
  const k = t - at;
  if (k <= 0) return 0;
  return 1 - Math.exp(-k * 9) * Math.cos(k * 14);
};
/** rung màn hình tắt dần (px) — dùng cho cú "đập" ở từ khoá của hook */
export const shake = (t: number, at: number, amp = 16, dur = 0.45) => {
  const k = t - at;
  if (k <= 0 || k > dur) return 0;
  return Math.sin(k * 70) * amp * (1 - k / dur);
};
export const idle = (t: number, seed: number, amp = 1.5) => Math.sin(t * 2.2 + seed * 1.7) * amp;

/** T + cueOr: mốc theo phụ đề, không tìm thấy thì lùi về đầu beat + off (render không bao giờ lỗi) */
export const timing = (tl: Timeline) => {
  const T = makeT(tl);
  const cueOr = (s: string, beat: string, off = 0.3) => {
    try {
      return T.cue(s, T.start(beat));
    } catch {
      return T.start(beat, off);
    }
  };
  return { T, cueOr };
};

export const Sfx: React.FC<{ at: number; src: string; volume?: number; dur?: number }> = ({ at, src, volume = 0.5, dur = 90 }) => (
  <Sequence from={Math.max(0, Math.round(at * 30))} durationInFrames={dur} layout="none">
    <Audio src={staticFile(`sfx/${src}.wav`)} volume={volume} />
  </Sequence>
);

export const Svg: React.FC<{ children: React.ReactNode; opacity?: number }> = ({ children, opacity = 1 }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, overflow: "visible", opacity }}>
    {children}
  </svg>
);

/** tiêu đề phía trên (y≈150, hỗ trợ \n) */
export const Head: React.FC<{ text: string; at: number; color?: string; size?: number; top?: number }> = ({ text, at, color = C.gold, size = 60, top = 150 }) => {
  const t = useTime();
  if (t < at) return null;
  return (
    <div style={{ position: "absolute", top, left: 40, right: 40, textAlign: "center", whiteSpace: "pre-line", transform: `scale(${pop(t, at)})`, fontFamily: SANS, fontWeight: 900, fontSize: size, lineHeight: 1.12, color, WebkitTextStroke: `11px ${C.ink}`, paintOrder: "stroke fill" }}>
      {text}
    </div>
  );
};

/** nhân vật đứng (chân ở y), bật lên lúc at, biến mất lúc until */
export const Stand: React.FC<{ x: number; y?: number; at: number; until: number; look: keyof typeof LOOKS; expr?: Expr; armR?: number; armL?: number; flip?: boolean; scale?: number; seed?: number }> = ({
  x, y = 1335, at, until, look, expr = "neutral", armR, armL, flip, scale = 1.3, seed = 0,
}) => {
  const t = useTime();
  const p = usePop(at, 11);
  if (t < at || t > until) return null;
  const out = kf(t, [until - 0.25, until], [1, 0]);
  return (
    <Sticker x={x} y={y} scale={scale * p * out} rotate={idle(t, seed)} flip={flip}>
      <Person look={LOOKS[look]} expr={expr} armR={armR} armL={armL} />
    </Sticker>
  );
};

/** dòng nguồn ở cuối video */
export const Sources: React.FC<{ text: string; at: number; dark?: boolean }> = ({ text, at, dark }) => {
  const t = useTime();
  return (
    <div style={{ position: "absolute", top: 1600, left: 60, right: 60, textAlign: "center", fontFamily: SANS, fontWeight: 600, fontSize: 19, color: dark ? C.ink : C.cream, opacity: 0.8 * kf(t, [at, at + 0.4], [0, 1]), textShadow: dark ? "none" : "0 2px 4px rgba(0,0,0,0.8)" }}>
      Nguồn: {text}
    </div>
  );
};
`````

<!-- FILE: src/lib/people.tsx -->
`````tsx
// Nhân vật & đồ vật vẽ bằng SVG, kiểu sticker cắt dán (viền trắng, bóng đổ).
// Toạ độ: chân nhân vật ở (0,0), cao ~210 đơn vị. Tay xoay quanh vai (góc độ, + là theo chiều kim đồng hồ).
import React from "react";
import { C, STICKER_FILTER } from "./kit";

const INK = C.ink;
const SW = 4;

export type Expr = "happy" | "neutral" | "worried" | "angry" | "shout" | "smile";

export type PersonLook = {
  skin: string;
  hair: string;
  hairStyle: "long" | "short" | "bangs" | "veil" | "curly" | "none";
  top: string;
  sleeve?: string;
  legs?: string;
  dress?: boolean;
  stripes?: string;
  trim?: boolean; // viền lông chồn (hoàng gia)
  cape?: string;
  belt?: string;
  hat?: "beret" | "crown" | "cap" | "headband" | "tricorn" | "flatcap" | "tophat" | "furhat" | "helmet" | "turban" | "galea" | "laurel" | "stahlhelm" | "kepi" | "bicorne" | "shako" | "nonla" | "none";
  hatColor?: string;
  beard?: string;
  necklace?: boolean;
  ruff?: boolean; // cổ áo xếp ly kiểu Tudor
  straps?: string; // dây đeo chéo (lính)
  pearls?: boolean;
};

export const LOOKS: Record<string, PersonLook> = {
  columbus: {
    skin: "#f1c9a1", hair: "#d8d2c4", hairStyle: "long", top: "#2f5d50", legs: "#3b2a20",
    belt: "#6b4a2a", hat: "beret", hatColor: "#1f1f24", cape: "#a8322a",
  },
  king: {
    skin: "#f0c59b", hair: "#6b4a2a", hairStyle: "short", top: "#b5412f", legs: "#3b2a20",
    trim: true, cape: "#7d2a1f", hat: "crown", beard: "#6b4a2a",
  },
  queen: {
    skin: "#f4d0ab", hair: "#9a6a3a", hairStyle: "veil", top: "#4b4f8f", dress: true, trim: true,
    cape: "#7d2a1f", hat: "crown",
  },
  sailor1: {
    skin: "#e8b98c", hair: "#3b2a20", hairStyle: "short", top: "#f3ead8", stripes: "#3c6ea0", legs: "#7a6a52",
    hat: "cap", hatColor: "#b5412f", sleeve: "#f3ead8",
  },
  sailor2: {
    skin: "#d9a57a", hair: "#2a1d14", hairStyle: "short", top: "#f3ead8", stripes: "#b5412f", legs: "#5b5a6a",
    hat: "none", beard: "#2a1d14", sleeve: "#f3ead8",
  },
  sailor3: {
    skin: "#f0c59b", hair: "#a0522d", hairStyle: "short", top: "#c9a46a", legs: "#4a3b2a", hat: "cap",
    hatColor: "#3c6ea0", sleeve: "#c9a46a",
  },
  elizabeth: {
    skin: "#f8e6d4", hair: "#c4562c", hairStyle: "curly", top: "#3b2f63", sleeve: "#3b2f63", dress: true,
    hat: "crown", ruff: true, pearls: true, cape: "#a8322a",
  },
  redcoat: {
    skin: "#efc39a", hair: "#f1ede4", hairStyle: "short", top: "#c0392b", sleeve: "#c0392b", legs: "#f3ead8",
    straps: "#f6f1e6", hat: "tricorn", hatColor: "#1f1f24",
  },
  sepoy: {
    skin: "#a8703f", hair: "#16110d", hairStyle: "short", top: "#c0392b", sleeve: "#c0392b", legs: "#f3ead8",
    straps: "#f6f1e6", hat: "headband", hatColor: "#f3ead8", beard: "#16110d",
  },
  merchant: {
    skin: "#f1c9a1", hair: "#5a3a22", hairStyle: "short", top: "#2b2b38", legs: "#4a3b2a", belt: "#8a6a3a",
    hat: "tophat", hatColor: "#1f1f24", beard: "#5a3a22",
  },
  worker: {
    skin: "#e8b98c", hair: "#3b2a20", hairStyle: "short", top: "#7a6650", sleeve: "#f0e6d2", legs: "#3e3a40",
    hat: "flatcap", hatColor: "#5b5a62", belt: "#3b2a20",
  },
  genghis: {
    skin: "#e2ae7e", hair: "#2a1d14", hairStyle: "short", top: "#2f4f8a", sleeve: "#2f4f8a", legs: "#3b2a20",
    belt: "#e8b931", hat: "furhat", hatColor: "#b5412f", beard: "#2a1d14", cape: "#7d5a3a",
  },
  temujin: {
    skin: "#e8b98c", hair: "#2a1d14", hairStyle: "short", top: "#8a6a4a", sleeve: "#8a6a4a", legs: "#4a3b2a",
    belt: "#5b3a1e", hat: "furhat", hatColor: "#6b4a2a",
  },
  hoelun: {
    skin: "#e2ae7e", hair: "#2a1d14", hairStyle: "veil", top: "#6a3a5a", sleeve: "#6a3a5a", dress: true,
    belt: "#5b3a1e",
  },
  warrior1: {
    skin: "#d9a57a", hair: "#2a1d14", hairStyle: "short", top: "#6b4a2a", sleeve: "#6b4a2a", legs: "#3b2a20",
    belt: "#b5412f", hat: "helmet", hatColor: "#8a8f96", beard: "#2a1d14",
  },
  warrior2: {
    skin: "#e2ae7e", hair: "#2a1d14", hairStyle: "short", top: "#3c5a6a", sleeve: "#3c5a6a", legs: "#3b2a20",
    belt: "#e8b931", hat: "furhat", hatColor: "#3b2a20",
  },
  trader: {
    skin: "#c98f5e", hair: "#2a1d14", hairStyle: "short", top: "#2e7a6a", sleeve: "#2e7a6a", legs: "#5b4a3a",
    belt: "#e8b931", hat: "turban", hatColor: "#f3ead8", beard: "#2a1d14",
  },
  legionary: {
    skin: "#e2ae7e", hair: "#3b2a20", hairStyle: "short", top: "#9aa0a6", stripes: "#6b7178", sleeve: "#b5412f",
    legs: "#e2ae7e", belt: "#6b4a2a", hat: "galea", hatColor: "#b8bec4",
  },
  militia: {
    skin: "#e2ae7e", hair: "#3b2a20", hairStyle: "short", top: "#c9a46a", sleeve: "#c9a46a", legs: "#e2ae7e",
    belt: "#6b4a2a", hat: "galea", hatColor: "#b8873a",
  },
  senator: {
    skin: "#efc39a", hair: "#9a9a9a", hairStyle: "short", top: "#f6f1e6", sleeve: "#f6f1e6", dress: true,
    cape: "#7d2a5a", hat: "laurel",
  },
  gaul: {
    skin: "#f1c9a1", hair: "#d9a441", hairStyle: "long", top: "#3c7a4a", stripes: "#b5412f", sleeve: "#3c7a4a",
    legs: "#7a5a3a", beard: "#d9a441",
  },
  greek: {
    skin: "#e8b98c", hair: "#5a5a5a", hairStyle: "short", top: "#3c6ea0", sleeve: "#3c6ea0", dress: true,
    beard: "#5a5a5a",
  },
  egyptian: {
    skin: "#b9774a", hair: "#16110d", hairStyle: "bangs", top: "#f3ead8", sleeve: "#b9774a", legs: "#b9774a",
    hat: "headband", hatColor: "#e8b931", necklace: true,
  },
  carthaginian: {
    skin: "#c98f5e", hair: "#16110d", hairStyle: "short", top: "#5a3a7a", sleeve: "#5a3a7a", legs: "#4a3b2a",
    belt: "#e8b931", beard: "#16110d", hat: "turban", hatColor: "#e8d9b0",
  },
  dutchman: {
    skin: "#f1c9a1", hair: "#a0522d", hairStyle: "long", top: "#1f1f24", sleeve: "#1f1f24", legs: "#1f1f24",
    ruff: true, hat: "tophat", hatColor: "#1f1f24", beard: "#a0522d",
  },
  dutchwoman: {
    skin: "#f4d0ab", hair: "#9a6a3a", hairStyle: "veil", top: "#2b2b38", sleeve: "#2b2b38", dress: true, ruff: true,
  },
  alexander: {
    skin: "#f1c9a1", hair: "#b8823a", hairStyle: "curly", top: "#c9a046", sleeve: "#f3ead8", legs: "#f1c9a1",
    belt: "#7a4a26", cape: "#b5412f",
  },
  alexanderPersian: {
    skin: "#f1c9a1", hair: "#b8823a", hairStyle: "curly", top: "#6a3a8a", sleeve: "#6a3a8a", legs: "#f1c9a1",
    belt: "#e8b931", cape: "#b5412f", hat: "headband", hatColor: "#f6f1e6",
  },
  phalangite: {
    skin: "#e2ae7e", hair: "#3b2a20", hairStyle: "short", top: "#c9a046", sleeve: "#f3ead8", legs: "#e2ae7e",
    belt: "#7a4a26", hat: "galea", hatColor: "#c9a046", beard: "#3b2a20",
  },
  darius: {
    skin: "#d9a57a", hair: "#16110d", hairStyle: "short", top: "#5a2a7a", sleeve: "#5a2a7a", dress: true, trim: true,
    cape: "#e8b931", hat: "crown", beard: "#16110d",
  },
  persianwoman: {
    skin: "#e2ae7e", hair: "#16110d", hairStyle: "veil", top: "#c0392b", sleeve: "#c0392b", dress: true, necklace: true,
  },
  veteran: {
    skin: "#e8c4a0", hair: "#5a4a3a", hairStyle: "short", top: "#6b7560", sleeve: "#6b7560", legs: "#4a5040",
    belt: "#3b2a20", hat: "stahlhelm", hatColor: "#5a6050",
  },
  jobless: {
    skin: "#e8c4a0", hair: "#5a4a3a", hairStyle: "short", top: "#5a5a62", sleeve: "#5a5a62", legs: "#3e3a40",
    hat: "flatcap", hatColor: "#4a4a52",
  },
  joblessW: {
    skin: "#f1d0b0", hair: "#7a5a3a", hairStyle: "veil", top: "#6a5a6a", sleeve: "#6a5a6a", dress: true,
  },
  brownshirt: {
    skin: "#e8c4a0", hair: "#5a4a3a", hairStyle: "short", top: "#8a6a3a", sleeve: "#8a6a3a", legs: "#3b2a20",
    belt: "#2a1d14", straps: "#2a1d14", hat: "kepi", hatColor: "#8a6a3a",
  },
  napoleon: {
    skin: "#f1c9a1", hair: "#3b2a20", hairStyle: "short", top: "#2a3a6a", sleeve: "#2a3a6a", legs: "#f3ead8",
    belt: "#f3ead8", hat: "bicorne", hatColor: "#1f1f24", trim: false,
  },
  frenchSoldier: {
    skin: "#efc39a", hair: "#5a3a22", hairStyle: "short", top: "#2f4f9a", sleeve: "#2f4f9a", legs: "#f3ead8",
    straps: "#f6f1e6", hat: "shako", hatColor: "#1f1f24",
  },
  russianSoldier: {
    skin: "#efc39a", hair: "#7a5a3a", hairStyle: "short", top: "#2f5a3a", sleeve: "#2f5a3a", legs: "#3b3a30",
    belt: "#f3ead8", hat: "shako", hatColor: "#2a2a30", beard: "#7a5a3a",
  },
  tranHungDao: {
    skin: "#e2ae7e", hair: "#16110d", hairStyle: "short", top: "#a8322a", sleeve: "#a8322a", legs: "#3b2a20",
    belt: "#e8b931", cape: "#e8b931", hat: "helmet", hatColor: "#c9a046", beard: "#16110d",
  },
  linhTran: {
    skin: "#d9a57a", hair: "#16110d", hairStyle: "short", top: "#7a5a3a", sleeve: "#7a5a3a", legs: "#3b2a20",
    belt: "#a8322a", hat: "nonla", hatColor: "#e2c88e",
  },
  lord: {
    skin: "#f0c59b", hair: "#6b4a2a", hairStyle: "short", top: "#5a2a6a", sleeve: "#5a2a6a", legs: "#3b2a20",
    trim: true, cape: "#7d2a1f", hat: "beret", hatColor: "#3b2a20", beard: "#6b4a2a",
  },
  terracotta: {
    skin: "#b8916a", hair: "#8a6a4a", hairStyle: "short", top: "#a8825a", sleeve: "#a8825a", legs: "#9a7650",
    belt: "#8a6a4a", stripes: "#9a7650",
  },
  farmer: {
    skin: "#d9a57a", hair: "#16110d", hairStyle: "short", top: "#4a6a8a", sleeve: "#4a6a8a", legs: "#3b3a40",
    hat: "nonla", hatColor: "#e2c88e",
  },
  // --- người Việt hiện đại (series Tiền trong túi bạn) ---
  lan: {
    skin: "#f1d0b0", hair: "#1a120c", hairStyle: "long", top: "#d9576a", sleeve: "#d9576a", legs: "#2f3a5a",
  },
  cook: {
    skin: "#e8b98c", hair: "#1a120c", hairStyle: "short", top: "#fbf3df", sleeve: "#fbf3df", legs: "#3e3a40",
    hat: "cap", hatColor: "#fbf3df",
  },
  grandma: {
    skin: "#ecc8a8", hair: "#d8d4cc", hairStyle: "bangs", top: "#6a5a8a", sleeve: "#6a5a8a", dress: true,
  },
  youth: {
    skin: "#f1c9a1", hair: "#1a120c", hairStyle: "bangs", top: "#3c8a6e", sleeve: "#3c8a6e", legs: "#2f3a5a",
  },
  hoa: {
    skin: "#f1d0b0", hair: "#1a120c", hairStyle: "long", top: "#5a8ac8", sleeve: "#5a8ac8", legs: "#2f3a5a",
    hat: "cap", hatColor: "#fbf3df",
  },
  hung: {
    skin: "#e8b98c", hair: "#1a120c", hairStyle: "short", top: "#3c6ea0", sleeve: "#3c6ea0", legs: "#3e3a40",
  },
  taino1: {
    skin: "#b9774a", hair: "#16110d", hairStyle: "bangs", top: "#b9774a", legs: "#b9774a", belt: "#d8b26e",
    hat: "headband", hatColor: "#c0392b", necklace: true, sleeve: "#b9774a",
  },
  taino2: {
    skin: "#a96a40", hair: "#16110d", hairStyle: "bangs", top: "#a96a40", legs: "#a96a40", belt: "#e2c27f",
    hat: "none", necklace: true, sleeve: "#a96a40",
  },
  taino3: {
    skin: "#c08050", hair: "#16110d", hairStyle: "bangs", top: "#c08050", legs: "#c08050", belt: "#cfa25e",
    hat: "headband", hatColor: "#2e8b57", sleeve: "#c08050",
  },
};

const Face: React.FC<{ expr: Expr; skin: string }> = ({ expr }) => {
  const brow = {
    happy: ["M-13,-170 Q-8,-174 -3,-170", "M3,-170 Q8,-174 13,-170"],
    smile: ["M-13,-170 Q-8,-173 -3,-170", "M3,-170 Q8,-173 13,-170"],
    neutral: ["M-13,-170 L-3,-170", "M3,-170 L13,-170"],
    worried: ["M-13,-169 L-3,-173", "M3,-173 L13,-169"],
    angry: ["M-13,-174 L-3,-169", "M3,-169 L13,-174"],
    shout: ["M-13,-173 Q-8,-177 -3,-173", "M3,-173 Q8,-177 13,-173"],
  }[expr];
  const mouth = {
    happy: <path d="M-9,-152 Q0,-142 9,-152 Z" fill="#7a2a1f" stroke={INK} strokeWidth={2.5} strokeLinejoin="round" />,
    smile: <path d="M-8,-151 Q0,-145 8,-151" fill="none" stroke={INK} strokeWidth={3} strokeLinecap="round" />,
    neutral: <path d="M-6,-149 L6,-149" stroke={INK} strokeWidth={3} strokeLinecap="round" />,
    worried: <path d="M-7,-147 Q0,-153 7,-147" fill="none" stroke={INK} strokeWidth={3} strokeLinecap="round" />,
    angry: <path d="M-8,-146 Q0,-153 8,-146 Z" fill="#7a2a1f" stroke={INK} strokeWidth={2.5} />,
    shout: <ellipse cx={0} cy={-148} rx={6} ry={8} fill="#7a2a1f" stroke={INK} strokeWidth={2.5} />,
  }[expr];
  return (
    <g>
      <ellipse cx={-8} cy={-162} rx={2.6} ry={3.2} fill={INK} />
      <ellipse cx={8} cy={-162} rx={2.6} ry={3.2} fill={INK} />
      <path d={brow[0]} stroke={INK} strokeWidth={3} fill="none" strokeLinecap="round" />
      <path d={brow[1]} stroke={INK} strokeWidth={3} fill="none" strokeLinecap="round" />
      <circle cx={-14} cy={-153} r={4} fill="#e0705a" opacity={0.3} />
      <circle cx={14} cy={-153} r={4} fill="#e0705a" opacity={0.3} />
      {mouth}
    </g>
  );
};

const Arm: React.FC<{ x: number; angle: number; color: string; skin: string }> = ({ x, angle, color, skin }) => (
  <g transform={`rotate(${angle}, ${x}, -124)`}>
    <rect x={x - 8.5} y={-128} width={17} height={50} rx={8.5} fill={color} stroke={INK} strokeWidth={SW} />
    <circle cx={x} cy={-74} r={8.5} fill={skin} stroke={INK} strokeWidth={3.5} />
  </g>
);

export const Person: React.FC<{
  look: PersonLook;
  expr?: Expr;
  armL?: number;
  armR?: number;
}> = ({ look: l, expr = "neutral", armL = 10, armR = -10 }) => {
  const sleeve = l.sleeve ?? l.top;
  const torso = l.dress
    ? "M-28,-130 Q0,-138 28,-130 L58,-4 Q0,6 -58,-4 Z"
    : "M-29,-130 Q0,-138 29,-130 L38,-50 Q0,-43 -38,-50 Z";
  const id = React.useId().replace(/:/g, "");
  return (
    <g>
      {l.cape && <path d="M-32,-128 L-54,-14 Q0,-4 54,-14 L32,-128 Z" fill={l.cape} stroke={INK} strokeWidth={SW} />}
      {l.hairStyle === "long" && (
        <path d="M-27,-176 Q-38,-140 -30,-120 L30,-120 Q38,-140 27,-176 Z" fill={l.hair} stroke={INK} strokeWidth={SW} />
      )}
      {l.hairStyle === "bangs" && (
        <path d="M-27,-178 Q-34,-140 -28,-126 L28,-126 Q34,-140 27,-178 Z" fill={l.hair} stroke={INK} strokeWidth={SW} />
      )}
      {l.hairStyle === "veil" && (
        <path d="M-32,-150 Q-36,-198 0,-198 Q36,-198 32,-150 L40,-112 L-40,-112 Z" fill="#f6f1e6" stroke={INK} strokeWidth={SW} />
      )}
      {!l.dress && (
        <g>
          <rect x={-19} y={-56} width={14} height={50} fill={l.legs ?? INK} stroke={INK} strokeWidth={SW} />
          <rect x={5} y={-56} width={14} height={50} fill={l.legs ?? INK} stroke={INK} strokeWidth={SW} />
          <ellipse cx={-14} cy={-5} rx={13} ry={6} fill="#1e1510" />
          <ellipse cx={14} cy={-5} rx={13} ry={6} fill="#1e1510" />
        </g>
      )}
      <Arm x={-30} angle={armL} color={sleeve} skin={l.skin} />
      <clipPath id={`t${id}`}>
        <path d={torso} />
      </clipPath>
      <path d={torso} fill={l.top} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      {l.stripes && (
        <g clipPath={`url(#t${id})`}>
          {[-118, -104, -90, -76, -62].map((y) => (
            <rect key={y} x={-50} y={y} width={100} height={6} fill={l.stripes} />
          ))}
        </g>
      )}
      {l.trim && (
        <g clipPath={`url(#t${id})`}>
          <rect x={-70} y={l.dress ? -20 : -62} width={140} height={14} fill="#f6f1e6" />
          {[-40, -24, -8, 8, 24, 40].map((x) => (
            <circle key={x} cx={x} cy={l.dress ? -13 : -55} r={2.2} fill={INK} />
          ))}
          <rect x={-4} y={-134} width={8} height={l.dress ? 114 : 72} fill="#f6f1e6" />
        </g>
      )}
      {l.belt && <rect x={-36} y={-84} width={72} height={9} fill={l.belt} stroke={INK} strokeWidth={3} />}
      {l.necklace && (
        <g>
          <path d="M-16,-128 Q0,-108 16,-128" fill="none" stroke={INK} strokeWidth={2} />
          {[-12, -6, 0, 6, 12].map((x, i) => (
            <circle key={x} cx={x} cy={-121 + Math.abs(x) * -0.4 + (i === 2 ? 4 : 2)} r={3.4} fill="#f6f1e6" stroke={INK} strokeWidth={1.6} />
          ))}
        </g>
      )}
      {l.straps && (
        <g clipPath={`url(#t${id})`}>
          <path d="M-30,-132 L34,-48 M30,-132 L-34,-48" stroke={l.straps} strokeWidth={9} />
        </g>
      )}
      {l.pearls && (
        <g>
          {[-112, -96, -80, -64, -48, -32].map((y) => (
            <circle key={y} cx={0} cy={y} r={4} fill="#fffaf0" stroke={INK} strokeWidth={1.5} />
          ))}
        </g>
      )}
      <Arm x={30} angle={armR} color={sleeve} skin={l.skin} />
      {/* cổ + đầu */}
      <rect x={-7} y={-142} width={14} height={14} fill={l.skin} stroke={INK} strokeWidth={3} />
      {l.ruff && (
        <g>
          <ellipse cx={0} cy={-134} rx={40} ry={13} fill="#fffaf0" stroke={INK} strokeWidth={3.5} />
          {[-30, -18, -6, 6, 18, 30].map((x) => (
            <path key={x} d={`M${x},-145 Q${x + 2},-134 ${x},-123`} fill="none" stroke="#b9ad98" strokeWidth={2.5} />
          ))}
        </g>
      )}
      <circle cx={0} cy={-162} r={24} fill={l.skin} stroke={INK} strokeWidth={SW} />
      {l.beard && (
        <path d="M-21,-160 Q-22,-134 0,-132 Q22,-134 21,-160 Q12,-146 0,-148 Q-12,-146 -21,-160 Z" fill={l.beard} stroke={INK} strokeWidth={3} />
      )}
      <Face expr={expr} skin={l.skin} />
      {l.hairStyle === "short" && (
        <path d="M-25,-164 Q-27,-190 0,-190 Q27,-190 25,-164 Q20,-176 0,-177 Q-20,-176 -25,-164 Z" fill={l.hair} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      )}
      {l.hairStyle === "long" && (
        <path d="M-25,-164 Q-27,-190 0,-190 Q27,-190 25,-164 Q14,-180 -4,-178 Q-18,-176 -25,-164 Z" fill={l.hair} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      )}
      {l.hairStyle === "bangs" && (
        <path d="M-25,-162 Q-27,-190 0,-190 Q27,-190 25,-162 L25,-170 L-25,-170 Z" fill={l.hair} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      )}
      {l.hairStyle === "curly" && (
        <g fill={l.hair} stroke={INK} strokeWidth={3.5}>
          {[[-22, -176], [-11, -186], [2, -189], [15, -185], [24, -174], [-27, -162], [28, -160]].map(([x, y], i) => (
            <circle key={i} cx={x} cy={y} r={10} />
          ))}
        </g>
      )}
      {l.hairStyle === "veil" && (
        <path d="M-22,-178 Q0,-192 22,-178 L24,-170 Q0,-180 -24,-170 Z" fill={l.hair} stroke={INK} strokeWidth={3} />
      )}
      {l.hat === "beret" && (
        <path d="M-30,-176 Q-8,-206 32,-184 Q8,-172 -30,-176 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      )}
      {l.hat === "crown" && (
        <g>
          <path d="M-19,-180 L-21,-204 L-10,-192 L0,-208 L10,-192 L21,-204 L19,-180 Z" fill="#e8b931" stroke={INK} strokeWidth={3.5} strokeLinejoin="round" />
          <circle cx={0} cy={-188} r={3.5} fill={C.red} />
        </g>
      )}
      {l.hat === "cap" && (
        <g>
          <path d="M-25,-172 Q-25,-202 0,-202 Q25,-202 25,-172 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} />
          <rect x={-27} y={-178} width={54} height={9} rx={4} fill="#f3ead8" stroke={INK} strokeWidth={3} />
        </g>
      )}
      {l.hat === "tricorn" && (
        <g>
          <path d="M-38,-174 Q-34,-210 0,-212 Q34,-210 38,-174 Q0,-188 -38,-174 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
          <path d="M-34,-178 Q0,-191 34,-178" fill="none" stroke="#e8b931" strokeWidth={3} />
        </g>
      )}
      {l.hat === "flatcap" && (
        <path d="M-27,-170 Q-28,-198 2,-198 Q30,-196 30,-178 L44,-172 Q8,-166 -27,-170 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      )}
      {l.hat === "bicorne" && (
        <path d="M-52,-170 Q-30,-214 0,-206 Q30,-214 52,-170 Q0,-186 -52,-170 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      )}
      {l.hat === "shako" && (
        <g>
          <path d="M-22,-174 L-24,-226 L24,-226 L22,-174 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} />
          <rect x={-28} y={-180} width={56} height={8} rx={3} fill="#2a2a30" stroke={INK} strokeWidth={2} />
          <circle cx={0} cy={-212} r={6} fill="#e8b931" stroke={INK} strokeWidth={2} />
        </g>
      )}
      {l.hat === "nonla" && (
        <path d="M-58,-170 L0,-222 L58,-170 Q0,-160 -58,-170 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      )}
      {l.hat === "stahlhelm" && (
        <path d="M-26,-166 Q-28,-206 0,-208 Q28,-206 26,-166 L36,-158 L30,-150 L-30,-150 L-36,-158 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      )}
      {l.hat === "kepi" && (
        <g>
          <path d="M-22,-176 L-20,-200 Q0,-206 20,-200 L22,-176 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} />
          <path d="M-26,-176 L30,-176 L36,-168 L-4,-168 Z" fill="#2a1d14" stroke={INK} strokeWidth={3} />
        </g>
      )}
      {l.hat === "galea" && (
        <g>
          <path d="M-24,-198 Q0,-238 24,-198 L16,-194 Q0,-222 -16,-194 Z" fill={C.red} stroke={INK} strokeWidth={3} />
          <path d="M-27,-168 Q-29,-206 0,-208 Q29,-206 27,-168 L33,-164 L-33,-164 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
          <path d="M-27,-170 L-26,-146 L-16,-150 L-17,-170 Z M27,-170 L26,-146 L16,-150 L17,-170 Z" fill={l.hatColor} stroke={INK} strokeWidth={3} />
        </g>
      )}
      {l.hat === "laurel" && (
        <g>
          {[-24, -16, -8, 0, 8, 16, 24].map((x, i) => (
            <ellipse key={i} cx={x} cy={-182 - Math.cos((x / 24) * 1.2) * 6} rx={7} ry={4} fill="#3f8f4a" stroke={INK} strokeWidth={2} transform={`rotate(${x * 1.5}, ${x}, -182)`} />
          ))}
        </g>
      )}
      {l.hat === "furhat" && (
        <g>
          <path d="M-22,-180 Q-20,-214 0,-216 Q20,-214 22,-180 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} />
          <path d="M-31,-170 Q-34,-188 -22,-186 Q0,-192 22,-186 Q34,-188 31,-170 Q0,-178 -31,-170 Z" fill="#e9dcc0" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
          <circle cx={0} cy={-218} r={5} fill="#e8b931" stroke={INK} strokeWidth={2.5} />
        </g>
      )}
      {l.hat === "helmet" && (
        <g>
          <path d="M-27,-170 Q-28,-200 0,-222 Q28,-200 27,-170 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
          <path d="M0,-222 L0,-240" stroke={INK} strokeWidth={4} />
          <path d="M0,-240 Q12,-246 18,-236" fill="none" stroke={C.red} strokeWidth={6} strokeLinecap="round" />
          <path d="M-27,-172 L-30,-146 L-22,-146 L-20,-170 Z M27,-172 L30,-146 L22,-146 L20,-170 Z" fill="#6b4a2a" stroke={INK} strokeWidth={3} />
        </g>
      )}
      {l.hat === "turban" && (
        <g>
          <path d="M-28,-172 Q-34,-206 0,-208 Q34,-206 28,-172 Q0,-180 -28,-172 Z" fill={l.hatColor} stroke={INK} strokeWidth={SW} />
          <path d="M-24,-190 Q0,-180 26,-196" fill="none" stroke="#c9b79a" strokeWidth={3} />
          <circle cx={0} cy={-186} r={5} fill={C.red} stroke={INK} strokeWidth={2} />
        </g>
      )}
      {l.hat === "tophat" && (
        <g>
          <rect x={-19} y={-238} width={38} height={56} fill={l.hatColor} stroke={INK} strokeWidth={SW} />
          <rect x={-19} y={-198} width={38} height={8} fill="#8a2a1f" />
          <rect x={-32} y={-186} width={64} height={9} rx={4} fill={l.hatColor} stroke={INK} strokeWidth={SW} />
        </g>
      )}
      {l.hat === "headband" && (
        <g>
          <path d="M16,-180 Q30,-206 22,-218 Q12,-200 12,-180 Z" fill="#e8b931" stroke={INK} strokeWidth={3} />
          <rect x={-26} y={-180} width={52} height={8} rx={3} fill={l.hatColor} stroke={INK} strokeWidth={3} />
        </g>
      )}
    </g>
  );
};

/** Bọc nhân vật/đồ vật thành sticker đặt theo toạ độ màn hình (chân tại x,y) */
export const Sticker: React.FC<{
  x: number;
  y: number;
  scale?: number;
  rotate?: number;
  flip?: boolean;
  opacity?: number;
  children: React.ReactNode;
  w?: number;
  h?: number;
}> = ({ x, y, scale = 1, rotate = 0, flip, opacity = 1, children, w = 320, h = 300 }) => (
  <svg
    width={w}
    height={h}
    viewBox={`${-w / 2} ${-h + 20} ${w} ${h}`}
    style={{
      position: "absolute",
      left: x - w / 2,
      top: y - h + 20,
      overflow: "visible",
      transformOrigin: `50% ${((h - 20) / h) * 100}%`,
      transform: `scale(${scale * (flip ? -1 : 1)}, ${scale}) rotate(${flip ? -rotate : rotate}deg)`,
      filter: STICKER_FILTER,
      opacity,
    }}
  >
    {children}
  </svg>
);

/** Tàu buồm (carrack), mũi tàu hướng phải, gốc ở mặt nước */
export const Ship: React.FC<{ sailCross?: boolean; pennant?: string; ensign?: "stgeorge" | "spain" }> = ({
  sailCross = true,
  pennant = C.red,
  ensign,
}) => (
  <g>
    {/* cột buồm */}
    <rect x={-48} y={-150} width={6} height={130} fill="#5b3a1e" stroke={INK} strokeWidth={2} />
    <rect x={4} y={-200} width={7} height={180} fill="#5b3a1e" stroke={INK} strokeWidth={2} />
    <rect x={62} y={-170} width={6} height={150} fill="#5b3a1e" stroke={INK} strokeWidth={2} />
    {/* buồm tam giác phía sau */}
    <path d="M-45,-146 L-45,-56 L-96,-60 Z" fill="#f4ecd8" stroke={INK} strokeWidth={3.5} strokeLinejoin="round" />
    {/* buồm chính */}
    <path d="M-30,-176 Q8,-166 46,-176 Q54,-130 46,-84 Q8,-74 -30,-84 Q-38,-130 -30,-176 Z" fill="#f4ecd8" stroke={INK} strokeWidth={3.5} />
    <path d="M-28,-186 Q8,-180 44,-186 L42,-178 Q8,-172 -26,-178 Z" fill="#f4ecd8" stroke={INK} strokeWidth={3} />
    {/* buồm mũi */}
    <path d="M38,-156 Q65,-148 92,-156 Q98,-122 92,-90 Q65,-82 38,-90 Q32,-122 38,-156 Z" fill="#f4ecd8" stroke={INK} strokeWidth={3.5} />
    {sailCross && (
      <g fill={C.red}>
        <rect x={3} y={-160} width={10} height={64} />
        <rect x={-16} y={-136} width={48} height={10} />
        <rect x={60} y={-144} width={9} height={44} />
        <rect x={48} y={-127} width={33} height={9} />
      </g>
    )}
    {/* cờ đuôi nheo */}
    <path d="M11,-200 L40,-194 L11,-188 Z" fill={pennant} stroke={INK} strokeWidth={2.5} />
    <path d="M68,-170 L90,-165 L68,-160 Z" fill={pennant} stroke={INK} strokeWidth={2.5} />
    {ensign && (
      <g transform="translate(-48,-150)">
        <rect x={-40} y={-4} width={40} height={28} fill={ensign === "stgeorge" ? "#fffaf0" : "#f2c230"} stroke={INK} strokeWidth={2.5} />
        {ensign === "stgeorge" ? (
          <path d="M-20,-4 L-20,24 M-40,10 L0,10" stroke={C.red} strokeWidth={6} />
        ) : (
          <path d="M-36,0 L-4,20 M-4,0 L-36,20" stroke={C.red} strokeWidth={5} />
        )}
      </g>
    )}
    {/* thân tàu */}
    <path d="M-120,-46 L-62,-46 L-62,-30 L86,-30 L128,-56 Q118,4 84,16 L-88,16 Q-116,2 -120,-46 Z" fill="#7a4a26" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
    <path d="M-114,-20 L112,-20" stroke="#e8b931" strokeWidth={4} />
    <path d="M-110,-6 Q0,0 102,-6" stroke="#5b3a1e" strokeWidth={3} fill="none" />
    {[-90, -64, -38].map((x) => (
      <rect key={x} x={x} y={-42} width={10} height={9} fill="#3b2412" />
    ))}
  </g>
);

/** Sóng dưới tàu; phase 0..1 */
export const Waves: React.FC<{ phase: number; width?: number }> = ({ phase, width = 300 }) => {
  const off = (phase % 1) * 40;
  const n = Math.ceil(width / 40) + 2;
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const x = -width / 2 + i * 40 - off;
        return <path key={i} d={`M${x},18 q10,-9 20,0 q10,9 20,0`} fill="none" stroke="#f4ecd8" strokeWidth={4} strokeLinecap="round" />;
      })}
    </g>
  );
};

/** Cờ đoàn thám hiểm: trắng, chữ thập xanh lá */
export const ExpeditionFlag: React.FC<{ wave: number }> = ({ wave }) => (
  <g>
    <rect x={-4} y={-230} width={8} height={230} fill="#6b4a2a" stroke={INK} strokeWidth={3} />
    <path
      d={`M4,-226 Q36,${-236 + wave * 8} 70,-226 Q102,${-216 - wave * 8} 120,-226 L120,-150 Q90,${-140 - wave * 8} 60,-150 Q30,${-160 + wave * 8} 4,-150 Z`}
      fill="#f6f1e6"
      stroke={INK}
      strokeWidth={3.5}
    />
    <path d="M58,-222 L62,-152 M8,-188 L118,-188" stroke="#2e8b57" strokeWidth={9} />
  </g>
);

export const CoinBag: React.FC = () => (
  <g>
    <path d="M-34,-6 Q-46,-56 -16,-74 L-22,-88 L22,-88 L16,-74 Q46,-56 34,-6 Q0,6 -34,-6 Z" fill="#b8874a" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
    <rect x={-20} y={-80} width={40} height={8} fill="#7a4a26" stroke={INK} strokeWidth={3} />
    <circle cx={0} cy={-38} r={15} fill="#e8b931" stroke={INK} strokeWidth={3} />
    <circle cx={0} cy={-38} r={8} fill="none" stroke="#b8872a" strokeWidth={3} />
    {[[-44, -2], [40, 0], [-24, 4]].map(([x, y], i) => (
      <ellipse key={i} cx={x} cy={y} rx={12} ry={6} fill="#e8b931" stroke={INK} strokeWidth={3} />
    ))}
  </g>
);

export const Palm: React.FC<{ sway: number; h?: number }> = ({ sway, h = 360 }) => (
  <g>
    <path d={`M-10,0 Q${-30 + sway * 6},${-h / 2} ${10 + sway * 10},${-h} L${22 + sway * 10},${-h + 4} Q${-14 + sway * 6},${-h / 2} 12,0 Z`} fill="#8a5a33" stroke={INK} strokeWidth={SW} />
    <g transform={`translate(${16 + sway * 10}, ${-h}) rotate(${sway * 4})`}>
      {[-150, -110, -60, -20, 25, 70].map((a, i) => (
        <path
          key={i}
          transform={`rotate(${a})`}
          d="M0,0 Q50,-26 110,8 Q56,-6 0,0 Z"
          fill={i % 2 ? "#3f8f4a" : "#2f7a3c"}
          stroke={INK}
          strokeWidth={3.5}
          strokeLinejoin="round"
        />
      ))}
      <circle cx={-6} cy={8} r={9} fill="#6b4a2a" stroke={INK} strokeWidth={3} />
      <circle cx={8} cy={10} r={9} fill="#6b4a2a" stroke={INK} strokeWidth={3} />
    </g>
  </g>
);
`````

<!-- FILE: src/lib/thumb.tsx -->
`````tsx
// Khung hình đầu làm thumbnail: tiêu đề lớn + nhân vật + nhãn nhấn, phủ lên nền (bản đồ toàn cảnh) trong `until` giây đầu.
import React from "react";
import { C, SANS, SERIF, STICKER_FILTER, useTime } from "./kit";

export const THUMB_UNTIL = 1 / 30; // chỉ khung 0 (trước là 0.4s: im lặng + ảnh tĩnh làm tụt người xem 3s đầu)

export const Thumbnail: React.FC<{
  kicker?: string;
  title: string;
  titleSize?: number;
  subtitle: string;
  badge?: string;
  hero?: React.ReactNode;
  heroY?: number;
  until?: number;
}> = ({ kicker, title, titleSize = 150, subtitle, badge, hero, heroY = 1380, until = THUMB_UNTIL }) => {
  const t = useTime();
  if (t >= until) return null;
  return (
    <div style={{ position: "absolute", inset: 0 }}>
      {/* làm tối phần trên & dưới để chữ nổi */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background:
            "linear-gradient(180deg, rgba(20,12,6,0.82) 0%, rgba(20,12,6,0.35) 30%, rgba(20,12,6,0) 45%, rgba(20,12,6,0) 62%, rgba(20,12,6,0.75) 85%, rgba(20,12,6,0.9) 100%)",
        }}
      />
      {kicker && (
        <div style={{ position: "absolute", top: 120, left: 0, right: 0, textAlign: "center" }}>
          <span
            style={{
              background: C.red,
              color: C.cream,
              fontFamily: SANS,
              fontWeight: 900,
              fontSize: 38,
              letterSpacing: 5,
              padding: "12px 40px",
              boxShadow: "0 6px 0 rgba(0,0,0,0.35)",
            }}
          >
            {kicker}
          </span>
        </div>
      )}
      <div
        style={{
          position: "absolute",
          top: 210,
          left: 30,
          right: 30,
          textAlign: "center",
          fontFamily: SERIF,
          fontWeight: 900,
          fontSize: titleSize,
          lineHeight: 1.0,
          color: C.gold,
          WebkitTextStroke: `${titleSize / 7}px ${C.ink}`,
          paintOrder: "stroke fill",
          textShadow: `0 ${titleSize / 12}px 0 rgba(0,0,0,0.6)`,
        }}
      >
        {title}
      </div>
      <div
        style={{
          position: "absolute",
          top: 230 + titleSize * 1.15 * (title.split("\n").length || 1),
          left: 40,
          right: 40,
          textAlign: "center",
          fontFamily: SANS,
          fontWeight: 900,
          fontSize: 62,
          lineHeight: 1.15,
          color: "#fff",
          WebkitTextStroke: `11px ${C.ink}`,
          paintOrder: "stroke fill",
          whiteSpace: "pre-line",
        }}
      >
        {subtitle}
      </div>
      {hero && (
        <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920 }}>
          <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0, overflow: "visible", filter: STICKER_FILTER }}>
            <g transform={`translate(540, ${heroY})`}>{hero}</g>
          </svg>
        </div>
      )}
      {badge && (
        <div style={{ position: "absolute", top: heroY + 40, left: 0, right: 0, textAlign: "center" }}>
          <span
            style={{
              display: "inline-block",
              background: C.cream,
              color: C.red,
              border: `7px solid ${C.ink}`,
              borderRadius: 22,
              fontFamily: SANS,
              fontWeight: 900,
              fontSize: 54,
              padding: "12px 36px",
              transform: "rotate(-3deg)",
              boxShadow: "0 10px 0 rgba(0,0,0,0.35)",
            }}
          >
            {badge}
          </span>
        </div>
      )}
    </div>
  );
};
`````

<!-- FILE: src/lib/stages.tsx -->
`````tsx
// Bối cảnh minh hoạ toàn màn hình (1080x1920) + bong bóng thoại + hiệu ứng chuyển cảnh tròn.
import React from "react";
import { interpolateColors } from "remotion";
import { C, SANS, kf, usePop, useTime } from "./kit";
import { Palm, Ship, Waves } from "./people";

const INK = C.ink;

/** Lộ bối cảnh bằng vòng tròn lớn dần từ (x,y) lúc `at`, thu lại lúc `until` */
export const CircleWipe: React.FC<{ at: number; until: number; x?: number; y?: number; children: React.ReactNode }> = ({
  at,
  until,
  x = 540,
  y = 900,
  children,
}) => {
  const t = useTime();
  if (t < at || t > until) return null;
  const r = Math.min(kf(t, [at, at + 0.5], [0, 1400]), kf(t, [until - 0.45, until], [1400, 0]));
  return (
    <div style={{ position: "absolute", inset: 0, clipPath: `circle(${r}px at ${x}px ${y}px)` }}>
      {children}
      <div
        style={{
          position: "absolute",
          left: x - r,
          top: y - r,
          width: 2 * r,
          height: 2 * r,
          borderRadius: "50%",
          boxShadow: `inset 0 0 0 10px ${C.cream}`,
        }}
      />
    </div>
  );
};

export const Palace: React.FC = () => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
    <defs>
      <pattern id="tiles" width={120} height={120} patternUnits="userSpaceOnUse">
        <rect width={120} height={120} fill="#d9bf8c" />
        <rect width={60} height={60} fill="#c4a671" />
        <rect x={60} y={60} width={60} height={60} fill="#c4a671" />
      </pattern>
      <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#e9d3a6" />
        <stop offset="1" stopColor="#d8b984" />
      </linearGradient>
    </defs>
    <rect width={1080} height={1180} fill="url(#wall)" />
    {[230, 850].map((x) => (
      <g key={x}>
        <path d={`M${x - 110},900 L${x - 110},560 Q${x},420 ${x + 110},560 L${x + 110},900 Z`} fill="#a9d3e6" stroke={INK} strokeWidth={8} />
        <path d={`M${x},440 L${x},900 M${x - 110},700 L${x + 110},700`} stroke={INK} strokeWidth={6} />
      </g>
    ))}
    <rect x={440} y={380} width={200} height={420} fill={C.red} stroke={INK} strokeWidth={8} />
    <path d="M440,800 L540,860 L640,800 Z" fill={C.red} stroke={INK} strokeWidth={8} strokeLinejoin="round" />
    <path d="M490,640 L490,540 L510,540 L510,560 L530,560 L530,540 L550,540 L550,560 L570,560 L570,540 L590,540 L590,640 Z" fill="#e8b931" stroke={INK} strokeWidth={5} />
    <rect x={0} y={1000} width={1080} height={180} fill="#b98a52" stroke={INK} strokeWidth={6} />
    <rect x={0} y={1180} width={1080} height={740} fill="url(#tiles)" />
    <path d="M400,1180 L680,1180 L860,1920 L220,1920 Z" fill="#9c2f22" stroke={INK} strokeWidth={6} />
    <path d="M430,1180 L650,1180 L815,1920 L265,1920 Z" fill="none" stroke="#e8b931" strokeWidth={6} />
  </svg>
);

/** Boong tàu ban đêm → bình minh; island 0..1 là đảo hiện ở chân trời */
export const Deck: React.FC<{ dawn: number; island: number }> = ({ dawn, island }) => {
  const t = useTime();
  const skyTop = interpolateColors(dawn, [0, 1], ["#141d33", "#f2a35e"]);
  const skyBot = interpolateColors(dawn, [0, 1], ["#2b3b5e", "#ffe0a3"]);
  const sea = interpolateColors(dawn, [0, 1], ["#1d2f45", "#4a7590"]);
  const tilt = Math.sin(t * 1.4) * 1.6;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={skyTop} />
          <stop offset="1" stopColor={skyBot} />
        </linearGradient>
      </defs>
      <rect width={1080} height={1000} fill="url(#sky)" />
      {Array.from({ length: 40 }).map((_, i) => (
        <circle key={i} cx={(i * 263) % 1080} cy={60 + ((i * 151) % 760)} r={(i % 3) + 1.5} fill="#fff8e0" opacity={(1 - dawn) * 0.85} />
      ))}
      <circle cx={760} cy={960} r={90} fill="#ffcf6b" opacity={dawn} />
      <g transform={`rotate(${tilt}, 540, 960)`}>
        <rect x={-100} y={940} width={1280} height={300} fill={sea} />
        <g opacity={island} transform="translate(720, 944)">
          <path d="M-220,0 Q-150,-50 -40,-56 Q60,-70 160,-30 Q200,-14 230,0 Z" fill="#2c3d2c" />
          <path d="M-60,-56 Q-70,-110 -52,-136 M-20,-62 Q-10,-120 10,-140" stroke="#2c3d2c" strokeWidth={8} fill="none" />
          <circle cx={-52} cy={-138} r={20} fill="#2c3d2c" />
          <circle cx={10} cy={-142} r={22} fill="#2c3d2c" />
        </g>
      </g>
      {/* lan can + boong */}
      <rect x={-20} y={1040} width={1120} height={22} fill="#6b4220" stroke={INK} strokeWidth={6} />
      {Array.from({ length: 12 }).map((_, i) => (
        <rect key={i} x={20 + i * 92} y={1060} width={18} height={70} fill="#6b4220" stroke={INK} strokeWidth={5} />
      ))}
      <rect x={-20} y={1120} width={1120} height={820} fill="#8b5a2b" stroke={INK} strokeWidth={6} />
      {Array.from({ length: 9 }).map((_, i) => (
        <line key={i} x1={0} x2={1080} y1={1190 + i * 90} y2={1190 + i * 90} stroke="#6b4220" strokeWidth={6} />
      ))}
      {/* cột buồm + dây */}
      <rect x={110} y={-20} width={46} height={1200} fill="#7a4a26" stroke={INK} strokeWidth={6} />
      <path d="M156,120 L520,1040 M110,160 L-40,1040 M156,420 L360,1040" stroke="#3b2412" strokeWidth={5} />
    </svg>
  );
};

export const Beach: React.FC = () => {
  const t = useTime();
  const sway = Math.sin(t * 1.7);
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <linearGradient id="bsky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#7fc7e8" />
          <stop offset="1" stopColor="#d9f0f5" />
        </linearGradient>
      </defs>
      <rect width={1080} height={900} fill="url(#bsky)" />
      <circle cx={860} cy={260} r={90} fill="#fff1b0" opacity={0.9} />
      <rect y={880} width={1080} height={260} fill="#2fa3b5" />
      <rect y={880} width={1080} height={12} fill="#7cd0db" />
      <g transform={`translate(820, ${960 + Math.sin(t * 2) * 4}) scale(0.62) scale(-1, 1)`}>
        <Ship />
        <Waves phase={t * 0.6} />
      </g>
      <path d="M0,1080 Q200,1050 420,1090 Q700,1130 1080,1070 L1080,1920 L0,1920 Z" fill="#f1d9a0" stroke={INK} strokeWidth={6} />
      <path d="M0,1080 Q200,1050 420,1090 Q700,1130 1080,1070" fill="none" stroke="#fff" strokeWidth={10} opacity={0.8} />
      <g transform="translate(90, 1220)">
        <Palm sway={sway} h={420} />
      </g>
      <g transform="translate(1010, 1180) scale(-1, 1)">
        <Palm sway={-sway} h={360} />
      </g>
    </svg>
  );
};

/** Bong bóng thoại; tail = vị trí mũi nhọn ("bl" dưới-trái, "br" dưới-phải) */
export const Bubble: React.FC<{
  text: string;
  x: number;
  y: number;
  at: number;
  until: number;
  tail?: "bl" | "br" | "none";
  size?: number;
  color?: string;
  bg?: string;
  think?: boolean;
}> = ({ text, x, y, at, until, tail = "bl", size = 44, color = C.ink, bg = "#fffaf0", think }) => {
  const t = useTime();
  const p = usePop(at, 10);
  if (t < at || t > until) return null;
  const out = kf(t, [until - 0.2, until], [1, 0]);
  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        transform: `translate(-50%, -100%) scale(${p * out})`,
        transformOrigin: tail === "br" ? "85% 120%" : "15% 120%",
      }}
    >
      <div
        style={{
          position: "relative",
          background: bg,
          border: `5px solid ${C.ink}`,
          borderRadius: think ? 60 : 30,
          padding: "16px 30px",
          fontFamily: SANS,
          fontWeight: 900,
          fontSize: size,
          color,
          whiteSpace: "nowrap",
          boxShadow: "0 8px 0 rgba(0,0,0,0.25)",
        }}
      >
        {text}
        {tail !== "none" && !think && (
          <svg
            width={60}
            height={50}
            style={{ position: "absolute", top: "100%", marginTop: -5, [tail === "br" ? "right" : "left"]: 40 }}
          >
            <path d={tail === "br" ? "M10,0 L50,0 L52,46 Z" : "M10,0 L50,0 L8,46 Z"} fill={bg} stroke={C.ink} strokeWidth={5} />
            <rect x={12} y={0} width={36} height={6} fill={bg} />
          </svg>
        )}
        {think && (
          <>
            <div style={{ position: "absolute", left: 50, top: "100%", marginTop: 10, width: 30, height: 30, borderRadius: 15, background: bg, border: `5px solid ${C.ink}` }} />
            <div style={{ position: "absolute", left: 30, top: "100%", marginTop: 50, width: 18, height: 18, borderRadius: 9, background: bg, border: `4px solid ${C.ink}` }} />
          </>
        )}
      </div>
    </div>
  );
};
`````

<!-- FILE: src/lib/endings.tsx -->
`````tsx
// Các kiểu kết video (lớp phủ toàn màn hình, vùng y 300–1330, chừa phụ đề). Đổi kiểu mỗi video để không nhàm.
//  AskCard (econ2)  — chọn A/B, bình luận
//  NumberCard       — "bình luận con số của bạn"
//  TagCard          — "gửi cho người bạn…" (kéo lượt chia sẻ)
//  NextCard         — nhá tập sau + nút theo dõi
//  TipsCard         — 3 mẹo + "lưu lại"
//  QuizCard         — đố vui 3 đáp án, "đáp án ở bình luận ghim"
import React from "react";
import { C, SANS } from "./kit";

const INK = C.ink;
const sp = (t: number, at: number) => {
  const x = t - at;
  return x <= 0 ? 0 : 1 - Math.exp(-x * 9) * Math.cos(x * 14);
};

const Shell: React.FC<{ t: number; at: number; children: React.ReactNode }> = ({ t, at, children }) => {
  if (t < at) return null;
  const k = Math.min(1, (t - at) / 0.35);
  return (
    <div style={{ position: "absolute", inset: 0 }}>
      <div style={{ position: "absolute", inset: 0, background: `rgba(20,12,6,${0.8 * k})` }} />
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
        {children}
      </svg>
    </div>
  );
};

const Lines: React.FC<{ text: string; y: number; size: number; fill?: string; gap?: number }> = ({ text, y, size, fill = INK, gap = 1.2 }) => (
  <>
    {text.split("\n").map((l, i, a) => (
      <text key={i} x={0} y={y + (i - (a.length - 1) / 2) * size * gap} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size} fill={fill}>
        {l}
      </text>
    ))}
  </>
);

/** nhãn đỏ trên đầu thẻ */
const Label: React.FC<{ text: string; y: number }> = ({ text, y }) => {
  const w = text.length * 24 + 80;
  return (
    <g transform={`translate(0, ${y})`}>
      <rect x={-w / 2} y={-38} width={w} height={70} rx={20} fill={C.red} stroke={INK} strokeWidth={5} />
      <text x={0} y={12} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill={C.cream}>{text}</text>
    </g>
  );
};

/** nút vàng có đuôi bong bóng */
const CallBubble: React.FC<{ text: string; t: number; at: number; y?: number }> = ({ text, t, at, y = 1230 }) => (
  <g transform={`translate(540, ${y}) scale(${sp(t, at) * (1 + Math.sin(t * 6) * 0.03)})`}>
    <path d="M-380,-60 h760 a20,20 0 0 1 20,20 v80 a20,20 0 0 1 -20,20 h-660 l-40,40 l0,-40 h-60 a20,20 0 0 1 -20,-20 v-80 a20,20 0 0 1 20,-20 z" fill={C.gold} stroke={INK} strokeWidth={6} />
    <text x={0} y={18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} fill={INK}>{text}</text>
  </g>
);

/** "bình luận con số": câu hỏi + ô nhập có con trỏ nhấp nháy */
export const NumberCard: React.FC<{ at: number; t: number; q: string; unit: string; call?: string; digits?: string[] }> = ({ at, t, q, unit, call = "BÌNH LUẬN CON SỐ CỦA BẠN", digits = ["5", "15", "30", "50"] }) => {
  const d = digits[Math.floor(Math.max(0, t - at - 0.8) * 1.6) % digits.length];
  return (
    <Shell t={t} at={at}>
      <g transform={`translate(540, 470) scale(${sp(t, at)})`}>
        <rect x={-470} y={-140} width={940} height={290} rx={36} fill={C.cream} stroke={INK} strokeWidth={7} />
        <Label text="CÒN BẠN?" y={-140} />
        <Lines text={q} y={10} size={56} />
      </g>
      <g transform={`translate(540, 860) scale(${sp(t, at + 0.4)})`}>
        <rect x={-340} y={-110} width={680} height={220} rx={30} fill="#fffaf0" stroke={INK} strokeWidth={7} />
        <text x={-40} y={40} textAnchor="end" fontFamily={SANS} fontWeight={900} fontSize={130} fill={C.red}>{t > at + 0.8 ? d : ""}</text>
        <rect x={-30} y={-50} width={8} height={100} fill={INK} opacity={Math.sin(t * 8) > 0 ? 1 : 0} />
        <text x={10} y={36} textAnchor="start" fontFamily={SANS} fontWeight={900} fontSize={80} fill={INK}>{unit}</text>
      </g>
      <CallBubble text={call} t={t} at={at + 1.0} />
    </Shell>
  );
};

/** "gửi cho người bạn…": thẻ người nhận + nút chia sẻ */
export const TagCard: React.FC<{ at: number; t: number; who: string; call?: string }> = ({ at, t, who, call = "BẤM CHIA SẺ NGAY" }) => (
  <Shell t={t} at={at}>
    <g transform={`translate(540, 520) scale(${sp(t, at)})`}>
      <rect x={-470} y={-170} width={940} height={340} rx={36} fill={C.cream} stroke={INK} strokeWidth={7} />
      <Label text="GỬI NGAY CHO" y={-170} />
      <Lines text={who} y={20} size={58} />
    </g>
    {/* biểu tượng chia sẻ: mũi tên cong */}
    <g transform={`translate(540, 900) scale(${sp(t, at + 0.4)}) rotate(${Math.sin(t * 4) * 6})`}>
      <circle r={130} fill="#3c6ea0" stroke={INK} strokeWidth={7} />
      <path d="M-60,50 Q-60,-30 30,-30 L30,-70 L95,0 L30,70 L30,25 Q-20,25 -60,50 Z" fill={C.cream} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    </g>
    <CallBubble text={call} t={t} at={at + 0.9} />
  </Shell>
);

/** nhá tập sau + nút theo dõi */
export const NextCard: React.FC<{ at: number; t: number; title: string; call?: string }> = ({ at, t, title, call = "+ THEO DÕI" }) => (
  <Shell t={t} at={at}>
    <g transform={`translate(540, 560) scale(${sp(t, at)}) rotate(-2)`}>
      <rect x={-460} y={-210} width={920} height={420} rx={30} fill="#1e2a33" stroke={INK} strokeWidth={8} />
      <rect x={-430} y={-180} width={860} height={360} rx={20} fill="#ffd36b" stroke={INK} strokeWidth={5} />
      <Label text="TẬP SAU" y={-210} />
      <Lines text={title} y={10} size={60} />
    </g>
    <g transform={`translate(540, 960) scale(${sp(t, at + 0.6) * (1 + Math.sin(t * 7) * 0.05)})`}>
      <rect x={-260} y={-75} width={520} height={150} rx={75} fill={C.red} stroke={INK} strokeWidth={7} />
      <text x={0} y={22} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={64} fill={C.cream}>{call}</text>
    </g>
    <CallBubble text="ĐỂ KHÔNG BỎ LỠ TẬP SAU" t={t} at={at + 1.1} />
  </Shell>
);

/** 3 mẹo + lưu lại */
export const TipsCard: React.FC<{ at: number; t: number; tips: string[]; title?: string; call?: string }> = ({ at, t, tips, title = "LƯU LẠI 3 MẸO", call = "BẤM LƯU ĐỂ XEM LẠI" }) => (
  <Shell t={t} at={at}>
    <g transform={`translate(540, 700) scale(${sp(t, at)})`}>
      <rect x={-470} y={-330} width={940} height={640} rx={36} fill={C.cream} stroke={INK} strokeWidth={7} />
      <Label text={title} y={-330} />
      {tips.map((s, i) => (
        <g key={i} transform={`translate(-400, ${-180 + i * 170})`} opacity={Math.min(1, sp(t, at + 0.4 + i * 0.35))}>
          <rect x={0} y={-50} width={90} height={90} rx={16} fill="#4f9a4a" stroke={INK} strokeWidth={5} />
          <path d="M18,-6 l22,24 l36,-46" fill="none" stroke={C.cream} strokeWidth={12} strokeLinecap="round" strokeLinejoin="round" />
          <text x={120} y={14} fontFamily={SANS} fontWeight={900} fontSize={46} fill={INK}>{s}</text>
        </g>
      ))}
    </g>
    <CallBubble text={call} t={t} at={at + 1.5} />
  </Shell>
);

/** đố vui 3 đáp án */
export const QuizCard: React.FC<{ at: number; t: number; q: string; opts: [string, string, string]; call?: string }> = ({ at, t, q, opts, call = "ĐÁP ÁN Ở BÌNH LUẬN GHIM" }) => (
  <Shell t={t} at={at}>
    <g transform={`translate(540, 430) scale(${sp(t, at)})`}>
      <rect x={-470} y={-120} width={940} height={260} rx={36} fill={C.cream} stroke={INK} strokeWidth={7} />
      <Label text="ĐỐ BẠN" y={-120} />
      <Lines text={q} y={20} size={54} />
    </g>
    {opts.map((o, i) => (
      <g key={i} transform={`translate(540, ${720 + i * 160}) scale(${sp(t, at + 0.4 + i * 0.25)})`}>
        <rect x={-400} y={-62} width={800} height={124} rx={26} fill={["#3c6ea0", "#4f9a4a", C.red][i]} stroke={INK} strokeWidth={6} />
        <circle cx={-320} cy={0} r={44} fill={C.cream} stroke={INK} strokeWidth={5} />
        <text x={-320} y={18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={52} fill={INK}>{"ABC"[i]}</text>
        <text x={40} y={18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={52} fill={C.cream} stroke={INK} strokeWidth={9} paintOrder="stroke">{o}</text>
      </g>
    ))}
    <CallBubble text={call} t={t} at={at + 1.3} />
  </Shell>
);
`````

<!-- FILE: src/lib/canvasCard.tsx -->
`````tsx
// Phong cách "Canvas Card" (theo reel tham khảo): nền giấy kẻ ô + quầng cam, thẻ trắng bo góc 16:9 ở trên
// là một canvas kiểu Figma (camera lia/zoom, ô số màu, dây nối cong, khung chọn xanh, chữ tô highlight),
// khối chữ dưới: tag đen + "nguồn" xám, tiêu đề Anton đen/cam, vạch cam + phụ đề Anton xám (phụ đề chạy theo giọng).
// Toạ độ trong canvas là toạ độ ảo; khung nhìn mặc định 1600x908, tâm (800,454).
import React from "react";
import { loadFont } from "@remotion/fonts";
import { AbsoluteFill, staticFile } from "remotion";
import { Cue, SANS, kf, useTime } from "./kit";
import { pop } from "./scene";

loadFont({ family: "Anton", url: staticFile("fonts/Anton-Regular.ttf"), weight: "400" });
export const ANTON = "Anton, Impact, sans-serif";

export const CC = {
  paper: "#eeebe6",
  canvas: "#f3f3f1",
  ink: "#151515",
  gray: "#4b4b4b",
  soft: "#8a8a8a",
  orange: "#e3201b",
  blue: "#2f6bff",
  cyan: "#1fb0e6",
  purple: "#6a4cf5",
  teal: "#22b89a",
  red: "#b3121c",
  sel: "#3b82f6",
  wire: "#9aa0a6",
};
export const TILE_COLORS = [CC.blue, CC.purple, CC.teal, CC.cyan];

// ---------- theme màu nhấn (mặc định đỏ cho các series cũ) ----------
export type CTheme = { accent: string; glowA: string; glowB: string; glowC: string; shadow: string };
export const RED_THEME: CTheme = {
  accent: CC.orange,
  glowA: "rgba(240,70,60,0.42)",
  glowB: "rgba(245,85,75,0.42)",
  glowC: "rgba(255,170,160,0.16)",
  shadow: "rgba(120,30,30,0.26)",
};
export const BLUE_THEME: CTheme = {
  accent: "#1565ff",
  glowA: "rgba(40,110,255,0.34)",
  glowB: "rgba(60,130,255,0.36)",
  glowC: "rgba(160,200,255,0.18)",
  shadow: "rgba(20,50,140,0.26)",
};
const ThemeCtx = React.createContext<CTheme>(RED_THEME);
export const ThemeProvider = ThemeCtx.Provider;
export const useTheme = () => React.useContext(ThemeCtx);

// ---------- bố cục khung 1080x1920 ----------
export const CARD = { x: 72, y: 390, w: 936, h: 540, border: 10, r: 40 };
const IN_W = CARD.w - CARD.border * 2;
const IN_H = CARD.h - CARD.border * 2;
export const VW = 1600;
export const VH = Math.round((VW * IN_H) / IN_W);
export type CCam = { x: number; y: number; s: number };
export const HOME: CCam = { x: VW / 2, y: VH / 2, s: 1 };

/** camera theo các mốc [t, cam] (giữ nguyên giữa các mốc trùng nhau) */
export const camAt = (t: number, keys: [number, CCam][]): CCam => {
  const ts: number[] = [];
  for (const k of keys) ts.push(ts.length ? Math.max(k[0], ts[ts.length - 1] + 0.001) : k[0]);
  return {
    x: kf(t, ts, keys.map((k) => k[1].x)),
    y: kf(t, ts, keys.map((k) => k[1].y)),
    s: kf(t, ts, keys.map((k) => k[1].s)),
  };
};

const vis = (t: number, at: number, until?: number) => t >= at && (until === undefined || t < until);
const outK = (t: number, until?: number) => (until === undefined ? 1 : kf(t, [until - 0.2, until], [1, 0]));

// ---------- nền ngoài ----------
export const Backdrop: React.FC = () => {
  const t = useTime();
  const th = useTheme();
  const b = 1 + Math.sin(t * 0.8) * 0.04;
  return (
    <AbsoluteFill style={{ background: CC.paper }}>
      <AbsoluteFill
        style={{
          backgroundImage:
            "linear-gradient(rgba(70,60,50,0.09) 2px, transparent 2px), linear-gradient(90deg, rgba(70,60,50,0.09) 2px, transparent 2px)",
          backgroundSize: "54px 54px",
          backgroundPosition: "-2px -2px",
        }}
      />
      <AbsoluteFill
        style={{
          transform: `scale(${b})`,
          background:
            `radial-gradient(ellipse 46% 15% at 50% 21%, ${th.glowA}, transparent 75%), radial-gradient(ellipse 62% 34% at 50% 66%, ${th.glowB}, ${th.glowC} 55%, transparent 80%)`,
        }}
      />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 70% at 50% 50%, transparent 55%, rgba(120,110,100,0.18))" }} />
    </AbsoluteFill>
  );
};

// ---------- thẻ canvas ----------
export type Box = { x: number; y: number; w: number; h: number; border?: number; r?: number };
const inner = (b: Box) => {
  const bd = b.border ?? CARD.border;
  return { bd, r: b.r ?? CARD.r, iw: b.w - bd * 2, ih: b.h - bd * 2 };
};
/** toạ độ ảo trong canvas → toạ độ màn hình (để vẽ đè lên thẻ, ví dụ nét bút đỏ) */
export const cardMap = (box: Box, cam: CCam) => {
  const { bd, iw, ih } = inner(box);
  const k = (iw / VW) * cam.s;
  return { k, at: (x: number, y: number): [number, number] => [box.x + bd + iw / 2 + (x - cam.x) * k, box.y + bd + ih / 2 + (y - cam.y) * k] };
};

export const CanvasCard: React.FC<{ cam: CCam; children: React.ReactNode; box?: Box }> = ({ cam, children, box = CARD }) => {
  const { bd, r, iw: IN_W, ih: IN_H } = inner(box);
  const k = (IN_W / VW) * cam.s;
  const th = useTheme();
  return (
    <div
      style={{
        position: "absolute",
        left: box.x,
        top: box.y,
        width: box.w,
        height: box.h,
        borderRadius: r,
        background: "#fff",
        padding: bd,
        boxSizing: "border-box",
        boxShadow: `0 30px 70px ${th.shadow}, 0 4px 14px rgba(0,0,0,0.08)`,
      }}
    >
      <div style={{ position: "relative", width: IN_W, height: IN_H, borderRadius: r - bd, overflow: "hidden", background: CC.canvas }}>
        <div
          style={{
            position: "absolute",
            left: 0,
            top: 0,
            width: VW,
            height: VH,
            transformOrigin: "0 0",
            transform: `translate(${IN_W / 2}px, ${IN_H / 2}px) scale(${k}) translate(${-cam.x}px, ${-cam.y}px)`,
          }}
        >
          {/* lưới canvas trải rộng, đi theo camera */}
          <div
            style={{
              position: "absolute",
              left: -4000,
              top: -4000,
              width: 12000,
              height: 12000,
              backgroundImage:
                "linear-gradient(rgba(0,0,0,0.055) 2px, transparent 2px), linear-gradient(90deg, rgba(0,0,0,0.055) 2px, transparent 2px)",
              backgroundSize: "100px 100px",
            }}
          />
          {children}
        </div>
      </div>
    </div>
  );
};

// ---------- khối chữ phía dưới ----------
const digitWord = (w: string) => /\d/.test(w);

export const InfoBlock: React.FC<{
  tag: string;
  source: string;
  line1: string;
  line2: string;
  size?: number;
  cues: Cue[];
  idleText?: string;
  hideCaption?: boolean;
  /** true = phụ đề nằm trên, tag + tiêu đề nằm dưới */
  capTop?: boolean;
  top?: number;
  capSize?: number;
}> = ({ tag, source, line1, line2, size = 92, cues, idleText = "", hideCaption, capTop, top = 1090, capSize = 44 }) => {
  const t = useTime();
  const A = useTheme().accent;
  const cue = hideCaption ? undefined : cues.find((c) => t >= c.start && t < c.end);
  const text = (cue ? cue.text : idleText).toUpperCase();
  const p = cue ? Math.min(1, (t - cue.start) / 0.15) : 1;
  const tagRow = (
    <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
      <div style={{ background: CC.ink, color: "#fff", fontFamily: ANTON, fontSize: 40, padding: "6px 18px 8px", lineHeight: 1.1 }}>{tag}</div>
      <div style={{ fontFamily: ANTON, fontSize: 28, color: CC.soft, letterSpacing: 0.5 }}>{source}</div>
    </div>
  );
  const title = (mt: number) => (
    <div style={{ marginTop: mt, fontFamily: ANTON, fontSize: size, lineHeight: 1.12, textTransform: "uppercase" }}>
      <div style={{ color: CC.ink }}>{line1}</div>
      <div style={{ color: A }}>{line2}</div>
    </div>
  );
  const caption = (mt: number) => (
    <div style={{ marginTop: mt, display: "flex", gap: 22, minHeight: capSize * 2.55 }}>
      <div style={{ width: 7, background: A, flexShrink: 0 }} />
      <div style={{ fontFamily: ANTON, fontSize: capSize, lineHeight: 1.22, color: CC.gray, opacity: 0.4 + 0.6 * p, transform: `translateY(${(1 - p) * 8}px)` }}>
        {text.split(" ").map((w, i) => (
          <span key={i} style={{ color: digitWord(w) ? A : CC.gray }}>
            {(i ? " " : "") + w}
          </span>
        ))}
      </div>
    </div>
  );
  return (
    <div style={{ position: "absolute", left: 96, right: 70, top }}>
      {capTop ? (
        <>
          {caption(0)}
          <div style={{ height: 34 }} />
          {tagRow}
          {title(26)}
        </>
      ) : (
        <>
          {tagRow}
          {title(40)}
          {caption(38)}
        </>
      )}
    </div>
  );
};

// ---------- phần tử trong canvas (toạ độ ảo) ----------
/** bọc phần tử: đặt tâm ở (x,y), bật lò xo lúc at, mờ đi lúc until */
export const Pop: React.FC<{ x: number; y: number; at: number; until?: number; rot?: number; children: React.ReactNode; origin?: string }> = ({ x, y, at, until, rot = 0, children, origin = "50% 50%" }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const s = pop(t, at);
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${s}) rotate(${rot}deg)`, transformOrigin: origin, opacity: outK(t, until) }}>
      {children}
    </div>
  );
};

/** chữ kiểu Figma, hiện dần từng chữ; [cụm] được tô nền xanh, {cụm} tô đỏ gạch ngang */
export const Txt: React.FC<{ x: number; y: number; at: number; until?: number; size?: number; w?: number; align?: "left" | "center"; color?: string; text: string; step?: number; weight?: number; hl?: string }> = ({
  x, y, at, until, size = 56, w = 1000, align = "center", color = CC.ink, text, step = 0.05, weight = 700, hl = CC.blue,
}) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const parts: { w: string; kind: "n" | "hl" | "x" }[] = [];
  const re = /\[([^\]]+)\]|\{([^}]+)\}|(\S+)/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(text))) {
    if (m[1]) parts.push({ w: m[1], kind: "hl" });
    else if (m[2]) parts.push({ w: m[2], kind: "x" });
    else parts.push({ w: m[3], kind: "n" });
  }
  return (
    <div
      style={{
        position: "absolute",
        left: align === "center" ? x - w / 2 : x,
        top: y,
        width: w,
        transform: "translateY(-50%)",
        textAlign: align,
        fontFamily: SANS,
        fontWeight: weight,
        fontSize: size,
        lineHeight: 1.35,
        color,
        opacity: outK(t, until),
      }}
    >
      {parts.map((p, i) => {
        const tw = at + i * step;
        const o = kf(t, [tw, tw + 0.12], [0, 1]);
        const wipe = kf(t, [tw + 0.05, tw + 0.3], [0, 100]);
        const base: React.CSSProperties = { opacity: o, display: "inline-block", transform: `translateY(${(1 - o) * 10}px)` };
        const node =
          p.kind === "hl" ? (
            <span style={{ ...base, color: "#fff", padding: "0 10px", borderRadius: 6, background: `linear-gradient(90deg, ${hl} ${wipe}%, transparent ${wipe}%)` }}>{p.w}</span>
          ) : p.kind === "x" ? (
            <span style={{ ...base, color: CC.red, textDecoration: wipe > 50 ? "line-through" : "none", textDecorationThickness: 5 }}>{p.w}</span>
          ) : (
            <span style={base}>{p.w}</span>
          );
        return (
          <React.Fragment key={i}>
            {i > 0 ? " " : ""}
            {node}
          </React.Fragment>
        );
      })}
    </div>
  );
};

/** ô số màu bo góc (như ô 1-2-3-4 trong video gốc) */
export const Tile: React.FC<{ x: number; y: number; at: number; until?: number; label: string; color?: string; size?: number; font?: number; sel?: boolean; sub?: string }> = ({
  x, y, at, until, label, color = CC.blue, size = 150, font, sel, sub,
}) => {
  const t = useTime();
  return (
    <Pop x={x} y={y} at={at} until={until}>
      <div style={{ position: "relative" }}>
        <div
          style={{
            width: size * (label.length > 2 ? 1.25 : 1),
            height: size,
            borderRadius: size * 0.2,
            background: `linear-gradient(160deg, ${color}, ${color}dd)`,
            boxShadow: `0 ${size * 0.08}px ${size * 0.2}px ${color}66, inset 0 3px 0 rgba(255,255,255,0.35), inset 0 -4px 0 rgba(0,0,0,0.12)`,
            border: "4px solid rgba(255,255,255,0.85)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            color: "#fff",
            fontFamily: ANTON,
            fontSize: font ?? size * 0.5,
          }}
        >
          {label}
        </div>
        {sub ? (
          <div style={{ position: "absolute", top: size + 18, left: "50%", transform: "translateX(-50%)", whiteSpace: "nowrap", fontFamily: SANS, fontWeight: 700, fontSize: size * 0.22, color: CC.gray }}>{sub}</div>
        ) : null}
        {sel && t >= at ? <SelBox w={size * (label.length > 2 ? 1.25 : 1) + 24} h={size + 24} /> : null}
      </div>
    </Pop>
  );
};

/** khung chọn xanh + 4 tay nắm (đặt bên trong phần tử có position relative) */
export const SelBox: React.FC<{ w: number; h: number; label?: string }> = ({ w, h, label }) => {
  const hs = 14;
  const handle = (l: number, tp: number) => (
    <div style={{ position: "absolute", left: l - hs / 2, top: tp - hs / 2, width: hs, height: hs, background: "#fff", border: `3px solid ${CC.sel}`, boxSizing: "border-box" }} />
  );
  return (
    <div style={{ position: "absolute", left: "50%", top: "50%", width: w, height: h, transform: "translate(-50%,-50%)", pointerEvents: "none" }}>
      <div style={{ position: "absolute", inset: 0, border: `3px solid ${CC.sel}` }} />
      {handle(0, 0)}
      {handle(w, 0)}
      {handle(0, h)}
      {handle(w, h)}
      {label ? (
        <div style={{ position: "absolute", left: 0, top: -40, background: CC.sel, color: "#fff", fontFamily: SANS, fontWeight: 700, fontSize: 20, padding: "3px 10px", borderRadius: 5, whiteSpace: "nowrap" }}>{label}</div>
      ) : null}
    </div>
  );
};

/** khung chọn đứng riêng, vẽ quanh vùng (x,y,w,h tâm) */
export const Select: React.FC<{ x: number; y: number; w: number; h: number; at: number; until?: number; label?: string }> = ({ x, y, w, h, at, until, label }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const g = kf(t, [at, at + 0.25], [1.08, 1]);
  return (
    <div style={{ position: "absolute", left: x, top: y, width: 0, height: 0, transform: `scale(${g})`, opacity: kf(t, [at, at + 0.15], [0, 1]) * outK(t, until) }}>
      <SelBox w={w} h={h} label={label} />
    </div>
  );
};

/** dây nối cong (bezier) vẽ dần, có chấm đầu và mũi tên cuối */
export const Wire: React.FC<{ from: [number, number]; to: [number, number]; at: number; until?: number; bend?: number; dur?: number; color?: string; dashed?: boolean; vertical?: boolean }> = ({
  from, to, at, until, bend = 0.5, dur = 0.5, color = CC.wire, dashed, vertical,
}) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const [x1, y1] = from;
  const [x2, y2] = to;
  const d = vertical
    ? `M${x1},${y1} C${x1},${y1 + (y2 - y1) * bend} ${x2},${y2 - (y2 - y1) * bend} ${x2},${y2}`
    : `M${x1},${y1} C${x1 + (x2 - x1) * bend},${y1} ${x2 - (x2 - x1) * bend},${y2} ${x2},${y2}`;
  const p = kf(t, [at, at + dur], [0, 1]);
  const len = Math.hypot(x2 - x1, y2 - y1) * 1.4 + 10;
  return (
    <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible", opacity: outK(t, until) }} width={1} height={1}>
      <path d={d} fill="none" stroke={color} strokeWidth={4} strokeLinecap="round" strokeDasharray={dashed ? "10 12" : `${len}`} strokeDashoffset={dashed ? 0 : len * (1 - p)} opacity={dashed ? p : 1} />
      <circle cx={x1} cy={y1} r={7} fill="#fff" stroke={color} strokeWidth={4} />
      {p > 0.98 ? <circle cx={x2} cy={y2} r={7} fill={color} /> : null}
    </svg>
  );
};

/** thẻ chữ nhỏ (chip trắng viền) */
export const Chip: React.FC<{ x: number; y: number; at: number; until?: number; text: string; color?: string; size?: number; dark?: boolean }> = ({ x, y, at, until, text, color = CC.ink, size = 40, dark }) => (
  <Pop x={x} y={y} at={at} until={until}>
    <div
      style={{
        whiteSpace: "nowrap",
        fontFamily: SANS,
        fontWeight: 700,
        fontSize: size,
        color: dark ? "#fff" : color,
        background: dark ? color : "#fff",
        padding: `${size * 0.32}px ${size * 0.6}px`,
        borderRadius: size * 0.35,
        border: dark ? "none" : "3px solid #e2e2df",
        boxShadow: "0 8px 20px rgba(0,0,0,0.10)",
      }}
    >
      {text}
    </div>
  </Pop>
);

/** ô màu + nhãn (như "Off-white / Dark gray") */
export const Swatch: React.FC<{ x: number; y: number; at: number; until?: number; color: string; label: string; size?: number }> = ({ x, y, at, until, color, label, size = 110 }) => (
  <Pop x={x} y={y} at={at} until={until} origin="0% 50%">
    <div style={{ display: "flex", alignItems: "center", gap: 28 }}>
      <div style={{ width: size, height: size, borderRadius: size * 0.2, background: color, boxShadow: "0 10px 24px rgba(0,0,0,0.15)", border: "3px solid rgba(255,255,255,0.8)" }} />
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: size * 0.4, color: CC.gray, whiteSpace: "nowrap" }}>{label}</div>
    </div>
  </Pop>
);

/** thẻ tối dọc (giống khung video 9:16 trong canvas); title có thể [tô đỏ] */
export const Panel: React.FC<{ x: number; y: number; w?: number; h?: number; at: number; until?: number; title?: string; sel?: boolean; children?: React.ReactNode }> = ({
  x, y, w = 420, h = 700, at, until, title, sel, children,
}) => {
  const t = useTime();
  const parts = (title ?? "").split(/(\[[^\]]+\])/).filter(Boolean);
  return (
    <Pop x={x} y={y} at={at} until={until}>
      <div style={{ position: "relative", width: w, height: h }}>
        <div style={{ position: "absolute", inset: 0, borderRadius: 18, background: "radial-gradient(ellipse at 50% 45%, #2a0b0b, #0b0b0b 70%)", boxShadow: "0 24px 50px rgba(0,0,0,0.30)", overflow: "hidden" }}>
          {title ? (
            <div style={{ position: "absolute", top: 34, left: 20, right: 20, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: w * 0.075, lineHeight: 1.25, color: "#fff" }}>
              {parts.map((p, i) =>
                p.startsWith("[") ? (
                  <span key={i} style={{ background: CC.red, padding: "0 8px", borderRadius: 4 }}>{p.slice(1, -1)}</span>
                ) : (
                  <span key={i}>{p}</span>
                ),
              )}
            </div>
          ) : null}
          {children}
        </div>
        {sel && t >= at ? <SelBox w={w + 6} h={h + 6} /> : null}
      </div>
    </Pop>
  );
};

/** số lớn Anton (đếm từ from→to trong [a,b] nếu có) */
export const BigNum: React.FC<{ x: number; y: number; at: number; until?: number; text: string; size?: number; color?: string }> = ({ x, y, at, until, text, size = 160, color = CC.ink }) => (
  <Pop x={x} y={y} at={at} until={until}>
    <div style={{ fontFamily: ANTON, fontSize: size, color, whiteSpace: "nowrap", lineHeight: 1 }}>{text}</div>
  </Pop>
);

/** con trỏ Figma có thẻ tên, đi theo các mốc [t, x, y]; click = nhún */
export const Cursor: React.FC<{ keys: [number, number, number][]; name?: string; color?: string; clicks?: number[]; until?: number; size?: number }> = ({ keys, name = "Bạn", color = CC.orange, clicks = [], until, size = 1 }) => {
  const t = useTime();
  if (t < keys[0][0] || (until !== undefined && t > until)) return null;
  const ts = keys.map((k) => k[0]);
  const x = kf(t, ts, keys.map((k) => k[1]));
  const y = kf(t, ts, keys.map((k) => k[2]));
  const c = clicks.reduce((a, ct) => Math.max(a, kf(t, [ct, ct + 0.08, ct + 0.2], [0, 1, 0])), 0);
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `scale(${size * (1 - 0.15 * c) * kf(t, [ts[0], ts[0] + 0.2], [0, 1])})`, transformOrigin: "0 0", opacity: outK(t, until) }}>
      <svg width={52} height={60} style={{ position: "absolute", left: -6, top: -4, overflow: "visible" }}>
        <path d="M6,4 L6,50 L18,38 L28,58 L36,54 L26,35 L44,35 Z" fill={color} stroke="#fff" strokeWidth={4} strokeLinejoin="round" />
      </svg>
      <div style={{ position: "absolute", left: 40, top: 48, background: color, color: "#fff", fontFamily: SANS, fontWeight: 700, fontSize: 24, padding: "4px 12px", borderRadius: 8, whiteSpace: "nowrap" }}>{name}</div>
    </div>
  );
};

/** thanh chia phần (mỗi phần mọc lần lượt), trả về toạ độ để nối dây */
export const SplitBar: React.FC<{ x: number; y: number; w: number; h?: number; at: number; until?: number; parts: { v: number; color: string; label: string; at?: number }[]; lift?: { i: number; dx: number; dy: number; a: number; b: number } }> = ({
  x, y, w, h = 130, at, until, parts, lift,
}) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const tot = parts.reduce((a, p) => a + p.v, 0);
  let acc = 0;
  return (
    <div style={{ position: "absolute", left: x - w / 2, top: y - h / 2, width: w, height: h, opacity: outK(t, until) }}>
      {parts.map((p, i) => {
        const pw = (p.v / tot) * w;
        const left = acc;
        acc += pw;
        const g = kf(t, [at + i * 0.15, at + i * 0.15 + 0.35], [0, 1]);
        const lp = lift && lift.i === i ? kf(t, [lift.a, lift.b], [0, 1]) : 0;
        const lo = p.at === undefined ? 1 : kf(t, [p.at, p.at + 0.2], [0, 1]);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: left + 4,
              top: 0,
              width: pw - 8,
              height: h,
              borderRadius: 16,
              background: p.color,
              transformOrigin: "0 50%",
              transform: `translate(${(lift?.dx ?? 0) * lp}px, ${(lift?.dy ?? 0) * lp}px) scaleX(${g}) rotate(${lp * (1 - lp) * 16}deg)`,
              boxShadow: lp > 0 ? `0 ${20 * lp}px ${40 * lp}px rgba(0,0,0,0.25)` : "inset 0 3px 0 rgba(255,255,255,0.3)",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              color: "#fff",
              fontFamily: ANTON,
              fontSize: h * 0.36,
              whiteSpace: "nowrap",
              overflow: "hidden",
            }}
          >
            <span style={{ opacity: lo, transform: `scale(${0.6 + 0.4 * lo})`, display: "inline-block" }}>{p.label}</span>
          </div>
        );
      })}
    </div>
  );
};

/** hũ thuỷ tinh có nắp, nước màu dâng tới `level` (0..1), nhãn % trên thân; dùng trong canvas */
export const Jar: React.FC<{ x: number; y: number; at: number; until?: number; color: string; level: number; label?: string; w?: number; h?: number; sel?: boolean; coin?: boolean }> = ({
  x, y, at, until, color, level, label, w = 190, h = 290, sel, coin = true,
}) => {
  const t = useTime();
  const id = `jar${Math.round(x)}_${Math.round(y)}`;
  const lidH = h * 0.1;
  const neck = h * 0.06;
  const top = lidH + neck;
  const bh = h - top;
  const lv = Math.max(0, Math.min(1, level));
  const ly = top + 10 + (bh - 20) * (1 - lv);
  const wave = Math.sin(t * 3 + x) * 5;
  return (
    <Pop x={x} y={y} at={at} until={until}>
      <div style={{ position: "relative", width: w, height: h }}>
        <svg width={w} height={h} style={{ overflow: "visible", filter: "drop-shadow(0 14px 18px rgba(0,0,0,0.15))" }}>
          <defs>
            <clipPath id={id}>
              <rect x={8} y={top + 4} width={w - 16} height={bh - 8} rx={w * 0.2} />
            </clipPath>
          </defs>
          <rect x={4} y={top} width={w - 8} height={bh} rx={w * 0.22} fill="rgba(255,255,255,0.75)" stroke="#cfd3d8" strokeWidth={5} />
          <g clipPath={`url(#${id})`}>
            <path d={`M0,${ly + wave} Q${w / 2},${ly - 12 - wave} ${w},${ly + wave} L${w},${h} L0,${h} Z`} fill={color} />
            <path d={`M0,${ly + wave} Q${w / 2},${ly - 12 - wave} ${w},${ly + wave}`} fill="none" stroke="rgba(255,255,255,0.5)" strokeWidth={5} />
            {coin && lv > 0.05
              ? [0.3, 0.62, 0.45].map((c, i) => (
                  <circle key={i} cx={w * c} cy={Math.max(ly + 26 + i * 22, h - 34 - i * 30)} r={13} fill="#ffd34d" stroke="#d99a00" strokeWidth={3} opacity={0.9} />
                ))
              : null}
          </g>
          <rect x={w * 0.2} y={lidH - 2} width={w * 0.6} height={neck + 6} fill="#e8eaed" stroke="#cfd3d8" strokeWidth={4} />
          <rect x={w * 0.12} y={0} width={w * 0.76} height={lidH} rx={8} fill={CC.ink} />
          <rect x={18} y={top + 18} width={10} height={bh * 0.45} rx={5} fill="rgba(255,255,255,0.8)" />
        </svg>
        {label ? (
          <div style={{ position: "absolute", left: 0, right: 0, top: top + bh * 0.3, textAlign: "center", fontFamily: ANTON, fontSize: w * 0.3, color: "#fff", WebkitTextStroke: `8px ${CC.ink}`, paintOrder: "stroke fill" }}>{label}</div>
        ) : null}
        {sel && t >= at ? <SelBox w={w + 30} h={h + 30} /> : null}
      </div>
    </Pop>
  );
};

/** đồng hồ đếm ngược dạng vòng; `p` = phần đã trôi (0..1), hiện mm:ss còn lại của `total` phút; `tomato` = vỏ quả cà chua (Pomodoro) */
export const Timer: React.FC<{ x: number; y: number; at: number; until?: number; size?: number; total: number; p: number; color?: string; tomato?: boolean; label?: string; sel?: boolean; text?: string }> = ({
  x, y, at, until, size = 300, total, p, color = CC.red, tomato, label, sel, text,
}) => {
  const t = useTime();
  const R = size / 2;
  const rr = R * (tomato ? 0.62 : 0.86);
  const C = 2 * Math.PI * rr;
  const left = Math.max(0, total * 60 * (1 - Math.max(0, Math.min(1, p))));
  const mm = Math.floor(left / 60);
  const ss = Math.floor(left % 60);
  const txt = text ?? `${mm}:${ss.toString().padStart(2, "0")}`;
  return (
    <Pop x={x} y={y} at={at} until={until}>
      <div style={{ position: "relative", width: size, height: size }}>
        <svg width={size} height={size} style={{ overflow: "visible", filter: "drop-shadow(0 14px 20px rgba(0,0,0,0.18))" }}>
          {tomato ? (
            <>
              <ellipse cx={R} cy={R * 1.04} rx={R} ry={R * 0.92} fill="#e8392b" />
              <ellipse cx={R * 0.62} cy={R * 0.62} rx={R * 0.22} ry={R * 0.12} fill="rgba(255,255,255,0.35)" transform={`rotate(-30 ${R * 0.62} ${R * 0.62})`} />
              {[-60, -20, 20, 60, 100].map((a, i) => (
                <ellipse key={i} cx={R} cy={R * 0.06} rx={R * 0.09} ry={R * 0.26} fill="#2f9e44" transform={`rotate(${a} ${R} ${R * 0.14})`} />
              ))}
              <rect x={R - R * 0.05} y={-R * 0.2} width={R * 0.1} height={R * 0.26} rx={R * 0.04} fill="#2b7a37" />
              <circle cx={R} cy={R * 1.04} r={rr + R * 0.1} fill="#fff" />
            </>
          ) : (
            <circle cx={R} cy={R} r={R} fill="#fff" stroke="#e2e2df" strokeWidth={4} />
          )}
          <circle cx={R} cy={tomato ? R * 1.04 : R} r={rr} fill="none" stroke="rgba(0,0,0,0.08)" strokeWidth={R * 0.1} />
          <circle
            cx={R}
            cy={tomato ? R * 1.04 : R}
            r={rr}
            fill="none"
            stroke={tomato ? "#e8392b" : color}
            strokeWidth={R * 0.1}
            strokeLinecap="round"
            strokeDasharray={C}
            strokeDashoffset={C * Math.max(0, Math.min(1, p))}
            transform={`rotate(-90 ${R} ${tomato ? R * 1.04 : R})`}
          />
        </svg>
        <div style={{ position: "absolute", left: 0, right: 0, top: tomato ? R * 1.04 : R, transform: "translateY(-50%)", textAlign: "center", fontFamily: ANTON, fontSize: rr * 0.62, color: CC.ink, lineHeight: 1 }}>{txt}</div>
        {label ? (
          <div style={{ position: "absolute", left: "50%", top: size + 22, transform: "translateX(-50%)", whiteSpace: "nowrap", fontFamily: SANS, fontWeight: 700, fontSize: Math.max(28, size * 0.12), color: CC.gray }}>{label}</div>
        ) : null}
        {sel && t >= at ? <SelBox w={size + 30} h={size + 30} /> : null}
      </div>
    </Pop>
  );
};

/** khung trục đồ thị: hộp tâm (x,y) rộng w cao h, nhãn trục x hai đầu */
export const Axis: React.FC<{ x: number; y: number; w: number; h: number; at: number; until?: number; left?: string; right?: string; base?: string }> = ({ x, y, w, h, at, until, left, right, base }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const p = kf(t, [at, at + 0.4], [0, 1]);
  const L = x - w / 2;
  const B = y + h / 2;
  return (
    <div style={{ position: "absolute", left: 0, top: 0, opacity: outK(t, until) }}>
      <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={1} height={1}>
        <line x1={L} y1={B} x2={L + w * p} y2={B} stroke={CC.ink} strokeWidth={5} strokeLinecap="round" />
        <line x1={L} y1={B} x2={L} y2={B - h * p} stroke={CC.ink} strokeWidth={5} strokeLinecap="round" />
      </svg>
      {left ? <div style={{ position: "absolute", left: L, top: B + 16, transform: "translateX(-50%)", fontFamily: SANS, fontWeight: 700, fontSize: 32, color: CC.gray, whiteSpace: "nowrap", opacity: p }}>{left}</div> : null}
      {right ? <div style={{ position: "absolute", left: L + w, top: B + 16, transform: "translateX(-50%)", fontFamily: SANS, fontWeight: 700, fontSize: 32, color: CC.gray, whiteSpace: "nowrap", opacity: p }}>{right}</div> : null}
      {base ? <div style={{ position: "absolute", left: L - 20, top: B, transform: "translate(-100%,-50%)", fontFamily: SANS, fontWeight: 700, fontSize: 30, color: CC.gray, whiteSpace: "nowrap", opacity: p }}>{base}</div> : null}
    </div>
  );
};

/** đường đồ thị vẽ dần: fn(u) với u∈[0,1], chia theo yMax; `p` = phần đã vẽ; nhãn ở đầu bút */
export const Curve: React.FC<{ x: number; y: number; w: number; h: number; at: number; until?: number; fn: (u: number) => number; yMax: number; p: number; color?: string; label?: string; labelDx?: number; labelDy?: number }> = ({
  x, y, w, h, at, until, fn, yMax, p, color = CC.blue, label, labelDx = 24, labelDy = 0,
}) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const L = x - w / 2;
  const B = y + h / 2;
  const N = 120;
  const pt = (u: number): [number, number] => [L + u * w, B - Math.min(1, fn(u) / yMax) * h];
  const pts = Array.from({ length: N + 1 }, (_, i) => pt(i / N));
  const d = "M" + pts.map(([a, b]) => `${a.toFixed(1)},${b.toFixed(1)}`).join(" L");
  const pp = Math.max(0, Math.min(1, p));
  const [ex, ey] = pt(pp);
  return (
    <div style={{ position: "absolute", left: 0, top: 0, opacity: outK(t, until) }}>
      <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={1} height={1}>
        <path d={d} fill="none" stroke={color} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - pp} />
        {pp > 0.01 ? <circle cx={ex} cy={ey} r={14} fill="#fff" stroke={color} strokeWidth={7} /> : null}
      </svg>
      {label && pp > 0.01 ? (
        <div style={{ position: "absolute", left: ex + labelDx, top: ey + labelDy, transform: "translateY(-50%)", background: color, color: "#fff", fontFamily: ANTON, fontSize: 44, padding: "4px 16px 6px", borderRadius: 10, whiteSpace: "nowrap" }}>{label}</div>
      ) : null}
    </div>
  );
};

const GOLD = "#f5b301";
const AMBER = "#f59e0b";

/** người phẳng kiểu sticker; halo = thời điểm vòng hào quang hiện ra */
export const Avatar: React.FC<{ x: number; y: number; at: number; until?: number; sc?: number; color?: string; halo?: number; tie?: boolean; bubble?: boolean; hair?: string; mood?: "happy" | "angry" | "think" }> = ({
  x, y, at, until, sc = 1, color = CC.blue, halo, tie, bubble, hair = "#2b2118", mood = "happy",
}) => {
  const t = useTime();
  const h = halo === undefined ? 0 : kf(t, [halo, halo + 0.45], [0, 1]);
  const pulse = 0.75 + 0.25 * Math.sin(t * 4);
  return (
    <Pop x={x} y={y} at={at} until={until}>
      <svg width={320 * sc} height={480 * sc} viewBox="0 0 320 480" style={{ overflow: "visible" }}>
        <defs>
          <radialGradient id="haloGlow">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.55} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </radialGradient>
        </defs>
        {h > 0 ? <circle cx={160} cy={170} r={210 * h} fill="url(#haloGlow)" opacity={pulse} /> : null}
        <path d="M40 480 V350 Q40 270 125 270 H195 Q280 270 280 350 V480 Z" fill={color} stroke="#fff" strokeWidth={8} />
        <rect x={138} y={228} width={44} height={50} fill="#e2b48c" />
        {tie ? (
          <>
            <path d="M125 270 L160 330 L195 270 Z" fill="#fff" />
            <path d="M152 282 H168 L174 300 L160 380 L146 300 Z" fill={CC.orange} />
          </>
        ) : null}
        <circle cx={160} cy={165} r={82} fill="#f1c6a0" stroke="#fff" strokeWidth={8} />
        <path d="M80 160 Q82 80 160 80 Q240 80 240 160 Q220 118 160 116 Q102 118 80 160 Z" fill={hair} />
        <circle cx={132} cy={172} r={8} fill={CC.ink} />
        <circle cx={188} cy={172} r={8} fill={CC.ink} />
        {mood === "happy" ? <path d="M136 205 Q160 224 184 205" stroke={CC.ink} strokeWidth={7} fill="none" strokeLinecap="round" /> : mood === "angry" ? (
          <>
            <path d="M138 214 Q160 198 182 214" stroke={CC.ink} strokeWidth={7} fill="none" strokeLinecap="round" />
            <path d="M116 150 L146 162 M204 150 L174 162" stroke={CC.ink} strokeWidth={7} strokeLinecap="round" />
          </>
        ) : <path d="M142 210 H178" stroke={CC.ink} strokeWidth={7} strokeLinecap="round" />}
        {h > 0 ? (
          <ellipse cx={160} cy={58 - 10 * h} rx={92 * h} ry={24 * h} fill="none" stroke={GOLD} strokeWidth={14} style={{ filter: `drop-shadow(0 0 14px ${GOLD})` }} />
        ) : null}
        {bubble ? (
          <g transform="translate(250 40)">
            <rect x={0} y={0} width={150} height={92} rx={30} fill="#fff" stroke={CC.ink} strokeWidth={6} />
            <path d="M24 86 L10 120 L52 90 Z" fill="#fff" stroke={CC.ink} strokeWidth={6} strokeLinejoin="round" />
            <rect x={20} y={80} width={40} height={10} fill="#fff" />
            {[0, 1, 2].map((i) => (
              <circle key={i} cx={42 + i * 33} cy={46} r={10} fill={i === Math.floor(t * 3) % 3 ? CC.orange : CC.ink} />
            ))}
          </g>
        ) : null}
      </svg>
    </Pop>
  );
};

/** túi hàng có logo */
export const Bag: React.FC<{ x: number; y: number; at: number; until?: number; sc?: number; label?: string; color?: string }> = ({ x, y, at, until, sc = 1, label = "TOP", color = AMBER }) => (
  <Pop x={x} y={y} at={at} until={until}>
    <svg width={260 * sc} height={300 * sc} viewBox="0 0 260 300">
      <path d="M85 90 V60 Q85 20 130 20 Q175 20 175 60 V90" fill="none" stroke={CC.ink} strokeWidth={14} strokeLinecap="round" />
      <rect x={20} y={80} width={220} height={210} rx={26} fill={color} stroke="#fff" strokeWidth={8} />
      <circle cx={130} cy={185} r={52} fill="#fff" />
      <text x={130} y={205} textAnchor="middle" fontFamily={ANTON} fontSize={56} fill={color}>
        {label}
      </text>
    </svg>
  </Pop>
);
`````

<!-- FILE: src/lib/hair.tsx -->
`````tsx
// Hình minh họa cho series "Hiểu Đúng Về Tóc" (dùng trong CanvasCard, toạ độ ảo).
// Follicle: lát cắt da đầu (nang tóc, tuyến bã nhờn, dầu bò lên sợi tóc)
// HairHead: đầu người tóc dài, grease 0→1 = tóc bồng sạch → bết dính; zones tô vùng chân tóc / ngọn tóc
// ShampooBottle: chai dầu gội không logo, nhãn đổi được
import React from "react";
import { SANS, kf, useTime } from "./kit";
import { pop } from "./scene";
import { ANTON, CC } from "./canvasCard";

const vis = (t: number, at: number, until?: number) => t >= at && (until === undefined || t < until);
const outK = (t: number, until?: number) => (until === undefined ? 1 : kf(t, [until - 0.2, until], [1, 0]));

export const HC = {
  skinTop: "#efb999",
  dermis: "#f6d5c2",
  fat: "#fbe8c8",
  sheath: "#e39b7c",
  shaft: "#3a2a20",
  papilla: "#e2575a",
  vessel: "#d9484d",
  gland: "#f6c84c",
  glandEdge: "#d9a228",
  oil: "#f2b324",
  green: "#22a06b",
  red: "#e5484d",
};

/** nội suy điểm theo độ dài dọc polyline */
const along = (pts: [number, number][], u: number): [number, number] => {
  const seg: number[] = [];
  let tot = 0;
  for (let i = 1; i < pts.length; i++) {
    const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    seg.push(d);
    tot += d;
  }
  let L = Math.max(0, Math.min(1, u)) * tot;
  for (let i = 0; i < seg.length; i++) {
    if (L <= seg[i]) {
      const k = seg[i] ? L / seg[i] : 0;
      return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k];
    }
    L -= seg[i];
  }
  return pts[pts.length - 1];
};

const Label: React.FC<{ t: number; at?: number; x: number; y: number; px: number; py: number; k: number; text: string; color?: string; dark?: boolean }> = ({ t, at, x, y, px, py, k, text, color = CC.ink, dark }) => {
  if (at === undefined || t < at) return null;
  const s = pop(t, at);
  return (
    <>
      <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible", opacity: Math.min(1, s) }} width={1} height={1}>
        <line x1={x * k} y1={y * k} x2={px * k} y2={py * k} stroke={dark ? color : CC.ink} strokeWidth={4 * k} strokeDasharray={`${10 * k} ${8 * k}`} />
        <circle cx={px * k} cy={py * k} r={10 * k} fill="#fff" stroke={dark ? color : CC.ink} strokeWidth={5 * k} />
      </svg>
      <div
        style={{
          position: "absolute",
          left: x * k,
          top: y * k,
          transform: `translate(-50%,-50%) scale(${s})`,
          whiteSpace: "nowrap",
          fontFamily: SANS,
          fontWeight: 800,
          fontSize: 38 * k,
          color: dark ? "#fff" : color,
          background: dark ? color : "#fff",
          padding: `${10 * k}px ${22 * k}px`,
          borderRadius: 14 * k,
          border: dark ? "none" : `${3 * k}px solid #e2e2df`,
          boxShadow: "0 8px 20px rgba(0,0,0,0.12)",
        }}
      >
        {text}
      </div>
    </>
  );
};

/** lát cắt da đầu 1100x760 (ảo); w = bề rộng hiển thị */
export const Follicle: React.FC<{
  x: number;
  y: number;
  at: number;
  until?: number;
  w?: number;
  oilAt?: number;
  glandAt?: number;
  lblF?: number;
  lblG?: number;
  lblO?: number;
  accent?: string;
}> = ({ x, y, at, until, w = 1100, oilAt, glandAt, lblF, lblG, lblO, accent = "#1565ff" }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const k = w / 1100;
  const h = 760 * k;
  const s = Math.max(0.85, pop(t, at));
  const X = (yy: number) => 560 - (yy - 230) * 0.105;
  const oilK = oilAt === undefined ? 0 : kf(t, [oilAt, oilAt + 2.5], [0, 1]);
  const gP = glandAt !== undefined && t >= glandAt ? 1 + 0.06 * Math.sin((t - glandAt) * 7) * kf(t, [glandAt, glandAt + 0.3], [0, 1]) : 1;
  const oilPath: [number, number][] = [
    [612, 392],
    [590, 345],
    [574, 330],
    [565, 232],
    [578, 140],
    [612, 70],
    [652, 18],
  ];
  const drops = oilAt === undefined || t < oilAt ? [] : Array.from({ length: 8 }, (_, i) => (t - oilAt) * 0.32 - i / 8).filter((p) => p >= 0).map((p) => along(oilPath, p % 1));

  const bgFol = (cx: number, sc: number) => (
    <g transform={`translate(${cx} 230) scale(${sc}) translate(${-cx} -230)`} opacity={0.38}>
      <path d={`M${cx - 30},230 L${cx - 34},560 Q${cx},640 ${cx + 34},560 L${cx + 30},230 Z`} fill={HC.sheath} opacity={0.55} />
      <path d={`M${cx},600 L${cx},230 Q${cx + 10},120 ${cx + 70},20`} stroke={HC.shaft} strokeWidth={18} fill="none" strokeLinecap="round" />
    </g>
  );

  return (
    <div style={{ position: "absolute", left: x - w / 2, top: y - h / 2, width: w, height: h, transform: `scale(${s})`, opacity: outK(t, until) }}>
      <svg width={w} height={h} viewBox="0 0 1100 760" style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <defs>
          <clipPath id="folClip">
            <rect x={0} y={-40} width={1100} height={800} rx={34} />
          </clipPath>
          <linearGradient id="folSkin" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={HC.skinTop} />
            <stop offset="1" stopColor="#f2c6ac" />
          </linearGradient>
        </defs>
        <g clipPath="url(#folClip)">
          {/* các lớp da */}
          <rect x={0} y={230} width={1100} height={60} fill="url(#folSkin)" />
          <rect x={0} y={290} width={1100} height={350} fill={HC.dermis} />
          <rect x={0} y={640} width={1100} height={140} fill={HC.fat} />
          {Array.from({ length: 12 }, (_, i) => (
            <circle key={i} cx={50 + i * 92} cy={700 + (i % 2) * 22} r={34} fill="none" stroke="#efd29c" strokeWidth={4} />
          ))}
          <path d="M0,230 Q275,222 550,230 T1100,230" stroke="#d99272" strokeWidth={5} fill="none" />
          <path d="M240,700 C380,672 450,700 520,662 C590,700 720,684 880,712" stroke={HC.vessel} strokeWidth={11} fill="none" opacity={0.75} strokeLinecap="round" />
          {bgFol(210, 0.8)}
          {bgFol(900, 0.75)}

          {/* nang tóc chính */}
          <path d={`M${X(230) - 42},230 L${X(560) - 40},560 Q${X(610) - 72},640 520,${684} Q${X(610) + 72},640 ${X(560) + 40},560 L${X(230) + 42},230 Z`} fill="#f0b496" stroke={HC.sheath} strokeWidth={6} />
          <ellipse cx={520} cy={655} rx={28} ry={22} fill={HC.papilla} />
          {/* sợi tóc */}
          {oilK > 0 ? <path d="M565,232 Q578,120 652,14" stroke={HC.oil} strokeWidth={40} fill="none" strokeLinecap="round" opacity={0.35 * oilK} /> : null}
          <path d="M520,630 L560,230 Q575,120 650,10" stroke={HC.shaft} strokeWidth={24} fill="none" strokeLinecap="round" />
          <path d="M524,620 L562,240" stroke="#6b5040" strokeWidth={6} fill="none" strokeLinecap="round" />

          {/* tuyến bã nhờn */}
          <g transform={`translate(640 400) scale(${gP}) translate(-640 -400)`}>
            <path d="M610,385 Q592,360 588,336" stroke={HC.glandEdge} strokeWidth={18} fill="none" strokeLinecap="round" />
            {[
              [612, 382, 38],
              [660, 366, 34],
              [668, 418, 40],
              [622, 432, 34],
            ].map(([cx, cy, r], i) => (
              <circle key={i} cx={cx} cy={cy} r={r} fill={HC.gland} stroke={HC.glandEdge} strokeWidth={5} />
            ))}
            {[
              [606, 376],
              [656, 360],
              [664, 410],
              [620, 428],
            ].map(([cx, cy], i) => (
              <circle key={i} cx={cx - 8} cy={cy - 8} r={9} fill="#fff6d0" opacity={0.85} />
            ))}
          </g>

          {/* lớp dầu loang trên mặt da */}
          {oilK > 0 ? <rect x={565 - 340 * oilK} y={221} width={680 * oilK} height={12} rx={6} fill={HC.oil} opacity={0.7} /> : null}
          {drops.map(([dx, dy], i) => (
            <g key={i}>
              <circle cx={dx} cy={dy} r={11} fill={HC.oil} stroke="#fff" strokeWidth={3} />
              <circle cx={dx - 3} cy={dy - 3} r={3.5} fill="#fff" />
            </g>
          ))}
        </g>
        <rect x={0} y={-40} width={1100} height={800} rx={34} fill="none" stroke="#fff" strokeWidth={10} />
      </svg>
      <Label t={t} at={lblF} x={230} y={520} px={X(500) - 40} py={500} k={k} text="Nang tóc" />
      <Label t={t} at={lblG} x={900} y={470} px={690} py={420} k={k} text="Tuyến bã nhờn" dark color={accent} />
      <Label t={t} at={lblO} x={900} y={130} px={760} py={226} k={k} text="Bã nhờn (dầu)" dark color={HC.glandEdge} />
    </div>
  );
};

/** đầu người tóc dài 600x700 (ảo). grease 0 = bồng sạch, 1 = bết dính */
export const HairHead: React.FC<{
  x: number;
  y: number;
  at: number;
  until?: number;
  sc?: number;
  grease?: number;
  hair?: string;
  shirt?: string;
  scalpAt?: number;
  endsAt?: number;
  accent?: string;
  mood?: "happy" | "sad";
  /** thời điểm bắt đầu đưa tay gãi đỉnh đầu (gàu rơi lả tả) */
  scratch?: number;
  scratchUntil?: number;
  /** head = gãi đỉnh đầu, shoulder = phủi vai áo, massage = xoa nhẹ (chậm, không rơi gàu) */
  scratchMode?: "head" | "shoulder" | "massage" | "itch";
  /** vảy gàu nằm sẵn trên tóc và vai */
  dandruff?: boolean;
}> = ({ x, y, at, until, sc = 1, grease = 0, hair = "#3b2a20", shirt = "#64748b", scalpAt, endsAt, accent = "#1565ff", mood, scratch, scratchUntil, scratchMode = "head", dandruff }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const g = Math.max(0, Math.min(1, grease));
  const W = 168 - 34 * g;
  const H = 236 - 46 * g;
  const s = Math.max(0.85, pop(t, at));
  const md = mood ?? (g > 0.5 ? "sad" : "happy");
  const sz = scalpAt !== undefined ? kf(t, [scalpAt, scalpAt + 0.6], [0, 1]) : 0;
  const ez = endsAt !== undefined ? kf(t, [endsAt, endsAt + 0.6], [0, 1]) : 0;
  const strands = [-0.75, -0.45, 0.45, 0.75];
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${s * sc})`, opacity: outK(t, until) }}>
      <svg width={600} height={700} viewBox="-300 -330 600 700" style={{ overflow: "visible" }}>
        {/* vai */}
        <path d="M-230,370 V320 Q-230,230 -120,220 H120 Q230,230 230,320 V370 Z" fill={shirt} stroke="#fff" strokeWidth={8} />
        <rect x={-34} y={150} width={68} height={80} fill="#e2b48c" />
        {/* tóc sau */}
        <path d={`M${-W},-10 C${-W},${-H} ${W},${-H} ${W},-10 L${W + 14 - 20 * g},250 Q0,${300 - 20 * g} ${-W - 14 + 20 * g},250 Z`} fill={hair} stroke="#fff" strokeWidth={8} />
        {strands.map((u, i) => (
          <path key={i} d={`M${u * W},40 Q${u * W * (1.05 - 0.1 * g)},150 ${u * (W + 6)},245`} stroke={g > 0.4 ? "#1d140f" : "#5a4334"} strokeWidth={g > 0.4 ? 7 : 4} fill="none" strokeLinecap="round" opacity={0.6 + 0.3 * g} />
        ))}
        {/* mặt */}
        <ellipse cx={0} cy={30} rx={100} ry={122} fill="#f1c6a0" stroke="#fff" strokeWidth={8} />
        <circle cx={-36} cy={40} r={9} fill={CC.ink} />
        <circle cx={36} cy={40} r={9} fill={CC.ink} />
        {md === "happy" ? (
          <path d="M-26,88 Q0,108 26,88" stroke={CC.ink} strokeWidth={7} fill="none" strokeLinecap="round" />
        ) : (
          <path d="M-24,100 Q0,86 24,100" stroke={CC.ink} strokeWidth={7} fill="none" strokeLinecap="round" />
        )}
        {/* mái trên */}
        <path d={`M${-W + 50},-6 C${-W + 30},${-H + 40} ${W - 30},${-H + 40} ${W - 50},-6 Q${60},${-70 + 20 * g} 0,${-56 + 14 * g} Q${-60},${-70 + 20 * g} ${-W + 50},-6 Z`} fill={hair} />
        {/* bóng sáng: sạch = mềm rộng, bết = vệt bóng gắt */}
        <path d={`M${-W * 0.55},${-H * 0.62} Q0,${-H * 0.86} ${W * 0.55},${-H * 0.62}`} stroke="#fff" strokeWidth={g > 0.4 ? 9 : 22} fill="none" strokeLinecap="round" opacity={g > 0.4 ? 0.85 * g : 0.16} />
        {g > 0.4
          ? [
              [-W * 0.7, 30],
              [W * 0.66, 70],
              [W * 0.4, -H * 0.5],
            ].map(([cx, cy], i) => (
              <g key={i} opacity={kf(g, [0.4, 0.8], [0, 1])}>
                <path d={`M${cx},${cy - 16} Q${cx + 12},${cy + 4} ${cx},${cy + 12} Q${cx - 12},${cy + 4} ${cx},${cy - 16} Z`} fill={HC.oil} stroke="#fff" strokeWidth={3} />
              </g>
            ))
          : null}
        {/* tay gãi đầu + gàu rơi */}
        {dandruff
          ? [
              [-70, -H * 0.55], [20, -H * 0.62], [80, -H * 0.5], [-120, -40], [130, -20], [-140, 120], [140, 160], [-180, 250], [-120, 262], [150, 255], [190, 270], [-60, 300],
            ].map(([fx, fy], i) => (
              <path key={"dd" + i} transform={`translate(${fx} ${fy}) rotate(${i * 47})`} d="M-8,-3 L-2,-7 L7,-4 L9,2 L3,6 L-5,4 Z" fill="#fff" stroke="#cfc8bd" strokeWidth={2} />
            ))
          : null}
        {scratch !== undefined && t >= scratch && (scratchUntil === undefined || t < scratchUntil)
          ? (() => {
              const up = kf(t, [scratch, scratch + 0.25], [0, 1]);
              const sh = scratchMode === "shoulder";
              const spd = scratchMode === "massage" ? 6 : sh ? 11 : 18;
              const wig = Math.sin((t - scratch) * spd) * (sh ? 34 : 22) * up;
              const tx = sh ? -120 : 60;
              const ty = sh ? 222 : -H * 0.72;
              const hx = 200 + (tx - 200) * up + wig;
              const hy = 250 + (ty - 250) * up;
              const noFlake = scratchMode === "massage" || scratchMode === "itch";
              return (
                <g>
                  {(noFlake ? [] : Array.from({ length: 14 }, (_, i) => i)).map((i) => {
                    const u = ((t - scratch) * 0.7 + i / 14) % 1;
                    const fx = sh ? -210 + ((i * 37) % 170) : -110 + ((i * 53) % 220);
                    const fy0 = sh ? 230 : -H * 0.6;
                    const fall = sh ? 150 : 380;
                    return (
                      <path
                        key={i}
                        transform={`translate(${fx + Math.sin(u * 9 + i) * 10} ${fy0 + u * fall}) rotate(${i * 40 + u * 200})`}
                        d="M-9,-3 L-2,-8 L8,-5 L10,2 L3,7 L-6,5 Z"
                        fill="#ffffff"
                        stroke="#cfc8bd"
                        strokeWidth={2}
                        opacity={up * (1 - u * 0.5)}
                      />
                    );
                  })}
                  <path d={`M230,330 Q${hx + 150},${hy + 140} ${hx + 18},${hy + 24}`} stroke={shirt} strokeWidth={40} fill="none" strokeLinecap="round" />
                  <circle cx={hx} cy={hy} r={38} fill="#f1c6a0" stroke="#fff" strokeWidth={7} />
                  {[-20, -4, 12].map((dx, i) => (
                    <path key={i} d={`M${hx + dx},${hy - 20} l-6,-26`} stroke="#f1c6a0" strokeWidth={15} strokeLinecap="round" />
                  ))}
                </g>
              );
            })()
          : null}
        {/* vùng chân tóc / da đầu */}
        {sz > 0 ? (
          <path d={`M${-W + 20},-20 C${-W + 10},${-H + 10} ${W - 10},${-H + 10} ${W - 20},-20`} stroke={accent} strokeWidth={30} fill="none" strokeLinecap="round" opacity={0.85} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - sz} />
        ) : null}
        {/* vùng giữa thân đến ngọn */}
        {ez > 0 ? (
          <>
            <path d={`M${-W - 2},110 L${-W - 4},250`} stroke={HC.green} strokeWidth={30} strokeLinecap="round" opacity={0.85 * ez} />
            <path d={`M${W + 2},110 L${W + 4},250`} stroke={HC.green} strokeWidth={30} strokeLinecap="round" opacity={0.85 * ez} />
          </>
        ) : null}
      </svg>
    </div>
  );
};

/** chai dầu gội 300x520 (ảo), nhãn 2 dòng bằng \n */
export const ShampooBottle: React.FC<{ x: number; y: number; at: number; until?: number; sc?: number; color?: string; label: string; sub?: string; rot?: number }> = ({
  x, y, at, until, sc = 1, color = "#1565ff", label, sub, rot = 0,
}) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const s = Math.max(0.85, pop(t, at)) * sc;
  const lines = label.split("\n");
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${s}) rotate(${rot}deg)`, opacity: outK(t, until) }}>
      <svg width={300} height={520} viewBox="0 0 300 520" style={{ overflow: "visible" }}>
        <defs>
          <linearGradient id={`bot${color.slice(1)}`} x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor={color} />
            <stop offset="0.55" stopColor={color} stopOpacity={0.85} />
            <stop offset="1" stopColor={color} />
          </linearGradient>
        </defs>
        <ellipse cx={150} cy={508} rx={120} ry={14} fill="rgba(0,0,0,0.12)" />
        <rect x={128} y={20} width={44} height={70} rx={8} fill={CC.ink} />
        <path d="M128,30 H70 Q58,30 58,42 V50 H128 Z" fill={CC.ink} />
        <rect x={100} y={84} width={100} height={52} rx={12} fill="#2b2b2b" />
        <rect x={40} y={130} width={220} height={370} rx={56} fill={`url(#bot${color.slice(1)})`} stroke="#fff" strokeWidth={8} />
        <rect x={66} y={168} width={22} height={290} rx={11} fill="#fff" opacity={0.28} />
        <rect x={74} y={232} width={152} height={196} rx={18} fill="#fff" />
      </svg>
      <div style={{ position: "absolute", left: 74, top: 232, width: 152, height: 196, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", textAlign: "center" }}>
        {lines.map((l, i) => (
          <div key={i} style={{ fontFamily: ANTON, fontSize: 44, lineHeight: 1.05, color: i === 0 ? CC.ink : color }}>
            {l}
          </div>
        ))}
        {sub ? <div style={{ marginTop: 10, fontFamily: SANS, fontWeight: 700, fontSize: 17, color: CC.soft, lineHeight: 1.2, padding: "0 8px" }}>{sub}</div> : null}
      </div>
    </div>
  );
};

/** cận cảnh da đầu 900x560 (ảo): vảy gàu, móng tay gãi qua lại, vết xước đỏ, vạch ngứa */
export const ScratchZoom: React.FC<{
  x: number;
  y: number;
  at: number;
  until?: number;
  w?: number;
  scratchFrom?: number;
  scratchTo?: number;
  woundAt?: number;
  itchAt?: number;
  lblW?: number;
  lblWText?: string;
}> = ({ x, y, at, until, w = 900, scratchFrom, scratchTo, woundAt, itchAt, lblW, lblWText = "Trầy xước" }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const k = w / 900;
  const h = 560 * k;
  const s = Math.max(0.85, pop(t, at));
  const scratching = scratchFrom !== undefined && t >= scratchFrom && (scratchTo === undefined || t < scratchTo);
  const fx = scratching ? Math.sin((t - (scratchFrom ?? 0)) * 16) * 70 : 0;
  const wound = woundAt === undefined ? 0 : kf(t, [woundAt, woundAt + 0.5], [0, 1]);
  const itch = itchAt !== undefined && t >= itchAt ? 0.6 + 0.4 * Math.sin((t - itchAt) * 10) : 0;
  const shafts = [90, 190, 300, 420, 540, 650, 760, 840];
  const flakes: [number, number, number][] = [
    [140, 330, 1], [250, 250, 0.8], [330, 400, 1.2], [470, 300, 0.9], [560, 420, 1], [640, 260, 1.1], [730, 380, 0.8], [210, 450, 0.9], [400, 200, 0.7], [800, 470, 1],
  ];
  return (
    <div style={{ position: "absolute", left: x - w / 2, top: y - h / 2, width: w, height: h, transform: `scale(${s})`, opacity: outK(t, until) }}>
      <svg width={w} height={h} viewBox="0 0 900 560" style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <defs>
          <clipPath id="scrClip">
            <rect x={0} y={0} width={900} height={560} rx={34} />
          </clipPath>
          <radialGradient id="scrSkin" cx="50%" cy="45%" r="70%">
            <stop offset="0" stopColor="#f6d0b6" />
            <stop offset="1" stopColor="#e9b493" />
          </radialGradient>
        </defs>
        <g clipPath="url(#scrClip)">
          <rect x={0} y={0} width={900} height={560} fill="url(#scrSkin)" />
          {wound > 0 ? <ellipse cx={450} cy={330} rx={260} ry={130} fill={HC.red} opacity={0.22 * wound} /> : null}
          {shafts.map((sx, i) => (
            <g key={i}>
              <ellipse cx={sx} cy={500 - (i % 3) * 140} rx={9} ry={5} fill="#c98d6e" />
              <path d={`M${sx},${500 - (i % 3) * 140} q-30,-120 -10,-${520 - (i % 3) * 140}`} stroke={HC.shaft} strokeWidth={9} fill="none" strokeLinecap="round" />
            </g>
          ))}
          {flakes.map(([fx0, fy, sc], i) => (
            <path key={i} transform={`translate(${fx0} ${fy}) scale(${sc}) rotate(${i * 37})`} d="M-22,-8 L-6,-18 L16,-12 L24,4 L8,16 L-14,12 Z" fill="#fbfaf7" stroke="#e2ddd4" strokeWidth={3} />
          ))}
          {wound > 0
            ? [0, 1, 2, 3].map((i) => (
                <path key={i} d={`M${300 + i * 70},${250 + i * 8} L${380 + i * 70},${420 - i * 6}`} stroke={HC.red} strokeWidth={9} strokeLinecap="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - wound} opacity={0.9} />
              ))
            : null}
          {itch > 0
            ? [
                [230, 190],
                [690, 200],
                [720, 470],
              ].map(([ix, iy], i) => (
                <path key={i} d={`M${ix - 30},${iy} l15,-15 l15,15 l15,-15 l15,15`} stroke={HC.red} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={itch} />
              ))
            : null}
        </g>
        {/* ngón tay + móng */}
        {scratchFrom !== undefined && t >= scratchFrom - 0.3 ? (
          <g transform={`translate(${560 + fx} ${300}) rotate(-35)`} opacity={kf(t, [scratchFrom - 0.3, scratchFrom], [0, 1])}>
            <rect x={-46} y={-10} width={92} height={420} rx={46} fill="#eab38f" stroke="#fff" strokeWidth={8} />
            <path d="M-30,30 Q-32,-2 0,-4 Q32,-2 30,30 L30,70 Q0,80 -30,70 Z" fill="#f8d9d0" stroke="#e7b9ad" strokeWidth={4} />
            <path d="M-30,30 Q-32,-2 0,-4 Q32,-2 30,30 Q0,18 -30,30 Z" fill="#fff" />
          </g>
        ) : null}
        <rect x={0} y={0} width={900} height={560} rx={34} fill="none" stroke="#fff" strokeWidth={10} />
      </svg>
      <Label t={t} at={lblW} x={170} y={90} px={340} py={300} k={k} text={lblWText} dark color={HC.red} />
    </div>
  );
};

/** lát cắt mặt da 1100x700 (ảo): nấm Malassezia ăn dầu → chất kích ứng → lớp sừng bong thành vảy */
export const Microbe: React.FC<{
  x: number;
  y: number;
  at: number;
  until?: number;
  w?: number;
  yeastAt?: number;
  eatAt?: number;
  irritAt?: number;
  flakeAt?: number;
  lblY?: number;
  lblI?: number;
  lblF?: number;
  accent?: string;
}> = ({ x, y, at, until, w = 1100, yeastAt, eatAt, irritAt, flakeAt, lblY, lblI, lblF }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const k = w / 1100;
  const h = 700 * k;
  const s = Math.max(0.85, pop(t, at));
  const SURF = 430;
  const yeasts = [170, 390, 610, 830, 1000];
  const eat = eatAt === undefined ? 0 : kf(t, [eatAt, eatAt + 2], [0, 1]);
  const drops = [100, 260, 330, 480, 540, 700, 760, 900, 960];
  const tiles = Array.from({ length: 11 }, (_, i) => i);
  const PURPLE = "#7c5cff";
  return (
    <div style={{ position: "absolute", left: x - w / 2, top: y - h / 2, width: w, height: h, transform: `scale(${s})`, opacity: outK(t, until) }}>
      <svg width={w} height={h} viewBox="0 0 1100 700" style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <defs>
          <clipPath id="micClip">
            <rect x={0} y={0} width={1100} height={700} rx={34} />
          </clipPath>
        </defs>
        <g clipPath="url(#micClip)">
          <rect x={0} y={0} width={1100} height={700} fill="#f7f4ef" />
          <rect x={0} y={SURF + 66} width={1100} height={300} fill={HC.skinTop} />
          <rect x={0} y={SURF + 140} width={1100} height={300} fill={HC.dermis} />
          {/* lớp sừng: 2 hàng dưới cố định */}
          {[1, 2].map((r) =>
            tiles.map((i) => <rect key={`${r}-${i}`} x={i * 104 - (r % 2) * 52} y={SURF + r * 22} width={100} height={20} rx={6} fill="#f4cdb5" stroke="#e3ad8f" strokeWidth={3} />),
          )}
          {/* hàng trên cùng: bong ra thành vảy */}
          {tiles.map((i) => {
            const d = flakeAt === undefined ? 0 : kf(t, [flakeAt + i * 0.12, flakeAt + i * 0.12 + 2.2], [0, 1]);
            const lift = d * (260 + (i % 3) * 40);
            return (
              <rect
                key={"top" + i}
                x={i * 104}
                y={SURF - lift}
                width={100}
                height={20}
                rx={6}
                fill={d > 0.15 ? "#ffffff" : "#f4cdb5"}
                stroke={d > 0.15 ? "#dcd6cc" : "#e3ad8f"}
                strokeWidth={3}
                transform={`rotate(${d * (i % 2 ? 24 : -20)} ${i * 104 + 50} ${SURF - lift + 10})`}
                opacity={1 - Math.max(0, d - 0.8) * 3}
              />
            );
          })}
          {/* màng dầu + giọt dầu */}
          <rect x={0} y={SURF - 12} width={1100} height={12} fill={HC.oil} opacity={0.45 * (1 - 0.6 * eat)} />
          {drops.map((dx, i) => {
            const r = 14 * (1 - eat * (i % 2 ? 1 : 0.7));
            return r > 1 ? <circle key={i} cx={dx} cy={SURF - 22} r={r} fill={HC.oil} stroke="#fff" strokeWidth={3} /> : null;
          })}
          {/* sợi tóc */}
          <path d={`M300,${SURF + 200} L300,${SURF} Q300,200 360,0`} stroke={HC.shaft} strokeWidth={22} fill="none" strokeLinecap="round" />
          <path d={`M820,${SURF + 200} L820,${SURF} Q826,220 880,0`} stroke={HC.shaft} strokeWidth={22} fill="none" strokeLinecap="round" />
          {/* chất kích ứng */}
          {irritAt !== undefined && t >= irritAt
            ? yeasts.flatMap((yx, j) =>
                [0, 1, 2].map((m) => {
                  const u = ((t - irritAt) * 0.6 + m / 3 + j * 0.13) % 1;
                  return <circle key={`${j}-${m}`} cx={yx + (m - 1) * 26} cy={SURF - 30 + u * 150} r={8} fill={HC.red} opacity={kf(t, [irritAt, irritAt + 0.4], [0, 1]) * (1 - u * 0.6)} />;
                }),
              )
            : null}
          {/* nấm men */}
          {yeasts.map((yx, j) => {
            if (yeastAt === undefined || t < yeastAt + j * 0.12) return null;
            const ps = pop(t, yeastAt + j * 0.12);
            const wob = Math.sin(t * 3 + j) * 6;
            const cy = SURF - 46;
            return (
              <g key={j} transform={`translate(${yx + wob} ${cy}) scale(${ps})`}>
                <ellipse cx={0} cy={0} rx={40} ry={30} fill={PURPLE} stroke="#fff" strokeWidth={5} />
                <ellipse cx={38} cy={-18} rx={17} ry={14} fill={PURPLE} stroke="#fff" strokeWidth={4} />
                <circle cx={-8} cy={-2} r={10} fill="#b9a7ff" />
                {eat > 0 && eat < 1 ? <path d={`M-14,14 Q0,${22 + 6 * Math.sin(t * 12)} 14,14`} stroke="#fff" strokeWidth={4} fill="none" strokeLinecap="round" /> : null}
              </g>
            );
          })}
        </g>
        <rect x={0} y={0} width={1100} height={700} rx={34} fill="none" stroke="#fff" strokeWidth={10} />
      </svg>
      <Label t={t} at={lblY} x={560} y={260} px={610} py={SURF - 60} k={k} text="Nấm Malassezia" dark color={PURPLE} />
      <Label t={t} at={lblI} x={190} y={640} px={170} py={SURF + 70} k={k} text="Chất gây kích ứng" dark color={HC.red} />
      <Label t={t} at={lblF} x={900} y={110} px={760} py={200} k={k} text="Vảy gàu" />
    </div>
  );
};

/** đầu nhìn từ trên xuống 400x440 (ảo), trán ở phía trên. patch/part/recede/red: 0→1 */
export const TopHead: React.FC<{
  x: number;
  y: number;
  at: number;
  until?: number;
  sc?: number;
  patch?: number;
  part?: number;
  recede?: number;
  red?: number;
  itch?: boolean;
  fall?: number;
  hair?: string;
}> = ({ x, y, at, until, sc = 1, patch = 0, part = 0, recede = 0, red = 0, itch, fall, hair = "#3b2a20" }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const s = Math.max(0.85, pop(t, at)) * sc;
  const RX = 150;
  const RY = 175;
  const dots: [number, number][] = [];
  for (let gy = -RY + 14; gy < RY; gy += 17) {
    for (let gx = -RX + 10; gx < RX; gx += 17) {
      const ox = gx + ((Math.round(gy / 17) % 2) * 8);
      if ((ox * ox) / ((RX - 14) * (RX - 14)) + (gy * gy) / ((RY - 14) * (RY - 14)) > 1) continue;
      if (Math.abs(ox) < 4 + 34 * part) continue;
      if (gy < -RY + 20 + recede * 90 - Math.abs(ox) * 0.25 * recede) continue;
      const dx = ox - 55;
      const dy = gy - 40;
      if (patch > 0 && dx * dx + dy * dy < (58 * patch) * (58 * patch)) continue;
      dots.push([ox, gy]);
    }
  }
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${s})`, opacity: outK(t, until) }}>
      <svg width={400} height={440} viewBox="-200 -220 400 440" style={{ overflow: "visible" }}>
        <ellipse cx={-RX - 6} cy={10} rx={16} ry={34} fill="#e9b893" stroke="#fff" strokeWidth={5} />
        <ellipse cx={RX + 6} cy={10} rx={16} ry={34} fill="#e9b893" stroke="#fff" strokeWidth={5} />
        <path d={`M-18,${-RY + 4} Q0,${-RY - 26} 18,${-RY + 4} Z`} fill="#e9b893" />
        <ellipse cx={0} cy={0} rx={RX} ry={RY} fill="#f1c6a0" stroke="#fff" strokeWidth={8} />
        {red > 0 ? <ellipse cx={0} cy={0} rx={RX - 10} ry={RY - 10} fill={HC.red} opacity={0.3 * red} /> : null}
        {dots.map(([dx, dy], i) => (
          <circle key={i} cx={dx} cy={dy} r={5.5} fill={hair} />
        ))}
        {itch
          ? [
              [-60, -40],
              [50, 70],
            ].map(([ix, iy], i) => (
              <path key={i} d={`M${ix - 26},${iy} l13,-13 l13,13 l13,-13 l13,13`} stroke={HC.red} strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={0.6 + 0.4 * Math.sin(t * 10)} />
            ))
          : null}
        {fall !== undefined && t >= fall
          ? Array.from({ length: 10 }, (_, i) => {
              const u = ((t - fall) * 0.6 + i / 10) % 1;
              const fx = -120 + ((i * 29) % 240);
              return <path key={"f" + i} d={`M${fx},${-60 + u * 320} q10,-12 4,-28`} stroke={hair} strokeWidth={4} fill="none" strokeLinecap="round" opacity={1 - u} />;
            })
          : null}
      </svg>
    </div>
  );
};

const arcPath = (r: number, a0: number, a1: number) => {
  const p = (a: number) => [Math.sin((a * Math.PI) / 180) * r, -Math.cos((a * Math.PI) / 180) * r];
  const [x0, y0] = p(a0);
  const [x1, y1] = p(a1);
  return `M${x0.toFixed(1)},${y0.toFixed(1)} A${r},${r} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${x1.toFixed(1)},${y1.toFixed(1)}`;
};

/** vòng đời sợi tóc: MỌC (lớn) → CHUYỂN TIẾP → NGHỈ → RỤNG. active = chỉ số pha đang sáng (-1 = tất cả) */
export const CycleRing: React.FC<{
  x: number;
  y: number;
  at: number;
  until?: number;
  r?: number;
  needle?: number;
  active?: number;
  crowd?: number;
  accent?: string;
}> = ({ x, y, at, until, r = 260, needle, active = -1, crowd = 0, accent = "#1565ff" }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const s = Math.max(0.85, pop(t, at));
  const P = [
    { a0: 0, a1: 250, c: accent, l: "MỌC", sub: "2–7 năm" },
    { a0: 252, a1: 282, c: "#f5a524", l: "CHUYỂN TIẾP", sub: "~2–3 tuần" },
    { a0: 284, a1: 344, c: "#14b8a6", l: "NGHỈ", sub: "~3 tháng" },
    { a0: 346, a1: 359, c: HC.red, l: "RỤNG", sub: "" },
  ];
  const lab = (a: number, rr: number) => [Math.sin((a * Math.PI) / 180) * rr, -Math.cos((a * Math.PI) / 180) * rr];
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${s})`, opacity: outK(t, until) }}>
      <svg width={2 * r + 400} height={2 * r + 300} viewBox={`${-r - 200} ${-r - 150} ${2 * r + 400} ${2 * r + 300}`} style={{ overflow: "visible" }}>
        <circle r={r} fill="none" stroke="rgba(0,0,0,0.06)" strokeWidth={70} />
        {P.map((p, i) => (
          <path key={i} d={arcPath(r, p.a0, p.a1)} stroke={p.c} strokeWidth={active === -1 || active === i ? 70 : 54} fill="none" opacity={active === -1 || active === i ? 1 : 0.28} strokeLinecap="butt" />
        ))}
        {crowd > 0
          ? Array.from({ length: 16 }, (_, i) => {
              const a0 = 20 + i * 14;
              const a = a0 + (300 + (i % 4) * 10 - a0) * Math.min(1, Math.max(0, crowd * 1.4 - i * 0.025));
              const [cx, cy] = lab(a, r);
              return <circle key={i} cx={cx} cy={cy} r={13} fill="#fff" stroke={CC.ink} strokeWidth={4} />;
            })
          : null}
        {P.map((p, i) => {
          const am = (p.a0 + p.a1) / 2;
          const [lx, ly] = lab(i === 0 ? 125 : am, r + (i === 0 ? 120 : 115));
          return (
            <g key={"l" + i} opacity={active === -1 || active === i ? 1 : 0.4}>
              <text x={lx} y={ly} textAnchor="middle" fontFamily={ANTON} fontSize={50} fill={p.c} stroke="#fff" strokeWidth={8} paintOrder="stroke">
                {p.l}
              </text>
              {p.sub ? (
                <text x={lx} y={ly + 40} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={32} fill={CC.gray} stroke="#fff" strokeWidth={6} paintOrder="stroke">
                  {p.sub}
                </text>
              ) : null}
            </g>
          );
        })}
        <text x={0} y={-10} textAnchor="middle" fontFamily={ANTON} fontSize={48} fill={CC.ink}>VÒNG ĐỜI</text>
        <text x={0} y={46} textAnchor="middle" fontFamily={ANTON} fontSize={48} fill={accent}>SỢI TÓC</text>
        {needle !== undefined ? (
          <g transform={`rotate(${needle})`}>
            <line x1={0} y1={-r + 70} x2={0} y2={-r - 50} stroke={CC.ink} strokeWidth={10} strokeLinecap="round" />
            <circle cx={0} cy={-r} r={20} fill="#fff" stroke={CC.ink} strokeWidth={7} />
          </g>
        ) : null}
      </svg>
    </div>
  );
};

/** mặt cắt ngang sợi tóc (r≈300 ảo): biểu bì / vỏ / tủy. active: -1 tất cả, 0 biểu bì, 1 vỏ, 2 tủy */
export const HairCross: React.FC<{ x: number; y: number; at: number; until?: number; sc?: number; active?: number; noMedulla?: number; accent?: string }> = ({
  x, y, at, until, sc = 1, active = -1, noMedulla = 0, accent = "#1565ff",
}) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const s = Math.max(0.85, pop(t, at)) * sc;
  const op = (i: number) => (active === -1 || active === i ? 1 : 0.3);
  const fibers: [number, number][] = [];
  for (let gy = -250; gy <= 250; gy += 34) for (let gx = -250; gx <= 250; gx += 34) {
    const d = Math.hypot(gx + ((gy / 34) % 2) * 17, gy);
    if (d < 245 && d > 100) fibers.push([gx + ((gy / 34) % 2) * 17, gy]);
  }
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${s})`, opacity: outK(t, until) }}>
      <svg width={700} height={700} viewBox="-350 -350 700 700" style={{ overflow: "visible" }}>
        {/* biểu bì: các vảy chồng */}
        <g opacity={op(0)}>
          <circle r={300} fill="#c99a74" stroke="#fff" strokeWidth={8} />
          {[296, 282, 268].map((rr, j) =>
            Array.from({ length: 18 }, (_, i) => {
              const a0 = (i * 20 + j * 7) * (Math.PI / 180);
              const a1 = a0 + 0.42;
              return <path key={`${j}-${i}`} d={`M${Math.cos(a0) * rr},${Math.sin(a0) * rr} A${rr},${rr} 0 0 1 ${Math.cos(a1) * rr},${Math.sin(a1) * rr}`} stroke="#8a5a3c" strokeWidth={5} fill="none" />;
            }),
          )}
          {active === 0 ? <circle r={300} fill="none" stroke={accent} strokeWidth={12} /> : null}
        </g>
        {/* vỏ: bó sợi keratin + sắc tố */}
        <g opacity={op(1)}>
          <circle r={255} fill="#e7c3a0" />
          {fibers.map(([fx, fy], i) => (
            <circle key={i} cx={fx} cy={fy} r={14} fill="#f3d9bf" stroke="#c99a74" strokeWidth={3} />
          ))}
          {fibers.filter((_, i) => i % 5 === 0).map(([fx, fy], i) => (
            <ellipse key={"m" + i} cx={fx + 8} cy={fy + 6} rx={7} ry={4} fill="#4a2c1d" />
          ))}
          {active === 1 ? <circle r={255} fill="none" stroke={accent} strokeWidth={12} /> : null}
        </g>
        {/* tủy */}
        <g opacity={op(2) * (1 - noMedulla * 0.85)}>
          <circle r={95} fill="#f7ede2" stroke="#c99a74" strokeWidth={4} />
          {[[-30, -30, 26], [28, -24, 22], [-20, 30, 24], [34, 28, 20], [0, 0, 16]].map(([cx, cy, rr], i) => (
            <circle key={i} cx={cx} cy={cy} r={rr} fill="#fff" stroke="#e2cdb6" strokeWidth={3} />
          ))}
          {active === 2 ? <circle r={95} fill="none" stroke={accent} strokeWidth={10} /> : null}
        </g>
      </svg>
    </div>
  );
};

/** sợi tóc nhìn ngang, vảy biểu bì mở (open 0→1); coat 0→1 = lớp dầu xả phủ ngoài */
export const Cuticle: React.FC<{ x: number; y: number; at: number; until?: number; w?: number; open?: number; coat?: number; split?: number; accent?: string }> = ({
  x, y, at, until, w = 1100, open = 0, coat = 0, split = 0, accent = "#1565ff",
}) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const s = Math.max(0.85, pop(t, at));
  const k = w / 1100;
  const N = 15;
  const scale = (i: number, top: boolean) => {
    const sx = -540 + i * 72;
    const sy = top ? -80 : 80;
    const ang = (top ? -1 : 1) * open * (16 + (i % 3) * 6);
    return (
      <path
        key={`${top ? "t" : "b"}${i}`}
        transform={`rotate(${ang} ${sx} ${sy})`}
        d={top ? `M${sx},${sy} L${sx + 96},${sy - 4} Q${sx + 104},${sy + 8} ${sx + 92},${sy + 18} L${sx},${sy + 16} Z` : `M${sx},${sy} L${sx + 96},${sy + 4} Q${sx + 104},${sy - 8} ${sx + 92},${sy - 18} L${sx},${sy - 16} Z`}
        fill="#b9865f"
        stroke="#6b4630"
        strokeWidth={4}
      />
    );
  };
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${s * k})`, opacity: outK(t, until) }}>
      <svg width={1200} height={420} viewBox="-600 -210 1200 420" style={{ overflow: "visible" }}>
        {split > 0 ? (
          <>
            <path d={`M300,-80 L560,${-80 - 90 * split} L560,${-10 - 90 * split} L300,0 Z`} fill="#9a6a48" />
            <path d={`M300,0 L560,${10 + 90 * split} L560,${80 + 90 * split} L300,80 Z`} fill="#9a6a48" />
            <rect x={-560} y={-80} width={860} height={160} fill="#9a6a48" />
          </>
        ) : (
          <rect x={-560} y={-80} width={1120} height={160} rx={20} fill="#9a6a48" />
        )}
        {[-40, 0, 40].map((ly) => (
          <line key={ly} x1={-540} y1={ly} x2={split > 0 ? 290 : 540} y2={ly} stroke="#7d5236" strokeWidth={4} opacity={0.6} />
        ))}
        {Array.from({ length: split > 0 ? 11 : N }, (_, i) => scale(i, true))}
        {Array.from({ length: split > 0 ? 11 : N }, (_, i) => scale(i, false))}
        {coat > 0 ? <rect x={-570} y={-112} width={1140 * coat} height={224} rx={40} fill={accent} opacity={0.22} stroke={accent} strokeWidth={5} strokeOpacity={0.6} /> : null}
      </svg>
    </div>
  );
};

/** phân tử chất làm sạch bao quanh giọt dầu rồi bị nước cuốn đi */
export const Micelle: React.FC<{ x: number; y: number; at: number; until?: number; sc?: number; gatherAt?: number; washAt?: number; accent?: string }> = ({
  x, y, at, until, sc = 1, gatherAt, washAt, accent = "#1565ff",
}) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const s = Math.max(0.85, pop(t, at)) * sc;
  const g = gatherAt === undefined ? 0 : kf(t, [gatherAt, gatherAt + 1.2], [0, 1]);
  const wsh = washAt === undefined ? 0 : kf(t, [washAt, washAt + 1.8], [0, 1]);
  const ox = 520 * wsh;
  const oy = -260 * wsh;
  const n = 12;
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${s})`, opacity: outK(t, until) }}>
      <svg width={1200} height={760} viewBox="-600 -380 1200 760" style={{ overflow: "visible" }}>
        {/* sợi tóc */}
        <rect x={-600} y={150} width={1200} height={90} rx={30} fill="#9a6a48" />
        {Array.from({ length: 16 }, (_, i) => (
          <path key={i} d={`M${-590 + i * 76},150 l84,-6 l-4,16 l-80,4 Z`} fill="#b9865f" stroke="#6b4630" strokeWidth={3} />
        ))}
        {/* dòng nước */}
        {wsh > 0
          ? [0, 1, 2].map((i) => {
              const u = ((t - (washAt ?? 0)) * 0.8 + i / 3) % 1;
              return <path key={"w" + i} d={`M${-500 + u * 900},${-200 + i * 90} q60,-30 120,0 t120,0`} stroke="#38bdf8" strokeWidth={10} fill="none" strokeLinecap="round" opacity={0.7} />;
            })
          : null}
        <g transform={`translate(${ox} ${oy})`} opacity={1 - Math.max(0, wsh - 0.75) * 4}>
          {/* giọt dầu */}
          <ellipse cx={0} cy={60} rx={130 * (1 - 0.25 * g)} ry={90 * (1 - 0.15 * g)} fill={HC.oil} stroke="#fff" strokeWidth={6} />
          <text x={0} y={72} textAnchor="middle" fontFamily={ANTON} fontSize={44} fill="#fff">DẦU</text>
          {Array.from({ length: n }, (_, i) => {
            const a = (i / n) * Math.PI * 2;
            const rx = Math.cos(a) * 190;
            const ry = 60 + Math.sin(a) * 150;
            const sx0 = -520 + ((i * 97) % 1040);
            const sy0 = -320 + ((i * 53) % 200);
            const px = sx0 + (rx - sx0) * g;
            const py = sy0 + (ry - sy0) * g;
            const rot = g > 0 ? (a * 180) / Math.PI + 180 : i * 40;
            return (
              <g key={i} transform={`translate(${px} ${py}) rotate(${rot})`}>
                <path d="M0,0 q16,-14 32,0 t32,0 t32,0" stroke={HC.glandEdge} strokeWidth={7} fill="none" strokeLinecap="round" />
                <circle r={22} fill={accent} stroke="#fff" strokeWidth={5} />
              </g>
            );
          })}
        </g>
      </svg>
    </div>
  );
};

/** nhãn thành phần mặt sau chai; hl = các dòng tô sáng */
export const IngredientLabel: React.FC<{ x: number; y: number; at: number; until?: number; lines: string[]; hl?: number[]; hlAt?: number; accent?: string; w?: number }> = ({
  x, y, at, until, lines, hl = [], hlAt, accent = "#1565ff", w = 760,
}) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const s = Math.max(0.85, pop(t, at));
  const on = hlAt !== undefined && t >= hlAt;
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${s})`, opacity: outK(t, until) }}>
      <div style={{ width: w, background: "#fff", borderRadius: 28, border: "4px solid #e2e2df", boxShadow: "0 20px 40px rgba(0,0,0,0.12)", padding: "30px 40px" }}>
        <div style={{ fontFamily: ANTON, fontSize: 40, color: CC.ink, letterSpacing: 1 }}>INGREDIENTS / THÀNH PHẦN</div>
        <div style={{ height: 4, background: CC.ink, margin: "12px 0 18px" }} />
        {lines.map((l, i) => {
          const h = on && hl.includes(i);
          const wipe = h ? kf(t, [hlAt! + 0.1 * hl.indexOf(i), hlAt! + 0.1 * hl.indexOf(i) + 0.35], [0, 100]) : 0;
          return (
            <div key={i} style={{ fontFamily: SANS, fontWeight: h ? 800 : 600, fontSize: 34, lineHeight: 1.5, color: h ? "#fff" : CC.gray }}>
              <span style={{ padding: "0 10px", borderRadius: 6, background: h ? `linear-gradient(90deg, ${accent} ${wipe}%, transparent ${wipe}%)` : "none", color: h && wipe > 50 ? "#fff" : CC.gray }}>{l}</span>
            </div>
          );
        })}
      </div>
    </div>
  );
};

/** vòi sen + nước rơi (toạ độ ảo, đầu vòi ở x,y) */
export const Shower: React.FC<{ x: number; y: number; at: number; until?: number; sc?: number; len?: number }> = ({ x, y, at, until, sc = 1, len = 300 }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const s = Math.max(0.85, pop(t, at)) * sc;
  return (
    <svg style={{ position: "absolute", left: x, top: y, overflow: "visible", opacity: outK(t, until) }} width={1} height={1}>
      <g transform={`scale(${s})`}>
        <path d="M140,-120 Q140,-60 60,-40" stroke="#94a3b8" strokeWidth={22} fill="none" strokeLinecap="round" />
        <path d="M-90,-10 Q0,-90 90,-10 Z" fill="#cbd5e1" stroke="#fff" strokeWidth={6} />
        {Array.from({ length: 18 }, (_, i) => {
          const u = ((t - at) * 1.6 + i / 18) % 1;
          const dx = -70 + ((i * 41) % 140);
          return <path key={i} d={`M${dx * (1 + u * 0.4)},${10 + u * len} q-5,10 0,16 q5,-6 0,-16 Z`} fill="#38bdf8" opacity={1 - u * 0.7} />;
        })}
      </g>
    </svg>
  );
};

/** lịch 7 ngày, ngày gội tô màu nhấn + giọt nước */
export const Calendar7: React.FC<{ x: number; y: number; at: number; until?: number; days: boolean[]; sc?: number; accent?: string; label?: string }> = ({ x, y, at, until, days, sc = 1, accent = "#1565ff", label }) => {
  const t = useTime();
  if (!vis(t, at, until)) return null;
  const s = Math.max(0.85, pop(t, at)) * sc;
  const D = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"];
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${s})`, opacity: outK(t, until) }}>
      <div style={{ display: "flex", gap: 12 }}>
        {D.map((d, i) => {
          const on = days[i] && t >= at + 0.1 + i * 0.08;
          return (
            <div key={i} style={{ width: 90, height: 110, borderRadius: 16, background: on ? accent : "#fff", border: `4px solid ${on ? accent : "#e2e2df"}`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 4 }}>
              <div style={{ fontFamily: ANTON, fontSize: 30, color: on ? "#fff" : CC.soft }}>{d}</div>
              <svg width={30} height={36} viewBox="-15 -20 30 36">
                <path d="M0,-18 Q14,0 12,6 A12,12 0 1 1 -12,6 Q-14,0 0,-18 Z" fill={on ? "#fff" : "#e5e7eb"} />
              </svg>
            </div>
          );
        })}
      </div>
      {label ? <div style={{ marginTop: 14, textAlign: "center", fontFamily: ANTON, fontSize: 44, color: accent }}>{label}</div> : null}
    </div>
  );
};
`````

<!-- FILE: src/lib/econ2.tsx -->
`````tsx
// Đồ vật cho series "Kinh tế dễ hiểu" đợt 2 (lãi suất, iPhone, đất hiếm, đám đông, app miễn phí, thuế quan).
import React from "react";
import { C, SANS } from "./kit";

const INK = C.ink;
const SW = 4;

/** nhãn chữ có khung (SVG) */
export const Tag: React.FC<{ text: string; w?: number; size?: number; bg?: string; color?: string; s?: number }> = ({ text, w, size = 40, bg = C.cream, color = INK, s = 1 }) => {
  const ww = w ?? Math.max(120, text.length * size * 0.62 + 50);
  return (
    <g transform={`scale(${s})`}>
      <rect x={-ww / 2} y={-size * 0.95} width={ww} height={size * 1.6} rx={14} fill={bg} stroke={INK} strokeWidth={5} />
      <text x={0} y={size * 0.2} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size} fill={color}>
        {text}
      </text>
    </g>
  );
};

/** chữ to có viền (SVG) */
export const Txt: React.FC<{ x?: number; y?: number; text: string; size?: number; fill?: string; anchor?: "middle" | "start" | "end" }> = ({ x = 0, y = 0, text, size = 44, fill = C.cream, anchor = "middle" }) => (
  <text x={x} y={y} textAnchor={anchor} fontFamily={SANS} fontWeight={900} fontSize={size} fill={fill} stroke={fill === INK ? "none" : INK} strokeWidth={size / 5.5} paintOrder="stroke">
    {text}
  </text>
);

/** mũi tên thẳng */
export const Arrow: React.FC<{ x1: number; y1: number; x2: number; y2: number; color?: string; w?: number; k?: number }> = ({ x1, y1, x2, y2, color = C.cream, w = 12, k = 1 }) => {
  const ex = x1 + (x2 - x1) * k;
  const ey = y1 + (y2 - y1) * k;
  const a = Math.atan2(y2 - y1, x2 - x1);
  const h = w * 2.6;
  const p = (r: number, d: number) => `${ex + Math.cos(a + r) * d},${ey + Math.sin(a + r) * d}`;
  if (k <= 0.02) return null;
  return (
    <g>
      <line x1={x1} y1={y1} x2={ex - Math.cos(a) * h * 0.6} y2={ey - Math.sin(a) * h * 0.6} stroke={INK} strokeWidth={w + 8} strokeLinecap="round" />
      <line x1={x1} y1={y1} x2={ex - Math.cos(a) * h * 0.6} y2={ey - Math.sin(a) * h * 0.6} stroke={color} strokeWidth={w} strokeLinecap="round" />
      <path d={`M${ex},${ey} L${p(Math.PI - 0.5, h)} L${p(Math.PI + 0.5, h)} Z`} fill={color} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
    </g>
  );
};

/** ngôi nhà */
export const House: React.FC<{ color?: string }> = ({ color = "#e8a030" }) => (
  <g>
    <rect x={-150} y={-200} width={300} height={200} fill="#fbe6c0" stroke={INK} strokeWidth={SW} />
    <path d="M-185,-195 L0,-330 L185,-195 Z" fill={color} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
    <rect x={-40} y={-110} width={80} height={110} fill="#8a5a36" stroke={INK} strokeWidth={SW} />
    <rect x={-125} y={-160} width={60} height={55} fill="#8fcbe8" stroke={INK} strokeWidth={SW} />
    <rect x={65} y={-160} width={60} height={55} fill="#8fcbe8" stroke={INK} strokeWidth={SW} />
    <rect x={80} y={-300} width={34} height={70} fill="#9c4a33" stroke={INK} strokeWidth={SW} />
  </g>
);

/** máy giặt / máy sấy */
export const Washer: React.FC<{ spin?: number; dryer?: boolean }> = ({ spin = 0, dryer }) => (
  <g>
    <rect x={-100} y={-240} width={200} height={240} rx={16} fill="#f4f1ea" stroke={INK} strokeWidth={SW} />
    <rect x={-100} y={-240} width={200} height={46} rx={14} fill="#d8d4cc" stroke={INK} strokeWidth={SW} />
    <circle cx={60} cy={-217} r={12} fill={dryer ? "#e8a030" : "#3c6ea0"} stroke={INK} strokeWidth={3} />
    <circle cx={0} cy={-100} r={68} fill="#bcc4cc" stroke={INK} strokeWidth={SW} />
    <circle cx={0} cy={-100} r={50} fill={dryer ? "#4a4a52" : "#5ab0e0"} stroke={INK} strokeWidth={3} />
    {!dryer && <path d={`M${Math.cos(spin) * 30},${-100 + Math.sin(spin) * 30} Q0,-100 ${-Math.cos(spin) * 30},${-100 - Math.sin(spin) * 30}`} stroke="#fffaf0" strokeWidth={6} fill="none" />}
    {dryer && [0, 1, 2].map((i) => <path key={i} d={`M${-20 + i * 20},-80 q8,-14 0,-28 q-8,-14 0,-28`} stroke="#e8a030" strokeWidth={5} fill="none" />)}
  </g>
);

/** tua bin gió */
export const Turbine: React.FC<{ angle: number }> = ({ angle }) => (
  <g>
    <path d="M-10,0 L-5,-260 L5,-260 L10,0 Z" fill="#f4f1ea" stroke={INK} strokeWidth={SW} />
    <g transform={`translate(0,-260) rotate(${angle})`}>
      {[0, 120, 240].map((r) => (
        <path key={r} transform={`rotate(${r})`} d="M0,0 Q14,-60 4,-150 Q-10,-60 0,0 Z" fill="#f4f1ea" stroke={INK} strokeWidth={SW} />
      ))}
      <circle r={14} fill="#bcc4cc" stroke={INK} strokeWidth={SW} />
    </g>
  </g>
);

/** biểu tượng ứng dụng (ô vuông bo góc có chữ) */
export const AppIcon: React.FC<{ label: string; color: string; size?: number }> = ({ label, color, size = 120 }) => (
  <g>
    <rect x={-size / 2} y={-size / 2} width={size} height={size} rx={size * 0.24} fill={color} stroke={INK} strokeWidth={SW} />
    <text x={0} y={size * 0.17} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size * 0.46} fill="#fffaf0">
      {label}
    </text>
  </g>
);

/** điện thoại lớn có khung màn hình (children vẽ trong màn hình, gốc ở tâm) */
export const BigPhone: React.FC<{ children?: React.ReactNode; w?: number; h?: number }> = ({ children, w = 360, h = 700 }) => (
  <g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={52} fill="#2a2a30" stroke={INK} strokeWidth={6} />
    <rect x={-w / 2 + 18} y={-h / 2 + 18} width={w - 36} height={h - 36} rx={38} fill="#f1ead2" />
    <clipPath id="bigphone-scr">
      <rect x={-w / 2 + 18} y={-h / 2 + 18} width={w - 36} height={h - 36} rx={38} />
    </clipPath>
    <g clipPath="url(#bigphone-scr)">{children}</g>
    <rect x={-50} y={-h / 2 + 30} width={100} height={22} rx={11} fill="#2a2a30" />
  </g>
);

/** van nước (vô lăng) */
export const Valve: React.FC<{ angle: number }> = ({ angle }) => (
  <g>
    <rect x={-300} y={-40} width={600} height={80} fill="#8a8f96" stroke={INK} strokeWidth={SW} />
    <rect x={-60} y={-80} width={120} height={160} rx={10} fill="#b5412f" stroke={INK} strokeWidth={SW} />
    <rect x={-10} y={-200} width={20} height={120} fill="#8a8f96" stroke={INK} strokeWidth={SW} />
    <g transform={`translate(0,-200) scale(1,0.4) rotate(${angle})`}>
      <circle r={110} fill="none" stroke={INK} strokeWidth={28} />
      <circle r={110} fill="none" stroke="#b5412f" strokeWidth={18} />
      {[0, 60, 120].map((r) => (
        <rect key={r} transform={`rotate(${r})`} x={-110} y={-7} width={220} height={14} fill="#b5412f" stroke={INK} strokeWidth={3} />
      ))}
    </g>
  </g>
);

/** viên đá quặng (đất hiếm) */
export const Ore: React.FC<{ color?: string }> = ({ color = "#7a8a96" }) => (
  <g>
    <path d="M-110,0 L-130,-70 L-70,-140 L20,-150 L100,-110 L130,-30 L90,0 Z" fill={color} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
    {[[-60, -80], [10, -110], [60, -50], [-20, -40]].map(([x, y], i) => (
      <path key={i} d={`M${x},${y} l14,-18 l14,18 l-14,18 Z`} fill={["#c86ad8", "#5ad0c0", "#ffd35a", "#e86a6a"][i]} stroke={INK} strokeWidth={3} />
    ))}
  </g>
);

/** máy bay chiến đấu (đơn giản) */
export const Jet: React.FC = () => (
  <g>
    <path d="M-150,0 L120,-10 L160,0 L120,10 Z" fill="#8a8f96" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
    <path d="M-20,-4 L-90,-90 L-50,-90 L40,-6 Z M-20,4 L-90,90 L-50,90 L40,6 Z" fill="#6a7078" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
    <path d="M-150,0 L-170,-50 L-130,-50 L-110,-4 Z" fill="#6a7078" stroke={INK} strokeWidth={SW} />
    <ellipse cx={90} cy={-6} rx={30} ry={10} fill="#5ab0e0" stroke={INK} strokeWidth={3} />
  </g>
);

/** laptop */
export const Laptop: React.FC = () => (
  <g>
    <rect x={-110} y={-170} width={220} height={140} rx={10} fill="#2a2a30" stroke={INK} strokeWidth={SW} />
    <rect x={-96} y={-158} width={192} height={116} fill="#5ab0e0" />
    <path d="M-140,-30 L140,-30 L160,0 L-160,0 Z" fill="#bcc4cc" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
  </g>
);

/** chai thuốc */
export const Pills: React.FC = () => (
  <g>
    <rect x={-60} y={-180} width={120} height={180} rx={18} fill="#e8a030" stroke={INK} strokeWidth={SW} />
    <rect x={-70} y={-220} width={140} height={46} rx={10} fill="#f4f1ea" stroke={INK} strokeWidth={SW} />
    <rect x={-45} y={-130} width={90} height={70} rx={8} fill="#fffaf0" stroke={INK} strokeWidth={3} />
    <path d="M-12,-95 h24 M0,-107 v24" stroke={C.red} strokeWidth={8} />
  </g>
);

/** trạm thu thuế cửa khẩu */
export const Toll: React.FC<{ bar: number }> = ({ bar }) => (
  <g>
    <rect x={-90} y={-260} width={180} height={260} fill="#f4f1ea" stroke={INK} strokeWidth={SW} />
    <path d="M-120,-260 L120,-260 L100,-310 L-100,-310 Z" fill={C.red} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
    <rect x={-60} y={-220} width={120} height={80} fill="#8fcbe8" stroke={INK} strokeWidth={SW} />
    <text x={0} y={-276} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill="#fffaf0">THUẾ</text>
    <g transform={`translate(90,-90) rotate(${-bar * 80})`}>
      <rect x={0} y={-12} width={340} height={24} fill="#fffaf0" stroke={INK} strokeWidth={SW} />
      {[40, 120, 200, 280].map((x) => (
        <rect key={x} x={x} y={-12} width={40} height={24} fill={C.red} />
      ))}
    </g>
  </g>
);

/** thùng hàng */
export const Crate: React.FC<{ label?: string; color?: string }> = ({ label, color = "#c9a46a" }) => (
  <g>
    <rect x={-80} y={-130} width={160} height={130} fill={color} stroke={INK} strokeWidth={SW} />
    <path d="M-80,-130 L80,0 M80,-130 L-80,0" stroke={INK} strokeWidth={3} opacity={0.5} />
    {label && (
      <text x={0} y={-52} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill="#fffaf0" stroke={INK} strokeWidth={6} paintOrder="stroke">
        {label}
      </text>
    )}
  </g>
);

/** đồng xu tiền ảo */
export const Coin: React.FC<{ sym: string; r?: number; color?: string }> = ({ sym, r = 80, color = "#e8b931" }) => (
  <g>
    <circle r={r} fill={color} stroke={INK} strokeWidth={SW} />
    <circle r={r * 0.78} fill="none" stroke="#fffaf0" strokeWidth={4} opacity={0.7} />
    <text y={r * 0.33} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={r * 0.95} fill="#fffaf0" stroke={INK} strokeWidth={5} paintOrder="stroke">
      {sym}
    </text>
  </g>
);

/** biểu đồ giá đơn giản: đường đi qua các điểm (0..1), vẽ tới k */
export const Line: React.FC<{ pts: number[]; w?: number; h?: number; k: number; color?: string }> = ({ pts, w = 760, h = 520, k, color = "#4f9a4a" }) => {
  const n = pts.length - 1;
  const xy = pts.map((v, i) => [-w / 2 + (i / n) * w, -v * h]);
  const m = Math.max(0, Math.min(1, k)) * n;
  const full = Math.floor(m);
  const out = xy.slice(0, full + 1);
  if (full < n) {
    const f = m - full;
    out.push([xy[full][0] + (xy[full + 1][0] - xy[full][0]) * f, xy[full][1] + (xy[full + 1][1] - xy[full][1]) * f]);
  }
  const d = out.map((p, i) => `${i ? "L" : "M"}${p[0]},${p[1]}`).join(" ");
  const last = out[out.length - 1];
  return (
    <g>
      <rect x={-w / 2 - 30} y={-h - 40} width={w + 60} height={h + 70} rx={18} fill="#1e2a26" stroke={INK} strokeWidth={6} />
      {[0.25, 0.5, 0.75].map((g) => (
        <line key={g} x1={-w / 2} x2={w / 2} y1={-g * h} y2={-g * h} stroke="#3a4a44" strokeWidth={3} />
      ))}
      <path d={d} fill="none" stroke={INK} strokeWidth={18} strokeLinejoin="round" strokeLinecap="round" />
      <path d={d} fill="none" stroke={color} strokeWidth={10} strokeLinejoin="round" strokeLinecap="round" />
      <circle cx={last[0]} cy={last[1]} r={14} fill={color} stroke={INK} strokeWidth={4} />
    </g>
  );
};

/** nền trơn chuyển màu */
export const Grad: React.FC<{ a: string; b: string }> = ({ a, b }) => <div style={{ position: "absolute", inset: 0, background: `linear-gradient(${a}, ${b})` }} />;

/** thẻ hỏi đáp cuối video: câu hỏi + 2 lựa chọn A/B + lời mời bình luận (lớp phủ toàn màn hình, y 330–1330) */
export const AskCard: React.FC<{ at: number; t: number; q: string; a: string; b: string }> = ({ at, t, q, a, b }) => {
  if (t < at) return null;
  const k = Math.min(1, (t - at) / 0.35);
  const p = (d: number) => {
    const x = t - at - d;
    return x <= 0 ? 0 : 1 - Math.exp(-x * 9) * Math.cos(x * 14);
  };
  const pulse = 1 + Math.sin(t * 6) * 0.03;
  return (
    <div style={{ position: "absolute", inset: 0 }}>
      <div style={{ position: "absolute", inset: 0, background: `rgba(20,12,6,${0.8 * k})` }} />
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
        <g transform={`translate(540, 430) scale(${p(0)})`}>
          <rect x={-470} y={-110} width={940} height={260} rx={36} fill={C.cream} stroke={INK} strokeWidth={7} />
          <rect x={-150} y={-150} width={300} height={70} rx={20} fill={C.red} stroke={INK} strokeWidth={5} />
          <text x={0} y={-102} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill={C.cream}>BẠN CHỌN GÌ?</text>
          {q.split("\n").map((line, i, arr) => (
            <text key={i} x={0} y={30 + (i - (arr.length - 1) / 2) * 66} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={54} fill={INK}>
              {line}
            </text>
          ))}
        </g>
        {[[a, "A", "#3c6ea0", 0.4], [b, "B", C.red, 0.7]].map(([txt, l, col, d], i) => (
          <g key={i} transform={`translate(540, ${740 + i * 220}) scale(${p(d as number) * (i === Math.floor(t * 1.2) % 2 ? pulse : 1)})`}>
            <rect x={-430} y={-85} width={860} height={170} rx={30} fill={col as string} stroke={INK} strokeWidth={7} />
            <circle cx={-330} cy={0} r={58} fill={C.cream} stroke={INK} strokeWidth={6} />
            <text x={-330} y={22} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={66} fill={INK}>{l}</text>
            <text x={50} y={20} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={58} fill={C.cream} stroke={INK} strokeWidth={10} paintOrder="stroke">
              {txt}
            </text>
          </g>
        ))}
        <g transform={`translate(540, 1230) scale(${p(1.1)})`}>
          <path d="M-330,-60 h660 a20,20 0 0 1 20,20 v80 a20,20 0 0 1 -20,20 h-560 l-40,40 l0,-40 h-60 a20,20 0 0 1 -20,-20 v-80 a20,20 0 0 1 20,-20 z" fill={C.gold} stroke={INK} strokeWidth={6} />
          <text x={0} y={18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={48} fill={INK}>BÌNH LUẬN A HOẶC B</text>
        </g>
      </svg>
    </div>
  );
};
`````

<!-- FILE: src/lib/casual.tsx -->
`````tsx
// Giao diện "bình dân" cho series Tiền trong túi bạn: font tròn Baloo 2 thay cho font kiểu lịch sử.
// Dùng: <AbsoluteFill className="casual"> … <CasualStyle/> … </AbsoluteFill>
import React from "react";

export const CASUAL_FONT = "'Baloo 2', sans-serif";

export const CasualStyle: React.FC = () => (
  <style>{`.casual, .casual * { font-family: ${CASUAL_FONT} !important; letter-spacing: 0 !important; }`}</style>
);
`````

<!-- FILE: src/lib/minh.tsx -->
`````tsx
// Nhân vật MINH – linh vật series "Xây kênh từ số 0".
// Khác nhân vật thường (people.tsx): tỉ lệ chibi đầu to, kính tròn, tóc có "ăng-ten", áo hoodie cam có logo ▶.
// Toạ độ giống Person: chân ở (0,0), cao ~215 đơn vị → bọc trong <Sticker> như mọi nhân vật khác.
//
// Dùng:
//   <Sticker x={540} y={1400} scale={2.4}><Minh expr="shock" pose="facepalm" frame={frame} /></Sticker>
// Truyền `frame` để Minh tự chớp mắt, tóc ăng-ten rung và tay vẫy (pose="wave").
import React from "react";
import { C } from "./kit";

const INK = C.ink;
const SW = 4;

export const MINH = {
  skin: "#f4d2ad",
  hair: "#1f1712",
  hoodie: "#ff8a3d",
  hoodieDark: "#e06a22",
  jeans: "#3a5a8c",
  shoe: "#ffffff",
  blush: "#ff7a6a",
};

export type MinhExpr =
  | "happy" // cười tươi, mở miệng
  | "smile" // cười mỉm
  | "neutral"
  | "proud" // mắt cười ^^
  | "wink"
  | "worried" // lo, có giọt mồ hôi
  | "sad" // buồn, khoé miệng xuống
  | "shock" // sốc, mắt tròn miệng chữ O
  | "think"; // nghĩ, một bên mày nhướn

export type MinhPose =
  | "stand"
  | "wave" // vẫy chào
  | "point" // chỉ lên góc phải (chỉ vào chữ/biểu đồ)
  | "cheer" // hai tay giơ cao ăn mừng
  | "think" // tay chống cằm
  | "facepalm" // tay úp mặt
  | "shrug" // nhún vai, hai tay xoè
  | "phone"; // giơ điện thoại quay video

type Props = {
  expr?: MinhExpr;
  pose?: MinhPose;
  /** đồ cầm tay phải; pose="phone" tự cầm điện thoại */
  hold?: "none" | "phone" | "mic";
  /** tai nghe đeo cổ – "lên level" ở các tập sau */
  headphones?: boolean;
  /** frame hiện tại: chớp mắt + tóc rung + vẫy tay */
  frame?: number;
};

// góc tay (độ, quay quanh vai; dương = theo chiều kim đồng hồ) cho từng tư thế: [tay trái, tay phải]
const POSE_ARMS: Record<MinhPose, [number, number]> = {
  stand: [12, -12],
  wave: [12, -160],
  point: [12, -135],
  cheer: [145, -145],
  think: [12, 122],
  facepalm: [12, 152],
  shrug: [68, -68],
  phone: [12, -118],
};

const SHOULDER_Y = -100;
const ARM_LEN = 44;

const Arm: React.FC<{ x: number; angle: number; children?: React.ReactNode }> = ({ x, angle, children }) => (
  <g transform={`rotate(${angle}, ${x}, ${SHOULDER_Y})`}>
    <rect x={x - 9} y={SHOULDER_Y - 6} width={18} height={ARM_LEN + 2} rx={9} fill={MINH.hoodie} stroke={INK} strokeWidth={SW} />
    <rect x={x - 9} y={SHOULDER_Y + ARM_LEN - 10} width={18} height={8} fill={MINH.hoodieDark} stroke={INK} strokeWidth={2.5} />
    <circle cx={x} cy={SHOULDER_Y + ARM_LEN + 3} r={9} fill={MINH.skin} stroke={INK} strokeWidth={3.5} />
    {children}
  </g>
);

/** điện thoại nằm trong bàn tay (vẽ trong hệ toạ độ của cánh tay) */
const PhoneProp: React.FC<{ x: number; angle: number }> = ({ x, angle }) => (
  // xoay ngược lại để điện thoại luôn dựng đứng
  <g transform={`rotate(${-angle}, ${x}, ${SHOULDER_Y + ARM_LEN + 3})`}>
    <g transform={`translate(${x + 4}, ${SHOULDER_Y + ARM_LEN - 22})`}>
      <rect x={-13} y={-6} width={26} height={44} rx={5} fill="#24262e" stroke={INK} strokeWidth={3} />
      <rect x={-9} y={-1} width={18} height={32} rx={2} fill="#7cc8f0" />
      <circle cx={4} cy={5} r={3} fill="#ff4a3d" />
    </g>
  </g>
);

const MicProp: React.FC<{ x: number; angle: number }> = ({ x, angle }) => (
  <g transform={`rotate(${-angle}, ${x}, ${SHOULDER_Y + ARM_LEN + 3})`}>
    <g transform={`translate(${x}, ${SHOULDER_Y + ARM_LEN + 3})`}>
      <rect x={-4} y={-12} width={8} height={30} rx={3} fill="#2b2b33" stroke={INK} strokeWidth={2.5} />
      <circle cx={0} cy={-20} r={11} fill="#c9ccd6" stroke={INK} strokeWidth={3} />
      <path d="M-7,-24 L7,-24 M-8,-18 L8,-18" stroke="#8a8e9a" strokeWidth={2} />
    </g>
  </g>
);

const Face: React.FC<{ expr: MinhExpr; blink: boolean }> = ({ expr, blink }) => {
  const EY = -150; // tâm mắt
  const ex = 15;
  const eye = (cx: number, kind: "dot" | "arc" | "line" | "big") => {
    if (kind === "arc") return <path d={`M${cx - 6},${EY + 2} Q${cx},${EY - 6} ${cx + 6},${EY + 2}`} fill="none" stroke={INK} strokeWidth={3.2} strokeLinecap="round" />;
    if (kind === "line") return <path d={`M${cx - 5},${EY} L${cx + 5},${EY}`} stroke={INK} strokeWidth={3.2} strokeLinecap="round" />;
    if (kind === "big")
      return (
        <g>
          <circle cx={cx} cy={EY} r={6.5} fill="#fff" stroke={INK} strokeWidth={2.5} />
          <circle cx={cx} cy={EY} r={2.6} fill={INK} />
        </g>
      );
    return (
      <g>
        <ellipse cx={cx} cy={EY} rx={3.8} ry={4.8} fill={INK} />
        <circle cx={cx + 1.4} cy={EY - 1.8} r={1.3} fill="#fff" />
      </g>
    );
  };
  let L: "dot" | "arc" | "line" | "big" = "dot";
  let R: "dot" | "arc" | "line" | "big" = "dot";
  if (expr === "proud") L = R = "arc";
  if (expr === "wink") R = "arc";
  if (expr === "shock") L = R = "big";
  if (blink && L === "dot") L = "line";
  if (blink && R === "dot") R = "line";

  const BY = -167;
  const brows: Record<MinhExpr, [string, string]> = {
    happy: [`M-21,${BY} Q-15,${BY - 4} -9,${BY}`, `M9,${BY} Q15,${BY - 4} 21,${BY}`],
    smile: [`M-21,${BY} Q-15,${BY - 3} -9,${BY}`, `M9,${BY} Q15,${BY - 3} 21,${BY}`],
    neutral: [`M-21,${BY} L-9,${BY}`, `M9,${BY} L21,${BY}`],
    proud: [`M-21,${BY - 1} Q-15,${BY - 5} -9,${BY - 1}`, `M9,${BY - 1} Q15,${BY - 5} 21,${BY - 1}`],
    wink: [`M-21,${BY} Q-15,${BY - 4} -9,${BY}`, `M9,${BY + 1} L21,${BY + 1}`],
    worried: [`M-21,${BY + 1} L-9,${BY - 4}`, `M9,${BY - 4} L21,${BY + 1}`],
    sad: [`M-21,${BY + 2} L-9,${BY - 3}`, `M9,${BY - 3} L21,${BY + 2}`],
    shock: [`M-21,${BY - 4} Q-15,${BY - 9} -9,${BY - 4}`, `M9,${BY - 4} Q15,${BY - 9} 21,${BY - 4}`],
    think: [`M-21,${BY} L-9,${BY}`, `M9,${BY - 3} Q15,${BY - 9} 21,${BY - 4}`],
  };
  const MY = -128;
  const mouth: Record<MinhExpr, React.ReactNode> = {
    happy: <path d={`M-11,${MY - 2} Q0,${MY + 12} 11,${MY - 2} Z`} fill="#8a2a22" stroke={INK} strokeWidth={2.8} strokeLinejoin="round" />,
    smile: <path d={`M-9,${MY - 1} Q0,${MY + 6} 9,${MY - 1}`} fill="none" stroke={INK} strokeWidth={3.2} strokeLinecap="round" />,
    neutral: <path d={`M-6,${MY + 1} L6,${MY + 1}`} stroke={INK} strokeWidth={3.2} strokeLinecap="round" />,
    proud: <path d={`M-12,${MY - 3} Q0,${MY + 11} 12,${MY - 3} Z`} fill="#8a2a22" stroke={INK} strokeWidth={2.8} strokeLinejoin="round" />,
    wink: <path d={`M-9,${MY - 2} Q2,${MY + 7} 10,${MY - 4}`} fill="none" stroke={INK} strokeWidth={3.2} strokeLinecap="round" />,
    worried: <path d={`M-8,${MY + 3} Q-3,${MY - 2} 0,${MY + 2} Q4,${MY - 2} 8,${MY + 3}`} fill="none" stroke={INK} strokeWidth={3} strokeLinecap="round" />,
    sad: <path d={`M-8,${MY + 4} Q0,${MY - 4} 8,${MY + 4}`} fill="none" stroke={INK} strokeWidth={3.2} strokeLinecap="round" />,
    shock: <ellipse cx={0} cy={MY + 2} rx={6} ry={8} fill="#8a2a22" stroke={INK} strokeWidth={2.8} />,
    think: <path d={`M-4,${MY + 2} L9,${MY - 1}`} stroke={INK} strokeWidth={3.2} strokeLinecap="round" />,
  };
  return (
    <g>
      {eye(-ex, L)}
      {eye(ex, R)}
      {/* kính tròn – dấu hiệu nhận diện */}
      <circle cx={-ex} cy={EY} r={12} fill="#ffffff" fillOpacity={0.18} stroke={INK} strokeWidth={3} />
      <circle cx={ex} cy={EY} r={12} fill="#ffffff" fillOpacity={0.18} stroke={INK} strokeWidth={3} />
      <path d={`M-3,${EY - 1} Q0,${EY - 4} 3,${EY - 1}`} fill="none" stroke={INK} strokeWidth={3} />
      <path d={`M-27,${EY - 2} L-37,${EY - 5} M27,${EY - 2} L37,${EY - 5}`} stroke={INK} strokeWidth={3} strokeLinecap="round" />
      <path d={brows[expr][0]} stroke={INK} strokeWidth={3.4} fill="none" strokeLinecap="round" />
      <path d={brows[expr][1]} stroke={INK} strokeWidth={3.4} fill="none" strokeLinecap="round" />
      <ellipse cx={-25} cy={-133} rx={6} ry={4} fill={MINH.blush} opacity={0.35} />
      <ellipse cx={25} cy={-133} rx={6} ry={4} fill={MINH.blush} opacity={0.35} />
      {mouth[expr]}
      {expr === "worried" && (
        <path d="M36,-178 Q30,-166 36,-162 Q42,-166 36,-178 Z" fill="#9fd8f5" stroke={INK} strokeWidth={2.2} />
      )}
      {expr === "sad" && <path d="M-15,-140 Q-18,-130 -15,-126 Q-12,-130 -15,-140 Z" fill="#9fd8f5" stroke={INK} strokeWidth={2} />}
    </g>
  );
};

export const Minh: React.FC<Props> = ({ expr = "smile", pose = "stand", hold = "none", headphones = false, frame = 0 }) => {
  const [aL, aR0] = POSE_ARMS[pose];
  const aR = pose === "wave" ? aR0 + Math.sin(frame / 4) * 14 : aR0;
  // chớp mắt ~mỗi 3,3 giây (30fps), mỗi lần 4 frame
  const blink = frame % 100 > 95;
  const tuft = Math.sin(frame / 6) * 6;
  const prop = pose === "phone" ? "phone" : hold;
  const handOverFace = pose === "think" || pose === "facepalm";

  const rightArm = (
    <Arm x={28} angle={aR}>
      {prop === "phone" && <PhoneProp x={28} angle={aR} />}
      {prop === "mic" && <MicProp x={28} angle={aR} />}
    </Arm>
  );

  return (
    <g>
      {/* chân + giày */}
      <rect x={-19} y={-50} width={15} height={42} rx={3} fill={MINH.jeans} stroke={INK} strokeWidth={SW} />
      <rect x={4} y={-50} width={15} height={42} rx={3} fill={MINH.jeans} stroke={INK} strokeWidth={SW} />
      <path d="M-27,-2 Q-27,-14 -12,-14 L-4,-14 L-4,-2 Z" fill={MINH.shoe} stroke={INK} strokeWidth={3.5} strokeLinejoin="round" />
      <path d="M27,-2 Q27,-14 12,-14 L4,-14 L4,-2 Z" fill={MINH.shoe} stroke={INK} strokeWidth={3.5} strokeLinejoin="round" />

      <Arm x={-28} angle={aL} />

      {/* thân áo hoodie */}
      <path d="M-30,-106 Q0,-114 30,-106 L37,-50 Q0,-42 -37,-50 Z" fill={MINH.hoodie} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      <rect x={-37} y={-58} width={74} height={9} rx={3} fill={MINH.hoodieDark} stroke={INK} strokeWidth={3} />
      {/* túi trước */}
      <path d="M-20,-78 L20,-78 L24,-60 L-24,-60 Z" fill={MINH.hoodieDark} stroke={INK} strokeWidth={2.8} strokeLinejoin="round" />
      {/* logo ▶ trên ngực */}
      <circle cx={0} cy={-92} r={9} fill="#fff" stroke={INK} strokeWidth={2.5} />
      <path d="M-3,-97 L5,-92 L-3,-87 Z" fill={MINH.hoodie} />
      {/* mũ trùm phía sau cổ + dây rút */}
      <path d="M-26,-110 Q0,-96 26,-110 Q22,-120 0,-118 Q-22,-120 -26,-110 Z" fill={MINH.hoodieDark} stroke={INK} strokeWidth={3} />
      <path d="M-8,-104 L-9,-82 M8,-104 L9,-82" stroke="#fff" strokeWidth={3} strokeLinecap="round" />
      <circle cx={-9} cy={-80} r={2.6} fill="#fff" stroke={INK} strokeWidth={1.5} />
      <circle cx={9} cy={-80} r={2.6} fill="#fff" stroke={INK} strokeWidth={1.5} />

      {!handOverFace && rightArm}

      {/* tai nghe đeo cổ */}
      {headphones && (
        <g>
          <path d="M-30,-112 Q0,-92 30,-112" fill="none" stroke="#2b2b33" strokeWidth={6} strokeLinecap="round" />
          <rect x={-40} y={-120} width={14} height={20} rx={6} fill="#2b2b33" stroke={INK} strokeWidth={2.5} />
          <rect x={26} y={-120} width={14} height={20} rx={6} fill="#2b2b33" stroke={INK} strokeWidth={2.5} />
        </g>
      )}

      {/* đầu to kiểu chibi */}
      <ellipse cx={-41} cy={-148} rx={6} ry={9} fill={MINH.skin} stroke={INK} strokeWidth={3} />
      <ellipse cx={41} cy={-148} rx={6} ry={9} fill={MINH.skin} stroke={INK} strokeWidth={3} />
      <circle cx={0} cy={-150} r={40} fill={MINH.skin} stroke={INK} strokeWidth={SW} />
      <Face expr={expr} blink={blink} />

      {/* tóc: mái bờm xờm + ăng-ten */}
      <path
        d="M-41,-150 Q-46,-196 0,-196 Q46,-196 41,-150 Q38,-166 30,-170 L24,-161 L18,-172 L8,-163 L0,-175 L-9,-164 L-18,-174 L-26,-162 Q-36,-166 -41,-150 Z"
        fill={MINH.hair}
        stroke={INK}
        strokeWidth={SW}
        strokeLinejoin="round"
      />
      <path
        d={`M-2,-194 Q-6,-214 ${8 + tuft},-222 Q${2 + tuft * 0.6},-210 6,-195 Z`}
        fill={MINH.hair}
        stroke={INK}
        strokeWidth={3.5}
        strokeLinejoin="round"
      />

      {handOverFace && rightArm}
    </g>
  );
};

/** Bảng tên nhỏ "MINH" để giới thiệu nhân vật lần đầu */
export const MinhTag: React.FC<{ label?: string }> = ({ label = "MINH" }) => (
  <g>
    <rect x={-52} y={-24} width={104} height={44} rx={22} fill="#fff" stroke={INK} strokeWidth={3.5} />
    <text x={0} y={9} textAnchor="middle" fontSize={28} fontWeight={800} fill={MINH.hoodieDark} fontFamily="'Baloo 2', sans-serif">
      {label}
    </text>
  </g>
);
`````

<!-- FILE: src/lib/xaykenh.tsx -->
`````tsx
// Thành phần dùng chung cho series "Xây kênh từ số 0" (Minh, thẻ video, biểu đồ theo dõi).
import React from "react";
import { C, kf, useTime } from "./kit";
import { pop, idle } from "./scene";
import { Sticker } from "./people";
import { Minh, MinhExpr, MinhPose } from "./minh";

const INK = C.ink;

/** Minh đứng, bật lên lúc at, biến mất lúc until */
export const MinhAt: React.FC<{ x: number; y?: number; at: number; until: number; expr?: MinhExpr; pose?: MinhPose; scale?: number; headphones?: boolean; flip?: boolean }> = ({
  x, y = 1335, at, until, expr, pose, scale = 1.7, headphones, flip,
}) => {
  const t = useTime();
  if (t < at || t > until) return null;
  const s = scale * pop(t, at) * kf(t, [until - 0.25, until], [1, 0]);
  return (
    <Sticker x={x} y={y} scale={s} rotate={idle(t, 3)} flip={flip}>
      <Minh expr={expr} pose={pose} headphones={headphones} frame={Math.round(t * 30)} />
    </Sticker>
  );
};

export const VIDEO_COLORS: Record<string, string> = { "NẤU ĂN": "#e0503a", "ĐIỆN THOẠI": "#3c6ea0", "CHUYỆN MA": "#5a4a7a", "DU LỊCH": "#4f9a4a", GAME: "#e8a030", "LÀM ĐẸP": "#e05a7a" };

/** thẻ video trong lưới kênh (tâm ở 0,0) */
export const VideoCard: React.FC<{ label: string; color: string; w?: number; h?: number; size?: number }> = ({ label, color, w = 250, h = 340, size = 34 }) => (
  <g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={22} fill={color} stroke={INK} strokeWidth={6} />
    <circle cx={0} cy={-h * 0.12} r={w * 0.17} fill="#fff" stroke={INK} strokeWidth={4} />
    <path d={`M${-w * 0.05},${-h * 0.12 - w * 0.08} L${w * 0.09},${-h * 0.12} L${-w * 0.05},${-h * 0.12 + w * 0.08} Z`} fill={color} />
    {label.split("\n").map((l, i, a) => (
      <text key={i} x={0} y={h * 0.28 + (i - (a.length - 1) / 2) * size * 1.1} textAnchor="middle" fontWeight={900} fontSize={size} fill="#fff" stroke={INK} strokeWidth={size / 5} paintOrder="stroke">
        {l}
      </text>
    ))}
  </g>
);

/** bảng số người theo dõi + biểu đồ */
export const FollowChart: React.FC<{ t: number; at: number; rising: boolean; count: string }> = ({ t, at, rising, count }) => {
  const k = kf(t, [at + 0.2, at + 2], [0, 1]);
  const pts = rising
    ? [[0, 0], [1, 0.05], [2, 0.12], [3, 0.25], [4, 0.42], [5, 0.65], [6, 1]]
    : [[0, 0], [1, 0.08], [2, 0.05], [3, 0.1], [4, 0.07], [5, 0.1], [6, 0.09]];
  const W = 700, H = 340;
  const d = pts.filter(([x]) => x <= k * 6 + 0.001).map(([x, y], i) => `${i ? "L" : "M"}${(x / 6) * W},${-y * H}`).join(" ");
  return (
    <g>
      <rect x={-60} y={-H - 60} width={W + 120} height={H + 130} rx={26} fill="#fff" stroke={INK} strokeWidth={6} />
      <path d={`M0,-${H} L0,0 L${W},0`} fill="none" stroke="#b9b2a4" strokeWidth={5} />
      <path d={d} fill="none" stroke={rising ? "#3aa35a" : C.red} strokeWidth={12} strokeLinecap="round" strokeLinejoin="round" />
      <text x={W / 2} y={50} textAnchor="middle" fontWeight={800} fontSize={34} fill={INK}>{rising ? "THEO DÕI TĂNG ĐỀU" : "3 THÁNG ĐĂNG ĐỀU"}</text>
      {count && (
        <text x={W - 10} y={-H + 30} textAnchor="end" fontWeight={900} fontSize={80} fill={rising ? "#3aa35a" : C.red} stroke={INK} strokeWidth={8} paintOrder="stroke">{count}</text>
      )}
    </g>
  );
};


/** khung điện thoại, tâm (0,0), màn hình 440x780. `id` riêng nếu có nhiều điện thoại cùng lúc */
export const PhoneFrame: React.FC<{ children?: React.ReactNode; screen?: string; id?: string }> = ({ children, screen = "#2a2f3a", id = "phone" }) => (
  <g>
    <rect x={-250} y={-430} width={500} height={860} rx={60} fill="#1e2128" stroke={INK} strokeWidth={8} />
    <clipPath id={`${id}-screen`}><rect x={-220} y={-390} width={440} height={780} rx={30} /></clipPath>
    <rect x={-220} y={-390} width={440} height={780} rx={30} fill={screen} />
    <g clipPath={`url(#${id}-screen)`}>{children}</g>
    <rect x={-50} y={-418} width={100} height={14} rx={7} fill="#3a3f4a" />
  </g>
);

export const STEP_COLORS = ["#e0503a", "#3c6ea0", "#3aa35a", "#e8a030", "#7a5ab0", "#e05a7a"];

/** danh sách bước đánh số, mỗi dòng bật lên ở ats[i]. Dòng đầu ở y0, cách nhau gap */
export const StepCards: React.FC<{ t: number; items: [string, string][]; ats: number[]; y0?: number; gap?: number; h?: number; big?: number; small?: number; done?: number }> = ({
  t, items, ats, y0 = 560, gap = 240, h = 190, big = 54, small = 40, done,
}) => (
  <>
    {items.map(([a, b], i) => {
      if (t < ats[i]) return null;
      const col = STEP_COLORS[i % STEP_COLORS.length];
      const r = h * 0.28;
      return (
        <g key={i} transform={`translate(540, ${y0 + i * gap}) scale(${pop(t, ats[i])})`}>
          <rect x={-450} y={-h / 2} width={900} height={h} rx={26} fill="#fff" stroke={INK} strokeWidth={6} />
          <circle cx={-450 + r + 26} cy={0} r={r} fill={col} stroke={INK} strokeWidth={5} />
          <text x={-450 + r + 26} y={r * 0.4} textAnchor="middle" fontWeight={900} fontSize={r * 1.15} fill="#fff">{i + 1}</text>
          <text x={-450 + 2 * r + 56} y={b ? -h * 0.04 : big * 0.35} fontWeight={900} fontSize={big} fill={col}>{a}</text>
          {b && <text x={-450 + 2 * r + 56} y={h * 0.3} fontWeight={800} fontSize={small} fill={INK}>{b}</text>}
          {done !== undefined && t > done && (
            <g transform={`translate(390, 0) scale(${pop(t, done + i * 0.15)})`}>
              <circle r={38} fill="#3aa35a" stroke={INK} strokeWidth={5} />
              <path d="M-18,0 l12,14 l24,-28" fill="none" stroke="#fff" strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
            </g>
          )}
        </g>
      );
    })}
  </>
);

/** biểu đồ giữ chân (tâm khung ở 0,0; khung 860x560). drop = vị trí tụt (0–1), flat = bản đã sửa */
export const RetentionChart: React.FC<{ t: number; at: number; drop?: number; flat?: boolean; ghost?: boolean; label?: string; secs?: string[] }> = ({
  t, at, drop = 0.3, flat = false, ghost = false, label, secs = ["0s", "15s", "30s"],
}) => {
  const W = 700, H = 360, X0 = -350, Y0 = 180;
  const k = kf(t, [at + 0.1, at + 1.4], [0, 1]);
  const f = (x: number) => {
    if (flat) return 1 - 0.12 * x - 0.15 * x * x;
    const base = 1 - 0.1 * x;
    const fall = 0.45 / (1 + Math.exp(-(x - drop) * 60));
    return base - fall - 0.15 * x * x;
  };
  const N = 60;
  const path = (lim: number) =>
    Array.from({ length: N + 1 }, (_, i) => i / N).filter((x) => x <= lim + 1e-6).map((x, i) => `${i ? "L" : "M"}${X0 + x * W},${Y0 - f(x) * H}`).join(" ");
  return (
    <g>
      {!ghost && (
        <>
          <rect x={-430} y={-280} width={860} height={560} rx={28} fill="#fff" stroke={INK} strokeWidth={6} />
          <text x={-390} y={-220} fontWeight={900} fontSize={38} fill={INK}>{label ?? "GIỮ CHÂN NGƯỜI XEM"}</text>
          <path d={`M${X0},${Y0 - H - 10} L${X0},${Y0} L${X0 + W},${Y0}`} fill="none" stroke="#b9b2a4" strokeWidth={5} />
          {secs.map((s, i) => (
            <text key={i} x={X0 + (i / (secs.length - 1)) * W} y={Y0 + 48} textAnchor="middle" fontWeight={800} fontSize={30} fill="#8a8a8a">{s}</text>
          ))}
        </>
      )}
      <path d={path(k)} fill="none" stroke={flat ? "#3aa35a" : C.red} strokeWidth={12} strokeLinecap="round" strokeLinejoin="round" opacity={ghost ? 0.9 : 1} />
    </g>
  );
};
/** toạ độ màn hình của điểm tụt trong RetentionChart (so với tâm khung) */
export const dropPoint = (drop = 0.3) => ({ x: -350 + drop * 700, y: 180 - (1 - 0.1 * drop - 0.225 - 0.15 * drop * drop) * 360 });

/** lịch đăng: weeks hàng x 7 ngày, tâm (0,0). marks(i) = số video ngày thứ i; k = tiến độ hiện (0–1) */
export const PostCalendar: React.FC<{ weeks?: number; marks: (i: number) => number; k?: number; cell?: number; title?: string; gray?: boolean }> = ({
  weeks = 4, marks, k = 1, cell = 110, title, gray = false,
}) => {
  const W = cell * 7, H = cell * weeks;
  const shown = Math.floor(k * weeks * 7 + 1e-6);
  return (
    <g>
      <rect x={-W / 2 - 30} y={-H / 2 - (title ? 110 : 40)} width={W + 60} height={H + (title ? 140 : 70)} rx={26} fill="#fff" stroke={INK} strokeWidth={6} />
      {title && <text x={0} y={-H / 2 - 40} textAnchor="middle" fontWeight={900} fontSize={44} fill={C.red}>{title}</text>}
      {Array.from({ length: weeks * 7 }).map((_, i) => {
        const x = -W / 2 + (i % 7) * cell + cell / 2;
        const y = -H / 2 + Math.floor(i / 7) * cell + cell / 2;
        const n = i < shown ? marks(i) : 0;
        return (
          <g key={i} transform={`translate(${x}, ${y})`}>
            <rect x={-cell / 2 + 6} y={-cell / 2 + 6} width={cell - 12} height={cell - 12} rx={12} fill={n ? (gray ? "#c9c1b0" : "#3aa35a") : "#f1ece2"} stroke="#b9b2a4" strokeWidth={3} />
            {n > 1 && <text y={cell * 0.16} textAnchor="middle" fontWeight={900} fontSize={cell * 0.42} fill="#fff" stroke={INK} strokeWidth={5} paintOrder="stroke">{n}</text>}
            {n === 1 && <path d={`M${-cell * 0.18},0 l${cell * 0.12},${cell * 0.13} l${cell * 0.24},${-cell * 0.26}`} fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />}
          </g>
        );
      })}
    </g>
  );
};

/** thanh tiến độ xem (tâm trái ở 0,0) */
export const WatchBar: React.FC<{ w?: number; k: number; color: string; label?: string }> = ({ w = 360, k, color, label }) => (
  <g>
    <rect x={0} y={-22} width={w} height={44} rx={22} fill="#e6e0d4" stroke={INK} strokeWidth={5} />
    <rect x={0} y={-22} width={Math.max(44, w * k)} height={44} rx={22} fill={color} stroke={INK} strokeWidth={5} />
    {label && <text x={w / 2} y={90} textAnchor="middle" fontWeight={900} fontSize={60} fill={color} stroke={INK} strokeWidth={8} paintOrder="stroke">{label}</text>}
  </g>
);
`````

<!-- FILE: src/lib/xaykenh2.tsx -->
`````tsx
// Thành phần dùng chung cho khuôn ngắn (tập 13+) của series Xây kênh từ số 0.
import React from "react";
import { C, SANS } from "./kit";

const INK = C.ink;

/** chữ HTML thật to có viền, căn giữa ngang, đặt theo top */
export const BigLine: React.FC<{ text: string; y: number; size: number; color?: string }> = ({ text, y, size, color = C.gold }) => (
  <div style={{ position: "absolute", top: y, left: 0, right: 0, textAlign: "center", fontFamily: SANS, fontWeight: 900, fontSize: size, lineHeight: 1, color, WebkitTextStroke: `${size / 9}px ${INK}`, paintOrder: "stroke fill", textShadow: `0 ${size / 18}px 0 rgba(0,0,0,0.35)` }}>
    {text}
  </div>
);

/** nhãn đỏ bo tròn ở đầu khung hook */
export const Kicker: React.FC<{ text: string }> = ({ text }) => (
  <div style={{ position: "absolute", top: 70, left: 0, right: 0, textAlign: "center" }}>
    <span style={{ background: C.red, color: C.cream, fontFamily: SANS, fontWeight: 900, fontSize: 40, padding: "10px 36px", borderRadius: 40, border: `5px solid ${INK}` }}>{text}</span>
  </div>
);

/** người tí hon, tâm chân (0,0) */
export const Mini: React.FC<{ color: string }> = ({ color }) => (
  <g>
    <path d="M-26,0 Q-26,-46 0,-46 Q26,-46 26,0 Z" fill={color} stroke={INK} strokeWidth={5} />
    <circle cx={0} cy={-66} r={20} fill="#f4d2ad" stroke={INK} strokeWidth={5} />
  </g>
);

/** dấu tích xanh / dấu X đỏ trong vòng tròn */
export const Mark: React.FC<{ ok?: boolean; r?: number }> = ({ ok = true, r = 40 }) => (
  <g>
    <circle r={r} fill={ok ? "#3aa35a" : C.red} stroke={INK} strokeWidth={r / 7} />
    {ok ? (
      <path d={`M${-r * 0.45},0 l${r * 0.3},${r * 0.35} l${r * 0.6},${-r * 0.7}`} fill="none" stroke="#fff" strokeWidth={r / 4} strokeLinecap="round" strokeLinejoin="round" />
    ) : (
      <path d={`M${-r * 0.4},${-r * 0.4} L${r * 0.4},${r * 0.4} M${r * 0.4},${-r * 0.4} L${-r * 0.4},${r * 0.4}`} stroke="#fff" strokeWidth={r / 4} strokeLinecap="round" />
    )}
  </g>
);

/** công tắc / nút gạt: on = đã đổi (đỏ, sáng). Tâm (0,0), nhãn bên dưới */
export const Knob: React.FC<{ label: string; on: boolean; color?: string }> = ({ label, on, color = C.red }) => (
  <g>
    <rect x={-90} y={-46} width={180} height={92} rx={46} fill={on ? color : "#d8d2c4"} stroke={INK} strokeWidth={6} />
    <circle cx={on ? 44 : -44} cy={0} r={34} fill="#fff" stroke={INK} strokeWidth={5} />
    <text y={100} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill={INK}>{label}</text>
  </g>
);
`````

<!-- FILE: src/lib/xaykenh3.tsx -->
`````tsx
// Thành phần dùng chung cho tập 21+ của series Xây kênh từ số 0 (khuôn ngắn ~32s).
import React from "react";
import { C, SANS } from "./kit";
import { pop } from "./scene";
import { Mark } from "./xaykenh2";

const INK = C.ink;
export const GREEN = "#3aa35a";
export const BLUE = "#3c6ea0";
export const AV = ["#e0503a", "#3c6ea0", "#3aa35a", "#e8a030", "#7a5ab0", "#e05a7a"];

/** thẻ ngang: tiêu đề + dòng phụ + dấu ✓/✗ (tâm 0,0; rộng 840) */
export const RowCard: React.FC<{ t: number; at: number; title: string; sub?: string; ok?: boolean; mark?: boolean; size?: number }> = ({ t, at, title, sub, ok = true, mark = true, size = 56 }) => {
  if (t < at) return null;
  return (
    <g transform={`scale(${pop(t, at)})`}>
      <rect x={-420} y={-110} width={840} height={220} rx={30} fill="#fff" stroke={INK} strokeWidth={7} />
      <text x={mark ? -60 : 0} y={sub ? -12 : size * 0.35} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size} fill={INK}>{title}</text>
      {sub && <text x={mark ? -60 : 0} y={58} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={38} fill="#5a6470">{sub}</text>}
      {mark && <g transform={`translate(330, 0) scale(${pop(t, at + 0.3)})`}><Mark ok={ok} r={60} /></g>}
    </g>
  );
};

/** cột số liệu mọc lên, gốc đáy (0,0) */
export const Bar: React.FC<{ t: number; at: number; h: number; color: string; label: string; value?: string; w?: number }> = ({ t, at, h, color, label, value, w = 200 }) => {
  const k = t < at ? 0 : Math.min(1, (t - at) / 0.7);
  const e = 1 - Math.pow(1 - k, 3);
  const hh = h * e;
  return (
    <g>
      <rect x={-w / 2} y={-hh} width={w} height={hh} rx={14} fill={color} stroke={INK} strokeWidth={6} />
      <text y={70} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={48} fill={INK}>{label}</text>
      {value && k > 0.6 && <text y={-hh - 24} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={60} fill={INK}>{value}</text>}
    </g>
  );
};

/** đồng xu, tâm (0,0) */
export const Coin: React.FC<{ r?: number; sym?: string }> = ({ r = 60, sym = "$" }) => (
  <g>
    <circle r={r} fill="#f2c230" stroke={INK} strokeWidth={r / 9} />
    <circle r={r * 0.72} fill="none" stroke="#c98f10" strokeWidth={r / 12} />
    <text y={r * 0.33} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={r} fill="#8a5a00">{sym}</text>
  </g>
);

/** con số lớn trong khung, tâm (0,0) */
export const NumBox: React.FC<{ num: string; label: string; color?: string; w?: number }> = ({ num, label, color = C.red, w = 440 }) => (
  <g>
    <rect x={-w / 2} y={-130} width={w} height={260} rx={30} fill="#fff" stroke={INK} strokeWidth={7} />
    <text y={20} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={120} fill={color} stroke={INK} strokeWidth={5} paintOrder="stroke">{num}</text>
    <text y={95} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={38} fill={INK}>{label}</text>
  </g>
);

/** gói hàng / sản phẩm, tâm (0,0) */
export const Box: React.FC<{ color?: string; label?: string }> = ({ color = "#c9a46a", label }) => (
  <g>
    <rect x={-110} y={-90} width={220} height={180} rx={14} fill={color} stroke={INK} strokeWidth={6} />
    <rect x={-20} y={-90} width={40} height={180} fill="#fff" opacity={0.5} />
    {label && <text y={18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={44} fill="#fff" stroke={INK} strokeWidth={6} paintOrder="stroke">{label}</text>}
  </g>
);

/** biểu tượng link (2 mắt xích), tâm (0,0) */
export const LinkIcon: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s}) rotate(-35)`}>
    <rect x={-90} y={-32} width={110} height={64} rx={32} fill="none" stroke={INK} strokeWidth={22} />
    <rect x={-20} y={-32} width={110} height={64} rx={32} fill="none" stroke={INK} strokeWidth={22} />
    <rect x={-90} y={-32} width={110} height={64} rx={32} fill="none" stroke={BLUE} strokeWidth={12} />
    <rect x={-20} y={-32} width={110} height={64} rx={32} fill="none" stroke={BLUE} strokeWidth={12} />
  </g>
);
`````

<!-- FILE: src/lib/tamlinh.tsx -->
`````tsx
// Bộ dựng cảnh tâm linh (tông tối, theo series video-tam-linh): trời đêm, làng, rừng, sương, tiêu đề Anton, phụ đề, ma, tà khí.
import React from "react";
import { Audio, staticFile } from "remotion";
import { loadFont } from "@remotion/fonts";
import { SANS, Timeline, kf } from "./kit";
import { Svg, pop } from "./scene";

loadFont({ family: "Anton", url: staticFile("fonts/Anton-Regular.ttf"), weight: "400" });
export const ANTON = "Anton, Impact, sans-serif";

export const TC = {
  cream: "#efe8dc",
  red: "#e0141e",
  warm: "#ffb347",
  spirit: "#9fd0ff",
  gold: "#ffd27a",
  black: "#03050a",
};

export const win = (t: number, a: number, b: number, f = 0.35) => Math.min(kf(t, [a - f, a], [0, 1]), kf(t, [b - f, b], [1, 0]));

/** trời đêm: gradient theo hue, sao, trăng, mây trôi, phủ đỏ */
export const NightSky: React.FC<{ t: number; hue: number; red?: number; moon?: boolean }> = ({ t, hue, red = 0, moon = true }) => (
  <Svg>
    <defs>
      <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={`hsl(${hue},45%,5%)`} />
        <stop offset="0.45" stopColor={`hsl(${hue},40%,15%)`} />
        <stop offset="1" stopColor={`hsl(${hue},30%,6%)`} />
      </linearGradient>
      <radialGradient id="moonGlow">
        <stop offset="0" stopColor="#fff" stopOpacity="0.55" />
        <stop offset="0.35" stopColor="#cfe0ff" stopOpacity="0.18" />
        <stop offset="1" stopColor="#9fb8ff" stopOpacity="0" />
      </radialGradient>
      <radialGradient id="moon" cx=".4" cy=".4">
        <stop offset="0" stopColor="#fbfbf5" />
        <stop offset="1" stopColor="#b9bcc4" />
      </radialGradient>
      <filter id="blur"><feGaussianBlur stdDeviation="30" /></filter>
      <filter id="blur8"><feGaussianBlur stdDeviation="8" /></filter>
      <radialGradient id="gh" cx=".5" cy=".3"><stop offset="0" stopColor="#e8f0ff" stopOpacity=".95" /><stop offset="1" stopColor="#9fb4d8" stopOpacity="0.15" /></radialGradient>
      <radialGradient id="warm"><stop offset="0" stopColor="#ffcf6b" stopOpacity="0.9" /><stop offset="1" stopColor="#ff7a00" stopOpacity="0" /></radialGradient>
    </defs>
    <rect width={1080} height={1920} fill="url(#sky)" />
    {Array.from({ length: 40 }, (_, i) => (
      <circle key={i} cx={(i * 137) % 1080} cy={(i * 251) % 900} r={i % 3 ? 1.5 : 2.5} fill="#fff" opacity={0.25 + 0.25 * Math.sin(t * 2 + i)} />
    ))}
    {moon && <circle cx={880} cy={230} r={260} fill="url(#moonGlow)" />}
    {moon && <circle cx={880} cy={230} r={95} fill="url(#moon)" />}
    {[0, 1, 2].map((i) => (
      <ellipse key={i} cx={((t * (18 + i * 9) + i * 400) % 1600) - 260} cy={260 + i * 170} rx={340} ry={55} fill="#a9b8d6" opacity={0.1} filter="url(#blur)" />
    ))}
    {red > 0 && <rect width={1080} height={1920} fill="#5a0006" opacity={red} />}
  </Svg>
);

/** làng đêm: cây, mái nhà, cửa sổ ấm, lối đi */
export const Village: React.FC<{ t: number; opacity: number }> = ({ t, opacity }) => {
  if (opacity <= 0) return null;
  const flick = 0.8 + 0.15 * Math.sin(t * 13) * Math.sin(t * 5.3);
  return (
    <Svg opacity={opacity}>
      <g fill={TC.black}>
        <path d="M0 1180 Q60 1120 130 1150 Q190 1090 260 1140 Q330 1100 400 1150 L1080 1150 L1080 1560 L0 1560Z" opacity={0.85} />
        <ellipse cx={870} cy={1010} rx={260} ry={110} />
        <ellipse cx={760} cy={1060} rx={170} ry={90} />
        <ellipse cx={990} cy={1070} rx={150} ry={100} />
        <path d="M850 1100 L830 1420 L900 1420 L885 1100Z" />
        <path d="M-20 1180 L250 1080 L360 1200 L360 1560 L-20 1560Z" fill="#06080d" />
      </g>
      <circle cx={135} cy={1340} r={140} fill="url(#warm)" opacity={0.35 * flick} />
      <rect x={80} y={1270} width={110} height={140} fill={TC.warm} opacity={0.85 * flick} />
      <rect x={80} y={1270} width={110} height={140} fill="none" stroke="#1a1208" strokeWidth={10} />
      <line x1={135} y1={1270} x2={135} y2={1410} stroke="#1a1208" strokeWidth={7} />
      <path d="M0 1500 Q540 1440 1080 1500 V1920 H0Z" fill="#05060a" />
    </Svg>
  );
};

/** rừng đêm: thân cây đen hai bên, tán che kín */
export const Forest: React.FC<{ t: number; opacity: number }> = ({ t, opacity }) => {
  if (opacity <= 0) return null;
  const trees = [[60, 1.2], [210, 0.9], [330, 0.7], [760, 0.75], [880, 0.95], [1020, 1.25], [470, 0.55], [620, 0.5]];
  return (
    <Svg opacity={opacity}>
      {trees.sort((a, b) => a[1] - b[1]).map(([x, s], i) => {
        const sw = Math.sin(t * 0.8 + i) * 4 * s;
        const shade = s < 0.8 ? "#0a0e16" : TC.black;
        return (
          <g key={i} transform={`translate(${x},${1500}) scale(${s})`} fill={shade}>
            <path d={`M-28 0 L-18 -700 L18 -700 L28 0Z`} />
            <path d={`M-18 -420 L-120 -560 L-110 -570 L-14 -470Z M18 -520 L120 -660 L128 -650 L20 -570Z`} />
            <ellipse cx={sw} cy={-760} rx={200} ry={170} />
            <ellipse cx={-110 + sw} cy={-660} rx={120} ry={100} />
            <ellipse cx={110 + sw} cy={-680} rx={130} ry={110} />
          </g>
        );
      })}
      <path d="M0 1480 Q540 1430 1080 1480 V1920 H0Z" fill="#05060a" />
    </Svg>
  );
};

export const Fog: React.FC<{ t: number }> = ({ t }) => (
  <Svg>
    <ellipse cx={300 + Math.sin(t * 0.4) * 80} cy={1330} rx={600} ry={110} fill="#c8d4ea" opacity={0.1} filter="url(#blur)" />
    <ellipse cx={850 - Math.sin(t * 0.3) * 80} cy={1400} rx={500} ry={100} fill="#c8d4ea" opacity={0.09} filter="url(#blur)" />
    <defs>
      <radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity=".85" /></radialGradient>
    </defs>
    <rect width={1080} height={1920} fill="url(#vig)" />
  </Svg>
);

// ---------- hình ----------
export const PERSON_D =
  "M-40,-475 Q0,-492 40,-475 L95,-445 Q122,-425 126,-385 L142,-205 Q144,-182 124,-180 L110,-182 L96,-360 L82,-360 L88,-205 L82,0 L18,0 L8,-200 L-8,-200 L-18,0 L-82,0 L-88,-205 L-82,-360 L-96,-360 L-110,-182 L-124,-180 Q-144,-182 -142,-205 L-126,-385 Q-122,-425 -95,-445Z";

export const Person: React.FC<{ x: number; y: number; s: number; fill?: string; rot?: number; rim?: boolean }> = ({ x, y, s, fill = TC.black, rot = 0, rim }) => (
  <g transform={`translate(${x},${y}) scale(${s}) rotate(${rot})`}>
    <circle cx={0} cy={-545} r={58} fill={fill} />
    <path d={PERSON_D} fill={fill} />
    {rim && <circle cx={0} cy={-545} r={58} fill="none" stroke={TC.spirit} strokeWidth={3 / Math.max(s, 0.3)} opacity={0.5} />}
    {rim && <path d={PERSON_D} fill="none" stroke={TC.spirit} strokeWidth={3 / Math.max(s, 0.3)} opacity={0.35} />}
  </g>
);

const GHOST_D = "M-22 -270 Q0 -300 22 -270 L34 -210 Q60 -170 62 0 Q30 -20 0 5 Q-30 -20 -62 0 Q-60 -170 -34 -210Z";
export const Ghost: React.FC<{ x: number; y: number; s: number; o: number; t: number; arm?: boolean }> = ({ x, y, s, o, t, arm }) => {
  if (o <= 0) return null;
  return (
    <g transform={`translate(${x},${y + Math.sin(t * 2) * 10}) scale(${s})`} opacity={o}>
      <ellipse cx={0} cy={-130} rx={110} ry={200} fill="#cfe0ff" opacity={0.12} filter="url(#blur8)" />
      {arm && <path d="M-40 -170 Q-110 -150 -150 -120" stroke="#c9d6ee" strokeWidth={14} strokeLinecap="round" fill="none" opacity={0.7} />}
      <path d={GHOST_D} fill="url(#gh)" />
      <path d="M-24 -275 Q0 -310 24 -275 L28 -140 Q0 -170 -28 -140Z" fill="#0a0c12" opacity={0.75} />
    </g>
  );
};

export const Wisp: React.FC<{ x: number; y: number; s: number; o: number; t: number; seed: number }> = ({ x, y, s, o, t, seed }) => {
  if (o <= 0) return null;
  const w = Math.sin(t * 3 + seed) * 8;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`} opacity={o}>
      <path d={`M-50 40 Q-70 -30 -30 -70 Q0 -100 30 -70 Q70 -30 50 40 Q${30 + w} 20 20 60 Q0 30 -20 60 Q${-30 - w} 20 -50 40Z`} fill="#0b0b10" />
      <ellipse cx={-16} cy={-30} rx={9} ry={6} fill="#ff3b30" />
      <ellipse cx={16} cy={-30} rx={9} ry={6} fill="#ff3b30" />
      <ellipse cx={0} cy={-30} rx={45} ry={20} fill="#ff3b30" opacity={0.15} filter="url(#blur8)" />
    </g>
  );
};

/** khung tròn có biểu tượng (dùng cho danh sách nguyên nhân/lời khuyên) */
export const IconBadge: React.FC<{ t: number; at: number; x: number; y: number; label: string; color?: string; children: React.ReactNode; until?: number }> = ({ t, at, x, y, label, color = TC.gold, children, until = 1e9 }) => {
  if (t < at || t > until) return null;
  const p = pop(t, at) * kf(t, [until - 0.25, until], [1, 0]);
  return (
    <div style={{ position: "absolute", left: x - 150, top: y - 70, width: 300, textAlign: "center", transform: `scale(${p})` }}>
      <svg width={150} height={130} viewBox="-60 -55 120 110" style={{ display: "block", margin: "0 auto", overflow: "visible" }}>
        <circle r={52} fill="#120e08" stroke={color} strokeWidth={5} />
        <g fill={color} stroke={color} strokeWidth={3} strokeLinecap="round" strokeLinejoin="round">{children}</g>
      </svg>
      <div style={{ fontFamily: ANTON, fontSize: 50, color, textShadow: "0 4px 0 #000, 0 0 20px rgba(0,0,0,.9)" }}>{label}</div>
    </div>
  );
};

// ---------- chữ ----------
export type Line = { s: string; red?: boolean; size?: number };
export const Title: React.FC<{ t: number; lines: Line[]; at: number; until: number; top?: number; force?: boolean }> = ({ t, lines, at, until, top = 120, force }) => {
  if (!force && (t < at || t > until)) return null;
  const p = force ? 1 : pop(t, at);
  const o = force ? 1 : kf(t, [until - 0.25, until], [1, 0]);
  return (
    <div style={{ position: "absolute", top, left: 0, right: 0, textAlign: "center", fontFamily: ANTON, lineHeight: 1.04, opacity: o, transform: `scale(${0.85 + 0.15 * p})` }}>
      {lines.map((l, i) => (
        <div
          key={i}
          style={{
            fontSize: l.size ?? (l.red ? 150 : 96),
            color: l.red ? TC.red : TC.cream,
            transform: l.red ? "skew(-8deg)" : undefined,
            textShadow: l.red ? "0 6px 0 #2a0003, 0 0 40px rgba(255,0,0,.45), 0 0 4px #000" : "0 6px 0 #000, 0 0 30px rgba(0,0,0,.9)",
            margin: l.red ? "4px 0" : 0,
          }}
        >
          {l.s}
        </div>
      ))}
    </div>
  );
};

export const Tag: React.FC<{ t: number; at: number; x: number; y: number; text: string; color?: string; size?: number; until?: number }> = ({ t, at, x, y, text, color = TC.cream, size = 64, until = 1e9 }) => {
  if (t < at || t > until) return null;
  const p = pop(t, at);
  return (
    <div style={{ position: "absolute", left: x - 450, width: 900, top: y - size * 0.6, textAlign: "center", fontFamily: ANTON, fontSize: size, color, whiteSpace: "pre-line", lineHeight: 1.05, transform: `scale(${p})`, opacity: kf(t, [until - 0.25, until], [1, 0]), textShadow: "0 5px 0 #000, 0 0 24px rgba(0,0,0,.95)" }}>
      {text}
    </div>
  );
};

export const DarkCaptions: React.FC<{ t: number; tl: Timeline }> = ({ t, tl }) => {
  const cue = tl.cues.find((c) => t >= c.start && t < c.end);
  if (!cue) return null;
  const p = pop(t, cue.start);
  return (
    <div style={{ position: "absolute", top: 1420, left: 60, right: 60, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 58, lineHeight: 1.18, color: "#fff", transform: `scale(${0.9 + 0.1 * Math.min(p, 1)})`, WebkitTextStroke: "10px #000", paintOrder: "stroke fill", textShadow: "0 4px 18px rgba(0,0,0,.9)" }}>
      {cue.text.split(" ").map((w, i) => (
        <span key={i} style={{ color: /\d/.test(w) ? "#ffd35a" : "#fff" }}>{(i ? " " : "") + w}</span>
      ))}
    </div>
  );
};

export const DarkSources: React.FC<{ t: number; at: number; text: string }> = ({ t, at, text }) => (
  <div style={{ position: "absolute", top: 1590, left: 60, right: 60, textAlign: "center", fontFamily: SANS, fontWeight: 600, fontSize: 19, color: TC.cream, opacity: 0.75 * kf(t, [at, at + 0.4], [0, 1]), textShadow: "0 2px 4px #000" }}>
    Nguồn: {text}
  </div>
);

/** giọng + nhạc nền của series */
export const TamLinhAudio: React.FC<{ slug: string }> = ({ slug }) => (
  <>
    <Audio src={staticFile(`${slug}/voice.wav`)} />
    <Audio src={staticFile("music/tam-linh.wav")} volume={0.13} loop />
  </>
);

/** bát nhang 3 nén, đầu đỏ, khói bay (gốc tại đáy bát) */
export const Incense: React.FC<{ x: number; y: number; s: number; t: number; o?: number }> = ({ x, y, s, t, o = 1 }) => {
  if (o <= 0) return null;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`} opacity={o}>
      {[-24, 0, 24].map((dx, i) => {
        const tipX = dx * 1.6, tipY = -190;
        return (
          <g key={i}>
            <line x1={dx * 0.4} y1={-40} x2={tipX} y2={tipY} stroke="#c9a46a" strokeWidth={6} />
            <circle cx={tipX} cy={tipY} r={7} fill="#ff4a1c" />
            <circle cx={tipX} cy={tipY} r={20} fill="#ff4a1c" opacity={0.3 + 0.15 * Math.sin(t * 6 + i)} filter="url(#blur8)" />
            {[0, 1, 2].map((k) => {
              const u = (t * 0.35 + k / 3 + i * 0.17) % 1;
              return <circle key={k} cx={tipX + Math.sin(u * 7 + i) * 22 * u} cy={tipY - 20 - u * 220} r={10 + u * 26} fill="#d9dde6" opacity={(1 - u) * 0.18} />;
            })}
          </g>
        );
      })}
      <path d="M-70 -50 L70 -50 L55 0 L-55 0Z" fill="#6b4a2b" stroke="#2b1a0c" strokeWidth={5} />
      <rect x={-78} y={-62} width={156} height={16} rx={6} fill="#8a6136" />
    </g>
  );
};

/** bàn tay trắng bệch vươn lên (gốc tại cổ tay) */
export const PaleHand: React.FC<{ x: number; y: number; s: number; o: number; rot?: number }> = ({ x, y, s, o, rot = 0 }) => {
  if (o <= 0) return null;
  return (
    <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`} opacity={o}>
      <ellipse cx={0} cy={-80} rx={70} ry={90} fill="#bfe6d8" opacity={0.15} filter="url(#blur8)" />
      <path d="M-22 60 L-26 -40 L-40 -110 Q-42 -122 -32 -122 Q-24 -122 -22 -110 L-14 -60 L-14 -140 Q-14 -152 -4 -152 Q6 -152 6 -140 L8 -64 L14 -146 Q16 -158 26 -156 Q36 -154 34 -142 L28 -60 L40 -122 Q44 -132 52 -128 Q60 -124 56 -112 L40 -30 L52 -46 Q62 -56 70 -48 Q76 -40 66 -28 L30 20 L26 60Z" fill="#cfe7df" stroke="#5f8f86" strokeWidth={3} />
    </g>
  );
};
`````

<!-- FILE: src/lib/worldmap.tsx -->
`````tsx
// Bản đồ thế giới kiểu cổ dùng dữ liệu của tools/geo_world.py.
import React from "react";
import { C, Cam, camTransform } from "./kit";

export type WorldGeo = {
  land: string;
  proj: { lon0: number; K: number; R: number; Y0: number };
  places: Record<string, [number, number]>;
};

export const projector = (g: WorldGeo) => (lon: number, lat: number): [number, number] => {
  const { lon0, K, R, Y0 } = g.proj;
  return [(lon - lon0) * K, Y0 - R * Math.log(Math.tan(Math.PI / 4 + (lat * Math.PI) / 360))];
};

/** children được vẽ trong hệ toạ độ bản đồ (đi theo camera) */
export const WorldMap: React.FC<{ geo: WorldGeo; cam: Cam; children?: React.ReactNode; highlight?: { clip: string; opacity: number } }> = ({
  geo,
  cam,
  children,
  highlight,
}) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
    <defs>
      <radialGradient id="wsea" cx="50%" cy="45%" r="75%">
        <stop offset="0%" stopColor={C.sea} />
        <stop offset="100%" stopColor={C.seaDeep} />
      </radialGradient>
      <clipPath id="hl">
        <path d={highlight?.clip ?? ""} />
      </clipPath>
    </defs>
    <rect width={1080} height={1920} fill="url(#wsea)" />
    <g style={{ transform: camTransform(cam) }}>
      <path d={geo.land} fill="none" stroke="#7d93a3" strokeWidth={7 / cam.s} opacity={0.35} strokeLinejoin="round" />
      <path d={geo.land} fill={C.land} stroke={C.landEdge} strokeWidth={1.6 / cam.s} strokeLinejoin="round" />
      {highlight && highlight.opacity > 0 && (
        <g clipPath="url(#hl)" opacity={highlight.opacity}>
          <path d={geo.land} fill={C.red} stroke={C.redDark} strokeWidth={2 / cam.s} strokeLinejoin="round" />
        </g>
      )}
      {children}
    </g>
  </svg>
);

export type CountryGeo = WorldGeo & { countries: Record<string, string>; centers: Record<string, [number, number]> };

export type Fill = { d: string; color: string; opacity: number; clip?: string; edge?: string };

/** Bản đồ theo nước: nền đất liền + các lớp tô màu (mỗi lớp có thể cắt theo polygon `clip`). `over` vẽ trên cùng. */
export const CountryMap: React.FC<{ land: string; cam: Cam; fills: Fill[]; children?: React.ReactNode }> = ({ land, cam, fills, children }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
    <defs>
      <radialGradient id="csea" cx="50%" cy="45%" r="75%">
        <stop offset="0%" stopColor={C.sea} />
        <stop offset="100%" stopColor={C.seaDeep} />
      </radialGradient>
      {fills.map((f, i) =>
        f.clip ? (
          <clipPath key={i} id={`fc${i}`}>
            <path d={f.clip} />
          </clipPath>
        ) : null,
      )}
    </defs>
    <rect width={1080} height={1920} fill="url(#csea)" />
    <g style={{ transform: camTransform(cam) }}>
      <path d={land} fill="none" stroke="#7d93a3" strokeWidth={7 / cam.s} opacity={0.35} strokeLinejoin="round" />
      <path d={land} fill={C.land} stroke={C.landEdge} strokeWidth={1.4 / cam.s} strokeLinejoin="round" />
      {fills.map((f, i) =>
        f.opacity > 0.001 && f.d ? (
          <path
            key={i}
            d={f.d}
            clipPath={f.clip ? `url(#fc${i})` : undefined}
            fill={f.color}
            stroke={f.edge ?? C.redDark}
            strokeWidth={1.8 / cam.s}
            strokeLinejoin="round"
            opacity={f.opacity}
          />
        ) : null,
      )}
      {children}
    </g>
  </svg>
);

export type Region = { poly: string; reveal?: string; color: string; edge: string; opacity: number };

/** Bản đồ đất liền + các vùng tô màu: `poly` = ranh giới vùng (cắt theo đất liền), `reveal` = hình lộ dần (vd vòng tròn lan) */
export const RegionMap: React.FC<{ land: string; cam: Cam; regions: Region[]; children?: React.ReactNode; under?: React.ReactNode }> = ({
  land,
  cam,
  regions,
  children,
  under,
}) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
    <defs>
      <radialGradient id="rsea" cx="50%" cy="45%" r="75%">
        <stop offset="0%" stopColor={C.sea} />
        <stop offset="100%" stopColor={C.seaDeep} />
      </radialGradient>
      {regions.map((r, i) => (
        <React.Fragment key={i}>
          <clipPath id={`rp${i}`}>
            <path d={r.poly} />
          </clipPath>
          {r.reveal && (
            <clipPath id={`rr${i}`}>
              <path d={r.reveal} />
            </clipPath>
          )}
        </React.Fragment>
      ))}
    </defs>
    <rect width={1080} height={1920} fill="url(#rsea)" />
    <g style={{ transform: camTransform(cam) }}>
      {under}
      <path d={land} fill="none" stroke="#7d93a3" strokeWidth={7 / cam.s} opacity={0.35} strokeLinejoin="round" />
      <path d={land} fill={C.land} stroke={C.landEdge} strokeWidth={1.4 / cam.s} strokeLinejoin="round" />
      {regions.map((r, i) =>
        r.opacity > 0.001 ? (
          <g key={i} clipPath={r.reveal ? `url(#rr${i})` : undefined} opacity={r.opacity}>
            <g clipPath={`url(#rp${i})`}>
              <path d={land} fill={r.color} stroke={r.edge} strokeWidth={2.2 / cam.s} strokeLinejoin="round" />
            </g>
            <path d={r.poly} fill="none" stroke={r.edge} strokeWidth={3 / cam.s} strokeDasharray={`${8 / cam.s} ${6 / cam.s}`} opacity={0} />
          </g>
        ) : null,
      )}
      {children}
    </g>
  </svg>
);
`````

<!-- FILE: src/lib/mongol.tsx -->
`````tsx
// Thảo nguyên & đồ vật cho video Mông Cổ: ngựa phi, kỵ sĩ bắn cung, lạc đà, lều du mục, cờ chín đuôi,
// tường thành sụp, cây mọc lại, Mặt Trăng.
import React from "react";
import { interpolateColors } from "remotion";
import { C, useTime } from "./kit";
import { LOOKS, Person, PersonLook, Expr } from "./people";

const INK = C.ink;
const SW = 4;

/** Ngựa nhìn ngang, đầu hướng phải, gốc giữa hai chân trên mặt đất. phase: chu kỳ phi (0..1 lặp) */
export const Horse: React.FC<{ phase: number; color?: string; mane?: string; saddle?: string; gallop?: boolean }> = ({
  phase,
  color = "#8a5a33",
  mane = "#2a1d14",
  saddle,
  gallop = true,
}) => {
  const a = phase * Math.PI * 2;
  const amp = gallop ? 1 : 0.25;
  const leg = (x: number, ang: number, back: boolean) => (
    <g transform={`rotate(${ang}, ${x}, -112)`}>
      <path d={`M${x - 11},-120 L${x + 11},-120 L${x + 7},-14 L${x - 7},-14 Z`} fill={back ? shade(color) : color} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      <rect x={x - 10} y={-16} width={20} height={14} rx={3} fill={INK} />
    </g>
  );
  const bob = gallop ? Math.sin(a * 2) * 5 : 0;
  return (
    <g transform={`translate(0, ${bob})`}>
      {/* chân phía sau (tối) */}
      {leg(-62, Math.sin(a + 1.2) * 32 * amp, true)}
      {leg(58, Math.sin(a + 2.6) * 34 * amp, true)}
      {/* đuôi */}
      <path d={`M-96,-150 Q-140,${-150 + Math.sin(a) * 10} -150,${-90 + Math.sin(a) * 14} Q-120,-110 -100,-128 Z`} fill={mane} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      {/* thân */}
      <ellipse cx={0} cy={-140} rx={102} ry={44} fill={color} stroke={INK} strokeWidth={SW} />
      {/* cổ + đầu */}
      <path d="M52,-168 L96,-238 L130,-226 L100,-150 Z" fill={color} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      <path d="M96,-240 Q118,-256 168,-224 Q178,-210 166,-202 Q140,-204 118,-212 Z" fill={color} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      <path d="M100,-246 L104,-268 L114,-248 Z" fill={color} stroke={INK} strokeWidth={3} />
      <circle cx={128} cy={-226} r={4} fill={INK} />
      <path d="M58,-170 Q70,-210 98,-244 L106,-236 Q84,-206 72,-164 Z" fill={mane} stroke={INK} strokeWidth={3} />
      {saddle && (
        <g>
          <path d="M-40,-182 Q0,-196 36,-182 L32,-150 L-36,-150 Z" fill={saddle} stroke={INK} strokeWidth={SW} />
          <path d="M-36,-150 L32,-150" stroke="#e8b931" strokeWidth={4} />
        </g>
      )}
      {/* chân phía trước */}
      {leg(-48, Math.sin(a) * 34 * amp, false)}
      {leg(72, Math.sin(a + 3.6) * 36 * amp, false)}
    </g>
  );
};

const shade = (c: string) => interpolateColors(0.35, [0, 1], [c, "#000000"]);

/** Cây cung cầm ở tay (gốc ở tay), dây kéo 0..1 */
export const Bow: React.FC<{ draw?: number; angle?: number }> = ({ draw = 0, angle = 0 }) => (
  <g transform={`rotate(${angle})`}>
    <path d="M0,-70 Q34,-50 30,0 Q34,50 0,70" fill="none" stroke="#6b4a2a" strokeWidth={8} strokeLinecap="round" />
    <path d="M0,-70 Q34,-50 30,0 Q34,50 0,70" fill="none" stroke={INK} strokeWidth={2} />
    <path d={`M0,-70 L${-draw * 40},0 L0,70`} fill="none" stroke="#f3ead8" strokeWidth={2.5} />
    {draw > 0.05 && <path d={`M${-draw * 40},0 L${110 - draw * 40},0`} stroke={INK} strokeWidth={4} />}
    {draw > 0.05 && <path d={`M${110 - draw * 40},0 l-14,-7 l0,14 Z`} fill={INK} />}
  </g>
);

/** Kỵ sĩ: người ngồi trên ngựa, tay phải cầm cung. backShot: quay người bắn ngược ra sau */
export const Rider: React.FC<{ phase: number; look?: PersonLook; expr?: Expr; bow?: boolean; backShot?: boolean; color?: string; draw?: number }> = ({
  phase,
  look = LOOKS.warrior1,
  expr = "angry",
  bow = true,
  backShot,
  color,
  draw = 0,
}) => {
  const bob = Math.sin(phase * Math.PI * 4) * 5;
  return (
    <g>
      <g transform={`translate(-6, ${-120 + bob}) scale(${backShot ? -1 : 1}, 1)`}>
        <Person look={look} expr={expr} armR={-90} armL={backShot ? -60 : 30} />
        {bow && (
          <g transform={`translate(80, -124)`}>
            <Bow draw={draw} />
          </g>
        )}
      </g>
      <Horse phase={phase} color={color} saddle="#b5412f" />
    </g>
  );
};

/** Lạc đà chở hàng, đầu hướng phải */
export const Camel: React.FC<{ phase: number }> = ({ phase }) => {
  const a = phase * Math.PI * 2;
  const leg = (x: number, ang: number, dark?: boolean) => (
    <g transform={`rotate(${ang}, ${x}, -120)`}>
      <rect x={x - 8} y={-124} width={16} height={112} rx={6} fill={dark ? "#b08850" : "#d1a868"} stroke={INK} strokeWidth={SW} />
      <ellipse cx={x} cy={-10} rx={12} ry={7} fill="#8a6a3a" stroke={INK} strokeWidth={3} />
    </g>
  );
  return (
    <g>
      {leg(-50, Math.sin(a + 1) * 18, true)}
      {leg(46, Math.sin(a + 2.5) * 18, true)}
      <path d="M-90,-130 Q-92,-176 -50,-178 Q-30,-238 6,-180 Q30,-232 58,-176 Q90,-170 92,-130 Q0,-96 -90,-130 Z" fill="#d1a868" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      <path d="M80,-150 Q110,-170 116,-220 L140,-228 Q160,-222 158,-208 L136,-204 Q132,-160 98,-128 Z" fill="#d1a868" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      <circle cx={142} cy={-218} r={3.5} fill={INK} />
      <path d="M-92,-128 Q-110,-110 -104,-90" fill="none" stroke={INK} strokeWidth={4} />
      {/* hàng hoá: kiện lụa */}
      <rect x={-46} y={-206} width={44} height={34} rx={6} fill={C.red} stroke={INK} strokeWidth={3} />
      <rect x={12} y={-204} width={40} height={30} rx={6} fill="#3c6ea0" stroke={INK} strokeWidth={3} />
      <path d="M-46,-190 L-2,-190 M12,-190 L52,-190" stroke="#e8b931" strokeWidth={3} />
      {leg(-38, Math.sin(a) * 18)}
      {leg(58, Math.sin(a + 3.6) * 18)}
    </g>
  );
};

/** Lều du mục (ger) */
export const Ger: React.FC = () => (
  <g>
    <path d="M-110,0 L-110,-70 Q-100,-120 0,-140 Q100,-120 110,-70 L110,0 Z" fill="#f3ead8" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
    <path d="M-110,-70 Q0,-92 110,-70" fill="none" stroke={INK} strokeWidth={3} />
    <path d="M-110,-40 Q0,-58 110,-40" fill="none" stroke="#b5412f" strokeWidth={6} />
    <rect x={-22} y={-58} width={44} height={58} fill="#c0392b" stroke={INK} strokeWidth={SW} />
    <path d="M-22,-58 L22,0 M22,-58 L-22,0" stroke="#e8b931" strokeWidth={3} />
    <circle cx={0} cy={-140} r={10} fill="#6b4a2a" stroke={INK} strokeWidth={3} />
  </g>
);

/** Cờ chín đuôi (tug trắng) của Thành Cát Tư Hãn */
export const NineTailBanner: React.FC<{ wave: number }> = ({ wave }) => (
  <g>
    <rect x={-5} y={-330} width={10} height={330} fill="#6b4a2a" stroke={INK} strokeWidth={3} />
    <path d="M0,-370 L-12,-336 L12,-336 Z" fill="#e8b931" stroke={INK} strokeWidth={3} />
    <ellipse cx={0} cy={-332} rx={26} ry={8} fill="#e8b931" stroke={INK} strokeWidth={3} />
    {Array.from({ length: 9 }).map((_, i) => {
      const x = -24 + i * 6;
      const sw = Math.sin(wave * 2 + i * 0.6) * 10;
      return (
        <path
          key={i}
          d={`M${x},-326 Q${x + sw},-280 ${x + sw * 1.6 + (i - 4) * 4},-230`}
          stroke="#f6f1e6"
          strokeWidth={10}
          fill="none"
          strokeLinecap="round"
        />
      );
    })}
    {Array.from({ length: 9 }).map((_, i) => {
      const x = -24 + i * 6;
      const sw = Math.sin(wave * 2 + i * 0.6) * 10;
      return (
        <path key={`o${i}`} d={`M${x},-326 Q${x + sw},-280 ${x + sw * 1.6 + (i - 4) * 4},-230`} stroke={INK} strokeWidth={1.5} fill="none" opacity={0.5} />
      );
    })}
  </g>
);

/** Tường thành; crumble 0..1 (các khối đá rơi ra) */
export const Wall: React.FC<{ crumble: number }> = ({ crumble }) => {
  const blocks: React.ReactNode[] = [];
  let k = 0;
  for (let row = 0; row < 6; row++) {
    for (let col = 0; col < 7; col++) {
      const x = -350 + col * 100 + (row % 2) * 50;
      const y = -60 - row * 60;
      const seed = Math.sin(k * 12.9898) * 43758.5453;
      const r = seed - Math.floor(seed);
      const delay = r * 0.4 + (5 - row) * 0.05;
      const c = Math.max(0, (crumble - delay) / (1 - delay + 0.001));
      const dx = (r - 0.5) * 500 * c;
      const dy = c * c * 900;
      blocks.push(
        <rect
          key={k}
          x={x - 48}
          y={y - 28}
          width={96}
          height={56}
          rx={4}
          fill={row % 2 ? "#a89880" : "#b8a88e"}
          stroke={INK}
          strokeWidth={SW}
          transform={`translate(${dx}, ${dy}) rotate(${(r - 0.5) * 140 * c}, ${x}, ${y})`}
          opacity={1 - Math.max(0, c - 0.7) * 3}
        />,
      );
      k++;
    }
  }
  // răng cưa
  for (let i = 0; i < 7; i++) {
    const x = -330 + i * 110;
    const seed = Math.sin((i + 50) * 12.9898) * 43758.5453;
    const r = seed - Math.floor(seed);
    const c = Math.max(0, (crumble - r * 0.3) / 0.7);
    blocks.push(
      <rect
        key={`t${i}`}
        x={x - 30}
        y={-440}
        width={60}
        height={50}
        fill="#b8a88e"
        stroke={INK}
        strokeWidth={SW}
        transform={`translate(${(r - 0.5) * 400 * c}, ${c * c * 1000}) rotate(${(r - 0.5) * 160 * c}, ${x}, -415)`}
      />,
    );
  }
  return <g>{blocks}</g>;
};

/** Cây (tán tròn), grow 0..1 */
export const Tree: React.FC<{ grow: number; hue?: number }> = ({ grow, hue = 0 }) => {
  if (grow <= 0) return null;
  const g = Math.min(1, grow);
  const greens = ["#3f8f4a", "#2f7a3c", "#4b9a52"];
  return (
    <g transform={`scale(${g})`}>
      <path d="M-10,0 L-6,-90 L6,-90 L10,0 Z" fill="#7a4a26" stroke={INK} strokeWidth={SW} />
      <circle cx={0} cy={-130} r={56} fill={greens[hue % 3]} stroke={INK} strokeWidth={SW} />
      <circle cx={-34} cy={-100} r={36} fill={greens[(hue + 1) % 3]} stroke={INK} strokeWidth={SW} />
      <circle cx={36} cy={-102} r={38} fill={greens[(hue + 2) % 3]} stroke={INK} strokeWidth={SW} />
    </g>
  );
};

/** Mặt Trăng (đĩa xám có miệng hố), bán kính r */
export const Moon: React.FC<{ r: number; sw?: number }> = ({ r, sw = 4 }) => (
  <g>
    <circle r={r} fill="#cfcac0" stroke={INK} strokeWidth={sw} />
    {[[-0.35, -0.3, 0.2], [0.3, -0.1, 0.14], [0.05, 0.4, 0.22], [-0.45, 0.25, 0.1], [0.45, 0.42, 0.09], [0.1, -0.55, 0.1]].map(([x, y, rr], i) => (
      <circle key={i} cx={x * r} cy={y * r} r={rr * r} fill="#b3ada2" stroke="#8f897e" strokeWidth={sw * 0.6} />
    ))}
  </g>
);

/** Thảo nguyên: mood "snow" (bão tuyết chiều), "day", "sunset" */
export const Steppe: React.FC<{ mood: number; snow?: number; gers?: number }> = ({ mood, snow = 0, gers = 0 }) => {
  const t = useTime();
  // mood: 0 = tuyết xám, 1 = ngày trong, 2 = hoàng hôn
  const sky1 = interpolateColors(mood, [0, 1, 2], ["#5e6a78", "#7fbde0", "#e06a3a"]);
  const sky2 = interpolateColors(mood, [0, 1, 2], ["#b9c2c8", "#e3f2f5", "#ffcf7a"]);
  const hill = interpolateColors(mood, [0, 1, 2], ["#8f9aa0", "#6f9a6a", "#6b3a3a"]);
  const ground = interpolateColors(mood, [0, 1, 2], ["#dfe4e6", "#9cbf6a", "#8a5a3a"]);
  const ground2 = interpolateColors(mood, [0, 1, 2], ["#c8d0d4", "#86ad58", "#6b442c"]);
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <linearGradient id="stsky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={sky1} />
          <stop offset="1" stopColor={sky2} />
        </linearGradient>
      </defs>
      <rect width={1080} height={1100} fill="url(#stsky)" />
      <circle cx={760} cy={880} r={110} fill="#ffdf8a" opacity={Math.max(0, mood - 1)} />
      <path d="M-20,1000 Q160,860 360,930 Q560,820 760,920 Q920,860 1100,940 L1100,1100 L-20,1100 Z" fill={hill} stroke={INK} strokeWidth={6} />
      {gers > 0 &&
        [[230, 1010, 0.55], [420, 990, 0.45], [880, 1000, 0.5]].map(([x, y, s], i) => (
          <g key={i} transform={`translate(${x}, ${y}) scale(${s})`} opacity={gers}>
            <Ger />
          </g>
        ))}
      <path d="M-20,1060 Q300,1010 600,1050 Q850,1080 1100,1040 L1100,1920 L-20,1920 Z" fill={ground} stroke={INK} strokeWidth={6} />
      {Array.from({ length: 26 }).map((_, i) => {
        const x = (i * 197) % 1080;
        const y = 1120 + ((i * 89) % 600);
        return <path key={i} d={`M${x},${y} l8,-24 l6,22 l8,-18 l4,20`} fill="none" stroke={ground2} strokeWidth={5} strokeLinecap="round" />;
      })}
      {snow > 0 &&
        Array.from({ length: 90 }).map((_, i) => {
          const sp = 0.6 + ((i * 37) % 10) / 10;
          const x = ((i * 113 + t * 260 * sp) % 1200) - 60;
          const y = ((i * 211 + t * 180 * sp) % 1900) + 10;
          return <circle key={i} cx={x} cy={y} r={2 + (i % 4)} fill="#fff" opacity={snow * 0.85} />;
        })}
    </svg>
  );
};

/** Vạch tốc độ (gió) */
export const SpeedLines: React.FC<{ y0: number; y1: number; opacity?: number }> = ({ y0, y1, opacity = 1 }) => {
  const t = useTime();
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity }}>
      {Array.from({ length: 14 }).map((_, i) => {
        const y = y0 + ((i * 97) % (y1 - y0));
        const len = 120 + ((i * 53) % 160);
        const x = 1200 - ((t * 1400 + i * 233) % 1500);
        return <line key={i} x1={x} x2={x + len} y1={y} y2={y} stroke="#fffaf0" strokeWidth={5} strokeLinecap="round" opacity={0.7} />;
      })}
    </svg>
  );
};
`````

<!-- FILE: src/lib/industry.tsx -->
`````tsx
// Bối cảnh & đồ vật cho video lịch sử hiện đại: biển bão (hải chiến), nhà máy, tàu hoả, tàu hơi nước, đại bác…
import React from "react";
import { C, SANS, STICKER_FILTER, kf, usePop, useTime } from "./kit";

const INK = C.ink;
const SW = 4;

/** Biển bão: trời xám, mây, mặt biển (lớp sau) */
export const StormSea: React.FC<{ flash?: number }> = ({ flash = 0 }) => {
  const t = useTime();
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <linearGradient id="ssky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3a4250" />
          <stop offset="1" stopColor="#8a8f8f" />
        </linearGradient>
        <linearGradient id="ssea" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3f5a68" />
          <stop offset="1" stopColor="#22343f" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1100} fill="url(#ssky)" />
      {[[160, 420, 1], [620, 360, 1.3], [980, 470, 0.9], [380, 560, 0.8]].map(([x, y, s], i) => (
        <g key={i} transform={`translate(${x + Math.sin(t * 0.5 + i) * 20}, ${y}) scale(${s})`} opacity={0.75}>
          <ellipse cx={0} cy={0} rx={140} ry={46} fill="#5b6370" />
          <ellipse cx={-60} cy={-24} rx={70} ry={44} fill="#5b6370" />
          <ellipse cx={50} cy={-30} rx={80} ry={52} fill="#5b6370" />
        </g>
      ))}
      <rect y={1040} width={1080} height={880} fill="url(#ssea)" />
      {Array.from({ length: 9 }).map((_, row) => (
        <path
          key={row}
          d={Array.from({ length: 14 })
            .map((_, i) => {
              const x = i * 90 - 60 + ((t * 30 * (row % 2 ? 1 : -1) + row * 37) % 90);
              const y = 1070 + row * 95;
              return `M${x},${y} q22,-14 45,0`;
            })
            .join(" ")}
          stroke="#9fb6bf"
          strokeWidth={4}
          fill="none"
          opacity={0.55}
          strokeLinecap="round"
        />
      ))}
      <rect width={1080} height={1920} fill="#fff6d0" opacity={flash * 0.35} />
    </svg>
  );
};

/** Sóng phía trước (che phần tàu chìm) */
export const FrontWaves: React.FC<{ y: number; color?: string }> = ({ y, color = "#2b4552" }) => {
  const t = useTime();
  const off = (t * 60) % 160;
  let d = `M-200,${y}`;
  for (let x = -200; x < 1300; x += 160) d += ` q40,-34 80,0 q40,34 80,0`;
  d += ` L1300,1920 L-200,1920 Z`;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <g transform={`translate(${-off}, ${Math.sin(t * 2) * 6})`}>
        <path d={d} fill={color} stroke={INK} strokeWidth={6} />
        <path d={d.split(" L1300")[0]} fill="none" stroke="#e8f0f0" strokeWidth={7} opacity={0.7} transform="translate(0,6)" />
      </g>
    </svg>
  );
};

/** Khói súng: các cụm tròn xám nở to rồi tan; t0 = lúc bắn */
export const Smoke: React.FC<{ x: number; y: number; t0: number; scale?: number; dark?: boolean }> = ({ x, y, t0, scale = 1, dark }) => {
  const t = useTime();
  const k = t - t0;
  if (k < 0 || k > 2.2) return null;
  const grow = kf(k, [0, 0.5, 2.2], [0.3, 1, 1.5]);
  const op = kf(k, [0, 0.15, 1.4, 2.2], [0, 0.95, 0.6, 0]);
  const flash = kf(k, [0, 0.06, 0.2], [0, 1, 0]);
  const col = dark ? "#2e2a2a" : "#e9e4da";
  return (
    <svg width={400} height={400} style={{ position: "absolute", left: x - 200, top: y - 200, overflow: "visible" }}>
      <circle cx={200} cy={200} r={60 * scale} fill="#ffd35a" opacity={flash} />
      <g opacity={op} transform={`translate(200,${200 - k * 30}) scale(${grow * scale})`}>
        {[[0, 0, 50], [-40, 10, 36], [42, 8, 38], [-14, -30, 40], [24, -26, 34]].map(([cx, cy, r], i) => (
          <circle key={i} cx={cx} cy={cy} r={r} fill={col} stroke={INK} strokeWidth={3} />
        ))}
      </g>
    </svg>
  );
};

/** Nhà máy thời Cách mạng Công nghiệp: nền trời khói, xưởng mái răng cưa, ống khói nhả khói, đường ray */
export const Factory: React.FC = () => {
  const t = useTime();
  const chimneys = [
    [150, 640, 1.0],
    [420, 560, 1.2],
    [700, 610, 1.0],
    [930, 540, 1.1],
  ];
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <linearGradient id="fsky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#6d6a73" />
          <stop offset="1" stopColor="#d9a56b" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1200} fill="url(#fsky)" />
      <circle cx={760} cy={620} r={80} fill="#f2c58a" opacity={0.6} />
      {/* khói */}
      {chimneys.map(([x, top], i) =>
        Array.from({ length: 6 }).map((_, j) => {
          const k = ((t * 0.45 + j / 6 + i * 0.13) % 1);
          return (
            <circle
              key={`${i}-${j}`}
              cx={x + k * 160 + Math.sin(k * 6 + i) * 14}
              cy={top - 40 - k * 420}
              r={26 + k * 70}
              fill="#4a4548"
              opacity={0.75 * (1 - k)}
            />
          );
        }),
      )}
      {/* ống khói */}
      {chimneys.map(([x, top], i) => (
        <g key={i}>
          <path d={`M${x - 30},1000 L${x - 22},${top} L${x + 22},${top} L${x + 30},1000 Z`} fill="#9c4a33" stroke={INK} strokeWidth={6} />
          <rect x={x - 30} y={top - 18} width={60} height={22} fill="#7d3a28" stroke={INK} strokeWidth={6} />
          {[0.3, 0.55, 0.8].map((f) => (
            <line key={f} x1={x - 26} x2={x + 26} y1={top + (1000 - top) * f} y2={top + (1000 - top) * f} stroke="#7d3a28" strokeWidth={5} />
          ))}
        </g>
      ))}
      {/* xưởng mái răng cưa */}
      <path
        d="M-20,1180 L-20,900 L80,820 L80,900 L200,820 L200,900 L320,820 L320,900 L440,820 L440,900 L560,820 L560,900 L680,820 L680,900 L800,820 L800,900 L920,820 L920,900 L1100,820 L1100,1180 Z"
        fill="#b25e3e"
        stroke={INK}
        strokeWidth={7}
        strokeLinejoin="round"
      />
      {Array.from({ length: 9 }).map((_, i) => (
        <g key={i}>
          <rect x={30 + i * 118} y={960} width={60} height={80} fill="#f2c26b" stroke={INK} strokeWidth={5} opacity={0.5 + 0.5 * Math.abs(Math.sin(t * 3 + i))} />
          <line x1={60 + i * 118} x2={60 + i * 118} y1={960} y2={1040} stroke={INK} strokeWidth={4} />
        </g>
      ))}
      {/* nền + ray */}
      <rect y={1180} width={1080} height={740} fill="#6a5a48" stroke={INK} strokeWidth={6} />
      <rect y={1320} width={1080} height={30} fill="#4a3e33" />
      {Array.from({ length: 24 }).map((_, i) => (
        <rect key={i} x={i * 48 - 10} y={1300} width={22} height={70} fill="#5b3a1e" stroke={INK} strokeWidth={3} />
      ))}
      <rect y={1308} width={1080} height={10} fill="#bfc4c8" stroke={INK} strokeWidth={2} />
      <rect y={1350} width={1080} height={10} fill="#bfc4c8" stroke={INK} strokeWidth={2} />
    </svg>
  );
};

/** Đầu máy hơi nước + 2 toa, mũi hướng phải; gốc tại mặt ray */
export const Train: React.FC<{ wheel: number }> = ({ wheel }) => {
  const Wheel = ({ x, r }: { x: number; r: number }) => (
    <g transform={`translate(${x}, ${-r}) rotate(${wheel})`}>
      <circle r={r} fill="#c0392b" stroke={INK} strokeWidth={SW} />
      <path d={`M${-r},0 L${r},0 M0,${-r} L0,${r}`} stroke={INK} strokeWidth={3} />
      <circle r={r * 0.25} fill="#e8b931" stroke={INK} strokeWidth={3} />
    </g>
  );
  return (
    <g>
      {/* toa */}
      {[-560, -330].map((x) => (
        <g key={x}>
          <rect x={x} y={-150} width={200} height={110} rx={8} fill="#2f5d50" stroke={INK} strokeWidth={SW} />
          {[0, 1, 2].map((i) => (
            <rect key={i} x={x + 20 + i * 60} y={-130} width={40} height={40} fill="#f2c26b" stroke={INK} strokeWidth={3} />
          ))}
          <rect x={x - 10} y={-162} width={220} height={16} rx={6} fill="#5b3a1e" stroke={INK} strokeWidth={3} />
          <Wheel x={x + 45} r={26} />
          <Wheel x={x + 155} r={26} />
          <rect x={x + 200} y={-70} width={30} height={10} fill={INK} />
        </g>
      ))}
      {/* đầu máy */}
      <rect x={-100} y={-210} width={90} height={170} fill="#1f3a33" stroke={INK} strokeWidth={SW} />
      <rect x={-86} y={-190} width={60} height={50} fill="#f2c26b" stroke={INK} strokeWidth={3} />
      <rect x={-112} y={-224} width={114} height={18} rx={6} fill="#5b3a1e" stroke={INK} strokeWidth={3} />
      <rect x={-10} y={-150} width={190} height={100} rx={46} fill="#2f5d50" stroke={INK} strokeWidth={SW} />
      <path d="M128,-150 L120,-232 L168,-232 L160,-150 Z" fill="#1f1f24" stroke={INK} strokeWidth={SW} />
      <circle cx={60} cy={-158} r={16} fill="#e8b931" stroke={INK} strokeWidth={3} />
      <path d="M180,-60 L226,-20 L180,-20 Z" fill="#c0392b" stroke={INK} strokeWidth={3} />
      <line x1={20} x2={150} y1={-46} y2={-46} stroke="#e8b931" strokeWidth={6} />
      <Wheel x={-50} r={40} />
      <Wheel x={60} r={40} />
      <Wheel x={150} r={30} />
    </g>
  );
};

/** Tàu hơi nước vỏ sắt, mũi hướng phải; gốc tại mặt nước */
export const SteamShip: React.FC = () => (
  <g>
    <rect x={-12} y={-190} width={8} height={120} fill="#5b3a1e" stroke={INK} strokeWidth={2} />
    <path d="M-60,-120 L-60,-60 L80,-60 L80,-120 Z" fill="#e9e2d0" stroke={INK} strokeWidth={SW} />
    {[0, 1, 2, 3].map((i) => (
      <circle key={i} cx={-36 + i * 32} cy={-90} r={8} fill="#3c6ea0" stroke={INK} strokeWidth={2.5} />
    ))}
    <path d="M-110,-150 L-100,-60 L-60,-60 L-50,-150 Z" fill="#c0392b" stroke={INK} strokeWidth={SW} />
    <rect x={-112} y={-160} width={64} height={14} fill="#1f1f24" stroke={INK} strokeWidth={3} />
    <path d="M10,-160 L18,-60 L54,-60 L62,-160 Z" fill="#c0392b" stroke={INK} strokeWidth={SW} />
    <rect x={8} y={-170} width={56} height={14} fill="#1f1f24" stroke={INK} strokeWidth={3} />
    <path d="M-170,-60 L170,-60 L200,-46 Q180,10 150,16 L-150,16 Q-176,0 -170,-60 Z" fill="#33363d" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
    <path d="M-160,-4 L176,-4" stroke="#c0392b" strokeWidth={10} />
    {[-130, -90, -50, -10, 30, 70, 110].map((x) => (
      <circle key={x} cx={x} cy={-34} r={4} fill="#a9b0b8" />
    ))}
  </g>
);

/** Đại bác */
export const Cannon: React.FC = () => (
  <g>
    <path d="M-70,-90 L80,-120 Q96,-122 98,-106 L100,-90 Q98,-76 82,-76 L-64,-50 Q-86,-48 -88,-70 Q-88,-88 -70,-90 Z" fill="#3a3d44" stroke={INK} strokeWidth={SW} />
    <rect x={92} y={-118} width={16} height={46} rx={6} fill="#2a2c31" stroke={INK} strokeWidth={3} />
    <path d="M-70,-50 L40,-50 L30,-10 L-60,-10 Z" fill="#7a4a26" stroke={INK} strokeWidth={SW} />
    {[-40, 20].map((x) => (
      <g key={x}>
        <circle cx={x} cy={-12} r={30} fill="#8a5a33" stroke={INK} strokeWidth={SW} />
        <circle cx={x} cy={-12} r={8} fill={INK} />
      </g>
    ))}
  </g>
);

/** Bánh răng; angle độ */
export const Gear: React.FC<{ r?: number; angle: number; color?: string; teeth?: number }> = ({ r = 80, angle, color = "#b8874a", teeth = 10 }) => {
  const pts: string[] = [];
  for (let i = 0; i < teeth * 2; i++) {
    const a0 = (i / (teeth * 2)) * Math.PI * 2;
    const a1 = ((i + 1) / (teeth * 2)) * Math.PI * 2;
    const rr = i % 2 ? r * 0.82 : r;
    pts.push(`${rr * Math.cos(a0)},${rr * Math.sin(a0)}`, `${rr * Math.cos(a1)},${rr * Math.sin(a1)}`);
  }
  return (
    <g transform={`rotate(${angle})`}>
      <polygon points={pts.join(" ")} fill={color} stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
      <circle r={r * 0.32} fill="#6b4a2a" stroke={INK} strokeWidth={SW} />
    </g>
  );
};

/** Thùng trà / bao gia vị */
export const TeaChest: React.FC = () => (
  <g>
    <rect x={-40} y={-80} width={80} height={80} fill="#a8743f" stroke={INK} strokeWidth={SW} />
    <path d="M-40,-80 L40,0 M40,-80 L-40,0" stroke="#7a4a26" strokeWidth={4} />
    <rect x={-26} y={-54} width={52} height={28} fill="#f3ead8" stroke={INK} strokeWidth={3} />
    <text x={0} y={-33} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={17} fill={C.red}>
      TEA
    </text>
  </g>
);

export const SpiceSack: React.FC = () => (
  <g>
    <path d="M-34,0 Q-50,-50 -24,-70 L24,-70 Q50,-50 34,0 Z" fill="#d9b26e" stroke={INK} strokeWidth={SW} strokeLinejoin="round" />
    <path d="M-24,-70 Q0,-88 24,-70" fill="#c0392b" stroke={INK} strokeWidth={3} />
    <circle cx={-8} cy={-80} r={6} fill="#c0392b" stroke={INK} strokeWidth={2} />
    <circle cx={8} cy={-82} r={6} fill="#e08a2b" stroke={INK} strokeWidth={2} />
  </g>
);

/** Mặt trời có tia, xoay chậm */
export const SunIcon: React.FC<{ r?: number; spin: number }> = ({ r = 50, spin }) => (
  <g>
    <g transform={`rotate(${spin})`}>
      {Array.from({ length: 12 }).map((_, i) => (
        <path key={i} transform={`rotate(${i * 30})`} d={`M${-r * 0.22},${-r * 1.05} L0,${-r * 1.6} L${r * 0.22},${-r * 1.05} Z`} fill="#ffb627" stroke={INK} strokeWidth={3} strokeLinejoin="round" />
      ))}
    </g>
    <circle r={r} fill="#ffd35a" stroke={INK} strokeWidth={SW} />
    <circle cx={-r * 0.3} cy={-r * 0.12} r={r * 0.09} fill={INK} />
    <circle cx={r * 0.3} cy={-r * 0.12} r={r * 0.09} fill={INK} />
    <path d={`M${-r * 0.3},${r * 0.25} Q0,${r * 0.5} ${r * 0.3},${r * 0.25}`} fill="none" stroke={INK} strokeWidth={3.5} strokeLinecap="round" />
  </g>
);

/** Cờ Công ty Đông Ấn (sọc đỏ trắng, góc chữ thập thánh George — mẫu đầu thế kỷ 17) */
export const EicFlag: React.FC<{ wave: number }> = ({ wave }) => (
  <g>
    <rect x={-4} y={-250} width={8} height={250} fill="#6b4a2a" stroke={INK} strokeWidth={3} />
    <clipPath id="eicf">
      <path d={`M4,-246 Q50,${-256 + wave * 8} 96,-246 Q140,${-236 - wave * 8} 170,-246 L170,-140 Q130,${-130 - wave * 8} 90,-140 Q46,${-150 + wave * 8} 4,-140 Z`} />
    </clipPath>
    <g clipPath="url(#eicf)">
      {Array.from({ length: 9 }).map((_, i) => (
        <rect key={i} x={0} y={-260 + i * 14} width={180} height={14} fill={i % 2 ? "#fffaf0" : C.red} />
      ))}
      <rect x={0} y={-260} width={74} height={66} fill="#fffaf0" />
      <path d="M38,-260 L38,-192 M0,-222 L74,-222" stroke={C.red} strokeWidth={12} />
    </g>
    <path d={`M4,-246 Q50,${-256 + wave * 8} 96,-246 Q140,${-236 - wave * 8} 170,-246 L170,-140 Q130,${-130 - wave * 8} 90,-140 Q46,${-150 + wave * 8} 4,-140 Z`} fill="none" stroke={INK} strokeWidth={4} />
  </g>
);

/** Thẻ biểu tượng (icon + nhãn) bật lên */
export const IconCard: React.FC<{ x: number; y: number; at: number; label: string; children: React.ReactNode; tilt?: number }> = ({
  x,
  y,
  at,
  label,
  children,
  tilt = 0,
}) => {
  const t = useTime();
  const p = usePop(at, 10);
  if (t < at) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: x - 150,
        top: y - 170,
        width: 300,
        height: 340,
        transform: `scale(${p}) rotate(${tilt}deg)`,
        filter: STICKER_FILTER,
      }}
    >
      <div style={{ position: "absolute", inset: 0, background: C.cream, border: `6px solid ${INK}`, borderRadius: 26 }} />
      <svg width={300} height={250} viewBox="-150 -210 300 250" style={{ position: "absolute", top: 10, left: 0, overflow: "visible" }}>
        {children}
      </svg>
      <div
        style={{
          position: "absolute",
          bottom: 22,
          left: 0,
          right: 0,
          textAlign: "center",
          fontFamily: SANS,
          fontWeight: 900,
          fontSize: 34,
          color: C.red,
          letterSpacing: 1,
        }}
      >
        {label}
      </div>
    </div>
  );
};
`````

<!-- FILE: src/videos/QuyTac503020.tsx -->
`````tsx
// Mẫu phong cách "Canvas Card" — Quy tắc 50/30/20 (series Tiền trong túi bạn).
// Canvas có 4 vùng: A (800,454) số dư cạn | B (2600,454) ba ô 50/30/20 | C (800,1554) thanh chia 10 triệu | D (2600,1554) câu hỏi cuối.
// Frame 0 = thumbnail: vùng B đầy đủ.
import React from "react";
import { AbsoluteFill, Audio, staticFile } from "remotion";
import timeline from "../../public/quy-tac-50-30-20/timeline.json";
import { SANS, Timeline, kf, useTime } from "../lib/kit";
import { timing, Sfx } from "../lib/scene";
import { THUMB_UNTIL } from "../lib/thumb";
import { ANTON, Backdrop, BigNum, CC, CanvasCard, Chip, Cursor, InfoBlock, Panel, Select, SplitBar, Tile, Txt, Wire, camAt } from "../lib/canvasCard";

const TL = timeline as Timeline;
const { T, cueOr } = timing(TL);

// ---- mốc ----
const tHook = T.start("hook");
const t25 = cueOr("25", "hook", 1.0);
const tHook2 = T.start("hook2");
const tChua = cueOr("chưa chia", "hook2", 1.4);
const tOpen = T.start("open");
const tRule = T.start("rule");
const dRule = T.end("rule") - tRule;
const tP1 = T.start("p1");
const tP1b = T.start("p1b");
const dP1b = T.end("p1b") - tP1b;
const tP2 = T.start("p2");
const tP2b = T.start("p2b");
const dP2b = T.end("p2b") - tP2b;
const tTurn = T.start("turn");
const tBa = Math.max(cueOr("thứ ba", "turn", 0.5), tTurn + 0.75);
const tP3 = T.start("p3");
const tNo = cueOr("trả nợ", "p3", 1.0);
const tEx = T.start("ex");
const t5 = cueOr("5 triệu", "ex", 1.2);
const t3 = cueOr("3 triệu", "ex", 1.8);
const t2 = cueOr("2 triệu", "ex", 2.4);
const tTip = T.start("tip");
const tDrag = cueOr("ngay", "tip", 0.9);
const tTip2 = T.start("tip2");
const tNguoc = cueOr("ngược", "tip2", 1.2);
const tFlex = T.start("flex");
const tSwap = cueOr("70/20/10", "flex", 1.2);
const tAsk = T.start("ask");
const tCmt = cueOr("Bình luận", "ask", 1.8);

// ---- camera ----
const A = { x: 800, y: 454, s: 1 };
const B = { x: 2600, y: 454, s: 0.94 };
const C1 = { x: 800, y: 1554, s: 1 };
const D = { x: 2600, y: 1554, s: 1 };
const M = 0.55; // thời gian lia
const CAM: [number, { x: number; y: number; s: number }][] = [
  [0, A],
  [tHook2 - 0.2, A],
  [tHook2 + 0.4, { x: 940, y: 454, s: 1.06 }],
  [tOpen, { x: 940, y: 454, s: 1.06 }],
  [tOpen + M, B],
  [tP1, B],
  [tP1 + M, { x: 2050, y: 560, s: 1.55 }],
  [tP2, { x: 2050, y: 560, s: 1.55 }],
  [tP2 + M, { x: 2600, y: 560, s: 1.55 }],
  [tTurn, { x: 2600, y: 560, s: 1.55 }],
  [tTurn + M, B],
  [tBa, B],
  [tBa + M, { x: 3080, y: 520, s: 1.4 }],
  [tEx, { x: 3080, y: 520, s: 1.4 }],
  [tEx + M, C1],
  [tFlex, C1],
  [tFlex + M, B],
  [tAsk, B],
  [tAsk + M, D],
];

const TILES = [
  { x: 2050, label: "50%", alt: "70%", color: CC.blue, sub: "Bắt buộc", subAt: tP1 },
  { x: 2600, label: "30%", alt: "20%", color: CC.purple, sub: "Mong muốn", subAt: tP2 },
  { x: 3150, label: "20%", alt: "10%", color: CC.teal, sub: "Tương lai", subAt: tP3 },
];
const TY = 380;

const fmtVnd = (v: number) => Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".") + "đ";

/** nội dung thẻ số dư: đếm lùi từ 10 triệu về 0 */
const Balance: React.FC = () => {
  const t = useTime();
  const v = kf(t, [t25 - 0.3, t25 + 0.9], [10_000_000, 0]);
  const red = v < 1;
  return (
    <div style={{ position: "absolute", top: 230, left: 0, right: 0, textAlign: "center" }}>
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: "#bbb" }}>Số dư hiện tại</div>
      <div style={{ fontFamily: ANTON, fontSize: 84, color: red ? CC.red : "#fff", marginTop: 10, transform: `scale(${red ? 1 + 0.15 * kf(t, [t25 + 0.9, t25 + 1.05, t25 + 1.3], [0, 1, 0]) : 1})` }}>{fmtVnd(v)}</div>
      <div style={{ margin: "60px auto 0", width: 300, height: 22, borderRadius: 11, background: "#333", overflow: "hidden" }}>
        <div style={{ width: `${(v / 10_000_000) * 100}%`, height: "100%", background: red ? CC.red : CC.orange }} />
      </div>
      <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 30, color: red ? CC.red : "#888", marginTop: 40 }}>{red ? "Ngày 25 — hết sạch" : "Ngày 1 — vừa nhận lương"}</div>
    </div>
  );
};

export const QuyTac503020: React.FC = () => {
  const t = useTime();
  const thumb = t < THUMB_UNTIL;
  const at = (x: number) => (thumb ? -1 : x);
  const cam = thumb ? { x: 2600, y: 470, s: 0.92 } : camAt(t, CAM);

  return (
    <AbsoluteFill>
      <Audio src={staticFile("quy-tac-50-30-20/voice.wav")} />
      <Backdrop />

      <CanvasCard cam={cam}>
        {/* ===== A: hook ===== */}
        <Chip x={330} y={300} at={tHook + 0.1} text="Ngày 1" size={44} />
        <Chip x={330} y={620} at={t25} text="Ngày 25" size={44} dark color={CC.red} />
        <Wire from={[440, 300]} to={[575, 380]} at={tHook + 0.3} />
        <Wire from={[465, 620]} to={[575, 540]} at={t25 + 0.1} />
        <Panel x={800} y={454} w={440} h={760} at={tHook} title="Lương [10 triệu]" sel={!thumb && t < tHook2}>
          <Balance />
        </Panel>
        <Txt x={1250} y={320} w={480} size={52} at={tHook2} text="Không phải vì [số tiền]" />
        <Txt x={1250} y={560} w={480} size={52} at={tChua} text="mà vì bạn [chưa chia]" hl={CC.orange} />

        {/* ===== B: ba ô ===== */}
        {!thumb && t < tFlex ? <Txt x={2600} y={140} w={1200} size={62} at={tOpen + 0.2} text="Chỉ cần nhớ [3 con số]" /> : null}
        {thumb ? <Txt x={2600} y={140} w={1200} size={62} at={-1} text="Chỉ cần nhớ [3 con số]" /> : null}
        {t >= tFlex ? <Txt x={2600} y={140} w={1300} size={62} at={tFlex + 0.3} text="Tiền nhà đắt? Đổi sang [70/20/10]" hl={CC.orange} /> : null}
        {TILES.map((d, i) => {
          const a = at(tRule + dRule * (i * 0.3));
          return (
            <React.Fragment key={i}>
              <Tile x={d.x} y={TY} at={a} until={tSwap} label={d.label} color={d.color} size={170} sel={!thumb && i === 2 && t >= tBa && t < tEx} />
              {t >= tSwap ? <Tile x={d.x} y={TY} at={tSwap + i * 0.12} label={d.alt} color={d.color} size={170} /> : null}
              <Txt x={d.x} y={TY + 135} w={360} size={40} at={at(d.subAt)} text={d.sub} color={CC.gray} weight={700} />
            </React.Fragment>
          );
        })}
        <Select x={3150} y={TY + 30} w={330} h={330} at={tBa} until={tEx} label="Quan trọng nhất" />
        {/* chip phần 1 */}
        {[
          ["Tiền nhà", 1915, 670],
          ["Điện nước", 2185, 670],
          ["Ăn uống", 1915, 800],
          ["Đi lại", 2185, 800],
        ].map(([s, x, y], i) => (
          <React.Fragment key={s as string}>
            <Wire from={[2050, 560]} to={[x as number, (y as number) - 40]} at={at(tP1b + dP1b * i * 0.22 - 0.1)} vertical dur={0.3} />
            <Chip x={x as number} y={y as number} at={at(tP1b + dP1b * i * 0.22)} text={s as string} size={38} />
          </React.Fragment>
        ))}
        {/* chip phần 2 */}
        {[
          ["Cà phê", 2465, 670],
          ["Mua sắm", 2735, 670],
          ["Du lịch", 2600, 800],
        ].map(([s, x, y], i) => (
          <React.Fragment key={s as string}>
            <Wire from={[2600, 560]} to={[x as number, (y as number) - 40]} at={at(tP2b + dP2b * i * 0.3 - 0.1)} vertical dur={0.3} />
            <Chip x={x as number} y={y as number} at={at(tP2b + dP2b * i * 0.3)} text={s as string} size={38} />
          </React.Fragment>
        ))}
        {/* chip phần 3 */}
        {[
          ["Tiết kiệm", 3015, 690, tP3 + 0.4],
          ["Trả nợ", 3285, 690, tNo],
        ].map(([s, x, y, a]) => (
          <React.Fragment key={s as string}>
            <Wire from={[3150, 560]} to={[x as number, (y as number) - 40]} at={at((a as number) - 0.1)} vertical dur={0.3} />
            <Chip x={x as number} y={y as number} at={at(a as number)} text={s as string} size={40} dark color={CC.teal} />
          </React.Fragment>
        ))}

        {/* ===== C: thanh 10 triệu ===== */}
        <Txt x={800} y={1290} w={1300} size={66} at={tEx + 0.2} until={tTip2} text="Lương [10 triệu]" />
        <Txt x={800} y={1280} w={1400} size={56} at={tTip2} text="[Tiết kiệm trước], tiêu sau" hl={CC.teal} />
        <Txt x={800} y={1365} w={1400} size={40} at={tNguoc} text="{Tiêu trước, tiết kiệm sau}" />
        <SplitBar
          x={800}
          y={1500}
          w={1300}
          h={150}
          at={tEx + 0.3}
          parts={[
            { v: 50, color: CC.blue, label: "5 TRIỆU", at: t5 },
            { v: 30, color: CC.purple, label: "3 TRIỆU", at: t3 },
            { v: 20, color: CC.teal, label: "2 TRIỆU", at: t2 },
          ]}
          lift={{ i: 2, dx: 0, dy: 265, a: tDrag, b: tDrag + 0.6 }}
        />
        <Select x={1320} y={1765} w={300} h={190} at={tTip} label="Tài khoản tiết kiệm" />
        <Txt x={620} y={1765} w={640} size={46} at={tTip + 0.2} text="Ngay ngày [nhận lương]" hl={CC.orange} />
        <Cursor
          keys={[
            [tTip + 0.1, 1560, 1300],
            [tTip + 0.5, 1330, 1500],
            [tDrag, 1330, 1500],
            [tDrag + 0.6, 1330, 1765],
          ]}
          clicks={[tTip + 0.55]}
          until={tTip2 + 0.3}
        />

        {/* ===== D: câu hỏi cuối ===== */}
        <Txt x={2600} y={1280} w={1400} size={58} at={tAsk + 0.3} text="Lương bạn đang chia theo [tỉ lệ nào]?" />
        {[
          ["50/30/20", 2300, 1470],
          ["70/20/10", 2900, 1470],
          ["Tiêu hết", 2300, 1620],
          ["Chưa chia", 2900, 1620],
        ].map(([s, x, y], i) => (
          <Chip key={s as string} x={x as number} y={y as number} at={tAsk + 0.7 + i * 0.12} text={s as string} size={50} />
        ))}
        <Cursor keys={[[tAsk + 1.1, 2650, 1800], [tAsk + 1.7, 2320, 1490]]} clicks={[tAsk + 1.8]} name="Bạn" color={CC.blue} />
        <Chip x={2600} y={1810} at={tCmt} text="BÌNH LUẬN CON SỐ CỦA BẠN" size={46} dark color={CC.orange} />
      </CanvasCard>

      <InfoBlock
        tag="MỖI NGÀY 1 NGUYÊN TẮC"
        source="NGUỒN: ALL YOUR WORTH (2005)"
        line1="Chia lương kiểu 50/30/20"
        line2="Không còn cạn tiền"
        size={88}
        cues={TL.cues}
        hideCaption={thumb}
        idleText={thumb ? "Lương 10 triệu vẫn hết sạch? Chỉ cần nhớ 3 con số" : ""}
      />

      {t >= tAsk ? (
        <div style={{ position: "absolute", top: 1820, left: 96, right: 70, fontFamily: SANS, fontWeight: 600, fontSize: 20, color: CC.soft, opacity: kf(t, [tAsk, tAsk + 0.4], [0, 1]) }}>
          Nguồn: All Your Worth (E. Warren & A. Warren Tyagi, 2005) · Bankrate · Kiplinger. Áp dụng trên thu nhập sau thuế.
        </div>
      ) : null}

      {/* ===== âm thanh ===== */}
      <Sfx at={tHook} src="pop" volume={0.4} />
      <Sfx at={t25 + 0.9} src="boom" volume={0.35} />
      <Sfx at={tOpen} src="whoosh" volume={0.35} />
      {TILES.map((_, i) => (
        <Sfx key={i} at={tRule + dRule * i * 0.3} src="pop" volume={0.45} />
      ))}
      <Sfx at={tP1} src="whoosh" volume={0.25} />
      <Sfx at={tP2} src="whoosh" volume={0.25} />
      <Sfx at={tBa} src="ting" volume={0.45} />
      <Sfx at={tEx} src="whoosh" volume={0.3} />
      <Sfx at={t2} src="ting" volume={0.35} />
      <Sfx at={tDrag + 0.6} src="pop" volume={0.45} />
      <Sfx at={tFlex} src="whoosh" volume={0.3} />
      <Sfx at={tSwap} src="ting" volume={0.4} />
      <Sfx at={tAsk} src="whoosh" volume={0.3} />
      <Sfx at={tCmt} src="pop" volume={0.4} />
    </AbsoluteFill>
  );
};
`````

<!-- FILE: src/videos/TocBet.tsx -->
`````tsx
// Hiểu Đúng Về Tóc — tập 01: Vì sao tóc bết chỉ sau 1 ngày (Canvas Card V1, theme xanh dương).
// Canvas: A (800,454) sáng sạch vs tối bết | B (2800,454) lát cắt nang tóc + tuyến bã | W (800,1554) 3 lý do
//         C (2600,1554) lầm tưởng nhịn gội | D (800,2654) 4 cách | F (800,3754) A/B. Tập 01 không gắn giỏ hàng.
// Frame 0 = thumbnail: cảnh A.
import React from "react";
import { AbsoluteFill, Audio, staticFile } from "remotion";
import timeline from "../../public/toc-bet-sau-1-ngay/timeline.json";
import { SANS, Timeline, kf, useTime } from "../lib/kit";
import { timing, Sfx } from "../lib/scene";
import { THUMB_UNTIL } from "../lib/thumb";
import { ANTON, BLUE_THEME, Backdrop, CC, CanvasCard, Chip, InfoBlock, ThemeProvider, Tile, Txt, camAt } from "../lib/canvasCard";
import { Follicle, HC, HairHead } from "../lib/hair";

// thẻ canvas to hơn V1 một chút; phụ đề nằm trên tiêu đề
const BOX = { x: 30, y: 330, w: 1020, h: 650 };

const TL = timeline as Timeline;
const { T, cueOr } = timing(TL);
const S = (b: string, off = 0) => T.start(b, off);
const E = (b: string) => T.end(b);
const A = BLUE_THEME.accent;
const AMBER = "#f5a524";

const tHook = S("hook");
const tHook2 = S("hook2");
const tMech = S("mech");
const tMech2 = S("mech2");
const tMech3 = S("mech3");
const tWhy = S("why");
const tWhy2 = S("why2");
const tWhy3 = S("why3");
const tTurn = S("turn");
const tMyth = S("myth");
const tMyth2 = S("myth2");
const tMyth3 = S("myth3");
const tHowq = S("howq");
const HW = ["h1", "h2", "h3", "h4"].map((b) => S(b));
const tAsk = S("ask");
const tAsk2 = S("ask2");
const tAsk3 = S("ask3");

type Cam = { x: number; y: number; s: number };
const CA: Cam = { x: 800, y: 454, s: 1 };
const ZOOM: Cam = { x: 1150, y: 470, s: 3.2 };
const CB: Cam = { x: 2800, y: 480, s: 1 };
const CB2: Cam = { x: 2880, y: 470, s: 1.45 };
const CW: Cam = { x: 800, y: 1554, s: 1 };
const CC2: Cam = { x: 2600, y: 1554, s: 1 };
const CD: Cam = { x: 800, y: 2654, s: 1 };
const CF: Cam = { x: 800, y: 3754, s: 1 };
const M = 0.55;
const CAM: [number, Cam][] = [
  [0, CA],
  [tHook2, CA],
  [tHook2 + 0.9, ZOOM],
  [tMech, ZOOM],
  [tMech + M, CB],
  [tMech2 + 0.3, CB],
  [tMech2 + 0.9, CB2],
  [tMech3, CB2],
  [tMech3 + 0.6, CB],
  [tWhy, CB],
  [tWhy + M, CW],
  [tTurn, CW],
  [tTurn + M, CC2],
  [tHowq, CC2],
  [tHowq + M, CD],
  [tAsk, CD],
  [tAsk + M, CF],
];

/** 2 sợi tóc: xoăn (dầu đi chậm) vs thẳng mỏng (dầu trượt nhanh) */
const Strands: React.FC<{ x: number; y: number; at: number }> = ({ x, y, at }) => {
  const t = useTime();
  if (t < at) return null;
  const o = kf(t, [at, at + 0.3], [0, 1]);
  const fast = ((t - at) * 0.55) % 1;
  const slow = ((t - at) * 0.18) % 1;
  const wavy = "M-120,0 q30,25 0,50 q-30,25 0,50 q30,25 0,50 q-30,25 0,50 q30,25 0,50";
  return (
    <svg style={{ position: "absolute", left: x, top: y, overflow: "visible", opacity: o }} width={1} height={1}>
      <path d={wavy} stroke={HC.shaft} strokeWidth={10} fill="none" strokeLinecap="round" />
      <circle cx={-120 + 22 * Math.sin(slow * Math.PI * 10)} cy={slow * 250} r={13} fill={HC.oil} stroke="#fff" strokeWidth={3} />
      <path d="M120,0 L120,250" stroke={HC.shaft} strokeWidth={6} strokeLinecap="round" />
      <circle cx={120} cy={fast * 250} r={13} fill={HC.oil} stroke="#fff" strokeWidth={3} />
      <text x={-120} y={300} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={30} fill={CC.gray}>Xoăn, dày</text>
      <text x={120} y={300} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={30} fill={A}>Thẳng, mỏng</text>
    </svg>
  );
};

/** cột dầu tích lại theo ngày */
const OilBar: React.FC<{ x: number; y: number; at: number; level: number; label: string }> = ({ x, y, at, level, label }) => {
  const t = useTime();
  if (t < at) return null;
  const k = kf(t, [at, at + 0.6], [0, 1]);
  const H = 300;
  return (
    <div style={{ position: "absolute", left: x - 60, top: y - H, width: 120, height: H }}>
      <div style={{ position: "absolute", left: 0, top: 0, width: 120, height: H, borderRadius: 18, background: "rgba(0,0,0,0.06)" }} />
      <div style={{ position: "absolute", left: 0, bottom: 0, width: 120, height: H * level * k, borderRadius: 18, background: `linear-gradient(180deg, ${HC.oil}, ${HC.glandEdge})`, boxShadow: `0 10px 22px ${HC.oil}55` }} />
      <div style={{ position: "absolute", left: -40, width: 200, top: H + 16, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 32, color: CC.gray }}>{label}</div>
    </div>
  );
};

export const TocBet: React.FC = () => {
  const t = useTime();
  const thumb = t < THUMB_UNTIL;
  const at = (x: number) => (thumb ? -1 : x);
  const cam = thumb ? CA : camAt(t, CAM);
  const tDirty = cueOr("bết", "hook", 1.0);
  const greaseR = thumb ? 1 : kf(t, [tHook + 0.35, tDirty], [0, 1]);

  return (
    <ThemeProvider value={BLUE_THEME}>
      <AbsoluteFill>
        <Audio src={staticFile("toc-bet-sau-1-ngay/voice.wav")} />
        <Backdrop />

        <CanvasCard cam={cam} box={BOX}>
          {/* ===== A: hook ===== */}
          <Txt x={800} y={92} w={1400} size={58} at={at(tHook)} text="Gội sáng, [tối đã bết]" hl={A} step={0.03} />
          <HairHead x={450} y={500} sc={0.72} at={at(tHook)} grease={0} accent={A} />
          <Chip x={450} y={840} at={at(tHook + 0.05)} text="7:00 SÁNG" size={40} />
          <HairHead x={1150} y={500} sc={0.72} at={at(tHook)} grease={greaseR} accent={A} />
          <Chip x={1150} y={840} at={at(tHook + 0.35)} text="19:00 TỐI" size={40} dark color={HC.red} />
          <Chip x={800} y={500} at={at(tHook + 0.2)} text="12 GIỜ" size={34} dark color={CC.ink} />

          {/* ===== B: lát cắt nang tóc ===== */}
          <Follicle
            x={2800}
            y={500}
            w={1180}
            at={tMech}
            lblF={cueOr("nang tóc", "mech", 0.9)}
            glandAt={cueOr("tuyến", "mech2", 0.6)}
            lblG={cueOr("tuyến", "mech2", 0.6)}
            oilAt={cueOr("tiết dầu", "mech2", 1.4)}
            lblO={tMech3 + 0.4}
            accent={A}
          />
          <Chip x={2800} y={-10} at={tMech3 + 0.9} text="Giữ ẩm + bảo vệ tóc" size={36} dark color={HC.green} />

          {/* ===== W: 3 lý do ===== */}
          <Txt x={800} y={1210} w={1400} size={56} at={tWhy} text="Vì sao [nhiều dầu]?" hl={A} />
          <Tile x={330} y={1400} at={tWhy + 0.3} label="1" color={A} size={130} sel={t >= tWhy && t < tWhy2} />
          <Txt x={330} y={1560} w={460} size={40} at={tWhy + 0.6} text="[Nội tiết tố]" hl={A} />
          <Chip x={330} y={1680} at={tWhy + 1.1} text="quyết định phần lớn" size={30} />
          <Tile x={800} y={1400} at={tWhy2} label="2" color={AMBER} size={130} sel={t >= tWhy2 && t < tWhy3} />
          <Txt x={800} y={1560} w={460} size={40} at={tWhy2 + 0.3} text="[Nóng, mồ hôi]" hl={AMBER} />
          <Chip x={800} y={1680} at={tWhy2 + 0.8} text="dầu càng nhiều" size={30} />
          <Tile x={1270} y={1400} at={tWhy3} label="3" color={HC.green} size={130} sel={t >= tWhy3 && t < tTurn} />
          <Txt x={1270} y={1560} w={460} size={40} at={tWhy3 + 0.3} text="[Tóc mỏng, thẳng]" hl={HC.green} />
          <Strands x={1270} y={1630} at={tWhy3 + 0.6} />

          {/* ===== C: lầm tưởng ===== */}
          <Txt x={2600} y={1170} w={1400} size={54} at={tTurn + 0.2} text="Một mẹo [phổ biến]" hl={A} />
          <Txt x={2600} y={1300} w={1400} size={62} at={tMyth + 0.2} text="{Nhịn gội cho da đầu quen}" weight={800} />
          <Chip x={2600} y={1440} at={cueOr("nội tiết", "myth2", 1.0)} text="Tuyến bã nghe NỘI TIẾT TỐ" size={40} dark color={HC.green} />
          <Chip x={2600} y={1540} at={cueOr("lịch gội", "myth2", 2.4)} text="không nghe lịch gội của bạn" size={36} />
          <OilBar x={2080} y={1960} at={tMyth3} level={0.3} label="Ngày 1" />
          <OilBar x={2300} y={1960} at={tMyth3 + 0.3} level={0.6} label="Ngày 2" />
          <OilBar x={2520} y={1960} at={tMyth3 + 0.6} level={0.95} label="Ngày 3" />
          <Chip x={2950} y={1760} at={cueOr("gàu", "myth3", 1.2)} text="Gàu" size={48} dark color={HC.red} />
          <Chip x={3170} y={1880} at={cueOr("ngứa", "myth3", 1.6)} text="Ngứa" size={48} dark color={HC.red} />

          {/* ===== D: 3 cách ===== */}
          <Txt x={800} y={2290} w={1400} size={56} at={tHowq + 0.2} text="Sạch lâu [hơn]" hl={A} />
          <HairHead x={380} y={2720} sc={0.62} at={tHowq + 0.3} grease={0} accent={A} scalpAt={HW[1] + 0.3} endsAt={HW[2] + 0.3} />
          {[
            { text: "Bết là gội, [kể cả mỗi ngày]", c: A },
            { text: "Dầu gội: xoa [da đầu]", c: A },
            { text: "Dầu xả: [giữa thân → ngọn]", c: HC.green },
            { text: "Bớt vuốt tóc, [thay vỏ gối]", c: AMBER },
          ].map((s, i) => {
            const y = 2430 + i * 165;
            return (
              <React.Fragment key={i}>
                <Tile x={760} y={y} at={HW[i]} label={String(i + 1)} color={s.c} size={100} />
                <Txt x={850} y={y} w={700} size={42} align="left" at={HW[i] + 0.3} text={s.text} hl={s.c} />
              </React.Fragment>
            );
          })}

          {/* ===== F: A/B ===== */}
          <Txt x={800} y={3400} w={1400} size={58} at={tAsk + 0.1} text="Bạn thuộc [kiểu nào]?" hl={A} />
          <Tile x={450} y={3640} at={tAsk2} label="A" color={HC.red} size={190} sel={t >= tAsk2 && t < tAsk3} />
          <Txt x={450} y={3830} w={600} size={40} at={tAsk2 + 0.3} text="Chưa tới [1 ngày] đã bết" hl={HC.red} />
          <Tile x={1150} y={3640} at={tAsk3} label="B" color={HC.green} size={190} sel={t >= tAsk3} />
          <Txt x={1150} y={3830} w={600} size={40} at={tAsk3 + 0.3} text="[2–3 ngày] mới bết" hl={HC.green} />
          <Chip x={800} y={3640} at={tAsk3 + 0.2} text="VS" size={50} />
          <Chip x={800} y={3990} at={E("ask3") + 0.1} text="BÌNH LUẬN A HOẶC B" size={44} dark color={A} />
        </CanvasCard>

        <InfoBlock
          tag="HIỂU ĐÚNG VỀ TÓC"
          source="NGUỒN: AAD · COLUMBIA HEALTH"
          line1="Tóc bết sau 1 ngày"
          line2="Thủ phạm dưới da đầu"
          size={82}
          cues={TL.cues}
          hideCaption={thumb}
          idleText={thumb ? "Gội sáng, tối đã bết?" : ""}
          capTop
          top={1040}
          capSize={48}
        />

        {t >= tAsk ? (
          <div style={{ position: "absolute", top: 1820, left: 96, right: 70, fontFamily: SANS, fontWeight: 600, fontSize: 20, color: CC.soft, opacity: kf(t, [tAsk, tAsk + 0.4], [0, 1]) }}>
            Nguồn: American Academy of Dermatology; Columbia Health; Cleveland Clinic. Thông tin tham khảo, không thay lời khuyên bác sĩ da liễu.
          </div>
        ) : null}

        <Sfx at={tHook + 0.05} src="pop" volume={0.3} />
        <Sfx at={tDirty} src="boom" volume={0.35} />
        <Sfx at={tHook2 + 0.2} src="whoosh" volume={0.3} />
        <Sfx at={tMech} src="whoosh" volume={0.3} />
        <Sfx at={cueOr("nang tóc", "mech", 0.9)} src="ting" volume={0.3} />
        <Sfx at={cueOr("tuyến", "mech2", 0.6)} src="ting" volume={0.3} />
        <Sfx at={tMech3 + 0.4} src="pop" volume={0.3} />
        <Sfx at={tWhy} src="whoosh" volume={0.3} />
        <Sfx at={tWhy + 0.3} src="pop" volume={0.3} />
        <Sfx at={tWhy2} src="pop" volume={0.3} />
        <Sfx at={tWhy3} src="pop" volume={0.3} />
        <Sfx at={tTurn} src="whoosh" volume={0.3} />
        <Sfx at={tMyth + 0.5} src="twang" volume={0.25} />
        <Sfx at={cueOr("nội tiết", "myth2", 1.0)} src="ting" volume={0.35} />
        <Sfx at={tHowq} src="whoosh" volume={0.3} />
        {HW.map((th, i) => (
          <Sfx key={"h" + i} at={th} src="pop" volume={0.3} />
        ))}
        <Sfx at={tAsk} src="whoosh" volume={0.3} />
        <Sfx at={E("ask3") + 0.1} src="pop" volume={0.4} />
      </AbsoluteFill>
    </ThemeProvider>
  );
};
`````

<!-- FILE: src/videos/BanSanPhamRieng.tsx -->
`````tsx
// Xây kênh từ số 0 — tập 26: "Bán sản phẩm riêng" (#90). ~34s, frame 0 = hook đầy đủ.
import React from "react";
import { AbsoluteFill, Audio, staticFile } from "remotion";
import timeline from "../../public/ban-san-pham-rieng/timeline.json";
import { C, Captions, SANS, Timeline, useTime } from "../lib/kit";
import { pop, idle, timing, Sfx, Svg, Head, Sources } from "../lib/scene";
import { CircleWipe } from "../lib/stages";
import { AskCard, Grad, Tag } from "../lib/econ2";
import { Sticker } from "../lib/people";
import { Minh } from "../lib/minh";
import { MinhAt, StepCards } from "../lib/xaykenh";
import { CasualStyle } from "../lib/casual";
import { BigLine, Kicker, Mini } from "../lib/xaykenh2";
import { AV, BLUE, Bar, Coin, GREEN, RowCard } from "../lib/xaykenh3";

const TL = timeline as Timeline;
const { T, cueOr } = timing(TL);
const INK = C.ink;

/** cuốn sách điện tử, tâm (0,0) */
const Book: React.FC<{ title: string }> = ({ title }) => (
  <g>
    <rect x={-150} y={-200} width={300} height={400} rx={18} fill={C.red} stroke={INK} strokeWidth={8} />
    <rect x={-150} y={-200} width={40} height={400} rx={10} fill="#8a2a1a" stroke={INK} strokeWidth={6} />
    <text x={20} y={-40} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={70} fill="#fff" stroke={INK} strokeWidth={7} paintOrder="stroke">{title}</text>
    <text x={20} y={30} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={40} fill="#ffe7a8">CÔNG THỨC</text>
    <text x={20} y={80} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={32} fill="#ffe7a8">của Minh</text>
  </g>
);

const Bubble: React.FC<{ text: string; color: string; w?: number }> = ({ text, color, w = 460 }) => (
  <g>
    <rect x={-w / 2} y={-50} width={w} height={100} rx={26} fill="#fff" stroke={INK} strokeWidth={5} />
    <circle cx={-w / 2 + 50} cy={0} r={30} fill={color} stroke={INK} strokeWidth={4} />
    <text x={-w / 2 + 96} y={14} fontFamily={SANS} fontWeight={800} fontSize={38} fill={INK}>{text}</text>
  </g>
);

export const BanSanPhamRieng: React.FC = () => {
  const t = useTime();
  const tMinh = T.start("minh");
  const tMinh2 = T.start("minh2");
  const tWhy = T.start("why");
  const tWhy2 = T.start("why2");
  const tWhy3 = T.start("why3");
  const tFix = T.start("fix");
  const tFix2 = T.start("fix2");
  const tFix3 = T.start("fix3");
  const tFix4 = T.start("fix4");
  const tTrap = T.start("trap");
  const tTrap2 = T.start("trap2");
  const tRes = T.start("result");
  const tAsk = T.start("ask");
  const tBook = cueOr("cuốn sách", "minh2", 1.4);

  return (
    <AbsoluteFill className="casual" style={{ background: "#7cc8f0" }}>
      <CasualStyle />
      <Audio src={staticFile("ban-san-pham-rieng/voice.wav")} />
      {[0, 1, 2].map((i) => <Sfx key={i} at={0.15 + i * 0.08} src="pop" volume={0.16} />)}
      <Sfx at={T.start("hook2")} src="ting" volume={0.3} />
      {[tMinh, tWhy, tFix, tTrap, tRes].map((a, i) => <Sfx key={i} at={a - 0.15} src="whoosh" volume={0.26} />)}
      {[0, 1, 2].map((i) => <Sfx key={i} at={tMinh + 0.3 + i * 0.25} src="pop" volume={0.22} />)}
      <Sfx at={tBook} src="drum" volume={0.3} />
      <Sfx at={tWhy + 0.3} src="pop" volume={0.26} />
      <Sfx at={tWhy2 + 0.3} src="ting" volume={0.3} />
      <Sfx at={tWhy3 + 0.3} src="pop" volume={0.24} />
      {[tFix2, tFix3, tFix4].map((a, i) => <Sfx key={i} at={a + 0.1} src="ting" volume={0.28} />)}
      <Sfx at={tTrap + 0.4} src="crash" volume={0.2} />
      <Sfx at={tTrap2 + 0.4} src="ting" volume={0.28} />
      {[0, 1, 2, 3, 4, 5].map((i) => <Sfx key={i} at={tRes + 0.3 + i * 0.12} src="pop" volume={0.15} />)}
      <Sfx at={tAsk} src="drum" volume={0.35} />

      {/* ===== hook ===== */}
      {t < tMinh + 0.4 && (
        <>
          <Grad a="#7cc8f0" b="#c4e9f8" />
          <Kicker text="KHÔNG CẦN TRIỆU VIEW" />
          <BigLine text="SẢN PHẨM" y={160} size={190} />
          <BigLine text="CỦA RIÊNG BẠN" y={390} size={100} color="#fff" />
          <Svg>
            <g transform={`translate(470, 860) rotate(${-6 + idle(t, 2, 2)}) scale(0.95)`}><Book title="50 MÓN" /></g>
            {[0, 1, 2].map((i) => (
              <g key={i} transform={`translate(${740 + i * 60}, ${1010 - i * 100 + idle(t, i, 8)}) scale(${pop(t, -1 + i * 0.05)})`}><Coin r={62} /></g>
            ))}
          </Svg>
          <Sticker x={240} y={1440} scale={1.3} rotate={idle(t, 1, 2)}>
            <Minh expr="proud" pose="cheer" frame={Math.round(t * 30)} />
          </Sticker>
        </>
      )}

      {/* ===== người xem xin công thức → sách 50 món ===== */}
      <CircleWipe at={tMinh - 0.15} until={tWhy - 0.05}>
        <Grad a="#ffe7a8" b="#ffc65a" />
        <Svg>
          {t < tBook
            ? ["Xin công thức món này!", "Cho mình công thức với", "Công thức ở đâu ạ?"].map((s, i) => (
                <g key={i} transform={`translate(${540 + (i % 2 ? 40 : -40)}, ${560 + i * 170}) scale(${pop(t, tMinh + 0.3 + i * 0.25)})`}><Bubble text={s} color={AV[i]} w={560} /></g>
              ))
            : <g transform={`translate(540, 820) scale(${1.3 * pop(t, tBook)})`}><Book title="50 MÓN" /></g>}
        </Svg>
        <MinhAt x={880} y={1480} at={tMinh + 0.2} until={tWhy} expr={t < tBook ? "think" : "happy"} pose={t < tBook ? "think" : "point"} scale={0.9} />
      </CircleWipe>

      {/* ===== phần tiền về tay ===== */}
      <CircleWipe at={tWhy - 0.15} until={tFix - 0.05}>
        <Grad a="#7cc8f0" b="#c4e9f8" />
        <Svg>
          {t < tWhy3 ? (
            <>
              <g transform="translate(330, 1100)"><Bar t={t} at={tWhy + 0.3} h={90} color={BLUE} label="BÁN LINK" value="VÀI %" w={240} /></g>
              <g transform="translate(750, 1100)"><Bar t={t} at={tWhy2 + 0.3} h={560} color={GREEN} label="SP RIÊNG" value="PHẦN LỚN" w={240} /></g>
              <text x={540} y={1260} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={38} fill={INK}>phần tiền về tay bạn</text>
            </>
          ) : (
            <>
              <g transform="translate(540, 760)">
                {Array.from({ length: 10 }).map((_, i) => (
                  <g key={i} transform={`translate(${(i % 5 - 2) * 140}, ${Math.floor(i / 5) * 170}) scale(${1.3 * pop(t, tWhy3 + 0.1 + i * 0.04)})`}><Mini color={AV[i % AV.length]} /></g>
                ))}
              </g>
              <g transform={`translate(540, 560) scale(${pop(t, tWhy3 + 0.5)})`}>
                <path d="M0,40 C-60,-10 -70,-60 -35,-75 C-15,-82 0,-65 0,-50 C0,-65 15,-82 35,-75 C70,-60 60,-10 0,40 Z" fill={C.red} stroke={INK} strokeWidth={6} />
              </g>
              <g transform={`translate(540, 1180) rotate(-2) scale(${pop(t, tWhy3 + 0.8)})`}><Tag text="ĐÃ TIN BẠN = DỄ MUA" size={62} bg={GREEN} color="#fff" /></g>
            </>
          )}
        </Svg>
      </CircleWipe>

      {/* ===== 3 bước ===== */}
      <CircleWipe at={tFix - 0.15} until={tTrap - 0.05}>
        <Grad a="#ffe7a8" b="#ffc65a" />
        <Svg>
          {t < tFix2 && <g transform={`translate(540, 760) rotate(-2) scale(${pop(t, tFix + 0.3)})`}><Tag text="BẮT ĐẦU NHỎ" size={84} bg={C.gold} /></g>}
          <StepCards t={t} items={[["CÂU HỎI LẶP LẠI", "người xem hỏi đi hỏi lại"], ["SẢN PHẨM SỐ NHỎ", "sổ tay, khóa học ngắn"], ["BÁN THỬ 100 NGƯỜI", "trước khi làm lớn"]]} ats={[tFix2 + 0.1, tFix3 + 0.1, tFix4 + 0.1]} y0={520} gap={250} h={210} big={56} small={38} />
        </Svg>
      </CircleWipe>

      {/* ===== hỏi trước, làm sau ===== */}
      <CircleWipe at={tTrap - 0.15} until={tRes - 0.05}>
        <Grad a="#ffd36b" b="#ff9f45" />
        <Svg>
          <g transform="translate(540, 620)"><RowCard t={t} at={tTrap + 0.2} title="LÀM XONG MỚI HỎI" sub="có khi không ai mua" ok={false} /></g>
          <g transform="translate(540, 940)"><RowCard t={t} at={tTrap2 + 0.2} title="DANH SÁCH CHỜ TRƯỚC" sub="đủ người đăng ký mới làm" /></g>
        </Svg>
      </CircleWipe>

      {/* ===== tháng nào cũng có đơn ===== */}
      <CircleWipe at={tRes - 0.15} until={TL.duration + 1}>
        <Grad a="#7cc8f0" b="#c4e9f8" />
        <Svg>
          {[0.35, 0.5, 0.4, 0.6, 0.55, 0.7].map((v, i) => (
            <g key={i} transform={`translate(${210 + i * 132}, 1060)`}><Bar t={t} at={tRes + 0.3 + i * 0.12} h={420 * v} color={GREEN} label={`T${i + 1}`} w={100} /></g>
          ))}
          <g transform={`translate(540, 520) scale(${pop(t, tRes + 1.2)})`}><Tag text="CHẬM, NHƯNG ĐỀU" size={64} bg={C.gold} /></g>
        </Svg>
        <MinhAt x={880} y={1500} at={tRes + 0.4} until={TL.duration + 1} expr="smile" pose="stand" scale={0.75} />
      </CircleWipe>

      {t >= tMinh && t < tWhy && <Head text="NGƯỜI XEM CẦN GÌ?" at={tMinh + 0.1} size={78} />}
      {t >= tWhy && t < tFix && <Head text={t < tWhy3 ? "TIỀN VỀ TAY AI?" : "LỢI THẾ CỦA KÊNH"} at={t < tWhy3 ? tWhy + 0.1 : tWhy3} size={78} />}
      {t >= tTrap && t < tRes && <Head text="HỎI TRƯỚC, LÀM SAU" at={tTrap} size={78} />}
      {t >= tRes && t < tAsk && <Head text="THÁNG NÀO CŨNG CÓ ĐƠN" at={tRes + 0.1} size={70} />}

      <AskCard at={tAsk} t={t} q={"KÊNH NHỎ, BẠN\nKIẾM TIỀN KIỂU NÀO?"} a="BÁN LINK" b="SẢN PHẨM RIÊNG" />
      <Captions cues={TL.cues} />
      <Sources text="Series Xây kênh từ số 0 · Minh là nhân vật minh hoạ" at={tAsk + 1.5} />
    </AbsoluteFill>
  );
};
`````

<!-- FILE: src/videos/DejaVuLaGi.tsx -->
`````tsx
// Tâm linh dân gian #21: Déjà vu — hồn vía đi trước trong giấc ngủ, ký ức kiếp trước, canh Mạnh Bà.
import React from "react";
import { AbsoluteFill } from "remotion";
import timeline from "../../public/deja-vu-la-gi/timeline.json";
import { Timeline, kf, useTime } from "../lib/kit";
import { Sfx, Svg, shake, timing } from "../lib/scene";
import { THUMB_UNTIL } from "../lib/thumb";
import { DarkCaptions, Fog, IconBadge, NightSky, Person, TC, TamLinhAudio, Tag, Title, Village, win } from "../lib/tamlinh";

const TL = timeline as Timeline;
const { cueOr } = timing(TL);
const S = Object.fromEntries(TL.beats.map((b) => [b.id, b.start])) as Record<string, number>;

const cHere = cueOr("ở đây", "hook", 0.9);
const cAgain = cueOr("câu này", "hook", 1.6);
const cFirst = cueOr("lần đầu", "hook2", 1.0);
const cSeen = cueOr("đã từng thấy", "what", 2.2);
const cDream = cueOr("trong mơ", "what2", 2.2);
const cSleep = cueOr("khi ta ngủ", "why", 1.0);
const cLeave = cueOr("rời thân", "why", 2.2);
const cArrive = cueOr("mới đến", "why2", 2.2);
const cStranger = cueOr("người lạ", "mid2", 0.8);
const cKnown = cueOr("quen từ lâu", "mid2", 2.4);
const cPast = cueOr("kiếp trước", "mid3", 1.4);
const cSoup = cueOr("Mạnh Bà", "mid3", 3.2);
const cStop = cueOr("một nhịp", "rule", 2.8);
const cNotice = cueOr("người bên cạnh", "rule2", 0.6);
const cSelf = cueOr("từ hồn mình", "rule2", 3.2);

/** bát canh */
const Bowl: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {[0, 1, 2].map((k) => {
      const u = (t * 0.4 + k / 3) % 1;
      return <path key={k} d={`M${-30 + k * 30} -40 q 12 -30 0 -60 q -12 -30 0 -60`} transform={`translate(0,${-u * 40})`} stroke="#d9dde6" strokeWidth={6} fill="none" opacity={(1 - u) * 0.5} />;
    })}
    <path d="M-110 -30 L110 -30 Q100 60 0 70 Q-100 60 -110 -30Z" fill="#3a2a1a" stroke="#c9a46a" strokeWidth={6} />
    <ellipse cx={0} cy={-30} rx={110} ry={22} fill="#6f8f6a" stroke="#c9a46a" strokeWidth={6} />
  </g>
);

export const DejaVuLaGi: React.FC = () => {
  const t = useTime();
  const thumb = t < THUMB_UNTIL;
  const hue = kf(t, [S.hook, S.why, S.mid, S.mid3, S.rule], [230, 250, 220, 280, 230]);
  const red = thumb ? 0.05 : win(t, cPast - 0.3, S.rule, 0.3) * 0.15;
  // cảnh chồng mờ: lệch rồi khớp lại
  const dbl = thumb ? 1 : Math.max(win(t, S.hook, S.what, 0.3), win(t, cArrive - 0.6, S.mid, 0.3));
  const off = thumb ? 38 : t < S.what ? kf(t, [S.hook, cHere, cHere + 0.25, cFirst, cFirst + 0.3], [60, 30, 0, 0, 40]) : kf(t, [cArrive - 0.6, cArrive], [50, 0]);
  // hồn vía đi trước
  const spiritO = thumb ? 0 : win(t, cLeave - 0.3, cArrive + 0.3, 0.3) * 0.8;
  const spiritX = kf(t, [cLeave - 0.3, S.why2], [430, 720]);
  const bodyX = thumb ? 430 : kf(t, [S.why2, cArrive], [430, 720]) - (t > S.mid ? kf(t, [S.mid, S.mid + 0.6], [0, 0]) : 0);
  const px = t > S.mid ? kf(t, [S.mid, S.mid + 0.8], [720, 380]) : bodyX;
  const sleepZ = thumb ? 0 : win(t, cSleep - 0.2, cLeave + 0.4, 0.3);
  const dream = thumb ? 0 : win(t, cDream - 0.4, S.why, 0.3);
  const stranger = thumb ? 0 : win(t, cStranger - 0.3, S.rule, 0.4);
  const thread = thumb ? 0 : win(t, cKnown - 0.3, S.rule, 0.3);
  const past = thumb ? 0 : win(t, cPast - 0.3, S.rule, 0.4);
  const soup = thumb ? 0 : win(t, cSoup - 0.4, S.rule, 0.3);
  const freeze = !thumb && t > cStop && t < S.end;
  const shk = shake(t, cHere, 14) + shake(t, cArrive, 10) + shake(t, cPast, 12);
  const scene = (o: number, dx: number, tint?: string) => (
    <g opacity={o} transform={`translate(${dx},${dx * 0.3})`}>
      <path d="M380 1330 L500 1080 L580 1080 L700 1330Z" fill={tint ?? "#11151e"} />
      {/* cây cột điện và gốc cây làm mốc nhận diện */}
      <rect x={180} y={720} width={14} height={600} fill={tint ?? "#05070a"} />
      <line x1={120} y1={760} x2={260} y2={760} stroke={tint ?? "#05070a"} strokeWidth={10} />
      <path d="M880 1320 Q860 1000 900 880 Q760 860 780 740 Q820 640 920 680 Q1000 620 1060 720 Q1100 820 960 880 Q990 1000 970 1320Z" fill={tint ?? "#05070a"} />
    </g>
  );
  return (
    <AbsoluteFill style={{ background: "#05070d" }}>
      <TamLinhAudio slug="deja-vu-la-gi" />
      <div style={{ position: "absolute", inset: 0, transform: `translate(${shk}px, ${shk * 0.4}px)` }}>
        <NightSky t={t} hue={hue} red={red} moon />
        <Village t={t} opacity={1} />
        <Svg>
          <rect x={0} y={1330} width={1080} height={700} fill="#05070a" />
          {scene(1, 0)}
          {dbl > 0 && scene(0.35 * dbl, off, "#6f8fd0")}
          {/* bóng các kiếp trước */}
          {past > 0 &&
            [0, 1, 2].map((i) => (
              <g key={i} opacity={past * (0.45 - i * 0.12)}>
                <Person x={px - 90 - i * 90} y={1330} s={0.95 - i * 0.08} fill="#6f8fd0" />
                <path d={`M${px - 90 - i * 90 - 110} ${1330 - 590 * (0.95 - i * 0.08)} L${px - 90 - i * 90} ${1330 - 700 * (0.95 - i * 0.08)} L${px - 90 - i * 90 + 110} ${1330 - 590 * (0.95 - i * 0.08)}Z`} fill="#6f8fd0" />
              </g>
            ))}
          {/* người lạ */}
          {stranger > 0 && <g opacity={stranger}><Person x={820} y={1330} s={0.95} rim /></g>}
          {thread > 0 && <path d={`M${px + 60} 1000 Q${(px + 820) / 2} 900 760 1000`} stroke={TC.red} strokeWidth={6} fill="none" strokeDasharray="1000" strokeDashoffset={1000 * (1 - thread)} />}
          {/* hồn vía đi trước */}
          {spiritO > 0 && <g opacity={spiritO}><Person x={spiritX} y={1330} s={1.0} fill="#9fd0ff" /></g>}
          {/* người chính */}
          <g opacity={sleepZ > 0.5 ? 0.6 : 1}><Person x={thumb ? 430 : px} y={1330} s={1.0} rim /></g>
          {dbl > 0 && <g opacity={0.45 * dbl}><Person x={(thumb ? 430 : px) + off} y={1330 + off * 0.3} s={1.0} fill="#6f8fd0" /></g>}
          {sleepZ > 0 && (
            <g opacity={sleepZ} fill={TC.spirit} fontFamily="Anton, Impact">
              {[0, 1, 2].map((i) => {
                const u = (t * 0.8 + i / 3) % 1;
                return <text key={i} x={px + 60 + u * 80} y={700 - u * 160} fontSize={50 + i * 14} opacity={1 - u}>Z</text>;
              })}
            </g>
          )}
          {/* bong bóng giấc mơ */}
          {dream > 0 && (
            <g opacity={dream}>
              <circle cx={px + 90} cy={680} r={14} fill="#cfe0ff" opacity={0.5} />
              <circle cx={px + 140} cy={620} r={22} fill="#cfe0ff" opacity={0.5} />
              <ellipse cx={px + 300} cy={520} rx={200} ry={110} fill="#cfe0ff" opacity={0.25} stroke="#cfe0ff" strokeWidth={4} />
              <g transform={`translate(${px + 300 - 540 * 0.3},${520 - 1200 * 0.3}) scale(0.3)`} opacity={0.8}>{scene(1, 0, "#cfe0ff")}</g>
            </g>
          )}
          {soup > 0 && <g transform="translate(540,1010)" opacity={soup}><Bowl t={t} /></g>}
          {freeze && <rect width={1080} height={1920} fill="#9fd0ff" opacity={0.06 + 0.04 * Math.sin(t * 4)} />}
        </Svg>
        <Fog t={t} />
      </div>

      <Title t={t} force={thumb} at={S.hook} until={S.what} top={thumb ? 150 : 120} lines={[{ s: "CẢNH NÀY" }, { s: "ĐÃ THẤY RỒI?", red: true, size: 150 }]} />
      {thumb && <Tag t={t} at={-1} x={540} y={490} text="HỒN BẠN ĐI TRƯỚC" color={TC.spirit} size={86} />}
      <Tag t={t} at={cAgain} until={S.what} x={540} y={490} text="ĐÃ ĐỨNG ĐÂY RỒI" color={TC.spirit} size={76} />
      <Tag t={t} at={cFirst} until={S.what} x={540} y={590} text="...NHƯNG LÀ LẦN ĐẦU" color={TC.gold} size={66} />
      <Title t={t} at={S.what} until={S.why} lines={[{ s: "NGƯỜI PHÁP GỌI" }, { s: "DÉJÀ VU", red: true, size: 190 }]} />
      <Tag t={t} at={cSeen} until={S.what2} x={540} y={540} text="= ĐÃ TỪNG THẤY" color={TC.cream} size={70} />
      <Tag t={t} at={cDream - 0.6} until={S.why} x={540} y={540} text="NHƯ ĐÃ GẶP TRONG MƠ" color={TC.cream} size={66} />
      <Title t={t} at={S.why} until={S.mid} lines={[{ s: "KHI TA NGỦ" }, { s: "HỒN ĐI TRƯỚC", red: true, size: 150 }]} />
      <Tag t={t} at={cArrive} until={S.mid} x={540} y={540} text="NAY THÂN MỚI ĐẾN" color={TC.spirit} size={72} />
      <Title t={t} at={S.mid} until={S.rule} lines={[{ s: "CÓ NHỮNG CẢNH" }, { s: "KHÔNG PHẢI MƠ", red: true, size: 150 }]} />
      <Tag t={t} at={cKnown} until={S.mid3} x={540} y={540} text="NGƯỜI LẠ MÀ THÂN QUEN" color={TC.cream} size={66} />
      <Tag t={t} at={cPast} until={S.rule} x={540} y={540} text="KÝ ỨC KIẾP TRƯỚC" color={TC.red} size={80} />
      <Tag t={t} at={cSoup} until={S.rule} x={540} y={640} text="CHƯA CẠN BÁT CANH MẠNH BÀ" color={TC.gold} size={56} />
      <Title t={t} at={S.rule} until={S.end} lines={[{ s: "ÔNG BÀ" }, { s: "DẶN RẰNG", red: true, size: 170 }]} />
      <IconBadge t={t} at={cStop} until={S.end} x={290} y={540} label="DỪNG MỘT NHỊP" color={TC.gold}>
        <rect x={-22} y={-28} width={14} height={56} rx={3} />
        <rect x={8} y={-28} width={14} height={56} rx={3} />
      </IconBadge>
      <IconBadge t={t} at={cNotice} until={S.end} x={790} y={540} label="ĐỂ Ý XUNG QUANH" color={TC.gold}>
        <path d="M-40 0 Q0 -36 40 0 Q0 36 -40 0Z" fill="none" strokeWidth={6} />
        <circle r={12} />
      </IconBadge>
      <Tag t={t} at={cSelf} until={S.end} x={540} y={790} text="LỜI NHẮC TỪ HỒN MÌNH" color={TC.spirit} size={62} />
      <Title t={t} at={S.end} until={TL.duration + 1} lines={[{ s: "DÙ TIN" }, { s: "HAY KHÔNG", red: true, size: 170 }]} />
      {!thumb && <DarkCaptions t={t} tl={TL} />}

      <Sfx at={S.hook} src="wind" volume={0.25} dur={150} />
      <Sfx at={cHere} src="boom" volume={0.4} />
      <Sfx at={cAgain} src="whoosh" volume={0.3} />
      <Sfx at={cFirst} src="drum" volume={0.3} />
      <Sfx at={cSeen} src="ting" volume={0.3} />
      <Sfx at={cDream} src="pop" volume={0.25} />
      <Sfx at={cLeave} src="whoosh" volume={0.35} />
      <Sfx at={cArrive} src="boom" volume={0.3} />
      <Sfx at={S.mid} src="drum" volume={0.35} />
      <Sfx at={cKnown} src="ting" volume={0.3} />
      <Sfx at={cPast} src="boom" volume={0.35} />
      <Sfx at={cSoup} src="wind" volume={0.25} dur={90} />
      <Sfx at={cStop} src="pop" volume={0.3} />
      <Sfx at={cNotice} src="pop" volume={0.3} />
    </AbsoluteFill>
  );
};
`````

<!-- FILE: src/videos/ThanhCatTuHan.tsx -->
`````tsx
// Thành Cát Tư Hãn và đế chế liền một dải lớn nhất lịch sử. Mốc thời gian theo public/thanh-cat-tu-han/timeline.json.
import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile } from "remotion";
import timeline from "../../public/thanh-cat-tu-han/timeline.json";
import geoJson from "../../public/geo/eurasia.json";
import {
  BigText,
  C,
  Cam,
  Captions,
  Paper,
  PlaceLabel,
  Ribbon,
  SANS,
  SmallCaps,
  Timeline,
  kf,
  lerpCam,
  makeT,
  toScreen,
  usePop,
  useTime,
} from "../lib/kit";
import { LOOKS, Person, Sticker, Expr } from "../lib/people";
import { CircleWipe } from "../lib/stages";
import { RegionMap, WorldGeo, projector } from "../lib/worldmap";
import { Camel, Horse, Moon, NineTailBanner, Rider, SpeedLines, Steppe, Tree, Wall } from "../lib/mongol";
import { Smoke } from "../lib/industry";

const TL = timeline as Timeline;
const T = makeT(TL);
const G = geoJson as unknown as WorldGeo;
const P = G.places;
const proj = projector(G);

const poly = (pts: number[][]) =>
  pts
    .map(([lo, la], i) => {
      const [x, y] = proj(lo, la);
      return `${i ? "L" : "M"}${x.toFixed(1)},${y.toFixed(1)}`;
    })
    .join("") + "Z";

// ranh giới xấp xỉ (lon, lat)
const R1206 = poly([[88, 52], [100, 53.5], [112, 52.5], [120, 50], [124, 47], [120, 43], [112, 41.5], [104, 41], [95, 43], [88, 47]]);
const R1227 = poly([
  [50, 44], [54, 48], [60, 52], [75, 54], [88, 55], [100, 54], [112, 53], [122, 53], [128, 48], [124, 41], [118, 37.5],
  [110, 36], [104, 35], [98, 37], [92, 37], [80, 36], [72, 32], [66, 29.5], [58, 29.5], [54, 34], [52, 38], [49, 41],
]);
// đỉnh cao (~1279, thời Hốt Tất Liệt và các hãn quốc); chừa Đại Việt, Nhật Bản, Đài Loan, Hải Nam
const RPEAK = poly([
  [25, 46], [30, 52], [38, 57], [50, 60], [60, 58], [75, 56], [90, 55], [105, 55], [120, 54], [132, 52], [140, 48],
  [131, 43], [130.2, 35], [126, 33.8], [122, 30], [120, 26], [117, 23], [112, 21.6], [108.2, 21.7], [106.8, 22.9],
  [105.3, 23.6], [104, 22.9], [103, 22.9], [101.8, 22.6], [101, 21.6], [99, 22], [98, 24], [97, 28], [92, 27],
  [88, 27.5], [80, 30], [74, 33], [70, 30], [66, 25], [57, 25], [52, 27], [48, 29.5], [44, 30], [40, 33], [36, 36],
  [30, 37], [27.5, 40], [28, 44],
]);

const ragged = (cx: number, cy: number, r: number, t: number) => {
  if (r <= 0.5) return "M0,0Z";
  const n = 64;
  let d = "";
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2;
    const rr = r * (1 + 0.07 * Math.sin(a * 7 + t * 4) + 0.05 * Math.sin(a * 13 - t * 3) + 0.03 * Math.sin(a * 23));
    d += `${i ? "L" : "M"}${(cx + rr * Math.cos(a)).toFixed(1)},${(cy + rr * Math.sin(a)).toFixed(1)}`;
  }
  return d + "Z";
};

const SILK = [P.zhongdu, P.xian, proj(94.7, 40.1), proj(76, 39.5), P.samarkand, proj(61.8, 37.6), P.tabriz, P.constantinople] as [number, number][];
const along = (pts: [number, number][], p: number): [number, number, number] => {
  const seg = pts.slice(1).map((q, i) => Math.hypot(q[0] - pts[i][0], q[1] - pts[i][1]));
  let d = Math.max(0, Math.min(1, p)) * seg.reduce((a, b) => a + b, 0);
  for (let i = 0; i < seg.length; i++) {
    if (d <= seg[i] || i === seg.length - 1) {
      const k = seg[i] ? Math.min(1, d / seg[i]) : 0;
      return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k, pts[i + 1][0] - pts[i][0]];
    }
    d -= seg[i];
  }
  return [...pts[pts.length - 1], 1] as [number, number, number];
};

// Mặt Trăng đúng tỉ lệ ở vĩ độ 45°: px/km = K / (111,32 · cos45°)
const MOON_R = ((3474 / 2) * G.proj.K) / (111.32 * Math.cos(Math.PI / 4));
const [moonX, moonY] = proj(80, 46);

const [kx, ky] = P.karakorum;
const FULL: Cam = { x: 545, y: 770, s: 1.0 };
const MONGOLIA: Cam = { x: kx + 20, y: ky, s: 2.6 };
const CONQUER: Cam = { x: 500, y: 800, s: 1.35 };

const idle = (t: number, seed: number, amp = 1.5) => Math.sin(t * 2.2 + seed * 1.7) * amp;

const Sfx: React.FC<{ at: number; src: string; volume?: number; dur?: number }> = ({ at, src, volume = 0.5, dur = 90 }) => (
  <Sequence from={Math.max(0, Math.round(at * 30))} durationInFrames={dur} layout="none">
    <Audio src={staticFile(`sfx/${src}.wav`)} volume={volume} />
  </Sequence>
);

const Stand: React.FC<{ x: number; y?: number; at: number; until: number; look: keyof typeof LOOKS; expr?: Expr; armR?: number; armL?: number; flip?: boolean; scale?: number; seed?: number }> = ({
  x,
  y = 1335,
  at,
  until,
  look,
  expr = "neutral",
  armR,
  armL,
  flip,
  scale = 1.3,
  seed = 0,
}) => {
  const t = useTime();
  const p = usePop(at, 11);
  if (t < at || t > until) return null;
  const out = kf(t, [until - 0.25, until], [1, 0]);
  return (
    <Sticker x={x} y={y} scale={scale * p * out} rotate={idle(t, seed)} flip={flip}>
      <Person look={LOOKS[look]} expr={expr} armR={armR} armL={armL} />
    </Sticker>
  );
};

const pop = (t: number, at: number) => {
  const k = t - at;
  if (k <= 0) return 0;
  return 1 - Math.exp(-k * 9) * Math.cos(k * 14);
};

export const ThanhCatTuHan: React.FC = () => {
  const t = useTime();
  const end = TL.duration;

  // ---------- mốc ----------
  const tHook = T.start("hook");
  const tMoon = T.cue("Mặt Trăng", tHook);
  const tName = T.cue("Thành Cát", tMoon);
  const tChild = T.start("child");
  const tPoison = T.cue("đầu độc", tChild);
  const tAband = T.cue("rơi giữa", tChild);
  const tUnite = T.start("unite");
  const t1206 = T.cue("1206", tUnite);
  const tKhan = T.cue("xưng là", tUnite);
  const tArmy = T.start("army");
  const tHorses = T.cue("3 đến", tArmy);
  const t100 = T.cue("100 km", tArmy);
  const tWalls = T.start("walls");
  const tBreak = T.cue("phá tan", tWalls);
  const tConq = T.start("conquer");
  const tJin = T.cue("nhà Kim", tConq);
  const tKhw = T.cue("Khwarezm", tConq);
  const tBlack = T.cue("Biển Đen", tConq);
  const tPeak = T.start("peak");
  const t24 = T.cue("24 triệu", tPeak);
  const tSilk = T.start("silk");
  const tRoad = T.cue("Tơ lụa", tSilk);
  const tCarbon = T.start("carbon");
  const t700 = T.cue("700", tCarbon);
  const tDeath = T.start("death");
  const tGrave = T.cue("không ai", tDeath);
  const tEnd = T.start("end");

  // ---------- camera bản đồ ----------
  const cam = lerpCam(t, [
    [0, { ...MONGOLIA, s: 2.8 }],
    [tHook + 0.5, MONGOLIA],
    [tHook + 2.6, FULL],
    [tName, FULL],
    [tName + 1.0, { ...MONGOLIA, s: 2.2 }],
    [tConq - 0.05, { ...MONGOLIA, s: 2.2 }],
    [tConq + 1.2, CONQUER],
    [tPeak, CONQUER],
    [tPeak + 1.4, FULL],
    [end, { ...FULL, s: 1.03 }],
  ]);
  const S = (x: number, y: number) => toScreen(cam, x, y);

  // ---------- vùng lan ----------
  const hookR = kf(t, [tHook + 0.3, tHook + 3.0], [0, 950]);
  const conqR = kf(t, [tConq + 0.4, T.end("conquer", -0.2)], [60, 620]);
  const peakR = kf(t, [tPeak + 0.2, t24 + 0.6], [300, 950]);
  const DARK = "#2f2622";
  const GOLD = "#e8b931";
  const regions = [
    // mở đầu: lan ra cực đại
    { poly: RPEAK, reveal: ragged(kx, ky, hookR, t), color: DARK, edge: GOLD, opacity: kf(t, [tChild - 0.3, tChild], [0.9, 0]) },
    // 1206
    { poly: R1206, color: DARK, edge: GOLD, opacity: t > tChild ? 0.9 : 0 },
    // 1227
    { poly: R1227, reveal: ragged(kx, ky, conqR, t), color: DARK, edge: GOLD, opacity: t > tConq ? 0.9 : 0 },
    // đỉnh cao
    { poly: RPEAK, reveal: ragged(kx, ky, peakR, t), color: "#4a3a30", edge: GOLD, opacity: t > tPeak ? 0.85 : 0 },
  ];

  // ---------- Mặt Trăng ----------
  const moonP = pop(t, tMoon - 0.1);
  const moonOn = kf(t, [tName + 0.6, tName + 1.0], [1, 0]);
  const [mlx, mly] = S(moonX - MOON_R, moonY);
  const [mrx] = S(moonX + MOON_R, moonY);

  // ---------- con đường tơ lụa ----------
  const silkP = kf(t, [tSilk + 0.2, tRoad + 1.6], [0, 1]);
  const silkOn = kf(t, [tSilk, tSilk + 0.3, tCarbon - 0.2, tCarbon], [0, 1, 1, 0]);
  const silkPts: string[] = [];
  for (let i = 0; i <= 50; i++) {
    const [x, y] = along(SILK, (silkP * i) / 50);
    const [a, b] = S(x, y);
    silkPts.push(`${a.toFixed(1)},${b.toFixed(1)}`);
  }

  // ---------- số ----------
  const conqYear = Math.round(kf(t, [tConq + 0.3, T.end("conquer", -0.3)], [1206, 1227], (x) => x));
  const area = kf(t, [tPeak + 0.4, t24 + 0.4], [0, 24]);
  const carbon = kf(t, [t700 - 1.0, t700 + 0.4], [0, 700]);

  // ---------- cảnh ----------
  const gallop = (t * 2.6) % 1;
  const draw = kf(t, [tArmy + 0.4, tArmy + 0.9, tArmy + 1.0], [0, 1, 0]);
  const crumble = kf(t, [tBreak - 0.1, tBreak + 1.6], [0, 1], (x) => x);
  const mood = kf(t, [tUnite - 0.3, tUnite + 0.6], [0, 1]);
  const endMood = kf(t, [tDeath - 0.2, tDeath + 0.8], [1, 2]);
  const riderX = kf(t, [tEnd - 0.2, end], [420, 980], (x) => x);
  const riderS = kf(t, [tEnd - 0.2, end], [1.1, 0.35], (x) => x);

  const Arrow: React.FC<{ to: [number, number]; at: number }> = ({ to, at }) => {
    const k = kf(t, [at - 0.4, at + 0.2], [0, 1]);
    if (k <= 0 || t > tPeak + 0.5) return null;
    const [x0, y0] = S(kx, ky);
    const [x1, y1] = S(...to);
    const mx = (x0 + x1) / 2;
    const my = Math.min(y0, y1) - 80;
    const ex = x0 + (x1 - x0) * k;
    const ey = y0 + (y1 - y0) * k;
    return (
      <path
        d={`M${x0},${y0} Q${mx},${my} ${ex},${ey}`}
        fill="none"
        stroke={C.red}
        strokeWidth={7}
        strokeDasharray="14 9"
        strokeLinecap="round"
        opacity={kf(t, [tPeak, tPeak + 0.5], [1, 0])}
      />
    );
  };

  return (
    <AbsoluteFill style={{ background: C.seaDeep }}>
      <Audio src={staticFile("thanh-cat-tu-han/voice.wav")} />
      {/* SFX */}
      <Sfx at={tHook + 0.2} src="gallop" volume={0.3} />
      <Sfx at={tMoon - 0.1} src="drum" volume={0.45} />
      <Sfx at={tName} src="drum" volume={0.45} />
      <Sfx at={tChild - 0.2} src="wind" volume={0.35} dur={150} />
      <Sfx at={t1206 - 0.1} src="drum" volume={0.5} />
      <Sfx at={tArmy - 0.1} src="gallop" volume={0.4} />
      <Sfx at={tArmy + 0.9} src="twang" volume={0.5} />
      <Sfx at={tArmy + 2.6} src="gallop" volume={0.4} />
      <Sfx at={tBreak - 0.05} src="crash" volume={0.6} />
      {[tJin, tKhw, tBlack].map((a, i) => (
        <Sfx key={i} at={a} src="drum" volume={0.45} />
      ))}
      <Sfx at={tPeak + 0.2} src="gallop" volume={0.3} />
      <Sfx at={t24} src="drum" volume={0.5} />
      <Sfx at={tSilk + 0.2} src="ting" volume={0.2} />
      <Sfx at={t700} src="ting" volume={0.25} />
      <Sfx at={tDeath - 0.2} src="wind" volume={0.3} dur={150} />
      <Sfx at={tEnd} src="gallop" volume={0.2} />

      {/* ===== bản đồ ===== */}
      <RegionMap land={G.land} cam={cam} regions={regions}>
        {moonP > 0 && moonOn > 0 && (
          <g transform={`translate(${moonX}, ${moonY - (1 - Math.min(1, moonP)) * 300}) scale(${0.6 + 0.4 * moonP})`} opacity={0.92 * moonOn}>
            <Moon r={MOON_R} sw={3 / cam.s} />
          </g>
        )}
      </RegionMap>
      <Paper />

      {/* thước đo Mặt Trăng */}
      {moonP > 0.6 && moonOn > 0 && (
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: moonOn }}>
          <line x1={mlx} x2={mrx} y1={mly} y2={mly} stroke={C.cream} strokeWidth={5} strokeDasharray="12 8" />
          <circle cx={mlx} cy={mly} r={7} fill={C.cream} />
          <circle cx={mrx} cy={mly} r={7} fill={C.cream} />
        </svg>
      )}
      <PlaceLabel text="MẶT TRĂNG · 3.474 KM" x={(mlx + mrx) / 2} y={mly + 40} at={tMoon + 0.3} until={tName + 0.8} />
      <SmallCaps text="ĐẶT ĐÚNG TỈ LỆ LÊN BẢN ĐỒ" y={1240} size={24} opacity={kf(t, [tMoon + 0.5, tMoon + 0.8, tName + 0.6, tName + 0.9], [0, 1, 1, 0])} />

      {/* mũi tên chinh phạt + nhãn */}
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <Arrow to={P.zhongdu} at={tJin} />
        <Arrow to={P.urgench} at={tKhw} />
        <Arrow to={P.sudak} at={tBlack} />
      </svg>
      <PlaceLabel text="KINH ĐÔ NHÀ KIM · 1215" x={Math.min(900, S(...P.zhongdu)[0])} y={S(...P.zhongdu)[1] + 50} at={tJin + 0.1} until={tPeak + 0.3} />
      <PlaceLabel text="KHWAREZM · 1221" x={S(...P.samarkand)[0]} y={S(...P.samarkand)[1] + 60} at={tKhw + 0.1} until={tPeak + 0.3} />
      <PlaceLabel text="BIỂN ĐEN · 1223" x={Math.max(150, S(...P.sudak)[0])} y={S(...P.sudak)[1] - 50} at={tBlack + 0.1} until={tPeak + 0.3} />
      <PlaceLabel text="KARAKORUM" x={S(kx, ky)[0]} y={S(kx, ky)[1] - 40} at={tConq + 0.3} until={tPeak} />

      {/* đỉnh cao */}
      <PlaceLabel text="THÁI BÌNH DƯƠNG" x={Math.min(950, S(...proj(142, 32))[0])} y={S(...proj(142, 32))[1]} at={tPeak + 1.0} until={tSilk} />
      <PlaceLabel text="ĐÔNG ÂU" x={Math.max(110, S(...P.kiev)[0])} y={S(...P.kiev)[1] - 50} at={tPeak + 1.4} until={tSilk} />
      <PlaceLabel text="ĐẠI VIỆT · 3 LẦN ĐẨY LUI QUÂN NGUYÊN" x={Math.min(800, S(...proj(105.8, 19))[0])} y={S(...proj(105.8, 19))[1] + 40} at={t24 + 0.4} until={tSilk + 0.2} />

      {/* tơ lụa */}
      {silkOn > 0 && (
        <>
          <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: silkOn }}>
            <polyline points={silkPts.join(" ")} fill="none" stroke={GOLD} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />
            <polyline points={silkPts.join(" ")} fill="none" stroke={C.ink} strokeWidth={2} strokeDasharray="10 8" />
            {SILK.map((p, i) => {
              const [a, b] = S(...p);
              return i / (SILK.length - 1) <= silkP + 0.01 ? <circle key={i} cx={a} cy={b} r={9} fill={C.cream} stroke={C.ink} strokeWidth={4} /> : null;
            })}
          </svg>
          {[0, 0.33, 0.66].map((off, i) => {
            const pp = (((t - tSilk) * 0.12 + off) % 1 + 1) % 1;
            const [x, y, dx] = along(SILK, i === 1 ? 1 - pp : pp);
            const [a, b] = S(x, y);
            return (
              <Sticker key={i} x={a} y={b + 8} scale={0.32 * silkOn * Math.min(1, silkP * 3)} flip={i === 1 ? dx > 0 : dx < 0} w={340} h={300}>
                <Camel phase={(t * 1.5) % 1} />
              </Sticker>
            );
          })}
          <PlaceLabel text="ĐÔNG" x={S(...P.zhongdu)[0]} y={S(...P.zhongdu)[1] - 50} at={tSilk + 0.3} until={tCarbon} />
          <PlaceLabel text="TÂY" x={Math.max(90, S(...P.constantinople)[0])} y={S(...P.constantinople)[1] + 50} at={tRoad + 1.2} until={tCarbon} />
        </>
      )}

      {/* nhân vật trên bản đồ */}
      <Stand x={860} at={tName - 0.1} until={tChild} look="genghis" expr="angry" armR={-100} flip scale={1.4} />

      {/* ===== thảo nguyên: tuổi thơ → thống nhất ===== */}
      <CircleWipe at={tChild - 0.15} until={tArmy - 0.05} x={540} y={1000}>
        <Steppe mood={mood} snow={kf(t, [tUnite - 0.4, tUnite + 0.4], [1, 0])} gers={t < tUnite ? kf(t, [tAband - 0.2, tAband + 0.8], [1, 0]) : kf(t, [tUnite, tUnite + 0.6], [0, 1])} />
        {t < tUnite + 0.1 && (
          <>
            <Stand x={300} y={1340} at={tChild} until={tUnite + 0.1} look="hoelun" expr="worried" scale={1.6} seed={1} armR={-40} />
            <Stand x={470} y={1350} at={tChild + 0.1} until={tUnite + 0.1} look="temujin" expr={t > tPoison ? "angry" : "worried"} scale={1.15} seed={2} />
            <Stand x={600} y={1360} at={tChild + 0.2} until={tUnite + 0.1} look="temujin" expr="worried" scale={0.9} seed={3} />
            <Stand x={700} y={1365} at={tChild + 0.3} until={tUnite + 0.1} look="temujin" expr="worried" scale={0.75} seed={4} />
          </>
        )}
        {t >= tUnite && (
          <>
            <Sticker x={540} y={1300} scale={1.3 * pop(t, t1206 - 0.3)}>
              <NineTailBanner wave={t} />
            </Sticker>
            <Stand x={690} y={1340} at={tUnite + 0.1} until={tArmy} look="genghis" expr="happy" scale={1.7} armL={140} />
            {[[150, "warrior1", 0], [300, "warrior2", 1], [880, "warrior1", 2], [1000, "warrior2", 3]].map(([x, l, i]) => (
              <Stand
                key={i as number}
                x={x as number}
                y={1370}
                at={tKhan - 0.3 + (i as number) * 0.1}
                until={tArmy}
                look={l as keyof typeof LOOKS}
                expr="shout"
                scale={1.2}
                seed={(i as number) + 5}
                armR={-150 + Math.sin(t * 9 + (i as number)) * 15}
                flip={(x as number) > 540}
              />
            ))}
          </>
        )}
      </CircleWipe>

      {/* ===== kỵ binh ===== */}
      <CircleWipe at={tArmy - 0.15} until={tWalls - 0.05} x={540} y={1000}>
        <Steppe mood={1} />
        <SpeedLines y0={1080} y1={1380} />
        {t > tHorses - 0.2 &&
          [[170, 1300, 0.75, 0.3], [330, 1250, 0.7, 0.6], [110, 1210, 0.65, 0.1]].map(([x, y, s, ph], i) => (
            <Sticker key={i} x={x - (1 - pop(t, tHorses - 0.2 + i * 0.15)) * 400} y={y} scale={s} w={420} h={320}>
              <Horse phase={(t * 2.6 + ph) % 1} color={["#a0703f", "#6b4a2a", "#c9a06a"][i]} />
            </Sticker>
          ))}
        <Sticker x={650} y={1360} scale={1.15} w={480} h={520}>
          <Rider phase={gallop} look={LOOKS.warrior1} draw={draw} backShot={t > tArmy + 0.2 && t < tHorses - 0.3} />
        </Sticker>
        <SpeedLines y0={1400} y1={1500} />
      </CircleWipe>

      {/* ===== phá thành ===== */}
      <CircleWipe at={tWalls - 0.15} until={tConq - 0.05} x={540} y={1000}>
        <Steppe mood={1.4} />
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
          <g transform="translate(540, 1330) scale(1.3)">
            <Wall crumble={crumble} />
          </g>
          {Array.from({ length: 8 }).map((_, i) => {
            const k = ((t - tWalls) * 1.6 + i / 8) % 1;
            if (t < tWalls || t > tBreak + 0.5) return null;
            const x = -100 + k * 700;
            const y = 700 + i * 40 - Math.sin(k * Math.PI) * 120;
            return <path key={i} d={`M${x},${y} l60,${10 - Math.cos(k * Math.PI) * 20}`} stroke={C.ink} strokeWidth={5} />;
          })}
        </svg>
        <Smoke x={540} y={1050} t0={tBreak + 0.1} scale={2} dark />
        <Smoke x={360} y={1100} t0={tBreak + 0.3} scale={1.4} dark />
        <Smoke x={740} y={1100} t0={tBreak + 0.4} scale={1.5} dark />
      </CircleWipe>

      {/* ===== rừng mọc lại ===== */}
      <CircleWipe at={tCarbon - 0.15} until={tDeath - 0.05} x={540} y={1000}>
        <Steppe mood={1} />
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
          {[[120, 1180], [300, 1150], [800, 1170], [960, 1190]].map(([x, y], i) => (
            <rect key={i} x={x - 50} y={y - 70 + i * 6} width={100} height={70 - i * 6} fill="#a89880" stroke={C.ink} strokeWidth={4} />
          ))}
          {Array.from({ length: 14 }).map((_, i) => {
            const x = 60 + ((i * 331) % 960);
            const y = 1140 + ((i * 97) % 300);
            const g = kf(t, [tCarbon + 0.3 + i * 0.12, tCarbon + 0.9 + i * 0.12], [0, 1]);
            return (
              <g key={i} transform={`translate(${x}, ${y}) scale(${0.8 + (y - 1140) / 600})`}>
                <Tree grow={g} hue={i} />
              </g>
            );
          })}
        </svg>
      </CircleWipe>

      {/* ===== hoàng hôn: qua đời → kỵ sĩ cô độc ===== */}
      <CircleWipe at={tDeath - 0.15} until={end + 1} x={540} y={1000}>
        <Steppe mood={endMood} />
        {t < tEnd && (
          <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920 }}>
            <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
              <path d="M300,1300 Q540,1120 780,1300 Z" fill="#6b4a2a" stroke={C.ink} strokeWidth={6} opacity={pop(t, tGrave - 0.2) > 0 ? 1 : 0} />
            </svg>
            {t > tGrave - 0.2 && (
              <div
                style={{
                  position: "absolute",
                  top: 1000,
                  left: 0,
                  right: 0,
                  textAlign: "center",
                  fontFamily: SANS,
                  fontWeight: 900,
                  fontSize: 200,
                  color: C.gold,
                  WebkitTextStroke: `16px ${C.ink}`,
                  paintOrder: "stroke fill",
                  transform: `scale(${pop(t, tGrave - 0.2)})`,
                }}
              >
                ?
              </div>
            )}
          </div>
        )}
        {t >= tEnd - 0.3 && (
          <div style={{ position: "absolute", inset: 0, filter: "brightness(0.15) sepia(1)" }}>
            <Sticker x={riderX} y={1220 - (1.1 - riderS) * 120} scale={riderS} w={480} h={520}>
              <Rider phase={(t * 1.6) % 1} look={LOOKS.genghis} bow={false} expr="neutral" />
            </Sticker>
          </div>
        )}
      </CircleWipe>

      {/* ===== phần trên ===== */}
      <Ribbon text="THIẾT MỘC CHÂN" at={tChild + 0.05} until={tUnite} />
      <Ribbon text="THỐNG NHẤT MÔNG CỔ" at={tUnite + 0.05} until={tArmy} />
      <Ribbon text="KỴ BINH THẢO NGUYÊN" at={tArmy + 0.05} until={tWalls} />
      <Ribbon text="PHÁ THÀNH" at={tWalls + 0.05} until={tConq} />
      <Ribbon text="1206 – 1227" at={tConq + 0.05} until={tPeak} />
      <Ribbon text="ĐỈNH CAO · ≈ 1279" at={tPeak + 0.05} until={tSilk} />
      <Ribbon text="CON ĐƯỜNG TƠ LỤA" at={tSilk + 0.05} until={tCarbon} />
      <Ribbon text="RỪNG MỌC LẠI" at={tCarbon + 0.05} until={tDeath} />
      <Ribbon text="1227" at={tDeath + 0.05} until={tEnd} />

      {t < tName - 0.1 && (
        <>
          <BigText text="ĐẾ CHẾ RỘNG HƠN" y={150} size={86} scale={pop(t, tHook + 0.2)} />
          <BigText text="CẢ MẶT TRĂNG?" y={260} size={104} color={C.gold} scale={pop(t, tHook + 0.6)} />
        </>
      )}
      {t >= tName - 0.1 && t < tChild && <BigText text="THÀNH CÁT TƯ HÃN" y={190} size={92} scale={pop(t, tName - 0.1)} />}
      {t >= tChild && t < tUnite && (
        <>
          <SmallCaps text="TÊN THẬT" y={170} />
          <BigText text="THIẾT MỘC CHÂN" y={215} size={92} scale={pop(t, tChild + 0.2)} />
          <SmallCaps text={t < tPoison ? "TEMÜJIN" : t < tAband ? "CHA BỊ NGƯỜI TATAR ĐẦU ĐỘC" : "GIA ĐÌNH BỊ BỘ TỘC BỎ RƠI"} y={335} size={26} color={t < tPoison ? C.cream : "#ffb3a3"} />
        </>
      )}
      {t >= tUnite && t < tArmy && t > t1206 - 0.2 && (
        <>
          <BigText text="1206" y={180} scale={pop(t, t1206 - 0.2)} />
          <SmallCaps text={t < tKhan ? "THỐNG NHẤT CÁC BỘ LẠC" : "XƯNG THÀNH CÁT TƯ HÃN"} y={320} size={26} />
        </>
      )}
      {t >= tArmy && t < tWalls && t > tHorses - 0.2 && (
        <>
          <BigText text={t < t100 - 0.3 ? "3 – 4" : "~100 KM"} y={180} scale={pop(t, t < t100 - 0.3 ? tHorses - 0.2 : t100 - 0.3)} />
          <SmallCaps text={t < t100 - 0.3 ? "NGỰA MỖI CHIẾN BINH" : "MỖI NGÀY"} y={320} size={28} />
        </>
      )}
      {t >= tConq && t < tPeak && (
        <>
          <SmallCaps text="NĂM" y={150} />
          <BigText text={String(conqYear)} y={190} />
        </>
      )}
      {t >= tPeak && t < tSilk && (
        <>
          <BigText text={`${Math.round(area)} TRIỆU`} y={160} size={130} />
          <SmallCaps text="KM² · ĐẾ CHẾ LIỀN MỘT DẢI LỚN NHẤT LỊCH SỬ" y={310} size={24} />
        </>
      )}
      {t >= tSilk && t < tCarbon && (
        <>
          <BigText text="PAX MONGOLICA" y={170} size={96} scale={pop(t, tSilk + 0.3)} />
          <SmallCaps text="HÒA BÌNH MÔNG CỔ" y={300} size={28} />
        </>
      )}
      {t >= tCarbon && t < tDeath && (
        <>
          <BigText text={`~${Math.round(carbon)}`} y={160} size={150} />
          <SmallCaps text="TRIỆU TẤN CARBON ĐƯỢC RỪNG HẤP THỤ" y={330} size={26} />
        </>
      )}
      {t >= tDeath && t < tEnd && <BigText text="1227" y={190} scale={pop(t, tDeath + 0.2)} />}
      {t >= tEnd && (
        <>
          <BigText text="THÀNH CÁT TƯ HÃN" y={200} size={92} scale={pop(t, tEnd + 0.1)} />
          <SmallCaps text="? – 1227" y={320} size={30} />
        </>
      )}

      <Captions cues={TL.cues} />
      <div
        style={{
          position: "absolute",
          top: 1580,
          left: 60,
          right: 60,
          textAlign: "center",
          fontFamily: SANS,
          fontWeight: 600,
          fontSize: 19,
          color: C.cream,
          opacity: 0.8 * kf(t, [tEnd + 1.0, tEnd + 1.4], [0, 1]),
          textShadow: "0 2px 4px rgba(0,0,0,0.8)",
        }}
      >
        Nguồn: Britannica · Wikipedia (Mongol Empire) · Pongratz et al., The Holocene (2011) · ranh giới vẽ xấp xỉ
      </div>
    </AbsoluteFill>
  );
};
`````

<!-- FILE: scripts/quy-tac-50-30-20.json -->
`````json
{
 "slug": "quy-tac-50-30-20",
 "title": "Quy tắc 50/30/20",
 "voice": "196284c3",
 "speed": 1.2,
 "takes": 1,
 "gap": 0.2,
 "lead": 0.2,
 "tail": 2.5,
 "no_break": ["10 triệu", "ngày 25", "50%", "30%", "20%", "5 triệu", "3 triệu", "2 triệu", "70/20/10", "50/30/20", "ba con số", "nhận lương", "trả nợ"],
 "beats": [
  {"id": "hook", "text": "Lương mười triệu, mới ngày hai lăm đã hết sạch.", "sub": "Lương 10 triệu, mới ngày 25 đã hết sạch.", "pause": 0.2, "takes": 3},
  {"id": "hook2", "text": "Vấn đề không nằm ở số tiền, mà ở chỗ bạn chưa chia nó.", "sub": "Vấn đề không nằm ở số tiền, mà ở chỗ bạn chưa chia nó."},
  {"id": "open", "text": "Có một cách chia chỉ cần nhớ ba con số.", "sub": "Có một cách chia chỉ cần nhớ ba con số.", "pause": 0.3},
  {"id": "rule", "text": "Năm mươi. Ba mươi. Hai mươi.", "sub": "50. 30. 20.", "pause": 0.6},
  {"id": "p1", "text": "Năm mươi phần trăm cho thứ bắt buộc.", "sub": "50% cho thứ bắt buộc."},
  {"id": "p1b", "text": "Tiền nhà, điện nước, ăn uống, đi lại.", "sub": "Tiền nhà, điện nước, ăn uống, đi lại."},
  {"id": "p2", "text": "Ba mươi phần trăm cho thứ bạn muốn.", "sub": "30% cho thứ bạn muốn."},
  {"id": "p2b", "text": "Cà phê, mua sắm, du lịch.", "sub": "Cà phê, mua sắm, du lịch.", "pause": 0.3},
  {"id": "turn", "text": "Nhưng phần thứ ba mới quyết định bạn có hết tiền hay không.", "sub": "Nhưng phần thứ ba mới quyết định bạn có hết tiền hay không.", "pause": 0.7},
  {"id": "p3", "text": "Hai mươi phần trăm để tiết kiệm và trả nợ.", "sub": "20% để tiết kiệm và trả nợ."},
  {"id": "ex", "text": "Với lương mười triệu, đó là năm triệu, ba triệu và hai triệu.", "sub": "Với lương 10 triệu, đó là 5 triệu, 3 triệu và 2 triệu."},
  {"id": "tip", "text": "Mẹo là chuyển hai triệu đi ngay ngày nhận lương.", "sub": "Mẹo là chuyển 2 triệu đi ngay ngày nhận lương."},
  {"id": "tip2", "text": "Rồi mới tiêu phần còn lại, đừng làm ngược lại.", "sub": "Rồi mới tiêu phần còn lại, đừng làm ngược lại.", "pause": 0.3},
  {"id": "flex", "text": "Tiền nhà quá đắt? Đổi thành bảy mươi, hai mươi, mười vẫn được.", "sub": "Tiền nhà quá đắt? Đổi thành 70/20/10 vẫn được.", "pause": 0.4},
  {"id": "ask", "text": "Còn bạn, lương đang chia theo tỉ lệ nào? Bình luận con số của bạn.", "sub": "Còn bạn, lương đang chia theo tỉ lệ nào? Bình luận con số của bạn."}
 ]
}
`````

<!-- FILE: scripts/toc-bet-sau-1-ngay.json -->
`````json
{
 "slug": "toc-bet-sau-1-ngay",
 "title": "Vì sao tóc bết chỉ sau 1 ngày",
 "voice": "196284c3",
 "speed": 1.2,
 "takes": 1,
 "gap": 0.2,
 "lead": 0.1,
 "tail": 2.5,
 "no_break": [
  "tuyến bã nhờn",
  "nội tiết tố",
  "da đầu dầu",
  "mỗi ngày",
  "lịch gội",
  "vỏ gối"
 ],
 "beats": [
  {
   "id": "hook",
   "text": "Bạn vừa gội đầu buổi sáng, tối tóc đã bết.",
   "pause": 0.1
  },
  {
   "id": "hook2",
   "text": "Thủ phạm nằm ngay dưới da đầu bạn.",
   "pause": 0.7
  },
  {
   "id": "mech",
   "text": "Mỗi sợi tóc mọc lên từ một nang tóc."
  },
  {
   "id": "mech2",
   "text": "Sát bên nang là một tuyến bã nhờn, tiết dầu liên tục."
  },
  {
   "id": "mech3",
   "text": "Lớp dầu này bò dọc sợi tóc, để giữ ẩm và bảo vệ.",
   "pause": 0.7
  },
  {
   "id": "why",
   "text": "Một, tuyến bã chạy mạnh hay yếu, phần lớn do nội tiết tố."
  },
  {
   "id": "why2",
   "text": "Hai, trời nóng, đổ mồ hôi, dầu càng nhiều."
  },
  {
   "id": "why3",
   "text": "Ba, tóc mỏng và thẳng, dầu trôi xuống nhanh hơn, nên trông bết sớm.",
   "pause": 0.7
  },
  {
   "id": "turn",
   "text": "Vì tóc bết quá nhanh, nhiều người nghĩ ra một mẹo.",
   "pause": 0.3
  },
  {
   "id": "myth",
   "text": "Nhịn gội vài ngày, để da đầu quen mà bớt tiết dầu."
  },
  {
   "id": "myth2",
   "text": "Nhưng tuyến bã nghe theo nội tiết tố, không nghe theo lịch gội của bạn."
  },
  {
   "id": "myth3",
   "text": "Nhịn gội, dầu chỉ tích lại, dễ sinh gàu và ngứa.",
   "pause": 0.7
  },
  {
   "id": "howq",
   "text": "Vậy làm sao để tóc sạch lâu hơn?",
   "pause": 0.4
  },
  {
   "id": "h1",
   "text": "Một, tóc bết thì cứ gội, kể cả mỗi ngày."
  },
  {
   "id": "h2",
   "text": "Hai, xoa dầu gội vào da đầu, không phải ngọn tóc."
  },
  {
   "id": "h3",
   "text": "Ba, dầu xả chỉ thoa từ giữa thân tóc xuống ngọn."
  },
  {
   "id": "h4",
   "text": "Bốn, bớt đưa tay vuốt tóc, và thay vỏ gối thường xuyên.",
   "pause": 0.7
  },
  {
   "id": "ask",
   "text": "Còn bạn thuộc kiểu nào?",
   "pause": 0.3
  },
  {
   "id": "ask2",
   "text": "A, chưa tới một ngày đã bết.",
   "sub": "A, chưa tới 1 ngày đã bết."
  },
  {
   "id": "ask3",
   "text": "Hay B, hai ba ngày mới bết?",
   "sub": "Hay B, 2-3 ngày mới bết?"
  }
 ]
}
`````

<!-- FILE: scripts/ban-san-pham-rieng.json -->
`````json
{
 "slug": "ban-san-pham-rieng",
 "title": "Bán sản phẩm riêng",
 "voice": "196284c3",
 "speed": 1.2,
 "takes": 1,
 "gap": 0.2,
 "lead": 0.1,
 "tail": 2.5,
 "no_break": [
  "triệu view",
  "sản phẩm",
  "công thức",
  "nấu ăn",
  "năm mươi",
  "sách điện tử",
  "vài phần trăm",
  "phần lớn",
  "người lạ",
  "đi hỏi lại",
  "sổ tay",
  "khóa học",
  "một trăm",
  "danh sách",
  "đăng ký",
  "đủ người",
  "có đơn",
  "người khác"
 ],
 "beats": [
  {
   "id": "hook",
   "text": "Bạn không cần triệu view để có lãi.",
   "pause": 0.2
  },
  {
   "id": "hook2",
   "text": "Hãy bán sản phẩm của riêng mình.",
   "pause": 0.4
  },
  {
   "id": "minh",
   "text": "Người xem kênh Minh hay xin công thức nấu ăn.",
   "pause": 0.15
  },
  {
   "id": "minh2",
   "text": "Minh gom năm mươi món thành một cuốn sách điện tử.",
   "pause": 0.6,
   "sub": "Minh gom 50 món thành một cuốn sách điện tử."
  },
  {
   "id": "why",
   "text": "Bán hàng qua link, bạn nhận vài phần trăm.",
   "pause": 0.15
  },
  {
   "id": "why2",
   "text": "Bán sản phẩm riêng, phần lớn tiền thu về là của bạn.",
   "pause": 0.15
  },
  {
   "id": "why3",
   "text": "Và người đã tin bạn, mua dễ hơn người lạ.",
   "pause": 0.4
  },
  {
   "id": "fix",
   "text": "Bắt đầu nhỏ trong ba bước.",
   "pause": 0.15,
   "sub": "Bắt đầu nhỏ trong 3 bước."
  },
  {
   "id": "fix2",
   "text": "Tìm câu người xem hỏi đi hỏi lại.",
   "pause": 0.15
  },
  {
   "id": "fix3",
   "text": "Làm một sản phẩm số nhỏ, như sổ tay hay khóa học ngắn.",
   "pause": 0.15
  },
  {
   "id": "fix4",
   "text": "Bán thử cho một trăm người đầu tiên.",
   "pause": 0.4,
   "sub": "Bán thử cho 100 người đầu tiên."
  },
  {
   "id": "trap",
   "text": "Nhưng đừng làm sản phẩm trước khi hỏi.",
   "pause": 0.15
  },
  {
   "id": "trap2",
   "text": "Mở danh sách đăng ký trước, đủ người chờ mới làm.",
   "pause": 0.4
  },
  {
   "id": "result",
   "text": "Sách của Minh bán chậm, nhưng tháng nào cũng có đơn.",
   "pause": 0.4
  },
  {
   "id": "ask",
   "text": "Bạn chọn bán link của người khác, hay làm sản phẩm riêng?",
   "pause": 0.15
  },
  {
   "id": "ask2",
   "text": "Bình luận A hoặc B nhé.",
   "pause": 0
  }
 ]
}
`````

<!-- FILE: scripts/deja-vu-la-gi.json -->
`````json
{
  "slug": "deja-vu-la-gi",
  "title": "Déjà vu – cảnh này mình đã thấy rồi",
  "voice": "21c5900a",
  "speed": 1.1,
  "takes": 1,
  "gap": 0.3,
  "lead": 0.1,
  "tail": 2.5,
  "no_break": [
    "Déjà vu",
    "hồn vía",
    "người lạ",
    "kiếp trước",
    "canh Mạnh Bà",
    "Mạnh Bà",
    "ông bà",
    "tin hay không",
    "lần đầu",
    "một nhịp"
  ],
  "beats": [
    {
      "id": "hook",
      "text": "Bạn chắc chắn mình đã đứng ở đây, nói câu này rồi.",
      "sub": "Bạn chắc chắn mình đã đứng ở đây, nói câu này rồi.",
      "pause": 0.15
    },
    {
      "id": "hook2",
      "text": "Nhưng thật ra, đây là lần đầu.",
      "sub": "Nhưng thật ra, đây là lần đầu.",
      "pause": 0.5
    },
    {
      "id": "what",
      "text": "Người Pháp gọi là Đê gia vu, nghĩa là đã từng thấy.",
      "sub": "Người Pháp gọi là Déjà vu, nghĩa là đã từng thấy.",
      "pause": 0.25
    },
    {
      "id": "what2",
      "text": "Người Việt mình hay bảo, cảnh này như đã gặp trong mơ.",
      "sub": "Người Việt mình hay bảo, cảnh này như đã gặp trong mơ.",
      "pause": 0.4
    },
    {
      "id": "why",
      "text": "Dân gian tin, khi ta ngủ, hồn vía rời thân đi trước một quãng.",
      "sub": "Dân gian tin, khi ta ngủ, hồn vía rời thân đi trước một quãng.",
      "pause": 0.25
    },
    {
      "id": "why2",
      "text": "Hồn đã thấy cảnh ấy từ đêm nào, nay thân mới đến nơi.",
      "sub": "Hồn đã thấy cảnh ấy từ đêm nào, nay thân mới đến nơi.",
      "pause": 0.4
    },
    {
      "id": "mid",
      "text": "Nhưng có những cảnh, không giấc mơ nào giải thích được.",
      "sub": "Nhưng có những cảnh, không giấc mơ nào giải thích được.",
      "pause": 0.6
    },
    {
      "id": "mid2",
      "text": "Đó là khi gặp người lạ lần đầu, mà thấy thân như quen từ lâu.",
      "sub": "Đó là khi gặp người lạ lần đầu, mà thấy thân như quen từ lâu.",
      "pause": 0.25
    },
    {
      "id": "mid3",
      "text": "Ông bà bảo, đó là ký ức kiếp trước, chưa uống cạn bát canh Mạnh Bà.",
      "sub": "Ông bà bảo, đó là ký ức kiếp trước, chưa uống cạn bát canh Mạnh Bà.",
      "pause": 0.5
    },
    {
      "id": "rule",
      "text": "Vì thế ông bà dặn, lúc thấy cảnh quen, hãy dừng lại một nhịp.",
      "sub": "Vì thế ông bà dặn, lúc thấy cảnh quen, hãy dừng lại một nhịp.",
      "pause": 0.25
    },
    {
      "id": "rule2",
      "text": "Để ý người bên cạnh, và lời sắp nói, vì đó có thể là lời nhắc từ hồn mình.",
      "sub": "Để ý người bên cạnh, và lời sắp nói, vì đó có thể là lời nhắc từ hồn mình.",
      "pause": 0.4
    },
    {
      "id": "end",
      "text": "Dù tin hay không, có những nơi ta chưa từng đến, mà lòng đã nhớ.",
      "sub": "Dù tin hay không, có những nơi ta chưa từng đến, mà lòng đã nhớ.",
      "pause": 0.3
    }
  ]
}
`````

<!-- FILE: scripts/thanh-cat-tu-han.json -->
`````json
{
  "slug": "thanh-cat-tu-han",
  "title": "Thành Cát Tư Hãn và đế chế liền một dải lớn nhất lịch sử",
  "voice": "196284c3",
  "speed": 1.2,
  "takes": 4,
  "gap": 0.25,
  "lead": 0.4,
  "tail": 2.5,
  "no_break": ["cậu bé", "bộ tộc", "nền móng", "đế chế", "liền một", "một dải", "lịch sử", "mặt trăng", "thành cát",
               "tư hãn", "cát tư", "thiết mộc", "mộc chân", "đầu độc", "gia đình", "thảo nguyên", "băng giá",
               "cầm quân", "trung thành", "thuộc hạ", "bộ lạc", "mông cổ", "kỵ binh", "như chớp", "chiến binh",
               "con ngựa", "mỗi ngày", "tường thành", "kiên cố", "nhà kim", "xóa sổ", "tiên phong", "biển đen",
               "thái bình", "bình dương", "đông âu", "pax mongolica", "con đường", "tơ lụa", "bao giờ", "rừng mọc",
               "khí quyển", "qua đời", "khiếp sợ", "ngưỡng mộ", "chiến tranh", "triệu km²", "triệu tấn", "100 km",
               "20 năm", "4 con", "kinh đô", "đông và", "và tây"],
  "beats": [
    {"id": "hook", "text": "Từ một cậu bé bị chính bộ tộc ruồng bỏ, ông đặt nền móng cho đế chế liền một dải lớn nhất lịch sử. Rộng đến mức Mặt Trăng đặt lên cũng không che hết. Đó là Thành Cát Tư Hãn.", "pause": 0.5},
    {"id": "child", "text": "Tên thật là Thiết Mộc Chân. Cha ông bị đầu độc, cả gia đình bị bỏ rơi giữa thảo nguyên băng giá.", "pause": 0.4},
    {"id": "unite", "text": "Nhưng bằng tài cầm quân và lòng trung thành của thuộc hạ, năm một nghìn hai trăm lẻ sáu, ông thống nhất các bộ lạc Mông Cổ, xưng là Thành Cát Tư Hãn.",
     "sub": "Nhưng bằng tài cầm quân và lòng trung thành của thuộc hạ, năm 1206, ông thống nhất các bộ lạc Mông Cổ, xưng là Thành Cát Tư Hãn.", "pause": 0.5},
    {"id": "army", "text": "Bí mật nằm ở đội kỵ binh nhanh như chớp. Mỗi chiến binh có ba đến bốn con ngựa để thay, có thể phi gần một trăm cây số mỗi ngày.",
     "sub": "Bí mật nằm ở đội kỵ binh nhanh như chớp. Mỗi chiến binh có 3 đến 4 con ngựa để thay, có thể phi gần 100 km mỗi ngày.", "pause": 0.3},
    {"id": "walls", "text": "Những tường thành kiên cố nhất cũng bị phá tan.", "pause": 0.4},
    {"id": "conquer", "text": "Chỉ trong hơn hai mươi năm, ông chiếm kinh đô nhà Kim, xóa sổ đế chế Khô ra dêm, và quân tiên phong tràn tới tận bờ Biển Đen.",
     "sub": "Chỉ trong hơn 20 năm, ông chiếm kinh đô nhà Kim, xóa sổ đế chế Khwarezm, và quân tiên phong tràn tới tận bờ Biển Đen.", "pause": 0.4},
    {"id": "peak", "text": "Đến thời các cháu của ông, đế chế rộng khoảng hai mươi bốn triệu ki lô mét vuông, từ Thái Bình Dương đến tận Đông Âu.",
     "sub": "Đến thời các cháu của ông, đế chế rộng khoảng 24 triệu km², từ Thái Bình Dương đến tận Đông Âu.", "pause": 0.5},
    {"id": "silk", "text": "Khi chiến tranh lắng xuống, thời kỳ Pắc Mông gô li ca giúp Con đường Tơ lụa an toàn hơn bao giờ hết, nối liền Đông và Tây.",
     "sub": "Khi chiến tranh lắng xuống, thời kỳ Pax Mongolica giúp Con đường Tơ lụa an toàn hơn bao giờ hết, nối liền Đông và Tây.", "pause": 0.4},
    {"id": "carbon", "text": "Thậm chí, vì quá nhiều vùng đất bị bỏ hoang, rừng mọc lại đã hút gần bảy trăm triệu tấn các bon khỏi khí quyển.",
     "sub": "Thậm chí, vì quá nhiều vùng đất bị bỏ hoang, rừng mọc lại đã hút gần 700 triệu tấn carbon khỏi khí quyển.", "pause": 0.5},
    {"id": "death", "text": "Năm một nghìn hai trăm hai mươi bảy, Thành Cát Tư Hãn qua đời. Đến nay, không ai biết mộ ông ở đâu.",
     "sub": "Năm 1227, Thành Cát Tư Hãn qua đời. Đến nay, không ai biết mộ ông ở đâu.", "pause": 0.4},
    {"id": "end", "text": "Nhưng cái tên của ông vẫn là nỗi khiếp sợ, và sự ngưỡng mộ lớn nhất trong lịch sử chiến tranh."}
  ]
}
`````
