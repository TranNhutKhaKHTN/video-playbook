---
name: story-video
model: sonnet
description: Làm video KỂ CHUYỆN 2.5D (truyện ma, truyện tâm linh, "chuyện làng") khung 16:9 dài 2–3 phút. Nhân vật sticker đầu vuông viền trắng, nền nhiều lớp có thị sai và camera đẩy, ma trong mờ / ma nước / ma lai, thẻ minh hoạ phẳng, cú hù (rung + chớp + boom), giọng VoiceStudio, phụ đề đồng bộ, thumbnail ở khung đầu. Dựng bằng CẤU HÌNH (mỗi cảnh 1–3 dòng) trên motion-video/src/lib/langStory.tsx. Dùng khi người dùng nhờ "làm video truyện ma", "kể chuyện tâm linh", "làm truyện về ma X", "làm video giống Bến Đá / Vòng chỉ đỏ / Sổ nợ", "video chuyện làng 2D", hoặc gửi link video hoạt hình kể chuyện và muốn làm tương tự.
---

# Video kể chuyện 2.5D (dự án `motion-video/`)

Dự án: `/Users/droppii/Documents/startup/motion-video` (Remotion 4). Luôn giao tiếp bằng **tiếng Việt**.
Mẫu đã làm: `src/videos/VongChiDo.tsx` (ma lai), `BenDa.tsx` (ma da), `SoNoCuaOng.tsx` (chuyện làng cảm động).
Kênh đích: "Coi Vô Hình" (YouTube, **tiếng Việt**; tiêu đề tiếng Anh trên kênh là do YouTube tự dịch).

Chạy mọi lệnh dài (đọc giọng, render) ở **chế độ nền**; chờ thông báo, không poll.

## Mặc định đã chốt (không hỏi lại trừ khi người dùng đổi)
- Khung **16:9 (1920x1080)**, dài **2,5–3 phút** (~50–58 câu).
- Giọng series tâm linh **`21c5900a`** ("Giọng 49 ngày"), `speed: 1.0`, `gap: 0.4`. (Truyện cảm động kiểu "Sổ nợ" từng dùng `196284c3` tốc độ 0.92.)
- **Làm nhanh**: `takes: 1`, chỉ soát **1 ảnh ghép khung hình** trước khi render (người dùng xác nhận cách này).
- Thumbnail font mới **Anton** cho mọi video mới: `anton: true, kicker: "TRUYỆN MA"` (video cũ Bến Đá / Sổ nợ giữ font cũ — người dùng tự sửa).
- Truyện ma: `horror: true` (giảm bão hoà, tối hơn), đêm dùng `tod: "eerie"` (xanh đen ngả lục) hoặc `"night"`.

## Tool web "Story Studio" (tự làm không cần Claude điều phối)
`bash tools/story-studio/start.sh` → http://127.0.0.1:3920. Dán kịch bản → AI (`claude -p`) tách nhân vật / bối cảnh / phân cảnh → người dùng duyệt, chỉnh, xem ảnh trước → "Tạo video" (build.py + render composition chung `story-tool` qua `--props`). Dự án lưu ở `studio/<slug>/project.json`; sửa thêm bằng tay thì sửa file đó rồi bấm tạo lại. Chi tiết: `tools/story-studio/README.md`. Khi người dùng muốn làm thủ công/tinh chỉnh sâu thì vẫn theo các bước dưới.

