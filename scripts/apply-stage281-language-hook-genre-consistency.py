#!/usr/bin/env python3
"""Stage281: native-language naturalness, song-specific hooks and primary-DNA consistency."""
from pathlib import Path
import re, sys

root=Path(sys.argv[1])
apps=[root/'app.js',root/'www/app.js',root/'android-wrapper/app/src/main/assets/app.js',root/'android-wrapper/app/src/main/assets/www/app.js',root/'android-wrapper/app/src/main/assets-runtime/www/app.js']
htmls=[root/'index.html',root/'www/index.html',root/'android-wrapper/app/src/main/assets/index.html',root/'android-wrapper/app/src/main/assets/www/index.html',root/'android-wrapper/app/src/main/assets-runtime/www/index.html']
helper=r'''function buildStage281LanguageHookGenreConsistencyGuidance(c,automaticStoryMode){
 const base=buildStage280GenreExperimentGuidance(c,automaticStoryMode,'B');
 const language=String(c.language||'the selected language'), lk=language.toLowerCase().trim();
 const tr=/^(turkish|türkçe|turkce|tr)$/.test(lk);
 const primary=String(c.primaryMusicDna||c.musicDNA||c.dna||c.style||'').trim(), key=primary.toLowerCase();
 let genre='';
 if(/organic afro|afro house|afro-house|african dance|vocal afro/.test(key))
  genre='GENRE FINGERPRINT — ORGANIC AFRO HOUSE: Keep vocal writing concise, breathable, earthy and cyclical. Let a meaningful phrase gain force through groove, repetition and optional call-and-response. Do not import dense rap bars or force a conventional pop chorus; repetition must carry or develop meaning.';
 else if(/modern trap|\bdrill\b|dark trap/.test(key))
  genre='GENRE FINGERPRINT — MODERN TRAP / DRILL: Retain Stage280 speech cadence shaped by stress, pauses, breath and rhythmic contrast. Keep the hook compact and narrator-specific. Do not manufacture aggression, criminal identity or punchlines to imitate a stereotype.';
 else if(/melodic trap|emotional trap|cloud rap/.test(key))
  genre='GENRE FINGERPRINT — MELODIC / EMOTIONAL TRAP / CLOUD RAP: Keep emotional specificity and a melody-led vocal contour. Verses may use conversational or lightly rhythmic phrasing; the refrain should open into a clear, singable emotional phrase when the arrangement supports it. Do not turn intimacy into generic heartbreak slogans or force a plot into a mood piece.';
 else if(/melodic rap|hip.?hop|r&b|boom bap|soul hip/.test(key))
  genre='GENRE FINGERPRINT — MELODIC RAP / HIP-HOP / R&B / BOOM BAP: Let the narrator sound individual and conversational. Vary line density and internal rhythm to fit the selected groove; use narrative detail only when it advances the human point. Contrast the sung/repeated hook with the verse without borrowing Drill aggression or forcing pop symmetry.';
 else if(/turkish pop|turkish slow|türkçe pop|slow pop/.test(key))
  genre='GENRE FINGERPRINT — TURKISH POP / SLOW: Prioritise a natural melodic sentence, a clear emotional turn and a refrain remembered and sung on first hearing. Keep verses expressive but not over-written. Do not add rap density, forced folk diction or ornamental inversions unless the primary DNA calls for them.';
 else if(/turkish classical|classical turkish|turkish art music|tsm|makam/.test(key))
  genre='GENRE FINGERPRINT — TURKISH CLASSICAL ART MUSIC: Respect selected makam character, repertoire language, usûl and vocal form only when specified. Use measured, dignified phrasing; do not drift into generic pop, folk-pop or arabesk. Never invent a makam, usûl or archaic expression.';
 else if(/arabesk|fantezi|fantasy/.test(key))
  genre='GENRE FINGERPRINT — ARABESK / FANTEZI: Preserve emotionally direct, expressive vocal language and a melodic refrain. Let feeling arise from a specific human conflict, not piles of pain, fate, tears and darkness clichés. Do not convert the style into generic pop or trap.';
 else if(/folk|zeybek|karadeniz|türkü|turku|anatolian|halay|thm|traditional turkish/.test(key))
  genre='GENRE FINGERPRINT — TRADITIONAL / ANATOLIAN FOLK: Respect selected regional identity, natural oral phrasing, dialect and refrain practice when specified. Do not invent dialect spellings or folkloric props. Keep traditional diction distinct from modern pop/trap; use call-and-response only when appropriate.';
 else if(/house|techno|trance|edm|electronic dance|dance music/.test(key))
  genre='GENRE FINGERPRINT — ELECTRONIC DANCE: Let groove, repetition, rhythmic syllable placement and concise vocal motifs carry the track. A full narrative is optional; a focused image or emotional phrase can be stronger. Repetition must create lift, tension or release, not filler.';
 else if(/rock|metal|punk|alternative/.test(key))
  genre='GENRE FINGERPRINT — ROCK / ALTERNATIVE: Keep the voice direct and distinctive, with a refrain that earns its force through the central tension. Allow rawness and rhythmic freedom without turning every line into a slogan. Do not impose pop symmetry, trap cadence or theatrical aggression unless selected DNA calls for it.';
 else
  genre='GENRE FINGERPRINT — SELECTED PRIMARY DNA: Derive phrase density, stress, repetition, section shape and vocal delivery from the selected primary DNA and actual groove. Do not borrow another genre’s default cadence, persona, chorus length or story formula. Preserve loop, chant, portrait or free-form structure when the brief calls for it.';
 const natural=tr
 ? 'NATIVE TURKISH CHECK: Write in fluent contemporary Turkish for this narrator and register. Check case suffixes, possessives, tense, subject/reference, verb-object pairings and idiomatic collocations. Read every line as something a real Turkish speaker could naturally say before singing. Reject rhyme-led inversions, malformed collocations and vague poetic constructions whose plain meaning is unclear. Ornate wording is not depth. Use regional speech only when requested; never caricature it.'
 : 'NATIVE-LANGUAGE CHECK: Write directly in fluent '+language+', not as a translation from Turkish or English. Check idiom, collocation, grammar, register, reference and natural spoken stress. A line must sound plausible from this speaker. Reject rhyme-led syntax and vague poetic constructions. Respect requested dialect without caricature.';
 const hook='SONG-SPECIFIC CHORUS: Find one emotional or narrative truth already earned by this song. Express it in a distinctive anchor phrase that is immediately understandable, natural to pronounce and easy to remember. Test the chorus alone: if it could transfer unchanged to many unrelated songs, make it more specific to this narrator, relationship, choice or consequence. Avoid generic motivational morals, stock contrasts, abstract declarations and competing hooks. Repetition may deepen, answer or change meaning; it must not fill bars. Do not force the title or a fixed chorus length.';
 const coherence='MEANING AND STYLE COHERENCE: Make the thought clear in plain language before shaping it for melody, rhythm, stress and breath. Keep one coherent image-world; each metaphor must clarify the same human situation. Preserve the selected primary Music DNA as the source of lyric delivery. Secondary tags may add layers but never switch the primary genre. Genre shapes how words move, not which unrelated story, occupation, setting or emotion must be written.';
 const guard='STAGE281 SCOPE: This concise layer applies inside the existing lyrics prompt only. Preserve brief, language, BPM, production DNA, vocal roles, validation and output format. Do not add a planner, API request, score gate, blocking rule, automatic full-song rewrite or third output. Return existing Styles + Lyrics only.';
 return base+'\n\nSTAGE281 — NATURAL LANGUAGE, DISTINCTIVE HOOK AND GENRE CONSISTENCY\n'+natural+'\n'+hook+'\n'+coherence+'\n'+genre+'\n'+guard;
}'''
for p in apps:
 if not p.is_file(): raise SystemExit('Missing app mirror: '+str(p))
 s=p.read_text(encoding='utf-8')
 if 'function buildStage281LanguageHookGenreConsistencyGuidance(' in s: raise SystemExit('Stage281 already exists')
 marker='\nfunction buildStage276GenreAwareLyricFitProtocol(c,automaticStoryMode){'
 if s.count(marker)!=1: raise SystemExit('Bad insertion point: '+str(p))
 s=s.replace(marker,'\n'+helper+marker,1)
 a="buildStage280GenreExperimentGuidance(currentContext,true,'B')"
 b="buildStage280GenreExperimentGuidance(currentContext,false,'B')"
 if s.count(a)!=1 or s.count(b)!=1: raise SystemExit('Expected two Stage280 route calls')
 s=s.replace(a,'buildStage281LanguageHookGenreConsistencyGuidance(currentContext,true)',1)
 s=s.replace(b,'buildStage281LanguageHookGenreConsistencyGuidance(currentContext,false)',1)
 p.write_text(s,encoding='utf-8')
