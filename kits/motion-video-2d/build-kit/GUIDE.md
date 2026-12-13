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
