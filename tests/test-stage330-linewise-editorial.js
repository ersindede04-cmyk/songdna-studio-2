'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const C=require('../score-calibration-engine.js');
global.SongDnaScoreCalibrationEngine=C;
const L=require('../lyrics-coherence-engine.js');
const M=require('../music-fit-engine.js');
const F=require('../cultural-dna-fit-engine.js');
const lyrics='[Verse 1]\nBu sözü içimde taşıyorum\nBir karar verdim, geri dönmedim\n[Chorus]\nKendi yolumu seçtim';
const lines=lyrics.split(/\r?\n/);
const ledger=(statuses={})=>lines.map((line,i)=>({line_number:i+1,exact_line:line,status:/^\s*\[[^\]]+\]\s*$/.test(line)?'structural':(statuses[i+1]||'clean'),note:''}));
const scores={language_naturalness:8.8,meaning_story:8.7,rhyme_flow:8.4,singability:8.2,genre_fit:8.6,language_identity:9.2};

test('LYRICMIND requires an exact, complete line-by-line ledger before issuing a score',()=>{
 const prompt=L.buildAuditPrompt({languageLabel:'Turkish',dna:'Modern Trap / Drill',style:'Modern Trap / Drill'},lyrics);
 for(const marker of ['MANDATORY LINE-BY-LINE REVIEW LEDGER','Do not sample only obvious lines','Modern Trap/Drill','PRIMARY Music DNA','line_reviews'])assert.ok(prompt.includes(marker),marker);
 const full=L.parseAuditResponse(JSON.stringify({overall_score:8.8,scores,summary:'Review',line_reviews:ledger(),issues:[]}),lyrics,{});
 assert.equal(full.reviewCoverage.complete,true);assert.equal(full.reviewCoverage.totalLines,5);assert.equal(full.overallScore,8.7);
 const partial=L.parseAuditResponse(JSON.stringify({overall_score:9.8,scores,summary:'Looks perfect',line_reviews:ledger().slice(0,3),issues:[]}),lyrics,{});
 assert.equal(partial.status,'incomplete_review');assert.equal(partial.overallScore,null);assert.deepEqual(partial.reviewCoverage.missingLines,[4,5]);
});

test('LYRICMIND rejects mismatched source lines and issue/ledger contradictions',()=>{
 const wrong=ledger();wrong[1]={...wrong[1],exact_line:'invented line'};
 const parsed=L.parseAuditResponse(JSON.stringify({overall_score:9.9,scores,summary:'Fine',line_reviews:wrong,issues:[]}),lyrics,{});
 assert.equal(parsed.reviewCoverage.complete,false);assert.equal(parsed.overallScore,null);assert.ok(parsed.reviewCoverage.invalidLines.includes(2));
 const issue={line_number:2,exact_quote:'içimde taşıyorum',severity:'high',confidence:'high',category:'language',reason:'Yapay kullanım',suggested_replacement:'aklımda tutuyorum'};
 const conflict=L.parseAuditResponse(JSON.stringify({overall_score:9.8,scores,summary:'Issue',line_reviews:ledger(),issues:[issue]}),lyrics,{});
 assert.equal(conflict.reviewCoverage.complete,false);assert.equal(conflict.overallScore,null);
});

test('score calibration requires all dimensions and applies evidence ceilings without confidence inflation',()=>{
 const complete={complete:true};
 const oneHigh=C.calibrate('lyricsEditorial',{status:'assessed',scores,reportedOverall:9.8,issues:[{line_number:2,exact_quote:'x',severity:'high',confidence:'high'}],reviewCoverage:complete});
 assert.equal(oneHigh.overallScore,8.1);assert.equal(oneHigh.evidenceCeiling,8.4);
 const threeHigh=C.calibrate('lyricsEditorial',{status:'assessed',scores,reportedOverall:9.8,issues:[2,3,5].map(line_number=>({line_number,exact_quote:'x'+line_number,severity:'high',confidence:'high'})),reviewCoverage:complete});
 assert.equal(threeHigh.overallScore,6.8);
 const uncertain=C.calibrate('lyricsEditorial',{status:'assessed',scores,reportedOverall:9.8,issues:[{line_number:2,exact_quote:'x',severity:'high',confidence:'low'}],reviewCoverage:complete});
 assert.equal(uncertain.issuePenalty,0);
 const missingCore=C.calibrate('lyricsEditorial',{status:'assessed',scores:{...scores,meaning_story:null},reportedOverall:9.9,issues:[],reviewCoverage:complete});
 assert.equal(missingCore.status,'insufficient');assert.equal(missingCore.overallScore,null);
 const noLedger=C.calibrate('lyricsEditorial',{status:'assessed',scores,reportedOverall:9.9,issues:[],reviewCoverage:{complete:false}});
 assert.equal(noLedger.status,'insufficient');assert.equal(noLedger.overallScore,null);
});

