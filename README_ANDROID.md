# Android Conversion Guide

## Project Overview

This is the Android native implementation of the original Flet application. The Python Flet app that displayed Arabic text has been converted to a native Kotlin/Android application.

## Original Application

**Python Flet Code:**
```python
import flet as ft

def main(page: ft.Page):
    page.title = "Flet App"
    page.add(ft.Text("أنا أعمل باستخدام Flet"))

ft.app(target=main)
```

## Android Implementation

### Architecture
- **Language:** Kotlin
- **Min SDK:** 21 (Android 5.0)
- **Target SDK:** 34 (Android 14)
- **Build System:** Gradle

### Project Structure
```
app/
├── src/
│   ├── main/
│   │   ├── java/com/mhm/fletapp/
│   │   │   └── MainActivity.kt          # Main activity displaying Arabic text
│   │   ├── res/
│   │   │   ├── layout/
│   │   │   │   └── activity_main.xml    # UI layout
│   │   │   ├── values/
│   │   │   │   ├── colors.xml
│   │   │   │   ├── strings.xml
│   │   │   │   └── themes.xml
│   │   │   └── mipmap/                  # App icons
│   │   └── AndroidManifest.xml
│   ├── test/                             # Unit tests
│   └── androidTest/                      # Instrumentation tests
├── build.gradle                          # App-level build configuration
└── proguard-rules.pro                    # ProGuard rules

build.gradle                              # Project-level build configuration
settings.gradle                           # Project settings
```

## Building the Android App

### Prerequisites
1. **Android Studio** installed
2. **JDK 11+** (included with Android Studio)
3. **Android SDK API 34** installed
4. **Gradle 8.0+** (included via wrapper)

### Build Commands

**Debug Build:**
```bash
./gradlew assembleDebug
```
Output: `app/build/outputs/apk/debug/app-debug.apk`

**Release Build:**
```bash
./gradlew assembleRelease
```
Output: `app/build/outputs/apk/release/app-release.apk`

**Run Tests:**
```bash
./gradlew test                 # Unit tests
./gradlew connectedAndroidTest # Instrumentation tests
```

**Clean Build:**
```bash
./gradlew clean build
```

## Functionality Mapping

| Python Flet | Android Kotlin |
|-------------|----------------|
| `ft.Page()` | `AppCompatActivity` |
| `ft.Text()` | `TextView` |
| `page.add()` | XML Layout / `findViewById()` |
| `page.title` | `android:label` in AndroidManifest.xml |
| UI rendering | `activity_main.xml` |

## CI/CD Pipeline

A GitHub Actions workflow (`.github/workflows/android-build.yml`) is set up to:
1. Compile the Android project
2. Run unit tests
3. Build debug APK
4. Upload APK as artifact

The workflow runs on every push to `main` and `android-conversion` branches.

## Key Features

✅ **Arabic Text Support** - RTL layout support for Arabic text
✅ **Material Design** - Modern Material Components library
✅ **Edge-to-Edge** - Full screen layout with system insets handling
✅ **Automated Testing** - JUnit tests included
✅ **CI/CD Ready** - GitHub Actions workflow configured

## Next Steps

To further enhance the application:

1. **Add UI Elements** - Buttons, input fields, etc.
2. **Implement Navigation** - Fragment-based navigation
3. **Database Integration** - Room database for persistence
4. **Network Calls** - Retrofit for API integration
5. **Signing & Release** - Configure app signing for Play Store

## Resources

- [Android Developer Documentation](https://developer.android.com/)
- [Kotlin Documentation](https://kotlinlang.org/)
- [Android Studio Setup Guide](https://developer.android.com/studio)
- [Gradle User Manual](https://docs.gradle.org/)

## Original Python Flet App

The original Python source remains in the `main` branch for reference.
