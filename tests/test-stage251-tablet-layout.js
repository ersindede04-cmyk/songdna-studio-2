#!/usr/bin/env node
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const tablet=html.slice(html.indexOf('/* Stage251 tablet normalization'),html.lastIndexOf('</style>'));
assert.ok(tablet.length>0,'tablet normalization block must exist');
for(const rule of [
  '@media (min-width:760px) and (max-width:1179px)',
  'grid-template-areas:"top top" "hero hero" "nav content" "footer footer"',
  '.app > .mobile-tabs',
  '.app > #generatorPanel.active',
  '.app > #resultsPanel.active',
  'max-height:calc(100dvh - 24px)',
  'min-height:48px',
  'flex-wrap:wrap',
  '@media (min-width:760px) and (max-width:979px)',
  '@media (min-width:980px) and (max-width:1179px) and (orientation:portrait)',
  '@media (min-width:980px) and (max-width:1179px) and (orientation:landscape)',
  '.app > #generatorPanel.active > #smartProductionModePanel',
  'grid-template-columns:repeat(2,minmax(0,1fr))',
  '@media (orientation:landscape) and (min-width:760px) and (max-height:700px)'
]) assert.ok(tablet.includes(rule),`missing tablet rule: ${rule}`);
for(const rel of ['www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']) {
  assert.equal(fs.readFileSync(path.join(root,rel),'utf8'),html,`${rel} must mirror root HTML`);
}
console.log('Stage251 tablet layout CSS PASS: 7–8 inch and 10–11 inch portrait/landscape breakpoints, navigation rail, responsive workspaces, touch targets and overflow safeguards are present and mirrored.');