for p in htmls:
 s=p.read_text(encoding='utf-8')
 if '8.5.24' not in s or 'Stage280' not in s or 'Build 124' not in s: raise SystemExit('Bad HTML identity')
 p.write_text(s.replace('8.5.24','8.5.25').replace('Stage280','Stage281').replace('Build 124','Build 125'),encoding='utf-8')
g=root/'android-wrapper/app/build.gradle.kts'; s=g.read_text(encoding='utf-8')
s,a=re.subn(r'versionCode\s*=\s*124','versionCode = 125',s,count=1)
s,b=re.subn(r'versionName\s*=\s*"8\.5\.24"','versionName = "8.5.25"',s,count=1)
if a!=1 or b!=1: raise SystemExit('Android version update failed')
g.write_text(s,encoding='utf-8')
for rel in ['tests/test-stage278-human-story-quality-core.js','tests/test-stage279-hybrid-songwriting-core.js']:
 p=root/rel; s=p.read_text(encoding='utf-8')
 s=s.replace('both automatic and user-brief generation routes use Stage280','both automatic and user-brief generation routes use Stage281').replace('both generation routes use Stage280','both generation routes use Stage281')
 s=s.replace('buildStage280GenreExperimentGuidance\\(currentContext,','buildStage281LanguageHookGenreConsistencyGuidance\\(currentContext,')
 if rel.endswith('stage279-hybrid-songwriting-core.js'):
  s=s.replace('/versionCode = 124/','/versionCode = 125/').replace('/versionName = "8.5.24"/','/versionName = "8.5.25"/')
 p.write_text(s,encoding='utf-8')
p=root/'tests/test-stage280-genre-prompt-experiments.js'; s=p.read_text(encoding='utf-8')
s=s.replace('both production routes use Stage280 B and preserve one-call lyric flow','Stage281 wraps Stage280 B on both production routes')
s=s.replace('buildStage280GenreExperimentGuidance\\(currentContext,','buildStage281LanguageHookGenreConsistencyGuidance\\(currentContext,')
s=s.replace("buildStage280GenreExperimentGuidance\\(currentContext,true,'B'\\)","buildStage281LanguageHookGenreConsistencyGuidance\\(currentContext,true\\)")
s=s.replace("buildStage280GenreExperimentGuidance\\(currentContext,false,'B'\\)","buildStage281LanguageHookGenreConsistencyGuidance\\(currentContext,false\\)")
s=s.replace('Android identity is Stage280','Android identity is Stage281').replace('/versionCode = 124/','/versionCode = 125/').replace('/versionName = "8.5.24"/','/versionName = "8.5.25"/').replace('/8\\.5\\.24/','/8\\.5\\.25/').replace('/Stage280/','/Stage281/').replace('/Build 124/','/Build 125/')
p.write_text(s,encoding='utf-8')
print('Stage281 patch applied.')
