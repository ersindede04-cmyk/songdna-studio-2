# Stage332 — 32-song alternating theme contract

## Purpose

Protect the established automatic generation sequence without changing runtime behaviour:

- 32 songs per theme cycle.
- 16 love songs and 16 non-love songs.
- Strict alternation: love → non-love → love → non-love, through song 32.
- Each 16-song category group must use 16 distinct story territories when unused territories are available.
- After song 32, the next automatic position continues with love; the alternating sequence does not become two consecutive category blocks.

## Coverage

The test replays the existing Stage315 story engine with its normal automatic selection and commit flow. It checks the exact 32-position sequence, category totals, distinct story-area IDs inside each category group, and the next position after the cycle.

A second test checks that the Stage331 event, relationship, conflict, choice, POV and ending cues reach the existing Lyrics prompt for both love and non-love selections. The dominant premise remains authoritative and optional cues remain subordinate.

User-provided story requests remain authoritative and are not forced into the automatic story loop.

## Scope

- Test and documentation only; no production JavaScript changes.
- No new engine, prompt layer, Gemini request, API, backend or Render change.
- No changes to the existing 32-song sequence or the 16/16 split.
- No APK version bump because runtime behaviour is unchanged.

## Acceptance

The CI job verifies the source ZIP with `sha256sum -c` before extraction and testing.

The Stage320–Stage332 regression suite must pass against the verified Stage331 source artifact. This validates the cycle contract and prompt wiring; it does not claim a live Gemini lyric-quality improvement. Matched live generations remain the quality acceptance test.
