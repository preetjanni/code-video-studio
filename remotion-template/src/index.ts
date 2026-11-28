// Template entry — re-exports the repo-root Remotion entry (src/index.jsx),
// so the template and the Node-canvas renderer share the exact same art.js.
// Standalone use: copy the repo's src/ folder into this template and change
// this import to './Root'.
export * from '../../src/index.jsx';
