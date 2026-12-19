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
 const h=harness(),e=h.e;let cleared=0,inputCleared=0;e.dna.value='1';h.profile={id:'MOD-1',music_domain:'modern'};e.fusionNotes.value='custom';e.fusionNotes.addEventListener('change',()=>cleared++);e.fusionNotes.addEventListener('input',()=>inputCleared++);e.naturalCommand.value='keep my story';e.theme.value='keep this theme';
 const r=h.s.SongDnaProductionDefaults.reset('modern');
 assert.equal(r.ok,true);assert.equal(e.fusionNotes.value,'');assert.equal(cleared,1);assert.equal(inputCleared,1);assert.equal(e.naturalCommand.value,'keep my story');assert.equal(e.theme.value,'keep this theme');assert.equal(e.smartProductionMode.value,'easy');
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

function selectElement(value=''){
 const events={};
 return {value,options:[],disabled:false,checked:false,open:false,textContent:'',addEventListener(t,f){(events[t]??=[]).push(f)},dispatchEvent(e){(events[e.type]||[]).forEach(fn=>fn(e))},replaceChildren(...items){this.options=items;if(!items.some(x=>String(x.value)===String(this.value)))this.value=items[0]?.value??''}};
}
test('Music DNA domains recover legacy empty settings and restore each domain selection across mode switches',()=>{
 const source=fs.readFileSync(path.join(root,'app.js'),'utf8');
 const marker='/* Stage 105 — independent traditional/modern music domains and optional layers. */';
 const start=source.indexOf(marker),end=source.indexOf('\n})();',start);
 assert.ok(start>=0&&end>start,'Stage105 music-domain initializer exists');
 const code=source.slice(start,end+5);
 const ids=['traditionalMusicEnabled','modernMusicEnabled','dna','fusionSecondary','threeLayerHelper','techniqueDNA','fusion','aiGenerate','aiStatus','sharedProductionSettings','musicDnaMode','musicDnaModeHelp'];
 const els=Object.fromEntries(ids.map(id=>[id,selectElement()]));
 els.dna.value='';
 els.fusion.value='0';
 els.musicDnaMode.value='manual';
 els.sharedProductionSettings.open=false;
 const profiles=[
  {id:'MDNA-001',music_domain:'modern'},
  {id:'MDNA-023',music_domain:'traditional'},
  {id:'MDNA-002',music_domain:'modern'}
 ];
 const labels=[['Modern Trap (MDNA-001)'],['Turkish Folk (MDNA-023)'],['Modern Pop (MDNA-002)']];
 const store=new Map([['songdna_domain_traditional','false'],['songdna_domain_modern','false']]);
 const document={documentElement:{lang:'tr'},body:{dataset:{productionMode:'modern'}},getElementById:id=>els[id]||null,querySelectorAll:()=>[]};
 const sandbox={
  document,localStorage:{getItem:k=>store.get(k)||null,setItem:(k,v)=>store.set(k,String(v)),removeItem:k=>store.delete(k)},
  Event:function(type){this.type=type},Option:function(text,value){this.text=text;this.value=String(value);this.textContent=text},
  GLOBAL_MUSIC_DNA:{music_dna_profiles:profiles},dna:labels,TECHNIQUE_MODULES:[],
  songDnaDomainForIndex:i=>profiles[i]?.music_domain||'modern',refreshProductionPreview(){},
  context:()=>({}),makeLyricsPrompt:c=>'lyrics',buildGeminiStylePrompt:()=> 'styles',
  readMusicDnaRotation:()=>0,MUSIC_DNA_ROTATION_KEY:'rotation',musicDnaModeRevision:0,
  setProductionMode(mode){document.body.dataset.productionMode=mode;}
 };
 try{new vm.Script(code,{filename:'stage105-domain-state.js'});vm.runInNewContext(code,sandbox);}catch(error){throw new Error('Stage105 extracted code failed: '+error.stack+'\\n'+code.slice(0,600));}
 assert.equal(els.modernMusicEnabled.checked,true,'legacy both-off state recovers into the current Modern workspace');
 assert.equal(els.traditionalMusicEnabled.checked,false);
 assert.ok(els.dna.options.length>1,'the main Music DNA list contains usable profiles, not only Yok');
 assert.equal(els.dna.value,'','initial empty primary selection remains intentional');
 els.dna.value='0';els.dna.dispatchEvent(new sandbox.Event('change'));
 els.traditionalMusicEnabled.checked=true;els.traditionalMusicEnabled.dispatchEvent(new sandbox.Event('change'));
 assert.equal(els.dna.value,'1','switching to Traditional restores a Traditional primary profile');
 els.traditionalMusicEnabled.checked=false;els.traditionalMusicEnabled.dispatchEvent(new sandbox.Event('change'));
 assert.equal(els.dna.value,'0','switching back restores the Modern primary profile');
 vm.runInNewContext(fs.readFileSync(path.join(root,'stage350-music-dna-mode-bridge.js'),'utf8'),sandbox);
 sandbox.setProductionMode('traditional');
 assert.equal(els.traditionalMusicEnabled.checked,true,'Traditional workspace automatically enables its domain');
 assert.equal(els.dna.value,'1','Traditional workspace restores its own primary profile');
 els.modernMusicEnabled.checked=false;els.modernMusicEnabled.dispatchEvent(new sandbox.Event('change'));
 els.traditionalMusicEnabled.checked=false;els.traditionalMusicEnabled.dispatchEvent(new sandbox.Event('change'));
 assert.equal(els.traditionalMusicEnabled.checked,true,'the last enabled domain cannot be switched off');
});

test('Defaults remain available in the active workspace even when no primary Music DNA is selected',()=>{
 const h=harness();h.profile=null;h.e.dna.value='';h.s.document.body.dataset.productionMode='modern';
 assert.equal(h.s.SongDnaProductionDefaults.activeDomain(),'modern');
 const result=h.s.SongDnaProductionDefaults.reset('modern');
 assert.equal(result.ok,true);assert.equal(result.profileId,'base');assert.equal(result.primaryMusicDnaPreserved,true);
});
