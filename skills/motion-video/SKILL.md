---
name: motion-video
description: Tạo video motion graphics dọc 1080x1920 dạng BẢN ĐỒ LỊCH SỬ (đế quốc, chiến tranh, lãnh thổ lan rộng, quả địa cầu) và các video lẻ không thuộc series nào, có nhân vật sticker SVG, giọng VoiceStudio, phụ đề đồng bộ, thumbnail khung đầu. Dùng khi người dùng gửi kịch bản dạng bảng (Thời gian / Hình ảnh / Lời đọc / Mạch nhân quả) cho chủ đề lịch sử, hoặc nhờ "làm video bản đồ", "video lịch sử", "làm video lẻ". Các series đã có skill riêng thì KHÔNG dùng skill này - tâm linh → tamlinh-video, kinh tế đời thường "Tiền trong túi bạn" → econ-video, "Xây kênh từ số 0" → xaykenh-video, "Mỗi ngày 1 nguyên tắc" và "Hiểu đúng về tóc" → card-video, truyện ma 16:9 → story-video.
---

# Video motion graphics (dự án `motion-video/`)

Dự án nằm ở `/Users/droppii/Documents/startup/motion-video` (Remotion 4, React → MP4). Đọc `motion-video/README.md` khi cần chi tiết về thư viện.
Kết quả: `out/<slug>.mp4`, mở cho người dùng xem bằng `open`.

**Chọn đúng skill trước** (mỗi dạng có skill riêng, gọn hơn, rẻ token hơn):

| Dạng video | Skill |
|---|---|
| Tâm linh 2D giải thích hiện tượng | `tamlinh-video` |
| Kinh tế đời thường "Tiền trong túi bạn" | `econ-video` |
| "Xây kênh từ số 0" (nhân vật Minh) | `xaykenh-video` |
| "Mỗi ngày 1 nguyên tắc", "Hiểu đúng về tóc" (thẻ canvas, config) | `card-video` |
| Truyện ma / kể chuyện 2.5D 16:9 | `story-video` |
| Chỉ viết kịch bản | `short-video-script-creator` |
| **Bản đồ lịch sử, video lẻ** | **skill này** |

Đăng ký composition: `python3 tools/register.py <slug> <Component>` (không cần mở `Root.tsx`).

Luôn giao tiếp với người dùng bằng tiếng Việt. Chạy mọi lệnh dài (TTS, render) ở chế độ nền, rồi dùng `Monitor` với vòng `until` để chờ.

---

## Bước 0: Hỏi người dùng có cần kiểm tra lỗi không (bắt buộc)
Trước khi đọc giọng, **luôn hỏi người dùng** bằng `AskUserQuestion` (mỗi lần dùng skill, hoặc mỗi đợt video):

- **Câu hỏi:** "Có cần kiểm tra lỗi trước khi render không?"
- **Lựa chọn 1: "Không, làm nhanh"**, đặt lên đầu, vì người dùng thường chọn cách này. Nội dung: `"takes": 1`, không soát giọng đọc, không soát khung hình, dùng `cueOr` để render thẳng. Khoảng 8 phút cho 1 video, 17 phút cho 4 video.
- **Lựa chọn 2: "Có, kiểm tra kỹ"**. Nội dung: `"takes": 4`, soát chữ Whisper nghe được để bắt nuốt chữ (bước 3), soát ảnh trích khung hình rồi sửa bố cục (bước 7). Chậm hơn khoảng 3–4 lần và tốn lượt Claude hơn.
- *(tùy chọn)* **Lựa chọn 3: "Chỉ kiểm tra giọng đọc"** hoặc **"Chỉ kiểm tra khung hình"**.

Nếu người dùng đã nói rõ ngay trong yêu cầu ("bỏ qua kiểm tra", "kiểm tra kỹ nhé"), làm theo luôn, không hỏi lại. Dù chọn cách nào, vẫn tra số liệu bằng WebSearch.

## Quy trình 9 bước

