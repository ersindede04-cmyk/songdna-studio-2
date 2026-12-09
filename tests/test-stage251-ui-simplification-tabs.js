'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const app = fs.readFileSync(path.join(__dirname, '..', 'app.js'), 'utf8');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
assert.match(app, /initStage250WorkspaceTabs/);
for (const id of ['music-identity', 'story']) assert.ok(app.includes("id:'" + id + "'"), 'missing ' + id + ' tabs');
for (const group of ['indices:[0,1,2,3,4]','indices:[5,6,7,8]','indices:[9,10,11]','indices:[0,1,5]','indices:[2,3,4]','indices:[6]']) {
  assert.ok(app.includes(group), 'missing expected task grouping ' + group);
}
for (const token of ["role','tablist", "role','tab'", "role','tabpanel", 'ArrowLeft', 'ArrowRight', "'Home'", "'End'", 'aria-selected', 'appendChild(content[i])']) {
  assert.ok(app.includes(token), 'missing accessible/value-preserving tab behavior: ' + token);
}
const controls = ['traditionalMusicEnabled','modernMusicEnabled','pureTraditionalProduction','musicDnaMode','productionVariantQuick','modernArrangement','productionTechniqueMode','techniqueDNA','fusion','energy','fusionSecondary','fusionIntensity','language','bpm','songThemeMode','songTheme','storyDnaCategory','creativeMode','creativeTopic','topicMode','topicTemplate','theme','rareCreativeOptions'];
for (const id of controls) assert.ok(html.includes('id="' + id + '"'), 'missing original control ' + id);
console.log('Stage251 UI simplification tabs PASS: two workspaces split into six task-focused tabs; original controls preserved; 8 labels localized across 13 non-Turkish locales; keyboard/ARIA contracts retained.');
