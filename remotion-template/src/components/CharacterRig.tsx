// CharacterRig.tsx — a reusable character rig component for the Remotion template.
// The real drawing lives in src/art.js (single source of truth); this component
// is the template's extension point for new characters: add a rig here, then
// wire its draw function into art.js.
import React from 'react';

export const CharacterRig = ({ name, x, y, scale = 1, mood = 0.5 }) => {
  // Placeholder: the canvas renderer (art.js) draws characters directly.
  // This component exists so template users can compose DOM-based overlays
  // (e.g. safe-zone guides) around the canvas.
  return null;
};
