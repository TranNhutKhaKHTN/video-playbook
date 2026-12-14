# Canvas Card dạng config (`src/lib/cardCfg.tsx`)

Dùng cho các series Canvas Card V1 (skill `card-video`): **Mỗi Ngày 1 Nguyên Tắc**, **Hiểu Đúng Về Tóc** (`theme: "blue", layout: "toc"`).
Mẫu chuẩn: `src/videos/TimeBlockingCfg.tsx` (dựng lại tập 32, khớp ảnh 100% với bản viết tay). Bố cục tóc cũng đã đối chiếu khớp ảnh với `NguaKhongGau.tsx`.
**Không đọc `canvasCard.tsx` hay `cardCfg.tsx`**: mọi thứ cần biết nằm trong file này. Cần tra props thì `grep -n "export const Tên" src/lib/canvasCard.tsx`.

## Khung file
```tsx
import React from "react";
import timeline from "../../public/<slug>/timeline.json";
import { SANS, Timeline } from "../lib/kit";
import { ANTON, CC, Pop } from "../lib/canvasCard";
import { makeCardVideo } from "../lib/cardCfg";

// (tuỳ chọn) 1–3 hình tự vẽ riêng của tập, nhận x, y, at

export const TenVideo = makeCardVideo(timeline as Timeline, "<slug>", {
  theme: "red",            // tóc: theme "blue" + layout "toc"
  // layout: "toc",        // thẻ canvas to + phụ đề nằm trên tag/tiêu đề
  // note: { text: "Nguồn: … Thông tin tham khảo, không thay thế bác sĩ.", at: "tag" },   // dòng nguồn nhỏ ở chân (tóc)
  info: { tag: "MỖI NGÀY 1 NGUYÊN TẮC", source: "NGUỒN: …", line1: "Tên nguyên tắc", line2: "Câu chốt", size: 82, idle: "chữ dưới thumbnail" },
  sfx: [["hook2", "drum", 0.25]],          // tiếng thêm ngoài tiếng của phần tử
  scenes: [
    { at: "hook", items: [ … ] },           // cảnh đầu = thumbnail
    { at: "law", items: [ … ] },
  ],
});
```
Đăng ký: `python3 tools/register.py <slug> <TenVideo>` (không mở Root.tsx).

## Cảnh (`scenes`)
- Mỗi cảnh = 1 ô canvas **1600x908**, toạ độ phần tử là **toạ độ cục bộ của ô** (tâm 800,454; chữ đầu ô y≈50–90; đáy ô y≈780–860).
- `at`: beat bắt đầu cảnh → camera lia sang ô (0,55 s) + whoosh 0.3 tự động (`whoosh: false` để tắt).
- Ô tự xếp zigzag 2 cột; `pos: [cột, hàng]` để đặt tay. `cam: {dx, dy, s}` lệch/zoom; `zoom: [["beat+1", {s: 1.4, dx: 200}]]` đổi camera giữa cảnh.
- Thumbnail: phần tử cảnh đầu hiện sẵn (giá trị động lấy giá trị cuối); `thumb: false` để giấu một phần tử khỏi thumbnail.

## Mốc thời gian
`"beat"` · `"beat+0.3"` · `"beat.end"` · `"beat.end-0.2"` · `"+0.4"` (đầu cảnh + 0.4) · `"cue:chữ"` (cụm phụ đề chứa "chữ" sau đầu cảnh, không thấy thì đầu cảnh + 0.3) · `"cue:chữ|hook2+0.3"` (tìm sau đầu beat hook2, không thấy thì hook2 + 0.3) · số giây. Mặc định `at` = đầu cảnh. `until` cùng cú pháp.

## Phần tử (`items`), trường chung: `t, x, y, at?, until?, sfx?` (`"pop"` hoặc `["boom", 0.25]`), `thumb?`, `dyn?`, `times?` (props là mốc giây viết bằng At, vd `times: { scratch: "+0.1" }`; ở thumbnail cảnh đầu = -1)
| t | Props chính |
|---|---|
| `txt` | `text` (`[cụm]` tô xanh, `{cụm}` gạch đỏ), `size` 52–58, `w` 1400 |
| `chip` | `text`, `size` 36–46, `dark`, `color` |
| `big` | `text`, `size` 160–220, `color` |
| `tile` | `label`, `color`, `size`, `font`, `sel`, `sub` |
| `avatar` | `sc`, `color`, `mood` happy/angry/think, `bubble`, `tie`, `hair`, `halo` |
| `timer` | `total`, `p`, `size`, `color`, `tomato`, `label`, `text` |
| `jar` | `color`, `level`, `label`, `w`, `h`, `coin` |
| `split` | `w`, `h`, `parts: [{v, color, label}]` |
| `swatch` · `select` · `bag` · `panel` (`body`) | như canvasCard |
| `axis` + `curve` | `w, h, left, right, base` · `fn(u)`, `yMax`, `p`, `color`, `label` |
| `wire` | `from: [x,y]`, `to: [x,y]` (cục bộ), `bend`, `dashed`, `color` |
| `arrow` · `cross` · `tick` | `color`, `scale`; arrow có `rot` (độ) |
| `list` | `items: string[]`, `w`, `size`, `done: ["beat+1", …]` (tích từng dòng) |
| `bar` | `label` (`{p}` = %), `caption`, `from`, `to`, `anim: [At, At]`, `color`, `w`, `h`, `solid` |
| `blocks` | `items: [[chữ, màu, cao], …]`, `w`, `font` |
| **Tóc** (`hair.tsx`) | |
| `hairhead` | `sc`, `mood` sad/happy, `accent`, `grease`, `dandruff`, `scratchMode` head/shoulder/massage/itch; `times: {scratch, scratchUntil, scalpAt, endsAt}` |
| `bottle` | `sc`, `color`, `label` ("DẦU\nGỘI"), `sub` |
| `tophead` | `sc`, `patch`, `part`, `recede`, `red`, `itch`, `fall` (0–1; động thì `dyn`) |
| `follicle` | `w`; `times: {oilAt, glandAt, lblF, lblG, lblO}` |
| `cycle` | `r`, `needle`, `active`, `crowd` |
| `haircross` · `cuticle` · `micelle` | `sc`/`w`, `active`, `open`, `coat`, `split`; micelle `times: {gatherAt, washAt}` |
| `ingredients` | `lines: string[]`, `hl: number[]`, `times: {hlAt}` |
| `shower` · `cal7` | `sc`, `len` · `days: boolean[]`, `label` |
| `scratchzoom` · `microbe` | `w`; `times: {scratchFrom, scratchTo, woundAt, itchAt}` · `times: {yeastAt, eatAt, irritAt, flakeAt}` |
| `el` | `el: (p) => <HìnhRiêng x={p.x} y={p.y} at={p.at} />` (x, y đã cộng vị trí ô; `p.c.k(a, b, v0, v1)` = giá trị động) |

**Giá trị động** cho phần tử thư viện: `dyn: (c) => ({ p: c.k("hook+0.1", "hook+1.3", 0, 1) })`.
Màu: `CC.ink gray soft orange(đỏ nhấn) blue purple teal cyan red`.

## Quy trình rút gọn
Viết script → `build.py` → viết file config (sao chép tập gần nhất dạng config) → Root → `tsc` → render. Chỉ viết `el` khi thật sự cần hình riêng (1–3 hình/tập).
