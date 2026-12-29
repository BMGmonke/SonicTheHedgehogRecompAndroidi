# Android ARM64 build

This fork uses the shared Genesis Android host. The host supplies the Android
launcher, SDL2 runtime, document picker, external-controller support and
on-screen touch controls. The title-specific Android metadata is in
`android/game.gradle`.

## Build with GitHub Actions

The ROM is deliberately not committed or packaged in this repository.

1. Store your own supported Sonic 1 JUE REV00 ROM at a private HTTPS location
   that provides a direct download.
2. In this repository, open **Settings → Secrets and variables → Actions**.
3. Add a repository secret named `SONIC1_ROM_URL` containing that private
   direct-download URL. Do not put the ROM or its URL in a public issue,
   workflow input, commit, or log.
4. Open **Actions → Android ARM64 APK → Run workflow**.
5. Download the `Sonic1Recomp-Android-arm64` artifact when the run succeeds.

The workflow verifies the expected 512 KiB ROM (CRC32 `F9394E97`) before
building. The APK asks the player to import the ROM on first launch; the ROM
is not bundled into the APK.

The shared engine owns Android touch controls and the Android activity. The
APK build itself does not prove device compatibility; test it on the target
phone and report any launch/input/audio issues.
