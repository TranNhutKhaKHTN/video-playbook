# Video Playbook

Kho lưu **skill, hướng dẫn và kinh nghiệm** để AI agent (Claude Code, Codex…) làm video ngắn 2D / 2.5D / 3D:
từ ý tưởng → kịch bản → dựng hình → đăng. Mục tiêu: mỗi lần làm video tốt hơn thì ghi lại vào đây, để lần sau
(và người khác) làm theo được ngay.

## Cấu trúc

```
video-playbook/
├── README.md              ← file này: mục lục + quy ước
├── AGENTS.md / CLAUDE.md  ← hướng dẫn cho AI khi làm việc TRONG repo này
│
├── skills/                ← skill định dạng SKILL.md (Claude Code / Codex dùng trực tiếp)
│   ├── card-video/              thẻ canvas giải thích (nguyên tắc, tóc) — dạng config, Sonnet
│   ├── tamlinh-video/           tâm linh 2D dọc tông tối
│   ├── econ-video/              kinh tế đời thường "Tiền trong túi bạn"
│   ├── xaykenh-video/           "Xây Kênh Từ Số 0" (nhân vật Minh)
│   ├── motion-video/            bản đồ lịch sử + video lẻ (+ card-config.md)
│   ├── story-video/             truyện ma / kể chuyện 2.5D 16:9
│   ├── short-video-script-creator/  viết & tối ưu kịch bản video ngắn
│   └── _template/               khung để tạo skill mới
│
├── kits/                  ← gói chia sẻ: MỘT file .md tự chứa (hướng dẫn + mã nguồn) gửi cho người khác
│   └── motion-video-2d/
│       ├── MOTION-VIDEO-KIT.md  ← file gửi đi
│       └── build-kit/           nguồn để ghép lại file kit (GUIDE.md + assemble.py + tools/)
│
├── formats/               ← "thẻ dạng video": mỗi dạng 1 file (trông thế nào, khuôn kịch bản, mẫu, giọng)
│   ├── 2d/
│   └── 3d/
│
├── content/               ← nội dung: ý tưởng, hook, kế hoạch series
│   ├── ideas/                   kho ý tưởng chưa làm
│   ├── hooks/                   ngân hàng hook đã dùng + đánh giá
│   └── series-plans/            kế hoạch 40–100 tập của từng series
│
├── learnings/             ← bài học, feedback, số liệu (cái gì hiệu quả / bị chê)
├── publishing/            ← quy tắc đăng: tiêu đề, mô tả YouTube / Facebook, videos.json
└── templates/             ← khung trống cho file mới (thẻ dạng video, kế hoạch series…)
```

## Mục lục nhanh

| Muốn… | Xem |
|---|---|
| Làm video thẻ canvas (nguyên tắc, tóc) | [skills/card-video](skills/card-video/SKILL.md) |
| Làm video tâm linh 2D | [skills/tamlinh-video](skills/tamlinh-video/SKILL.md) |
| Làm video kinh tế đời thường | [skills/econ-video](skills/econ-video/SKILL.md) |
| Làm video Xây kênh (Minh) | [skills/xaykenh-video](skills/xaykenh-video/SKILL.md) |
| Làm video bản đồ lịch sử / video lẻ | [skills/motion-video](skills/motion-video/SKILL.md) |
| Làm truyện ma / kể chuyện 16:9 | [skills/story-video](skills/story-video/SKILL.md) |
| Viết kịch bản | [skills/short-video-script-creator](skills/short-video-script-creator/SKILL.md) |
| Gửi bộ làm video cho người khác | [kits/motion-video-2d/MOTION-VIDEO-KIT.md](kits/motion-video-2d/MOTION-VIDEO-KIT.md) |
| Chọn dạng video & khuôn kịch bản | [formats/](formats/README.md) |
| Tìm hook | [content/hooks/hook-bank.md](content/hooks/hook-bank.md) |
| Xem kế hoạch series | [content/series-plans/](content/series-plans/) |
| Tránh lặp lại lỗi cũ | [learnings/](learnings/README.md) |
| Viết tiêu đề / mô tả đăng | [publishing/](publishing/README.md) |

## Dùng repo này với AI

- **Claude Code:** skill trong `skills/` được nhận khi link vào `~/.claude/skills/` hoặc `<dự án>/.claude/skills/`:
  `ln -s "$PWD/skills/motion-video" ~/.claude/skills/motion-video`
- **Codex / agent khác:** đọc `AGENTS.md`, rồi mở `SKILL.md` của skill cần dùng.
- **Chia sẻ cho người khác:** gửi file trong `kits/` (tự chứa, không cần gửi kèm gì).

> Hiện tại bản skill **đang chạy** vẫn nằm ở `startup/skills/` (bot Discord và các phiên dùng bản đó).
> Bản trong repo này là bản sao ngày 2026-12-13. Sửa skill thì sửa một chỗ rồi đồng bộ, hoặc chuyển hẳn
> `startup/skills` thành symlink trỏ vào `video-playbook/skills` để chỉ còn một nguồn.

## Quy ước khi thêm nội dung

1. **Đặt đúng thư mục** theo bảng cấu trúc. Không chắc thì: *làm được việc* → `skills/`; *mô tả một dạng video* → `formats/`;
   *nội dung/ý tưởng* → `content/`; *rút ra từ kinh nghiệm* → `learnings/`.
2. **Tên file:** chữ thường, không dấu, nối bằng `-` (ví dụ `formats/2d/canvas-kien-thuc.md`). Kế hoạch series giữ tên `KE-HOACH-*.md`.
3. **Skill mới:** chép `skills/_template/`, điền `name` + `description` (mô tả rõ *khi nào* dùng), thêm một dòng vào bảng skill trong `skills/README.md`.
4. **Dạng video mới:** chép `templates/format-card.md` vào `formats/<2d|3d>/`, thêm một dòng vào `formats/README.md`.
5. **Bài học mới:** thêm vào `learnings/README.md` theo mẫu *Chuyện gì xảy ra → Vì sao → Từ nay làm gì*, kèm ngày.
6. Sửa phần hướng dẫn của kit thì sửa `kits/<kit>/build-kit/GUIDE.md` rồi chạy `python3 assemble.py` để ghép lại file kit.
7. Viết tiếng Việt, ngắn, có ví dụ cụ thể.

## Lộ trình (ý tưởng mở rộng)

- [ ] Skill lên ý tưởng series (nghiên cứu ngách, đối thủ, 100 chủ đề)
- [ ] Skill viết content đăng kèm (mô tả, bình luận ghim, caption FB)
- [ ] Skill phân tích số liệu sau đăng (giữ chân 3s, xem hết) → cập nhật learnings
- [ ] Kit cho truyện ma 2.5D 16:9 (`kits/story-video-2.5d/`)
- [ ] Dạng 3D (`formats/3d/`): công cụ, phong cách, quy trình
- [ ] Thư viện nhạc nền / SFX có giấy phép rõ ràng
