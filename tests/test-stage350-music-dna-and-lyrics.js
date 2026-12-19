'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..');
const standards=require('../genre-lyric-standard-engine.js');

test('Universal natural lyric standard is added to the existing Lyrics prompt',()=>{
 const base='BASE LYRICS PROMPT';
 const result=standards.apply({dna:'Turkish Pop',languageLabel:'Türkçe'},base);
 assert.ok(result.startsWith(base));
 assert.match(result,/EVRENSEL DOĞAL SÖZ YAZIM STANDARDI/);
 assert.match(result,/Turkish Pop/);
 assert.match(result,/living contemporary Turkish grammar/);
});
test('Genre profiles resolve independently and preserve test-reference status',()=>{
 const cases=[['Alternative Pop','alternative-pop'],['Indie Pop','indie-pop'],['Indie Soul','indie-soul'],['Alternative R&B','alternative-rnb'],['Turkish Pop Rock','turkish-pop-rock'],['Acoustic Folk Pop','acoustic-folk-pop'],['Turkish Fantasy','turkish-fantasy'],['Özgün Müzik','original-music'],['Anadolu Psychedelic Rock','anatolian-psychedelic-rock'],['Turkish Arabesk','turkish-arabesk'],['Dance Pop','dance-pop'],['Conscious Rap','conscious-rap'],['Anadolu Rock','anatolian-rock'],['Organic Afro House','organic-afro-house'],['Modern Trap / Drill','modern-trap-drill']];
 for(const [name,id] of cases)assert.equal(standards.resolve({dna:name})?.id,id,name);
 assert.equal(standards.resolve({dna:'Alternative Pop'}).status,'first-test-reference');
 assert.equal(standards.resolve({dna:'Turkish Pop'}).status,'working-standard');
});
test('Lyrics integration wraps only makeLyricsPrompt and adds no Gemini request',()=>{
 const source=fs.readFileSync(path.join(root,'stage350-lyrics-integration.js'),'utf8');
 assert.match(source,/root\.makeLyricsPrompt=function/);
 assert.doesNotMatch(source,/fetch\(|postGemini\(|\/api\//);
 assert.match(fs.readFileSync(path.join(root,'genre-lyric-standard-engine.js'),'utf8'),/additionalGeminiCalls:0/);
});
function el(value='',options=[]){const events={};return {value,options:options.map(x=>({value:String(x),textContent:String(x),selected:false})),multiple:false,checked:false,disabled:false,open:false,textContent:'',dataset:{},addEventListener(t,f){(events[t]??=[]).push(f)},dispatchEvent(e){(events[e.type]||[]).forEach(f=>f(e))}};}
function harness(){
 const ids='restoreTraditionalProductionDefaults restoreModernProductionDefaults productionDefaultsStatus dna traditionalMusicEnabled modernMusicEnabled sharedProductionSettings smartProductionMode smartProductionModeHelp productionTechniqueMode techniqueDNA productionArrangementMode productionVariantQuick sectionArrangementMode fusion fusionSecondary threeLayerHelper fusionIntensity fusionRole fusionNotes energy mainVoice back adlib effects vocalDelivery adlibPlacement vocalTexture regionalVocalMode adlibScene adlibArrangementMode adlibAdaptationMode adlibSource adlibCustom personalAdlibs emotionType emotionIntensity atmosphereType modernArrangement bpm creativeMood creativeAtmosphere pureTraditionalProduction adlibPhraseBank adlibJargonBank adlibCultureSources dynamicProductionApproach theme naturalCommand'.split(' ');
 const e=Object.fromEntries(ids.map(x=>[x,el()]));
 const opts={smartProductionMode:['easy','advanced'],productionTechniqueMode:['auto','manual'],techniqueDNA:['none','sidechain'],productionArrangementMode:['auto','classic','modern','hybrid'],productionVariantQuick:['slow','balanced','driving','peak'],sectionArrangementMode:['adaptive','dynamic'],fusion:['0','1'],fusionSecondary:['','afro'],threeLayerHelper:['','choir'],fusionIntensity:['subtle','balanced','bold'],fusionRole:['balanced','rhythm'],energy:['0','1','2','3'],mainVoice:['0','1'],back:['0','1'],adlib:['0','1'],effects:['0','1'],vocalDelivery:['Auto / türüne göre','Keskin ritmik rap'],adlibPlacement:['Kıta sonları ve boşluklar','Nakarat cevapları'],vocalTexture:['Doğal / dengeli','Geniş stereo katman'],regionalVocalMode:['Otomatik / seçme','Batı Afrika'],adlibScene:['auto','us'],adlibArrangementMode:['Akıllı / bölüm odaklı','Minimal / boşluk odaklı'],adlibAdaptationMode:['original','adapt-main'],adlibSource:['automatic','personal'],emotionType:['auto','joy'],emotionIntensity:['1','2','3'],atmosphereType:['auto','dark'],modernArrangement:['standard','acoustic']};
 for(const [id,v] of Object.entries(opts))e[id].options=v.map(x=>({value:x,textContent:x,selected:false}));
 for(const id of ['adlibPhraseBank','adlibJargonBank','adlibCultureSources']){e[id].multiple=true;e[id].options=[{value:'x',selected:false}];}
 e.dna.value='';e.sharedProductionSettings.open=true;e.theme.value='story';e.naturalCommand.value='story brief';
 const data=new Map();let profile=null;
 const doc={documentElement:{lang:'tr'},body:{dataset:{}},getElementById:id=>e[id]||null,addEventListener(){}};
 const s={document:doc,localStorage:{getItem:k=>data.get(k)||null,setItem:(k,v)=>data.set(k,v),removeItem:k=>data.delete(k)},Event:function(type){this.type=type},selectedGlobalProfile:()=>profile,refreshProductionPreview(){}};
 vm.runInNewContext(fs.readFileSync(path.join(root,'stage295-production-state.js'),'utf8'),s);
 return {e,data,s,get profile(){return profile},set profile(x){profile=x}};
}
test('Empty primary Music DNA is unknown, not incorrectly profile zero',()=>{const h=harness();assert.equal(h.s.SongDnaProductionDefaults.activeDomain(),'unknown');});
test('Category reset dispatches cleared-input events and preserves the song brief',()=>{
 const h=harness(),e=h.e;let cleared=0;e.dna.value='1';h.profile={id:'MOD-1',music_domain:'modern'};e.fusionNotes.value='custom';e.fusionNotes.addEventListener('change',()=>cleared++);e.naturalCommand.value='keep my story';e.theme.value='keep this theme';
 const r=h.s.SongDnaProductionDefaults.reset('modern');
 assert.equal(r.ok,true);assert.equal(e.fusionNotes.value,'');assert.equal(cleared,1);assert.equal(e.naturalCommand.value,'keep my story');assert.equal(e.theme.value,'keep this theme');assert.equal(e.smartProductionMode.value,'easy');
});
test('Smart Production mode is saved and restored independently by category',()=>{
 const h=harness(),e=h.e,api=h.s.SongDnaProductionDefaults;e.dna.value='1';h.profile={id:'MOD-1',music_domain:'modern'};e.smartProductionMode.value='advanced';e.smartProductionMode.dispatchEvent(new h.s.Event('change'));
 h.profile={id:'TRAD-1',music_domain:'traditional'};e.dna.value='2';api.onMusicDnaChange();assert.equal(e.smartProductionMode.value,'easy');
 h.profile={id:'MOD-1',music_domain:'modern'};e.dna.value='1';api.onMusicDnaChange();assert.equal(e.smartProductionMode.value,'advanced');
});
test('Music domain recovery remembers a selection per category and blocks disabling both domains',()=>{
 const source=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(source,/songdna_main_music_dna_by_domain_v1/);assert.match(source,/rememberedIndex/);assert.match(source,/At least one music domain must remain enabled/);assert.match(source,/SongDnaMusicDomainState=/);assert.match(source,/preferredDomain/);assert.match(source,/recoveryDomain/);assert.match(source,/previousDomain===preferredDomain/);assert.match(source,/!preferredDomain&&previousMain===''/);
});
test('Workspace mode bridge enables the matching Music DNA domain',()=>{
 const source=fs.readFileSync(path.join(root,'stage350-music-dna-mode-bridge.js'),'utf8');
 assert.match(source,/ensureDomainEnabled/);assert.match(source,/mode==='traditional'\?'traditional':'modern'/);
});
