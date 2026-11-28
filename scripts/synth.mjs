// synth.mjs — synthesized music pad + SFX, written by code = no copyright.
// Mood-aware: pass the mood as argv[3] (sad|motivational|story|mystery|happy|educational|devotional).
// Usage: node scripts/synth.mjs <duration_seconds> [mood]
// Writes work/music.wav (synth pad) and work/sfx.wav (soft pop).
// Prefer a licensed track (work/music_track.mp3) when one was downloaded — see mix.mjs.
import fs from 'fs';

const SR = 44100, D = +process.argv[2] || 70, MOOD = process.argv[3] || 'story';
const PROG = {
  sad: [[220, 261.63, 329.63], [174.61, 220, 261.63], [130.81, 164.81, 196], [196, 246.94, 293.66]], // Am F C G
  story: [[110, 164.81, 220], [98, 146.83, 196], [110, 164.81, 220], [87.31, 130.81, 174.61]],      // low drone Am
  mystery: [[110, 116.54, 164.81], [103.83, 110, 155.56], [110, 116.54, 164.81], [98, 103.83, 146.83]],
  motivational: [[261.63, 329.63, 392], [196, 246.94, 293.66], [220, 261.63, 329.63], [246.94, 293.66, 369.99]], // C G Am B
  happy: [[261.63, 329.63, 392], [196, 246.94, 293.66], [174.61, 220, 261.63], [196, 246.94, 293.66]],       // C G F G
  educational: [[261.63, 329.63, 392], [220, 261.63, 329.63], [196, 246.94, 293.66], [261.63, 329.63, 392]],
  devotional: [[261.63, 329.63, 392], [246.94, 293.66, 349.23], [220, 277.18, 329.63], [196, 246.94, 293.66]],
};
const CH = PROG[MOOD] || PROG.story;
const BAR = MOOD === 'sad' || MOOD === 'story' ? 8 : 5; // slower chord changes for sad/story
const wav = (f, a) => {
  const n = a.length, b = Buffer.alloc(44 + n * 2);
  b.write('RIFF', 0); b.writeUInt32LE(36 + n * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16);
  b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(SR, 24); b.writeUInt32LE(SR * 2, 28);
  b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 2, 40);
  for (let i = 0; i < n; i++) b.writeInt16LE(Math.round(Math.max(-1, Math.min(1, a[i])) * 30000), 44 + i * 2);
  fs.writeFileSync(f, b);
};
const m = new Float32Array(D * SR), P = 6.2832;
for (let i = 0; i < m.length; i++) {
  const t = i / SR, c = CH[Math.floor(t / BAR) % 4], u = (t % BAR) / BAR, e = Math.pow(Math.sin(Math.PI * u), 0.6);
  let s = 0;
  for (const f of c) s += Math.sin(P * f * t) + 0.4 * Math.sin(P * f * 2 * t + 1) + 0.25 * Math.sin(P * f * 1.003 * t);
  s += 0.8 * Math.sin(P * c[0] / 2 * t); // sub drone
  m[i] = s * e * (0.75 + 0.25 * Math.sin(t * 0.9)) * 0.12;
}
wav('work/music.wav', m);
// Soft pop SFX for scene changes (0.16 s chirp)
const x = new Float32Array(Math.floor(0.16 * SR));
for (let i = 0; i < x.length; i++) { const t = i / SR; x[i] = Math.sin(P * (700 + 900 * t / 0.16) * t) * Math.exp(-t * 28) * 0.6; }
wav('work/sfx.wav', x);
console.log(`synth ok: mood=${MOOD} duration=${D}s -> work/music.wav + work/sfx.wav`);
