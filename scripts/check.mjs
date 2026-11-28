// check.mjs — automatic checks + contact sheet. Prints PASS/FAIL; exit 1 on any error.
// Usage: node scripts/check.mjs            (full check + contact sheet)
//        node scripts/check.mjs frame <sec> (single 540x960 frame -> out/f.png)
import fs from 'fs';
import { spawnSync, execFileSync as E } from 'child_process';

const fx = (a) => spawnSync('ffmpeg', a.map(String), { encoding: 'utf8' });
const F = 'out/final.mp4';
if (process.argv[2] === 'frame') {
  fx(['-y', '-v', 'error', '-ss', process.argv[3], '-i', F, '-frames:v', '1', '-vf', 'scale=540:960', 'out/f.png']);
  console.log('out/f.png');
  process.exit(0);
}
const tl = JSON.parse(fs.readFileSync('work/timeline.json', 'utf8'));
const bad = [], warn = [];
const pr = JSON.parse(E('ffprobe', ['-v', 'error', '-show_streams', '-show_format', '-of', 'json', F]));
const v = pr.streams.find((s) => s.codec_type === 'video');
const a = pr.streams.find((s) => s.codec_type === 'audio');
if (v.width !== 1080 || v.height !== 1920) bad.push(`res ${v.width}x${v.height} (want 1080x1920 or 2160x3840 vertical)`);
const [n1, d1] = v.r_frame_rate.split('/');
const fps = n1 / (d1 || 1);
// QUALITY RULE (section 21): never below FHD 60; target 4K 120.
if (fps < 60) bad.push('fps ' + fps + ' (minimum 60 — see references/specs.md quality rule)');
if (v.width < 2160 || fps < 120) warn.push(`below 4K 120 target (${v.width}x${v.height} @${fps}fps) — fine only if the machine cannot do 4K 120`);
if (v.codec_name !== 'h264') bad.push('vcodec ' + v.codec_name);
if (!a || a.codec_name !== 'aac') bad.push('acodec ' + (a && a.codec_name));
const d = +pr.format.duration;
if (Math.abs(d - tl.total) > 0.35) bad.push(`dur ${d.toFixed(1)} vs timeline ${tl.total}`);
if (d < 50 || d > 95) warn.push(`duration ${d.toFixed(1)}s outside the 50-95s reel target (long-form is fine if intended)`);
const lu = [...fx(['-nostats', '-i', F, '-af', 'ebur128', '-f', 'null', '-']).stderr.matchAll(/I:\s+(-?[\d.]+) LUFS/g)].pop();
if (!lu || Math.abs(+lu[1] + 14) > 1.5) bad.push('LUFS ' + (lu && lu[1]));
const md = (f, t0, dd) => {
  const m = /mean_volume: (-?[\d.]+) dB/.exec(fx(['-ss', t0, '-t', dd, '-i', f, '-af', 'volumedetect', '-f', 'null', '-']).stderr);
  return m ? +m[1] : -99;
};
for (const g of tl.segs) {
  const vv = md('work/voice_full.wav', g.t0, g.dur), mm = md('work/music_duck.wav', g.t0, g.dur);
  if (vv < -38) bad.push(`seg${g.id} voice missing (${vv}dB)`);
  else if (vv - mm < 8) bad.push(`seg${g.id} music too loud (voice ${vv} music ${mm})`);
}
const sil = [...fx(['-i', 'work/voice_full.wav', '-af', 'silencedetect=n=-45dB:d=1.0', '-f', 'null', '-']).stderr.matchAll(/silence_start: ([\d.]+)/g)].map((m) => +m[1]).filter((s) => s < tl.total - 1.2);
if (sil.length) bad.push('silence >1s at ' + sil.map((s) => s.toFixed(1)).join(','));
const artSrc = fs.readFileSync('src/art.js', 'utf8').replace(/\/\/.*$/gm, ''); // strip comments — a comment naming fillText is not a call
if (/\.fillText\s*\(|\.strokeText\s*\(|<text/.test(artSrc)) bad.push('text drawing found in src/art.js (art.js must stay text-free; captions live in src/captions-draw.js only)');
// Captions are a PER-VIDEO TOGGLE (timeline.json `captions.enabled`).
// ON: captions are intentional — words.json must exist and cover the timeline.
// OFF: the video must have NO on-screen text at all (zero-text story reels).
const CAPS = tl.captions && tl.captions.enabled === true;
if (CAPS) {
  if (!fs.existsSync('work/words.json')) bad.push('captions enabled but work/words.json missing — run python3 scripts/captions.py');
  else {
    const words = JSON.parse(fs.readFileSync('work/words.json', 'utf8')).words || [];
    if (!words.length) bad.push('captions enabled but work/words.json has 0 words');
    else if (Math.abs(words[words.length - 1].end - tl.total) > 2.5) warn.push(`last caption word ends ${words[words.length - 1].end.toFixed(1)}s vs total ${tl.total}s — check tail coverage`);
    console.log(`captions ON: ${words.length} words, style ${tl.captions.style || 'pill-amber'}`);
  }
} else {
  console.log('captions OFF — zero on-screen text expected');
}
// Continuity: scene N+1 start == scene N end (from the manifest, when present).
for (let i = 0; i < tl.scenes.length - 1; i++) {
  const end = tl.scenes[i].end_state, start = tl.scenes[i + 1].start_state;
  if (end && start) {
    for (const k of new Set([...Object.keys(end), ...Object.keys(start)])) {
      if (end[k] !== start[k]) bad.push(`continuity scene ${i + 1}->${i + 2}: ${k} ${end[k]} != ${start[k]}`);
    }
  }
}
const cropT = tl.scenes.length > 1 ? tl.scenes[1].t0 + 1 : Math.min(1, tl.total - 1);
const cd = [...fx(['-ss', cropT, '-i', F, '-t', '2', '-vf', 'cropdetect=24:2:0', '-f', 'null', '-']).stderr.matchAll(/crop=(\S+)/g)].pop();
if (!cd || cd[1] !== `${tl.width}:${tl.height}:0:0`) bad.push('bars/crop ' + (cd && cd[1]));
// Contact sheet: one frame per phrase, tiled.
fs.rmSync('work/f', { recursive: true, force: true });
fs.mkdirSync('work/f', { recursive: true });
const ph = tl.scenes.flatMap((s) => s.phr);
ph.forEach((p, i) => fx(['-y', '-v', 'error', '-ss', ((p.t0 + p.t1) / 2).toFixed(2), '-i', F, '-frames:v', '1', '-vf', 'scale=270:480', `work/f/${String(i + 1).padStart(2, '0')}.png`]));
fx(['-y', '-v', 'error', '-framerate', '1', '-i', 'work/f/%02d.png', '-vf', `tile=5x${Math.ceil(ph.length / 5)}`, '-frames:v', '1', 'out/contact.png']);
console.log((bad.length ? 'FAIL: ' + bad.join(' | ') : 'AUTO-CHECKS PASS') + (warn.length ? '\nWARN: ' + warn.join(' | ') : '') +
  `\nprobe: ${v.width}x${v.height} ${fps.toFixed(1)}fps ${v.codec_name}+${a && a.codec_name} ${d.toFixed(1)}s LUFS ${lu && lu[1]}` +
  '\nNOW VIEW out/contact.png (tile i = phrase i) — then run: python3 scripts/qa.py');
process.exit(bad.length ? 1 : 0);