### 1. Soát kịch bản (bắt buộc, trước khi đọc giọng)
- **Tra số liệu bằng WebSearch.** Kịch bản người dùng gửi hay có số phóng đại hoặc gán sai thời điểm. Ví dụ đã gặp:
  - 24 triệu km² gán cho năm 1227, trong khi đó là diện tích lúc cực thịnh;
  - "160 km/ngày";
  - "rộng hơn Mặt Trăng" (sai nếu so diện tích);
  - "1/4 diện tích Trái Đất" (đúng là 1/4 đất liền);
  - "8.000 tỷ USD gấp nhiều lần Apple";
  - "mọi giao dịch dầu bắt buộc bằng USD".
- **Sửa nhẹ trong lời đọc, giữ ý của người dùng**, rồi báo rõ đã sửa gì và nguồn nào.
- **Giữ trục nhân quả.** Câu sau phải giải quyết hoặc nối tiếp hệ quả của câu trước. Dùng từ nối "Vì thế / Để giải quyết / Chính điều này / Nhưng khi đã", tránh "Sau đó / Ngoài ra". Một chủ thể xuyên suốt, mỗi cảnh một ý. Dòng "Text" trong kịch bản của người dùng dùng làm chữ trên màn hình.
- **Chủ đề nhạy cảm** (Phát xít, chiến tranh…): không vẽ biểu tượng (chữ thập ngoặc…), không biến lãnh tụ độc tài thành nhân vật hoạt hình. Kể qua thể chế, số liệu, hình ảnh trung tính.
- **Bản đồ có Biển Đông:** Hoàng Sa, Trường Sa thể hiện là của Việt Nam. Vùng tô màu của các đế chế phải chừa Việt Nam ra nếu lịch sử như vậy.
- **Người dùng nhờ "viết kịch bản dễ hiểu":** thay thuật ngữ bằng ẩn dụ đời thường (cái chợ, hòn đảo 10 ổ bánh mì, cây xăng). Mỗi bước trả lời câu hỏi mà bước trước gợi ra. Trình bày kịch bản dạng bảng 4 cột giống người dùng, chờ duyệt rồi mới làm.

#### Checklist giữ chân người xem (áp dụng cho mọi kịch bản, kể cả kịch bản người dùng gửi)
Soát lời đọc theo 10 điểm sau. Sửa nhẹ, giữ ý người dùng, rồi báo đã sửa gì (giống phần sửa số liệu).
1. **Hook hứa, không trả lời (beat đầu, 1–3 giây).** Hook phải là một khoảng trống tò mò *cụ thể*: con số, mất mát, mâu thuẫn. Không để lộ đáp án ngay trong hook, không mở bằng "Vì sao…" hay "Hôm nay mình nói về…".
   - Sai: "Hôm nay nói về lạm phát." Đúng: "Tờ 500 nghìn năm 2015 giờ chỉ mua được bằng 300 nghìn."
2. **Vòng lặp mở xếp chồng.** Có 2–3 câu hỏi chưa trả lời trong video. Đóng một câu thì mở câu tiếp theo, ví dụ "…nhưng đó chưa phải lý do chính", "Và chính chỗ này mới làm bạn mất tiền". Đóng hết các vòng trước đoạn kết.
3. **Nhắc lại hook ở giữa video (khoảng 40–60% thời lượng).** Thêm một beat ngắn quay lại lời hứa ban đầu hoặc nâng cược, ví dụ "Nhưng con số 300 nghìn kia vẫn chưa phải tệ nhất". Đây là chỗ đường giữ chân hay tụt.
4. **Đặt cược / hậu quả.** Ít nhất một câu nói rõ người xem được hoặc mất gì, gắn với túi tiền hoặc đời sống của họ.
5. **Mỗi câu phải đẩy câu chuyện đi tiếp.** Câu nào không tiến thêm mạch nhân quả và không mở câu hỏi mới thì cắt. Không dùng câu đệm hay câu chào.
6. **Độ dài.** Khoảng 150–190 chữ cho mỗi 60 giây ở tốc độ 1.2. Shorts nên dưới 60–75 giây, dài hơn thì gọt.
7. **Nhịp lời có lúc nhanh lúc chậm.** Xen chuỗi beat ngắn dồn dập (liệt kê, số liệu) với một beat chậm có `"pause": 0.6–0.8` ngay trước điểm lật hoặc con số chốt. Không để mọi beat dài bằng nhau.
8. **Nhân vật.** Nếu video có nhân vật (ví dụ Minh trong series Xây kênh), cho nhân vật một mục tiêu, một lần vấp và một bước tiến, để người xem theo dõi *người* chứ không chỉ theo dõi thông tin.
9. **Không có đoạn đuôi thừa.** Trả đáp án xong thì vào thẻ tương tác cuối ngay (xoay vòng 6 kiểu: A/B, con số, gửi bạn, tập sau, mẹo, đố). Không thêm câu "vậy đó các bạn".
10. **Móc sang tập sau hoặc xem lại** khi video thuộc series. Có thể dùng câu cuối gợi lại hook để vòng lặp video liền mạch.