## Bước 0 — Kịch bản (bắt buộc duyệt trước khi đọc giọng)
1. Tra nhanh tín ngưỡng bằng WebSearch (1–2 lượt) để mô tả đúng dân gian.
2. Viết truyện **mới, tự sáng tác** (không chép truyện/nhân vật của kênh khác). Trình bày theo phần có mốc thời gian + đánh dấu **[Hook] / [Mô tả] / [Vòng lặp mở] / [Cú lật] / [Cú hù] / [Kết]**, rồi `AskUserQuestion`: duyệt / sửa.
3. Công thức truyện ma đã chạy tốt:
   - **Hook 1–2 câu** đặt sẵn hình ảnh rợn nhất ("Ba ngày sau, nó đứng ngoài cửa sổ gọi tôi ra sông tắm").
   - **Mô tả con ma cho hấp dẫn** (4–10 câu): dấu hiệu nhận biết, cách nó hoạt động, điểm yếu → các chi tiết này phải được DÙNG LẠI ở cú lật/kết.
   - Nhân vật kể ngôi thứ nhất ("tôi"), 1 người được bảo vệ (bà ngoại…), 1 người bị hại/thay thế.
   - **Tên nhân vật nghiêm túc**: KHÔNG dùng tên nghe như truyện hài (Tèo, Tí, Bin…). Dùng tên mộc (Khang, Thắng, Quyên, ông Khiêm, bà Thìn…) hoặc gọi theo vai (bố, mẹ, chú, ông trưởng xóm).
   - **Nghi oan → lật**: người bị cả làng nghi là vô tội, thủ phạm là người không ai ngờ.
   - **2–3 cú hù**, mỗi cú có câu ngắn + quãng lặng trước (`pause` 0.8–1.1).
   - **Kết vòng**: chi tiết dấu hiệu ở phần mô tả xuất hiện lại trên người thân ("quanh cổ nó… có một vòng đỏ").
   - **Góp ý của người dùng (12/2026, sau bản "Bát cháo" bị chê nhạt):**
     - Phần mô tả con ma phải RỢN bằng hình ảnh cơ thể (da khô nứt, bụng trống, cổ lỗ kim, hốc mắt đen, ăn hoá lửa) như video ma lai; KHÔNG kể phong tục khô khan (cúng gì, bày đâu).
     - Mô tả gọn **4–6 câu**, mỗi câu nối nhân quả câu trước (là ai → trông thế nào → vì sao nguy hiểm → luật lệ → hậu quả), rồi vào truyện ngay.
     - Cần một **tuyến cảm động** có cao trào: nhân vật bị nghi/bị xa lánh (vd đứa trẻ mồ côi) hoá ra bảo vệ gia đình và hy sinh ("cuối cùng nó không qua khỏi").
     - "Tôi" phải chứng kiến/hành động trực tiếp; bí mật lộ ra qua cảnh, không qua đọc thư.
     - Kết mở bằng **chính dấu hiệu rợn đã gài ở đầu** xuất hiện lại trên người thân (vd nụ cười toác mang tai của Quyên khi quay lại).
     - Hình con ma phải đáng sợ ngang ma lai: quầng sáng, tóc rũ, mắt đỏ/hốc đen, dáng gập, chuyển động giật — không vẽ kiểu dễ thương.
4. **Nhạy cảm**: tránh **ma gà, ma Hời**; không gắn ma lai/ma gà với dân tộc cụ thể (từng gây án oan thật) — đặt ở "làng chân núi" hư cấu. Không bạo lực/gore quá mức (ruột ma lai vẽ hoạt hình là ổn). **Không nhân bản giọng người thật** (kể cả "chỉ để test"). Mô tả khi đăng ghi *"Truyện hư cấu dựa trên tín ngưỡng dân gian"*.

## Bước 1 — `scripts/<slug>.json` (mẫu: `script-template.json` trong skill này)
- `text` = lời đọc: số viết bằng chữ, `"..."` để ngắt hơi/gây hồi hộp, `[sigh]` = thở dài (giọng OmniVoice hiểu; dùng 2–3 lần/video).
- `sub` = phụ đề sạch (không `...`, không `[sigh]`, số bằng chữ số, lời thoại trong ngoặc kép).
- `pause` riêng cho câu trước cú hù / điểm lật; `no_break` cho tên riêng và cụm không được ngắt dòng.
- Viết nhanh bằng 1 đoạn Python: mỗi dòng `text|sub`, dict `slow = {số câu: pause}`, sinh id `b01…bNN` (xem các lần trước trong `scripts/ben-da.json`, `vong-chi-do.json`).

