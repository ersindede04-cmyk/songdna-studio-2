# Stage301 — Source archive integrity repair

## Verified base
- Stage300 workflow run: `49237820423`
- Stage300 commit: `2d1f98f5cd0b9f04ea43311dabfa30be854d83c9`
- Application: `com.songdna.studio`
- Stage300 version: `8.5.42`, versionCode `142`
- Stage300 APK SHA-256: `ebdb006ae0daa6b52533352c58859ca288817608f03c8ea24d5e57e4d9b38321`
- Stage300 source ZIP SHA-256: `25cfd72ff1fe9034f275d52082d311e56018819c3c9ecdec5056fbea5244555c`

The artifact ZIP and embedded Stage300 source ZIP passed ZIP CRC validation. The SHA-256 values above match the artifact's `SHA256SUMS.txt`.

## Defect found
The Stage300 source archive generator used a substring exclusion equivalent to:

```python
if "android-wrapper/app/build" in path.as_posix():
    continue
```

This excluded both generated files under the `android-wrapper/app/build/` directory **and** the source configuration file `android-wrapper/app/build.gradle.kts`. The APK had already been built, so the Stage300 APK could be valid while the distributed source ZIP was incomplete.

A focused replay of the Stage300 regression suite against the downloaded source ZIP produced 39 passing tests and one failure: the mirror test could not open `android-wrapper/app/build.gradle.kts`. Restoring the exact Stage300 build configuration from the Stage300 branch restored the suite to 40/40 passing.

## Stage301 repair
- Reconstruct the exact Stage300 source using its successful Actions artifact.
- Restore the Android app Gradle file from the same Stage300 source branch.
- Advance only release metadata to version `8.5.43` / versionCode `143`.
- Keep the application ID `com.songdna.studio`.
- Add a deterministic source ZIP packager that excludes only directory path components named `build`, `.gradle`, `node_modules`, etc. It must not exclude source files whose names contain those words.
- Add tests proving `android-wrapper/app/build.gradle.kts` is included and generated APK outputs are excluded.
- Run the Stage293–300 regression suites before Android compilation.
- Build with Java 17, Gradle 8.9 and Android SDK 35; verify the APK metadata with `aapt`.
- Publish APK, complete source ZIP, SHA256SUMS and build metadata together.

## Scope boundaries
Stage301 is a packaging-integrity release. It does not change lyric generation, the 279 lexical records, Music DNA routing, scoring, story generation, backend/API behavior, Render configuration, or the Android application ID. Render is not deployed or modified.
