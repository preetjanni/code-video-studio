// Draws frames with src/art.js + burned-in captions and pipes them to ffmpeg.
// Usage: node scripts/render.mjs <workdir>
import fs from 'fs';
import { spawn } from 'child_process';
import canvas from '@napi-rs/canvas';
const work = process.argv[2];
const tl = JSON.parse(fs.readFileSync(`${work}/timeline.json`, 'utf8'));

// Small patches to art.js, applied to a temporary copy. Each anchor must exist.
let art = fs.readFileSync(new URL('../src/art.js', import.meta.url), 'utf8');
const patch = (a, b) => { if (!art.includes(a)) throw new Error('art.js anchor missing: ' + a); art = art.split(a).join(b); };
patch('else mouth = 0.25 + 0.2 * Math.sin(t * 9);', 'else mouth = 0.25 + 0.2 * Math.sin(t * 9);\n  mouth = globalThis.talk?.sher ?? mouth;');
patch("// Eyes + whiskers.", "ctx.fillStyle = '#5a1f14'; ctx.beginPath(); ctx.ellipse(24, -1, 10, 1.5 + 10 * (globalThis.talk?.chuha ?? 0), 0, 0, 7); ctx.fill();\n  // Eyes + whiskers.");
patch("lion(ctx, W * 0.45, H * 0.66, 1.0, t, 'sleep', mouth);", "lion(ctx, W * 0.43, H * 0.66, 1.35, t, action, mouth);");
patch('lion(ctx, W * 0.42, H * 0.68, 1.0, t, action, mouth);', 'lion(ctx, W * 0.40, H * 0.66, 1.35, t, action, mouth);');
patch('mouseChar(ctx, mouseX, mouseY, 0.55, t, action);', 'mouseChar(ctx, mouseX, mouseY, 1.2, t, action);');
patch('const runX = W * 0.72', 'const runX = W * 0.79');
patch(': W * 0.72;', ': W * 0.79;');
patch('R = 260;', 'R = 390;');
patch('H * 0.66, 1.35', 'H * 0.56, 1.35');
patch('const mouseY = H * 0.72;', 'const mouseY = H * 0.63;');
patch('cy = H * 0.62', 'cy = H * 0.52');
patch('ctx.scale(sx, sy);', "ctx.scale(sx * (scene.camera === 'pan' ? 1.12 : 1.06), sy * (scene.camera === 'pan' ? 1.12 : 1.06));");
patch("clamp((t - scene.t0) / Math.max(0.1, scene.t1 - scene.t0), 0, 1);", "clamp((t - ph.t0) / Math.max(0.1, (ph.t1 - ph.t0) * 0.9), 0, 1);");
fs.writeFileSync(`${work}/art.mjs`, art);
const { build, drawFrame } = await import(`file://${fs.realpathSync(work)}/art.mjs`);
build(tl);

const env = JSON.parse(fs.readFileSync(`${work}/mouth.json`, 'utf8'));
const WHO = { n: ['सूत्रधार', '#ffffff'], sher: ['शेर', '#ffb020'], chuha: ['चूहा', '#7fe3ff'] };
const [W, H, F] = [1080, 1920, tl.fps];
const cv = canvas.createCanvas(W, H), c = cv.getContext('2d');
const lines = tl.scenes.flatMap((s) => s.phr);
const font = (px) => `bold ${px}px "Noto Sans Devanagari"`;

function captions(t) {
  const l = lines.find((p) => t >= p.t0 && t < p.t0 + p.dur + 0.15);
  if (!l) return;
  c.font = font(58); c.textAlign = 'left'; c.textBaseline = 'middle';
  const words = l.txt.split(/\s+/), rows = [[]];
  for (const w of words) {
    const row = rows[rows.length - 1];
    if (row.length && c.measureText([...row, w].join(' ')).width > 900) rows.push([w]); else row.push(w);
  }
  const total = words.join('').length, done = ((t - l.t0) / l.dur) * total;
  const h = rows.length * 84 + 100, top = H * 0.83 - h / 2;
  c.fillStyle = 'rgba(15,10,30,0.82)'; c.beginPath(); c.roundRect(50, top, W - 100, h, 36); c.fill();
  const [name, col] = WHO[l.who];
  c.fillStyle = col; c.font = font(40); c.textAlign = 'center'; c.fillText(name, W / 2, top + 45);
  c.font = font(58); c.textAlign = 'left';
  let seen = 0;
  rows.forEach((row, r) => {
    let x = (W - c.measureText(row.join(' ')).width) / 2;
    for (const w of row) {
      c.fillStyle = done >= seen && done < seen + w.length ? '#ffd23f' : '#fff6e0';
      c.fillText(w, x, top + 125 + r * 84);
      x += c.measureText(w + ' ').width; seen += w.length;
    }
  });
}

const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', String(F), '-i', '-',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', `${work}/silent.mp4`], { stdio: ['pipe', 'inherit', 'inherit'] });
const closed = new Promise((r) => ff.on('close', r));
const n = Math.round(tl.total * F);
for (let i = 0; i < n; i++) {
  const t = i / F, l = lines.find((p) => t >= p.t0 && t < p.t0 + p.dur);
  globalThis.talk = { sher: 0, chuha: 0 };
  if (l && l.who !== 'n') globalThis.talk[l.who] = env[i] || 0;
  drawFrame(c, W, H, t, tl);
  captions(t);
  if (!ff.stdin.write(Buffer.from(c.getImageData(0, 0, W, H).data.buffer))) await new Promise((r) => ff.stdin.once('drain', r));
}
ff.stdin.end();
if (await closed) process.exit(1);
console.log(`rendered ${n} frames`);