## Bước 2 — Đọc giọng
```bash
curl -s 127.0.0.1:3900/health    # tắt/treo → khởi động lại:
cd ../VoiceStudio && nohup uv run --no-sync uvicorn main:app --app-dir backend --host 127.0.0.1 --port 3900 > <scratchpad>/voicestudio.log 2>&1 &
cd motion-video && python3 tools/build.py scripts/<slug>.json > <scratchpad>/build-<slug>.log 2>&1   # run_in_background
```
- ~54 câu mất 15–25 phút. Lỗi `HTTP 500` giữa chừng = VoiceStudio treo → khởi động lại rồi chạy lại build (câu đã đọc nằm trong cache).
- Trong lúc chờ: viết file cảnh (Bước 3).

## Bước 3 — `src/videos/<Ten>.tsx` (mẫu: `template.tsx` trong skill này)
```ts
export const Ten = makeStory(timeline as Timeline, "<slug>", S, { anton: true, kicker: "TRUYỆN MA", title: "DÒNG 1\nDÒNG 2", subtitle: "…\n…", horror: true, musicFile: "<thư mục khác>/music.mp3", music: 0.15 });
```
Mỗi câu (beat) = 1 cảnh `{ b: "b07", set, tod, cam, a: [...], … }`, cắt cứng ở đầu câu. Tham chiếu đầy đủ:

**Cảnh (`SceneCfg`)**
| Trường | Ý nghĩa |
|---|---|
| `set` | `ngo` (đầu ngõ: cây cau x 420, cổng giữa, nhà phải; `gateOpen`) · `forest` (bìa rừng nhiều lớp cây + bụi rậm) · `river` (bến sông, gốc gạo, bậc đá, mép nước y=860) · `bridge` (cầu tre vào sương) · `house` · `road` (đường làng + cổng) · `shop` (tạp hoá) · `room` (trong nhà, đèn dầu) · `peek` (nhìn qua khe cửa, cây chuối) · `kitchen` (gian bếp: kiềng nồi, chum nước, xó tối + cột bên phải x≈1420–1920) · `card` (thẻ phẳng) · `black` |
| `tod` | `dusk` · `noon` · `grey` (rạng sáng/âm u) · `overcast` · `night` · `eerie` |
| `cam` | `[z0, z1, fx?, fy?]` zoom z0→z1; điểm (fx, fy) **đứng yên trên màn hình**. Toàn thân: **fy ≈ 820–840**. Cận mặt: đặt (fx, fy) = **đúng toạ độ khuôn mặt** (người lớn s 1.3: mặt ≈ y_chân − 280; trẻ con s 1: ≈ y_chân − 200), nếu không mặt bị đẩy xuống phụ đề. Nhân vật ở mép phải/trái thì cận mặt vẫn nằm ở mép |
| `a` | danh sách nhân vật (bảng dưới) |
| `line` | số hồn ma mờ đứng thành hàng (cảnh cầu) |
| `fog`, `dim` | sương (0–0.6), làm tối (0–0.4) |
| `scare` | mốc 0–1 trong cảnh: rung khung + chớp trắng + `boom` |
| `ml`, `mlTurn`, `mlSnag` | ma lai bay `[x0,y0,x1,y1,scale]`; quay từ sau ra trước `[0,1]`; vướng gai tại mốc |
| `bed` | `{x:960, y:920, mode: "sleep"|"cover"|"headless"|"dead", pull?: [0,0.5]}` |
| `thorns` | `"full"|"half"` cành gai (cửa sổ phòng / mái nhà `house`) |
| `winGhost` | bóng đen đứng ngoài cửa sổ (`room`) |
| `gap` | độ mở khe cửa `[từ, đến]` (`peek`) |
| `bier`, `cat`, `flicker` | phản + xác `{x:860,y:760,mode:"lie"\|"noknife"\|"slid"\|"sit"\|"hug"}` · mèo mun `[x0,y0,x1,y1,scale,leap(0/1)]` · đèn dầu chao đảo |
| `nails`, `wisp`, `fire` | số đinh trên cột xó bếp (0–3) · đốm sáng trong xó (0–1) · lửa + khói phủ cảnh (0–1) |
| `eyes` | mắt hổ xanh chớp chậm `[x, y, cỡ?, mốc hiện?]` (forest/room/kitchen) |
| `nga` | ngạ quỷ lớn `[{x,y,s,fire?:[p0,p1],reach?,f?}]` (dùng cận: body `cam [1.25,1.35,960,300]` với y 1000 s 1.45; mặt+lửa `[1.4,1.5,1000,-200]`) · `crowdDx`, `crowdFade` (đám cô hồn trôi/tan) · `sepia` (hồi tưởng) · opts `thumbScene` (cảnh riêng cho thumbnail) · set `choi` (chòi rách) · card `bowlhand` · expr `grin` (cười toác mang tai) · look `hieu` (rag) |
| `bowls`, `mam`, `crowd` | bát `[x,y,"full"|"empty"|"chip"|"huong"]` · mâm cúng `[x,y]` · số bóng cô hồn gầy cầm bát (5–12) |
| `backDoor` | cửa sau mở ra rừng tối (`room`), người đứng ở cửa: x 1490, y 880, s 1.2, `e: "back"` |
| `steam`, `whisper`, `basket` | hơi "xèo" tại mốc · chữ xì xào bay lên · thúng đặt dưới đất |
| `card` + `text` | `egg · book · items · thin · page (xé đôi) · first (viết dần) · last (chữ run) · blank (sổ bị xé) · river (trang trôi) · ankle (5 vết bầm) · steps (dép trên bậc đá) · prints (dấu chân ướt) · hand (tay trồi khỏi nước) · salt (gạo muối) · bigtext (chữ rung, mỗi dòng 1 cụm) · neck (vòng chỉ đỏ) · scar (vết bỏng) · thumb (ngón cái co quắp) · broom (chổi vụt 1-2-3) · knife (dao rơi CẠCH) · anklet (vòng bạc lục lạc) · nails (3 đinh đóng)` |

