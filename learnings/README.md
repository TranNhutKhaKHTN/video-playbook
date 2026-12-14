# Bài học & feedback

Ghi lại những gì đã thử: cái gì hiệu quả, cái gì bị chê, số liệu thật. Mẫu mỗi mục:
**Chuyện gì xảy ra → Vì sao → Từ nay làm gì** (kèm ngày). Mới nhất để trên cùng trong mỗi nhóm.

## Giữ chân người xem

### Tụt người xem ở 3 giây đầu (2026-12-10)
- **Chuyện:** hầu hết video series tụt mạnh ở 3s đầu. Số liệu FB 3 tập xây kênh đầu: chỉ 20–30% xem quá 3s, xem trung bình 3–6s.
- **Vì sao:** 0,4s đầu là ảnh tĩnh im lặng (thumbnail + lead 0.4); câu hook dài 3–4s mở bằng bối cảnh xa, chữ "bạn" nằm cuối câu;
  hình chốt chỉ bật ở giây 2,5–3; khung 0 tối rồi cắt sang nền trống, chữ và nhân vật nhỏ.
- **Từ nay:** `lead: 0.1`; thumbnail chỉ ở khung 0; hook ≤2s, 8–12 từ, mở bằng "bạn" / túi tiền / thiệt hại; từ khung 1 đã có cảnh đầy đủ + chữ to;
  cú "đập" (rung + boom + bật số) trước 1,5s; video ngắn 20–40s.

### Hook không mở bằng "Vì sao…" (2026-12-05)
- **Vì sao:** nghe giống bài giảng, không đủ kéo người xem trên Facebook.
- **Từ nay:** 6 kiểu hook — bạn đang mất tiền / sự thật sốc / bí mật nghề / nghịch lý / câu chuyện / thách thức. Dưới 15 từ, có "bạn" hoặc con số.
  Riêng series tóc: kiểu "Dừng ngay việc X!" + "Nếu không muốn Y" (lời hù phải đúng sự thật).

### Thẻ kết xoay vòng (2026-12-06)
- **Từ nay:** 6 kiểu (A/B, con số, gửi bạn, tập sau, lưu mẹo, đố vui), không lặp kiểu ở 2 video liền nhau.
  **Trừ tâm linh:** không thẻ hỏi, kết bằng "Dù tin hay không…" (2026-12-11).

## Phong cách hình

### Canvas V2 bị chê, giữ V1 (2026-12-09)
- **Chuyện:** bản nâng cấp (thẻ dọc to, tiêu đề đổi theo chương, nét bút đỏ, thanh tiến độ) không đẹp bằng V1.
- **Vì sao:** vẻ đẹp nằm ở sự thoáng và tĩnh; thêm chuyển động / yếu tố thì rối.
- **Từ nay:** luôn dùng V1; muốn cải tiến thì sửa nhỏ và hỏi trước.

### Series bình dân không dùng tông lịch sử (2026-12-06)
- **Từ nay:** kinh tế đời thường / xây kênh dùng font Baloo 2, nền sáng, bỏ texture giấy.

### Tâm linh: không chèn "khoa học nói gì" (2026-12-06)
- **Từ nay:** chỉ giải thích theo dân gian; lời dặn an toàn kiểu dân gian vẫn giữ.

## Kịch bản

- **Trục nhân quả** (2026-12-04): câu sau giải quyết / nối tiếp câu trước; dùng "Vì thế / Để giải quyết / Chính điều này", tránh "Sau đó / Ngoài ra".
- **Số liệu phóng đại** (2026-12-04): kịch bản hay gán sai thời điểm hoặc phóng đại → tra nguồn, sửa nhẹ, báo lại.
- **Câu chuyển cụt** (2026-12-11, tóc): "Nhưng nhiều người lại làm ngược" bị chê → nối nhân quả rõ ("Vì tóc bết quá nhanh, nhiều người nghĩ ra một mẹo").
- **Truyện ma nhạt** (2026-12-08): chi tiết phong tục khô và nhân vật "tôi" đứng ngoài → mở bằng mô tả ma rợn 4–6 câu, tuyến cảm động hy sinh, kết mở, ngôi thứ ba.
- **Tên nhân vật hài** (2026-12-08): Tèo, Tí làm mất không khí → tên mộc hoặc gọi theo vai.

## Giọng đọc

- **Tốc độ** (2026-12-04 / 06): video kiến thức 1.2; tâm linh 1.1; truyện ma 1.0.
- **Nuốt chữ:** câu dài nhiều vế có số dễ bị nuốt → beat ≤20 chữ, liệt kê ≤8 chữ, bỏ dấu ":" trong lời đọc.
- **Giọng vấp mà Whisper không bắt** (2026-12-09): đọc nhiều bản rồi nghe chọn (`pick_fluent.py`).
- **Clone giọng:** file mẫu đọc speed 1.0, câu trung tính, không trùng kịch bản. Giọng người khác phải xin phép.
- **Giọng chói** (2026-12-06): giọng riêng 5d0244ff bị chê "hơi chói" → series xây kênh dùng lại giọng kinh tế 196284c3.

## Kỹ thuật / vận hành

### Tối ưu token: skill theo dạng + dựng bằng config (2026-12-15)
- **Chuyện:** mỗi video tốn nhiều lượt Claude. Phần tốn nhất: viết TSX 200–700 dòng, đọc thư viện lớn (`langStory.tsx` 106 KB, `Root.tsx` 61 KB),
  xem ảnh ghép rồi sửa nhiều vòng, và nạp SKILL.md chung 23 KB mỗi lần. Đọc giọng, Whisper, Remotion render chạy trên máy, không tốn token.
- **Vì sao:** một skill chung cho mọi dạng phải chứa mọi thứ; video viết tay lặp lại khung (mốc beat, camera, InfoBlock, Sfx) ở mỗi tập.
- **Từ nay:**
  - Mỗi dạng một skill nhỏ: `card-video`, `tamlinh-video`, `econ-video`, `xaykenh-video`, `story-video`, `motion-video` (bản đồ + lẻ).
  - Thẻ canvas dựng bằng config `makeCardVideo` (`cardCfg.tsx`): tập 32 từ 205 → 105 dòng, khớp ảnh 100% với bản viết tay; bố cục tóc cũng khớp.
  - Việc dạng config chạy Sonnet (`model: sonnet` trong frontmatter skill); Opus khi cần vẽ hình / viết thư viện mới.
  - Đăng ký composition bằng `tools/register.py`, không mở `Root.tsx`. Không đọc nguyên file thư viện, tra props bằng `grep`.
  - Ưu tiên người dùng tự xem video / `npx remotion studio` rồi báo lỗi theo giây, thay vì để Claude soát ảnh ghép nhiều vòng.

- **Render 1 tiếng bị chê** (2026-12-09): truyện ma 4:40 chỉ chạy 1 nhân → giữ ~3 phút, 720p, `--concurrency=100%`.
- **Máy ngủ làm treo TTS / render:** bọc lệnh dài bằng `caffeinate -i`.
- **Trùng slug ghi đè video cũ:** kiểm tra slug / component chưa tồn tại trước khi tạo.
- **Vòng chờ `pgrep -f` tự khớp chính nó** → deadlock; chuỗi việc nối tiếp thì viết vào một script .sh rồi chạy một lệnh nền.
- **VoiceStudio chỉ có 1 GPU:** đọc giọng các video nối tiếp, không song song.
- **Edge TTS bị chặn kết nối** (2026-12-13, khi thử kit): chỉ dùng làm dự phòng.
