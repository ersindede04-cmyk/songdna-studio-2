# Stage357 — Genre identity, Turkish display names and editorial scoring

## Scope

Stage357 starts from the verified Stage355 source and applies Stage356 first, then applies the Stage357 changes. Stable Music DNA profile IDs and slugs are preserved. The Android package identity and backend/API contract are unchanged.

## Genre naming and localization

- Universal genres use their international technical identity. Turkish lyrics do not turn Rap, Drill, R&B, Afro House, Electronic Pop, Alternative/Indie or Dance Pop into Turkish-origin genres.
- Genuine Turkish-origin traditions retain their Turkish identity: Turkish Pop, Turkish Arabesk Rap, Turkish Makam, Turkish Folk Music, Turkish Classical Art Music, Turkish Arabesk and Turkish Fantasy Music.
- Turkish UI displays the English technical name first and an established Turkish equivalent in parentheses. When no accepted Turkish technical equivalent exists, the international term appears once without a forced translation.
- English UI displays only the international technical name.
- Profile display names are separate from the production identity sent to Gemini. The prompt receives the canonical English profile name; lyric language remains an independent selection.
- MDNA-031/032/033/034/035/036/039 are normalized as global Rap, Drill, R&B, Afro House vocal layer, Electronic Pop, Alternative/Indie and Dance Pop. Their region metadata, tags, primary genre and musical traits no longer imply Turkish origin.

## Lyric quality safeguards

Stage356's 79 profile-specific directions and the universal genre-adaptive writing guidance are retained. Stage357 strengthens the existing single-pass LYRICMIND assessment from six to nine independent dimensions:

1. Language naturalness
2. Meaning and story
3. Rhyme and flow
4. Singability
5. Genre fit
6. Language identity
7. Chorus / hook strength
8. Originality and freshness
9. Primary Music DNA fit

No extra Gemini call or multi-reviewer scoring chain is introduced by this change. Originality scoring explicitly rejects superficial prop-swapping as a substitute for a fresh viewpoint, conflict or emotional turn. A secondary fusion remains a layer and cannot replace the selected primary Music DNA.

## Validation

- 79 catalog profiles, unique stable IDs and Turkish display-name fields.
- Runtime catalog and app copies remain byte-identical.
- English technical names reach the production context.
- Ad-lib and Stage356 profile-name mirrors stay synchronized.
- Existing profile, domain, Music DNA and ad-lib tests pass.
- Nine-dimension score weights total 100 and require complete nine-dimension coverage.
- Android version: 8.5.96 / versionCode 196.

The APK is a debug build. Device-level installation and generation tests remain necessary after the CI artifact is produced.

## Build result — 2026-12-20

- GitHub Actions run: 50649721457 — completed successfully.
- All nine workflow steps passed, including Stage356/Stage357 application, catalog and LYRICMIND regression checks, Android debug build, package/version verification and artifact upload.
- Android package: `com.songdna.studio`.
- Version: `8.5.96`; versionCode: `196`.
- Artifact: `MELODYDNA-8.5.96-STAGE357-DEBUG` (artifact ID `17374904899`).
- APK SHA-256: `52217990a12cc43279eac918e23fcf3426f5c39476386ccddf5d222b527a54a8`.
- Build type: debug. Physical-device installation, runtime generation tests and live Gemini quality matrix are not represented by CI and remain device acceptance tasks.
- Merged into `main` by commit `879e05e87f83cf13b3e494ad09ebf1e393546224`.
