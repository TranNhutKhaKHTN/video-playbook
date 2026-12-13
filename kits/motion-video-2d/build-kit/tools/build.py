"""Kịch bản → giọng đọc + mốc thời gian cho Remotion (bản chạy trên mọi máy).

  python tools/build.py scripts/<slug>.json

Biến môi trường (hoặc file .env ở gốc dự án):
  TTS_BACKEND   voicestudio (mặc định) | edge (miễn phí, dự phòng) | openai
  TTS_VOICE     edge: vi-VN-NamMinhNeural (mặc định) | vi-VN-HoaiMyNeural
                voicestudio/openai: id giọng (nếu trống thì lấy "voice" trong script)
  TTS_URL       voicestudio/openai: gốc API kiểu OpenAI (mặc định http://127.0.0.1:3900)
  TTS_API_KEY   openai: khoá API.  TTS_MODEL: openai: tts-1 / gpt-4o-mini-tts…
  WHISPER       auto (mặc định) | mlx | faster | off   (off = chia mốc theo độ dài chữ)
  WHISPER_MODEL faster-whisper: small (mặc định) | medium | large-v3

Kết quả: public/<slug>/voice.wav + public/<slug>/timeline.json
(mốc bắt đầu/độ dài từng beat + cụm phụ đề ngắn kiểu Shorts). Cache: cache/<slug>/tts/.
"""
import asyncio
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import urllib.request
import wave

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RATE = 24000


def load_env():
    p = os.path.join(ROOT, ".env")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"'))


load_env()
BACKEND = os.environ.get("TTS_BACKEND", "voicestudio").lower()


def ffmpeg():
    p = os.environ.get("FFMPEG") or shutil.which("ffmpeg")
    if p:
        return p
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("✗ Không thấy ffmpeg. Cài ffmpeg, hoặc: pip install imageio-ffmpeg")


FF = ffmpeg()


def run(cmd):
    subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)


def to_wav(src, dst):
    """→ 24 kHz mono 16-bit, cắt khoảng lặng đầu/cuối để xếp mốc chính xác."""
    run([FF, "-v", "error", "-y", "-i", src, "-af",
         "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
         "silenceremove=start_periods=1:start_threshold=-45dB,areverse",
         "-ar", str(RATE), "-ac", "1", "-c:a", "pcm_s16le", dst])