Khi trình bày kịch bản mới viết, thêm cột hoặc ghi chú ngắn đánh dấu beat nào là **hook / vòng lặp mở / nhắc lại hook / chốt**.

### 2. Viết `scripts/<slug>.json`
```json
{
  "slug": "ten-video", "title": "…", "voice": "196284c3",
  "speed": 1.2, "takes": 4, "gap": 0.25, "lead": 0.4, "tail": 2.5,
  "no_break": ["cụm từ", "không được", "ngắt dòng"],
  "beats": [
    {"id": "hook", "text": "lời đọc, số VIẾT BẰNG CHỮ, tên nước ngoài phiên âm",
     "sub": "phụ đề, số bằng CHỮ SỐ, tên gốc", "pause": 0.5}
  ]
}
```
- **Tốc độ đọc 1.2** là sở thích của người dùng. Giọng `196284c3`, chỉ dùng một giọng.
- **Mỗi beat nên ngắn, dưới khoảng 20 chữ.** Câu dài nhiều vế có số rất dễ bị bộ đọc NUỐT CHỮ. Câu nào dài thì tách thành 2 beat (đặt id kiểu `real`, `real2`).
- **Phiên âm tên nước ngoài** trong `text`: "Cô lôm bô", "Dim ba bu ê", "Véc xai", "Brét tơn Vút", "Pắc Mông gô li ca", "Khô ra dêm". `sub` thì giữ tên gốc.
- **`no_break`**: liệt kê các cụm không được ngắt dòng phụ đề (tên riêng, cụm số + đơn vị).
- Có thể chốt bản đọc cho từng beat bằng `"seed": 7000, "takes": 6`.

### 3. Đọc giọng và căn phụ đề
Bật VoiceStudio trước (`curl -s 127.0.0.1:3900/health`; xem `yt-dub/CLAUDE.md`), rồi chạy:
```bash
cd /Users/droppii/Documents/startup/motion-video
python3 tools/build.py scripts/<slug>.json > <scratchpad>/build-<slug>.log 2>&1   # run_in_background
```
- Kết quả: `public/<slug>/voice.wav` và `timeline.json` (mốc từng beat + từng cụm phụ đề).
- Thời gian: khoảng 5–15 phút mỗi video. Lâu hơn nếu nhiều kịch bản cùng xếp hàng, nên chạy nối tiếp nhau trong một lệnh.
- **KIỂM TRA NUỐT CHỮ** (bắt buộc, vì công cụ không tự báo). In chữ Whisper nghe được của bản đã chọn rồi so với kịch bản:
  ```bash
  for f in $(ls -t cache/<slug>/tts/*.words.json); do python3 -c "import json;print(' '.join(x['w'] for x in json.load(open('$f'))))"; done
  ```
  - Cảnh báo "nghe chưa rõ: một, nghìn, chín…" thường chỉ vì Whisper ghi số bằng chữ số. Có thể bỏ qua nếu bản ghi đủ ý.
  - **Thiếu một cụm quan trọng:** tách beat ngắn hơn, đổi `seed`, tăng `takes`, rồi chạy lại. Các beat đã có trong cache không bị đọc lại.
  - **Thiếu vài chữ phụ** mà ý vẫn đủ: sửa `sub` cho khớp với lời thật rồi chạy lại `build.py`. Cách này chỉ căn lại phụ đề, gần như tức thì.
- In danh sách cụm phụ đề (`timeline.json → cues`) để chọn chuỗi cho `T.cue("…")`. `T.cue(s, after)` tìm cụm phụ đề ĐẦU TIÊN có chứa `s` sau mốc `after`. Nếu một cụm từ bị tách ra hai dòng phụ đề thì không tìm thấy, nên chọn một hoặc hai từ nằm gọn trong một dòng.

