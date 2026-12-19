/* Stage350 prompt integration — default lyrics only. */
(function(root){
 'use strict';
 if(root.__MELODYDNA_STAGE350_LYRICS__)return;
 if(!root.MelodyDnaGenreLyricStandards||typeof root.makeLyricsPrompt!=='function')return;
 const previous=root.makeLyricsPrompt;
 root.makeLyricsPrompt=function(context){const base=previous(context);return root.MelodyDnaGenreLyricStandards.apply(context,base);};
 root.__MELODYDNA_STAGE350_LYRICS__=true;
})(typeof window!=='undefined'?window:globalThis);
