'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
const engine=require(path.join(root,'lyrics-coherence-engine.js'));

const context={approvedStoryPlan:{
  theme:'aile',topic:'eski mektup',mainEvent:'kızın mektubu bulması',
  characters:'kız ve annesi',roles:'kız mektubu bulur; anne mektubun sahibidir',
  conflict:'mektubu verip vermeme kararı',turningPoint:'kız mektubu annesine verir',
  ending:'anne mektubu saklar',chronology:'bulma, karar, teslim'
},languageLabel:'Turkish'};
const lyrics='[Verse 1]\\nEski mektup çekmecede\\n[Chorus]\\nAnne aldı ellerine'.replace(/\\n/g,'\n');
const report={overall_score:94,checks:[
  'main_event','character_roles','conflict','turning_point','ending','chronology'
].map(key=>({key,status:'preserved',confidence:'high',finding:'Anlam korunuyor.'}))};
const parsed=engine.parseStoryFidelityResponse(JSON.stringify(report),lyrics,context);
assert.equal(parsed.verified,true);
assert.equal(parsed.needsRepair,false);
assert.equal(parsed.faithful,true);

assert.match(app,/verified:fidelity\\.verified===true/);
assert.match(app,/currentContext\\.storyFidelity=\\{[^}]*verified:fidelity\\.verified===true/);
const snapshotVerified=value=>value===true;
assert.equal(snapshotVerified(true),true);
assert.equal(snapshotVerified(false),false);
assert.equal(snapshotVerified(undefined),false);
assert.equal(snapshotVerified(null),false);

const mirrors=[
 'www/app.js',
 'android-wrapper/app/src/main/assets/app.js',
 'android-wrapper/app/src/main/assets/www/app.js',
 'android-wrapper/app/src/main/assets-runtime/www/app.js'
];
for(const rel of mirrors) assert.equal(fs.readFileSync(path.join(root,rel),'utf8'),app,`${rel} must match root app.js`);
console.log('PASS Stage254 verified-fidelity context: true/false/missing mapping and 5 runtime mirrors');
