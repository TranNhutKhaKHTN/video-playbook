# Truyện ma / kể chuyện 2.5D

**Khung:** 16:9 (1920x1080) · **Dài:** ~2,5–3 phút · **Giọng:** 21c5900a, speed 1.0, dùng "..." để ngắt hơi · **Skill:** story-video · **Mẫu:** `ThangBeNgoaiCong.tsx`, `VongChiDo.tsx`, `BenDa.tsx`

## Trông thế nào
- Nhân vật sticker đầu vuông viền trắng; nền nhiều lớp có thị sai, camera đẩy.
- Ma trong mờ / ma nước / ma lai; thẻ minh hoạ phẳng; cú hù (rung + chớp + boom).
- Tông u tối (`tod: "eerie"`, `horror: true`). Thumbnail font Anton, `kicker: "TRUYỆN MA"`.
- Dựng bằng **cấu hình**: mỗi cảnh 1–3 dòng trên `langStory.tsx`.

## Khuôn kịch bản
1. Mở bằng mô tả con ma rợn kiểu ma lai, gọn 4–6 câu, có nhân quả.
2. Tuyến cảm động có cao trào (ví dụ: đứa trẻ mồ côi bị nghi oan → hoá ra canh cổng → hy sinh).
3. Kết mở: dấu hiệu rợn ở đầu truyện xuất hiện lại trên người thân.

## Lưu ý
- Kể **ngôi thứ ba**, gọi nhân vật bằng tên; không dùng "tôi".
- Tên mộc, nghiêm túc (Khang, Hạnh, ông Khiêm, bà Thìn) hoặc gọi theo vai; **không** Tèo, Tí, Bin.
- Tránh ma gà, ma Hời; không gắn ma lai với dân tộc cụ thể.
- Trình kịch bản chờ duyệt trước khi đọc giọng.
- Render: giữ ~3 phút, 720p (`--scale=0.6666666666666666`), `--concurrency=100%`; tránh nhiều nhân vật có filter cùng lúc. Render 1 tiếng bị chê.
