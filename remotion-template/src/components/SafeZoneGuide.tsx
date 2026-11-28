// SafeZoneGuide.tsx — shows the vertical safe zone (central 1080x1350 band)
// as a dev-only overlay. Never render this into the final video.
import React from 'react';

export const SafeZoneGuide = ({ show = false }) => {
  if (!show) return null;
  return (
    <div style={{ position: 'absolute', inset: 0, pointerEvents: 'none' }}>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 250, bottom: 450, border: '2px dashed #00e5ff' }} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: 250, background: 'rgba(255,0,0,0.15)' }} />
      <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: 450, background: 'rgba(255,0,0,0.15)' }} />
    </div>
  );
};
