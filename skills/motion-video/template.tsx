// MẪU KHUNG video motion — sao chép thành motion-video/src/videos/<TenVideo>.tsx rồi sửa.
// Mốc thời gian theo public/<slug>/timeline.json (tạo bằng tools/build.py scripts/<slug>.json).
import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile } from "remotion";
import timeline from "../../public/SLUG/timeline.json";
import { BigText, C, Captions, Paper, SANS, SmallCaps, Timeline, kf, makeT, usePop, useTime } from "../lib/kit";
import { LOOKS, Person, Sticker, Expr } from "../lib/people";
import { Bubble, CircleWipe } from "../lib/stages";
import { MarketBg } from "../lib/market";
import { Thumbnail, THUMB_UNTIL } from "../lib/thumb";
// Bản đồ: import geoJson from "../../public/geo/world.json"; + CountryMap/RegionMap, projector, lerpCam, toScreen (xem DeQuocAnh.tsx / TrungQuoc.tsx)

const TL = timeline as Timeline;
const T = makeT(TL);
const INK = C.ink;

/** lò xo thuần — dùng được trong điều kiện (khác usePop là hook) */
const pop = (t: number, at: number) => {
  const k = t - at;
  if (k <= 0) return 0;
  return 1 - Math.exp(-k * 9) * Math.cos(k * 14);
};
const idle = (t: number, seed: number, amp = 1.5) => Math.sin(t * 2.2 + seed * 1.7) * amp;

const Sfx: React.FC<{ at: number; src: string; volume?: number; dur?: number }> = ({ at, src, volume = 0.5, dur = 90 }) => (
  <Sequence from={Math.max(0, Math.round(at * 30))} durationInFrames={dur} layout="none">
    <Audio src={staticFile(`sfx/${src}.wav`)} volume={volume} />
  </Sequence>
);
const Svg: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
    {children}
  </svg>
);
/** nhân vật đứng (chân ở y), bật lên lúc at, biến mất lúc until */
const Stand: React.FC<{ x: number; y?: number; at: number; until: number; look: keyof typeof LOOKS; expr?: Expr; armR?: number; armL?: number; flip?: boolean; scale?: number; seed?: number }> = ({
  x, y = 1335, at, until, look, expr = "neutral", armR, armL, flip, scale = 1.3, seed = 0,
}) => {
  const t = useTime();
  const p = usePop(at, 11);
  if (t < at || t > until) return null;
  const out = kf(t, [until - 0.25, until], [1, 0]);
  return (
    <Sticker x={x} y={y} scale={scale * p * out} rotate={idle(t, seed)} flip={flip}>
      <Person look={LOOKS[look]} expr={expr} armR={armR} armL={armL} />
    </Sticker>
  );
};
/** tiêu đề phía trên (hỗ trợ \n) */
const Head: React.FC<{ text: string; at: number; color?: string; size?: number }> = ({ text, at, color = C.gold, size = 60 }) => {
  const t = useTime();
  if (t < at) return null;
  return (
    <div style={{ position: "absolute", top: 140, left: 40, right: 40, textAlign: "center", whiteSpace: "pre-line", transform: `scale(${pop(t, at)})`, fontFamily: SANS, fontWeight: 900, fontSize: size, lineHeight: 1.12, color, WebkitTextStroke: `11px ${INK}`, paintOrder: "stroke fill" }}>
      {text}
    </div>
  );
};

export const TenVideo: React.FC = () => {
  const t = useTime();
  const end = TL.duration;
  const thumb = t < THUMB_UNTIL;

  // ---------- mốc (chỉ lấy từ timeline) ----------
  const tHook = T.start("hook");
  const tKey = T.cue("chữ trong phụ đề", tHook);
  const tStep1 = T.start("step1");

  return (
    <AbsoluteFill style={{ background: "#8fcbe8" }}>
      <Audio src={staticFile("SLUG/voice.wav")} />
      <Sfx at={tKey} src="drum" volume={0.45} />
      <Sfx at={tStep1 - 0.15} src="whoosh" volume={0.3} />

      {/* ===== cảnh mở đầu (cũng là nền thumbnail) ===== */}
      {t < tStep1 + 0.5 && (
        <>
          <MarketBg />
          {!thumb && <Svg>{/* đồ vật cảnh đầu */}</Svg>}
          <Stand x={220} at={thumb ? -1 : tHook} until={tStep1 + 0.5} look="worker" expr="happy" />
          <Paper opacity={0.25} />
        </>
      )}

      {/* ===== cảnh 1 ===== */}
      <CircleWipe at={tStep1 - 0.15} until={end + 1} x={540} y={1000}>
        <MarketBg />
        <Svg>{/* … */}</Svg>
        <Bubble text="Câu thoại!" x={540} y={1000} at={tStep1 + 0.5} until={end} size={34} />
      </CircleWipe>

      {/* ===== chữ phía trên (y 100–360) ===== */}
      {!thumb && t < tStep1 && <BigText text="CÂU HỎI MỞ ĐẦU?" y={150} size={100} scale={pop(t, tHook + 0.1)} />}
      {t >= tStep1 && <Head text={"BƯỚC 1: …"} at={tStep1 + 0.1} />}
      {t >= tStep1 && <SmallCaps text="DÒNG PHỤ" y={300} size={28} />}

      {/* phụ đề 1408–1560: không đặt thứ quan trọng ở đây */}
      {!thumb && <Captions cues={TL.cues} />}
      <div style={{ position: "absolute", top: 1600, left: 60, right: 60, textAlign: "center", fontFamily: SANS, fontWeight: 600, fontSize: 19, color: INK, opacity: 0.8 * kf(t, [end - 2.5, end - 2.1], [0, 1]) }}>
        Nguồn: …
      </div>

      {/* thumbnail = khung đầu (đặt cuối cùng để nằm trên) */}
      <Thumbnail
        kicker="GIẢI THÍCH CỰC DỄ HIỂU"
        title="TIÊU ĐỀ"
        titleSize={170}
        subtitle={"PHỤ ĐỀ DÒNG 1\nDÒNG 2?"}
        badge="NHÃN NHẤN"
        heroY={1300}
        hero={<g transform="scale(1.4)">{/* đồ vật/nhân vật chính */}</g>}
      />
    </AbsoluteFill>
  );
};