**Nhân vật (`ActorCfg`)**
| Trường | Ý nghĩa |
|---|---|
| `k` | look trong `LK` (`src/lib/bong.tsx`): `boy girl son man bo ong ba lanh me chi may hai tu lan w1 w2 w3 m2 ly thay conGai ongXac chiMa (bé gái ma, vòng lục lạc) teoMa binMa` |
| `x, y, s` | vị trí chân, cỡ (người lớn toàn thân 1.15–1.4, chân y 880–940) |
| `e` | `dot calm smile sad side cry smug white (trợn trắng) closed (nhắm) hollow (hốc mắt đen) back (quay lưng)` |
| `talk` | `true` = mấp máy miệng suốt câu; số 0–1 = mấp máy nhẹ |
| `ar, al` | góc tay phải/trái (độ). Giơ tay 120–170, bịt tai `ar:165, al:-165` |
| `hold` | `book open lamp basket sack incense baby` |
| `walk` | **`[x đích, y đích?, cỡ đích?]`** xuất phát từ (x,y,s) — đừng nhầm thành `[x đầu, x cuối]` |
| `bridge` | `[u0, u1]` đi trên cầu (0 = chân cầu, 1 = trong sương) |
| `ghost` | độ mờ 0.4–0.65 (hồn ma, không có bóng) |
| `wl`, `sink`, `drip` | mép nước (cắt thân dưới), chìm dần `[0,160]`, nước nhỏ giọt từ tóc |
| `fade`, `in`, `bow`, `f` | mờ dần `[p0,p1]`, xuất hiện tại mốc, cúi đầu (độ), lật ngang |

Thêm nhân vật: thêm 1 dòng vào `LK` (`robe, robeDark, hat: khan|non|chop|bob|bun|short|wet, hatC, skin?, beard?, mus?, fat?, kid?, stripe?, scarf?, anklet?`). `ting` trong `makeStory` (danh sách beat) dùng làm tiếng chuông/lục lạc.
Thêm bối cảnh/đạo cụ/thẻ mới: viết trong `src/lib/langStory.tsx` (khối "truyện ma" / "ma lai"), giữ tương thích các video cũ.