### 4. Dữ liệu bản đồ (nếu video có bản đồ)
Nguồn Natural Earth 10m đã lưu sẵn ở `data/natural-earth/`.
- **Vùng bất kỳ, chỉ đất liền** (dùng `RegionMap` / `WorldMap`):
  `python3 tools/geo_world.py data/natural-earth/ne_10m_land.geojson <tên> <lon0> <lon1> <lat_ref> <y_ref> tên=lon,lat …`
- **Theo từng nước** (dùng `CountryMap`, để tô màu từng nước):
  `GEO_TOL=1.3 python3 tools/geo_countries.py data/natural-earth/ne_10m_admin_0_countries.geojson <tên> <lon0> <lon1> <width> <lat_ref> <y_ref> MÃ,MÃ,…`
  - Mã là ADM0_A3. Lưu ý Nam Sudan là `SDS`, Somaliland là `SOL`.
  - Có sẵn `public/geo/world.json` (thế giới rộng 2160px, xem toàn cảnh với camera `{x:1080,y:1040,s:0.5}`, có hơn 90 nước).
  - Muốn file nhẹ hơn thì tăng `GEO_TOL`.
- Các bản đồ có sẵn: `vn.json`, `atlantic.json`, `world.json`, `eurasia.json`, `med.json`, `alexander.json`, `europe.json`.
- **Giữ phần `land` dưới khoảng 1 MB.** Đường bờ biển càng chi tiết thì render càng chậm.
- Lãnh thổ lịch sử vẽ bằng polygon theo (lon, lat), cắt theo đất liền (`RegionMap` với `poly`, và `reveal` để lộ dần, ví dụ vòng tròn răng cưa lan ra). Ghi "ranh giới vẽ xấp xỉ" ở dòng nguồn.

### 5. Dựng cảnh `src/videos/<TenVideo>.tsx`
**Sao chép khung từ video mẫu gần nhất** rồi sửa, thay vì viết từ đầu:

| Kiểu video | File mẫu |
|---|---|
| Giải thích đời thường bằng sân khấu (chợ, hòn đảo, cây xăng) | `InTien.tsx`, `GiaXang.tsx`, `UsdDeHieu.tsx` |
| Bản đồ thế giới tô màu theo nước, có thời gian | `DeQuocAnh.tsx`, `TrungQuoc.tsx`, `Usd.tsx`, `HaLan.tsx` |
| Bản đồ vùng, lãnh thổ lan rộng | `ThanhCatTuHan.tsx`, `LaMa.tsx`, `Alexander.tsx` |
| Tông tối, nghiêm túc | `PhatXitDuc.tsx` |
| Nhân vật + bản đồ cổ | `Columbus.tsx` |

Mẫu khung ở `startup/skills/motion-video/template.tsx`.

**Quy tắc bắt buộc**
- **Mốc thời gian:** chỉ lấy từ `T.start("beat")`, `T.end(...)`, `T.cue("chữ", after)`. Không gõ cứng số giây.
- **Hook của React** (`usePop`, `useTime`) không được gọi trong điều kiện. Trong điều kiện dùng hàm `pop(t, at)` thuần, có trong mọi file mẫu.
- **Thumbnail ở khung đầu:** đặt `<Thumbnail …/>` (`lib/thumb.tsx`) cuối cùng, và `const thumb = t < THUMB_UNTIL`. Trong lúc `thumb`:
  - camera và trạng thái phải ở dạng toàn cảnh, đã tô màu xong;
  - ẩn `Captions` và chữ của cảnh mở đầu;
  - nhân vật của cảnh đầu có thể dùng `at={thumb ? -1 : tHook}`;
  - kiểm tra bằng `--frame=0`.
  - Thumbnail gồm: kicker đỏ, tiêu đề vàng thật to (tối đa khoảng 10 ký tự ở cỡ 160; dài hơn thì giảm `titleSize`), phụ đề 2 dòng (`\n`), nhân vật hoặc đồ vật chính (`hero`), và một nhãn nhấn (`badge`).
