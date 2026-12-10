# Weg 7.9 (versionCode 70) — جولة جودة

## النوع
نسخة إصلاحات جودة، مش ميزات جديدة. ثلاث حاجات اتصلحت بعد مراجعة آلية للتطبيق كله.

## 1) النسخة الجديدة بقت توصل من أول فتحة (بند ٨٠)
- `sw.js` كان cache-first للصفحة: أول فتحة بعد أي نشر كانت بتوري النسخة القديمة، والجديدة توصل في الفتحة اللي بعدها.
- بقى network-first للصفحات (`req.mode==='navigate'` أو `/index.html`) مع الكاش بديل وقت الأوفلاين، وcache-first لبقية الملفات.
- `install` بقى مش بيفشل لو أصل واحد ناقص (كل أصل بيتحمّل لوحده)، و`/download/` مستثنى من الكاش عشان الـ APK والفيديو ميملوش تخزين المتصفح.
- اتأكدت إن `sw.js` سليم syntax بـ `node --check`.

## 2) لينكات عناوين الأقسام بقت أسهل في اللمس (بند ٨١)
- قياس آلي على ٢٢ شاشة بـ viewport 390×844: لقيت ٤ لينكات ارتفاعها ٢١–٢٦ بكسل («كل المستويات ›»، «بحث ›»، «خطة الـ٣٠ يوم ›»، «تقدّمي لكل مستوى ›»).
- `.sectitle a` بقى `min-height:34px` مع padding وحدود ناعمة، من غير ما الشكل يتغير.

## 3) فحص شامل مفيش فيه مشاكل
- ٢٥٠ درس و٢٥٠٠ كلمة: صفر أخطاء (مفيش كلمة بدون معنى عربي، مفيش سؤال اختيارات بإجابة غلط أو اختيارات مكررة، مفيش حوار سطر من غير ترجمة).
- كل الـ ٦٥ مسار في التطبيق بيرندروا من غير JS error، ومفيش نص متقطع (clipped) في أي شاشة.
- كل الأزرار اللي ليها onclick في ١٦٣ مكان ليها دالة موجودة.
- `manifest.webmanifest` و`icon-192` و`icon-512` كلهم 200 على لايف، و`start_url`/`scope` على `./` صح للـ Pages.

## Build
- app.js 368,193 B، app.min.js 338,668 B، build.py version "7.9"، index.html 1,487,843 B — md5 `37e32233ebc255807e6adca34eb77905`
- sw.js `weg-v7.9` — md5 `7c6e567037d4f3a2d68723108acb60c8`
- APK 401,947 B — md5 `fa1a5fc710a180cc471e84a2a06fdf0b`، vc 70، minSdk 21 / targetSdk 34
- signer SHA-256 `629fc57e3113bd0e90f3824af37739d32063d89006830cff64a6335b5f0dd4e9`
- promo video 384,736 B — md5 `adb6a9a23b0704c984b1ddaf407b4b57`
- tests: 116 OK / 0 FAIL
- publish commit `0e78fd6d`، src push `d3ada6ce`

## Live verification (2026-12-10 11:40 EET)
الخمسة كلهم 200 وبيطابقوا الملفات المحلية بالبايت:
- https://zekom4167-hue.github.io/weg/
- https://zekom4167-hue.github.io/weg/sw.js
- https://zekom4167-hue.github.io/weg/download/Weg-7.9.apk
- https://zekom4167-hue.github.io/weg/download/Weg-latest.apk
- https://zekom4167-hue.github.io/weg/download/weg-promo-v7.9.mp4

## Video
Intro «النسخة سبعة وتسعة»، subtitle «النسخة الجديدة توصل من أول فتحة».
Captions: «النسخة الجديدة توصل من أول فتحة» / «لينكات الأقسام بقت أسهل في اللمس» / «كل المميزات شغالة بدون نت».
اتفحصت ٣ فريمات.

## اللي لسه مش متجرب
- سلوك الـ service worker الحقيقي (تحديث من 7.8 لـ 7.9 على متصفح حقيقي) مش متجرب على موبايل حقيقي — الاختبار هنا headless Chrome على ملف محلي.
- التثبيت من APK 7.9 على جهاز أندرويد حقيقي مش متجرب في الجولة دي.
