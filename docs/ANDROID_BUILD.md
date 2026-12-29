# Android ARM64 build

This fork builds a native ARM64 Android APK from the Sonic 1 static-recompilation
project. The Android host provides the launcher, SDL2 runtime, ROM picker,
external-controller support and on-screen touch controls.

## Build with GitHub Actions

1. Keep your legally obtained Sonic 1 JUE REV00 ROM available as
   `rom/sonic1.gen` in a **private repository only**. Do not commit a ROM to a
   public repository.
2. Open **Actions → Android ARM64 APK → Run workflow**.
3. Wait for the workflow to finish successfully.
4. Open the completed run and download the
   `Sonic1Recomp-Android-arm64` artifact.

The workflow checks the ROM size and CRC32 before compiling. The build uses the
ROM to generate native game code; the original ROM is not intended to be
distributed as part of the APK. The APK is built for `arm64-v8a`.

A successful CI build confirms compilation and APK packaging, but does not
prove compatibility on every Android device. Test installation, touch input,
audio and gameplay on the target phone.
