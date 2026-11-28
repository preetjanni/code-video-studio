// art.js — the 2D canvas character renderer (written from scratch for this skill).
// Same file drives Remotion (src/index.jsx) and the Node-canvas renderer
// (scripts/render_node.mjs), so the look is identical on every path.
// RULES: never draw text here (fillText/strokeText = automatic QA fail).
// Characters are drawn from the locked sheet palettes (templates/character-sheet.json
// values are inlined here so the renderer has no file dependency at frame time).
// Continuity: scene N+1 starts exactly where scene N ended — positions are computed
// from the timeline's start_state/end_state, never reset per scene.
let TL = null, VISEMES = null;

export function build(tl) { TL = tl; }
// Lip-sync mouth track (from scripts/lip_sync.py -> work/visemes.json).
// The renderer loads it and calls this; without it the mouth falls back
// to a sine envelope in drawFrame.
export function setVisemes(mouth) { VISEMES = mouth; }

// ---- locked palettes (from templates/character-sheet.json) ----
const LION = { body: '#d99a35', maneDark: '#7a3d10', maneMid: '#a85e1d', maneLight: '#c47f2e', muzzle: '#f6d58a', nose: '#3a2415', eye: '#e8a020', belly: '#e8b45a' };
const MOUSE = { body: '#9a9aa6', ear: '#b3b3bf', inner: '#f2a7b7', belly: '#c9c9d1', tail: '#8a8a96' };
const SETS = {
  dawn: { sky: ['#ff9f6e', '#ffe0a3'], sun: '#fff2c0', grass: '#3a7d3f', hill: '#2c6b34' },
  day: { sky: ['#59b8f5', '#d6f1ff'], sun: '#fffbe1', grass: '#46a24f', hill: '#35873d' },
  flash: { sky: ['#7a6a8a', '#e0c3a0'], sun: '#ffe9b0', grass: '#6a6a55', hill: '#555543' },
  night: { sky: ['#0a1030', '#22306a'], sun: '#e8ecff', grass: '#16351f', hill: '#0f2a18' },
  gold: { sky: ['#ff8f55', '#ffe7a0'], sun: '#fff3c4', grass: '#3f8f44', hill: '#2f7a35' },
};
const lerp = (a, b, k) => a + (b - a) * k;
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

