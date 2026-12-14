# Canvas giải thích nguyên tắc / kiến thức

**Khung:** 9:16 · **Dài:** 40–60s · **Giọng:** 196284c3, speed 1.2 · **Skill:** card-video (config `makeCardVideo`, Sonnet) · **Mẫu:** `TimeBlockingCfg.tsx` (config, nguyên tắc); bản viết tay cũ `QuyTac503020.tsx` (đỏ), `TocBet.tsx` (xanh, tóc) · **Kế hoạch:** `KE-HOACH-MOI-NGAY-1-NGUYEN-TAC.md`, `KE-HOACH-100-HIEU-DUNG-VE-TOC.md`

## Trông thế nào (V1 — giữ đúng)
- Nền giấy kẻ ô + quầng màu loang.
- Phía trên: **thẻ trắng bo góc 16:9** chứa "canvas kiểu Figma" — camera lia/zoom giữa các vùng; ô số màu, dây nối cong,
  khung chọn xanh có nhãn, con trỏ chuột có tên, chữ highlight.
- Phía dưới (đứng yên): tag đen + "NGUỒN:" xám, tiêu đề Anton 2 dòng đen / màu nhấn, vạch màu nhấn + phụ đề Anton xám chạy theo giọng.
- Vẻ đẹp nằm ở **sự thoáng và tĩnh**. Bản V2 (thẻ dọc to, tiêu đề đổi theo chương, nét bút đỏ, thanh tiến độ) **bị chê**.
- Màu nhấn: đỏ `#e3201b` (tài chính, nguyên tắc). Series tóc: xanh `#1565FF`, đỏ chỉ cho "sai / lầm tưởng".
- Series tóc: phụ đề nằm TRÊN tag + tiêu đề, thẻ canvas to hơn (`box={x:30,y:330,w:1020,h:650}`, `InfoBlock capTop top=1040`).

## Khuôn kịch bản — nguyên tắc
Hook (nỗi đau cụ thể) → "chỉ cần nhớ X" → giải thích từng phần → điểm lật (pause 0.7) → ví dụ con số → mẹo áp dụng → biến thể → thẻ kết.

## Khuôn kịch bản — kiến thức tóc
Hook 2 beat ("Dừng ngay việc X!" / "Nếu không muốn Y") → cảnh người đang làm hành động rồi zoom cận →
cơ chế → câu chuyển ("Nấm thì ai cũng có. Vậy sao…?") → nguyên nhân "Một, Hai, Ba" → lầm tưởng (đỏ) → cách làm "Một, Hai, Ba" → thẻ kết.

## Lưu ý
- `source` trong InfoBlock ngắn (~25 ký tự), dài thì tag xuống dòng.
- Mỹ phẩm: nói "giảm gàu, giảm gãy rụng", không nói "chữa, mọc tóc". Lời hù phải đúng sự thật.
- Đọc liệt kê "Một, Hai, Ba"; pause 0.7 ở cuối mỗi phần lớn.
- Không dùng ⚠ ✓ ① (font thiếu).
- Series Mỗi Ngày 1 Nguyên Tắc: chỉ link mp4, không tự tạo videos.json.
