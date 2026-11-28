// mix.mjs — mix voice + music + SFX, duck music under voice, loudnorm to -14 LUFS.
// Prefers a licensed track (work/music_track.mp3) when present; otherwise the
// synthesized pad from synth.mjs (mood-aware). Writes out/final.mp4 + debug stems.
// Usage: node scripts/mix.mjs
import fs from 'fs';
import { execFileSync as X } from 'child_process';

const tl = JSON.parse(fs.readFileSync('work/timeline.json', 'utf8'));
const T = tl.total, n = tl.segs.length;
const mood = JSON.parse(fs.readFileSync('project.json', 'utf8')).music?.mood || 'story';
// Licensed track wins over the synth pad when it exists.
const hasTrack = fs.existsSync('work/music_track.mp3');
if (hasTrack) {
  console.log('music: licensed track work/music_track.mp3 (see work/music_license.txt for proof)');
} else {
  X('node', ['scripts/synth.mjs', String(Math.ceil(T + 1)), mood]);
}
// Music gain follows scene mood (0.07 quiet -> 0.29 at climax), smoothed across scenes.
const mids = tl.scenes.map((s) => [(s.t0 + s.t1) / 2, 0.07 + 0.22 * s.mood]);
let ex = String(mids.at(-1)[1].toFixed(3));
for (let i = mids.length - 2; i >= 0; i--) {
  const [a, ga] = mids[i], [b, gb] = mids[i + 1];
  ex = `if(lt(t,${b.toFixed(2)}),${ga.toFixed(3)}+(${(gb - ga).toFixed(3)})*(t-${a.toFixed(2)})/${(b - a).toFixed(2)},${ex})`;
}
ex = `if(lt(t,${mids[0][0].toFixed(2)}),${mids[0][1].toFixed(3)},${ex})`;
let f = '', vs = '';
tl.segs.forEach((g, i) => { const d = Math.round(g.t0 * 1000); f += `[${i}]adelay=${d}|${d}[v${i}];`; vs += `[v${i}]`; });
f += `${vs}amix=inputs=${n}:normalize=0:dropout_transition=0,apad=whole_dur=${T}[vo];[vo]asplit=3[vo1][vo2][vo3];`;
const musicInput = hasTrack ? `[${n}]` : `[${n}]`;
f += `${musicInput}volume='${ex}':eval=frame,atrim=0:${T},afade=t=out:st=${T - 2}:d=2,asetpts=PTS-STARTPTS[mu];`;
f += `[mu][vo2]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=350[md0];[md0]asplit=2[md1][md2];`;
const cuts = tl.scenes.slice(1).map((s) => Math.max(0, Math.round((s.t0 - 0.15) * 1000))), K = cuts.length;
if (K === 0) {
  // No scene changes (single-scene video): no SFX pops — feed silence instead.
  f += `anullsrc=r=44100:cl=stereo,atrim=0:${T}[sx];`;
} else {
  f += `[${n + 1}]volume=0.5,asplit=${K}${cuts.map((_, i) => `[s${i}]`).join('')};`;
  cuts.forEach((d, i) => { f += `[s${i}]adelay=${d}|${d}[d${i}];`; });
  f += `${cuts.map((_, i) => `[d${i}]`).join('')}amix=inputs=${K}:normalize=0,apad=whole_dur=${T}[sx];`;
}
f += `[vo1][md1][sx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[aout]`;
const inp = [];
tl.segs.forEach((g) => inp.push('-i', `work/seg/${String(g.id).padStart(2, '0')}.wav`));
inp.push('-i', hasTrack ? 'work/music_track.mp3' : 'work/music.wav', '-i', 'work/sfx.wav');
X('ffmpeg', ['-y', '-v', 'error', ...inp, '-filter_complex', f, '-map', '[aout]', '-t', String(T), 'work/mix.wav', '-map', '[vo3]', '-t', String(T), 'work/voice_full.wav', '-map', '[md2]', '-t', String(T), 'work/music_duck.wav']);
X('ffmpeg', ['-y', '-v', 'error', '-i', 'out/silent.mp4', '-i', 'work/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-t', String(T), '-movflags', '+faststart', 'out/final.mp4']);
console.log('mix ok -> out/final.mp4 (music: ' + (hasTrack ? 'licensed track' : 'synth pad, mood=' + mood) + ')');
