# -*- coding: utf-8 -*-
# Goethe-Zertifikat A2 — بنية الامتحان الرسمية
# Lesen 30 Min / 25 P (4 Teile · 20 Aufgaben) · Hören 30 Min / 25 P (4 Teile · 20 Aufgaben)
# Schreiben 30 Min / 25 P (2 Aufgaben) · Sprechen 15 Min / 25 P (3 Teile)
# مجموع 100 · النجاح من 60 (45 تحريري + 15 شفهي)

G = {
  "id": "A2",
  "name": "Goethe-Zertifikat A2",
  "sub": "A2",
  "total": 100, "pass": 60, "written_min": 45, "oral_min": 15,
  "sections": [
    {"k": "les", "t": "Lesen", "ar": "القراءة", "min": 30, "pts": 25, "parts": [
      {"t": "Teil 1", "d": "نصوص قصيرة من الحياة اليومية — 7 أسئلة", "items": [
        {"txt": "Sehr geehrte Damen und Herren, leider muss ich meinen Termin am Donnerstag absagen. Ich habe einen wichtigen Termin bei der Arbeit. Können wir einen neuen Termin im nächsten Monat machen? Mit freundlichen Grüßen, Petra Hahn",
         "q": "بتريد إيه؟", "o": ["تأجيل الموعد لشهر جاي", "تلغي الموعد خالص", "تغيّر العنوان"]},
        {"txt": "Wegen Renovierung bleibt unsere Bibliothek vom 2. bis 9. September geschlossen. Bücher können Sie in dieser Zeit online verlängern.",
         "q": "تقدر تعمل إيه في فترة القفل؟", "o": ["تمدّد الكتب أونلاين", "تستلف كتب من فرع تاني", "ترجع الكتب بالبريد"]},
        {"txt": "Wohnung mit 2 Zimmern, Balkon, 3. Stock, ab 1. Oktober, 650 Euro plus Nebenkosten. Kontakt: 0170 44 55 66",
         "q": "الشقة فيها إيه؟", "o": ["أوضتين وبلكونة", "أوضة واحدة وجراج", "٣ أوض ومن غير بلكونة"]},
        {"txt": "Liebe Kolleginnen und Kollegen, am Freitag findet das Sommerfest ab 16 Uhr im Garten statt. Bitte melden Sie sich bis Mittwoch bei Frau Krug an.",
         "q": "المطلوب منك تعمله إيه؟", "o": ["تسجّل اسمك قبل الأربع", "تجهّز الأكل", "تجي الساعة ٤ بالليل"]},
        {"txt": "Achtung: Ab Montag fährt der Bus 12 nicht mehr über den Marktplatz. Die nächste Haltestelle ist Rathaus.",
         "q": "إيه اللي اتغيّر؟", "o": ["مسار الأتوبيس", "سعر التذكرة", "مواعيد الشغل"]},
        {"txt": "Hallo Frau Yilmaz, Ihr Paket ist leider beschädigt angekommen. Bitte schicken Sie uns ein Foto und die Rechnungsnummer. Wir ersetzen den Schaden.",
         "q": "المطلوب منك تعمله إيه؟", "o": ["تبعت صورة ورقم الفاتورة", "ترجع الطرد بالبريد", "تدفع تاني"]},
        {"txt": "Deutschkurs A2 am Abend — noch 3 Plätze frei. Anmeldung nur persönlich im Büro, montags bis donnerstags von 9 bis 15 Uhr.",
         "q": "إزاي تسجّل في الكورس؟", "o": ["تروح المكتب بنفسك", "تكلّمهم بالتليفون", "تسجّل أونلاين"]}
      ]},
      {"t": "Teil 2", "d": "إيميل — صح ولا غلط", "txt": "Hallo Herr Neumann,\n\nvielen Dank für Ihre Nachricht. Ich habe mich sehr über das Angebot gefreut. Leider kann ich den Kurs am Wochenende nicht besuchen, weil ich samstags arbeite. Gibt es auch einen Kurs am Dienstagabend? Das wäre für mich besser.\n\nIch habe noch eine Frage: Muss ich die Bücher selbst kaufen oder bekomme ich sie im Kurs?\n\nMit freundlichen Grüßen\nYasmin Farouk",
       "items": [
        {"q": "ياسمين مبسوطة بالعرض.", "o": ["صح", "غلط"]},
        {"q": "هي مش هتقدر تحضر كورس الويك إند.", "o": ["صح", "غلط"]},
        {"q": "هي بتشتغل يوم السبت.", "o": ["صح", "غلط"]},
        {"q": "هي عايزة كورس يوم الخميس.", "o": ["صح", "غلط"]},
        {"q": "هي سألت عن الكتب.", "o": ["صح", "غلط"]}
      ]},
      {"t": "Teil 3", "d": "إعلانات — تختار الإعلان المناسب للموقف", "items": [
        {"txt": "Sie suchen einen Sportkurs am Abend. — A: Fitnessstudio Morgen, Kurse 7–22 Uhr · B: Schwimmbad Süd, nur vormittags · C: Laufgruppe, Sonntag 8 Uhr",
         "q": "أنسب إعلان لكورس رياضة بالليل؟", "o": ["A — جيم فاتح ٧ الصبح لـ ١٠ بالليل", "B — حمام سباحة الصبح بس", "C — جري يوم الأحد ٨ الصبح"]},
        {"txt": "Sie möchten ein gebrauchtes Fahrrad kaufen. — A: Fahrradverleih am Bahnhof · B: Flohmarkt Samstag, Räder ab 40 Euro · C: Fahrradwerkstatt, Reparatur ab 20 Euro",
         "q": "أنسب إعلان لعجلة مستعملة؟", "o": ["B — سوق السبت، عجل من ٤٠ يورو", "A — تأجير عجل", "C — ورشة تصليح"]},
        {"txt": "Sie brauchen am Sonntag einen Arzt. — A: Praxis Dr. Lang, Mo–Fr 8–12 · B: Ärztlicher Notdienst, 24 Stunden · C: Apotheke am Markt, Mo–Sa",
         "q": "تلاقي دكتور يوم الأحد فين؟", "o": ["B — خدمة طوارئ ٢٤ ساعة", "A — عيادة د. لانج أيام الأسبوع", "C — صيدلية"]},
        {"txt": "Sie möchten Deutsch lernen und arbeiten gleichzeitig. — A: Deutschkurs morgens 8–12 · B: Abendkurs 18–20 Uhr, zweimal pro Woche · C: Intensivkurs 5 Stunden täglich",
         "q": "أنسب كورس لو بتشتغل؟", "o": ["B — كورس مسائي مرتين في الأسبوع", "A — كورس صباحي", "C — كورس مكثّف"]},
        {"txt": "Sie wollen am Wochenende mit Kindern etwas machen. — A: Konzert am Freitag ab 22 Uhr · B: Zoo, täglich 9–18 Uhr, Familienticket 24 Euro · C: Museum, Führung nur für Erwachsene",
         "q": "أنسب حاجة مع الأطفال؟", "o": ["B — حديقة حيوان بتذكرة عيلة", "A — حفلة بالليل", "C — متحف للكبار بس"]}
      ]},
      {"t": "Teil 4", "d": "مقال قصير — 5 أسئلة", "txt": "Immer mehr Menschen in Deutschland arbeiten von zu Hause. Das hat Vorteile: Man spart Zeit, weil man nicht zur Arbeit fahren muss, und man kann flexibler arbeiten. Aber es gibt auch Probleme. Viele sagen, dass sie zu Hause nicht gut arbeiten können, weil die Kinder laut sind oder weil sie keinen ruhigen Platz haben. Außerdem fehlt der Kontakt zu den Kollegen. Deshalb möchten viele Firmen, dass die Mitarbeiter mindestens zwei Tage pro Woche ins Büro kommen. Studien zeigen: Wer sich mit den Kollegen austauscht, ist zufriedener mit seiner Arbeit.",
       "items": [
        {"q": "المقال بيتكلم عن إيه؟", "o": ["الشغل من البيت", "الدراسة في ألمانيا", "المواصلات"]},
        {"q": "إيه ميزة الشغل من البيت حسب المقال؟", "o": ["بتوفّر وقت المواصلات", "المرتب أعلى", "الأجازة أطول"]},
        {"q": "إيه مشكلة بتحصل في البيت؟", "o": ["الزعيق ومكان هادي مش متوفر", "الإنترنت غالي", "الكمبيوتر قديم"]},
        {"q": "الشركات عايزة الموظفين يعملوا إيه؟", "o": ["يروحوا المكتب يومين في الأسبوع على الأقل", "يشتغلوا من البيت دايمًا", "يغيّروا شغلهم"]},
        {"q": "الناس اللي بتتكلم مع زمايلها بتبقى إيه؟", "o": ["أكتر رضا بشغلها", "أقل خبرة", "بتشتغل أكتر"]}
      ]}
    ]},
    {"k": "hor", "t": "Hören", "ar": "الاستماع", "min": 30, "pts": 25, "parts": [
      {"t": "Teil 1", "d": "مواقف قصيرة — 5 أسئلة", "items": [
        {"say": "Guten Tag, ich habe gestern hier eine Tasche vergessen. Sie ist schwarz und hat einen roten Aufkleber.", "q": "الراجل بيدوّر على إيه؟",
         "o": ["شنطة سودا نسيها", "محفظة ضايعة", "مفتاح عربية"]},
        {"say": "Ich nehme das Brot und ein Kilo Tomaten. Das macht zusammen vier Euro zwanzig.", "q": "الحساب كام؟",
         "o": ["٤٫٢٠ يورو", "٤٫١٢ يورو", "٢٠٫٤٠ يورو"]},
        {"say": "Der Film beginnt erst um neun, wir haben noch eine Stunde Zeit. Wollen wir einen Kaffee trinken?", "q": "هما هيعملوا إيه؟",
         "o": ["يشربوا قهوة لحد الفيلم", "يروحوا البيت", "يستنوا جوه السينما"]},
        {"say": "Mein Sohn ist sieben Jahre alt und geht in die zweite Klasse.", "q": "الابن في أي صف؟",
         "o": ["التاني", "السابع", "الأول"]},
        {"say": "Können Sie mir bitte sagen, wann der nächste Zug nach Köln fährt? In zwanzig Minuten, Gleis fünf.", "q": "القطر من أي رصيف؟",
         "o": ["رصيف ٥", "رصيف ٢٠", "رصيف ١٥"]}
      ]},
      {"t": "Teil 2", "d": "إعلانات ومكالمات — 5 أسئلة", "items": [
        {"say": "Achtung, liebe Fahrgäste: Wegen Bauarbeiten fährt die Straßenbahn heute nur bis zur Haltestelle Poststraße.", "q": "الترام واقف فين؟",
         "o": ["عند محطة Poststraße", "عند محطة Rathaus", "بيشتغل عادي"]},
        {"say": "Hier ist die Praxis Dr. Klein. Wir haben heute bis 18 Uhr geöffnet. Am Wochenende haben wir Notdienst.", "q": "العيادة فاتحة لحد إمتى؟",
         "o": ["لحد ٦ بالليل", "لحد ٨ بالليل", "مقفولة النهارده"]},
        {"say": "Ihr Paket konnte nicht zugestellt werden. Bitte holen Sie es in der Filiale in der Bahnhofstraße ab.", "q": "يعمل إيه في الباكيت؟",
         "o": ["يجيبه من الفرع", "يستنى لحد بكره", "يرجّعه للتاني"]},
        {"say": "Der Deutschkurs am Dienstag fällt diese Woche aus. Der nächste Termin ist am Donnerstag um 17 Uhr.", "q": "الكورس الجاي إمتى؟",
         "o": ["الخميس ٥ العصر", "التلات ٥ العصر", "الخميس الصبح"]},
        {"say": "Willkommen im Museum. Die Ausstellung im ersten Stock ist heute geschlossen, aber die Sammlung im Erdgeschoss ist offen.", "q": "إيه اللي مقفول؟",
         "o": ["معرض الدور الأول", "مجموعة الدور الأرضي", "كل المتحف"]}
      ]},
      {"t": "Teil 3", "d": "حوارات في الشغل — 5 أسئلة", "items": [
        {"say": "Chef: Herr Ali, können Sie die Präsentation bis Donnerstag fertig machen? — Mitarbeiter: Donnerstag wird knapp, aber Freitag schaffe ich es sicher.", "q": "هيخلّص إمتى؟",
         "o": ["الجمعة", "الخميس", "السبت"]},
        {"say": "Ich habe morgen einen Termin beim Zahnarzt und komme später ins Büro.", "q": "ليه هيتأخر؟",
         "o": ["عنده دكتور أسنان", "عنده سفر", "عنده اجتماع"]},
        {"say": "Wir suchen noch jemanden für das Projekt. Hast du Zeit, nächste Woche mitzumachen?", "q": "بيطلب منه إيه؟",
         "o": ["يشارك في المشروع", "يسيب الشغل", "يدفع فلوس"]},
        {"say": "Die Besprechung dauert heute länger, wir machen eine Pause von zwanzig Minuten.", "q": "البريك كام دقيقة؟",
         "o": ["٢٠ دقيقة", "١٢ دقيقة", "نص ساعة"]},
        {"say": "Ich habe die Rechnung schon bezahlt, aber das Geld ist noch nicht angekommen.", "q": "المشكلة إيه؟",
         "o": ["الفلوس لسه ماوصلتش", "الفاتورة غلط", "مش دافع حاجة"]}
      ]},
      {"t": "Teil 4", "d": "حديث عن الجامعة والعمل — 5 أسئلة", "items": [
        {"say": "Ich studiere Informatik im dritten Semester. Neben dem Studium arbeite ich zwanzig Stunden pro Woche in einem Büro.", "q": "بيشتغل قد إيه؟",
         "o": ["٢٠ ساعة في الأسبوع", "١٢ ساعة في الأسبوع", "دوام كامل"]},
        {"say": "Meine Schwester wohnt seit zwei Jahren in Berlin und arbeitet dort als Krankenschwester.", "q": "أخته شغالة إيه؟",
         "o": ["ممرضة", "مدرّسة", "مهندسة"]},
        {"say": "Ich fahre jeden Tag mit dem Fahrrad zur Arbeit, das dauert nur fünfzehn Minuten.", "q": "بتروح الشغل إزاي؟",
         "o": ["بالعجلة في ربع ساعة", "بالأتوبيس", "بالعربية"]},
        {"say": "Am liebsten lerne ich am Morgen. Am Abend bin ich zu müde für Vokabeln.", "q": "بيحب يذاكر إمتى؟",
         "o": ["الصبح", "بالليل", "بعد الغدا"]},
        {"say": "Für den Kurs muss man jeden Tag ungefähr dreißig Minuten üben. Wer mehr übt, lernt schneller.", "q": "المطلوب كل يوم؟",
         "o": ["نص ساعة تمرين تقريبًا", "٣ ساعات تمرين", "تمرين مرة في الأسبوع"]}
      ]}
    ]},
    {"k": "sch", "t": "Schreiben", "ar": "الكتابة", "min": 30, "pts": 25, "parts": [
      {"t": "Teil 1", "d": "رسالة شخصية — ٤٠ كلمة", "items": [
        {"task": "صاحبك هييجي عندك زائر الشهر الجاي. اكتبله: رحّب بيه، قوله إمتى تقدر تستقبله، واسأله عن موعد وصوله.",
         "model": "Liebe Sara,\n\nich freue mich sehr, dass du im nächsten Monat kommst. Du kannst gern bei mir wohnen. Am Wochenende habe ich Zeit und hole dich vom Bahnhof ab. Wann kommt dein Zug an?\n\nLiebe Grüße\nMohamed",
         "crit": ["رحّبت بالشخص", "عرضت تستقبله", "قلت ميعادك المتاح", "سألت عن موعد الوصول", "ختمت بتحية"]}
      ]},
      {"t": "Teil 2", "d": "إيميل رسمي — ٦٠ كلمة", "items": [
        {"task": "انت مسجّل في كورس مسائي ومحتاج تغيّر موعده. اكتب إيميل رسمي للمركز: اشرح السبب، اطلب موعد تاني، واسأل عن رسوم التغيير.",
         "model": "Sehr geehrte Damen und Herren,\n\nich besuche den Abendkurs Deutsch A2 am Dienstag. Leider kann ich diesen Termin ab nächstem Monat nicht mehr wahrnehmen, weil sich meine Arbeitszeiten geändert haben. Gibt es einen Kurs am Montag oder am Donnerstag? Entstehen für die Änderung zusätzliche Kosten?\n\nVielen Dank im Voraus.\nMit freundlichen Grüßen\nMohamed Maged",
         "crit": ["استخدمت تحية رسمية", "وضّحت الكورس الحالي", "شرحت السبب", "طلبت موعد بديل", "سألت عن التكلفة", "ختمت بشكل رسمي"]}
      ]}
    ]},
    {"k": "spr", "t": "Sprechen", "ar": "الكلام", "min": 15, "pts": 25, "parts": [
      {"t": "Teil 1", "d": "أسئلة عن نفسك", "items": [
        {"q": "جاوب على ٤ أسئلة: فين ساكن؟ بتشتغل إيه؟ إيه هواياتك؟ إمتى بتذاكر ألماني؟",
         "model": "Ich wohne in Kairo, in einer Wohnung im vierten Stock. Ich arbeite als Angestellter in einem Büro. In meiner Freizeit lese ich und spiele Fußball. Deutsch lerne ich abends nach der Arbeit, meistens eine halbe Stunde.",
         "crit": ["جاوبت عن السكن", "جاوبت عن الشغل", "جاوبت عن الهوايات", "جاوبت عن مواعيد المذاكرة"]}
      ]},
      {"t": "Teil 2", "d": "تخطيط مشترك — تتفقوا على حاجة", "items": [
        {"q": "انتم الاتنين عايزين تعملوا حفلة نهاية الكورس. اتفقوا: المكان، اليوم، اللي هيجيب إيه.",
         "model": "Wollen wir die Party am Freitagabend machen? — Ja, Freitag passt gut. Wo feiern wir? — Vielleicht bei mir im Garten. — Ich kann Getränke mitbringen. Kannst du einen Salat machen? — Ja, das mache ich gern.",
         "crit": ["اقترحت ميعاد", "اقترحت مكان", "وزّعتوا المهام", "استخدمت صيغة الاقتراح (Wollen wir / Vielleicht)"]}
      ]},
      {"t": "Teil 3", "d": "تقديم وتعلّق على صورة/موضوع", "items": [
        {"q": "اتكلم دقيقة عن موضوع «العمل من البيت»: إيه المزايا والمشاكل؟ وإيه رأيك؟",
         "model": "Viele Leute arbeiten heute von zu Hause. Ein Vorteil ist, dass man Zeit spart und flexibler ist. Ein Problem ist, dass man oft allein ist und keinen Kontakt zu den Kollegen hat. Ich denke, zwei Tage Büro und drei Tage zu Hause sind ideal.",
         "crit": ["ذكرت ميزة", "ذكرت مشكلة", "قلت رأيك", "اتكلمت لدقيقة تقريبًا"]}
      ]}
    ]}
  ]
}
