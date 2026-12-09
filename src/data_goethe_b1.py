# -*- coding: utf-8 -*-
# Goethe-Zertifikat B1 — بنية الامتحان الرسمية (٤ موديولات منفصلة، كل موديول 100 نقطة والنجاح من 60)
# Lesen 65 Min / 30 Aufgaben · Hören 40 Min / 30 Aufgaben · Schreiben 60 Min / 3 Aufgaben · Sprechen 15 Min / 3 Teile

G = {
  "id": "B1",
  "name": "Goethe-Zertifikat B1",
  "sub": "B1",
  "total": 100, "pass": 60, "written_min": 0, "oral_min": 0,
  "module_pass": 60,
  "sections": [
    {"k": "les", "t": "Lesen", "ar": "القراءة", "min": 65, "pts": 100, "parts": [
      {"t": "Teil 1", "d": "نصوص قصيرة من الإنترنت — 6 أسئلة", "items": [
        {"txt": "Stadtbibliothek: Ab Januar öffnen wir auch sonntags von 11 bis 17 Uhr. Der Lesesaal im ersten Stock bleibt wegen Umbau bis März geschlossen; die Medienausleihe im Erdgeschoss ist normal geöffnet.",
         "q": "إيه اللي متغيّر من يناير؟", "o": ["المكتبة بتفتح يوم الأحد", "المكتبة بتقفل بدري", "الاستعارة بقت بفلوس"]},
        {"txt": "Kursangebot: Bewerbung schreiben — Wir helfen Ihnen, Ihren Lebenslauf und Ihr Anschreiben zu verbessern. Zwei Abende, 25 Euro, Anmeldung nur online.",
         "q": "الكورس ده بيساعدك في إيه؟", "o": ["كتابة السيرة والطلب الوظيفي", "تعلم لغة جديدة", "التقديم على فيزا"]},
        {"txt": "Nachbarschaftshilfe: Ich (Rentnerin, 68) suche jemanden, der mir zweimal pro Woche beim Einkaufen hilft. Ich zahle 10 Euro pro Stunde. Keine körperlich schwere Arbeit.",
         "q": "الست بتدوّر على إيه؟", "o": ["مساعدة في التسوق مرتين في الأسبوع", "سواق دائم", "مدرّس لغة"]},
        {"txt": "Wichtig für alle Mieter: Am Dienstag wird das Wasser von 9 bis 15 Uhr abgestellt. Bitte füllen Sie am Montagabend genug Wasser ab.",
         "q": "المطلوب من السكان إيه؟", "o": ["يخزّنوا مية قبل يوم التلات", "يدفعوا فاتورة المية", "يغيّروا الحنفية"]},
        {"txt": "Sportverein Blau-Weiß sucht Trainer für die Jugendmannschaft. Voraussetzung: Erfahrung mit Kindern, Zeit am Wochenende. Wir zahlen eine kleine Aufwandsentschädigung.",
         "q": "شرط التقديم للشغل ده؟", "o": ["خبرة مع الأطفال ووقت في الويك إند", "شهادة جامعية", "سن معين"]},
        {"txt": "Fahrplanänderung: Der Regionalzug um 7.12 Uhr fährt ab Montag fünf Minuten später, also um 7.17 Uhr. Alle anderen Zeiten bleiben gleich.",
         "q": "إيه اللي اتغيّر؟", "o": ["قطر الساعة ٧:١٢ بقى ٧:١٧", "كل المواعيد اتغيّرت", "القطر اتلغى"]}
      ]},
      {"t": "Teil 2", "d": "مقالان — 6 أسئلة", "items": [
        {"txt": "Text A: Immer mehr Städte verbieten Autos in der Innenstadt. Die Stadt Freiburg hat letztes Jahr eine Zone eingerichtet, in der nur Busse, Fahrräder und Taxis fahren dürfen. Die Geschäfte dort melden weniger Kunden, die Anwohner sind aber zufriedener: Es ist leiser und die Luft ist besser.",
         "q": "النص A بيقول إن التجار في المنطقة؟", "o": ["بيقولوا إن العملاء قلّوا", "زادت مبيعاتهم", "قفلوا المحلات"]},
        {"txt": "Text A (تكملة): Die Stadt will die Regel in zwei Jahren überprüfen und dann entscheiden, ob weitere Straßen dazukommen.",
         "q": "النص A: المدينة هتعمل إيه بعد سنتين؟", "o": ["تراجع القرار", "تلغي المنطقة", "تزوّد الشوارع فورًا"]},
        {"txt": "Text A (تكملة ٢): Für Lieferverkehr gibt es eine Ausnahme: Zwischen 6 und 10 Uhr dürfen Lieferwagen einfahren.",
         "q": "النص A: عربيات التوصيل مسموح لها إمتى؟", "o": ["من ٦ لـ ١٠ الصبح", "طول اليوم", "مش مسموح خالص"]},
        {"txt": "Text B: Mein Nachbar fährt jeden Tag 40 Kilometer zur Arbeit, weil es bei ihm in der Nähe keine Busverbindung gibt. Für ihn ist das Autoverbot ein Problem. Er sagt: Erst muss der öffentliche Verkehr besser werden, dann kann man über Verbote sprechen.",
         "q": "النص B: جار الكاتب بيشتكي من إيه؟", "o": ["مفيش مواصلات عامة قريبة منه", "البنزين غالي", "الشغل بعيد عن بيته"]},
        {"txt": "Text B (تكملة): Ich selbst fahre seit drei Jahren Fahrrad. Im Winter ist es manchmal unangenehm, aber ich bin schneller als mit dem Auto und ich spare viel Geld.",
         "q": "النص B: الكاتب بيروح الشغل إزاي؟", "o": ["بالعجلة", "بالعربية", "بالأتوبيس"]},
        {"txt": "Text B (تكملة ٢): Was mich ärgert: Die Radwege sind oft in schlechtem Zustand und man muss auf der Straße fahren.",
         "q": "النص B: إيه اللي بيضايقه؟", "o": ["حالة مسارات العجل", "أسعار العجل", "الشتا"]}
      ]},
      {"t": "Teil 3", "d": "إعلانات ومواقف — 6 أسئلة", "items": [
        {"txt": "Sie möchten abends einen Sprachkurs besuchen, der zweimal pro Woche stattfindet. — A: Volkshochschule, Di+Do 18–20 Uhr · B: Sprachschule Intensiv, täglich 9–13 Uhr · C: Onlinekurs, jederzeit",
         "q": "أنسب اختيار؟", "o": ["A — مرتين في الأسبوع بالليل", "B — كل يوم الصبح", "C — أونلاين وقت ما تحب"]},
        {"txt": "Sie brauchen eine Wohnung für sechs Monate, möbliert. — A: 3-Zimmer-Wohnung, unbefristet · B: möbliertes Apartment, ab 6 Monaten · C: Zimmer in WG, nur für Studenten",
         "q": "أنسب اختيار؟", "o": ["B — شقة مفروشة من ٦ شهور", "A — شقة تلات أوض مفتوحة", "C — أوضة في سكن طلبة"]},
        {"txt": "Ihr Computer ist kaputt und Sie brauchen schnelle Hilfe. — A: Computerladen, Reparatur in 2 Tagen · B: Nachbarschaftsforum, Hilfe gegen Kuchen · C: Hersteller-Hotline, Wartezeit 3 Wochen",
         "q": "أنسب اختيار لو مستعجل؟", "o": ["A — تصليح في يومين", "B — مساعدة من الجيران", "C — خدمة المصنع"]},
        {"txt": "Sie möchten am Wochenende mit Ihrer Familie wandern. — A: Wanderverein, Samstag 9 Uhr, Familientour 8 km · B: Marathon, Anmeldung nötig · C: Kletterkurs, nur Erwachsene",
         "q": "أنسب اختيار للعيلة؟", "o": ["A — جولة عيلة يوم السبت", "B — ماراثون", "C — كورس تسلّق للكبار"]},
        {"txt": "Sie suchen einen Nebenjob am Abend. — A: Kellner im Restaurant, 18–23 Uhr · B: Bürojob, 8–16 Uhr · C: Zeitungsausträger, 5–7 Uhr",
         "q": "أنسب اختيار؟", "o": ["A — ويتر بالليل", "B — شغل مكتبي بالنهار", "C — توزيع جرانين الصبح بدري"]},
        {"txt": "Sie möchten ein gebrauchtes Sofa kaufen und selbst abholen. — A: Möbelhaus, Lieferung 49 Euro · B: Kleinanzeige, Sofa 80 Euro, Abholung · C: Vermietung, 30 Euro pro Monat",
         "q": "أنسب اختيار؟", "o": ["B — إعلان مبوبات، تستلم بنفسك", "A — محل موبيليا بتوصيل", "C — تأجير"]}
      ]},
      {"t": "Teil 4", "d": "نص فيه آراء — صح ولا غلط", "txt": "Homeoffice: Fluch oder Segen?\n\nSeit der Pandemie arbeiten viele Menschen von zu Hause. Die einen schwärmen davon: kein Stau, keine laute Kollegen, mehr Zeit für die Familie. Die anderen klagen: Man arbeitet länger als im Büro, weil der Feierabend verschwimmt. Eine Studie aus dem letzten Jahr zeigt, dass Homeoffice-Arbeiter im Durchschnitt eine Stunde pro Tag mehr arbeiten als ihre Kollegen im Büro. Gleichzeitig sagen 60 Prozent, sie seien zufriedener. Besonders Eltern schätzen die flexible Zeit. Wer jedoch allein wohnt, vermisst oft den Kontakt. Deshalb empfehlen Fachleute eine Mischung: zwei bis drei Tage im Büro, der Rest zu Hause.",
       "items": [
        {"q": "النص بيقول إن اللي بيشتغلوا من البيت بيشتغلوا ساعة زيادة في المتوسط.", "o": ["صح", "غلط"]},
        {"q": "٦٠٪ من اللي اشتغلوا من البيت قالوا إنهم أقل رضا.", "o": ["صح", "غلط"]},
        {"q": "الآباء والأمهات بيفضلوا الوقت المرن.", "o": ["صح", "غلط"]},
        {"q": "اللي ساكن لوحده بيفتقد التواصل.", "o": ["صح", "غلط"]},
        {"q": "الخبراء بينصحوا بالشغل من البيت طول الأسبوع.", "o": ["صح", "غلط"]},
        {"q": "النص بيتكلم عن الشغل من البيت في ألمانيا.", "o": ["صح", "غلط"]}
      ]},
      {"t": "Teil 5", "d": "قواعد وتعليمات — صح ولا غلط", "txt": "Hausordnung für das Wohnhaus Lindenstraße 8\n\n1. Ruhezeiten sind von 22 bis 7 Uhr sowie sonntags ganztägig.\n2. Fahrräder gehören in den Fahrradkeller, nicht in den Hausflur.\n3. Der Garten darf von allen Mietern genutzt werden. Grillen ist nur auf der Terrasse erlaubt.\n4. Besuch, der länger als zwei Wochen bleibt, muss beim Vermieter angemeldet werden.\n5. Der Aufzug ist für Möbeltransporte nicht geeignet.\n6. Müll wird dienstags und freitags abgeholt. Die Tonnen müssen am Vorabend bereitstehen.",
       "items": [
        {"q": "يوم الأحد ممنوع الزعيق طول اليوم.", "o": ["صح", "غلط"]},
        {"q": "تقدر تسيب العجلة في مدخل العمارة.", "o": ["صح", "غلط"]},
        {"q": "الشوي مسموح في الحديقة كلها.", "o": ["صح", "غلط"]},
        {"q": "الضيف اللي هيقعد أكتر من أسبوعين لازم يتسجل عند المالك.", "o": ["صح", "غلط"]},
        {"q": "الأسانسير ينفع تنقل بيه عفش.", "o": ["صح", "غلط"]},
        {"q": "الزبالة بتتجمع يوم التلات والجمعة.", "o": ["صح", "غلط"]}
      ]}
    ]},
    {"k": "hor", "t": "Hören", "ar": "الاستماع", "min": 40, "pts": 100, "parts": [
      {"t": "Teil 1", "d": "جمل قصيرة — 10 أسئلة", "items": [
        {"say": "Ich habe den Zug um sieben verpasst, weil der Bus nicht gekommen ist. Jetzt nehme ich den um acht.", "q": "ليه فاته القطر؟",
         "o": ["الأتوبيس مجاش", "اتأخر من البيت", "نسي التذكرة"]},
        {"say": "Die Wohnung ist schön, aber sie liegt direkt an einer Hauptstraße. Nachts ist es sehr laut.", "q": "مشكلة الشقة إيه؟",
         "o": ["دوشة الشارع بالليل", "الإيجار غالي", "بعيدة عن المواصلات"]},
        {"say": "Ich brauche noch Milch und Eier, aber der Laden nebenan hat heute geschlossen. Ich fahre zum Supermarkt.", "q": "هيروح فين؟",
         "o": ["السوبر ماركت", "المحل اللي جنبه", "السوق"]},
        {"say": "Meine Tochter hat morgen einen Test in Mathe. Ich helfe ihr heute Abend beim Üben.", "q": "هيعمل إيه بالليل؟",
         "o": ["يساعد بنته تذاكر", "يذاكر هو", "يروح شغله"]},
        {"say": "Der Arzt sagt, ich soll weniger Kaffee trinken und mehr Wasser.", "q": "الدكتور نصحه بإيه؟",
         "o": ["يقلل القهوة ويشرب مية أكتر", "يقلل المية", "يشرب قهوة أكتر"]},
        {"say": "Wir treffen uns nicht im Café, sondern im Park. Es soll heute sonnig werden.", "q": "هيتقابلوا فين؟",
         "o": ["في الحديقة", "في الكافيه", "في السينما"]},
        {"say": "Ich habe die Prüfung bestanden. Ich habe 78 Punkte von 100.", "q": "نتيجته كانت كام؟",
         "o": ["٧٨ من ١٠٠", "٨٧ من ١٠٠", "٧٠ من ٧٨"]},
        {"say": "Der Deutschkurs kostet 240 Euro für drei Monate. Wer sich früh anmeldet, zahlt nur 200 Euro.", "q": "اللي يسجّل بدري بيدفع كام؟",
         "o": ["٢٠٠ يورو", "٢٤٠ يورو", "٤٠ يورو"]},
        {"say": "Ich wohne seit fünf Jahren in dieser Stadt, aber ich kenne noch nicht alle Stadtteile.", "q": "بقاله قد إيه في المدينة؟",
         "o": ["خمس سنين", "خمس شهور", "خمسة عشر سنة"]},
        {"say": "Bitte bringen Sie zum Termin Ihren Pass und die Anmeldebestätigung mit.", "q": "يجب يجيب إيه معاه؟",
         "o": ["الجواز وتأكيد التسجيل", "صور شخصية بس", "فاتورة كهربا"]}
      ]},
      {"t": "Teil 2", "d": "إعلان في الراديو — 6 أسئلة", "items": [
        {"say": "Willkommen zur Sendung Stadtleben. Heute sprechen wir über das neue Schwimmbad, das im Mai eröffnet. Es liegt nicht im Zentrum, sondern im Norden der Stadt, direkt an der U-Bahn-Station Parkallee.",
         "q": "حمام السباحة الجديد فين؟", "o": ["شمال المدينة عند محطة Parkallee", "في وسط المدينة", "جنوب المدينة"]},
        {"say": "Der Eintritt kostet für Erwachsene sechs Euro, für Kinder drei Euro. Familien zahlen zwölf Euro.", "q": "تذكرة الكبار بكام؟",
         "o": ["٦ يورو", "٣ يورو", "١٢ يورو"]},
        {"say": "Geöffnet ist das Bad montags bis freitags von sechs bis zweiundzwanzig Uhr. Am Wochenende öffnet es erst um neun.", "q": "الويك إند بيفتح إمتى؟",
         "o": ["الساعة ٩", "الساعة ٦", "الساعة ١٠"]},
        {"say": "Es gibt ein großes Sportbecken, ein Kinderbecken und eine Sauna. Die Sauna kostet extra drei Euro.", "q": "الساونا بكام؟",
         "o": ["٣ يورو زيادة", "مجانية", "٦ يورو"]},
        {"say": "Für Kurse können Sie sich ab nächster Woche online anmelden. Telefonische Anmeldung ist nicht möglich.", "q": "التسجيل في الكورسات إزاي؟",
         "o": ["أونلاين بس", "بالتليفون", "في المكان"]},
        {"say": "Am Eröffnungstag ist der Eintritt frei. Wer zuerst kommt, bekommt einen Platz, Reservierungen gibt es nicht.", "q": "يوم الافتتاح الدخول؟",
         "o": ["مجاني من غير حجز", "بحجز مسبق", "بـ ٦ يورو"]}
      ]},
      {"t": "Teil 3", "d": "حوار في الشغل — 7 أسئلة", "items": [
        {"say": "Frau Krug: Guten Morgen, Herr Ali. Sie wollten mit mir über Ihre Arbeitszeiten sprechen? — Herr Ali: Ja, genau. Ab September fängt meine Frau auch wieder an zu arbeiten, und ich muss die Kinder morgens in die Schule bringen.", "q": "علي عايز يتكلم عن إيه؟",
         "o": ["مواعيد شغله", "زيادة المرتب", "أجازة"]},
        {"say": "Frau Krug: Das verstehe ich. Wie viel später möchten Sie denn anfangen? — Herr Ali: Eine Stunde später wäre gut, also um neun statt um acht.", "q": "عايز يبدأ إمتى؟",
         "o": ["الساعة ٩", "الساعة ٨", "الساعة ١٠"]},
        {"say": "Frau Krug: Und wie lange bleiben Sie dann am Nachmittag? — Herr Ali: Bis achtzehn Uhr, dann habe ich die gleiche Stundenzahl.", "q": "هيخلص إمتى؟",
         "o": ["٦ بالليل", "٨ بالليل", "٤ العصر"]},
        {"say": "Frau Krug: Am Dienstag haben wir aber immer die Team-Besprechung um acht. — Herr Ali: Dann könnte ich dienstags früher anfangen und an einem anderen Tag später.", "q": "المشكلة يوم التلات إيه؟",
         "o": ["في اجتماع الساعة ٨", "الشغل كتير", "مفيش مواصلات"]},
        {"say": "Frau Krug: Das ist eine gute Idee. Ich spreche mit der Personalabteilung. Sie bekommen eine schriftliche Bestätigung.", "q": "هيحصل إيه بعد كده؟",
         "o": ["تتكلم مع شؤون العاملين وياخد تأكيد مكتوب", "يوافقوا على طول", "هيترفض الطلب"]},
        {"say": "Herr Ali: Danke schön. Und noch eine Frage: Gilt die neue Regelung auch in den Ferien? — Frau Krug: In den Schulferien können wir es flexibler machen, aber das besprechen wir im Team.", "q": "في الأجازات المدرسية؟",
         "o": ["هيكون فيه مرونة أكتر", "نفس المواعيد بالظبط", "هيشتغل من البيت"]},
        {"say": "Frau Krug: Achtung, die neue Regelung gilt erst ab Oktober, weil im September die Schichtpläne schon fertig sind.", "q": "القرار الجديد هيمشي من إمتى؟",
         "o": ["أكتوبر", "سبتمبر", "يناير"]}
      ]},
      {"t": "Teil 4", "d": "مناقشة في الراديو — صح ولا غلط", "items": [
        {"say": "Moderator: Herr Weber, Sie sagen, dass Fahrradfahren in der Stadt gefährlicher geworden ist. Warum? — Weber: Die Zahl der Fahrräder ist stark gestiegen, aber die Radwege sind nicht mehr geworden. Viele Radfahrer fahren deshalb auf der Straße.", "q": "ويبر بيقول إن مسارات العجل زادت.", "o": ["غلط", "صح"]},
        {"say": "Weber: Besonders gefährlich sind Kreuzungen, an denen rechts abbiegende Autos die Radfahrer übersehen.", "q": "التقاطعات فيها خطر أكتر.", "o": ["صح", "غلط"]},
        {"say": "Moderatorin: Frau Sommer von der Stadt sagt, es sind zwölf neue Radwege geplant. — Sommer: Richtig, aber wir brauchen dafür Zeit, weil wir manchmal Parkplätze wegnehmen müssen.", "q": "المدينة بتخطط لمسارات عجل جديدة.", "o": ["صح", "غلط"]},
        {"say": "Sommer: Wir haben außerdem dreißig neue Abstellplätze für Fahrräder am Bahnhof gebaut. Die werden sehr gut genutzt.", "q": "أماكن ركن العجل في المحطة بتستخدم كتير.", "o": ["صح", "غلط"]},
        {"say": "Weber: Ich finde, die Stadt sollte zuerst die Sicherheit an Kreuzungen verbessern, nicht neue Parkplätze bauen.", "q": "ويبر عايز الأول تحسين أمان التقاطعات.", "o": ["صح", "غلط"]},
        {"say": "Moderatorin: Es gibt auch Kritik von Autofahrern. Sie sagen, sie finden morgens keinen Parkplatz mehr in der Innenstadt.", "q": "سواقين العربيات عندهم اعتراضات.", "o": ["صح", "غلط"]},
        {"say": "Sommer: Wir planen ein Gespräch mit allen Gruppen im November. Bis dahin ändert sich nichts.", "q": "في اجتماع مخطط في نوفمبر.", "o": ["صح", "غلط"]}
      ]}
    ]},
    {"k": "sch", "t": "Schreiben", "ar": "الكتابة", "min": 60, "pts": 100, "parts": [
      {"t": "Teil 1", "d": "إيميل شخصي — ٨٠ كلمة", "items": [
        {"task": "صاحبك الألماني عزمك على عيد ميلاده. اعتذر لأنك مسافر، اشرح السبب، واقترح إنكم تتقابلوا بعد ما ترجع.",
         "model": "Liebe Julia,\n\nvielen Dank für deine Einladung zu deinem Geburtstag. Ich freue mich sehr darüber, aber leider kann ich nicht kommen: Ich bin genau an diesem Wochenende bei meiner Familie in Ägypten. Ich wäre gern dabei gewesen.\n\nWie wäre es, wenn wir uns Ende des Monats treffen? Dann lade ich dich zum Essen ein.\n\nLiebe Grüße\nMohamed",
         "crit": ["ردّيت على العزومة", "اعتذرت بوضوح", "شرحت السبب", "اقترحت بديل", "استخدمت تحية البداية والنهاية"]}
      ]},
      {"t": "Teil 2", "d": "رأي في منتدى — ٨٠ كلمة", "items": [
        {"task": "اكتب مشاركة في منتدى عن السؤال: «هل لازم يكون تعلم اللغات إجباري في المدارس؟» اذكر رأيك وحجتين.",
         "model": "Meiner Meinung nach sollten alle Schüler mindestens zwei Fremdsprachen lernen. Erstens öffnet eine Sprache die Tür zu anderen Kulturen, und man versteht andere Menschen besser. Zweitens hat man später bessere Chancen im Beruf, besonders in Europa. Natürlich kostet das Zeit, aber ich finde, es lohnt sich. Was denkt ihr?",
         "crit": ["كتبت رأيك بوضوح", "ذكرت حجة أولى", "ذكرت حجة تانية", "استخدمت روابط (erstens, zweitens)", "سألت رأي الآخرين"]}
      ]},
      {"t": "Teil 3", "d": "إيميل رسمي — ٨٠ كلمة", "items": [
        {"task": "كتبت في كورس ألماني ووصلتلك فاتورة غلط. اكتب إيميل رسمي: اشرح المشكلة، اطلب تصحيح، واسأل عن الموعد النهائي للدفع.",
         "model": "Sehr geehrte Damen und Herren,\n\nich besuche den Kurs B1 am Abend und habe heute die Rechnung für den nächsten Monat erhalten. Darin sind zwei Monate berechnet, obwohl ich nur einen Monat gebucht habe.\n\nBitte prüfen Sie den Betrag und schicken Sie mir eine korrigierte Rechnung. Bis wann muss die Zahlung spätestens erfolgen?\n\nMit freundlichen Grüßen\nMohamed Maged",
         "crit": ["تحية رسمية", "شرحت المشكلة بالأرقام", "طلبت التصحيح", "سألت عن الموعد النهائي", "ختمت بشكل رسمي"]}
      ]}
    ]},
    {"k": "spr", "t": "Sprechen", "ar": "الكلام", "min": 15, "pts": 100, "parts": [
      {"t": "Teil 1", "d": "تخطيط مشترك", "items": [
        {"q": "تخطيط: زميلك في الكورس عايز ينظّم رحلة نهاية الأسبوع للفصل. اتفقوا على: المكان، المواصلات، التكلفة، اللي هيجيب إيه.",
         "model": "Wollen wir am Samstag einen Ausflug machen? — Gute Idee. Wohin sollen wir fahren? — Vielleicht an den See, das ist nicht weit. — Fahren wir mit dem Zug oder mit dem Bus? — Mit dem Zug, das ist billiger. — Was nehmen wir mit? — Ich bringe Getränke mit, kannst du Sandwiches machen?",
         "crit": ["اقترحت مكان", "اتفقتوا على المواصلات", "اتكلمتوا عن التكلفة", "وزّعتوا المهام", "استخدمت صيغ الاقتراح"]}
      ]},
      {"t": "Teil 2", "d": "تقديم موضوع", "items": [
        {"q": "قدّم موضوع «التعلّم أونلاين»: إيه هو، إيه مزاياه وعيوبه، وإيه تجربتك ورأيك (دقيقتين).",
         "model": "Mein Thema ist Lernen online. Beim Online-Lernen sitzt man zu Hause am Computer und nimmt an einem Kurs teil. Ein Vorteil ist die Flexibilität: Man kann lernen, wann man Zeit hat. Ein Nachteil ist, dass man sich oft ablenkt und weniger Kontakt zu anderen hat. Ich selbst lerne seit einem Jahr online Deutsch. Mir hilft es, weil ich nach der Arbeit keine Zeit zum Fahren habe. Meiner Meinung nach ist eine Mischung am besten.",
         "crit": ["عرّفت الموضوع", "ذكرت ميزة", "ذكرت عيب", "حكيت تجربتك", "قلت رأيك"]}
      ]},
      {"t": "Teil 3", "d": "أسئلة وتعليق على تقديم زميلك", "items": [
        {"q": "اسأل زميلك سؤالين عن موضوعه، وعلّق على تقديمه، وقول إيه اللي عجبك.",
         "model": "Danke für die Präsentation. Ich habe eine Frage: Wie viel Zeit brauchst du pro Woche für das Online-Lernen? Und würdest du auch einen Kurs ohne Lehrer machen? Mir hat gut gefallen, dass du ein konkretes Beispiel gegeben hast.",
         "crit": ["سألت سؤال", "سألت سؤال تاني", "علّقت على المحتوى", "قلت إيه اللي عجبك"]}
      ]}
    ]}
  ]
}
