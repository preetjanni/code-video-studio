// Root.jsx — Remotion composition. Reads work/timeline.json (built by sync.mjs)
// and draws every frame with src/art.js. No on-screen text — the video is
// voice + moving visuals only.
import React from 'react';
import { Composition } from 'remotion';
import { Video } from './components/Video';

export const Root = () => {
  return (
    <Composition
      id="Main"
      component={Video}
      durationInFrames={2700}
      fps={60}
      width={1080}
      height={1920}
    />
  );
};
