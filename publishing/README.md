# Quy tắc đăng

## Tiêu đề (YouTube)
`Tiêu Đề Viết Hoa Từng Chữ | Tên Series #ChuDe #ChungChung #YTShorts`
- ≤100 ký tự (giới hạn YouTube). Dài thì rút gọn phần tiêu đề.
- Đúng 3 hashtag PascalCase: 1 theo chủ đề, 1 chung của series (#TaiChinh, #KinhTe, #LichSu, #TamLinh, #DiaLy, #XayKenh, #ChamSocToc), + #YTShorts.
- Không emoji, không "Tập N". Video ngang (16:9) bỏ #YTShorts.

## Mô tả Facebook (`fb_description`)
- **Dưới 400 ký tự, tối đa 3 hashtag** (Facebook đề xuất).
- Bố cục: câu hook → một đoạn nội dung cô đọng → câu hỏi 💬 → dòng series 📚 ngắn → dòng hashtag.
- Bỏ tag chung (#reels, #fyp), giữ tag chủ đề + tag series.

## `videos.json` (mỗi series một file, trong `motion-video/upload/series-*/`)
Mỗi mục: `slug`, `file`, `title`, `description`, `hashtags`, `fb_description`, thêm `thumbnail` / `pinned_comment` nếu series dùng.
- `description` YouTube: hook, tóm tắt, câu nhắc tập sau, nguồn.
- `pinned_comment`: câu hỏi của thẻ kết (A/B, con số…) hoặc đáp án đố vui.
- Kiểm tra: `cd motion-video && python3 tools/series_check.py <slug>` phải ra `✓`.
- Ngoại lệ: series Mỗi Ngày 1 Nguyên Tắc chỉ link mp4, không tạo videos.json.

## Công cụ đăng
Người dùng tự đăng bằng extension `video-tam-linh/upload-helper/extension` (Chọn thư mục → Nhập .json → Bắt đầu).
AI chỉ chuẩn bị thư mục + videos.json, không viết công cụ đăng mới.
