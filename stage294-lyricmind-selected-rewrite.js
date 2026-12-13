/* Stage294 — LYRICMIND user-selected rewrite with explicit preview/accept/reject. */
(function(){
 'use strict';
 const $=id=>document.getElementById(id);
 const tr=(a,b)=>document.documentElement.lang==='tr'?a:b;
 let pending=null,requestId=0;
 function selectionFrom(field){
  const start=Number(field.selectionStart),end=Number(field.selectionEnd);
  if(!Number.isInteger(start)||!Number.isInteger(end)||end<=start)throw new Error(tr('Önce şarkı sözlerinden bir kelime, satır veya kıta seç.','First select a word, line or stanza in the lyrics.'));
  return {start,end,text:field.value.slice(start,end)};
 }
 function parse(raw,selection){
  const engine=globalThis.SongDnaLyricsCoherenceEngine;
  if(!engine||typeof engine.parseSmartRewriteResponse!=='function')throw new Error('LYRICMIND selected rewrite parser unavailable.');
  return engine.parseSmartRewriteResponse(raw,selection);
 }
 function render(host,state){
  host.querySelector('.stage294-rewrite-preview')?.remove();
  if(!state)return;
  const box=document.createElement('section');box.className='stage294-rewrite-preview';
  const heading=document.createElement('strong');heading.textContent=tr('Gemini önerisi · Seçili bölüm','Gemini proposal · Selected passage');box.append(heading);
  const before=document.createElement('p');before.className='stage294-rewrite-label';before.textContent=tr('Mevcut bölüm','Original selection');box.append(before);
  const oldText=document.createElement('pre');oldText.textContent=state.selection.text;box.append(oldText);
  const after=document.createElement('p');after.className='stage294-rewrite-label';after.textContent=tr('Önerilen bölüm','Proposed replacement');box.append(after);
  const newText=document.createElement('pre');newText.textContent=state.result.rewrittenSelection;box.append(newText);
  if(state.result.reason){const reason=document.createElement('p');reason.textContent=state.result.reason;box.append(reason);}
  const actions=document.createElement('div');actions.className='stage294-rewrite-actions';
  const accept=document.createElement('button');accept.type='button';accept.className='btn primary';accept.textContent=tr('Öneriyi kabul et','Accept proposal');
  accept.addEventListener('click',()=>{
   const field=$('lyricsResult');
   if(!field||field.value!==state.snapshot||field.value.slice(state.selection.start,state.selection.end)!==state.selection.text){pending=null;render(host,null);status(host,tr('Şarkı sözleri bu sırada değişti. Güvenlik için öneri uygulanmadı; yeniden seçim yap.','The lyrics changed while the proposal was pending. Nothing was applied; select again.'));return;}
   field.value=field.value.slice(0,state.selection.start)+state.result.rewrittenSelection+field.value.slice(state.selection.end);
   pending=null;window.__lyricMindApplying=true;field.dispatchEvent(new Event('input',{bubbles:true}));window.__lyricMindApplying=false;
   if(window.last&&typeof window.last==='object')window.last.lyrics=field.value;
   field.focus();field.setSelectionRange(state.selection.start,state.selection.start+state.result.rewrittenSelection.length);
   render(host,null);status(host,tr('Yalnızca seçtiğin bölüm değiştirildi. Diğer sözler aynen korundu.','Only the selected passage was changed. All other lyrics remain untouched.'));
  });
  const reject=document.createElement('button');reject.type='button';reject.className='btn secondary';reject.textContent=tr('Reddet','Reject');
  reject.addEventListener('click',()=>{pending=null;render(host,null);status(host,tr('Öneri reddedildi. Şarkı sözleri değiştirilmedi.','Proposal rejected. The lyrics were not changed.'));});
  actions.append(accept,reject);box.append(actions);host.append(box);
 }
 function status(host,message){let node=host.querySelector('.stage294-rewrite-status');if(!node){node=document.createElement('p');node.className='stage294-rewrite-status';host.prepend(node);}node.textContent=message;}
 function mount(){
  const host=$('lyricsCoherenceAudit'),field=$('lyricsResult');
  if(!host||!field||host.querySelector('#stage294SelectedRewrite'))return;
  const panel=document.createElement('section');panel.id='stage294SelectedRewrite';panel.className='stage294-rewrite-panel';
  const title=document.createElement('strong');title.textContent=tr('Seçili Bölümü Gemini ile Yeniden Yaz','Rewrite Selected Passage with Gemini');panel.append(title);
  const help=document.createElement('p');help.textContent=tr('Şarkı sözleri alanında bir kelime, satır veya kıta seç. Gemini yalnızca bu seçimi öneri olarak yeniden yazar. Sözler sen kabul etmeden değişmez.','Select a word, line or stanza in the lyrics field. Gemini proposes a rewrite of that selection only. Nothing changes until you accept it.');panel.append(help);
  const button=document.createElement('button');button.type='button';button.className='btn secondary';button.textContent=tr('Seçili bölümü Gemini ile yaz','Ask Gemini to rewrite selection');
  button.addEventListener('click',async()=>{
   if(button.disabled)return;
   try{
    const selection=selectionFrom(field),snapshot=field.value;
    const engine=globalThis.SongDnaLyricsCoherenceEngine;
    if(!engine?.buildSmartRewritePrompt)throw new Error('LYRICMIND selected rewrite prompt unavailable.');
    const context=typeof window.currentLyricsAuditContext==='function'?window.currentLyricsAuditContext():{};
    const prompt=engine.buildSmartRewritePrompt(context,snapshot,selection);
    const id=++requestId;button.disabled=true;button.textContent=tr('Gemini öneri hazırlıyor…','Gemini is preparing a proposal…');
    status(panel,tr('Seçili bölüm değerlendiriliyor. Mevcut sözler korunuyor…','Reviewing the selected passage. Existing lyrics remain unchanged…'));
    const response=await window.postGemini('/api/lyrics-audit',prompt);
    if(id!==requestId)return;
    if(field.value!==snapshot){status(panel,tr('İstek sürerken sözler değişti. Eski yanıttan öneri oluşturulmadı.','The lyrics changed during the request. The stale response was discarded.'));return;}
    const raw=response?.text??response?.result??response?.output??response?.response??'';
    const result=parse(raw,selection);
    if(!result.changed){status(panel,tr('LYRICMIND seçili bölümde değişiklik gerektiren bir sorun bulmadı. Sözler aynen korundu.','LYRICMIND found no change necessary in this selection. The lyrics remain unchanged.'));return;}
    pending={snapshot,selection,result};render(panel,pending);status(panel,tr('Öneriyi incele. Kabul etmediğin sürece sözler değişmez.','Review the proposal. The lyrics will not change unless you accept it.'));
   }catch(error){status(panel,String(error?.message||error));}
   finally{button.disabled=false;button.textContent=tr('Seçili bölümü Gemini ile yaz','Ask Gemini to rewrite selection');}
  });
  panel.append(button);host.insertBefore(panel,host.children[1]||null);
 }
 window.MelodyDnaSelectedRewrite={selectionFrom,parse};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount,{once:true});else mount();
})();