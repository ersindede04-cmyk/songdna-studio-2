/* MelodiDNA Stage295 — Smart Production overlays and category-isolated defaults. */
(function(root){
 'use strict';
 const doc=root.document;
 if(!doc)return;
 const $=id=>doc.getElementById(id);
 const ui=(tr,en)=>String(doc.documentElement?.lang||'tr').toLowerCase().startsWith('tr')?tr:en;
 const DOMAIN_STATE_PREFIX='songdna_stage295_production_domain_state_';
 const DOMAIN_FIELDS=[
  'productionTechniqueMode','techniqueDNA','productionArrangementMode','productionVariantQuick','sectionArrangementMode',
  'fusion','fusionSecondary','threeLayerHelper','fusionIntensity','fusionRole','fusionNotes',
  'energy','mainVoice','back','adlib','effects','vocalDelivery','adlibPlacement','vocalTexture',
  'regionalVocalMode','adlibScene','adlibArrangementMode','adlibAdaptationMode','adlibSource',
  'adlibCustom','personalAdlibs','emotionType','emotionIntensity','atmosphereType','modernArrangement',
  'bpm','creativeMood','creativeAtmosphere','pureTraditionalProduction',
  'adlibPhraseBank','adlibJargonBank','adlibCultureSources'
 ];
 const profile=()=>typeof root.selectedGlobalProfile==='function'?root.selectedGlobalProfile():null;
 function activeDomain(){
  const p=profile();
  const declared=String(p?.music_domain||'').toLowerCase();
  if(declared==='traditional'||declared.startsWith('trad'))return 'traditional';
  if(declared==='modern'||declared.startsWith('modern'))return 'modern';
  const dna=$('dna');
  if(dna&&typeof root.songDnaDomainForIndex==='function')return root.songDnaDomainForIndex(Number(dna.value));
  return 'unknown';
 }
 function setSelect(id,value){
  const el=$(id);if(!el||!el.options)return false;
  const option=Array.from(el.options).find(o=>String(o.value)===String(value));
  if(!option)return false;
  el.value=String(value);return true;
 }
 function clearValue(id){const el=$(id);if(!el)return false;el.value='';return true;}
 function clearMulti(id){const el=$(id);if(!el||!el.options)return false;Array.from(el.options).forEach(o=>{o.selected=false;});return true;}
 function fire(id){const el=$(id);if(el&&typeof el.dispatchEvent==='function')el.dispatchEvent(new root.Event('change',{bubbles:true}));}
 function captureSettings(){
  const state={};
  for(const id of DOMAIN_FIELDS){
   const el=$(id);if(!el)continue;
   if(el.type==='checkbox'){state[id]={type:'checkbox',value:!!el.checked};continue;}
   if(el.multiple&&el.options){state[id]={type:'multi',value:Array.from(el.options).filter(o=>o.selected).map(o=>String(o.value))};continue;}
   state[id]={type:'value',value:String(el.value??'')};
  }
  return state;
 }
 function saveDomainState(domain){
  if(domain!=='traditional'&&domain!=='modern')return false;
  try{root.localStorage.setItem(DOMAIN_STATE_PREFIX+domain,JSON.stringify(captureSettings()));return true;}catch(_){return false;}
 }
 function readDomainState(domain){
  try{const raw=root.localStorage.getItem(DOMAIN_STATE_PREFIX+domain);return raw?JSON.parse(raw):null;}catch(_){return null;}
 }
 function applyDomainState(state){
  if(!state||typeof state!=='object')return false;
  for(const [id,item] of Object.entries(state)){
   const el=$(id);if(!el||!item)continue;
   if(item.type==='checkbox'){el.checked=!!item.value;continue;}
   if(item.type==='multi'&&el.options){const values=new Set(item.value||[]);Array.from(el.options).forEach(o=>{o.selected=values.has(String(o.value));});continue;}
   if(item.type==='value'){
    if(el.options&&!Array.from(el.options).some(o=>String(o.value)===String(item.value)))continue;
    el.value=String(item.value??'');
   }
  }
  Object.keys(state).forEach(fire);
  return true;
 }
 function applyDefaultsToControls(){
  const advanced=$('sharedProductionSettings');const wasOpen=!!advanced?.open;
  const selectDefaults={
   productionTechniqueMode:'auto',techniqueDNA:'none',productionArrangementMode:'auto',productionVariantQuick:'balanced',
   productionVariantQuick:'balanced',sectionArrangementMode:'adaptive',fusion:'0',fusionSecondary:'',
   threeLayerHelper:'',fusionIntensity:'balanced',fusionRole:'balanced',energy:'2',mainVoice:'0',back:'0',
   adlib:'0',effects:'0',vocalDelivery:'Auto / türüne göre',adlibPlacement:'Kıta sonları ve boşluklar',
   vocalTexture:'Doğal / dengeli',regionalVocalMode:'Otomatik / seçme',adlibScene:'auto',
   adlibArrangementMode:'Akıllı / bölüm odaklı',adlibAdaptationMode:'original',adlibSource:'automatic',
   emotionType:'auto',emotionIntensity:'2',atmosphereType:'auto',modernArrangement:'standard'
  };
  Object.entries(selectDefaults).forEach(([key,value])=>setSelect(key,value));
  ['fusionNotes','adlibCustom','personalAdlibs','bpm','creativeMood','creativeAtmosphere','dynamicProductionApproach'].forEach(clearValue);
  ['adlibPhraseBank','adlibJargonBank','adlibCultureSources'].forEach(clearMulti);
  const pure=$('pureTraditionalProduction');if(pure)pure.checked=false;
  const smart=$('smartProductionMode');if(smart)smart.value='easy';
  [...Object.keys(selectDefaults),'pureTraditionalProduction','adlibPhraseBank','adlibJargonBank','adlibCultureSources'].forEach(fire);
  if(smart)fire('smartProductionMode');
  if(doc.body?.dataset)doc.body.dataset.smartProductionMode='easy';
  const help=$('smartProductionModeHelp');if(help)help.textContent=ui('Kolay Üretim varsayılandır: otomatik akıllı profil korunuyor; seçtiğin manuel ayarlar yalnızca kendi alanlarına eklenir.','Smart Production is active: the automatic profile remains in place and manual choices affect only their selected dimensions.');
  if(advanced&&wasOpen)advanced.open=true;
 }
 function setStatus(message){const el=$('productionDefaultsStatus');if(el)el.textContent=message;}
 function refreshButtons(){
  const current=activeDomain();
  const traditional=$('restoreTraditionalProductionDefaults');
  const modern=$('restoreModernProductionDefaults');
  if(traditional)traditional.disabled=current!=='traditional';
  if(modern)modern.disabled=current!=='modern';
  if(current==='traditional')setStatus(ui('Geleneksel ayarları kendi kategorisinde saklanır. Varsayılanları seçili geleneksel Music DNA profiline göre yükleyebilirsin.','Traditional settings are stored separately. Restore defaults for the selected traditional Music DNA profile.'));
  else if(current==='modern')setStatus(ui('Modern ayarları kendi kategorisinde saklanır. Varsayılanları seçili modern Music DNA profiline göre yükleyebilirsin.','Modern settings are stored separately. Restore defaults for the selected modern Music DNA profile.'));
  else setStatus(ui('Önce varsayılanlarını geri yüklemek istediğin kategoriye ait bir ana Music DNA seç.','Select a primary Music DNA from the category you want to restore first.'));
 }
 let lastDomain=activeDomain();
 function onMusicDnaChange(){
  const next=activeDomain();
  if((next!=='traditional'&&next!=='modern')||next===lastDomain){refreshButtons();return {changed:false,domain:next};}
  const previous=lastDomain;
  saveDomainState(previous);
  const saved=readDomainState(next);
  if(saved)applyDomainState(saved);else applyDefaultsToControls();
  lastDomain=next;
  refreshButtons();
  return {changed:true,from:previous,to:next,restored:saved?'saved-category-settings':'category-defaults'};
 }
 function reset(domain){
  if(domain!=='traditional'&&domain!=='modern')return {ok:false,reason:'INVALID_DOMAIN'};
  const p=profile();
  if(!p)return {ok:false,reason:'NO_PRIMARY_PROFILE'};
  const current=activeDomain();
  if(current!==domain)return {ok:false,reason:'CATEGORY_MISMATCH',activeDomain:current,requestedDomain:domain};
  const id=p.id||'base';
  try{
   root.localStorage.removeItem('songdna_preset_overrides_'+id);
   root.localStorage.setItem('songdna_production_variant_'+id,'balanced');
   if(domain==='traditional')root.localStorage.removeItem('songdna_pure_traditional_production_v1');
   root.localStorage.removeItem(DOMAIN_STATE_PREFIX+domain);
  }catch(_){return {ok:false,reason:'STORAGE_UNAVAILABLE'};}
  const advanced=$('sharedProductionSettings');
  const wasOpen=!!advanced?.open;
  applyDefaultsToControls();
  if(advanced&&wasOpen)advanced.open=true;
  lastDomain=domain;
  saveDomainState(domain);
  if(typeof root.refreshProductionPreview==='function')root.refreshProductionPreview();
  const label=domain==='traditional'?ui('Geleneksel','Traditional'):ui('Modern','Modern');
  setStatus(ui(label+' Music DNA varsayılanları yüklendi. Diğer kategorinin kayıtlı ayarları ve şarkı fikrin korundu.',''+label+' Music DNA defaults restored. The other category settings and your song brief were preserved.'));
  refreshButtons();
  return {ok:true,domain,profileId:id,smartProduction:'easy',primaryMusicDnaPreserved:true,storyPreserved:true,otherDomainUntouched:true};
 }
 $('restoreTraditionalProductionDefaults')?.addEventListener('click',()=>{const r=reset('traditional');if(!r.ok)setStatus(ui('Geleneksel varsayılanları için önce Geleneksel Music DNA seçmelisin.','Select a Traditional Music DNA before restoring its defaults.'));});
 $('restoreModernProductionDefaults')?.addEventListener('click',()=>{const r=reset('modern');if(!r.ok)setStatus(ui('Modern varsayılanları için önce Modern Music DNA seçmelisin.','Select a Modern Music DNA before restoring its defaults.'));});
 $('dna')?.addEventListener('change',refreshButtons);
 $('traditionalMusicEnabled')?.addEventListener('change',refreshButtons);
 $('modernMusicEnabled')?.addEventListener('change',refreshButtons);
 if(typeof doc.addEventListener==='function')doc.addEventListener('DOMContentLoaded',()=>{lastDomain=activeDomain();const saved=readDomainState(lastDomain);if(saved)applyDomainState(saved);refreshButtons();});
 DOMAIN_FIELDS.forEach(id=>{const el=$(id);el?.addEventListener('change',()=>saveDomainState(activeDomain()));el?.addEventListener('input',()=>saveDomainState(activeDomain()));});
 refreshButtons();
 root.SongDnaProductionManualState={version:'1.0',snapshot(){
  const value=id=>$(id)?.value??'';
  const text=id=>String($(id)?.value??'').trim();
  const selected=id=>Array.from($(id)?.selectedOptions||[]).length>0;
  const checked=id=>!!$(id)?.checked;
  return {
   fusion:value('fusion')!==''&&value('fusion')!=='0',
   fusionProfile:!!((value('fusion')&&value('fusion')!=='0')||value('fusionSecondary')||value('threeLayerHelper')||text('fusionNotes')),
   technique:value('techniqueDNA')!==''&&value('techniqueDNA')!=='none',
   mainVoice:value('mainVoice')!==''&&value('mainVoice')!=='0',
   back:value('back')!==''&&value('back')!=='0',
   adlib:value('adlib')!==''&&value('adlib')!=='0',
   adlibSource:value('adlibSource')!==''&&value('adlibSource')!=='automatic',
   adlibCustom:!!text('adlibCustom'),personalAdlibs:!!text('personalAdlibs'),
   adlibPhraseIds:selected('adlibPhraseBank'),adlibJargonIds:selected('adlibJargonBank'),adlibCultureSources:selected('adlibCultureSources'),
   regionalVocalMode:value('regionalVocalMode')!==''&&value('regionalVocalMode')!=='Otomatik / seçme',
   pureTraditionalProduction:checked('pureTraditionalProduction'),
   vocalDelivery:value('vocalDelivery')!==''&&value('vocalDelivery')!=='Auto / türüne göre',
   vocalTexture:value('vocalTexture')!==''&&value('vocalTexture')!=='Doğal / dengeli',
   adlibPlacement:value('adlibPlacement')!==''&&value('adlibPlacement')!=='Kıta sonları ve boşluklar',
   adlibArrangementMode:value('adlibArrangementMode')!==''&&value('adlibArrangementMode')!=='Akıllı / bölüm odaklı',
   threeLayerProduction:!!(value('fusionSecondary')||value('threeLayerHelper')),
   energy:value('energy')!==''&&value('energy')!=='2',
   emotion:(value('emotionType')!==''&&value('emotionType')!=='auto')||(value('emotionIntensity')!==''&&value('emotionIntensity')!=='2')||!!text('creativeMood'),
   atmosphere:(value('atmosphereType')!==''&&value('atmosphereType')!=='auto')||!!text('creativeAtmosphere'),
   sectionArrangement:value('sectionArrangementMode')!==''&&value('sectionArrangementMode')!=='adaptive',
   productionVariant:value('productionVariantQuick')!==''&&value('productionVariantQuick')!=='balanced'
  };
 }};
 root.SongDnaProductionDefaults={version:'1.1',activeDomain,reset,onMusicDnaChange,captureSettings,applyDomainState,manualOverridesRemainWithinSmartProduction:true,categoryScopedReset:true,categorySettingsIndependent:true,preservesPrimaryMusicDna:true,preservesStory:true};
})(typeof window!=='undefined'?window:globalThis);
