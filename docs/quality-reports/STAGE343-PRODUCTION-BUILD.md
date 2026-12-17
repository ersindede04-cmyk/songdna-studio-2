# Stage343 production build record

- Release target: MelodiDNA 8.5.84 / Stage343 / Android versionCode 184.
- Source base: Stage341 / 8.5.82 source archive, SHA-256 `713efb85ebed147cc7d58cc2945fe5caa0f39d5d2890c556c9100ed0eb056b14`.
- Overlay order: Stage342 release identity, then Stage343 lexical expansion.
- Build workflow: `.github/workflows/build-stage343.yml`.
- Build output is considered released only after CI verifies the APK package identity, source ZIP integrity, runtime mirror parity and SHA-256 checksums.
- Backend deployment is not part of this release.
