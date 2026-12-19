/* Stage350 — selecting a workspace enables its matching Music DNA domain. */
(function(root){
 'use strict';
 const original=root.setProductionMode;
 if(typeof original!=='function'||root.__MELODYDNA_STAGE350_MODE_BRIDGE__)return;
 root.setProductionMode=function(mode){
  const result=original.apply(this,arguments);
  root.SongDnaMusicDomainState?.ensureDomainEnabled?.(mode==='traditional'?'traditional':'modern');
  return result;
 };
 root.__MELODYDNA_STAGE350_MODE_BRIDGE__=true;
})(typeof window!=='undefined'?window:globalThis);
