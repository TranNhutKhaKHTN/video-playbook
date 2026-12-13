// MẪU video kể chuyện 2.5D 16:9 — chép thành src/videos/<Ten>.tsx rồi sửa danh sách cảnh.
// Rút gọn từ VongChiDo.tsx (truyện ma lai). Tham chiếu trường: xem SKILL.md.
import timeline from "../../public/<slug>/timeline.json";
import { Timeline } from "../lib/kit";
import { SceneCfg, makeStory } from "../lib/langStory";

const E = "eerie" as const;
const BOY = { k: "boy", x: 760, y: 900, s: 1.35 } as const;
const LANH = { k: "lanh", x: 1180, y: 890, s: 1.35 } as const;
const MAY = { k: "may", x: 960, y: 900, s: 1.3 } as const;

const S: SceneCfg[] = [
  // --- hook
  { b: "b01", set: "house", tod: E, cam: [1.0, 1.2, 960, 560], thorns: "full", fog: 0.25, ml: [300, 300, 1500, 250, 0.75] },
  { b: "b02", set: "house", tod: E, cam: [1.3, 1.5, 960, 460], ml: [900, 380, 1020, 360, 1.1], mlTurn: [0, 0.15] },
  // --- mô tả ma lai
  { b: "b03", set: "road", tod: E, cam: [1.1, 1.0, 960, 600], fog: 0.3 },
  { b: "b04", set: "house", tod: "dusk", cam: [1.05, 1.12], a: [{ k: "me", x: 600, y: 900, s: 1.15, hold: "basket", ar: 40 }, { k: "m2", x: 960, y: 910, s: 1.15, hold: "sack", ar: 30 }, { k: "w2", x: 1320, y: 900, s: 1.15 }] },
  { b: "b05", set: "card", card: "neck" },
  { b: "b06", set: "room", tod: E, cam: [1.05, 1.2, 860, 700], dim: 0.2, bed: { x: 960, y: 920, mode: "headless" }, ml: [720, 760, 760, 420, 0.75], mlTurn: [0, 0] },
  { b: "b07", set: "house", tod: E, cam: [1.1, 1.2, 960, 500], fog: 0.35, ml: [560, 420, 1320, 360, 0.95] },
  { b: "b08", set: "room", tod: E, cam: [1.1, 1.3, 900, 760], dim: 0.25, bed: { x: 960, y: 920, mode: "cover" } },
  { b: "b09", set: "house", tod: E, cam: [1.15, 1.25, 1000, 500], ml: [1350, 330, 1020, 440, 0.9] },
  { b: "b10", set: "house", tod: E, cam: [1.0, 1.1, 960, 500], fog: 0.3, ml: [420, 300, 1460, 290, 0.7] },
  { b: "b11", set: "road", tod: "grey", cam: [1.0, 1.08], ml: [300, 320, 1600, 520, 0.6] },
  { b: "b12", set: "room", tod: E, cam: [1.2, 1.45, 760, 780], dim: 0.25, bed: { x: 960, y: 920, mode: "headless" } },
  { b: "b13", set: "house", tod: E, cam: [1.6, 1.85, 960, 420], thorns: "full" },
  // --- cô Mây bị nghi
  { b: "b14", set: "road", tod: "dusk", cam: [1.0, 1.1], a: [{ ...MAY, x: 1200, walk: [900], e: "sad" }, { k: "w1", x: 420, y: 920, s: 1.1, e: "side", ar: 60 }, { k: "w3", x: 640, y: 930, s: 1.1, e: "smug", f: true }], whisper: ["ma lai…", "cô Mây…"] },
  { b: "b15", set: "house", tod: "dusk", cam: [1.4, 1.6, 960, 620], a: [{ ...MAY, e: "sad" }] },
  { b: "b16", set: "road", tod: "dusk", cam: [1.0, 1.08], a: [{ ...MAY, x: 1300, e: "sad" }, { k: "son", x: 900, y: 940, s: 0.95, e: "sad", walk: [300] }, { k: "girl", x: 1000, y: 950, s: 0.95, e: "sad", walk: [420] }, { k: "m2", x: 560, y: 920, s: 1.1, e: "smug" }] },
  { b: "b17", set: "room", tod: "dusk", cam: [1.05, 1.15], a: [{ k: "chi", x: 820, y: 900, s: 1.3, e: "smile" }, { k: "me", x: 1200, y: 900, s: 1.25, e: "calm", f: true }] },
  { b: "b18", set: "house", tod: "dusk", cam: [1.1, 1.25, 960, 560], thorns: "full", a: [{ k: "me", x: 960, y: 900, s: 1.25, e: "calm", ar: 160, al: -160 }] },
  { b: "b19", set: "house", tod: "dusk", cam: [1.0, 1.1], thorns: "full", a: [{ ...LANH, x: 1500, walk: [1100], e: "smile" }, { k: "me", x: 700, y: 900, s: 1.2, e: "smile" }] },
  { b: "b20", set: "room", tod: "dusk", cam: [1.15, 1.3, 960, 700], thorns: "full", a: [{ ...LANH, e: "smile", talk: true, f: true }, { k: "me", x: 720, y: 900, s: 1.25, e: "calm" }] },
  // --- đêm sinh
  { b: "b21", set: "room", tod: E, cam: [1.05, 1.15], dim: 0.2, thorns: "full", a: [{ k: "chi", x: 820, y: 900, s: 1.3, e: "cry" }, { ...LANH, e: "calm", f: true }] },
  { b: "b22", set: "room", tod: E, cam: [1.1, 1.2], thorns: "full", a: [{ ...LANH, x: 1100, e: "smile", hold: "baby", ar: 50, f: true }, { k: "chi", x: 760, y: 900, s: 1.3, e: "smile" }, { k: "me", x: 1450, y: 905, s: 1.2, e: "smile" }] },
  { b: "b23", set: "house", tod: E, cam: [1.1, 1.25, 700, 640], fog: 0.3, a: [{ ...BOY, x: 640, e: "side" }] },
  { b: "b24", set: "house", tod: E, cam: [1.2, 1.55, 1160, 380], ml: [1160, 340, 1170, 330, 0.45], mlTurn: [0, 0] },
  { b: "b25", set: "house", tod: E, cam: [1.0, 1.05, 960, 480], scare: 0.55, ml: [960, 380, 960, 370, 1.5], mlTurn: [0, 1] },
  { b: "b26", set: "house", tod: E, cam: [1.0, 1.0, 960, 480], dim: 0.15, ml: [960, 180, 960, 150, 1.7] },
  { b: "b27", set: "house", tod: E, cam: [1.05, 1.15, 860, 480], thorns: "full", ml: [200, 260, 820, 440, 1.0] },
  { b: "b28", set: "house", tod: E, cam: [1.4, 1.6, 850, 470], thorns: "full", ml: [840, 440, 860, 440, 1.0], mlSnag: 0.1 },
  { b: "b29", set: "house", tod: E, cam: [1.1, 1.0, 960, 480], thorns: "half", ml: [860, 440, 2000, 60, 0.9] },
  // --- cô Mây vô tội
  { b: "b30", set: "road", tod: "grey", cam: [1.0, 1.1], a: [{ k: "m2", x: 300, y: 930, s: 1.1, e: "smug", walk: [800] }, { k: "man", x: 120, y: 940, s: 1.1, e: "side", walk: [620] }, { k: "w1", x: 0, y: 920, s: 1.1, e: "side", walk: [480] }] },
  { b: "b31", set: "house", tod: "grey", cam: [1.1, 1.25, 960, 620], a: [{ ...MAY, e: "cry" }, { k: "m2", x: 640, y: 910, s: 1.2, e: "smug", ar: -110 }, { k: "w1", x: 1300, y: 910, s: 1.15, e: "side", f: true }] },
  { b: "b32", set: "card", card: "scar" },
  { b: "b33", set: "house", tod: "grey", cam: [1.05, 1.0], a: [{ ...MAY, e: "sad" }, { k: "m2", x: 640, y: 910, s: 1.15, e: "sad", walk: [120] }, { k: "w1", x: 1300, y: 910, s: 1.15, e: "sad", walk: [1800] }] },
  { b: "b34", set: "room", tod: E, cam: [1.4, 1.6, 760, 600], dim: 0.2, a: [{ ...BOY, e: "side" }] },
  { b: "b35", set: "house", tod: E, cam: [1.6, 1.85, 850, 470], thorns: "half", fog: 0.25 },
  { b: "b36", set: "room", tod: E, cam: [1.2, 1.45, 1300, 560], thorns: "half", dim: 0.3, a: [{ ...LANH, x: 1400, e: "smug" }] },
  // --- nhà bà mụ
  { b: "b37", set: "road", tod: E, cam: [1.0, 1.1], fog: 0.35, a: [{ ...BOY, x: 500, s: 1.1, walk: [1150, 820, 0.7], e: "side" }] },
  { b: "b38", set: "room", tod: E, cam: [1.0, 1.25, 860, 760], dim: 0.3, bed: { x: 960, y: 920, mode: "cover" } },
  { b: "b39", set: "room", tod: E, cam: [1.15, 1.3, 860, 760], dim: 0.25, bed: { x: 960, y: 920, mode: "cover", pull: [0, 0.5] }, a: [{ ...BOY, x: 1400, e: "side", ar: -70, f: true }] },
  { b: "b40", set: "room", tod: E, cam: [1.4, 1.8, 760, 760], scare: 0.35, dim: 0.2, bed: { x: 960, y: 920, mode: "headless", pull: [0.5, 0.5] } },
  { b: "b41", set: "room", tod: E, cam: [1.6, 1.8, 1400, 600], dim: 0.25, a: [{ ...BOY, x: 1400, e: "cry", f: true }] },
  { b: "b42", set: "house", tod: "grey", cam: [1.0, 1.1, 960, 560], fog: 0.35 },
  { b: "b43", set: "room", tod: E, cam: [1.3, 1.45, 1100, 560], dim: 0.25, a: [{ ...BOY, x: 900, e: "side" }], ml: [1700, 260, 1350, 320, 0.9], mlTurn: [0, 1] },
  { b: "b44", set: "room", tod: E, cam: [1.05, 1.1], dim: 0.2, bed: { x: 960, y: 920, mode: "cover" }, a: [{ ...BOY, x: 1300, walk: [2100], e: "cry" }] },
  { b: "b45", set: "room", tod: "grey", cam: [1.05, 1.15], bed: { x: 960, y: 920, mode: "dead" }, a: [{ k: "m2", x: 1450, y: 905, s: 1.15, e: "sad" }, { k: "w2", x: 1700, y: 910, s: 1.1, e: "sad", f: true }] },
  { b: "b46", set: "room", tod: "grey", cam: [1.4, 1.6, 760, 800], bed: { x: 960, y: 920, mode: "dead" } },
  { b: "b47", set: "room", tod: "grey", cam: [1.9, 2.1, 720, 800], dim: 0.15, bed: { x: 960, y: 920, mode: "dead" } },
  { b: "b48", set: "card", card: "neck" },
  { b: "b49", set: "house", tod: "dusk", cam: [1.05, 1.15], a: [{ ...MAY, e: "sad", ar: 160, al: -160 }, { k: "m2", x: 600, y: 910, s: 1.15, e: "sad", bow: 12 }, { k: "w1", x: 1320, y: 910, s: 1.15, e: "sad", bow: -12 }] },
  // --- kết
  { b: "b50", set: "house", tod: "dusk", cam: [1.05, 1.15], a: [{ k: "man", x: 760, y: 900, s: 1.3, e: "smile" }, { k: "son", x: 1150, y: 920, s: 1.2, e: "smile", ar: 120 }] },
  { b: "b51", set: "house", tod: "dusk", cam: [1.3, 1.45, 1150, 680], a: [{ k: "son", x: 1150, y: 920, s: 1.2, e: "smile" }] },
  { b: "b52", set: "room", tod: E, cam: [1.2, 1.4, 1450, 560], dim: 0.2, a: [{ k: "son", x: 1450, y: 900, s: 1.2, e: "dot" }] },
  { b: "b53", set: "room", tod: E, cam: [1.6, 1.8, 760, 580], dim: 0.3, a: [{ k: "man", x: 760, y: 900, s: 1.3, e: "side" }] },
  { b: "b54", set: "card", card: "neck", scare: 0.55 },
];

export const TenVideo = makeStory(timeline as Timeline, "<slug>", S, {
  anton: true,
  kicker: "TRUYỆN MA",
  title: "VÒNG\nCHỈ ĐỎ",
  subtitle: "Đêm chị tôi sinh con, có một\ncái đầu bay trên mái nhà",
  horror: true,
  musicFile: "tl-19-mac-do-do-di-dam-tang/music.mp3",
  music: 0.15,
});
