plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.songdna.studio"
    compileSdk = 35

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions { jvmTarget = "17" }

    defaultConfig {
        applicationId = "com.songdna.studio"
        minSdk = 23
        targetSdk = 35
        versionCode = 137
        versionName = "8.5.37"
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.15.0")
}
