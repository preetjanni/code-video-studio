// sync.mjs — measure every voice segment with ffprobe and build the timeline.
// Timing ALWAYS comes from measured durations, never from character counts.
// Writes work/timeline.json + src/timeline.json. Carries continuity states
// (scene N+1 start == scene N end) from script.json when present.
// Usage: node scripts/sync.mjs
import fs from 'fs';
import { execFileSync as X } from 'child_process';

const sc = JSON.parse(fs.readFileSync('script.json', 'utf8'));
// Quality (section 21): project.json quality wins. 4k120 = 2160x3840 @120 (PC only);
// fhd60 = 1080x1920 @60 (minimum, never below). script.json fps is a legacy override.
let quality = 'fhd60', fps = 60, width = 1080, height = 1920;
try {
  const proj = JSON.parse(fs.readFileSync('project.json', 'utf8'));
  quality = proj.quality || quality;
} catch {}
if (quality === '4k120') { width = 2160; height = 3840; fps = 120; }
if (sc.fps) fps = sc.fps;
let t = 0.2, id = 0;
const GAP = 0.3, TAIL = 0.5; // 0.3 s gap between segments; 0.5 s tail after the last word
const segs = [], scenes = [], warn = [];
for (const s of sc.scenes) {
  const o = { set: s.set, mood: s.mood, camera: s.camera || 'static', transition: s.transition || 'cut', phr: [] };
  if (s.start_state) o.start_state = s.start_state;
  if (s.end_state) o.end_state = s.end_state;
  for (const g of s.segs) {
    id++;
    const f = `work/seg/${String(id).padStart(2, '0')}.wav`;
    const d = +X('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString();
    if (d < 3.5 || d > 8) warn.push(`seg${id} ${d.toFixed(1)}s (want 4-7)`);
    const w = g.ph.map((p) => p[0].replace(/[\s।,?!—\-]/g, '').length), W = w.reduce((a, b) => a + b, 0);
    let c = 0;
    g.ph.forEach((p, i) => { o.phr.push({ a: p[1], txt: p[0], t0: t + (c / W) * d }); c += w[i]; });
    segs.push({ id, t0: t, dur: d });
    t += d + GAP;
  }
  scenes.push(o);
}
const total = +(t - GAP + TAIL).toFixed(3);
scenes.forEach((s, i) => {
  s.i = i;
  s.prevSet = scenes[i - 1]?.set || s.set;
  s.t0 = i ? scenes[i].phr[0].t0 : 0;
  s.phr[0].t0 = s.t0;
  s.t1 = scenes[i + 1] ? scenes[i + 1].phr[0].t0 : total;
});
scenes.forEach((s) => s.phr.forEach((p, j) => { p.t1 = j < s.phr.length - 1 ? s.phr[j + 1].t0 : s.t1; }));
// Continuity: end_state of scene N must equal start_state of scene N+1.
for (let i = 0; i < scenes.length - 1; i++) {
  const end = scenes[i].end_state, start = scenes[i + 1].start_state;
  if (end && start) {
    const keys = new Set([...Object.keys(end), ...Object.keys(start)]);
    for (const k of keys) {
      if (end[k] !== start[k]) warn.push(`continuity scene ${i + 1}->${i + 2}: ${k} ${end[k]} != ${start[k]} (fix the manifest)`);
    }
  }
}
const tl = { fps, width, height, quality, total, segs, scenes, lang: sc.lang || 'hi', title: sc.title || '' };
fs.mkdirSync('src', { recursive: true });
fs.writeFileSync('work/timeline.json', JSON.stringify(tl));
fs.writeFileSync('src/timeline.json', JSON.stringify(tl));
console.log(`timeline: ${total}s, ${segs.length} segs, ${scenes.length} scenes` + (warn.length ? '\nWARN ' + warn.join('; ') : ''));
