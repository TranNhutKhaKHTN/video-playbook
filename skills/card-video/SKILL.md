---
name: card-video
model: sonnet
description: Làm video GIẢI THÍCH dạng thẻ canvas (Canvas Card V1, dọc 1080x1920) bằng CẤU HÌNH makeCardVideo, chạy Sonnet cho rẻ. Hai series - "Mỗi Ngày 1 Nguyên Tắc" (nguyên tắc sống, tài chính, năng suất; màu nhấn đỏ) và "Hiểu Đúng Về Tóc" (kiến thức tóc, gàu, dầu gội; màu nhấn xanh). Dùng khi người dùng nhờ "làm tập N mỗi ngày 1 nguyên tắc", "làm tiếp N tập nguyên tắc", "làm video nguyên tắc X", "làm tập tóc", "video hiểu đúng về tóc", "giải thích dạng thẻ canvas". Không dùng cho tâm linh, kinh tế đời thường, xây kênh, bản đồ hay truyện ma.
---

# Video thẻ canvas (Canvas Card V1) — dạng config

Dự án `/Users/droppii/Documents/startup/motion-video`. Luôn nói tiếng Việt. Lệnh dài bọc `caffeinate -i`.
Tài liệu config: `/Users/droppii/Documents/startup/skills/motion-video/card-config.md` (đọc 1 lần). Mẫu: `src/videos/TimeBlockingCfg.tsx`.

**Tiết kiệm token:** KHÔNG đọc `canvasCard.tsx`, `cardCfg.tsx`, `hair.tsx`, `Root.tsx`, file kế hoạch nguyên cả file. Dùng `grep`/`sed -n` lấy đúng dòng cần. Output lệnh gọn (`--log=error`, log ra file, chỉ `tail`).

| | Mỗi Ngày 1 Nguyên Tắc | Hiểu Đúng Về Tóc |
|---|---|---|
| Kế hoạch | `KE-HOACH-MOI-NGAY-1-NGUYEN-TAC.md` (khung 7 phần, kiểu kết xoay vòng, bảng tiến độ) | `KE-HOACH-100-HIEU-DUNG-VE-TOC.md` |
| Config | `theme: "red"` | `theme: "blue", layout: "toc"`, `note` = dòng nguồn + "Thông tin tham khảo, không thay thế bác sĩ." |
| `info.tag` | `MỖI NGÀY 1 NGUYÊN TẮC` | `HIỂU ĐÚNG VỀ TÓC` |
| Hình riêng | phần tử có sẵn + 1–3 `el` | phần tử tóc có sẵn (`hairhead bottle tophead follicle cycle haircross cuticle micelle ingredients shower cal7 scratchzoom microbe`) |
| Thư mục đăng | `upload/series-moi-ngay-1-nguyen-tac/` — chỉ mp4 + `thumbnails/`, **KHÔNG tạo videos.json** | `upload/series-hieu-dung-ve-toc/` — mp4 + `thumbnails/` + mục `videos.json` (có `thumbnail`, `pinned_comment`) |
| Title | — | `<Tiêu Đề Viết Hoa> \| Hiểu Đúng Về Tóc #ChuDe #ChamSocToc #YTShorts` (≤100 ký tự) |

## 0. Chế độ
Hỏi bằng `AskUserQuestion` "Có cần kiểm tra lỗi trước khi render không?" → **"Không, làm nhanh" (đặt đầu)** / "Có, kiểm tra kỹ". Chạy qua bot hoặc người dùng đã nói rõ thì khỏi hỏi, mặc định làm nhanh.

## 1. Kịch bản
- Lấy chủ đề / hook / kiểu kết từ dòng của tập trong kế hoạch (`grep -n "| 33 |" KE-HOACH-…`). 1–2 lượt WebSearch cho số liệu và nguồn.
- 45–75 giây (~150–220 chữ), 14–18 beat, mỗi beat < 20 chữ (câu liệt kê ≤ 8 chữ: giọng hay nuốt cụm sau dấu ":").
- Hook ≤ 2 giây, mở bằng "bạn" hoặc con số/thiệt hại, không mở bằng "Vì sao", không lộ đáp án. Một beat nhắc lại hook ở giữa. `"pause": 0.6–0.8` trước con số chốt / cuối mỗi phần lớn. Từ nối nhân quả ("Vì thế / Chính vì vậy / Nhưng").
- **Nguyên tắc:** khung 7 phần trong kế hoạch (hook → nó là gì → vì sao hay → cách làm → ví dụ có số → lưu ý + đặt cược → kết tương tác đúng kiểu xoay vòng).
- **Tóc:** hook 2 beat kiểu "Dừng ngay việc X!" / "Nếu không muốn Y" (lời hù phải đúng sự thật) → người đang làm hành động rồi cận cảnh → cơ chế → câu chuyển → nguyên nhân "Một, Hai, Ba" → lầm tưởng (đỏ) → cách làm "Một, Hai, Ba" → kết. Nói "giảm gàu, giảm gãy rụng", KHÔNG nói "chữa, mọc tóc".
- "Làm tiếp N tập" / "làm luôn" thì viết rồi làm; nếu không, trình bày bảng kịch bản và chờ duyệt.

