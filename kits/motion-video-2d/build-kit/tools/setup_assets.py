"""Tải / tạo tài nguyên cho dự án motion-video (chạy 1 lần sau npm install).

  python tools/setup_assets.py          # font + hiệu ứng âm thanh + texture giấy
  python tools/setup_assets.py --maps   # thêm dữ liệu bản đồ Natural Earth + bản đồ mẫu eurasia

Font: Google Fonts (giấy phép OFL). Bản đồ: Natural Earth (public domain).
Hiệu ứng âm thanh: tổng hợp bằng toán (không bản quyền). Muốn hay hơn có thể thay bằng file .wav
cùng tên tải từ Pixabay / Freesound (giấy phép CC0).
"""
import math
import os
import random
import shutil
import struct
import subprocess
import sys
import urllib.parse
import urllib.request
import wave

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PUB = os.path.join(ROOT, "public")
GF = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONTS = {
    "BeVietnamPro-SemiBold.ttf": "bevietnampro/BeVietnamPro-SemiBold.ttf",
    "BeVietnamPro-Bold.ttf": "bevietnampro/BeVietnamPro-Bold.ttf",
    "BeVietnamPro-ExtraBold.ttf": "bevietnampro/BeVietnamPro-ExtraBold.ttf",
    "BeVietnamPro-Black.ttf": "bevietnampro/BeVietnamPro-Black.ttf",
    "Anton-Regular.ttf": "anton/Anton-Regular.ttf",
    "Baloo2-VF.ttf": "baloo2/Baloo2[wght].ttf",
    "PlayfairDisplay.ttf": "playfairdisplay/PlayfairDisplay[wght].ttf",
}
NE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"


def get(url, dst):
    if os.path.exists(dst) and os.path.getsize(dst) > 1000:
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    print("  tải", os.path.relpath(dst, ROOT))
    req = urllib.request.Request(url, headers={"User-Agent": "motion-video-setup"})
    with urllib.request.urlopen(req, timeout=300) as r, open(dst + ".part", "wb") as fh:
        shutil.copyfileobj(r, fh)
    os.replace(dst + ".part", dst)


# ---------------- hiệu ứng âm thanh ----------------
SR = 44100