# ---------------- TTS ----------------
def tts(text, cfg, speed, seed, cache):
    os.makedirs(cache, exist_ok=True)
    voice = os.environ.get("TTS_VOICE") or (cfg.get("edge_voice") if BACKEND == "edge" else None) \
        or (cfg.get("voice") if BACKEND != "edge" else None) or "vi-VN-NamMinhNeural"
    key = hashlib.sha1(json.dumps([BACKEND, text, voice, speed, seed], ensure_ascii=False).encode()).hexdigest()[:16]
    path = os.path.join(cache, key + ".wav")
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return path
    raw = path + ".raw"
    if BACKEND == "edge":
        try:
            import edge_tts
        except ImportError:
            sys.exit("✗ Thiếu edge-tts: pip install edge-tts")
        rate = f"{round((speed - 1) * 100):+d}%"

        async def go():
            await edge_tts.Communicate(text, voice, rate=rate).save(raw)
        for attempt in range(3):
            try:
                asyncio.run(go())
                break
            except Exception as e:
                if attempt == 2:
                    sys.exit(f"✗ Edge TTS lỗi: {e}")
    else:
        url = os.environ.get("TTS_URL", "http://127.0.0.1:3900").rstrip("/")
        if BACKEND == "voicestudio":
            body = {"model": "omnivoice", "voice": voice, "language": "vi", "response_format": "wav",
                    "num_step": cfg.get("num_step", 32), "speed": speed, "input": text, "seed": seed}
        else:
            url = os.environ.get("TTS_URL", "https://api.openai.com").rstrip("/")
            body = {"model": os.environ.get("TTS_MODEL", "gpt-4o-mini-tts"), "voice": voice,
                    "response_format": "wav", "speed": speed, "input": text}
        headers = {"Content-Type": "application/json"}
        if os.environ.get("TTS_API_KEY"):
            headers["Authorization"] = "Bearer " + os.environ["TTS_API_KEY"]
        req = urllib.request.Request(url + "/v1/audio/speech", data=json.dumps(body, ensure_ascii=False).encode(),
                                     headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                open(raw, "wb").write(r.read())
        except Exception as e:
            sys.exit(f"✗ Không gọi được TTS ({url}): {e}")
    to_wav(raw, path)
    os.remove(raw)
    return path


# ---------------- Whisper (mốc từng từ) ----------------
_fw = None


def whisper_words(wav):
    out = wav + ".words.json"
    if os.path.exists(out):
        return json.load(open(out, encoding="utf-8"))
    mode = os.environ.get("WHISPER", "auto").lower()
    words = []
    if mode in ("auto", "mlx"):
        try:
            import mlx_whisper
            r = mlx_whisper.transcribe(wav, path_or_hf_repo="mlx-community/whisper-large-v3-mlx",
                                       language="vi", word_timestamps=True)
            words = [{"w": w["word"].strip(), "s": w["start"], "e": w["end"]}
                     for seg in r["segments"] for w in seg["words"]]
            mode = "done"
        except ImportError:
            if mode == "mlx":
                sys.exit("✗ Thiếu mlx-whisper: pip install mlx-whisper")
    if mode in ("auto", "faster"):
        global _fw
        try:
            from faster_whisper import WhisperModel
        except ImportError:
            print("   (chưa cài faster-whisper → chia mốc theo độ dài chữ)")
            WhisperModel = None
        if WhisperModel:
            if _fw is None:
                _fw = WhisperModel(os.environ.get("WHISPER_MODEL", "small"), device="auto", compute_type="int8")
            segs, _ = _fw.transcribe(wav, language="vi", word_timestamps=True)
            words = [{"w": w.word.strip(), "s": w.start, "e": w.end} for s in segs for w in s.words]
    json.dump(words, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    return words


def words_of(t):
    return re.findall(r"\w+", unicodedata.normalize("NFC", t.lower()), flags=re.UNICODE)


_FOLD = (("tr", "ch"), ("gi", "d"), ("r", "d"), ("s", "x"))


def fold(w):
    for a, b in _FOLD:
        if w.startswith(a):
            return b + w[len(a):]
    return w


def norm(t):
    w = words_of(t)
    return fold(w[0]) if w else ""


def wav_len(p):
    with wave.open(p) as w:
        return w.getnframes() / w.getframerate()


def aligned_times(wav, text):
    """(toks, [(start, end)]) cho chữ hiển thị theo mốc Whisper; từ không khớp thì nội suy theo độ dài."""
    toks = text.split()
    ww = whisper_words(wav)
    total = wav_len(wav)
    times = [None] * len(toks)
    sm = difflib.SequenceMatcher(None, [norm(t) for t in toks], [norm(w["w"]) for w in ww], autojunk=False)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            times[a + k] = (ww[b + k]["s"], ww[b + k]["e"])
    i = 0
    while i < len(toks):
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < len(toks) and times[j] is None:
            j += 1
        lo = times[i - 1][1] if i > 0 else 0.0
        hi = times[j][0] if j < len(toks) else total
        hi = max(hi, lo + 0.05 * (j - i))
        wsum = sum(len(toks[k]) + 2 for k in range(i, j))
        t = lo
        for k in range(i, j):
            dt = (hi - lo) * (len(toks[k]) + 2) / wsum
            times[k] = (t, t + dt)
            t += dt
        i = j
    return toks, times


def heard_score(text, wav):
    ww = whisper_words(wav)
    a, b = [fold(w) for w in words_of(text)], [fold(w) for x in ww for w in words_of(x["w"])]
    return difflib.SequenceMatcher(None, a, b).ratio(), [w for w in a if w not in b]


def best_take(beat, cfg, speed, cache):
    """takes > 1 (chỉ có ý nghĩa với voicestudio): đọc nhiều bản, giữ bản Whisper nghe khớp nhất."""
    text = beat["text"].strip()
    takes = int(beat.get("takes", cfg.get("takes", 1))) if BACKEND == "voicestudio" else 1
    base = int(beat.get("seed", cfg.get("seed", 1000)))
    best = None
    for k in range(takes):
        w = tts(text, cfg, speed, base + k * 7919, cache)
        if takes == 1:
            return w
        r, miss = heard_score(text, w)
        if beat.get("sub"):
            r2, miss2 = heard_score(beat["sub"], w)
            if r2 > r:
                r, miss = r2, miss2
        if best is None or r > best[0]:
            best = (r, w, miss)
        if r >= 0.995:
            break
    r, w, miss = best
    print(f"   {r * 100:5.1f}%  {text[:40]}…" + (f"  ⚠ nghe chưa rõ: {', '.join(miss[:6])}" if miss else ""))
    return w


# ---------------- Chia cụm phụ đề ----------------
NO_BREAK = {"chuẩn bị", "thị trường", "hàng trăm", "hàng nghìn", "cực kỳ", "hoàn toàn", "đầu tiên",
            "cuối cùng", "kiểm tra", "thế nào", "không bị", "bên trong", "liên tục", "hôm nay",
            "bao nhiêu", "thế kỷ", "triệu người", "triệu dân", "da đầu", "dầu gội", "nhận lương"}


def _bad_break(toks, k):
    return " ".join(words_of(toks[k - 1] + " " + toks[k])) in NO_BREAK


def _split_phrase(idx, toks, max_words, max_chars):
    text_len = len(" ".join(toks[i] for i in idx))
    n = max(1, -(-len(idx) // max_words), -(-text_len // max_chars))
    if n == 1:
        return [idx]
    target = text_len / n
    out, start = [], 0
    for _ in range(n - 1):
        best, best_cost = None, None
        for k in range(start + 1, len(idx) - 1):
            acc = len(" ".join(toks[i] for i in idx[start:k]))
            if k - start < 2 or len(idx) - k < 2:
                continue
            cost = abs(acc - target) + (25 if _bad_break(toks, idx[k]) else 0)
            if best_cost is None or cost < best_cost:
                best, best_cost = k, cost
        if best is None:
            break
        out.append(idx[start:best])
        start = best
    out.append(idx[start:])
    return out


def cues_for(text, wav, offset, max_words=6, max_chars=22):
    """Cụm phụ đề ngắn: ngắt ở dấu câu, cụm dài thì chia đều, cụm 1–2 từ gộp vào cụm sau."""
    toks, times = aligned_times(wav, text)
    phrases, cur = [], []
    for i, t in enumerate(toks):
        cur.append(i)
        if re.search(r"[,.;:!?…]$", t):
            phrases.append(cur)
            cur = []
    if cur:
        phrases.append(cur)
    merged = []
    for ph in phrases:
        if merged and len(merged[-1]) <= 2 and len(" ".join(toks[i] for i in merged[-1] + ph)) <= max_chars \
                and not re.search(r"[.!?…]$", toks[merged[-1][-1]]):
            merged[-1] = merged[-1] + ph
        else:
            merged.append(ph)
    cues = []
    for ph in merged:
        for part in _split_phrase(ph, toks, max_words, max_chars):
            cues.append([offset + times[part[0]][0], offset + times[part[-1]][1], " ".join(toks[i] for i in part)])
    return cues


# ---------------- Ghép ----------------
def main(script):
    cfg = json.load(open(script, encoding="utf-8"))
    NO_BREAK.update(" ".join(words_of(x)) for x in cfg.get("no_break", []))
    slug = cfg["slug"]
    cache = os.path.join(ROOT, "cache", slug, "tts")
    out_dir = os.path.join(ROOT, "public", slug)
    os.makedirs(out_dir, exist_ok=True)
    speed = float(cfg.get("speed", 1.0))
    gap, lead, tail = (float(cfg.get(k, d)) for k, d in (("gap", 0.25), ("lead", 0.1), ("tail", 1.5)))

    print(f"Đọc {len(cfg['beats'])} beat (TTS {BACKEND}, tốc độ {speed})…")
    wavs = [best_take(b, cfg, speed, cache) for b in cfg["beats"]]

    beats, cues, frames, t = [], [], [], lead
    frames.append(b"\0\0" * int(lead * RATE))
    for b, w in zip(cfg["beats"], wavs):
        with wave.open(w) as fh:
            pcm = fh.readframes(fh.getnframes())
        dur = len(pcm) / 2 / RATE
        beats.append({"id": b["id"], "text": b["text"], "start": round(t, 3), "dur": round(dur, 3)})
        bc = cues_for(b.get("sub", b["text"]), w, t)
        for k in range(len(bc) - 1):
            bc[k][1] = bc[k + 1][0]  # cụm kéo tới đầu cụm kế để không nháy trống
        cues += [{"start": round(s, 3), "end": round(e, 3), "text": txt} for s, e, txt in bc]
        frames.append(pcm)
        pause = float(b.get("pause", gap))
        frames.append(b"\0\0" * int(pause * RATE))
        t += dur + pause
    frames.append(b"\0\0" * int(tail * RATE))
    total = t + tail

    with wave.open(os.path.join(out_dir, "voice.wav"), "wb") as fh:
        fh.setnchannels(1)
        fh.setsampwidth(2)
        fh.setframerate(RATE)
        fh.writeframes(b"".join(frames))
    json.dump({"slug": slug, "title": cfg.get("title", slug), "duration": round(total, 3),
               "beats": beats, "cues": cues},
              open(os.path.join(out_dir, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for b in beats:
        print(f"  {b['start']:6.2f}s  +{b['dur']:.2f}s  {b['id']:7}  {b['text']}")
    for c in cues:
        print(f"     {c['start']:6.2f}–{c['end']:6.2f}  {c['text']}")
    print(f"Tổng {total:.1f}s → public/{slug}/voice.wav + timeline.json")


if __name__ == "__main__":
    main(sys.argv[1])
