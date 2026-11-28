# Remotion template

Renders `src/art.js` frames with Remotion 4.x (PC path).

## Use

```bash
cd remotion-template
npm install
cp ../work/timeline.json public/timeline.json   # run.sh does this before rendering
npm run render        # -> out/silent.mp4
npm run dev           # Remotion Studio preview
```

Optional: `npm run skills` installs the official Remotion agent skills
(`npx remotion skills add`) — do not duplicate their rules in this skill.

## Components

- `src/components/CharacterRig.tsx` — extension point for new character rigs
- `src/components/Captions.tsx` — TikTok-style word captions (off by default; the skill's videos have no on-screen text unless asked)
- `src/components/TransitionWrapper.tsx` — cut / crossfade / dip-to-black
- `src/components/SafeZoneGuide.tsx` — dev-only safe-zone overlay (never in the final render)

## Standalone

To use this template outside the repo, copy the repo's `src/` folder
(`art.js`, `index.jsx`, `Root.jsx`, `components/Video.tsx`) into this
template and change `src/index.ts` to `export * from './Root'`.
