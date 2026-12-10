# Weg 8.2 (versionCode 73)

## الجديد (بنود ٨٦–٨٧)
1. **جملة السياق في المراجعة** (بند ٨٦): لما تقلب بطاقة المراجعة، تحت المعنى والملاحظة بيظهر سطر «في جملة من الدروس» بجملة حقيقية من حوارات الكورس فيها الكلمة دي، ومعاها ترجمتها العربي.
   - `CTXI`, `ctxIndex()`, `ctxFor(word)` — فهرس كلمات الجمل (كلمة ٣ حروف أو أكتر) بيتبني مرة واحدة ويستمر.
2. **جمل محفوظة من الحوارات** (بند ٨٧): نجمة ★ جنب كل سطر في حوار الدرس بتحفظ الجملة، وشاشة `sents` («جمل محفوظة» في «أكتر») بتجمعهم مع:
   - زرار سماع لكل جملة + «اسمعهم ورا بعض» (أول ٨ جمل، كل ٢.٦ ثانية)
   - «افتح الدرس» لكل جملة، و«×» تشيل الجملة
   - `S.ssent`, `ssToggleAt/ssHas/ssCount/ssList/ssDel/ssPlayAll/viewSents`

## Build
- app.js 348,211 B مصغّر → app.min.js، build.py version "8.2"، index.html 1,498,903 B — md5 `5f1c372d0a0f09f6b809831e5ba4916b`
- sw.js `weg-v8.2` — md5 `accff24916f84550b555d83a4927f996`
- APK 401,947 B — md5 `b91985ee751ad3cf7973c5df8b52ac68`، vc 73، minSdk 21 / targetSdk 34
- signer SHA-256 `629fc57e3113bd0e90f3824af37739d32063d89006830cff64a6335b5f0dd4e9`
- promo video 350,082 B — md5 `ea08d74e86d85a4e97792ca33af209b8`
- tests: 120 OK / 0 FAIL (زدنا context sentence و saved sentences)
- publish commit `b063f7fe`، src push `3a135d00`

## Live verification (2026-12-10 16:02 EET)
- https://zekom4167-hue.github.io/weg/ — 200، md5 مطابق (1,498,903 بايت)
- https://zekom4167-hue.github.io/weg/sw.js — 200، md5 مطابق
- https://zekom4167-hue.github.io/weg/download/Weg-8.2.apk — 200، md5 مطابق
- https://zekom4167-hue.github.io/weg/download/Weg-latest.apk — 200، نفس الـ md5
- https://zekom4167-hue.github.io/weg/download/weg-promo-v8.2.mp4 — 200، md5 مطابق

## Video
Intro «النسخة تمانية وتنين»، subtitle «جملة سياق وجمل محفوظة من الحوارات».
Captions: «الكلمة جوّه جملة حقيقية من الدروس» / «احفظ أي جملة واسمعها وقت ما تحب» / «نجمة جنب كل سطر جوّه الحوار».
اتفحصت ٣ فريمات.

## اللي مش متجرب
- الصوت (speechSynthesis) واللمس على جهاز أندرويد حقيقي — مش متجرب على جهاز حقيقي.
- تثبيت APK 8.2 على جهاز حقيقي.
