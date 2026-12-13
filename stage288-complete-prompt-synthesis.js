/* Stage288: preserve and compose the strongest existing Gemini songwriting prompts.
 * Loaded after Stage287. No production profile, API route, retry, or output contract changes.
 * The historical prompt functions are intentionally reused verbatim, not paraphrased.
 */
(function (root) {
  'use strict';

  const stage279 = root.buildStage279HybridLyricWritingGuidance;
  const stage278 = root.buildStage278LyricWritingGuidance;
  const stage283 = root.buildStage283HybridGenreGuidance;
  const stage285 = root.buildStage285BestGenreGuidance;

  function buildStage288CompletePromptSynthesis(context, automaticStoryMode) {
    const c = context || {};
    const sections = [];

    // Stage279 calls Stage278 internally. This preserves the complete Stage278 core
    // and its Organic Afro House-specific wording without rebuilding or shortening it.
    if (typeof stage279 === 'function') {
      sections.push(stage279(c, !!automaticStoryMode));
    } else if (typeof stage278 === 'function') {
      sections.push(stage278(c, !!automaticStoryMode));
    }

    // Stage283 carries the Stage281/282 language, hook, section-purpose and
    // selected-genre instructions, including its exact Stage277+278 Afro profile.
    if (typeof stage283 === 'function') {
      sections.push(stage283(c, !!automaticStoryMode));
    }

    // Stage285 selects the strongest directly evaluated profile for the primary DNA.
    if (typeof stage285 === 'function') {
      sections.push(stage285(c, !!automaticStoryMode));
    }

    return sections.filter(section => typeof section === 'string' && section.trim()).join('\n\n');
  }

  root.buildStage288CompletePromptSynthesis = buildStage288CompletePromptSynthesis;
  root.buildStage285BestGenreGuidance = buildStage288CompletePromptSynthesis;
  root.MelodyDNAStage288 = {
    buildCompletePromptSynthesis: buildStage288CompletePromptSynthesis,
    includedSources: ['Stage278', 'Stage279', 'Stage281', 'Stage282', 'Stage283', 'Stage285']
  };
})(globalThis);