## Bước 4 — Đăng ký, soát nhanh, render
1. Khi `public/<slug>/timeline.json` đã có: thêm `import` + `<Composition id="<slug>" … width={1920} height={1080} />` vào `src/Root.tsx` (dùng Python replace chèn trước dòng `<Composition id="minh-cast"`), rồi `npx tsc --noEmit`.
2. Copy nhạc: dùng nhạc series có sẵn qua `musicFile` (vd `ma-da/music.mp3`, `tl-19-mac-do-do-di-dam-tang/music.mp3`).
3. **Ảnh ghép soát nhanh** (~20 khung, mỗi khung ở 70% một câu):
```bash
D=<scratchpad>/<slug>; mkdir -p $D   # thư mục mới, KHÔNG dùng rm -f $D/*.png (bị chặn)
F=$(python3 -c "import json;d=json.load(open('public/<slug>/timeline.json'));B={b['id']:b for b in d['beats']};print(' '.join(str(int((B[i]['start']+B[i]['dur']*0.7)*30)) for i in ['b01','b05',…]))")
for f in 0 $(echo $F); do npx remotion still src/index.ts <slug> $D/f$(printf %05d $f).png --frame=$f --scale=0.25 --log=error; done
FF=$(ls ~/Library/Application\ Support/OmniVoice/media_tools/*/darwin_arm64/ffmpeg | head -1)
"$FF" -y -loglevel error -pattern_type glob -i "$D/f*.png" -vf "scale=384:216,tile=4x6" $D/sheet.png
```
   Lỗi hay gặp: nhân vật lọt xuống dòng phụ đề (sửa `fy`), người dưới nước quá nhỏ (`s` 0.75–0.85, `y` ≈ wl+90), chữ thẻ chồng nhau, nhãn thumbnail đè dấu tiếng Việt, nhân vật đi ra ngoài khung (sai cú pháp `walk`).
4. Render (~20–25 phút cho 3 phút video):
```bash
npx remotion render src/index.ts <slug> out/<slug>.mp4 --timeout=120000 --log=error && npx remotion still src/index.ts <slug> out/<slug>-thumb.png --frame=0 --log=error   # run_in_background
```
   Kiểm tra bằng `ffprobe` (cùng thư mục ffmpeg), rồi `open out/<slug>.mp4`.
   Lỗi `Timeout (30000ms) exceeded rendering the component at frame N`: thường do máy quá tải, không phải lỗi cảnh. Thử `remotion still --frame=N` (nếu ra ảnh nhanh là tạm thời) rồi render lại với `--timeout=120000`.

