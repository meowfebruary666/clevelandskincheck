# skin check

checks the fortnite item shop for cleveland brown. it refreshes every five minutes while visible. tap a suggested skin to check its status. sound may require a tap. a missing or outdated feed shows “can’t check”.

## downloads

[android apk](https://github.com/meowfebruary666/clevelandskincheck/raw/refs/tags/v1.0.0/downloads/v1.0.0/skin-check.apk) · [iphone ipa (unsigned)](https://github.com/meowfebruary666/clevelandskincheck/raw/refs/tags/v1.0.1/downloads/v1.0.1/skin-check-unsigned.ipa) · [windows setup](https://github.com/meowfebruary666/clevelandskincheck/raw/refs/tags/v1.0.0/downloads/v1.0.0/skin-check-setup.exe) · [android and windows checksums](https://github.com/meowfebruary666/clevelandskincheck/raw/refs/tags/v1.0.0/downloads/v1.0.0/SHA256SUMS.txt) · [iphone checksum](https://github.com/meowfebruary666/clevelandskincheck/raw/refs/tags/v1.0.1/downloads/v1.0.1/SHA256SUMS.txt)

- android 8 or newer with a current system webview — signed apk. only internet access is requested.
- iphone with ios 16 or newer — unsigned arm64 ipa. a valid apple signing identity and matching provisioning profile are required before device installation. version 1.0.1 uses scene-based startup. the simulator launch test passed on an iphone 17 pro simulator. physical-device signing and launch are unverified.
- windows 10 or 11 — unsigned per-user setup. open “skin check” from the start menu. uses microsoft edge or the default html handler. uninstall from installed apps.

## build

run commands from the repository root. the packaging scripts use python 3.10+, imagemagick 6 and the platform tools below. output goes in `dist/`. the mobile and desktop builds include their own artwork and font and contact the shop endpoint directly. they do not depend on a hosted backend.

- web preview — run `python3 server.py` and open http://localhost:3000. this is a development server. use `python3 packaging/bundle.py` for standalone html.
- android — install jdk 21 and add android build tools 35.0.0 to PATH. set ANDROID_JAR to the platform 35 android.jar, KEYSTORE to a private single-key signing keystore and STORE_PASS to its password through a secret manager. use the same password for the key. run `bash packaging/android/build.sh`. keep the signing key private and backed up for future updates.
- iphone — run `python3 packaging/ios/build.py` on macos with xcode or linux with clang-19 and ld64.lld-19. the linux build uses minimal link interfaces for apple system frameworks. the script packages an unsigned app only.
- windows — install nsis 3 and run `bash packaging/windows/build.sh`.
- tests — run `python3 -m unittest discover -s tests` after building the web bundle. browser tests use playwright and chromium.

## data and credits

the app requests https://fortnite-api.com/v2/shop without credentials. it checks active offers including bundles by outfit id. the device clock must be accurate. the sound preference uses local storage when available. no analytics or accounts.

unofficial fan project, unaffiliated with epic games. artwork and catalog data via fortnite-api. artwork and characters belong to their respective owners. fredoka bold is distributed with the sil open font license in assets/OFL.txt.
