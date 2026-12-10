# Weg 7.7 (versionCode 68)

## New in this version
1. **إملاء بالسماع** — screen `dictation`: the app says 10 words aloud, you type each one.
   - `DCT`, `dctPool/dctStart/dctStop/dctSet/dctKey/dctHear/dctBare/dctCheck/viewDictation`
   - strips der/die/das before comparing, ignores case and umlaut-insensitive typing slips
   - result screen shows score and the list of words you got wrong
2. **دقة كل مستوى** — `levelAcc(lv)`; each level card in التقدم now shows «دقة: N%» from that level's saved answers.

## Dropped on purpose
- 7-day review forecast (`dueForecast` / `reviewForecastCard`) — it repeated the «الجدول» card already in viewReview. Functions, roadmap row, test and shot all removed.

## Roadmap
- 75 = إملاء بالسماع
- 76 = دقة كل مستوى
- `ROADMAP_DONE = {75,76,...}`

## Build
- app.js ~329 KB, minified to app.min.js, `build.py` version "7.7"
- index.html 1,478,573 B — md5 `d3d38bfeb5f4dd4bd74b4884f4ca3238`
- sw.js `weg-v7.7` — md5 `e422c33185d609b3ae527c8dc2ce6d9e`
- APK 397,851 B — md5 `8110159cef22fbbb91c21710f0e94192`, vc 68, minSdk 21 / targetSdk 34
- signer SHA-256 `629fc57e3113bd0e90f3824af37739d32063d89006830cff64a6335b5f0dd4e9`
- promo video 387,647 B — md5 `2f37c7c89058921b236dd01856eccecc`
- tests: 113 OK / 0 FAIL
- publish commit `ced1123c`, src push `f962da8a`

## Live verification (2026-12-10 09:49 EET)
All five URLs 200 and byte-identical to the local files:
- https://zekom4167-hue.github.io/weg/
- https://zekom4167-hue.github.io/weg/sw.js
- https://zekom4167-hue.github.io/weg/download/Weg-7.7.apk
- https://zekom4167-hue.github.io/weg/download/Weg-latest.apk
- https://zekom4167-hue.github.io/weg/download/weg-promo-v7.7.mp4

## Video
Intro «النسخة سبعة وسبعة», subtitle «إملاء بالسماع ودقة كل مستوى».
Captions: «اسمع الكلمة واكتبها» / «شوف غلطاتك في الإملاء» / «دقة كل مستوى في التقدم».