test('Music Fit and Cultural DNA Fit enforce their own line-by-line ledgers',()=>{
 const musicLines=[{line_number:1,exact_line:'[Verse 1]',status:'structural'},{line_number:2,exact_line:'Bu sözü içimde taşıyorum',status:'compatible'},{line_number:3,exact_line:'Bir karar verdim, geri dönmedim',status:'compatible'},{line_number:4,exact_line:'[Chorus]',status:'structural'},{line_number:5,exact_line:'Kendi yolumu seçtim',status:'compatible'}];
 const music=M.parseAuditResponse(JSON.stringify({status:'assessed',overall_score:9.5,scores:{lyrics_to_dna:9,tempo_and_phrase_flow:9,vocal_delivery_fit:9,section_and_hook_structure:9,transition_and_energy_fit:9,arrangement_role_fit:9},summary:'Fit',line_reviews:musicLines,issues:[],limitations:[]}),lyrics,{dna:'Pop'});
 assert.equal(music.status,'assessed');assert.equal(music.reviewCoverage.complete,true);assert.equal(music.overallScore,8.8,'uniform dimension pattern is capped');
 const culturalLines=[{line_number:1,exact_line:'[Verse 1]',status:'structural'},{line_number:2,exact_line:'Bu sözü içimde taşıyorum',status:'neutral'},{line_number:3,exact_line:'Bir karar verdim, geri dönmedim',status:'neutral'},{line_number:4,exact_line:'[Chorus]',status:'structural'},{line_number:5,exact_line:'Kendi yolumu seçtim',status:'neutral'}];
 const culture=F.parseAuditResponse(JSON.stringify({status:'assessed',profile_id:'bozlak',overall_score:9,scores:{tradition_identity:9,regional_accuracy:9,poetic_form:9,language_register:9,imagery_theme:9,performability:9,cultural_consistency:9},summary:'Source-grounded',line_reviews:culturalLines,evidence:[{claim:'documented',source:'Yılmaz & Mak, 2024, TRT Repertuarında Yer Alan Bozlakların İncelenmesi'}],issues:[],limitations:[]}),lyrics,{dna:'Bozlak'});
 assert.equal(culture.reviewCoverage.complete,true);assert.equal(culture.status,'assessed');
 const incomplete=M.parseAuditResponse(JSON.stringify({status:'assessed',overall_score:10,scores:{lyrics_to_dna:9,tempo_and_phrase_flow:9,vocal_delivery_fit:9,section_and_hook_structure:9,transition_and_energy_fit:9,arrangement_role_fit:9},line_reviews:musicLines.slice(0,4),issues:[],limitations:[]}),lyrics,{dna:'Pop'});
 assert.equal(incomplete.overallScore,null);assert.equal(incomplete.status,'incomplete_review');
});

test('runtime mirrors are synchronized and unified audit preserves independent score ownership',()=>{
 for(const file of ['app.js','lyrics-coherence-engine.js','music-fit-engine.js','cultural-dna-fit-engine.js','score-calibration-engine.js']){
  const base=fs.readFileSync(path.join(root,file),'utf8');
  const dirs=file==='app.js'?['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www']:['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www'];
  for(const dir of dirs)assert.equal(fs.readFileSync(path.join(root,dir,file),'utf8'),base,dir+'/'+file);
 }
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/parseAuditResponse\(raw,lyrics,ctx,\{domain:'independentReview'\}\)/);
 assert.match(app,/reviewCoverage/);
 const unified=fs.readFileSync(path.join(root,'unified-creative-intelligence.js'),'utf8');
 assert.match(unified,/scoresCombined:false/);
 const manifest=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 assert.equal(manifest.stage,330);assert.equal(manifest.version,'8.5.73');assert.equal(manifest.android.version_code,173);
 const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');assert.match(gradle,/versionCode = 173/);assert.match(gradle,/versionName = "8\.5\.73"/);
});