## Bước 4b — Đưa vào series (BẮT BUỘC sau mỗi lần render, kể cả qua bot Discord)
Quy tắc chung ở `startup/CLAUDE.md`. Chỉ bỏ qua khi người dùng nói rõ để ngoài series; khi đó ghi slug vào `motion-video/upload/_ngoai-series.txt`. Làm xong chạy `python3 tools/series_check.py <slug>`, phải ra `✓`.
Thư mục chung các series: `motion-video/upload/series-*/`. Truyện nằm ở **`motion-video/upload/series-truyen-tam-linh/`**:
`ln -f ../../out/<slug>.mp4 NN-<ten>.mp4` (+ `NN-<ten>-thumb.png`), rồi thêm mục vào `videos.json` (`slug, file, thumbnail, title, description, hashtags, fb_description`). `fb_description` <400 ký tự, ≤3 hashtag.
Title ≤ 100 ký tự: `<Tiêu Đề Viết Hoa>: <hook> | Truyện Tâm Linh #ChuDe #TamLinh #TruyenMa` (#YTShorts chỉ cho video dọc). Mô tả: hook không lộ cú lật + dòng "⚠️ Truyện hư cấu dựa trên tín ngưỡng dân gian Việt Nam…" + lời mời theo dõi/bình luận + hashtag. Extension đăng không đọc `thumbnail` → nhắc người dùng tải ảnh bìa tay.

## Bước 5 — Báo cáo (tiếng Việt, ngắn)
Đường dẫn video + thumbnail, thời lượng, tóm tắt cảnh và cú hù, những gì chưa soát (chế độ nhanh), nhạc nền đang dùng tạm, gợi ý đăng: playlist riêng "Truyện tâm linh", 1 short dọc ~45 giây cắt từ hook + cú hù dẫn về bản dài, mô tả ghi truyện hư cấu.

## Khác
- **Camera giữ điểm (fx, fy) đứng yên trên màn hình**: muốn mặt nhân vật ở cao hơn khi cận, đặt fy THẤP HƠN mặt (vd trẻ con y 905 → fy ≈ 880 ở zoom 2). Đồ vật dưới đất cần cận thì đặt đồ cao lên (y ≈ 780) thay vì y 930.
- **Ổ đĩa đầy** (`ENOSPC`, máy chỉ còn vài trăm MB): xoá `node_modules/.cache/webpack` (4 GB+, tự sinh lại), rồi `npx remotion bundle src/index.ts --out-dir <scratchpad>/bundle` một lần và render/still từ thư mục bundle đó.
- Vòng lặp `for f in $F` trong zsh không tách chuỗi → bọc bằng `bash -c '…'`.
- **Khung dọc 9:16** (Shorts): `langStory` hiện chỉ vẽ khung ngang; mẫu dọc viết tay là `src/videos/CaiBongCuaBo.tsx` (dùng `Stage`/`Room`/`Card` trong file + `src/lib/bong.tsx`).
- **Phân tích video mẫu** người dùng gửi: tải bằng `../VoiceStudio/.venv/bin/yt-dlp`, ảnh ghép 3s/khung, chép lời qua `/v1/audio/transcriptions` (xem `yt-dub/CLAUDE.md`).
- Zsh không tách chuỗi trong `set -- $x` → viết vòng lặp phức tạp bằng Python.
- Đã làm: ma da (Bến Đá), ma lai (Vòng chỉ đỏ), quỷ nhập tràng (Ngón tay cái), ma xó (Tiếng lục lạc trong xó bếp), chuyện làng (Sổ nợ, Cái bóng của bố).
- Kịch bản sẵn chưa làm video: `scripts/ba-dem-cho-tru.json` (chó tru, Mực mù mắt trái + mũi đỏ; người dùng tạm gác).
- Ý tưởng chờ: ma trơi, ma dắt, cô hồn tháng Bảy. Đã làm: ma trành (`MaTranh.tsx`), cô hồn bản 1 (`BatChaoGocCau.tsx`, bị chê nhạt), **cô hồn bản tốt `ThangBeNgoaiCong.tsx`** (mẫu chuẩn: hook cú hù + mô tả ngạ quỷ rợn + tuyến cảm động hy sinh + kết mở).
- Góp ý người dùng về truyện: ít nhân vật (không thêm nhân vật phải giải thích), có 1 chi tiết riêng dễ nhớ (mũi đỏ, vòng lục lạc…), hook bắt đầu từ cảnh rợn nhất, mỗi đêm/mỗi lần một dấu hiệu "cho thấy" chứ không liệt kê.


## Ma trơi (MaTroi.tsx, "Đừng chạy")
Set `dong` (ruộng + bãi tha ma GRAVES) và `de` (mặt đê dưới trăng, `moon: true`). `swarm: {n, in?, dx?, ring?:[cx,cy,r], fade?, s?, face?}` = đàn ma trơi có mặt; `troi: [{x,y,s,in,to,face,fade}]` = đốm lẻ; `mo: [[x,y,s,dế]]` = mộ tiền cảnh (+ lồng dế); `wallSh: [{k,x,y,s,rot,in}]` = bóng trên vách (room); actor `noSh` (không bóng: ma ẩn), `shO` (độ đậm bóng); card `cage`; hold `cage`; look `lamT`, `thao`.