- **Vùng bố cục** (khung 1080x1920):

  | Vùng | Vị trí (y) |
  |---|---|
  | Băng rôn (`Ribbon`) | ~96 |
  | Tiêu đề / số lớn (`BigText` 150–330, hoặc `Head`/`Step` 120–360) | 100–360 |
  | Hình chính | 450–1300 |
  | Chân nhân vật | ≈1335 |
  | Phụ đề (`Captions`) | 1408–1560, **không đặt gì quan trọng ở đây** |
  | Dòng nguồn (cỡ chữ 19, hiện ở cuối video) | 1580–1600 |
- **Nhịp hình (ngắt nhịp quen thuộc):** cứ khoảng 2–4 giây phải có một thay đổi thị giác: camera di chuyển hoặc zoom, con số bật lên, đồ vật xuất hiện, nhân vật đổi biểu cảm, hoặc kèm `Sfx`. Không để một khung đứng yên quá 4 giây. Ở beat chậm hoặc điểm lật (mục 7 của checklist) thì cố ý giữ hình tĩnh hơn một chút rồi "bùng" ở con số chốt (`BigText` + `boom`/`ting`), để tạo tương phản.
- **Beat nhắc lại hook** cần một hình nhận diện lại được cảnh mở đầu (cùng đồ vật hoặc con số của hook), để người xem thấy sợi chỉ xuyên suốt.
- **Chuyển cảnh** bằng `<CircleWipe at until>`. Bản đồ là lớp nền, các sân khấu toàn màn hình là lớp phủ.
- **Hiệu ứng âm thanh** bằng `<Sfx at src volume>`. Có sẵn trong `public/sfx/`: ting, pop, boom, crash, drum, whoosh, whistle, gallop, twang, wind. Chưa có nhạc nền; nếu người dùng gửi file nhạc thì thêm `<Audio volume≈0.12>`.
- Chữ trong SVG luôn có viền (`stroke={C.ink} paintOrder="stroke"`). Không dùng emoji vì font không có.
- **Dòng nguồn** ở cuối video ghi các nguồn đã tra.

**Thư viện có sẵn (`src/lib/`)**
- `kit`: `C` (bảng màu), `T`/`makeT`, `kf`, `lerpCam`, `toScreen`, `Ribbon`, `BigText`, `SmallCaps`, `Captions`, `PlaceLabel`, `Paper`, `usePop`, `fmt`.
- `people`: `Person` + `LOOKS`. Gồm columbus, king, queen, sailor1–3, taino1–3, elizabeth, redcoat, sepoy, merchant, worker, genghis, temujin, hoelun, warrior1–2, trader, legionary, militia, senator, gaul, greek, egyptian, carthaginian, dutchman, dutchwoman, alexander, alexanderPersian, phalangite, darius, persianwoman, veteran, jobless, joblessW, brownshirt. Mỗi nhân vật đổi được biểu cảm và góc tay. Đồ vật: `Sticker`, `Ship`, `Waves`, `CoinBag`, `Palm`, `ExpeditionFlag`.
  - Thêm nhân vật mới: thêm một mục vào `LOOKS`; thêm mũ hoặc tóc mới trong `Person`.
