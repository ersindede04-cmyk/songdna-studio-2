/* MelodiDNA Stage254 — independent, evidence-bound story quality assessment contract. */
(function(root){
 'use strict';
 const clamp=value=>Math.max(0,Math.min(10,Number(value)));
 const clean=value=>String(value??'').trim();
 const isObject=value=>!!value&&typeof value==='object'&&!Array.isArray(value);
 function sourceText(value){
  if(value===null||value===undefined)return '';
  if(typeof value==='string'||typeof value==='number'||typeof value==='boolean')return String(value);
  if(Array.isArray(value))return value.map(sourceText).filter(Boolean).join('\n');
  if(isObject(value))return Object.entries(value).filter(([key])=>!['id','createdAt','updatedAt'].includes(key)).map(([key,item])=>key+': '+sourceText(item)).filter(Boolean).join('\n');
  return '';
 }
 function score(value){if(value===null||value===undefined||value==='')return null;const n=Number(value);return Number.isFinite(n)?Math.round(clamp(n)*10)/10:null;}
 function dimensions(input){
  if(!isObject(input))return {};
  const result={};
  for(const [key,value] of Object.entries(input)){const n=score(value);if(n!==null)result[key]=n;}
  return result;
 }
 function normalizeDomain(raw,source,domain){
  const item=isObject(raw)?raw:{};
  if(item.status!=='assessed')return {status:item.status==='insufficient_source'?'insufficient_source':'insufficient',score:null,dimensions:{},issues:[],reason:clean(item.reason)||'No assessable result was supplied.'};
  const rawScore=score(item.overall_score??item.score);
  if(rawScore===null)return {status:'insufficient',score:null,dimensions:dimensions(item.dimensions),issues:[],reason:'A finite overall score is required.'};
  const evidenceSource=clean(source);
  const seenIssues=new Set();
  const issues=(Array.isArray(item.issues)?item.issues:[]).slice(0,40).map(issue=>{
   if(!isObject(issue))return null;
   const quote=clean(issue.quote??issue.exact_quote);
   if(!quote||quote.length>500||!evidenceSource.includes(quote))return null;
   const fingerprint=clean(issue.code).toUpperCase()+'|'+quote;
   if(seenIssues.has(fingerprint))return null;
   seenIssues.add(fingerprint);
   const confidence=Number(issue.confidence);
   return {code:clean(issue.code).toUpperCase().slice(0,64)||'UNCLASSIFIED',severity:['critical','high','medium','low'].includes(issue.severity)?issue.severity:'low',confidence:Number.isFinite(confidence)?Math.max(0,Math.min(1,confidence)):0,source:domain,quote:quote.slice(0,500),finding:clean(issue.finding??issue.reason).slice(0,700),evidenceVerified:true};
  }).filter(Boolean);
  return {status:'assessed',score:rawScore,dimensions:dimensions(item.dimensions),issues,reason:''};
 }
 function fidelityDomain(raw,report,evidenceSource){
  const item=isObject(raw)?raw:{};
  if(item.status==='assessed')return normalizeDomain(item,evidenceSource,'fidelity');
  const source=isObject(report)?report:{};
  const rawScore=source.overallScore??source.score;
  if(source.verified!==true||!Number.isFinite(Number(rawScore)))return {status:'insufficient',score:null,dimensions:{},issues:[],reason:'Stage252 fidelity report is not verified or has no score.'};
  const n=Number(rawScore);
  const normalized=n>10?n/10:n;
  return {status:'assessed',score:score(normalized),dimensions:{},issues:[],reason:'Imported from verified Stage252 fidelity report.'};
 }
 function parseAssessment(raw,context={}){
  let data=raw;
  if(typeof raw==='string'){
   try{data=JSON.parse(raw);}catch(_){data=null;}
  }
  if(!isObject(data)){
   const invalid={status:'invalid_payload',score:null,dimensions:{},issues:[],reason:raw===null||raw===undefined?'Assessment payload is missing.':'Assessment payload is not a valid JSON object.'};
   return {schemaVersion:'1.0-stage254',advisoryOnly:true,aggregation:'independent-domains-no-cross-domain-average',storyPlan:invalid,lyrics:{...invalid},fidelity:{...invalid},assessedDomains:0};
  }
  const plan=context.storyPlan;
  const planAvailable=isObject(plan)&&Object.keys(plan).some(key=>clean(plan[key]));
  const lyrics=clean(context.lyrics);
  const storyPlan=planAvailable?normalizeDomain(data.story_plan,sourceText(plan),'story_plan'):{status:'insufficient_source',score:null,dimensions:{},issues:[],reason:'A structured approved Story Plan is required; a short brief is not a complete plan.'};
  const lyricResult=lyrics?normalizeDomain(data.lyrics,lyrics,'lyrics'):{status:'insufficient_source',score:null,dimensions:{},issues:[],reason:'Lyrics source is empty.'};
  const fidelity=fidelityDomain(data.fidelity,context.fidelityReport,lyrics);
  return {schemaVersion:'1.0-stage254',advisoryOnly:true,aggregation:'independent-domains-no-cross-domain-average',storyPlan,lyrics:lyricResult,fidelity,assessedDomains:[storyPlan,lyricResult,fidelity].filter(x=>x.status==='assessed').length};
 }
 function buildAssessmentPrompt(context={}){
  const plan=isObject(context.storyPlan)?context.storyPlan:null;
  const lyrics=clean(context.lyrics);
  const genre=clean(context.genre)||'unspecified';
  const fidelitySourceRule=plan
   ? 'Use the supplied approved Story Plan as the sole authoritative story source for fidelity.'
   : 'No approved Story Plan is supplied. Return story_plan and fidelity as insufficient_source; do not infer an authoritative story from the Lyrics.';
  return `You are the MelodiDNA Stage254 editorial quality assessor. Return JSON only.\n\nAssess three independent domains: story_plan, lyrics, and fidelity. Do not merge the three scores. Never calculate a cross-domain average. Each overall_score and dimension score must be from 0 to 10. If a domain lacks enough source material, set status to "insufficient_source" and overall_score to null.\n\nSTORY PLAN RULES:\n- A structured plan is not a complete prose story. Do not penalize it for missing dialogue or scene details it was never meant to contain.\n- Evaluate causal logic, character motivation, character arc only when supported, setting/timeline consistency, conflict, turning point and ending justification.\n- Do not invent missing source details.\n\nLYRICS RULES:\n- Evaluate semantic integrity, natural Turkish, grammar/syntax, forced rhyme, section function, chorus specificity, cliche/slogan density, repetition and genre fit.\n- Natural metaphor and intentional ambiguity are not errors merely because they are non-literal. Meaning outranks rhyme.\n- Genre: ${genre}.\n\nFIDELITY RULES:\n- ${fidelitySourceRule}\n- Compare lyrics only against the supplied authoritative story source. Evaluate event, characters/roles, conflict, turning point, ending and chronology.\n- Do not confuse a stylistic metaphor with a changed event.\n\nEVIDENCE RULES:\n- Every issue must include an exact evidence quote copied verbatim from its own source domain, a concise finding, code, severity (critical/high/medium/low), and confidence from 0 to 1.\n- Do not report an issue if no exact source quote can be supplied. Do not invent quotations.\n- Prefer these codes where applicable: SEMANTIC_NONSENSE, FORCED_RHYME, BROKEN_SYNTAX, CONTEXTLESS_LINE, SETTING_JUMP, TIMELINE_CONTRADICTION, MOTIVATION_GAP, CAUSAL_GAP, CHARACTER_FLATTENING, UNGROUNDED_TURN, UNJUSTIFIED_ENDING, CLICHE_METAPHOR, SLOGAN_CHORUS, SECTION_REDUNDANCY, GENRE_MISMATCH, FIDELITY_DRIFT.\n\nOUTPUT SHAPE:\n{"story_plan":{"status":"assessed|insufficient_source","overall_score":0,"dimensions":{},"issues":[]},"lyrics":{"status":"assessed|insufficient_source","overall_score":0,"dimensions":{},"issues":[]},"fidelity":{"status":"assessed|insufficient_source","overall_score":0,"dimensions":{},"issues":[]}}\n\nAPPROVED STORY PLAN:\n${plan?JSON.stringify(plan):'INSUFFICIENT SOURCE: no structured approved Story Plan supplied.'}\n\nLYRICS:\n${lyrics||'INSUFFICIENT SOURCE: no lyrics supplied.'}`;
 }
 root.SongDnaStoryQualityEngine={version:'1.1-stage254-verified-fidelity',parseAssessment,buildAssessmentPrompt};
 if(typeof module!=='undefined'&&module.exports)module.exports=root.SongDnaStoryQualityEngine;
})(typeof globalThis!=='undefined'?globalThis:this);
