# Weg 6.5 — حالة الشغل

## اترفع ولايف
- الويب 6.5 منشور على https://zekom4167-hue.github.io/weg/ — commit 0d65710، والصفحة الحية مطابقة بالبايت للملف المحلي، وsw.js لايف (weg-v6.5)، والفيديو download/weg-promo-v6.5.mp4 بيرجع 200.

## خلص كود
- features: خطوة اختبار جوه الدرس (٦ خطوات)، مراجعة أذكى + جدول ٧ أيام + كلمات صعبة، صفحة «تقدّمي» لكل مستوى،
  صفحة «بدون نت» بفحص كاش حقيقي، شهادة إتمام (PNG/PDF/مشاركة) مقفولة لحد الإتمام، امتحانات جوته A1/A2/B1
  بنفس البنية الرسمية (data_goethe_a1/a2/b1.py)، هوية MM + «محمد ماجد، مالك ومطوّر» + «ENG/ MOHAMED MAGED · OWNER & DEVELOPER».
- جسر حفظ الملفات للـAPK: saveBlob بيستخدم window.AndroidApp.save لو موجود (حفظ في مجلد التنزيلات).

## الـAPK
- المشروع في /downloads/weg/apk (AndroidManifest.xml, res/, src/com/zekom/weg/MainActivity.java, assets/index.html).
- aligned.apk مبني وجاهز: فيه assets/index.html وclasses.dex وicon وresources. الناقص التوقيع بس.
- سكربت البناء الكامل: src/apk_build.sh 6.5 56 (بينزّل JDK17 + build-tools 34 + platform 34 لو مش موجودين، بيبني، وبيوقّع لو المفتاح موجود).
- الأدوات في الساندبوكس دلوقتي: /downloads/andsdk (jdk-17.0.21.1+2, android-14=build-tools 34, platforms/android-34/android.jar).

## مستني
- موافقة المستخدم على استخدام مفتاح Weg في الخزنة (sandbox_not_allowed). لينكات الموافقة اتبعتت لـMain.
  أول ما توصل، الخطوات: tools vault write-file --key username و--key password → base64 -d > /home/sandbox/.weg-signing/weg.jks
  والـpw → src/apk_build.sh 6.5 56 → publish (هيرفع index.html + APK + latest).
- ملاحظة: index.html المحلي فيه جسر الـAPK ومش منشور؛ هينشر مع الـAPK في كوميت واحد.
- اختبارات: src/_test.py (كل الشاشات + مسار الاختبار + ٣ امتحانات + PDF)، src/_shots.py للصور.

## Publish status (verified 2026-12-09 22:14 local)
- Web live: https://zekom4167-hue.github.io/weg/ -> 200, md5 5bb86ab4645eebb8124b5a57ec4f4313 (= local index.html)
- APK live: download/Weg-6.5.apk -> 200, 381467 B, md5 60b85a84ca6b662d6ca41b130af898ed; Weg-latest.apk identical
- Video live: download/weg-promo-v6.5.mp4 -> 200, 2683376 B
- Signer SHA-256 629fc57e3113bd0e90f3824af37739d32063d89006830cff64a6335b5f0dd4e9 == live Weg-6.4.apk signer
- versionCode 56, versionName 6.5, label "Weg فيج"
- Commits: 0d65710 (web), 198679e (apk+latest+index+sw+video)
- Reported to Main 22:14. Next version to build: 6.6 (report cadence: one report per 10 versions, next at 7.0).
