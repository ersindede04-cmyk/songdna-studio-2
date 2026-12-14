# MelodiDNA Stage301 — Aşamalı APK Paketleme Planı

## Amaç
Stage301 için Android Debug APK üretimini tek seferde ve kaynağı belirsiz bir ZIP üzerinden başlatmak yerine, kaynak doğrulama → statik kontroller → Android derleme → APK kimlik doğrulama → SHA-256 artefaktı sırasıyla yürütmek.

## Korunacak sözleşmeler
- Android applicationId: `com.songdna.studio`
- Stage301 paket manifesti: `BUILD_PACKAGE_MANIFEST_STAGE301.json`
- Android derleme: Gradle 8.9, Java 17, Android API 35
- Kaynak arşivi: `MELODYDNA_STAGE301_SOURCE.zip`
- Render ayarları ve canlı servis bu APK iş akışının kapsamı dışındadır.

## Paketleme kapıları

1. **Kaynak kapısı:** ZIP dosyası depoda bulunmalı; SHA-256, ZIP CRC ve güvenli arşiv yolu kontrolleri geçmeli.
2. **Kimlik kapısı:** Arşivde tek bir `android-wrapper` bulunmalı. Stage301 manifesti, sürüm adı/kodu ve `com.songdna.studio` kimliği birbiriyle tutarlı olmalı.
3. **Kaynak kalite kapısı:** Mevcutsa kaynak doğrulayıcıları, backend check/test komutları ve Stage301 paket regresyon testi çalışmalı.
4. **Derleme kapısı:** Temiz Gradle 8.9 `assembleDebug` tamamlanmalı.
5. **APK kapısı:** Üretilen APK'nın applicationId, versionName ve versionCode değerleri beklenen değerlerle aynı olmalı.
6. **Artefakt kapısı:** APK, SHA256SUMS ve BUILD_INFO birlikte GitHub Actions artefaktı olarak yayımlanmalı.

Herhangi bir kapı başarısız olursa sonraki aşamaya geçilmez. Başarısızlık nedeni giderilip aynı kaynak ve checksum yeniden doğrulanır.

## Şu anki durum

- Stage301 paketleme iş akışı oluşturuldu: `.github/workflows/stage301-android.yml`
- İş akışı ayrı `stage301-staged-apk-packaging` dalında tutuluyor.
- **APK henüz derlenmedi.** Depo kökünde `MELODYDNA_STAGE301_SOURCE.zip` ve ona ait doğrulanmış SHA-256 henüz bulunmadığı için iş akışı bilerek çalıştırılmadı.
- Sürüm adı ve versionCode tahmin edilmiyor; bunlar Stage301 kaynak paket manifestinden alınarak workflow girdileriyle eşleştirilecek.
- PR birleştirilmedi ve Render üzerinde hiçbir değişiklik yapılmadı.

## Başlatmak için gereken kaynak

Stage301'in gerçek kaynak ZIP'i depoya şu tam adla eklenmeli:

`MELODYDNA_STAGE301_SOURCE.zip`

ZIP içinde en azından şunlar bulunmalı:
- `BUILD_PACKAGE_MANIFEST_STAGE301.json`
- `android-wrapper/app/src/main/AndroidManifest.xml`
- `android-wrapper/app/build.gradle.kts` veya `android-wrapper/app/build.gradle`

Paket manifesti şu alanları içermeli:
- `package_stage: 301`
- `application_version`
- `android_version_code`

Workflow elle çalıştırılırken ZIP'in gerçek SHA-256 değeri, manifestteki sürüm adı ve versionCode girilir. Başarılı çalışmada APK ve checksum dosyaları artefakt olarak sunulur.
