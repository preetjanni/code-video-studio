// smoke-frame.mjs — draw one frame + captions to PNG for visual check.
// Usage: node scripts/smoke-frame.mjs <seconds> <outfile>
import pkg from '@napi-rs/canvas';
const { createCanvas, GlobalFonts } = pkg;
import fs from 'fs';
import { build, drawFrame } from '../src/art.js';
import { setWords, drawCaptions } from '../src/captions-draw.js';

const t = parseFloat(process.argv[2] || '1.0');
const out = process.argv[3] || 'out/smoke.png';
const tl = JSON.parse(fs.readFileSync('work/timeline.json', 'utf8'));
build(tl);
for (const f of ['work/fonts/NotoSansDevanagari-Regular.ttf', '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf']) {
  if (fs.existsSync(f)) { GlobalFonts.registerFromPath(f, 'Noto Sans Devanagari'); break; }
}
for (const f of ['work/fonts/NotoSansDevanagari-Bold.ttf', '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf']) {
  if (fs.existsSync(f)) { GlobalFonts.registerFromPath(f, 'Noto Sans Devanagari'); break; }
}
try { GlobalFonts.loadSystemFonts(); } catch {}
try { setWords(JSON.parse(fs.readFileSync('work/words.json', 'utf8')).words || []); } catch {}
const W = 1080, H = 1920;
const cv = createCanvas(W, H), c = cv.getContext('2d');
drawFrame(c, W, H, t, tl);
if (tl.captions && tl.captions.enabled) drawCaptions(c, W, H, t, tl);
fs.mkdirSync('out', { recursive: true });
fs.writeFileSync(out, cv.encodeSync('png'));
console.log('smoke frame ->', out, 't=', t);
