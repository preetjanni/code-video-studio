// render_node.mjs — Node-canvas renderer: draws every frame with src/art.js and
// pipes raw RGBA frames into ffmpeg. Used on PC when Remotion fails, and as the
// fallback on Termux. Same art.js drives Remotion, so the look is identical.
// Usage: node scripts/render_node.mjs
import pkg from '@napi-rs/canvas'; // CJS module — named ESM imports fail; destructure the default export
const { createCanvas, registerFont } = pkg;
import { spawn } from 'child_process';
import fs from 'fs';
import { build, drawFrame, setVisemes } from '../src/art.js';

const tl = JSON.parse(fs.readFileSync('work/timeline.json', 'utf8'));
build(tl);
try { setVisemes(JSON.parse(fs.readFileSync('work/visemes.json', 'utf8')).mouth); } catch { /* lip-sync track is optional */ }
const W = tl.width || 1080, H = tl.height || 1920, F = tl.fps || 60, n = Math.ceil(tl.total * F);
fs.mkdirSync('out', { recursive: true });
// Devanagari font for any burned-in captions (video itself has no on-screen text,
// but captions.py may burn word-highlight captions on request).
for (const f of ['assets/fonts/NotoSansDevanagari-Regular.ttf', 'work/fonts/NotoSansDevanagari-Regular.ttf']) {
  if (fs.existsSync(f)) { registerFont(f, { family: 'Noto Sans Devanagari' }); console.log('font registered:', f); break; }
}
const cv = createCanvas(W, H), c = cv.getContext('2d');
const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', String(F), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', 'out/silent.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
const done = new Promise((r) => ff.on('close', r));
for (let i = 0; i < n; i++) {
  c.clearRect(0, 0, W, H);
  drawFrame(c, W, H, i / F, tl);
  if (!ff.stdin.write(cv.data())) await new Promise((r) => ff.stdin.once('drain', r));
  if (i % 150 === 0) console.log(`frame ${i}/${n}`);
}
ff.stdin.end();
await done;
console.log('render ok -> out/silent.mp4');
