// TransitionWrapper.tsx — transition between scenes (cut / crossfade / dip-to-black).
// The canvas renderer draws hard cuts by default; this wrapper is for DOM-based
// compositions that want a crossfade between two canvas layers.
import React from 'react';
import { interpolate, useCurrentFrame } from 'remotion';

export const TransitionWrapper = ({ children, transition = 'cut', duration = 15 }) => {
  const frame = useCurrentFrame();
  if (transition === 'crossfade') {
    const opacity = interpolate(frame, [0, duration], [0, 1], { extrapolateRight: 'clamp' });
    return <div style={{ opacity }}>{children}</div>;
  }
  if (transition === 'dip-to-black') {
    const black = interpolate(frame, [0, duration / 2, duration], [1, 0, 1], { extrapolateRight: 'clamp' });
    return (
      <div>
        {children}
        <div style={{ position: 'absolute', inset: 0, background: '#000', opacity: 1 - black }} />
      </div>
    );
  }
  return <>{children}</>;
};
