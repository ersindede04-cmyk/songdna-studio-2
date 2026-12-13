'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'stage288-complete-prompt-synthesis.js'), 'utf8');
const runtime = vm.createContext({});
vm.runInContext(source, runtime);

test('all catalogue Music DNA examples produce the compact core without a legacy stack', () => {
  const profiles = [
    'Organic Afro', 'Syncopated Afro', 'Evolving Afro', 'African Dance', 'Vocal Afro',
    'Melodic Trap', 'Modern Trap', 'Dark Trap', 'Emotional Trap', 'Melodic Rap',
    'Organic Rap', 'Dark Rap', 'Turkish Pop', 'Turkish Emotional Pop', 'Turkish Arabesk Rap',
    'Bollywood Cinematic', 'Desi Rhythm', 'Indian Emotional', 'Amapiano – Log Drum Groove',
    'Jamaican Dancehall / Reggae Groove', 'UK Drill – Sliding 808', 'Flamenco – Compás & Guitar',
    'Balkan Brass & Dance', 'Hindustani Vocal – Alaap & Taan', 'Carnatic – Tala & Mridangam',
    'Turkish Makam – Vocal Ornamentation', 'Aegean Zeybek – Regional Folk Character',
    'Arabic Percussion – Maqsum / Baladi', 'Turkish Rap', 'Turkish Drill', 'Turkish R&B',
    'Turkish Afro House', 'Turkish Electronic Pop', 'Turkish Alternative / Indie', 'Modern Arabesk',
    'Anatolian Rock', 'Turkish Dance Pop', 'Indonesian Gamelan', 'Moroccan Gnawa',
    'Korean Pansori', 'Mongolian Urtiin Duu', 'Georgian Polyphonic Singing',
    'Bahian Samba de Roda', 'Réunion Maloya', 'Mongolian Morin Khuur',
    'Albanian Folk Iso-Polyphony', 'Azerbaijani Mugham', 'Cuban Son', 'Baul Songs',
    'Sardinian Canto a Tenore', 'Ahellil of Gourara', 'Detroit Techno', 'UK Garage',
    'Ghanaian Highlife', 'Congolese Soukous', 'Senegalese Mbalax', 'South African Amapiano',
    'Algerian Raï', 'Puerto Rican Bomba', 'Puerto Rican Plena', 'Veracruz Son Jarocho',
    'UK Jungle', 'UK Drum & Bass', 'Turkish Folk Music', 'Turkish Classical Art Music',
    'Contemporary Pop', 'Global Pop', 'US Pop', 'UK Pop', 'K-Pop', 'J-Pop', 'Latin Pop',
    'Traditional Turkish Arabesk', 'Traditional Turkish Fantazi Music',
    'Western Classical Orchestral', 'Western Classical Chamber Music'
  ];
  for (const dna of profiles) {
    const prompt = runtime.buildStage288CompletePromptSynthesis({ primaryMusicDna: dna }, false);
    assert.match(prompt, /MELODYDNA — COMPACT SONGWRITING CORE/, dna);
    assert.doesNotMatch(prompt, /STAGE278|STAGE279|STAGE281|STAGE282|STAGE283|STAGE285|STAGE290/);
    assert.ok((prompt.match(/PRIMARY MUSIC DNA —/g) || []).length <= 1, dna);
  }
});

test('the active prompt uses the primary DNA and ignores conflicting secondary tags', () => {
  const prompt = runtime.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Turkish Pop',
    style: 'Modern Trap / Drill',
    secondaryStyles: ['Boom Bap']
  }, false);
  assert.match(prompt, /accessible melodic phrasing/);
  assert.doesNotMatch(prompt, /direct, conversational phrasing/);
});

test('unknown and fused profiles do not receive an invented genre lens', () => {
  for (const c of [
    { primaryMusicDna: 'Unlisted Experimental Style' },
    { primaryMusicDna: 'Turkish Pop', fusion: 'Turkish Pop + Drill' }
  ]) {
    const prompt = runtime.buildStage288CompletePromptSynthesis(c, true);
    assert.match(prompt, /COMPACT SONGWRITING CORE/);
    assert.doesNotMatch(prompt, /PRIMARY MUSIC DNA —/);
  }
});

test('both existing lyric paths still call the existing prompt hook and keep one API request', () => {
  const app = fs.readFileSync(path.join(root, 'app.js'), 'utf8');
  assert.equal((app.match(/buildStage285BestGenreGuidance\(currentContext,/g) || []).length, 2);
  assert.match(app, /postGemini\('\/api\/lyrics',prompt\)/);
  assert.doesNotMatch(source, /postGemini|fetch\s*\(|\/api\//);
});
