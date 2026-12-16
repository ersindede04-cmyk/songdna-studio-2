(function(root){
  'use strict';
  const cap=(value,limit=500)=>String(value==null?'':value).trim().slice(0,limit);
  const label=(value)=>cap(value&&typeof value==='object'?(value.label||value.name||value.title||''):value,100);
  const profile=(value,limit=450)=>cap(value&&typeof value==='object'?(value.promptText||value.guidance||''):value,limit);
  const selectedLayers=(c)=>{
    const source=c.threeLayerProduction&&Array.isArray(c.threeLayerProduction.layers)?c.threeLayerProduction.layers:[];
    return source.filter(x=>x&&x.selected===true).slice(0,3).map(x=>({
      role:cap(x.role,60),name:cap(x.name||x.label||x.title,90),family:cap(x.family,70),
      direction:cap(x.promptText||x.guidance||x.description,260),
      elements:Array.isArray(x.elements)?x.elements.slice(0,5).map(v=>cap(v,70)):[],
      musicalTraits:Array.isArray(x.musicalTraits)?x.musicalTraits.slice(0,5).map(v=>cap(v,70)):[],
      arrangement:cap(x.arrangementGuidance,180)
    }));
  };
  function buildStage322StyleSnapshot(c,baseStyle,exclude){
    c=c&&typeof c==='object'?c:{};
    const preset=c.productionProfile&&c.productionProfile.preset||{};
    const layers=selectedLayers(c);
    const fusionSelected=!!(c.fusion&&String(c.fusion).toLowerCase()!=='none'&&String(c.fusion).toLowerCase()!=='no fusion');
    const identityTraits=Array.isArray(preset.identityTraits)&&preset.identityTraits.length?preset.identityTraits:(c.globalProfile&&Array.isArray(c.globalProfile.musical_traits)?c.globalProfile.musical_traits:[]);
    const productionElements=!layers.length&&c.productionElementProfile&&Array.isArray(c.productionElementProfile.items)?c.productionElementProfile.items.slice(0,6).map(x=>({name:cap(x.name||x.label,80),role:cap(x.role||x.layerRole,60),direction:cap(x.promptText||x.guidance||x.description,180)})):[];
    return {
      primaryMusicDNA:{name:cap(c.dna||c.primaryMusicDna,100),style:cap(c.style,100),profileId:cap(preset.profileId,100),family:cap(preset.family,80),identityTraits:identityTraits.slice(0,8).map(x=>cap(x,80))},
      resolvedStylesDraft:cap(baseStyle,1000),
      fixedSelections:{songLanguage:cap(c.language,60),bpm:cap(c.bpm,12),energy:cap(c.energy,50),leadVoice:cap(c.mainVoice,80),backingVoice:cap(c.back,80),adlib:cap(c.adlib,80),adlibPlacement:cap(c.adlibPlacement,100),vocalEffects:cap(c.effects,100),fusion:fusionSelected?cap(c.fusion,120):'',region:cap(c.regionLabel||c.region,100),intro:cap(c.introTitle||c.introLyrics||c.intro,100),exclusions:cap(exclude||c.exclude,400),userNotes:cap(c.notes,350)},
      complementaryGuidance:{
        instrumentRoles:cap(c.globalProfile&&c.globalProfile.instrument_guidance,400),
        arrangementRules:cap(c.globalProfile&&c.globalProfile.arrangement_guidance,400),
        emotion:label(c.emotionProfile),atmosphere:label(c.atmosphereProfile),
        productionBalance:c.integratedProductionProfile&&c.integratedProductionProfile.dimensions||null,
        sectionPlan:profile(c.sectionArrangementProfile,450),
        vocalIdentity:profile(c.vocalIdentityProfile,350),
        productionModel:profile(c.productionModelPrompt,350),
        fusionDetails:fusionSelected?profile(c.fusionProfile,450):'',
        selectedLayers:layers,selectedProductionElements:productionElements,
        sectionLayerPlacement:layers.length?cap(c.sectionLayerPlacement&&c.sectionLayerPlacement.stylesGuidance,300):''
      }
    };
  }
  function buildStage322StylePrompt(c,baseStyle,exclude){
    const core=buildStage322StyleSnapshot(c,baseStyle,exclude);
    return 'MELODYDNA — STYLES TASK\n\nCreate one coherent Suno-ready STYLE description in English from the resolved Music DNA data below. The selected primary Music DNA is the fixed center; preserve every explicit selection and exclusion. Treat secondary fusion and selected layers only in their assigned roles. Make groove, rhythm, bass, drums, melody, arrangement, vocals, ad-libs, effects and mix work as one compatible production. Use the resolved draft as the starting point and add only complementary guidance that is not already represented in it. Do not repeat synonyms or stack competing directions. This is a sound and production task only: do not write lyrics, story, poetry, section tags, analysis or scores. Do not invent unselected instruments or cultural traits. Return only the finished STYLE text.\n\nMUSIC DNA CORE (one authoritative selection snapshot):\n'+JSON.stringify(core);
  }
  root.buildGeminiStylePrompt=buildStage322StylePrompt;
  root.MelodyDNAStage322StylePrompt={build:buildStage322StylePrompt,snapshot:buildStage322StyleSnapshot,selectedLayers};
})(globalThis);
