// render_node.mjs — Node-canvas renderer: draws every frame with src/art.js and
// pipes raw RGBA frames into ffmpeg. Used on PC when Remotion fails, and as the
// fallback on Termux. Same art.js drives Remotion, so the look is identical.
// Usage: node scripts/render_node.mjs
import pkg from '@napi-rs/canvas'; // CJS module — named ESM imports fail; destructure the default export
const { createCanvas, GlobalFonts } = pkg;
import { spawn } from 'child_process';
import fs from 'fs';
import { build, drawFrame, setVisemes } from '../src/art.js';
import { setWords, drawCaptions } from '../src/captions-draw.js';

const tl = JSON.parse(fs.readFileSync('work/timeline.json', 'utf8'));
build(tl);
try { setVisemes(JSON.parse(fs.readFileSync('work/visemes.json', 'utf8')).mouth); } catch { /* lip-sync track is optional */ }
// Captions are a PER-VIDEO TOGGLE (timeline.json `captions.enabled`).
// ON: word-synced styled captions are burned in from work/words.json.
// OFF/missing: zero on-screen text, exactly like the v1 story reel.
const CAPS = tl.captions && tl.captions.enabled === true;
if (CAPS) {
  try {
    const w = JSON.parse(fs.readFileSync('work/words.json', 'utf8'));
    setWords(w.words || []);
    console.log(`captions ON (${(w.words || []).length} words, style ${tl.captions.style || 'pill-amber'})`);
  } catch { console.log('captions ON but work/words.json missing — run python3 scripts/captions.py first'); }
} else {
  console.log('captions OFF (timeline.json captions.enabled != true) — no on-screen text');
}
const W = tl.width || 1080, H = tl.height || 1920, F = tl.fps || 60, n = Math.ceil(tl.total * F);
fs.mkdirSync('out', { recursive: true });
// Devanagari font for burned-in captions (only used when captions are ON).
// @napi-rs/canvas has no registerFont — use GlobalFonts.registerFromPath.
// Search order: project work/fonts -> assets/fonts -> system Noto install.
// (Also load system fonts as a fallback so Devanagari shaping never falls back to tofu.)
for (const f of ['work/fonts/NotoSansDevanagari-Regular.ttf', 'assets/fonts/NotoSansDevanagari-Regular.ttf', '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf']) {
  if (fs.existsSync(f)) { GlobalFonts.registerFromPath(f, 'Noto Sans Devanagari'); console.log('font registered:', f); break; }
}
for (const f of ['work/fonts/NotoSansDevanagari-Bold.ttf', 'assets/fonts/NotoSansDevanagari-Bold.ttf', '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf']) {
  if (fs.existsSync(f)) { GlobalFonts.registerFromPath(f, 'Noto Sans Devanagari'); console.log('font registered (bold):', f); break; }
}
try { GlobalFonts.loadSystemFonts(); } catch { /* optional */ }
const cv = createCanvas(W, H), c = cv.getContext('2d');
const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', String(F), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', 'out/silent.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
const done = new Promise((r) => ff.on('close', r));
for (let i = 0; i < n; i++) {
  c.clearRect(0, 0, W, H);
  drawFrame(c, W, H, i / F, tl);
  if (CAPS) drawCaptions(c, W, H, i / F, tl); // screen space, on top of the vignette
  if (!ff.stdin.write(cv.data())) await new Promise((r) => ff.stdin.once('drain', r));
  if (i % 150 === 0) console.log(`frame ${i}/${n}`);
}
ff.stdin.end();
await done;
console.log('render ok -> out/silent.mp4');
