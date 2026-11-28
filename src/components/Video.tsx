// Video.tsx — Remotion canvas component. Draws with src/art.js via a 2D context.
import React, { useEffect, useRef } from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { build, drawFrame } from '../art.js';

export const Video = () => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const ref = useRef(null);
  const tlRef = useRef(null);

  if (!tlRef.current) {
    // timeline.json is inlined at build time by the Remotion bundler's static file support;
    // in dev, place a copy at public/timeline.json (run.sh copies it there before rendering).
    tlRef.current = require('../../work/timeline.json');
    build(tlRef.current);
  }

  useEffect(() => {
    const canvas = ref.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    drawFrame(ctx, width, height, frame / fps, tlRef.current);
  }, [frame, fps, width, height]);

  return <canvas ref={ref} width={width} height={height} style={{ width: '100%', height: '100%' }} />;
};