- `stages`: `Palace`, `Deck`, `Beach`, `Bubble`, `CircleWipe`.
- `industry`: `StormSea`, `FrontWaves`, `Smoke`, `Factory`, `Train`, `SteamShip`, `Cannon`, `Gear`, `TeaChest`, `SpiceSack`, `SunIcon`, `EicFlag`, `IconCard`.
- `mongol`: `Horse`, `Rider` (cung, bắn ngược), `Camel`, `Ger`, `NineTailBanner`, `Wall` (sụp đổ), `Tree`, `Moon`, `Steppe`, `SpeedLines`.
- `rome`: `Galley` (có cầu đổ bộ corvus), `Scutum`, `RoundShield`, `CalmSea`, `Scales`, `Arch`, `LatinABC`.
- `dutch`: `Windmill`, `Lowland`, `Fluyt`, `VocLogo`, `ShareCert`, `Chest`, `Amsterdam`, `StockChart`, `Nutmeg`, `Clove`, `Skull`, `StormCloud`.
- `greek`: `GreekTemple`, `Battlefield`, `TacticBoard`, `Block`, `SweepArrow`, `Heart`.
- `money`: `DollarBill`, `GoldBar`, `OilBarrel`, `Tanker`, `PrintingPress`, `Bond`, `Chain`, `Shield`, `CoinBadge`, `Pie`.
- `market`: `Note` (tiền các nước), `Stall`, `GasPump`, `Car`, `RiceSack`, `Phone`, `Steel`, `PriceTag`, `Vault`, `MarketBg`.
- `econ`: `Bread`, `PriceBoard`, `Truck`, `Tractor`, `FishBoat`, `Fertilizer`, `Bottle`, `Rocket`, `Feather`, `Thermo`, `Piggy`, `ContainerShip`, `Shirt`, `PartIcon`, `Mini`, `BigNote`.
- `weimar`: `Reichstag` (có lửa), `Ruins`, `Treaty`, `Dagger`, `MarkNote`, `Wheelbarrow`, `Padlock`, `Loudspeaker`, `Bars`, `DarkStage`, `RedBanner`.
- `worldmap`: `WorldMap`, `CountryMap` (fills + clip), `RegionMap` (poly + reveal), `projector`.
- `globe`: `Globe` (quả địa cầu xoay, d3-geo), `prepareGlobe`.
- `thumb`: `Thumbnail`, `THUMB_UNTIL`.
- `scene`: helpers dùng chung, nên import thay vì chép lại.
  - `timing(TL)` trả về `{T, cueOr}`. `cueOr(chữ, beat, off)` là mốc dự phòng: không tìm thấy phụ đề thì lấy đầu beat + `off`, nên render không bao giờ lỗi. Dùng cho chế độ nhanh.
  - Kèm theo: `pop`, `idle`, `Sfx`, `Svg`, `Head`, `Stand`, `Sources`.
- `series`: `Rat`, `Delta` (đồng bằng sông, ruộng lúa), `Stakes` (cọc Bạch Đằng), `Fire`, `Snow`.
- `china`: `ChinaMap` (tự ghi chú QĐ. Hoàng Sa, Trường Sa thuộc Việt Nam), `CityDot`, `CHINA_FULL`, `cityCam`, `cproj`, `Skyline`, `SmallTown`, `HillCity`, `TrainBuilding`, `Groundwater`, `Tap`, `Cloud`. Dữ liệu ở `public/geo/china.json`.

### 6. Đăng ký trong `src/Root.tsx`
Thêm `import` component, `import` `timeline.json` và một `<Composition id="<slug>" … durationInFrames={Math.ceil(tl.duration*30)} fps={30} width={1080} height={1920}/>`.
**Chỉ đăng ký khi `public/<slug>/timeline.json` đã tồn tại**, nếu không mọi lệnh render khác sẽ lỗi. Sau đó chạy `npx tsc --noEmit`.

### 7. Soát bằng ảnh trích khung hình (bắt buộc trước khi render)
```bash
D=<scratchpad>/<slug>; mkdir -p $D
for s in 0 2 5 …; do f=$(python3 -c "print(int($s*30))"); npx remotion still src/index.ts <slug> $D/f$(printf %05d $f).png --frame=$f --scale=0.4 --log=error; done
FF=$(ls ~/Library/Application\ Support/OmniVoice/media_tools/*/darwin_arm64/ffmpeg | head -1)
"$FF" -y -loglevel error -pattern_type glob -i "$D/f*.png" -vf "scale=270:480,tile=6x3" $D/sheet.png
```
- Đọc `sheet.png` để soát. Chọn 12–18 khung hình rải đều theo từng cảnh, luôn có khung 0.
- Tìm các lỗi: chữ hoặc vật đè lên phụ đề, nhãn chồng lên nhau, vật quá nhỏ, thumbnail bị lộ đồ vật của cảnh phía sau.
- Ảnh ghép nhỏ dễ nhìn nhầm (từng tưởng đất và biển bị đảo màu), nên mở riêng một khung ở độ phân giải đầy đủ để chắc chắn trước khi kết luận.

### 8. Render
```bash
npx remotion render src/index.ts <slug> out/<slug>.mp4 --log=error   # run_in_background
```
- Thời gian: khoảng 1 phút nếu chỉ có sân khấu, 4–7 phút nếu có bản đồ thế giới.
- Kiểm tra thời lượng bằng `ffprobe` (cùng thư mục với ffmpeg), rồi `open out/<slug>.mp4`.
- Muốn tăng tốc file đã render (ví dụ 1.2x): `ffmpeg -filter_complex "[0:v]setpts=PTS/1.2,fps=30[v];[0:a]atempo=1.2[a]"`. Nên ưu tiên đặt tốc độ đọc ngay trong script.