## 2. Script `scripts/<slug>.json`
Kiểm tra slug chưa có (`ls scripts/<slug>.json public/<slug> 2>/dev/null`). Mẫu `scripts/time-blocking.json`:
```json
{"slug": "…", "title": "…", "voice": "196284c3", "speed": 1.2, "takes": 1, "gap": 0.2, "lead": 0.1, "tail": 2.5,
 "no_break": ["tên riêng", "20%"], "beats": [{"id": "hook", "text": "số viết bằng chữ", "sub": "số bằng chữ số", "pause": 0.1}]}
```
Id beat có nghĩa (`hook, hook2, intro, law, ex, warn, ask…`) vì dùng làm mốc trong config.

## 3. Đọc giọng
`curl -s 127.0.0.1:3900/health` (tắt thì bật theo `yt-dub/CLAUDE.md`), rồi:
`caffeinate -i python3 tools/build.py scripts/<slug>.json > <scratchpad>/build-<slug>.log 2>&1` (nhiều tập: nối tiếp trong một `bash -c '…'`). Trong lúc chờ, viết bước 4.

## 4. File config `src/videos/<Ten>.tsx`
- Sao chép tập config gần nhất cùng series (`ls -t src/videos/*.tsx | xargs grep -l makeCardVideo | head -3`).
- `info`: `source` ≤ ~25 ký tự, `line1` tên chủ đề, `line2` lợi ích (≤ ~24 ký tự/dòng), `idle` = câu dưới thumbnail.
- 5–7 cảnh, mỗi cảnh 1 phần kịch bản; cứ 2–4 giây có phần tử mới. Cảnh đầu = thumbnail (đủ hình so sánh / người đang làm hành động).
- Ưu tiên phần tử có sẵn. Chỉ viết `el` khi thật cần hình riêng (ngắn, 1–3 cái).
- Kết tương tác trong cảnh cuối bằng `txt` + `big`/`tile` + `chip` ("BÌNH LUẬN …", "BẤM CHIA SẺ…").

## 5. Đăng ký + kiểm tra
`python3 tools/register.py <slug> <Ten>` rồi `npx tsc --noEmit`.
Chế độ kỹ: 1 ảnh ghép ~12 khung (`npx remotion still … --scale=0.25`, ffmpeg `tile=4x3`), xem 1 lần, sửa 1 lần.

## 6. Render + thumbnail
```bash
caffeinate -i bash -c 'npx remotion render src/index.ts <slug> out/<slug>.mp4 --log=error && npx remotion still src/index.ts <slug> out/<slug>-thumb.png --frame=0 --log=error'
```
Thời lượng: `ffprobe` (cùng thư mục ffmpeg: `~/Library/Application Support/OmniVoice/media_tools/*/darwin_arm64/`). `open out/<slug>.mp4`.

## 7. Đưa vào series (bắt buộc)
```bash
cd upload/<series> && ln -f ../../out/<slug>.mp4 NN-<slug>.mp4 && ln -f ../../out/<slug>-thumb.png thumbnails/NN-<slug>.png
```
Tóc: sao lưu rồi thêm mục `videos.json` theo đúng mục cuối đang có (`slug` = `NN-<slug>`, `fb_description` < 400 ký tự, ≤ 3 hashtag). Nguyên tắc: không tạo videos.json.
`cd ../.. && python3 tools/series_check.py <slug>` phải ra ✓. Đánh dấu ✅ ở dòng tập trong kế hoạch.

## 8. Báo cáo (ngắn)
Đường dẫn video, thời lượng, title, series + số tập + đường dẫn trong `upload/`, chỗ đã sửa số liệu (kèm nguồn).
