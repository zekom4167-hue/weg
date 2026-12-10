# Weg 7.8 (versionCode 69)

## New in this version
1. **مدرّب الساعة بالألماني** (بند ٧٧) — screen `clock`, reachable from أكتر.
   - `TCLK` pool (28 أوقات), `clkBuild/clkStart/clkPick/clkNext/viewClock`
   - ٨ أسئلة: يظهر الوقت (٣:٠٥ و ١٥:٠٥) وتختار الجملة الألمانية الصح من ٤ اختيارات
   - الغلط بيتسجل في «أخطائي» كمصدر «مدرّب الساعة»، وأحسن نتيجة محفوظة في `S.clkBest`
2. **بحث في ملاحظاتي** (بند ٧٨) — search box في شاشة `notes`.
   - `NTS`, `ntMatch/notesWordFiltered/notesLessonFiltered/ntSetQ/ntRows/ntCountLine`
   - يدور في كلماتك ودروسك بالكلمة الألمانية أو العربية أو نص الملاحظة، والعدّاد بيتحدّث مع البحث
3. **راجع غلطات الإملاء** (بند ٧٩) — زرار في نتيجة الإملاء `dctReviewWrong()`.
   - يفتح مراجعة بالكلمات اللي كتبتها غلط بس (`startReviewList(keys,'dict')`)، والعنوان «غلطات الإملاء»
   - الكلمات اللي مش محفوظة في المراجعة بتتجاهل مع تنبيه بعددها

## Roadmap
- 77 = مدرّب الساعة بالألماني
- 78 = بحث في ملاحظاتي
- 79 = راجع غلطات الإملاء
- `ROADMAP_DONE` بقى فيه 77,78,79 — إجمالي 79 بند

## Build
- app.js 368,193 B → app.min.js 338,668 B، `build.py` version "7.8"، index.html 1,487,378 B — md5 `b5d8b932ce15960d1dcc2e4387955822`
- sw.js `weg-v7.8` — md5 `79fdbeb196eb517018c8c0e7fc3669df`
- APK 401,947 B — md5 `c8a5b82530826bef9b20be09aa8b2577`، vc 69، minSdk 21 / targetSdk 34
- signer SHA-256 `629fc57e3113bd0e90f3824af37739d32063d89006830cff64a6335b5f0dd4e9`
- promo video 397,519 B — md5 `3f8b79dcf7144ccd34081996b49315a1`
- tests: 116 OK / 0 FAIL (زدنا clock trainer, notes search, dictation review wrong)
- publish commit `1af87656`، src push `eb44f705`

## Live verification (2026-12-10 11:10 EET)
كل الخمسة 200 وبيطابقوا الملفات المحلية بالبايت:
- https://zekom4167-hue.github.io/weg/
- https://zekom4167-hue.github.io/weg/sw.js
- https://zekom4167-hue.github.io/weg/download/Weg-7.8.apk
- https://zekom4167-hue.github.io/weg/download/Weg-latest.apk
- https://zekom4167-hue.github.io/weg/download/weg-promo-v7.8.mp4

## Video
Intro «النسخة سبعة وتمانية»، subtitle «الساعة بالألماني وبحث في ملاحظاتك».
Captions: «مدرّب الساعة بالألماني» / «تشوف الوقت وتختار الجملة الصح» / «ابحث في كل ملاحظاتك» / «راجع غلطات الإملاء على طول».
اتفحصت ٥ فريمات (00020، 00150، 00330، 00600) — كلها صح ومطابقة للكابشن.
