# 2D nhân vật — xây kênh, kinh tế đời thường

**Khung:** 9:16 · **Dài:** 20–40s · **Giọng:** 196284c3, speed 1.2 · **Skill:** xaykenh-video (xây kênh), econ-video (Tiền trong túi bạn) · **Mẫu:** `BanSanPhamRieng.tsx`, `TamTrenMuoi.tsx` (xây kênh); `GiaVang.tsx`, `BatPho.tsx` (Tiền trong túi bạn)

## Trông thế nào
- Phẳng, tươi, kiểu sticker; viền đen dày quanh mọi vật; chữ trắng/vàng viền đen.
- Nền gradient sáng đổi theo cảnh: xanh trời `#7cc8f0→#c4e9f8`, vàng `#ffe7a8→#ffc65a`, cam `#ffd36b→#ff9f45`.
- Font tròn Baloo 2 (`className="casual"` + `<CasualStyle/>`), không dùng texture giấy.
- Mỗi phần là một cảnh toàn màn hình mở bằng CircleWipe; tiêu đề trên cùng (`Head`).
- **Nhân vật Minh** (series Xây kênh): chibi, kính tròn, tóc ăng-ten, hoodie cam logo ▶; đổi biểu cảm theo nội dung.
- Khung 0 KHÔNG dùng `<Thumbnail>`: chính cảnh hook (Kicker + BigLine 190px + vật chính + Minh to) là thumbnail.

## Khuôn kịch bản
1. Hook: khẳng định bất ngờ, có "bạn" hoặc con số (≤2s).
2. Minh gặp vấn đề (mục tiêu → vấp).
3. Vì sao: biểu đồ / so sánh.
4. 3 bước làm (`StepCards`).
5. Bẫy hay gặp: sai / đúng (`RowCard`).
6. Kết quả → thẻ kết (xoay vòng 6 kiểu).

## Lưu ý
- Series Tiền trong túi bạn: hook không mở bằng "Vì sao"; 6 kiểu hook: bạn đang mất tiền / sự thật sốc / bí mật nghề / nghịch lý / câu chuyện / thách thức.
- Baloo 2 thiếu ký hiệu ÷ ↑ ✓ ≈ × → viết bằng chữ hoặc vẽ SVG.
- `BigLine` >8 ký tự ở size ≥180 sẽ xuống dòng.
- Số liệu kiếm tiền, thuế, chính sách nền tảng thay đổi thường xuyên → luôn tra lại.
- Giọng 196284c3 hay nuốt cụm ngắn sau dấu ":" → câu liệt kê tách beat ≤8 chữ.
