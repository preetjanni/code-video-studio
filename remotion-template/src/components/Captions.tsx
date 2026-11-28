// Captions.tsx — word-highlight captions (TikTok-style) for the Remotion template.
// Reads work/words.json. Captions are OPTIONAL and off by default: the skill's
// videos have NO on-screen text unless the user explicitly asks for captions.
// When on, words stay inside the central 1080x1350 safe zone.
import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';

export const Captions = ({ words, enabled = false }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!enabled || !words) return null;
  const t = frame / fps;
  const active = words.filter((w) => t >= w.start && t < w.end);
  if (!active.length) return null;
  return (
    <div style={{
      position: 'absolute', left: '50%', top: '62%', transform: 'translateX(-50%)',
      fontFamily: 'Noto Sans Devanagari, sans-serif', fontSize: 64, fontWeight: 800,
      color: '#fff', textShadow: '0 4px 24px rgba(0,0,0,0.8)', textAlign: 'center',
      maxWidth: 980, lineHeight: 1.2,
    }}>
      {active.map((w) => <span key={w.start}>{w.word} </span>)}
    </div>
  );
};