def save(name, samples):
    os.makedirs(os.path.join(PUB, "sfx"), exist_ok=True)
    peak = max(1e-9, max(abs(s) for s in samples))
    with wave.open(os.path.join(PUB, "sfx", name + ".wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(32000 * 0.9 * s / peak)) for s in samples))


def env(t, a, d):
    return min(1.0, t / a) * math.exp(-t / d) if a > 0 else math.exp(-t / d)


def tone(dur, f0, f1=None, a=0.002, d=0.1, harm=(1,), noise=0.0, seed=1):
    rnd = random.Random(seed)
    out, ph = [], 0.0
    f1 = f0 if f1 is None else f1
    for i in range(int(dur * SR)):
        t = i / SR
        f = f0 * (f1 / f0) ** (t / dur)
        ph += 2 * math.pi * f / SR
        s = sum(math.sin(ph * h) / h for h in harm)
        s += noise * (rnd.random() * 2 - 1)
        out.append(s * env(t, a, d))
    return out


def noise_sweep(dur, lo, hi, a, d, seed=2):
    """nhiễu lọc một cực, tần số cắt quét lo→hi (whoosh, gió)"""
    rnd = random.Random(seed)
    out, y = [], 0.0
    for i in range(int(dur * SR)):
        t = i / SR
        fc = lo + (hi - lo) * math.sin(math.pi * t / dur)
        k = 1 - math.exp(-2 * math.pi * fc / SR)
        y += k * ((rnd.random() * 2 - 1) - y)
        out.append(y * env(t, a, d))
    return out


def mix(*parts):
    n = max(len(p) for p in parts)
    return [sum(p[i] for p in parts if i < len(p)) for i in range(n)]


def at(sec, part):
    return [0.0] * int(sec * SR) + part


def make_sfx():
    save("ting", tone(0.45, 2093, a=0.001, d=0.12, harm=(1, 2.76, 5.4)))
    save("pop", tone(0.35, 900, 260, a=0.001, d=0.05))
    save("boom", mix(tone(1.6, 110, 38, a=0.003, d=0.35, harm=(1, 2)), noise_sweep(1.6, 60, 300, 0.002, 0.25)))
    save("whoosh", noise_sweep(0.6, 300, 4000, 0.18, 0.25))
    save("crash", mix(noise_sweep(1.2, 2000, 9000, 0.001, 0.3, 5), tone(1.2, 180, 90, d=0.2)))
    save("drum", mix(tone(0.6, 150, 55, a=0.001, d=0.12), noise_sweep(0.6, 400, 1500, 0.001, 0.04, 7)))
    save("whistle", tone(0.8, 1800, 2400, a=0.05, d=0.5))
    save("twang", tone(0.9, 220, 180, a=0.001, d=0.3, harm=(1, 2, 3, 4)))
    save("wind", noise_sweep(3.0, 150, 700, 1.0, 2.5, 9))
    save("knock", mix(*[at(k * 0.22, tone(0.2, 180, 120, a=0.001, d=0.03, noise=0.6, seed=k)) for k in range(3)]))
    save("keng", tone(1.2, 1250, a=0.001, d=0.4, harm=(1, 2.4, 3.9, 6.1)))
    save("drip", tone(0.25, 700, 1600, a=0.001, d=0.05))
    save("flush", noise_sweep(1.8, 200, 1200, 0.3, 0.9, 11))
    save("gallop", mix(*[at(k * 0.16 + (0.06 if k % 2 else 0), tone(0.12, 120, 80, a=0.001, d=0.025, noise=0.4, seed=k))
                         for k in range(10)]))
    print("  đã tạo 14 hiệu ứng âm thanh trong public/sfx/")


def make_music():
    """nhạc nền tâm linh tạm: tiếng ù trầm + gió, 40 giây, lặp được. Nên thay bằng nhạc dark ambient CC0."""
    dst = os.path.join(PUB, "music", "tam-linh.wav")
    if os.path.exists(dst):
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    dur, rnd, y = 40.0, random.Random(3), 0.0
    out = []
    for i in range(int(dur * SR)):
        t = i / SR
        lfo = 0.6 + 0.4 * math.sin(2 * math.pi * t / dur * 4)
        s = 0.5 * math.sin(2 * math.pi * 55 * t) + 0.3 * math.sin(2 * math.pi * 82.4 * t + math.sin(t * 0.7))
        s += 0.15 * math.sin(2 * math.pi * 110.6 * t) * math.sin(2 * math.pi * t / dur * 2) ** 2
        y += 0.02 * ((rnd.random() * 2 - 1) - y)
        out.append((s * lfo + 2.5 * y) * min(1.0, t / 2, (dur - t) / 2))
    peak = max(abs(s) for s in out)
    with wave.open(dst, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(20000 * s / peak)) for s in out))
    print("  đã tạo nhạc nền tạm public/music/tam-linh.wav")


def make_paper():
    dst = os.path.join(PUB, "textures", "paper.png")
    if os.path.exists(dst):
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    ff = shutil.which("ffmpeg")
    if not ff:
        try:
            import imageio_ffmpeg
            ff = imageio_ffmpeg.get_ffmpeg_exe()
        except ImportError:
            print("  (bỏ qua texture giấy: chưa có ffmpeg)")
            return
    subprocess.run([ff, "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0xf3e7c9:s=1080x1920",
                    "-vf", "noise=alls=28:allf=u,boxblur=1", "-frames:v", "1", dst], check=True)


def main():
    print("Font…")
    for name, path in FONTS.items():
        get(GF + urllib.parse.quote(path), os.path.join(PUB, "fonts", name))
    print("Hiệu ứng âm thanh…")
    make_sfx()
    make_music()
    make_paper()
    if "--maps" in sys.argv:
        print("Bản đồ Natural Earth (khoảng 35 MB)…")
        nd = os.path.join(ROOT, "data", "natural-earth")
        get(NE + "ne_10m_land.geojson", os.path.join(nd, "ne_10m_land.geojson"))
        get(NE + "ne_10m_admin_0_countries.geojson", os.path.join(nd, "ne_10m_admin_0_countries.geojson"))
        os.makedirs(os.path.join(PUB, "geo"), exist_ok=True)
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "geo_world.py"),
                        os.path.join(nd, "ne_10m_land.geojson"), "eurasia", "10", "155", "0", "1176.13",
                        "karakorum=102.80,47.20", "onon=110.51,48.80", "zhongdu=116.40,39.90",
                        "samarkand=66.97,39.66", "urgench=60.60,42.30", "sudak=34.97,44.85", "kalka=37.50,47.50",
                        "xian=108.90,34.30", "constantinople=28.98,41.00", "tabriz=46.30,38.10",
                        "kiev=30.50,50.45", "baghdad=44.40,33.30"], check=True)
    print("Xong.")


if __name__ == "__main__":
    main()
