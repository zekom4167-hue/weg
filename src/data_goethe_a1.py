# -*- coding: utf-8 -*-
# Goethe-Zertifikat A1: Start Deutsch 1 — بنية الامتحان الرسمية
# Hören ca. 20 Min / 25 P · Lesen 25 Min / 25 P · Schreiben 20 Min / 25 P · Sprechen 15 Min / 25 P
# مجموع 100 · النجاح من 60 (45 تحريري + 15 شفهي)
# كل عنصر: o[0] هي الإجابة الصح، والتطبيق بيعمل خلط ثابت للاختيارات.

G = {
  "id": "A1",
  "name": "Goethe-Zertifikat A1",
  "sub": "Start Deutsch 1",
  "total": 100, "pass": 60, "written_min": 45, "oral_min": 15,
  "sections": [
    {"k": "les", "t": "Lesen", "ar": "القراءة", "min": 25, "pts": 25, "parts": [
      {"t": "Teil 1", "d": "رسايل ولافتات قصيرة — 7 أسئلة", "items": [
        {"txt": "Hallo Sara, ich komme heute 20 Minuten später. Wir treffen uns um 18.30 Uhr am Bahnhof. Tom",
         "q": "إمتى هيتقابلوا؟", "o": ["الساعة ٦:٣٠", "الساعة ٦:٠٠", "الساعة ٧:٣٠"]},
        {"txt": "Bäckerei Krause — Montag geschlossen",
         "q": "المخبز مقفول إمتى؟", "o": ["يوم الاتنين", "يوم السبت", "يوم الأحد"]},
        {"txt": "Zimmer frei, 300 Euro pro Monat, ab 1. Mai. Tel. 0221 555 12",
         "q": "الإعلان ده عن إيه؟", "o": ["أوضة للإيجار", "شغل في مصنع", "عربية للبيع"]},
        {"txt": "Liebe Frau Weber, ich kann am Dienstag nicht in den Kurs kommen. Ich bin krank. Ahmed",
         "q": "أحمد مش هيجي ليه؟", "o": ["لأنه عيان", "لأنه مسافر", "لأنه مشغول"]},
        {"txt": "Kino Central — Heute 20 Uhr: Der kleine Prinz (auf Deutsch)",
         "q": "الفيلم هيبدأ إمتى؟", "o": ["الساعة ٨ بالليل", "الساعة ١٠ بالليل", "الساعة ٦ بالليل"]},
        {"txt": "Apotheke am Markt — Sonntag nur Notdienst, Tel. 0800 11 22 33",
         "q": "الصيدلية يوم الأحد شغالة إزاي؟", "o": ["خدمة طوارئ بس", "من الصبح للمغرب", "مقفولة خالص"]},
        {"txt": "Lieber Ali, ich warte um 15 Uhr vor der Bibliothek auf dich. Bring bitte das Buch mit. Sara",
         "q": "سارة عايزة علي يجيب إيه؟", "o": ["الكتاب", "التذكرة", "المفتاح"]}
      ]},
      {"t": "Teil 2", "d": "إيميل قصير — صح ولا غلط", "txt": "Hallo Nina,\n\nam Samstag habe ich Geburtstag. Ich mache eine kleine Party bei mir zu Hause. Sie beginnt um 19 Uhr. Kannst du kommen? Bitte bring einen Salat mit. Meine Wohnung ist in der Gartenstraße 12, im dritten Stock. Meine Telefonnummer ist 0176 22 44 88.\n\nViele Grüße\nLena",
       "items": [
        {"q": "لينا عاملة حفلة يوم السبت.", "o": ["صح", "غلط"]},
        {"q": "الحفلة هتبدأ الساعة ٧ بالليل.", "o": ["صح", "غلط"]},
        {"q": "لينا عايزة نينا تجيب حاجة تاكلها.", "o": ["صح", "غلط"]},
        {"q": "لينا ساكنة في الدور الأول.", "o": ["صح", "غلط"]},
        {"q": "الإيميل فيه رقم تليفون.", "o": ["صح", "غلط"]}
      ]},
      {"t": "Teil 3", "d": "لافتات وإعلانات — 5 أسئلة", "items": [
        {"txt": "Hier ist kein Parkplatz für Fahrräder.", "q": "تقدر تركن العجلة هنا؟",
         "o": ["لأ، ممنوع", "أيوة، عادي", "بس بالليل"]},
        {"txt": "Praxis Dr. Bauer — Urlaub vom 3. bis 14. August", "q": "الدكتور موجود في العيادة في أغسطس؟",
         "o": ["لأ، في أجازة", "أيوة، كل يوم", "بس الصبح"]},
        {"txt": "Am Sonntag geöffnet: 10–16 Uhr", "q": "المحل فاتح يوم الأحد؟",
         "o": ["أيوة، من ١٠ لـ ٤", "لأ، مقفول", "أيوة، ٢٤ ساعة"]},
        {"txt": "Bitte klingeln Sie bei Müller, 2. Stock", "q": "تعمل إيه عند الباب؟",
         "o": ["تدق الجرس", "تفتح الباب", "تستنى بره"]},
        {"txt": "Sonderangebot: 2 Kilo Äpfel für 3 Euro", "q": "العرض على إيه؟",
         "o": ["كيلتين تفاح بـ ٣ يورو", "٣ كيلو تفاح", "تفاح بـ ٢ يورو"]}
      ]}
    ]},
    {"k": "hor", "t": "Hören", "ar": "الاستماع", "min": 20, "pts": 25, "parts": [
      {"t": "Teil 1", "d": "جمل قصيرة — 5 أسئلة", "items": [
        {"say": "Der Zug nach Hamburg fährt um Viertel nach acht.", "q": "القطر بيتحرك إمتى؟",
         "o": ["الساعة ٨:١٥", "الساعة ٨:٤٥", "الساعة ٨:٣٠"]},
        {"say": "Ich heiße Anna und ich komme aus Österreich.", "q": "آنا من أي بلد؟",
         "o": ["النمسا", "ألمانيا", "سويسرا"]},
        {"say": "Ein Kaffee kostet drei Euro fünfzig.", "q": "القهوة بكام؟",
         "o": ["٣٫٥٠ يورو", "٣٫١٥ يورو", "٥٫٣٠ يورو"]},
        {"say": "Am Wochenende fahre ich zu meinen Eltern nach München.", "q": "هيروح فين في الويك إند؟",
         "o": ["عند أهله في ميونخ", "عند صحابه في برلين", "مش هيسافر"]},
        {"say": "Der Deutschkurs beginnt am Montag um neun Uhr im Raum 204.", "q": "الكورس في أي أوضة؟",
         "o": ["٢٠٤", "٤٠٢", "٢٤٠"]}
      ]},
      {"t": "Teil 2", "d": "حوارات قصيرة — 5 أسئلة", "items": [
        {"say": "Guten Tag, ich möchte ein Zimmer für zwei Nächte reservieren. Mit Frühstück, bitte.", "q": "الراجل عايز إيه؟",
         "o": ["أوضة لليلتين بفطار", "تذكرة قطر", "أوضة من غير فطار"]},
        {"say": "Entschuldigung, wo ist der Bahnhof? Gehen Sie geradeaus, dann die erste Straße links.", "q": "يروح إزاي؟",
         "o": ["على طول وبعدين أول شارع شمال", "على طول وبعدين يمين", "يرجع ورا"]},
        {"say": "Ich kann heute nicht kommen, ich muss zum Arzt.", "q": "ليه مش هيجي؟",
         "o": ["عنده دكتور", "عنده شغل", "مسافر"]},
        {"say": "Möchten Sie einen Tee oder einen Kaffee? Einen Tee, bitte.", "q": "طلب إيه؟",
         "o": ["شاي", "قهوة", "مية"]},
        {"say": "Der Supermarkt schließt heute schon um sechs Uhr.", "q": "السوبر ماركت بيقفل إمتى النهارده؟",
         "o": ["الساعة ٦", "الساعة ٨", "الساعة ١٠"]}
      ]},
      {"t": "Teil 3", "d": "إعلانات في المحطة والمطار — 5 أسئلة", "items": [
        {"say": "Achtung, eine Durchsage: Der ICE nach Frankfurt hat 15 Minuten Verspätung.", "q": "القطر متأخر قد إيه؟",
         "o": ["١٥ دقيقة", "٥ دقايق", "ساعة"]},
        {"say": "Der Flug LH 320 nach Kairo startet am Gate B12.", "q": "الطيران من أي بوابة؟",
         "o": ["B12", "B21", "A12"]},
        {"say": "Liebe Fahrgäste, bitte steigen Sie in den Bus der Linie 4 ein.", "q": "أي أتوبيس؟",
         "o": ["خط ٤", "خط ١٤", "خط ٤٠"]},
        {"say": "Am Samstag fahren die Züge nur bis 22 Uhr.", "q": "يوم السبت القطارات بتشتغل لحد إمتى؟",
         "o": ["لحد ١٠ بالليل", "٢٤ ساعة", "لحد ٨ بالليل"]},
        {"say": "Das Fundbüro ist im Erdgeschoss, Zimmer 3.", "q": "مكتب المفقودات فين؟",
         "o": ["الدور الأرضي، أوضة ٣", "الدور التالت", "بره المحطة"]}
      ]}
    ]},
    {"k": "sch", "t": "Schreiben", "ar": "الكتابة", "min": 20, "pts": 25, "parts": [
      {"t": "Teil 1", "d": "استمارة تسجيل — تكتب بياناتك", "items": [
        {"task": "اكتب استمارة تسجيل في نادي رياضي: الاسم، السن، البلد، العنوان، رقم التليفون.",
         "model": "Name: Mohamed Maged\nAlter: 28 Jahre\nLand: Ägypten\nAdresse: Gartenstraße 12, 10115 Berlin\nTelefon: 0176 22 44 88",
         "crit": ["كتبت الاسم صح", "كتبت السن بالألماني", "كتبت البلد", "كتبت عنوان كامل", "كتبت رقم تليفون"]}
      ]},
      {"t": "Teil 2", "d": "رسالة قصيرة — ٣٠ كلمة تقريبًا", "items": [
        {"task": "صاحبك عزمك على عشاء يوم الجمعة. اكتبله رسالة قصيرة: اشكره، قوله إنك هتيجي، واسأله عن العنوان.",
         "model": "Liebe Anna,\n\nvielen Dank für die Einladung. Ich komme gern am Freitag. Wann beginnt das Essen? Kannst du mir bitte deine Adresse schreiben?\n\nViele Grüße\nMohamed",
         "crit": ["بدأت بتحية", "شكرت على العزومة", "أكدت إنك هتيجي", "سألت عن العنوان", "ختمت بتحية واسمك"]}
      ]}
    ]},
    {"k": "spr", "t": "Sprechen", "ar": "الكلام", "min": 15, "pts": 25, "parts": [
      {"t": "Teil 1", "d": "تعرّف بنفسك", "items": [
        {"q": "قدّم نفسك: الاسم، السن، البلد، اللغات، الشغل، الهواية.",
         "model": "Ich heiße Mohamed Maged. Ich bin achtundzwanzig Jahre alt und komme aus Ägypten. Ich wohne in Kairo. Ich spreche Arabisch, Englisch und ein bisschen Deutsch. Ich arbeite als Angestellter. Meine Hobbys sind Lesen und Fußball.",
         "crit": ["قلت اسمك", "قلت سنك", "قلت بلدك", "قلت اللغات اللي بتتكلمها", "قلت شغلك", "قلت هواية"]}
      ]},
      {"t": "Teil 2", "d": "اسأل وأجاوب — كروت مواضيع", "items": [
        {"q": "الموضوع: Essen und Trinken. اسأل سؤالين عن الأكل، وجاوب على سؤالين.",
         "model": "Was isst du gern? — Ich esse gern Reis und Gemüse.\nTrinkst du Kaffee? — Nein, ich trinke lieber Tee.\nWann frühstückst du? — Ich frühstücke um sieben Uhr.\nKochst du selbst? — Ja, ich koche jeden Tag.",
         "crit": ["سألت سؤال عن الأكل", "سألت سؤال تاني", "جاوبت على سؤال", "جاوبت على سؤال تاني"]}
      ]},
      {"t": "Teil 3", "d": "طلبات — صيغة مؤدبة", "items": [
        {"q": "اطلب ٣ طلبات مؤدبة: تفتح الشباك، تدفع بالكارت، تعيد الكلمة.",
         "model": "Können Sie bitte das Fenster öffnen?\nKann ich bitte mit Karte bezahlen?\nKönnen Sie das bitte wiederholen?",
         "crit": ["استخدمت صيغة مؤدبة (Können Sie / Könnte ich)", "طلبت فتح الشباك", "طلبت الدفع بالكارت", "طلبت إعادة الكلمة"]}
      ]}
    ]}
  ]
}
