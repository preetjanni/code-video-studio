// tts.mjs — full free TTS ladder with quota tracking, cache, and a 10-second audition.
// Order (see references/voices.md): Azure F0 Madhur -> Google Chirp 3 HD -> Gemini Flash (Fenrir, verify-live)
//   -> edge-tts Madhur -> Piper rohan/pratham -> Kokoro hm_omega/hm_psi.
// Usage: node scripts/tts.mjs
// Reads script.json, writes work/seg/NN.wav (one per segment), work/voice_used.txt, work/quota.json.
// Only plain Hindi text is sent. Any Latin/digits in narration text aborts that segment.
// NEVER ElevenLabs free / XTTS-v2 for monetized videos (non-commercial licences).
import fs from 'fs';
import crypto from 'crypto';
import { spawnSync as sp, execFileSync as X } from 'child_process';

const sc = JSON.parse(fs.readFileSync('script.json', 'utf8'));
const segs = sc.scenes.flatMap((s) => s.segs);
fs.mkdirSync('work/seg', { recursive: true });
const key = (n) => process.env[n] || '';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const TRIM = 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,loudnorm=I=-18:TP=-2';
const hash = (s) => crypto.createHash('sha1').update(s).digest('hex').slice(0, 12);

// --- quota tracking ---
const quotaPath = 'work/quota.json';
const quota = fs.existsSync(quotaPath) ? JSON.parse(fs.readFileSync(quotaPath, 'utf8')) : { month: new Date().toISOString().slice(0, 7), chars: {} };
if (quota.month !== new Date().toISOString().slice(0, 7)) { quota.month = new Date().toISOString().slice(0, 7); quota.chars = {}; }
const QUOTA_LIMITS = { azure: 500000, google: 1000000, gemini: Infinity };
function charge(engine, n) {
  quota.chars[engine] = (quota.chars[engine] || 0) + n;
  fs.writeFileSync(quotaPath, JSON.stringify(quota, null, 2));
  const lim = QUOTA_LIMITS[engine];
  if (lim && quota.chars[engine] > lim * 0.95) console.warn(`quota: ${engine} at ${quota.chars[engine]}/${lim} chars this month`);
}

// --- audio helpers ---
function toWav(inp, fmtArgs, out) {
  const r = sp('ffmpeg', ['-y', '-v', 'error', ...fmtArgs, '-i', inp, '-af', TRIM, '-ar', '44100', '-ac', '1', out]);
  if (r.status) throw new Error('ffmpeg: ' + r.stderr);
}
function ssml(text, voice) {
  // Natural breath pauses: split on the Hindi full stop and add breaks.
  const parts = text.split(/(।)/).filter(Boolean);
  const body = parts.map((p) => (p === '।' ? '<break time="320ms"/>' : p)).join('');
  return `<speak version="1.0" xml:lang="hi-IN"><voice name="${voice}"><prosody rate="-4%" pitch="+0st">${body}</prosody></voice></speak>`;
}