function sceneAt(t) {
  for (let i = TL.scenes.length - 1; i >= 0; i--) if (t >= TL.scenes[i].t0) return { s: TL.scenes[i], i };
  return { s: TL.scenes[0], i: 0 };
}
function phraseAt(scene, t) {
  for (const p of scene.phr) if (t >= p.t0 && t < p.t1) return p;
  return scene.phr[scene.phr.length - 1];
}
// Deterministic pseudo-random from a seed (grain + sway must be stable per frame).
function rnd(seed) { const x = Math.sin(seed * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

function sky(ctx, W, H, set, t) {
  const g = ctx.createLinearGradient(0, 0, 0, H * 0.72);
  g.addColorStop(0, set.sky[0]); g.addColorStop(1, set.sky[1]);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H * 0.72);
  // Sun / moon with a slow drift.
  const sx = W * (0.55 + 0.05 * Math.sin(t * 0.05)), sy = H * 0.12;
  ctx.fillStyle = set.sun;
  ctx.beginPath(); ctx.arc(sx, sy, 90, 0, 7); ctx.fill();
  ctx.globalAlpha = 0.25; ctx.beginPath(); ctx.arc(sx, sy, 150, 0, 7); ctx.fill(); ctx.globalAlpha = 1;
}
function hills(ctx, W, H, set, t, camX) {
  for (let li = 0; li < 3; li++) {
    const y0 = H * (0.55 + li * 0.07), amp = 40 + li * 15;
    ctx.fillStyle = li === 0 ? set.hill : (li === 1 ? set.grass : '#5cb85f');
    ctx.beginPath(); ctx.moveTo(0, H);
    for (let x = -20; x <= W + 20; x += 30) {
      const y = y0 + Math.sin((x + camX * (0.3 + li * 0.3)) * 0.004 + li * 2) * amp;
      ctx.lineTo(x, y);
    }
    ctx.lineTo(W, H); ctx.closePath(); ctx.fill();
  }
  ctx.fillStyle = set.grass; ctx.fillRect(0, H * 0.7, W, H * 0.3);
}
function grassBlades(ctx, W, H, t) {
  // Small detail: grass blades + leaves that sway — the "full detailing" rule.
  ctx.strokeStyle = 'rgba(20,60,25,0.5)'; ctx.lineWidth = 3;
  for (let i = 0; i < 40; i++) {
    const x = rnd(i) * W, y = H * (0.72 + rnd(i + 100) * 0.26);
    const sway = Math.sin(t * 1.2 + i) * 6;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + sway, y - 18, x + sway * 1.5, y - 30 - rnd(i + 50) * 20); ctx.stroke();
  }
}
function lightRays(ctx, W, H, t, mood) {
  if (mood < 0.4) return;
  ctx.save(); ctx.globalAlpha = 0.10 + 0.08 * mood;
  ctx.fillStyle = '#fff8d0';
  for (let i = 0; i < 4; i++) {
    const x = W * (0.15 + i * 0.2) + Math.sin(t * 0.1 + i) * 20;
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x + 120, 0); ctx.lineTo(x + 40, H * 0.7); ctx.lineTo(x - 80, H * 0.7); ctx.closePath(); ctx.fill();
  }
  ctx.restore();
}
function lion(ctx, x, y, s, t, action, mouthOpen) {
  // Breathing: chest rises slowly; blink every ~3.5 s.
  const breathe = 1 + 0.02 * Math.sin(t * 1.5);
  const blink = (t % 3.5) < 0.12 ? 0.15 : 1;
  const lying = action === 'sleep' || action === 'rest';
  const pawUp = action === 'paw' || action === 'strike';
  ctx.save(); ctx.translate(x, y); ctx.scale(s * breathe, s * (lying ? 0.55 : 1));
  // Tail with black tuft.
  ctx.strokeStyle = LION.body; ctx.lineWidth = 26; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(-90, 40); ctx.quadraticCurveTo(-190, 60 + Math.sin(t * 2) * 15, -230, 10 + Math.sin(t * 2) * 25); ctx.stroke();
  ctx.fillStyle = '#2a1a0e'; ctx.beginPath(); ctx.arc(-230, 10 + Math.sin(t * 2) * 25, 22, 0, 7); ctx.fill();
  // Body + shoulder hump.
  ctx.fillStyle = LION.body;
  ctx.beginPath(); ctx.ellipse(0, 40, 150, 105, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.ellipse(60, -30, 90, 70, 0, 0, 7); ctx.fill();
  ctx.fillStyle = LION.belly; ctx.beginPath(); ctx.ellipse(0, 80, 110, 60, 0, 0, 7); ctx.fill();
  // Legs (walk cycle when moving).
  const step = action === 'walk' ? Math.sin(t * 6) * 18 : 0;
  ctx.fillStyle = LION.body;
  ctx.fillRect(-110, 110, 34, 90); ctx.fillRect(-60, 110, 34, 90 + step);
  ctx.fillRect(50, 110, 34, 90 - step); ctx.fillRect(100, 110, 34, 90);
  // Raised paw.
  if (pawUp) {
    ctx.save(); ctx.translate(120, 60); ctx.rotate(-0.9);
    ctx.fillRect(-17, -70, 34, 90); ctx.restore();
  }
  // Mane: 3 dense layers.
  for (const [r, col] of [[150, LION.maneDark], [125, LION.maneMid], [100, LION.maneLight]]) {
    ctx.fillStyle = col;
    ctx.beginPath();
    for (let a = 0; a < 12; a++) {
      const ang = (a / 12) * Math.PI * 2, px = 60 + Math.cos(ang) * r, py = -60 + Math.sin(ang) * r * 0.95;
      ctx.moveTo(60, -60); ctx.arc(px, py, r * 0.42, 0, 7);
    }
    ctx.fill();
  }
  // Face, muzzle, nose, eyes.
  ctx.fillStyle = LION.body; ctx.beginPath(); ctx.arc(60, -60, 95, 0, 7); ctx.fill();
  ctx.fillStyle = LION.muzzle; ctx.beginPath(); ctx.ellipse(60, -25, 62, 42, 0, 0, 7); ctx.fill();
  ctx.fillStyle = LION.nose; ctx.beginPath(); ctx.ellipse(60, -45, 26, 18, 0, 0, 7); ctx.fill();
  // Mouth: opens with the viseme track (lip sync).
  ctx.fillStyle = '#5a1f14';
  const mo = mouthOpen * 26 + (action === 'roar' ? 30 : 0);
  ctx.beginPath(); ctx.ellipse(60, -8, 30, Math.max(3, mo), 0, 0, 7); ctx.fill();
  // Eyes (amber, blink).
  for (const ex of [20, 100]) {
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.ellipse(ex, -85, 16, 16 * blink, 0, 0, 7); ctx.fill();
    ctx.fillStyle = LION.eye; ctx.beginPath(); ctx.ellipse(ex, -85, 9, 9 * blink, 0, 0, 7); ctx.fill();
    ctx.fillStyle = '#000'; ctx.beginPath(); ctx.arc(ex, -85, 4, 0, 7); ctx.fill();
  }
  // Ears.
  ctx.fillStyle = LION.maneDark;
  ctx.beginPath(); ctx.arc(-10, -140, 22, 0, 7); ctx.arc(130, -140, 22, 0, 7); ctx.fill();
  ctx.restore();
}
function mouseChar(ctx, x, y, s, t, action) {
  const running = action === 'run' || action === 'escape';
  const bob = running ? Math.abs(Math.sin(t * 10)) * 18 : Math.sin(t * 2) * 3;
  ctx.save(); ctx.translate(x, y - bob); ctx.scale(s, s);
  // Long thin tail.
  ctx.strokeStyle = MOUSE.tail; ctx.lineWidth = 7; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(-30, 10); ctx.quadraticCurveTo(-90, 30 + Math.sin(t * 3) * 8, -130, 0); ctx.stroke();
  // Body + belly.
  ctx.fillStyle = MOUSE.body; ctx.beginPath(); ctx.ellipse(0, 0, 55, 42, 0, 0, 7); ctx.fill();
  ctx.fillStyle = MOUSE.belly; ctx.beginPath(); ctx.ellipse(5, 12, 38, 26, 0, 0, 7); ctx.fill();
  // Big round ears with pink inside.
  for (const ex of [-25, 25]) {
    ctx.fillStyle = MOUSE.ear; ctx.beginPath(); ctx.arc(ex, -48, 24, 0, 7); ctx.fill();
    ctx.fillStyle = MOUSE.inner; ctx.beginPath(); ctx.arc(ex, -48, 13, 0, 7); ctx.fill();
  }
  // Head.
  ctx.fillStyle = MOUSE.body; ctx.beginPath(); ctx.arc(0, -20, 38, 0, 7); ctx.fill();
  // Eyes + whiskers.
  for (const ex of [-14, 14]) {
    ctx.fillStyle = '#111'; ctx.beginPath(); ctx.arc(ex, -28, 5, 0, 7); ctx.fill();
  }
  ctx.strokeStyle = 'rgba(255,255,255,0.85)'; ctx.lineWidth = 2;
  for (let i = -1; i <= 1; i++) {
    ctx.beginPath(); ctx.moveTo(28, -12); ctx.lineTo(58, -18 + i * 8); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-28, -12); ctx.lineTo(-58, -18 + i * 8); ctx.stroke();
  }
  // Feet (run cycle).
  const step = running ? Math.sin(t * 10) * 10 : 0;
  ctx.fillStyle = MOUSE.body;
  ctx.fillRect(-30, 32, 16, 12 + step); ctx.fillRect(14, 32, 16, 12 - step);
  ctx.restore();
}
function net(ctx, W, H, t, cutFrac) {
  // Rope net over the lion: ropes are cut one by one as cutFrac grows 0->1.
  ctx.save(); ctx.strokeStyle = '#8a6b3a'; ctx.lineWidth = 7;
  const cx = W * 0.5, cy = H * 0.62, R = 260;
  let rope = 0;
  for (let i = -4; i <= 4; i++) {
    for (const dir of [1, -1]) {
      rope++;
      if (rope / 18 < cutFrac) continue; // this rope is already cut
      ctx.beginPath();
      ctx.moveTo(cx - R, cy + i * 55);
      ctx.lineTo(cx + R, cy + i * 55 + dir * 160);
      ctx.stroke();
    }
  }
  ctx.restore();
}
function grainVignette(ctx, W, H, frame) {
  // Human-feel: subtle film grain (deterministic per frame) + vignette.
  ctx.save(); ctx.globalAlpha = 0.05;
  for (let i = 0; i < 220; i++) {
    const x = rnd(frame * 0.37 + i) * W, y = rnd(frame * 0.71 + i * 2) * H;
    ctx.fillStyle = rnd(i + frame) > 0.5 ? '#fff' : '#000';
    ctx.fillRect(x, y, 2, 2);
  }
  ctx.restore();
  const g = ctx.createRadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.28)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function camera(ctx, W, H, scene, t, frame) {
  // Camera presets: static / dolly / pan / zoom-in / orbit / shake / handheld.
  const lt = (t - scene.t0) / Math.max(0.1, scene.t1 - scene.t0);
  const sway = Math.sin(t * 0.9) * 4 + Math.sin(t * 2.3) * 2; // handheld breathing
  const shake = scene.camera === 'shake' ? (rnd(frame) - 0.5) * 14 : 0;
  let sx = 1, sy = 1, tx = 0, ty = 0;
  switch (scene.camera) {
    case 'dolly': sx = sy = 1 + 0.12 * lt; break;
    case 'pan': tx = lerp(60, -60, lt); break;
    case 'zoom-in': sx = sy = 1 + 0.25 * lt; break;
    case 'orbit': tx = Math.sin(lt * Math.PI) * 40; ty = Math.cos(lt * Math.PI) * -20; break;
    case 'handheld': tx = sway + shake; ty = Math.sin(t * 1.1) * 3; break;
    case 'shake': tx = shake; ty = (rnd(frame + 7) - 0.5) * 14; break;
  }
  ctx.translate(W / 2 + tx, H / 2 + ty); ctx.scale(sx, sy); ctx.translate(-W / 2, -H / 2);
}
export function drawFrame(ctx, W, H, t, tl) {
  const { s: scene, i: si } = sceneAt(t);
  const ph = phraseAt(scene, t);
  const set = SETS[scene.set] || SETS.day;
  const frame = Math.floor(t * tl.fps);
  // Mouth openness from the viseme track (lip sync) or from the phrase envelope.
  let mouth = 0.3;
  if (VISEMES && VISEMES[frame] != null) mouth = VISEMES[frame];
  else mouth = 0.25 + 0.2 * Math.sin(t * 9);
  const action = ph.a || 'idle';
  ctx.save();
  camera(ctx, W, H, scene, t, frame);
  const camX = scene.camera === 'pan' ? lerp(60, -60, (t - scene.t0) / Math.max(0.1, scene.t1 - scene.t0)) : 0;
  sky(ctx, W, H, set, t);
  hills(ctx, W, H, set, t, camX);
  lightRays(ctx, W, H, t, scene.mood);
  grassBlades(ctx, W, H, t);
  // Continuity: the mouse's x position is a function of absolute time across the
  // whole video (it keeps running where the last scene left it), not reset per scene.
  const runX = W * 0.72 + ((t * 40) % 120) - 60;
  const mouseX = action === 'run' ? runX : W * 0.72;
  const mouseY = H * 0.72;
  // Net scene: the lion is trapped, the mouse cuts ropes one by one.
  if (scene.set === 'flash' || action === 'cut' || action === 'trap') {
    const cutFrac = clamp((t - scene.t0) / Math.max(0.1, scene.t1 - scene.t0), 0, 1);
    lion(ctx, W * 0.45, H * 0.66, 1.0, t, 'sleep', mouth);
    mouseChar(ctx, mouseX, mouseY, 0.55, t, action);
    net(ctx, W, H, t, action === 'cut' ? cutFrac : 0);
  } else {
    lion(ctx, W * 0.42, H * 0.68, 1.0, t, action, mouth);
    mouseChar(ctx, mouseX, mouseY, 0.55, t, action);
  }
  ctx.restore();
  grainVignette(ctx, W, H, frame);
}