### 8b. Đưa vào series (BẮT BUỘC, ngay sau khi render)
Video chưa vào series thì việc chưa xong, kể cả khi làm qua bot Discord. Quy tắc đầy đủ ở `startup/CLAUDE.md`. Tóm tắt:
1. Chọn series trong `upload/series-*/`, không thuộc series nào thì dùng `upload/video-le/`.
2. `ln -f ../../out/<slug>.mp4 upload/<series>/NN-<slug>.mp4`. Render lại video đã có trong series cũng phải `ln -f` lại.
3. Thêm mục vào `videos.json` của series, theo định dạng mục ở mục "Đăng lên YouTube / Facebook". Riêng `series-moi-ngay-1-nguyen-tac` chỉ link mp4.
4. Chạy `python3 tools/series_check.py <slug>`, phải ra `✓`.

Chỉ bỏ qua bước này khi người dùng nói rõ để ngoài series. Khi đó ghi slug vào `upload/_ngoai-series.txt`.

### 9. Báo cáo cho người dùng (tiếng Việt, ngắn gọn)
- Đường dẫn file và thời lượng.
- Tóm tắt các cảnh, mô tả cả thumbnail.
- **Những chỗ đã sửa so với kịch bản**, kèm lý do, gồm cả sửa theo checklist giữ chân (ví dụ: "thêm beat nhắc lại hook ở giây 25", "cắt câu đệm").
- Lưu ý: số liệu chưa tra được, chỗ giọng đọc có vấn đề, việc chưa có nhạc nền.
- Danh sách **Nguồn** dạng link markdown, lấy từ các lần WebSearch.
- **Series:** video đã vào series nào, tập số mấy (xem bước 8b).


---

## Chế độ nhanh (người dùng nói "bỏ qua bước kiểm tra")
Đặt `"takes": 1` trong script: mỗi câu chỉ đọc một bản, không cho Whisper chấm để chọn bản tốt nhất. Whisper vẫn chạy một lần mỗi câu để lấy mốc phụ đề. Bỏ bước 3b (soát nuốt chữ) và bước 7 (ảnh trích khung hình), dùng `cueOr` cho mọi mốc phụ đề, rồi render thẳng. Thời gian khoảng 8 phút cho 1 video, 16–17 phút cho 3–4 video.
- **Chạy nối nhiều lệnh trong nền:** bọc bằng `bash -c '…'`. Zsh không tự tách chuỗi `set -- $spec`, nên vòng lặp sẽ chờ mãi.
- **Không `kill` khi chưa chắc tiến trình đó là gì.** Có lần đã lỡ dừng nhầm vòng lặp đọc giọng.

## Đăng lên YouTube / Facebook
- Tạo `motion-video/upload/<series>/`: hard link các file mp4 (`ln -f ../../out/<slug>.mp4 NN-<slug>.mp4`) và `videos.json`.
- Mỗi mục trong `videos.json`: `slug`, `file`, `title` (có "Tập N", `#shorts`), `description` (có câu nhắc tập sau và nguồn), `hashtags`, `fb_description` (**<400 ký tự, ≤3 hashtag**, theo đề xuất của Facebook).
- Người dùng tự đăng bằng extension `video-tam-linh/upload-helper/extension`: **Chọn thư mục** → **Nhập danh sách .json** → mở YouTube Studio hoặc Facebook → **Bắt đầu** / **Đăng hàng loạt**.
- Không viết công cụ đăng mới.

## Chi phí và mẹo
- **Phần tốn lượt Claude nhất** là viết file TSX (400–700 dòng) và xem ảnh trích khung hình. Để giảm, hãy sao chép video mẫu gần nhất và dùng lại thư viện.
- **Đọc giọng và render** chạy trên máy người dùng, không tốn tiền, chỉ tốn thời gian.
- **Làm nhiều video một lúc:**
  - Viết hết các script trước, rồi chạy `build.py` nối tiếp nhau trong một lệnh nền.
  - Dựng TSX trong lúc chờ giọng đọc.
  - Đăng ký Root cho từng video khi timeline của nó đã có.
