# Skills

Mỗi thư mục là một skill: `SKILL.md` (frontmatter `name` + `description`) và file kèm theo.
Claude Code và Codex đọc trực tiếp định dạng này.

| Skill | Dùng để | Ghi chú |
|---|---|---|
| [motion-video](motion-video/SKILL.md) | Dựng video dọc 1080x1920 motion graphics bằng Remotion: bản đồ lịch sử, kinh tế đời thường, xây kênh, tâm linh, canvas kiến thức | Cần dự án `startup/motion-video/` + VoiceStudio. Người ngoài dùng kit trong `kits/` |
| [story-video](story-video/SKILL.md) | Truyện ma / kể chuyện 2.5D 16:9, 2–3 phút, dựng bằng cấu hình | Dùng `motion-video/src/lib/langStory.tsx` |
| [short-video-script-creator](short-video-script-creator/SKILL.md) | Viết / tối ưu kịch bản video ngắn: 3 hook, bảng lời đọc + hình, kiểm tra chất lượng | Dùng trước khi dựng |

## Thêm skill mới
1. `cp -R _template <ten-skill>` rồi sửa `SKILL.md`.
2. `description` phải nói rõ **khi nào** dùng (từ khoá người dùng hay nói), vì AI dựa vào đó để tự chọn skill.
3. Thêm một dòng vào bảng trên.
4. Muốn dùng ở mọi thư mục: `ln -s "$PWD/<ten-skill>" ~/.claude/skills/<ten-skill>`.

## Ý tưởng skill sắp làm
- `idea-research`: nghiên cứu ngách, đối thủ, lên 100 chủ đề cho series
- `post-content`: viết title, mô tả YouTube, caption FB, bình luận ghim
- `video-analytics`: đọc số liệu sau đăng, rút bài học vào `learnings/`
