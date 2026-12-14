import fs from 'node:fs';
const nativeFetch=globalThis.fetch;
globalThis.fetch=async(url,options={})=>{
 if(!String(url).includes('generativelanguage.googleapis.com'))return nativeFetch(url,options);
 const p=JSON.parse(options.body||'{}'),prompt=p.contents?.[0]?.parts?.[0]?.text||'',sys=p.systemInstruction?.parts?.[0]?.text||'',model=decodeURIComponent(String(url).split('/models/')[1].split(':')[0]);
 if(process.env.MOCK_GEMINI_LOG)fs.appendFileSync(process.env.MOCK_GEMINI_LOG,model+'\n');
 if(prompt.includes('TEST_NETWORK_FIRST')&&model==='gemini-3.5-flash-lite')throw new TypeError('mock network unavailable');
 if(prompt.includes('TEST_429_FIRST')&&model==='gemini-3.5-flash-lite')return{ok:false,status:429,json:async()=>({error:{message:'mock quota'}})};
 if(prompt.includes('TEST_400_STOP'))return{ok:false,status:400,json:async()=>({error:{message:'mock invalid request'}})};
 if(prompt.includes('TEST_EMPTY_RESPONSE')&&model==='gemini-3.5-flash-lite')return{ok:true,status:200,json:async()=>({candidates:[],usageMetadata:{}})};
 let text='Mock lyrics generated for isolated backend test.';
 if(sys.includes('STYLE prompt'))text='Modern Anatolian pop, warm lead vocal, organic percussion, 110 BPM.';
 else if(sys.includes('Return valid JSON only')&&sys.includes('genre'))text=JSON.stringify({genre:'Pop',bpm:110});
 else if(sys.includes('Audit existing lyrics'))text=JSON.stringify({score:8,notes:['Natural phrasing'],rewrite:false});

 else if(sys.includes('story plan')&&prompt.includes('TEST_STORY_PLAN_INVALID'))text=JSON.stringify({themeType:'other',theme:'A new beginning',topic:'A musician starts over',setting:'A rehearsal room',timeAtmosphere:'Early morning',characters:'A musician',roles:'The narrator is the musician',mainEvent:'The musician returns to music',conflict:'Self-doubt',emotionalArc:'Uncertainty to hope',narrativeForm:'First person',turningPoint:'The first note',ending:'A new song begins',storySummary:'A musician finds courage to begin again.',similarityScore:12,repeatedSkeleton:'',diversityVerdict:'accept'});
  else if(sys.includes('story plan'))text=JSON.stringify({themeType:'non-love',theme:'A new beginning',topic:'A musician starts over',setting:'A rehearsal room',timeAtmosphere:'Early morning',characters:'A musician',roles:'The narrator is the musician',mainEvent:'The musician returns to music',conflict:'Self-doubt',emotionalArc:'Uncertainty to hope',narrativeForm:'First person',turningPoint:'The first note',ending:'A new song begins',storySummary:'A musician finds courage to begin again.',similarityScore:12,repeatedSkeleton:'',diversityVerdict:'accept'});
 return{ok:true,status:200,json:async()=>({candidates:[{content:{parts:[{text}]}}],usageMetadata:{promptTokenCount:12,candidatesTokenCount:20,totalTokenCount:32}})};
};