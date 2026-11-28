// captions-draw.js — word-synced styled on-screen captions (burned in by the
// Node-canvas renderer). NOT part of art.js: art.js stays text-free so the
// "no on-screen text" QA rule still applies to it. Captions are a PER-VIDEO
// TOGGLE — timeline.json `captions: { enabled: true }` turns them on; when
// `enabled` is false (or missing) this module is never called and the video
// has zero on-screen text, exactly like the v1 story reel.
// Style "pill-amber" (the default): the active phrase sits on a deep-indigo
// rounded pill with an amber border; spoken words are cream, the word being
// spoken RIGHT NOW is amber + glowing + pops bigger. Unique colours, never
// plain white subtitles. Timing comes from work/words.json (faster-whisper
// word timestamps, or the phrase-timing fallback in scripts/captions.py) and
// the timeline's phrase windows — words are never guessed from character
// counts at render time.
// Usage (render_node.mjs): setWords(words); drawCaptions(ctx, W, H, t, tl).
let WORDS = null;

export function setWords(words) { WORDS = words; }

const STYLE = {
  fontPx: 62,
  font: '"Noto Sans Devanagari", sans-serif',
  pillFill: 'rgba(26, 14, 54, 0.78)',
  pillStroke: '#ffb020',
  wordIdle: '#fff3d6',
  wordActive: '#ffb020',
  maxLineWidth: 0.86, // of frame width
  centerY: 0.835, // of frame height — lower third, below the characters
};

function roundRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

function phraseAt(tl, t) {
  for (const s of tl.scenes) {
    for (const p of s.phr) if (t >= p.t0 && t < p.t1) return p;
  }
  return null;
}

// Wrap the phrase words into lines of <= maxWidth px, using real text metrics.
function wrapLines(ctx, words, maxWidth) {
  const lines = [];
  let cur = [];
  let curW = 0;
  const spaceW = ctx.measureText(' ').width;
  for (const w of words) {
    const ww = ctx.measureText(w.word).width;
    if (cur.length && curW + spaceW + ww > maxWidth) { lines.push(cur); cur = []; curW = 0; }
    if (cur.length) curW += spaceW;
    cur.push({ ...w, w: ww });
    curW += ww;
  }
  if (cur.length) lines.push(cur);
  return lines.slice(0, 2); // max 2 lines on a vertical reel
}

export function drawCaptions(ctx, W, H, t, tl) {
  if (!WORDS || !WORDS.length) return;
  const ph = phraseAt(tl, t);
  if (!ph) return;
  // Words of THIS phrase: count-based assignment (not a time filter — float
  // rounding at phrase edges let the next phrase's first word leak in).
  const nWords = ph.txt.split(/\s+/).filter(Boolean).length;
  let startIdx = WORDS.findIndex((w) => w.start >= ph.t0 - 0.05);
  if (startIdx < 0) return;
  const words = WORDS.slice(startIdx, startIdx + nWords);
  if (!words.length) return;
  // Fade in/out at phrase edges.
  const fade = Math.min(1, (t - ph.t0) / 0.15, (ph.t1 - t) / 0.15);
  if (fade <= 0) return;

  const maxW = W * STYLE.maxLineWidth;
  // Auto-fit: shrink the font until the phrase fits in 2 lines (min 44px).
  let px = STYLE.fontPx;
  let lines = [];
  while (px >= 44) {
    ctx.font = `700 ${px}px ${STYLE.font}`;
    lines = wrapLines(ctx, words, maxW);
    if (lines.length <= 2) break;
    px -= 6;
  }
  ctx.font = `700 ${px}px ${STYLE.font}`;
  const lineH = px * 1.35;
  const spaceW = ctx.measureText(' ').width;
  ctx.save();
  ctx.globalAlpha = fade;
  ctx.textBaseline = 'middle';
  // Measure the block so the pill hugs the text.
  const lineWidths = lines.map((ln) => ln.reduce((a, w, i) => a + w.w + (i ? spaceW : 0), 0));
  const blockW = Math.max(...lineWidths);
  const blockH = lines.length * lineH;
  const padX = 34, padY = 22;
  const pillX = (W - blockW) / 2 - padX;
  const pillY = H * STYLE.centerY - blockH / 2 - padY;
  const pillW = blockW + padX * 2;
  const pillH = blockH + padY * 2;
  // Pill: deep-indigo fill, amber border, soft shadow.
  ctx.shadowColor = 'rgba(0,0,0,0.45)';
  ctx.shadowBlur = 24;
  ctx.shadowOffsetY = 6;
  roundRect(ctx, pillX, pillY, pillW, pillH, 30);
  ctx.fillStyle = STYLE.pillFill;
  ctx.fill();
  ctx.shadowColor = 'transparent';
  ctx.shadowBlur = 0;
  ctx.shadowOffsetY = 0;
  ctx.lineWidth = 4;
  ctx.strokeStyle = STYLE.pillStroke;
  ctx.stroke();
  // Words: idle = cream, active = amber + glow + pop.
  lines.forEach((ln, li) => {
    const lw = lineWidths[li];
    let x = (W - lw) / 2;
    const y = H * STYLE.centerY + (li - (lines.length - 1) / 2) * lineH;
    ln.forEach((w, wi) => {
      const active = t >= w.start && t < w.end;
      const since = t - w.start;
      const pop = active ? 1 + 0.14 * Math.max(0, 1 - since / 0.14) : 1;
      ctx.save();
      ctx.translate(x + w.w / 2, y);
      ctx.scale(pop, pop);
      if (active) {
        ctx.shadowColor = '#ffb020';
        ctx.shadowBlur = 20;
        ctx.fillStyle = STYLE.wordActive;
      } else {
        ctx.fillStyle = STYLE.wordIdle;
      }
      ctx.textAlign = 'center';
      ctx.fillText(w.word, 0, 0);
      // Amber underline under the active word.
      if (active) {
        ctx.shadowBlur = 0;
        ctx.fillStyle = '#ffb020';
        ctx.fillRect(-w.w / 2 + 4, px * 0.42, w.w - 8, 5);
      }
      ctx.restore();
      x += w.w + spaceW;
    });
  });
  ctx.restore();
}
