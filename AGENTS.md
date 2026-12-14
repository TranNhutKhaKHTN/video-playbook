# Hướng dẫn cho AI agent trong repo video-playbook

Repo này là kho skill + hướng dẫn làm video ngắn. Luôn trả lời người dùng bằng tiếng Việt.

## Khi được nhờ LÀM video
Mở skill phù hợp và làm theo nó:
- Thẻ canvas "Mỗi Ngày 1 Nguyên Tắc", "Hiểu Đúng Về Tóc" → `skills/card-video/SKILL.md`
- Tâm linh 2D dọc → `skills/tamlinh-video/SKILL.md`
- Kinh tế đời thường "Tiền trong túi bạn" → `skills/econ-video/SKILL.md`
- "Xây Kênh Từ Số 0" (nhân vật Minh) → `skills/xaykenh-video/SKILL.md`
- Truyện ma / kể chuyện 2.5D 16:9 → `skills/story-video/SKILL.md`
- Bản đồ lịch sử, video lẻ → `skills/motion-video/SKILL.md`
- Chỉ viết kịch bản → `skills/short-video-script-creator/SKILL.md`
Trước khi viết kịch bản, đọc `learnings/README.md` và thẻ dạng video trong `formats/` tương ứng.
Máy không có dự án `motion-video/` → dùng kit tự chứa `kits/motion-video-2d/MOTION-VIDEO-KIT.md`.

## Khi được nhờ THÊM / SỬA nội dung repo
- Đặt file theo bảng cấu trúc và quy ước trong `README.md`. Tạo file mới từ khung trong `templates/` hoặc `skills/_template/`.
- Thêm file nào thì cập nhật mục lục tương ứng (`skills/README.md`, `formats/README.md`, `README.md`).
- Bài học, feedback của người dùng → `learnings/README.md` (có ngày, có "Từ nay làm gì").
- Hook mới đã dùng → `content/hooks/hook-bank.md`. Ý tưởng chưa làm → `content/ideas/README.md`.
- Sửa hướng dẫn kit: sửa `kits/<kit>/build-kit/GUIDE.md`, rồi `python3 assemble.py` trong thư mục đó.
- Không đưa khoá API, giọng clone của người khác, hay thông tin cá nhân vào repo.
- Không xoá nội dung cũ khi thay thế: chuyển vào mục "Đã thay thế" hoặc ghi chú lý do.
