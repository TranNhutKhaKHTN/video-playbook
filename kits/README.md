# Kits — gói chia sẻ một file

Mỗi kit là **một file `.md` tự chứa**: phần hướng dẫn cho AI + toàn bộ mã nguồn nhúng sẵn. Người nhận chỉ cần file đó,
mạng internet và Claude Code / Codex: AI đọc hướng dẫn, chạy lệnh tách mã ra thành dự án, cài đặt rồi làm video.

| Kit | Nội dung | Kiểm tra lần cuối |
|---|---|---|
| [motion-video-2d](motion-video-2d/MOTION-VIDEO-KIT.md) | Video dọc 2D: bản đồ lịch sử, 2D nhân vật (xây kênh), tâm linh, canvas kiến thức (nguyên tắc, tóc). Giọng VoiceStudio | 2026-12-13: chạy trọn vòng trên Mac (mẫu canvas). Các mẫu khác mới kiểm tra code |

## Cập nhật kit
```bash
cd kits/motion-video-2d/build-kit
# sửa GUIDE.md (phần hướng dẫn) hoặc danh sách file nhúng trong assemble.py
python3 assemble.py        # ghép lại ../MOTION-VIDEO-KIT.md từ startup/motion-video
```
- Mã nguồn lấy từ `startup/motion-video` (đổi bằng biến `MOTION_VIDEO_SRC`). Sửa thư viện bên đó rồi ghép lại là kit có bản mới.
- `build-kit/tools/build.py` và `setup_assets.py` là bản chạy được trên mọi máy (khác bản trong motion-video vốn gắn với máy gốc).
- Trước khi gửi bản lớn: thử tách vào thư mục trống, `npm install`, build + render một video mẫu.

## Kit mới
Tạo `kits/<ten-kit>/` gồm `<TEN>-KIT.md` + `build-kit/` (GUIDE.md + assemble.py), chép cách làm của motion-video-2d.
