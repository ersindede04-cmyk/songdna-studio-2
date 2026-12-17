# Stage345 release build trigger

This commit activates the checked-in `.github/workflows/build-stage345-production.yml` workflow on the Stage342 release branch. The workflow rebuilds the exact Stage343 source artifact with the merged Stage345 overlays, validates all runtime mirrors, and produces the 8.5.85 / versionCode 185 Android debug APK plus source ZIP and SHA256 checksums.
