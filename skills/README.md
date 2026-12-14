# Skills

Mỗi thư mục là một skill: `SKILL.md` (frontmatter `name` + `description`) và file kèm theo.
Claude Code và Codex đọc trực tiếp định dạng này.

| Skill | Dùng để | Ghi chú |
|---|---|---|
| [card-video](card-video/SKILL.md) | Thẻ canvas giải thích: "Mỗi Ngày 1 Nguyên Tắc", "Hiểu Đúng Về Tóc" | Dựng bằng **config** `makeCardVideo` (`motion-video/src/lib/cardCfg.tsx`), chạy **Sonnet**. Tài liệu config: [motion-video/card-config.md](motion-video/card-config.md) |
| [tamlinh-video](tamlinh-video/SKILL.md) | Tâm linh 2D dọc, tông tối, giải thích hiện tượng dân gian | Thư viện `src/lib/tamlinh.tsx` |
| [econ-video](econ-video/SKILL.md) | Kinh tế đời thường "Tiền trong túi bạn" | Giao diện sáng Baloo 2, thẻ kết xoay vòng |
| [xaykenh-video](xaykenh-video/SKILL.md) | "Xây Kênh Từ Số 0" với nhân vật Minh | Khung 0 là cảnh hook, không dùng `<Thumbnail>` |
| [story-video](story-video/SKILL.md) | Truyện ma / kể chuyện 2.5D 16:9, 2–3 phút, dựng bằng cấu hình | Dùng `motion-video/src/lib/langStory.tsx` |
| [motion-video](motion-video/SKILL.md) | Bản đồ lịch sử + video lẻ; có bảng chọn skill ở đầu | Cần dự án `startup/motion-video/` + VoiceStudio. Người ngoài dùng kit trong `kits/` |
| [short-video-script-creator](short-video-script-creator/SKILL.md) | Viết / tối ưu kịch bản video ngắn: 3 hook, bảng lời đọc + hình, kiểm tra chất lượng | Dùng trước khi dựng |

Mọi skill dựng video đăng ký composition bằng `python3 tools/register.py <slug> <Component> [--wide]` (trong `motion-video/`), không mở `Root.tsx`.

## Thêm skill mới
1. `cp -R _template <ten-skill>` rồi sửa `SKILL.md`.
2. `description` phải nói rõ **khi nào** dùng (từ khoá người dùng hay nói), vì AI dựa vào đó để tự chọn skill.
3. Thêm một dòng vào bảng trên.
4. Muốn dùng ở mọi thư mục: `ln -s "$PWD/<ten-skill>" ~/.claude/skills/<ten-skill>`.

## Ý tưởng skill sắp làm
- `idea-research`: nghiên cứu ngách, đối thủ, lên 100 chủ đề cho series
- `post-content`: viết title, mô tả YouTube, caption FB, bình luận ghim
- `video-analytics`: đọc số liệu sau đăng, rút bài học vào `learnings/`
