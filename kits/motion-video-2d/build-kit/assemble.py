import os, json
"""Ghép GUIDE.md + mã nguồn từ dự án motion-video thành MỘT file ../MOTION-VIDEO-KIT.md để chia sẻ.

  python3 assemble.py            # MOTION_VIDEO_SRC mặc định: startup/motion-video
Sửa hướng dẫn trong GUIDE.md; thêm/bớt file nhúng ở danh sách LIBS / video mẫu bên dưới.
"""
KIT = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("MOTION_VIDEO_SRC", os.path.abspath(os.path.join(KIT, "..", "..", "..", "..", "motion-video")))
files = []  # (path, lang, content)
def add(path, content, lang=""):
    files.append((path, lang, content.rstrip("\n")))
def cp(rel, dst=None, lang=None, patch=None):
    s = open(os.path.join(SRC, rel), encoding="utf-8").read()
    if patch: 
        for a, b in patch:
            assert a in s, (rel, a); s = s.replace(a, b)
    add(dst or rel, s, lang or {"tsx": "tsx", "ts": "ts", "py": "python", "json": "json"}.get(rel.rsplit(".",1)[-1], ""))

pkg = json.load(open(os.path.join(SRC, "package.json")))
add("package.json", json.dumps(pkg, indent=2, ensure_ascii=False), "json")
cp("tsconfig.json")
add(".env.example", """# Giọng đọc: voicestudio (mặc định, https://github.com/debpalash/VoiceStudio) | edge (miễn phí, dự phòng) | openai
TTS_BACKEND=voicestudio
TTS_URL=http://127.0.0.1:3900
# id giọng tạo trong VoiceStudio (để trống = dùng "voice" ghi trong từng script)
TTS_VOICE=
# điền nếu chạy VoiceStudio bằng Docker có OMNIVOICE_API_KEY
TTS_API_KEY=
# Dự phòng: TTS_BACKEND=edge và TTS_VOICE=vi-VN-NamMinhNeural
# Whisper: auto | mlx | faster | off ; model faster-whisper: base | small | medium | large-v3
WHISPER=auto
WHISPER_MODEL=small""")
add(".gitignore", "node_modules/\nout/\ncache/\n.env\ndata/\n")
cp("src/index.ts")
add("src/Root.tsx", '''// Đăng ký mỗi video SAU KHI đã chạy tools/build.py (cần public/<slug>/timeline.json).
import React from "react";
import { Composition } from "remotion";
// Ví dụ:
// import { QuyTac503020 } from "./videos/QuyTac503020";
// import tlQuyTac from "../public/quy-tac-50-30-20/timeline.json";

export const Root: React.FC = () => (
  <>
    {/* <Composition id="quy-tac-50-30-20" component={QuyTac503020} durationInFrames={Math.ceil(tlQuyTac.duration * 30)} fps={30} width={1080} height={1920} /> */}
  </>
);''', "tsx")
for f in ["build.py", "setup_assets.py"]:
    add("tools/" + f, open(os.path.join(KIT, "tools", f), encoding="utf-8").read(), "python")
cp("tools/geo_world.py"); cp("tools/geo_countries.py")
LIBS = ["kit","scene","people","thumb","stages","endings","canvasCard","hair","econ2","casual","minh","xaykenh","xaykenh2","xaykenh3","tamlinh","worldmap","mongol","industry"]
for l in LIBS:
    patch = None
    if l == "tamlinh":
        patch = [("staticFile(`${slug}/music.mp3`)", 'staticFile("music/tam-linh.wav")')]
    cp(f"src/lib/{l}.tsx", patch=patch)
for v in ["QuyTac503020","TocBet","BanSanPhamRieng","DejaVuLaGi","ThanhCatTuHan"]:
    cp(f"src/videos/{v}.tsx")
for s in ["quy-tac-50-30-20","toc-bet-sau-1-ngay","ban-san-pham-rieng","deja-vu-la-gi","thanh-cat-tu-han"]:
    cp(f"scripts/{s}.json")

out = [open(os.path.join(KIT, "GUIDE.md"), encoding="utf-8").read().rstrip("\n"), ""]
out.append("Danh sách file: " + ", ".join(f"`{p}`" for p,_,_ in files) + "\n")
for p, lang, c in files:
    assert "`````" not in c, p
    out.append(f"<!-- FILE: {p} -->\n`````{lang}\n{c}\n`````\n")
open(os.path.join(KIT, "..", "MOTION-VIDEO-KIT.md"), "w", encoding="utf-8").write("\n".join(out))
print(len(files), "file;", os.path.getsize(os.path.join(KIT, "..", "MOTION-VIDEO-KIT.md"))//1024, "KB")