// --- ladder rungs (each: async (text, out) => 'engine:voice') ---
async function azure(text, out) {
  const k = key('AZURE_SPEECH_KEY'), region = key('AZURE_SPEECH_REGION');
  if (!k || !region) throw new Error('no AZURE_SPEECH_KEY/REGION');
  const voice = 'hi-IN-MadhurNeural';
  const r = await fetch(`https://${region}.tts.speech.microsoft.com/cognitiveservices/v1`, {
    method: 'POST',
    headers: { 'Ocp-Apim-Subscription-Key': k, 'Content-Type': 'application/ssml+xml', 'X-Microsoft-OutputFormat': 'riff-24khz-16bit-mono-pcm' },
    body: ssml(text, voice),
  });
  if (r.status === 429) { await sleep(15000); throw new Error('azure 429'); }
  if (!r.ok) throw new Error('azure ' + r.status);
  fs.writeFileSync('work/x.wav', Buffer.from(await r.arrayBuffer()));
  toWav('work/x.wav', [], out);
  charge('azure', text.length);
  return 'azure:' + voice;
}
async function google(text, out) {
  const k = key('GOOGLE_TTS_KEY');
  if (!k) throw new Error('no GOOGLE_TTS_KEY');
  const voice = 'hi-IN-Chirp3-HD-Achird';
  const r = await fetch(`https://texttospeech.googleapis.com/v1/text:synthesize?key=${k}`, {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ input: { text }, voice: { languageCode: 'hi-IN', name: voice }, audioConfig: { audioEncoding: 'LINEAR16', sampleRateHertz: 24000 } }),
  });
  if (!r.ok) throw new Error('google ' + r.status);
  const d = await r.json();
  fs.writeFileSync('work/x.pcm', Buffer.from(d.audioContent, 'base64'));
  toWav('work/x.pcm', ['-f', 's16le', '-ar', '24000', '-ac', '1'], out);
  charge('google', text.length);
  return 'google:' + voice;
}
let gemModel = fs.existsSync('work/model.txt') ? fs.readFileSync('work/model.txt', 'utf8').trim() : null;
async function geminiModels() {
  const j = await (await fetch(`https://generativelanguage.googleapis.com/v1beta/models?pageSize=200&key=${key('GEMINI_API_KEY')}`)).json();
  return [process.env.TTS_MODEL, ...(j.models || []).filter((m) => /tts/.test(m.name) && (m.supportedGenerationMethods || []).includes('generateContent')).map((m) => m.name.slice(7)).sort((a, b) => (/flash/.test(b) - /flash/.test(a)) || b.localeCompare(a))].filter(Boolean);
}
async function gemini(text, out) {
  const k = key('GEMINI_API_KEY');
  if (!k) throw new Error('no GEMINI_API_KEY');
  for (const m of (gemModel ? [gemModel] : await geminiModels())) {
    for (let attempt = 0; attempt < 3; attempt++) {
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${m}:generateContent?key=${k}`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ contents: [{ parts: [{ text }] }], generationConfig: { responseModalities: ['AUDIO'], speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: 'Fenrir' } } } } }),
      });
      if (r.status === 429) { await sleep(20000); continue; }
      if (!r.ok) break; // try next model / next rung — free tier may not include this model
      const data = (await r.json()).candidates?.[0]?.content?.parts?.[0]?.inlineData?.data;
      if (!data) break;
      fs.writeFileSync('work/x.pcm', Buffer.from(data, 'base64'));
      toWav('work/x.pcm', ['-f', 's16le', '-ar', '24000', '-ac', '1'], out);
      fs.writeFileSync('work/model.txt', m); gemModel = m;
      charge('gemini', text.length);
      await sleep(3000);
      return 'gemini:' + m + ':Fenrir';
    }
  }
  throw new Error('gemini failed (free tier unverified — see references/voices.md)');
}
async function edge(text, out) {
  const r = sp('edge-tts', ['--voice', 'hi-IN-MadhurNeural', '--rate=-4%', '--text', text, '--write-media', 'work/x.mp3']);
  if (r.status) throw new Error('edge-tts failed');
  toWav('work/x.mp3', [], out);
  return 'edge-tts:hi-IN-MadhurNeural';
}
async function piper(text, out) {
  if (!process.env.PIPER_MODEL) throw new Error('no PIPER_MODEL');
  const r = sp('piper', ['-m', process.env.PIPER_MODEL, '-f', 'work/x.wav'], { input: text });
  if (r.status) throw new Error('piper failed');
  toWav('work/x.wav', [], out);
  return 'piper:' + process.env.PIPER_MODEL;
}
async function kokoro(text, out) {
  // Kokoro-FastAPI local server (default http://localhost:8880). Skip if not running.
  const r = await fetch('http://localhost:8880/v1/audio/speech', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ model: 'kokoro', input: text, voice: 'hm_omega', response_format: 'wav' }),
  }).catch(() => null);
  if (!r || !r.ok) throw new Error('kokoro server not running (start Kokoro-FastAPI on :8880)');
  fs.writeFileSync('work/x.wav', Buffer.from(await r.arrayBuffer()));
  toWav('work/x.wav', [], out);
  return 'kokoro:hm_omega';
}
const LADDER = [azure, google, gemini, edge, piper, kokoro];

// --- 10-second audition (first segment only) ---
async function audition(firstText) {
  const probe = 'work/audition.wav';
  for (const f of LADDER) {
    try {
      const used = await f(firstText, probe);
      const dur = +X('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', probe]).toString();
      const vol = /mean_volume: (-?[\d.]+) dB/.exec(sp('ffmpeg', ['-i', probe, '-af', 'volumedetect', '-f', 'null', '-']).stderr)?.[1];
      fs.writeFileSync('work/audition.txt', `engine=${used}\nduration=${dur.toFixed(1)}s\nmean_volume=${vol} dB\nNOTE: check HUMAN feel — if it sounds robotic, move one rung down the ladder.\n`);
      console.log(`audition: ${used} (${dur.toFixed(1)}s, ${vol} dB) — see work/audition.txt`);
      return;
    } catch (e) { console.error(`audition ${f.name}: ${String(e.message).slice(0, 90)}`); }
  }
  console.warn('audition: no TTS rung worked — voice step will fail; check doctor.sh output');
}

// --- main: segments with a small worker pool (3) ---
async function renderSeg(i) {
  const out = `work/seg/${String(i + 1).padStart(2, '0')}.wav`;
  const text = segs[i].ph.map((p) => p[0]).join(' ');
  if (/[A-Za-z0-9]/.test(text)) throw new Error(`seg ${i + 1}: only Devanagari text allowed (no Latin/digits/style prefix)`);
  const cacheKey = hash(text + '|' + (process.env.VOICE_PIN || 'ladder'));
  const cacheFile = `work/seg/.cache-${cacheKey}.wav`;
  if (fs.existsSync(out)) return `${i + 1} cached`;
  if (fs.existsSync(cacheFile)) { fs.copyFileSync(cacheFile, out); return `${i + 1} cache-hit`; }
  let lastErr = null;
  for (const f of LADDER) {
    try {
      const used = await f(text, out);
      fs.copyFileSync(out, cacheFile);
      return `${i + 1} ${used}`;
    } catch (e) { lastErr = e; console.error(`seg ${i + 1} ${f.name}: ${String(e.message).slice(0, 90)}`); }
  }
  throw new Error(`no free male Hindi TTS worked for seg ${i + 1} (last: ${lastErr?.message})`);
}

const firstText = segs[0].ph.map((p) => p[0]).join(' ');
await audition(firstText);
const used = [];
const POOL = 3;
for (let start = 0; start < segs.length; start += POOL) {
  const batch = await Promise.allSettled(segs.slice(start, start + POOL).map((_, j) => renderSeg(start + j)));
  for (const r of batch) {
    if (r.status === 'fulfilled') used.push(r.value);
    else throw r.reason;
  }
}
if (used.length) fs.appendFileSync('work/voice_used.txt', used.join('\n') + '\n');
console.log('voice ok', segs.length, 'segments');
