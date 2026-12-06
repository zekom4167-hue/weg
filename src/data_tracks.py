# -*- coding: utf-8 -*-
# مسار متخصص: ألماني الشغل (النسخة 2.6)

WORK_LESSONS = [
{
 "id":"work-1","level":"WORK","n":1,
 "de":"Das Vorstellungsgespräch","ar":"مقابلة العمل",
 "goal":"تدخل مقابلة عمل ألمانية وتعرف ترد على الأسئلة المعتادة.",
 "vocab":[
  ["die Stelle","الوظيفة","مؤنث"],
  ["sich vorstellen","يعرّف بنفسه","فعل انعكاسي منفصل"],
  ["die Erfahrung","الخبرة","مؤنث"],
  ["die Stärke","نقطة القوة","مؤنث"],
  ["die Schwäche","نقطة الضعف","مؤنث"],
  ["der Lebenslauf","السيرة الذاتية","مذكر"],
  ["verfügbar sein","يكون متاح","Ich bin ab Mai verfügbar."],
  ["das Gehalt","الراتب","محايد"],
  ["die Aufgabe","المهمة","مؤنث"],
  ["die Rückmeldung","الرد","مؤنث"]
 ],
 "grammar":{
  "t":"الطلب المؤدب: würde / könnte / hätte",
  "b":"في المقابلة الألمانية المؤدب بيفرق: Ich würde gern mehr über die Aufgaben erfahren. · Könnten Sie mir den Ablauf erklären? · Ich hätte noch eine Frage zum Gehalt.",
  "table":{"h":["الجملة","معناها"],"r":[["Ich würde gern mehr erfahren.","كنت أحب أعرف أكتر."],["Könnten Sie den Ablauf erklären?","تقدر تشرح سير العمل؟"],["Ich hätte eine Frage.","عندي سؤال."]]}
 },
 "dialog":{
  "t":"مقابلة",
  "lines":[
   ["Personalchef","Stellen Sie sich bitte kurz vor.","عرّف بنفسك باختصار لو سمحت."],
   ["Ahmed","Ich heiße Ahmed Hassan und habe drei Jahre Erfahrung im Verkauf.","اسمي أحمد حسن وعندي تلات سنين خبرة في البيع."],
   ["Personalchef","Was sind Ihre Stärken?","نقاط قوتك إيه؟"],
   ["Ahmed","Ich bin zuverlässig und arbeite strukturiert.","أنا موثوق وبشتغل بتنظيم."],
   ["Personalchef","Wann wären Sie verfügbar?","تكون متاح إمتى؟"],
   ["Ahmed","Ab Mai. Ich würde gern mehr über die Aufgaben erfahren.","من مايو. وكنت أحب أعرف أكتر عن المهام."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصيغة المؤدبة لسؤال في المقابلة؟","o":["Könnten Sie den Ablauf erklären?","Erklären Sie den Ablauf!","Du erklärst den Ablauf.","Ablauf erklären?"],"a":0},
  {"k":"fill","q":"Ich ___ gern mehr über die Aufgaben erfahren.","a":"würde","hint":"Konjunktiv II من werden"},
  {"k":"fill","q":"Ich bin ab Mai ___.","a":"verfügbar","hint":"متاح"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Erfahrung","Ich","habe","drei","Jahre"],"a":"Ich habe drei Jahre Erfahrung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Was sind Ihre Stärken?"}
 ],
 "speak":"Ich würde gern mehr über die Aufgaben erfahren."
},
{
 "id":"work-2","level":"WORK","n":2,
 "de":"Telefonieren im Büro","ar":"التليفون في الشغل",
 "goal":"ترد على التليفون، تحوّل المكالمة، وتسيب رسالة واضحة.",
 "vocab":[
  ["der Anruf","المكالمة","مذكر"],
  ["durchstellen","يحوّل المكالمة","فعل منفصل"],
  ["der Rückruf","معاودة الاتصال","مذكر"],
  ["die Durchwahl","الرقم الداخلي","مؤنث"],
  ["erreichbar sein","يكون متاح","Ich bin bis 16 Uhr erreichbar."],
  ["die Nachricht","الرسالة","مؤنث"],
  ["notieren","يسجّل","فعل منتظم"],
  ["die Abteilung","القسم","مؤنث"],
  ["der Apparat","الجهاز","مذكر"],
  ["weiterleiten","يمرّر","فعل منفصل"]
 ],
 "grammar":{
  "t":"صيغ التليفون الرسمية",
  "b":"الرد الرسمي: Firma Müller, guten Tag. · طلب: Könnte ich bitte mit Herrn Weber sprechen? · التحويل: Ich stelle Sie durch. · تسجيل رسالة: Ich notiere das und leite es weiter.",
  "table":{"h":["الموقف","الصيغة"],"r":[["الرد","Firma Müller, guten Tag."],["الطلب","Könnte ich mit Herrn Weber sprechen?"],["التحويل","Ich stelle Sie durch."],["الرسالة","Ich notiere es und leite es weiter."]]}
 },
 "dialog":{
  "t":"مكالمة عمل",
  "lines":[
   ["Ahmed","Firma Weber, guten Tag. Ahmed Hassan.","شركة فيبر، نهارك سعيد. أحمد حسن."],
   ["Anrufer","Könnte ich bitte mit Frau Klein sprechen?","أقدر أتكلم مع مدام كلاين؟"],
   ["Ahmed","Einen Moment, ich stelle Sie durch.","لحظة، هحوّلك."],
   ["Anrufer","Sie ist nicht da? Dann bitte einen Rückruf.","مش موجودة؟ يبقى عايز معاودة اتصال."],
   ["Ahmed","Ich notiere das und leite es weiter.","هسجّل ده وأمرّره."],
   ["Anrufer","Danke. Ich bin bis 16 Uhr erreichbar.","شكرًا. أنا متاح لحد 4 العصر."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تحوّل المكالمة؟","o":["Ich stelle Sie durch.","Ich stelle Sie an.","Ich gehe Sie durch.","Ich schicke Sie durch."],"a":0},
  {"k":"fill","q":"Könnte ich bitte mit Frau Klein ___?","a":"sprechen","hint":"يتكلم"},
  {"k":"fill","q":"Ich bin bis 16 Uhr ___.","a":"erreichbar","hint":"متاح"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["das","notiere","Ich","weiter","und","leite","es"],"a":"Ich notiere das und leite es weiter"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich stelle Sie durch."}
 ],
 "speak":"Könnte ich bitte mit Herrn Weber sprechen?"
},
{
 "id":"work-3","level":"WORK","n":3,
 "de":"E-Mails schreiben","ar":"كتابة الإيميلات",
 "goal":"تكتب إيميل عمل واضح ومؤدب، وتطلب أو ترد رسميًا.",
 "vocab":[
  ["die Betreffzeile","سطر الموضوع","مؤنث"],
  ["die Anrede","التحية الافتتاحية","مؤنث"],
  ["der Anhang","المرفق","مذكر"],
  ["die Grußformel","التحية الختامية","مؤنث"],
  ["beiliegend","مرفق","صفة"],
  ["sich bedanken","يشكر","فعل انعكاسي"],
  ["die Rückmeldung","الرد","مؤنث"],
  ["fristgerecht","في الموعد","صفة"],
  ["die Anfrage","الاستفسار","مؤنث"],
  ["zur Kenntnis nehmen","يطلع على","تعبير"]
 ],
 "grammar":{
  "t":"بناء الإيميل الرسمي",
  "b":"الترتيب: Betreff ← Anrede (Sehr geehrte Frau Klein,) ← مقدمة قصيرة ← الطلب ← Grußformel (Mit freundlichen Grüßen). والطلب بيبقى مؤدب: Ich würde Sie bitten, mir die Unterlagen zu senden.",
  "table":{"h":["الجزء","مثال"],"r":[["Betreff","Anfrage: Termin am Montag"],["Anrede","Sehr geehrte Frau Klein,"],["الطلب","Ich würde Sie bitten, mir die Datei zu senden."],["الخاتمة","Mit freundlichen Grüßen"]]}
 },
 "dialog":{
  "t":"مراجعة إيميل",
  "lines":[
   ["Kollegin","Ist die Betreffzeile klar?","سطر الموضوع واضح؟"],
   ["Ahmed","Ja: «Anfrage: Termin am Montag».","أيوه: «استفسار: ميعاد الاتنين»."],
   ["Kollegin","Und die Anrede?","والتحية؟"],
   ["Ahmed","«Sehr geehrte Frau Klein» – passend und höflich.","«Sehr geehrte Frau Klein» – مناسبة ومؤدبة."],
   ["Kollegin","Fehlt der Anhang?","المرفق ناقص؟"],
   ["Ahmed","Nein, beiliegend finden Sie die Datei. Mit freundlichen Grüßen.","لأ، مرفق معاكم الملف. مع تحياتي."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه التحية الرسمية الصح؟","o":["Sehr geehrte Frau Klein,","Hallo Frau Klein,","Hi Klein,","Liebe Frau Klein, na?"],"a":0},
  {"k":"fill","q":"___ finden Sie die Datei.","a":"Beiliegend","hint":"مرفق"},
  {"k":"fill","q":"Mit freundlichen ___","a":"Grüßen","hint":"التحية الختامية"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","bitten","Ich","würde","mir","zu","senden","die","Datei"],"a":"Ich würde Sie bitten mir die Datei zu senden"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Vielen Dank im Voraus."}
 ],
 "speak":"Ich würde Sie bitten, mir die Unterlagen fristgerecht zu senden."
},
{
 "id":"work-4","level":"WORK","n":4,
 "de":"Meetings und Protokoll","ar":"الاجتماعات والمحضر",
 "goal":"تشارك في اجتماع، تلخّص القرارات، وتكتب محضرًا قصيرًا.",
 "vocab":[
  ["die Besprechung","الاجتماع","مؤنث"],
  ["die Tagesordnung","جدول الأعمال","مؤنث"],
  ["das Protokoll","المحضر","محايد"],
  ["der Beschluss","القرار","مذكر"],
  ["die Maßnahme","الإجراء","مؤنث"],
  ["zuständig sein","يكون مسؤول","Ich bin zuständig."],
  ["die Frist","المهلة","مؤنث"],
  ["offene Punkte","نقاط مفتوحة","تعبير"],
  ["festhalten","يثبّت / يسجل","فعل منفصل"],
  ["die nächste Sitzung","الاجتماع الجاي","تعبير"]
 ],
 "grammar":{
  "t":"Passiv في المحاضر",
  "b":"المحضر بيكتب بصيغة غير شخصية: Es wurde beschlossen, dass ... · Die Maßnahme wird bis Freitag umgesetzt. · Das Protokoll wird verteilt.",
  "table":{"h":["الجملة","معناها"],"r":[["Es wurde beschlossen, dass ...","اتقرر إن ..."],["Die Maßnahme wird umgesetzt.","الإجراء بيتنفذ."],["Das Protokoll wird verteilt.","المحضر بيتوزع."]]}
 },
 "dialog":{
  "t":"اجتماع",
  "lines":[
   ["Leiterin","Was steht auf der Tagesordnung?","إيه في جدول الأعمال؟"],
   ["Ahmed","Zwei Punkte: der Beschluss und die offenen Fragen.","نقطتين: القرار والأسئلة المفتوحة."],
   ["Leiterin","Wer ist zuständig?","مين المسؤول؟"],
   ["Ahmed","Ich bin zuständig. Die Maßnahme wird bis Freitag umgesetzt.","أنا المسؤول. الإجراء بيتنفذ قبل الجمعة."],
   ["Leiterin","Halten Sie das im Protokoll fest.","ثبّت ده في المحضر."],
   ["Ahmed","Gern. Es wurde beschlossen, dass wir nächste Woche prüfen.","بكل سرور. اتقرر إننا نراجع الأسبوع الجاي."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تكتب قرار في محضر؟","o":["Es wurde beschlossen, dass ...","Wir beschließen mal was.","Ich habe beschlossen, dass ...","Beschluss ist gut."],"a":0},
  {"k":"fill","q":"Die Maßnahme ___ bis Freitag umgesetzt.","a":"wird","hint":"Passiv مع مفرد"},
  {"k":"fill","q":"Was steht auf der ___?","a":"Tagesordnung","hint":"جدول الأعمال"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["im","fest","Protokoll","Halten","das","Sie"],"a":"Halten Sie das im Protokoll fest"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das Protokoll wird verteilt."}
 ],
 "speak":"Ich bin zuständig. Die Maßnahme wird bis Freitag umgesetzt."
},
{
 "id":"work-5","level":"WORK","n":5,
 "de":"Präsentieren im Job","ar":"التقديم في الشغل",
 "goal":"تقدّم فكرة أو نتيجة في اجتماع، وترد على أسئلة المدير.",
 "vocab":[
  ["der Überblick","النظرة العامة","مذكر"],
  ["die Folie","الشريحة","مؤنث"],
  ["das Ergebnis","النتيجة","محايد"],
  ["erläutern","يشرح","فعل منتظم"],
  ["der Zeitplan","الجدول الزمني","مذكر"],
  ["der nächste Schritt","الخطوة الجاية","تعبير"],
  ["die Frage beantworten","يجيب على سؤال","تعبير"],
  ["kurz zusammenfassen","يلخّص باختصار","تعبير"],
  ["die Empfehlung","التوصية","مؤنث"],
  ["überzeugen","يقنع","فعل منتظم"]
 ],
 "grammar":{
  "t":"بنية التقديم",
  "b":"Zuerst gebe ich einen Überblick. · Danach erläutere ich die Ergebnisse. · Anschließend zeige ich den Zeitplan. · Abschließend gebe ich eine Empfehlung.",
  "table":{"h":["المرحلة","التعبير"],"r":[["البداية","Zuerst gebe ich einen Überblick."],["الوسط","Danach erläutere ich die Ergebnisse."],["الخطوة الجاية","Der nächste Schritt ist der Zeitplan."],["الخاتمة","Abschließend gebe ich eine Empfehlung."]]}
 },
 "dialog":{
  "t":"تقديم في اجتماع",
  "lines":[
   ["Ahmed","Zuerst gebe ich einen Überblick über das Projekt.","أول حاجة هدي نظرة عامة على المشروع."],
   ["Chef","Was ist das wichtigste Ergebnis?","أهم نتيجة إيه؟"],
   ["Ahmed","Die Kosten sinken um zehn Prozent.","التكاليف بتقل 10%."],
   ["Chef","Wie geht es weiter?","بعد كده إيه؟"],
   ["Ahmed","Der nächste Schritt ist der Zeitplan, danach die Empfehlung.","الخطوة الجاية الجدول الزمني، وبعدها التوصية."],
   ["Chef","Kurz zusammengefasst: überzeugend.","باختصار: مقنع."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه ترتيب التقديم الصح؟","o":["Überblick → Ergebnisse → Zeitplan → Empfehlung","Empfehlung → Überblick → Zeitplan","Zeitplan → Empfehlung → Ergebnisse","Ergebnisse → Empfehlung → Überblick"],"a":0},
  {"k":"fill","q":"Zuerst gebe ich einen ___ über das Projekt.","a":"Überblick","hint":"نظرة عامة"},
  {"k":"fill","q":"Danach ___ ich die Ergebnisse.","a":"erläutere","hint":"يشرح"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["der","ist","Schritt","Zeitplan","Der","nächste"],"a":"Der nächste Schritt ist der Zeitplan"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Kosten sinken um zehn Prozent."}
 ],
 "speak":"Zuerst gebe ich einen Überblick, danach erläutere ich die Ergebnisse."
}
]

WORK_LESSONS += [
{
 "id":"work-6","level":"WORK","n":6,
 "de":"Verhandeln mit Kunden","ar":"التفاوض مع العملاء",
 "goal":"تفاوض على سعر ومواعيد، وتتعامل مع اعتراض العميل.",
 "vocab":[
  ["der Kunde","العميل","مذكر"],
  ["das Angebot","العرض","محايد"],
  ["der Rabatt","الخصم","مذكر"],
  ["die Lieferzeit","مدة التسليم","مؤنث"],
  ["die Bedingung","الشرط","مؤنث"],
  ["entgegenkommen","يجي في المقابل","فعل منفصل"],
  ["der Einwand","الاعتراض","مذكر"],
  ["verbindlich","ملزم","صفة"],
  ["die Bestellung","الطلب / الأوردر","مؤنث"],
  ["sich einigen","يتفقوا","فعل انعكاسي"]
 ],
 "grammar":{
  "t":"الشرط: wenn / sofern / falls",
  "b":"Wenn Sie mehr bestellen, können wir den Preis senken. · Sofern die Lieferzeit passt, unterschreiben wir. · Falls es Probleme gibt, rufen Sie an. الفعل في الجملة التابعة بيروح الآخر.",
  "table":{"h":["الجملة","معناها"],"r":[["Wenn Sie mehr bestellen, sinkt der Preis.","لو طلبتوا أكتر السعر بيقل."],["Sofern die Lieferzeit passt, bestellen wir.","بشرط مدة التسليم تناسب، بنطلب."],["Falls es Probleme gibt, rufen Sie an.","لو فيه مشاكل، اتصلوا."]]}
 },
 "dialog":{
  "t":"تفاوض مع عميل",
  "lines":[
   ["Kunde","Ihr Angebot ist zu teuer.","عرضكم غالي."],
   ["Ahmed","Wenn Sie 100 Stück bestellen, können wir fünf Prozent Rabatt geben.","لو طلبتوا 100 قطعة، نقدر ندي 5% خصم."],
   ["Kunde","Und die Lieferzeit?","ومدة التسليم؟"],
   ["Ahmed","Sofern die Bestellung heute kommt, liefern wir in zehn Tagen.","لو الأوردر النهارده، بنسلّم في عشرة أيام."],
   ["Kunde","Das ist verbindlich?","ده ملزم؟"],
   ["Ahmed","Ja. Dann können wir uns einigen.","أيوه. كده نقدر نتفق."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصح؟","o":["Wenn Sie mehr bestellen, sinkt der Preis.","Wenn Sie mehr bestellen, der Preis sinkt.","Wenn bestellen Sie mehr, sinkt der Preis.","Wenn Sie mehr bestellen, sinken der Preis."],"a":0},
  {"k":"fill","q":"___ die Lieferzeit passt, bestellen wir.","a":"Sofern","hint":"بشرط"},
  {"k":"fill","q":"Wir können fünf Prozent ___ geben.","a":"Rabatt","hint":"خصم"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Angebot","Ihr","zu","teuer"],"a":"Ihr Angebot ist zu teuer"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Dann können wir uns einigen."}
 ],
 "speak":"Wenn Sie 100 Stück bestellen, können wir fünf Prozent Rabatt geben."
},
{
 "id":"work-7","level":"WORK","n":7,
 "de":"Small Talk mit Kollegen","ar":"الكلام العابر مع الزملاء",
 "goal":"تعمل small talk في البريك، تبني علاقة، وتسأل عن الشغل بأدب.",
 "vocab":[
  ["die Pause","البريك","مؤنث"],
  ["das Wochenende","نهاية الأسبوع","محايد"],
  ["sich unterhalten","يتكلم / يتسامر","فعل انعكاسي"],
  ["die Abteilung","القسم","مؤنث"],
  ["der Kollege","الزميل","مذكر"],
  ["nebenbei","على الهامش","ظرف"],
  ["die Stimmung","الحالة المزاجية","مؤنث"],
  ["aushelfen","يساعد","فعل منفصل"],
  ["das Projekt","المشروع","محايد"],
  ["sich freuen auf","يتطلع لـ","فعل انعكاسي + حرف"]
 ],
 "grammar":{
  "t":"أسئلة ودّية + أدوات التلطيف",
  "b":"في الكلام العابر: Wie war dein Wochenende? · Hast du am Projekt auch so viel zu tun? · Das ist ja praktisch! · Komm doch mit in die Pause.",
  "table":{"h":["الجملة","معناها"],"r":[["Wie war dein Wochenende?","نهاية أسبوعك كانت إيه؟"],["Hast du viel zu tun?","عندك شغل كتير؟"],["Komm doch mit!","تعالى معانا!"]]}
 },
 "dialog":{
  "t":"في البريك",
  "lines":[
   ["Kollege","Wie war dein Wochenende?","نهاية أسبوعك كانت إيه؟"],
   ["Ahmed","Gut, danke. Ich war mit der Familie unterwegs.","كويسة، شكرًا. كنت مع العيلة."],
   ["Kollege","Hast du am Projekt auch so viel zu tun?","عندك في المشروع شغل كتير كده؟"],
   ["Ahmed","Ja, ziemlich viel. Aber die Stimmung im Team ist gut.","أيوه كتير. بس الحالة في الفريق كويسة."],
   ["Kollege","Kannst du mir morgen kurz aushelfen?","تقدر تساعدني بكرة شوية؟"],
   ["Ahmed","Klar, komm doch einfach vorbei.","أكيد، تعالى ببساطة."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه سؤال ودّي مناسب للبريك؟","o":["Wie war dein Wochenende?","Warum bist du hier?","Was ist dein Gehalt?","Sind Sie unzufrieden?"],"a":0},
  {"k":"fill","q":"Die ___ im Team ist gut.","a":"Stimmung","hint":"الحالة المزاجية"},
  {"k":"fill","q":"Kannst du mir morgen kurz ___?","a":"aushelfen","hint":"يساعد"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["mit","doch","Komm","Pause","in","die"],"a":"Komm doch mit in die Pause"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich war mit der Familie unterwegs."}
 ],
 "speak":"Hast du am Projekt auch so viel zu tun?"
},
{
 "id":"work-8","level":"WORK","n":8,
 "de":"Feedback vom Chef","ar":"تقييم المدير",
 "goal":"تسمع نقدًا بأدب، تسأل عن تفاصيل، وتتفق على تحسين.",
 "vocab":[
  ["das Feedback","التقييم","محايد"],
  ["die Kritik","النقد","مؤنث"],
  ["sachlich","موضوعي","صفة"],
  ["die Erwartung","التوقع","مؤنث"],
  ["nachfragen","يستفسر","فعل منفصل"],
  ["der Verbesserungsvorschlag","اقتراح تحسين","مذكر"],
  ["die Vereinbarung","الاتفاق","مؤنث"],
  ["erreichen","يحقق","فعل منتظم"],
  ["die Rückmeldung geben","يعطي رد","تعبير"],
  ["der nächste Schritt","الخطوة الجاية","تعبير"]
 ],
 "grammar":{
  "t":"النقد المؤدب: wäre / könnte + dass-Satz",
  "b":"Es wäre hilfreich, wenn Sie die Termine früher bestätigen würden. · Ich könnte mir vorstellen, dass wir die Aufgaben anders verteilen. · Ich würde vorschlagen, dass wir das besprechen.",
  "table":{"h":["الجملة","معناها"],"r":[["Es wäre hilfreich, wenn Sie früher bestätigen würden.","كان هيبقى مفيد لو أكدتوا بدري."],["Ich könnte mir vorstellen, dass ...","أقدر أتخيل إن ..."],["Ich würde vorschlagen, dass ...","كنت أقترح إن ..."]]}
 },
 "dialog":{
  "t":"جلسة تقييم",
  "lines":[
   ["Chefin","Ich möchte Ihnen Feedback geben.","عايزة أديك تقييم."],
   ["Ahmed","Gern. Ich würde gern nachfragen, was genau gemeint ist.","بكل سرور. أحب أستفسر عن المقصود بالظبط."],
   ["Chefin","Die Termine wurden oft zu spät bestätigt.","المواعيد كانت بتتأكد متأخر كتير."],
   ["Ahmed","Es wäre hilfreich, wenn wir die Fristen klarer festlegen würden.","كان هيبقى مفيد لو حددنا المهل أوضح."],
   ["Chefin","Einverstanden. Ich mache einen Verbesserungsvorschlag.","موافقة. هعمل اقتراح تحسين."],
   ["Ahmed","Dann haben wir eine klare Vereinbarung.","يبقى عندنا اتفاق واضح."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه نقد مؤدب؟","o":["Es wäre hilfreich, wenn Sie früher bestätigen würden.","Sie bestätigen immer zu spät.","Das ist schlecht.","Warum machen Sie das so?"],"a":0},
  {"k":"fill","q":"Ich würde gern ___, was genau gemeint ist.","a":"nachfragen","hint":"يستفسر"},
  {"k":"fill","q":"Dann haben wir eine klare ___.","a":"Vereinbarung","hint":"الاتفاق"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Feedback","möchte","Ich","geben","Ihnen"],"a":"Ich möchte Ihnen Feedback geben"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Termine wurden zu spät bestätigt."}
 ],
 "speak":"Es wäre hilfreich, wenn wir die Fristen klarer festlegen würden."
},
{
 "id":"work-9","level":"WORK","n":9,
 "de":"Arbeitsvertrag und Rechte","ar":"عقد العمل والحقوق",
 "goal":"تفهم بنود العقد، تسأل عن حقوقك، وتتفاوض على البنود.",
 "vocab":[
  ["die Probezeit","فترة التجربة","مؤنث"],
  ["die Kündigungsfrist","مدة الإخطار","مؤنث"],
  ["der Urlaub","الإجازة","مذكر"],
  ["die Überstunden","الساعات الإضافية","جمع"],
  ["die Vergütung","المقابل المادي","مؤنث"],
  ["die Arbeitszeit","وقت العمل","مؤنث"],
  ["die Klausel","البند","مؤنث"],
  ["vereinbaren","يتفق على","فعل منتظم"],
  ["gelten","يسري","فعل شاذ"],
  ["die Betriebsvereinbarung","اتفاق الشركة","مؤنث"]
 ],
 "grammar":{
  "t":"الحقوق بصيغة müssen / dürfen / sollen",
  "b":"Die Probezeit muss klar geregelt sein. · Überstunden dürfen nur mit Zustimmung geleistet werden. · Die Kündigungsfrist soll vier Wochen betragen.",
  "table":{"h":["الجملة","معناها"],"r":[["Die Probezeit muss klar geregelt sein.","فترة التجربة لازم تكون واضحة."],["Überstunden dürfen nur mit Zustimmung geleistet werden.","الساعات الإضافية بموافقة بس."],["Die Frist soll vier Wochen betragen.","المهلة المفروض أربع أسابيع."]]}
 },
 "dialog":{
  "t":"مراجعة عقد",
  "lines":[
   ["Ahmed","Wie lange ist die Probezeit?","فترة التجربة قد إيه؟"],
   ["Personalchef","Sechs Monate, wie üblich.","ست شهور، زي المعتاد."],
   ["Ahmed","Die Kündigungsfrist muss klar geregelt sein.","مدة الإخطار لازم تكون واضحة."],
   ["Personalchef","Vier Wochen zum Monatsende.","أربع أسابيع لآخر الشهر."],
   ["Ahmed","Dürfen Überstunden ausgeglichen werden?","الساعات الإضافية بتعوّض؟"],
   ["Personalchef","Ja, durch Freizeit. Die Klausel gilt ab Juli.","أيوه، بوقت راحة. البند يسري من يوليو."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصح؟","o":["Die Probezeit muss klar geregelt sein.","Die Probezeit muss klar regeln.","Die Probezeit ist regeln müssen.","Die Probezeit regelt müssen sein."],"a":0},
  {"k":"fill","q":"Die Kündigungsfrist ___ vier Wochen betragen.","a":"soll","hint":"sollen مع المفرد"},
  {"k":"fill","q":"Überstunden dürfen nur mit ___ geleistet werden.","a":"Zustimmung","hint":"الموافقة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Probezeit","Wie","die","lange"],"a":"Wie lange ist die Probezeit"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Klausel gilt ab Juli."}
 ],
 "speak":"Die Kündigungsfrist muss klar geregelt sein."
},
{
 "id":"work-10","level":"WORK","n":10,
 "de":"Kündigung und Wechsel","ar":"الاستقالة والانتقال",
 "goal":"تكتب استقالة رسمية، تتفق على آخر يوم، وتترك انطباعًا كويس.",
 "vocab":[
  ["die Kündigung","الاستقالة","مؤنث"],
  ["kündigen","يستقيل","فعل منتظم"],
  ["die Frist einhalten","يلتزم بالمهلة","تعبير"],
  ["der letzte Arbeitstag","آخر يوم عمل","تعبير"],
  ["die Übergabe","التسليم","مؤنث"],
  ["sich bedanken","يشكر","فعل انعكاسي"],
  ["das Zeugnis","شهادة الخبرة","محايد"],
  ["der Wechsel","الانتقال","مذكر"],
  ["die Vereinbarung treffen","يتفق","تعبير"],
  ["höflich bleiben","يفضل مؤدب","تعبير"]
 ],
 "grammar":{
  "t":"صيغ الاستقالة الرسمية",
  "b":"Ich kündige hiermit meinen Arbeitsvertrag zum 30. Juni. · Ich bedanke mich für die Zusammenarbeit. · Bitte stellen Sie mir ein Zeugnis aus.",
  "table":{"h":["الجملة","معناها"],"r":[["Ich kündige hiermit zum 30. Juni.","أستقيل بموجب ده من 30 يونيو."],["Ich bedanke mich für die Zusammenarbeit.","بشكركم على التعاون."],["Bitte stellen Sie mir ein Zeugnis aus.","لو سمحت اعملوا لي شهادة خبرة."]]}
 },
 "dialog":{
  "t":"تقديم الاستقالة",
  "lines":[
   ["Ahmed","Ich möchte meinen Vertrag zum 30. Juni kündigen.","عايز أستقيل من 30 يونيو."],
   ["Chefin","Schade. Halten Sie die Frist ein?","خسارة. هتلتزم بالمهلة؟"],
   ["Ahmed","Ja, vier Wochen. Mein letzter Arbeitstag ist der 30. Juni.","أيوه، أربع أسابيع. آخر يوم 30 يونيو."],
   ["Chefin","Wie machen wir die Übergabe?","التسليم نعمله إزاي؟"],
   ["Ahmed","Ich schreibe eine Liste und bedanke mich für die Zusammenarbeit.","هكتب قايمة وبشكركم على التعاون."],
   ["Chefin","Danke. Sie bekommen ein gutes Zeugnis.","شكرًا. هتاخد شهادة خبرة كويسة."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصيغة الرسمية للاستقالة؟","o":["Ich kündige hiermit meinen Arbeitsvertrag zum 30. Juni.","Ich will weg.","Ich gehe morgen nicht mehr.","Kündigung!"],"a":0},
  {"k":"fill","q":"Ich ___ mich für die Zusammenarbeit.","a":"bedanke","hint":"يشكر"},
  {"k":"fill","q":"Mein letzter ___ ist der 30. Juni.","a":"Arbeitstag","hint":"يوم العمل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","Halten","Frist","Sie","ein"],"a":"Halten Sie die Frist ein"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Bitte stellen Sie mir ein Zeugnis aus."}
 ],
 "speak":"Ich kündige hiermit meinen Arbeitsvertrag zum 30. Juni."
}
]

TRACKS = [
 {"id":"work","name":"ألماني الشغل","desc":"مقابلات، إيميلات، اجتماعات، تفاوض، عقد واستقالة","lessons":WORK_LESSONS}
]

MED_LESSONS = [
{
 "id":"med-1","level":"MED","n":1,
 "de":"Einen Arzttermin vereinbaren","ar":"حجز ميعاد عند الدكتور",
 "goal":"تحجز ميعاد عند الدكتور، تشرح سبب الزيارة، وتفهم المواعيد.",
 "vocab":[
  ["der Arzttermin","ميعاد الدكتور","مذكر"],
  ["die Praxis","العيادة","مؤنث"],
  ["die Sprechstunde","وقت الاستشارة","مؤنث"],
  ["der Hausarzt","طبيب الأسرة","مذكر"],
  ["dringend","عاجل","صفة"],
  ["der Rückruf","معاودة الاتصال","مذكر"],
  ["die Versicherungskarte","كارت التأمين","مؤنث"],
  ["vereinbaren","يتفق على / يحجز","فعل منتظم"],
  ["frei haben","يكون عنده مكان","Ich habe morgen frei."],
  ["die Beschwerden","الأعراض / الشكوى","جمع"]
 ],
 "grammar":{
  "t":"حجز مؤدب: könnte / würde + زمن",
  "b":"Könnte ich einen Termin für morgen bekommen? · Ich würde gern einen Termin vereinbaren. · Hätten Sie am Montag um zehn Uhr Zeit?",
  "table":{"h":["الجملة","معناها"],"r":[["Könnte ich einen Termin bekommen?","ممكن آخد ميعاد؟"],["Ich würde gern einen Termin vereinbaren.","كنت عايز أحجز ميعاد."],["Hätten Sie am Montag Zeit?","عندكم وقت الاتنين؟"]]}
 },
 "dialog":{
  "t":"مكالمة العيادة",
  "lines":[
   ["Ahmed","Guten Tag. Ich möchte einen Termin vereinbaren.","نهارك سعيد. عايز أحجز ميعاد."],
   ["Praxis","Gern. Was sind Ihre Beschwerden?","بكل سرور. الأعراض إيه؟"],
   ["Ahmed","Ich habe seit drei Tagen Husten und Fieber.","عندي كحة وحرارة من تلات أيام."],
   ["Praxis","Das ist dringend. Haben Sie morgen um neun Uhr Zeit?","ده عاجل. عندك وقت بكرة الساعة 9؟"],
   ["Ahmed","Ja. Brauchen Sie meine Versicherungskarte?","أيوه. محتاجين كارت التأمين؟"],
   ["Praxis","Ja, bitte mitbringen. Die Sprechstunde beginnt um neun.","أيوه، هاته معاك. الاستشارة بتبدأ 9."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصيغة المؤدبة لحجز ميعاد؟","o":["Könnte ich einen Termin bekommen?","Gib mir einen Termin.","Ich will einen Termin jetzt.","Termin!"],"a":0},
  {"k":"fill","q":"Ich möchte einen Termin ___.","a":"vereinbaren","hint":"يحجز"},
  {"k":"fill","q":"Ich habe seit drei Tagen ___.","a":"Husten","hint":"كحة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","Zeit","Haben","morgen"],"a":"Haben Sie morgen Zeit"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Was sind Ihre Beschwerden?"}
 ],
 "speak":"Ich möchte einen Termin vereinbaren, ich habe seit drei Tagen Fieber."
},
{
 "id":"med-2","level":"MED","n":2,
 "de":"Symptome beschreiben","ar":"وصف الأعراض",
 "goal":"توصف وجعك بدقة: فين، من إمتى، وقوّته قد إيه.",
 "vocab":[
  ["der Schmerz","الألم","مذكر"],
  ["die Stelle","المكان","مؤنث"],
  ["stechend","واخز / ناخز","صفة"],
  ["dumpf","مكتوم / خفيف","صفة"],
  ["die Übelkeit","الغثيان","مؤنث"],
  ["der Schwindel","الدوخة","مذكر"],
  ["chronisch","مزمن","صفة"],
  ["die Allergie","الحساسية","مؤنث"],
  ["messen","يقيس","فعل منتظم"],
  ["der Blutdruck","ضغط الدم","مذكر"]
 ],
 "grammar":{
  "t":"وصف الألم: es tut weh / ich habe",
  "b":"Der Schmerz ist stechend. · Es tut hier weh, besonders beim Atmen. · Ich habe Übelkeit und Schwindel. · Der Schmerz strahlt in den Arm aus.",
  "table":{"h":["الجملة","معناها"],"r":[["Der Schmerz ist stechend.","الألم ناخز."],["Es tut beim Atmen weh.","بيوجع عند التنفس."],["Ich habe Übelkeit.","عندي غثيان."]]}
 },
 "dialog":{
  "t":"في العيادة",
  "lines":[
   ["Ärztin","Wo genau tut es weh?","بيوجعك فين بالظبط؟"],
   ["Ahmed","Hier links, und der Schmerz ist stechend.","هنا شمال، والألم ناخز."],
   ["Ärztin","Seit wann? Strahlt er aus?","من إمتى؟ وبيمتد؟"],
   ["Ahmed","Seit zwei Tagen. Ja, in den Arm.","من يومين. أيوه، للدراع."],
   ["Ärztin","Haben Sie Übelkeit oder Schwindel?","عندك غثيان أو دوخة؟"],
   ["Ahmed","Etwas Schwindel. Ich habe auch eine Allergie.","شوية دوخة. وعندي حساسية كمان."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تصف ألم ناخز؟","o":["Der Schmerz ist stechend.","Der Schmerz ist gut.","Der Schmerz ist neu.","Der Schmerz ist klein."],"a":0},
  {"k":"fill","q":"Es tut beim ___ weh.","a":"Atmen","hint":"التنفس"},
  {"k":"fill","q":"Ich habe ___ und Schwindel.","a":"Übelkeit","hint":"غثيان"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["weh","tut","Wo","es"],"a":"Wo tut es weh"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Schmerz strahlt in den Arm aus."}
 ],
 "speak":"Der Schmerz ist stechend und strahlt in den Arm aus."
},
{
 "id":"med-3","level":"MED","n":3,
 "de":"Beim Hausarzt","ar":"عند طبيب الأسرة",
 "goal":"تفهم تعليمات الدكتور، تسأل عن الدوا، وتاخد إجازة مرضية.",
 "vocab":[
  ["die Untersuchung","الفحص","مؤنث"],
  ["verschreiben","يكتب (دوا)","فعل منتظم"],
  ["die Tablette","القرص","مؤنث"],
  ["die Dosierung","الجرعة","مؤنث"],
  ["die Krankschreibung","الإجازة المرضية","مؤنث"],
  ["die Nebenwirkung","الأثر الجانبي","مؤنث"],
  ["dreimal täglich","تلات مرات يوميًا","تعبير"],
  ["der Befund","النتيجة","مذكر"],
  ["sich ausruhen","يرتاح","فعل انعكاسي منفصل"],
  ["die Überweisung","التحويل","مؤنث"]
 ],
 "grammar":{
  "t":"تعليمات الطبيب: sollen / müssen / Imperativ",
  "b":"Sie sollen die Tabletten dreimal täglich nehmen. · Sie müssen sich ausruhen. · Nehmen Sie das nach dem Essen.",
  "table":{"h":["الجملة","معناها"],"r":[["Sie sollen die Tabletten nehmen.","لازم تاخد الأقراص."],["Sie müssen sich ausruhen.","لازم ترتاح."],["Nehmen Sie das nach dem Essen.","خده بعد الأكل."]]}
 },
 "dialog":{
  "t":"بعد الفحص",
  "lines":[
   ["Arzt","Die Untersuchung ist fertig. Der Befund ist nicht schlimm.","الفحص خلص. النتيجة مش خطيرة."],
   ["Ahmed","Brauche ich ein Medikament?","محتاج دوا؟"],
   ["Arzt","Ja, ich verschreibe Ihnen Tabletten. Dreimal täglich.","أيوه، هكتبلك أقراص. تلات مرات يوميًا."],
   ["Ahmed","Hat das Nebenwirkungen?","فيه أثار جانبية؟"],
   ["Arzt","Müdigkeit. Sie sollen sich zwei Tage ausruhen.","نعاس. لازم ترتاح يومين."],
   ["Ahmed","Bekomme ich eine Krankschreibung?","هاخد إجازة مرضية؟"]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تقول «تلات مرات يوميًا»؟","o":["dreimal täglich","drei Tag täglich","täglich drei Mal pro Tag immer","dreimal Tag"],"a":0},
  {"k":"fill","q":"Ich ___ Ihnen Tabletten.","a":"verschreibe","hint":"يكتب دوا"},
  {"k":"fill","q":"Sie müssen sich zwei Tage ___.","a":"ausruhen","hint":"يرتاح"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Nebenwirkungen","Hat","das"],"a":"Hat das Nebenwirkungen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Nehmen Sie das nach dem Essen."}
 ],
 "speak":"Ich verschreibe Ihnen Tabletten, dreimal täglich."
},
{
 "id":"med-4","level":"MED","n":4,
 "de":"In der Apotheke","ar":"في الصيدلية",
 "goal":"تشتري دوا، تسأل عن البديل، وتفهم الجرعة.",
 "vocab":[
  ["die Apotheke","الصيدلية","مؤنث"],
  ["das Rezept","الروشتة","محايد"],
  ["rezeptfrei","بدون روشتة","صفة"],
  ["das Medikament","الدوا","محايد"],
  ["die Salbe","المرهم","مؤنث"],
  ["der Hustensaft","شراب الكحة","مذكر"],
  ["die Packung","العلبة","مؤنث"],
  ["die Nebenwirkung","الأثر الجانبي","مؤنث"],
  ["das Generikum","الدوا البديل","محايد"],
  ["einnehmen","يتناول","فعل منفصل"]
 ],
 "grammar":{
  "t":"طلب دوا في الصيدلية",
  "b":"Ich brauche etwas gegen Husten. · Haben Sie das auch rezeptfrei? · Gibt es ein günstigeres Generikum? · Wie oft soll ich es einnehmen?",
  "table":{"h":["الجملة","معناها"],"r":[["Ich brauche etwas gegen Husten.","محتاج حاجة للكحة."],["Gibt es ein Generikum?","فيه بديل أرخص؟"],["Wie oft soll ich es einnehmen?","آخده كام مرة؟"]]}
 },
 "dialog":{
  "t":"في الصيدلية",
  "lines":[
   ["Ahmed","Guten Tag. Ich brauche etwas gegen Husten.","نهارك سعيد. محتاج حاجة للكحة."],
   ["Apothekerin","Haben Sie ein Rezept?","معاك روشتة؟"],
   ["Ahmed","Nein. Gibt es etwas Rezeptfreies?","لأ. فيه حاجة بدون روشتة؟"],
   ["Apothekerin","Ja, dieser Hustensaft. Dreimal täglich ein Löffel.","أيوه، شراب الكحة ده. تلات ملاعق يوميًا."],
   ["Ahmed","Gibt es ein günstigeres Generikum?","فيه بديل أرخص؟"],
   ["Apothekerin","Ja, gleiche Wirkung, eine Packung weniger.","أيوه، نفس التأثير، علبة أقل."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى rezeptfrei؟","o":["بدون روشتة","بروشتة","غالي","ممنوع"],"a":0},
  {"k":"fill","q":"Ich brauche etwas ___ Husten.","a":"gegen","hint":"ضد"},
  {"k":"fill","q":"Wie oft soll ich es ___?","a":"einnehmen","hint":"يتناول"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","Rezept","Haben","ein"],"a":"Haben Sie ein Rezept"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Dreimal täglich ein Löffel."}
 ],
 "speak":"Ich brauche etwas gegen Husten, bitte rezeptfrei."
},
{
 "id":"med-5","level":"MED","n":5,
 "de":"Im Krankenhaus","ar":"في المستشفى",
 "goal":"تتعامل مع الاستقبال، تفهم الإجراءات، وتسأل عن الزيارة.",
 "vocab":[
  ["die Aufnahme","الاستقبال / الدخول","مؤنث"],
  ["die Station","القسم","مؤنث"],
  ["das Zimmer","الأوضة","محايد"],
  ["die Besuchszeit","وقت الزيارة","مؤنث"],
  ["die OP","العملية","مؤنث"],
  ["nüchtern sein","يكون صايم","Sie müssen nüchtern sein."],
  ["der Arztbrief","تقرير الطبيب","مذكر"],
  ["die Entlassung","الخروج","مؤنث"],
  ["begleiten","يرافق","فعل منتظم"],
  ["die Klingel","الجرس","مؤنث"]
 ],
 "grammar":{
  "t":"تعليمات قبل العملية",
  "b":"Sie müssen ab Mitternacht nüchtern sein. · Bitte bringen Sie den Arztbrief mit. · Die OP ist morgen früh. · Sie dürfen danach nicht allein nach Hause gehen.",
  "table":{"h":["الجملة","معناها"],"r":[["Sie müssen nüchtern sein.","لازم تكون صايم."],["Die OP ist morgen früh.","العملية بكرة الصبح."],["Sie dürfen nicht allein gehen.","مينفعش تمشي لوحدك."]]}
 },
 "dialog":{
  "t":"في الاستقبال",
  "lines":[
   ["Ahmed","Guten Tag. Ich komme zur Aufnahme.","نهارك سعيد. جاي للاستقبال."],
   ["Mitarbeiterin","Ihre Station ist 3B, Zimmer 12.","قسمك 3B، أوضة 12."],
   ["Ahmed","Wann ist die OP?","العملية إمتى؟"],
   ["Mitarbeiterin","Morgen um acht. Sie müssen ab Mitternacht nüchtern sein.","بكرة الساعة 8. لازم تكون صايم من نص الليل."],
   ["Ahmed","Und die Besuchszeit?","ووقت الزيارة؟"],
   ["Mitarbeiterin","Von 15 bis 18 Uhr. Bringen Sie den Arztbrief mit.","من 3 لـ6. هات تقرير الطبيب معاك."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى nüchtern sein قبل العملية؟","o":["يكون صايم","يكون شبعان","يكون نايم","يكون لابس"],"a":0},
  {"k":"fill","q":"Sie müssen ab Mitternacht ___ sein.","a":"nüchtern","hint":"صايم"},
  {"k":"fill","q":"Wann ist die ___?","a":"OP","hint":"العملية"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Station","Meine","3B"],"a":"Meine Station ist 3B"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Besuchszeit ist von 15 bis 18 Uhr."}
 ],
 "speak":"Ich komme zur Aufnahme. Wann ist die OP?"
}
]

MED_LESSONS += [
{
 "id":"med-6","level":"MED","n":6,
 "de":"Facharzt und Überweisung","ar":"الدكتور المتخصص والتحويل",
 "goal":"تاخد تحويل لمتخصص، تحجز عنده، وتشرح ملفك الطبي.",
 "vocab":[
  ["der Facharzt","الطبيب المتخصص","مذكر"],
  ["die Überweisung","التحويل","مؤنث"],
  ["die Wartezeit","وقت الانتظار","مؤنث"],
  ["der Befund","النتيجة","مذكر"],
  ["die Vorerkrankung","مرض سابق","مؤنث"],
  ["die Untersuchung","الفحص","مؤنث"],
  ["der Termin beim Spezialisten","ميعاد عند المتخصص","تعبير"],
  ["weiterbehandeln","يكمل العلاج","فعل منفصل"],
  ["die Unterlagen","الأوراق","جمع"],
  ["empfehlen","ينصح / يوصي","فعل شاذ: du empfiehlst"]
 ],
 "grammar":{
  "t":"التحويل والتوصية",
  "b":"Ich überweise Sie an einen Kardiologen. · Mein Hausarzt hat mir empfohlen, einen Facharzt zu besuchen. · Bringen Sie die Unterlagen mit.",
  "table":{"h":["الجملة","معناها"],"r":[["Ich überweise Sie an einen Facharzt.","بحوّلك لمتخصص."],["Mein Hausarzt hat es empfohlen.","طبيب الأسرة وصّى بيه."],["Bringen Sie die Unterlagen mit.","هات الأوراق معاك."]]}
 },
 "dialog":{
  "t":"عند المتخصص",
  "lines":[
   ["Ahmed","Guten Tag. Ich habe eine Überweisung von meinem Hausarzt.","نهارك سعيد. معايا تحويل من طبيب الأسرة."],
   ["Praxis","Welche Vorerkrankungen haben Sie?","عندك أمراض سابقة؟"],
   ["Ahmed","Bluthochdruck seit zwei Jahren.","ضغط عالي من سنتين."],
   ["Praxis","Haben Sie die alten Befunde dabei?","معاك النتايج القديمة؟"],
   ["Ahmed","Ja. Mein Hausarzt hat empfohlen, einen Facharzt zu besuchen.","أيوه. طبيب الأسرة وصّى بزيارة متخصص."],
   ["Praxis","Gut. Die Wartezeit ist etwa 20 Minuten.","تمام. الانتظار حوالي 20 دقيقة."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تقول إن الدكتور حوّلك لمتخصص؟","o":["Ich habe eine Überweisung zum Facharzt.","Ich habe ein Rezept zum Facharzt.","Ich habe einen Termin im Krankenhaus immer.","Ich gehe ohne Papier."],"a":0},
  {"k":"fill","q":"Mein Hausarzt hat mir ___, einen Facharzt zu besuchen.","a":"empfohlen","hint":"Partizip II من empfehlen"},
  {"k":"fill","q":"Ich habe Bluthochdruck ___ zwei Jahren.","a":"seit","hint":"من + Dativ"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","Haben","Unterlagen","Sie"],"a":"Haben Sie die Unterlagen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Wartezeit ist etwa 20 Minuten."}
 ],
 "speak":"Ich habe eine Überweisung von meinem Hausarzt zum Facharzt."
},
{
 "id":"med-7","level":"MED","n":7,
 "de":"Krankenversicherung","ar":"التأمين الصحي",
 "goal":"تفهم تغطية التأمين، تسأل عن التكاليف، وتقدّم طلب استرداد.",
 "vocab":[
  ["die Krankenversicherung","التأمين الصحي","مؤنث"],
  ["die Leistung","الخدمة المشمولة","مؤنث"],
  ["die Zuzahlung","الدفع الإضافي","مؤنث"],
  ["der Antrag","الطلب","مذكر"],
  ["erstatten","يرد / يعوّض","فعل منتظم"],
  ["die Bescheinigung","الشهادة / الإثبات","مؤنث"],
  ["gesetzlich versichert","مؤمَّن حكومي","صفة"],
  ["privat versichert","مؤمَّن خاص","صفة"],
  ["die Frist","المهلة","مؤنث"],
  ["die Deckung","التغطية","مؤنث"]
 ],
 "grammar":{
  "t":"التغطية بصيغة werden + Partizip",
  "b":"Die Kosten werden übernommen. · Die Behandlung wird teilweise erstattet. · Der Antrag muss innerhalb von vier Wochen gestellt werden.",
  "table":{"h":["الجملة","معناها"],"r":[["Die Kosten werden übernommen.","التكاليف بتتغطى."],["Die Behandlung wird erstattet.","العلاج بيترد."],["Der Antrag muss gestellt werden.","الطلب لازم يتقدّم."]]}
 },
 "dialog":{
  "t":"مكالمة مع التأمين",
  "lines":[
   ["Ahmed","Guten Tag. Wird diese Behandlung übernommen?","نهارك سعيد. العلاج ده بيتغطى؟"],
   ["Kasse","Sind Sie gesetzlich versichert?","حضرتك مؤمَّن حكومي؟"],
   ["Ahmed","Ja. Gibt es eine Zuzahlung?","أيوه. فيه دفع إضافي؟"],
   ["Kasse","Zehn Euro pro Quartal. Die Kosten werden teilweise erstattet.","عشرة يورو كل تلات شهور. التكاليف بتترد جزئيًا."],
   ["Ahmed","Welche Frist gilt für den Antrag?","إيه مهلة الطلب؟"],
   ["Kasse","Vier Wochen. Die Bescheinigung muss beiliegen.","أربع أسابيع. لازم الشهادة تكون مرفقة."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى «Die Kosten werden übernommen»؟","o":["التكاليف بتتغطى","التكاليف بتزيد","التكاليف ممنوعة","التكاليف مش معروفة"],"a":0},
  {"k":"fill","q":"Die Behandlung wird teilweise ___.","a":"erstattet","hint":"Partizip II من erstatten"},
  {"k":"fill","q":"Welche ___ gilt für den Antrag?","a":"Frist","hint":"المهلة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","versichert","Sind","gesetzlich"],"a":"Sind Sie gesetzlich versichert"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Es gibt eine Zuzahlung von zehn Euro."}
 ],
 "speak":"Die Kosten werden übernommen, aber es gibt eine Zuzahlung."
},
{
 "id":"med-8","level":"MED","n":8,
 "de":"Notfall und 112","ar":"الطوارئ و112",
 "goal":"تتعامل مع حالة طارئة، تطلب الإسعاف، وتشرح الحالة بسرعة.",
 "vocab":[
  ["der Notfall","الحالة الطارئة","مذكر"],
  ["der Notruf","مكالمة الطوارئ","مذكر"],
  ["der Krankenwagen","عربية الإسعاف","مذكر"],
  ["die Adresse","العنوان","مؤنث"],
  ["bewusstlos","فاقد الوعي","صفة"],
  ["die Blutung","النزيف","مؤنث"],
  ["atmen","يتنفس","فعل منتظم"],
  ["sich verletzen","يتأذى","فعل انعكاسي"],
  ["die Erste Hilfe","الإسعافات الأولية","مؤنث"],
  ["sofort","فورًا","ظرف"]
 ],
 "grammar":{
  "t":"مكالمة طوارئ: جمل قصيرة وأوامر",
  "b":"Notruf 112: Wo ist es passiert? · Was ist passiert? · Wie viele Verletzte? · Bleiben Sie am Telefon! · Atmet die Person?",
  "table":{"h":["السؤال","المعنى"],"r":[["Wo ist es passiert?","حصل فين؟"],["Was ist passiert?","حصل إيه؟"],["Atmet die Person?","بيتنفس؟"],["Bleiben Sie am Telefon!","خليك على الخط!"]]}
 },
 "dialog":{
  "t":"مكالمة طوارئ",
  "lines":[
   ["Notruf","Notruf 112. Was ist passiert?","الطوارئ 112. حصل إيه؟"],
   ["Ahmed","Ein Mann ist auf der Straße bewusstlos.","فيه راجل فاقد الوعي في الشارع."],
   ["Notruf","Wo genau? Wie ist die Adresse?","فين بالظبط؟ العنوان إيه؟"],
   ["Ahmed","Bahnhofstraße 12, vor der Apotheke.","شارع المحطة 12، قدام الصيدلية."],
   ["Notruf","Atmet er? Gibt es eine Blutung?","بيتنفس؟ فيه نزيف؟"],
   ["Ahmed","Ja, er atmet. Er blutet am Kopf.","أيوه بيتنفس. فيه نزيف في راسه."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه رقم الطوارئ في ألمانيا؟","o":["112","911","110","999"],"a":0},
  {"k":"fill","q":"Ein Mann ist auf der Straße ___.","a":"bewusstlos","hint":"فاقد الوعي"},
  {"k":"fill","q":"Gibt es eine ___?","a":"Blutung","hint":"نزيف"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","passiert","Was"],"a":"Was ist passiert"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Bleiben Sie am Telefon!"}
 ],
 "speak":"Ein Mann ist bewusstlos. Wir brauchen einen Krankenwagen."
},
{
 "id":"med-9","level":"MED","n":9,
 "de":"Kinderarzt und Familie","ar":"دكتور الأطفال والعيلة",
 "goal":"تتعامل مع دكتور الأطفال، تفهم التطعيمات، وتوصف حالة الطفل.",
 "vocab":[
  ["der Kinderarzt","دكتور الأطفال","مذكر"],
  ["das Kind","الطفل","محايد"],
  ["die Impfung","التطعيم","مؤنث"],
  ["das Fieber messen","يقيس الحرارة","تعبير"],
  ["der Ausschlag","الطفح الجلدي","مذكر"],
  ["die Untersuchung","الفحص","مؤنث"],
  ["das Gewicht","الوزن","محايد"],
  ["weinen","يعيط","فعل منتظم"],
  ["die Windel","الحفاضة","مؤنث"],
  ["die Vorsorge","الفحص الوقائي","مؤنث"]
 ],
 "grammar":{
  "t":"وصف حالة الطفل",
  "b":"Mein Sohn hat seit gestern Fieber. · Er weint viel und isst wenig. · Er hat einen Ausschlag am Arm. · Wann ist die nächste Impfung?",
  "table":{"h":["الجملة","معناها"],"r":[["Mein Sohn hat seit gestern Fieber.","ابني عنده حرارة من امبارح."],["Er isst wenig.","بيأكل قليل."],["Wann ist die nächste Impfung?","التطعيم الجاي إمتى؟"]]}
 },
 "dialog":{
  "t":"عند دكتور الأطفال",
  "lines":[
   ["Ärztin","Was fehlt dem Kind?","الطفل عنده إيه؟"],
   ["Ahmed","Mein Sohn hat seit gestern Fieber und einen Ausschlag.","ابني عنده حرارة من امبارح وطفح جلدي."],
   ["Ärztin","Isst und trinkt er normal?","بيأكل ويشرب طبيعي؟"],
   ["Ahmed","Er isst wenig und weint viel.","بيأكل قليل وبعيّط كتير."],
   ["Ärztin","Wir messen das Fieber und wiegen ihn.","هنقيس الحرارة ونزنه."],
   ["Ahmed","Wann ist die nächste Impfung?","التطعيم الجاي إمتى؟"]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تقول إن الطفل عنده طفح جلدي؟","o":["Er hat einen Ausschlag.","Er hat ein Fieber.","Er hat eine Impfung.","Er hat ein Gewicht."],"a":0},
  {"k":"fill","q":"Mein Sohn hat ___ gestern Fieber.","a":"seit","hint":"من + Dativ"},
  {"k":"fill","q":"Wann ist die nächste ___?","a":"Impfung","hint":"التطعيم"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["viel","weint","Er"],"a":"Er weint viel"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wir messen das Fieber."}
 ],
 "speak":"Mein Sohn hat seit gestern Fieber und einen Ausschlag."
},
{
 "id":"med-10","level":"MED","n":10,
 "de":"Entlassung und Reha","ar":"الخروج والتأهيل",
 "goal":"تفهم تعليمات الخروج، ترتّب التأهيل، وتتابع مع الدكتور.",
 "vocab":[
  ["die Entlassung","الخروج من المستشفى","مؤنث"],
  ["der Entlassungsbrief","خطاب الخروج","مذكر"],
  ["die Reha","التأهيل","مؤنث"],
  ["die Nachsorge","المتابعة","مؤنث"],
  ["die Kontrolle","المراجعة","مؤنث"],
  ["sich schonen","يريح نفسه","فعل انعكاسي"],
  ["die Medikamente weiternehmen","يكمل الدوا","تعبير"],
  ["der Verband","الرباط","مذكر"],
  ["die Bewegung","الحركة","مؤنث"],
  ["die Genehmigung","الموافقة","مؤنث"]
 ],
 "grammar":{
  "t":"تعليمات بعد الخروج",
  "b":"Sie sollen sich zwei Wochen schonen. · Sie müssen die Medikamente weiternehmen. · Die Kontrolle ist in zehn Tagen. · Für die Reha brauchen Sie eine Genehmigung.",
  "table":{"h":["الجملة","معناها"],"r":[["Sie sollen sich schonen.","لازم ترتاح."],["Die Kontrolle ist in zehn Tagen.","المراجعة بعد عشرة أيام."],["Sie brauchen eine Genehmigung.","محتاج موافقة."]]}
 },
 "dialog":{
  "t":"يوم الخروج",
  "lines":[
   ["Arzt","Sie werden morgen entlassen.","هتخرج بكرة."],
   ["Ahmed","Was muss ich beachten?","أهتم بإيه؟"],
   ["Arzt","Sie sollen sich zwei Wochen schonen und die Medikamente weiternehmen.","لازم ترتاح أسبوعين وتكمل الدوا."],
   ["Ahmed","Und die Kontrolle?","والمراجعة؟"],
   ["Arzt","In zehn Tagen. Für die Reha brauchen Sie eine Genehmigung.","بعد عشرة أيام. للتأهيل محتاج موافقة."],
   ["Ahmed","Bekomme ich den Entlassungsbrief?","هاخد خطاب الخروج؟"]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى «sich schonen»؟","o":["يريح نفسه","يمشي كتير","يشرب دوا","ينام قليل"],"a":0},
  {"k":"fill","q":"Die Kontrolle ist ___ zehn Tagen.","a":"in","hint":"بعد مدة"},
  {"k":"fill","q":"Für die Reha brauchen Sie eine ___.","a":"Genehmigung","hint":"الموافقة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["morgen","entlassen","Sie","werden"],"a":"Sie werden morgen entlassen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Nehmen Sie die Medikamente weiter."}
 ],
 "speak":"Ich soll mich zwei Wochen schonen und die Medikamente weiternehmen."
}
]

TRACKS.append({"id":"med","name":"ألماني طبي","desc":"مواعيد، أعراض، صيدلية، مستشفى وتأمين صحي","lessons":MED_LESSONS})

GOV_LESSONS = [
{
 "id":"gov-1","level":"GOV","n":1,
 "de":"Die Anmeldung im Bürgeramt","ar":"تسجيل العنوان في مكتب المدينة",
 "goal":"تسجل عنوانك بعد ما تسكن، تجهز الأوراق، وتفهم الميعاد والمهلة.",
 "vocab":[
  ["die Anmeldung","تسجيل العنوان","مؤنث"],
  ["das Bürgeramt","مكتب شئون المدينة","محايد"],
  ["der Personalausweis","بطاقة الهوية","مذكر"],
  ["der Reisepass","جواز السفر","مذكر"],
  ["der Mietvertrag","عقد الإيجار","مذكر"],
  ["die Wohnungsgeberbestätigung","إقرار مالك الشقة بالسكن","مؤنث"],
  ["die Meldebescheinigung","شهادة السكن","مؤنث"],
  ["sich anmelden","يسجل نفسه","فعل انعكاسي"],
  ["die Frist","المهلة","مؤنث"],
  ["ummelden","يغيّر محل السكن","فعل منفصل"]
 ],
 "grammar":{
  "t":"sich anmelden + حروف الجر: bei / in",
  "b":"Ich möchte mich anmelden. · Ich melde mich beim Bürgeramt an. · Ich wohne in der Hauptstraße.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich möchte mich anmelden.","عايز أسجل نفسي."],
   ["Ich melde mich beim Bürgeramt an.","بسجل نفسي في مكتب المدينة."],
   ["Ich wohne seit dem ersten Mai in Berlin.","ساكن في برلين من أول مايو."]
  ]}
 },
 "dialog":{"t":"في مكتب المدينة","lines":[
  ["Ahmed","Guten Tag, ich möchte mich anmelden.","نهارك سعيد، عايز أسجل نفسي."],
  ["Beamte","Haben Sie einen Termin?","عندك ميعاد؟"],
  ["Ahmed","Ja, um zehn Uhr. Hier sind meine Unterlagen.","أيوه، الساعة ١٠. الأوراق معايا."],
  ["Beamte","Der Mietvertrag und die Wohnungsgeberbestätigung fehlen noch.","ناقص عقد الإيجار وإقرار مالك الشقة."],
  ["Ahmed","Ich habe sie dabei. Brauche ich auch den Pass?","معايا. محتاج الجواز كمان؟"],
  ["Beamte","Ja, den Pass. Und die Anmeldung unterschreiben Sie hier.","أيوه الجواز. ووقّع التسجيل هنا."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه الورقة اللي بيديها مالك الشقة للمستأجر؟","o":["die Wohnungsgeberbestätigung","die Meldebescheinigung","der Personalausweis","die Steuer-ID"],"a":0},
  {"k":"fill","q":"Ich möchte mich beim Bürgeramt ___.","a":"anmelden","hint":"يسجل"},
  {"k":"fill","q":"Die ___ für die Anmeldung ist zwei Wochen.","a":"Frist","hint":"المهلة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["mich","beim","Ich","an","Bürgeramt","melde"],"a":"Ich melde mich beim Bürgeramt an"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich möchte mich anmelden."}
 ],
 "speak":"Ich möchte mich beim Bürgeramt anmelden und habe alle Unterlagen dabei."
},
{
 "id":"gov-2","level":"GOV","n":2,
 "de":"Termine bei der Behörde","ar":"مواعيد الدوائر والمستندات",
 "goal":"تحجز ميعاد في دائرة حكومية، تملا الاستمارة، وتفهم المستندات المطلوبة.",
 "vocab":[
  ["die Behörde","الدائرة الحكومية","مؤنث"],
  ["der Termin","الميعاد","مذكر"],
  ["die Wartezeit","مدة الانتظار","مؤنث"],
  ["die Unterlagen","المستندات","جمع"],
  ["das Formular","الاستمارة","محايد"],
  ["ausfüllen","يملأ","فعل منفصل"],
  ["der Schalter","الشباك","مذكر"],
  ["die Öffnungszeiten","مواعيد العمل","جمع"],
  ["die Bestätigung","الإيصال / التأكيد","مؤنث"],
  ["mitbringen","يجيب معاه","فعل منفصل"]
 ],
 "grammar":{
  "t":"المبني للمجهول في الأوراق الرسمية: werden + Partizip II",
  "b":"Das Formular wird am Schalter ausgefüllt. · Die Unterlagen werden geprüft. · Der Termin wurde bestätigt.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Das Formular wird ausgefüllt.","الاستمارة بتتملا."],
   ["Die Unterlagen werden geprüft.","المستندات بتتراجع."],
   ["Der Termin wurde bestätigt.","الميعاد اتأكد."]
  ]}
 },
 "dialog":{"t":"عند شباك الدائرة","lines":[
  ["Ahmed","Guten Morgen, ich habe einen Termin um halb neun.","صباح الخير، عندي ميعاد ٨:٣٠."],
  ["Beamte","Ihre Nummer, bitte. Nehmen Sie im Wartebereich Platz.","رقمك لو سمحت. اقعد في مكان الانتظار."],
  ["Ahmed","Wie lange dauert die Wartezeit heute?","الانتظار بياخد قد إيه النهاردة؟"],
  ["Beamte","Etwa zwanzig Minuten. Füllen Sie bitte dieses Formular aus.","حوالي ٢٠ دقيقة. املا الاستمارة دي."],
  ["Ahmed","Muss ich die Unterlagen im Original mitbringen?","لازم أجيب المستندات الأصلية؟"],
  ["Beamte","Original und Kopie. Die Bestätigung bekommen Sie am Schalter drei.","الأصل والصورة. الإيصال هتاخده على الشباك ٣."]
 ]},
 "ex":[
  {"k":"mcq","q":"إزاي تقول إن الاستمارة بتتملا في المكتب؟","o":["Das Formular wird im Büro ausgefüllt.","Das Formular füllt im Büro.","Das Formular ist im Büro füllen.","Das Formular im Büro ausfüllen."],"a":0},
  {"k":"fill","q":"Bitte füllen Sie das ___ aus.","a":"Formular","hint":"الاستمارة"},
  {"k":"fill","q":"Die Unterlagen ___ geprüft.","a":"werden","hint":"بيتراجعوا"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","bitte","Platz","Nehmen","im","Wartebereich"],"a":"Nehmen Sie bitte im Wartebereich Platz"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Unterlagen werden am Schalter geprüft."}
 ],
 "speak":"Ich habe einen Termin und fülle das Formular am Schalter aus."
},
{
 "id":"gov-3","level":"GOV","n":3,
 "de":"Aufenthaltstitel verlängern","ar":"تمديد الإقامة",
 "goal":"تمدد إقامتك في الوقت، تعرف الأوراق والرسم، وتفهم مدة الصلاحية.",
 "vocab":[
  ["der Aufenthaltstitel","تصريح الإقامة","مذكر"],
  ["die Aufenthaltserlaubnis","إقامة مؤقتة","مؤنث"],
  ["die Niederlassungserlaubnis","إقامة دائمة","مؤنث"],
  ["verlängern","يمدد","فعل منتظم"],
  ["der Antrag","الطلب","مذكر"],
  ["die Gebühr","الرسم","مؤنث"],
  ["gültig","ساري","صفة"],
  ["der Nachweis","إثبات","مذكر"],
  ["die Ausländerbehörde","مكتب الأجانب","مؤنث"],
  ["ablaufen","ينتهي","فعل منفصل"]
 ],
 "grammar":{
  "t":"جملة الشرط مع wenn والفعل في الآخر",
  "b":"Wenn der Pass abläuft, brauche ich einen neuen Termin. · Wenn Sie alle Unterlagen haben, geht es schneller.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Wenn der Pass abläuft, verlängere ich den Titel.","لو الجواز انتهى، بمدد الإقامة."],
   ["Wenn Sie arbeiten, brauchen Sie den Vertrag.","لو بتشتغل، محتاج العقد."],
   ["Ich rufe an, wenn ich den Termin habe.","هتصل لما يبقى معايا الميعاد."]
  ]}
 },
 "dialog":{"t":"في مكتب الأجانب","lines":[
  ["Ahmed","Mein Aufenthaltstitel läuft in vier Wochen ab.","إقامتي بتنتهي بعد ٤ أسابيع."],
  ["Beamte","Dann müssen Sie einen Antrag auf Verlängerung stellen.","يبقى لازم تقدم طلب تمديد."],
  ["Ahmed","Welche Unterlagen brauchen Sie?","محتاجين إيه من أوراق؟"],
  ["Beamte","Pass, Mietvertrag und einen Nachweis über Ihr Einkommen.","الجواز وعقد الإيجار وإثبات الدخل."],
  ["Ahmed","Und was kostet die Verlängerung?","والتمديد بيتكلف كام؟"],
  ["Beamte","Die Gebühr beträgt etwa hundert Euro. Der Titel bleibt drei Jahre gültig.","الرسم حوالي ١٠٠ يورو. الإقامة بتفضل سارية ٣ سنين."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه معنى «ablaufen» في «Der Pass läuft ab»؟","o":["ينتهي","يتجدد","يوصل","يتصور"],"a":0},
  {"k":"fill","q":"Mein Aufenthaltstitel ___ in vier Wochen ab.","a":"läuft","hint":"بينتهي"},
  {"k":"fill","q":"Wenn Sie arbeiten, ___ Sie den Vertrag.","a":"brauchen","hint":"محتاج"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["einen","muss","Antrag","Ich","stellen"],"a":"Ich muss einen Antrag stellen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Mein Aufenthaltstitel läuft in vier Wochen ab."}
 ],
 "speak":"Mein Aufenthaltstitel läuft bald ab, deshalb stelle ich einen Antrag auf Verlängerung."
},
{
 "id":"gov-4","level":"GOV","n":4,
 "de":"Steuern und Steuer-ID","ar":"الضرايب ورقم الضريبة",
 "goal":"تفهم رقم الضريبة، الإقرار الضريبي، وفئة الضريبة والاسترجاع.",
 "vocab":[
  ["die Steuer","الضريبة","مؤنث"],
  ["die Steuer-ID","رقم الضريبة","مؤنث"],
  ["die Steuererklärung","الإقرار الضريبي","مؤنث"],
  ["das Finanzamt","مصلحة الضرايب","محايد"],
  ["die Lohnsteuer","ضريبة المرتب","مؤنث"],
  ["abgeben","يقدم","فعل منفصل"],
  ["der Freibetrag","مبلغ الإعفاء","مذكر"],
  ["die Steuerklasse","فئة الضريبة","مؤنث"],
  ["die Bescheinigung","الشهادة","مؤنث"],
  ["zurückbekommen","يسترجع","فعل منفصل"]
 ],
 "grammar":{
  "t":"الأفعال المنفصلة في الجملة: abgeben ← ich gebe ... ab",
  "b":"Ich gebe die Steuererklärung im März ab. · Sie bekommt die Steuer zurück. · Wir füllen das Formular aus.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich gebe die Erklärung ab.","بقدم الإقرار."],
   ["Sie bekommt die Steuer zurück.","هي بتسترجع الضريبة."],
   ["Wir füllen das Formular aus.","بنملا الاستمارة."]
  ]}
 },
 "dialog":{"t":"في مصلحة الضرايب","lines":[
  ["Ahmed","Ich habe meine Steuer-ID noch nicht bekommen.","لسه مجانيش رقم الضريبة."],
  ["Beamte","Die kommt mit der Post, etwa zwei Wochen nach der Anmeldung.","بييجي بالبريد، بعد أسبوعين من التسجيل تقريبًا."],
  ["Ahmed","Muss ich jedes Jahr eine Steuererklärung abgeben?","لازم أقدم إقرار ضريبي كل سنة؟"],
  ["Beamte","Als Arbeitnehmer freiwillig, aber oft bekommen Sie Geld zurück.","كموظف اختياري، بس غالبًا بتسترجع فلوس."],
  ["Ahmed","Welche Unterlagen lege ich dazu?","أحط معاه إيه أوراق؟"],
  ["Beamte","Die Lohnbescheinigung vom Arbeitgeber und alle Belege.","شهادة المرتب من صاحب العمل وكل الإيصالات."]
 ]},
 "ex":[
  {"k":"mcq","q":"فين بتقدم الإقرار الضريبي؟","o":["beim Finanzamt","beim Bürgeramt","bei der Krankenkasse","bei der Bank"],"a":0},
  {"k":"fill","q":"Ich gebe die Steuererklärung im März ___.","a":"ab","hint":"آخر الفعل المنفصل"},
  {"k":"fill","q":"Die Steuer-ID kommt mit der ___.","a":"Post","hint":"البريد"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","Jahr","Ich","jedes","Steuererklärung","gebe","ab"],"a":"Ich gebe jedes Jahr die Steuererklärung ab"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich gebe die Steuererklärung im März ab."}
 ],
 "speak":"Ich gebe die Steuererklärung im März ab und bekomme oft Geld zurück."
},
{
 "id":"gov-5","level":"GOV","n":5,
 "de":"Krankenversicherung","ar":"التأمين الصحي",
 "goal":"تفهم الفرق بين التأمين الحكومي والخاص، الاشتراك، وتأمين الأسرة.",
 "vocab":[
  ["die Krankenkasse","شركة التأمين الصحي","مؤنث"],
  ["der Beitrag","الاشتراك","مذكر"],
  ["gesetzlich","حكومي / قانوني","صفة"],
  ["privat","خاص","صفة"],
  ["versichert","مؤمَّن","صفة"],
  ["die Mitgliedsbescheinigung","شهادة العضوية","مؤنث"],
  ["die Leistung","التغطية / الخدمة","مؤنث"],
  ["die Familienversicherung","تأمين الأسرة","مؤنث"],
  ["der Antrag","الطلب","مذكر"],
  ["die Beitragsnummer","رقم الاشتراك","مؤنث"]
 ],
 "grammar":{
  "t":"الصفة قبل الاسم: die gesetzliche Krankenkasse",
  "b":"die gesetzliche Krankenkasse · ein privater Vertrag · mit der neuen Karte · meine monatlichen Beiträge",
  "table":{"h":["الجملة","معناها"],"r":[
   ["die gesetzliche Krankenkasse","التأمين الحكومي"],
   ["ein privater Vertrag","عقد خاص"],
   ["die monatlichen Beiträge","الاشتراكات الشهرية"]
  ]}
 },
 "dialog":{"t":"في شركة التأمين","lines":[
  ["Ahmed","Ich habe eine Arbeit gefunden und brauche eine Krankenversicherung.","لقيت شغل ومحتاج تأمين صحي."],
  ["Beraterin","Sind Sie gesetzlich oder privat versichert?","أنت مؤمن حكومي ولا خاص؟"],
  ["Ahmed","Bisher war ich über meine Frau familienversichert.","لحد دلوقتي كنت مؤمن مع مراتي في تأمين الأسرة."],
  ["Beraterin","Dann brauchen wir die Mitgliedsbescheinigung und Ihren Vertrag.","يبقى محتاجين شهادة العضوية وعقدك."],
  ["Ahmed","Wie hoch ist der Beitrag?","الاشتراك كام؟"],
  ["Beraterin","Etwa vierzehn Prozent vom Gehalt, die Hälfte zahlt der Arbeitgeber.","حوالي ١٤٪ من المرتب، نصه بيدفعه صاحب العمل."]
 ]},
 "ex":[
  {"k":"mcq","q":"مين بيدفع نص الاشتراك؟","o":["der Arbeitgeber","das Finanzamt","die Bank","das Bürgeramt"],"a":0},
  {"k":"fill","q":"Bisher war ich über meine Frau ___.","a":"familienversichert","hint":"مؤمن في تأمين الأسرة"},
  {"k":"fill","q":"Die Hälfte des Beitrags zahlt der ___.","a":"Arbeitgeber","hint":"صاحب العمل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["brauche","Ich","Krankenversicherung","eine"],"a":"Ich brauche eine Krankenversicherung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie hoch ist der Beitrag?"}
 ],
 "speak":"Ich brauche eine Krankenversicherung, die Hälfte des Beitrags zahlt der Arbeitgeber."
}
]

GOV_LESSONS += [
{
 "id":"gov-6","level":"GOV","n":6,
 "de":"Ein Konto eröffnen","ar":"فتح حساب بنكي",
 "goal":"تفتح حساب في البنك، تفهم الكارت والسحب والتحويل.",
 "vocab":[
  ["das Konto","الحساب البنكي","محايد"],
  ["eröffnen","يفتح","فعل منتظم"],
  ["die IBAN","رقم الحساب الدولي","مؤنث"],
  ["die Überweisung","التحويل البنكي","مؤنث"],
  ["die Karte","الكارت","مؤنث"],
  ["der Automat","الماكينة","مذكر"],
  ["das Guthaben","الرصيد","محايد"],
  ["die Gebühr","الرسم","مؤنث"],
  ["die Filiale","الفرع","مؤنث"],
  ["abheben","يسحب فلوس","فعل منفصل"]
 ],
 "grammar":{
  "t":"um ... zu + المصدر: عشان",
  "b":"Ich gehe zur Bank, um ein Konto zu eröffnen. · Um Geld abzuheben, brauchen Sie die Karte.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich gehe zur Bank, um ein Konto zu eröffnen.","بروح البنك عشان أفتح حساب."],
   ["Um Geld abzuheben, brauchen Sie die Karte.","عشان تسحب فلوس محتاج الكارت."],
   ["Ich nutze die App, um zu überweisen.","بستخدم التطبيق عشان أحوّل."]
  ]}
 },
 "dialog":{"t":"في البنك","lines":[
  ["Ahmed","Guten Tag, ich möchte ein Konto eröffnen.","نهارك سعيد، عايز أفتح حساب."],
  ["Berater","Haben Sie einen Termin oder möchten Sie warten?","عندك ميعاد ولا تحب تستنى؟"],
  ["Ahmed","Ich warte gern. Welche Unterlagen brauchen Sie?","هستنى عادي. محتاجين إيه أوراق؟"],
  ["Berater","Pass, Anmeldebestätigung und Ihre Steuer-ID.","الجواز وإثبات التسجيل ورقم الضريبة."],
  ["Ahmed","Bekomme ich die Karte sofort?","الكارت هاخده على طول؟"],
  ["Berater","Die Karte kommt per Post in etwa einer Woche. Abheben können Sie am Automaten.","الكارت بييجي بالبريد في حوالي أسبوع. السحب من الماكينة."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي بيوصلك بالبريد بعد فتح الحساب؟","o":["die Karte","die IBAN","der Automat","das Guthaben"],"a":0},
  {"k":"fill","q":"Ich möchte ein Konto ___.","a":"eröffnen","hint":"يفتح"},
  {"k":"fill","q":"Geld bekommen Sie am ___.","a":"Automaten","hint":"الماكينة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ein","möchte","Konto","Ich","eröffnen"],"a":"Ich möchte ein Konto eröffnen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Karte kommt per Post in einer Woche."}
 ],
 "speak":"Ich möchte ein Konto eröffnen und brauche die Karte für den Automaten."
},
{
 "id":"gov-7","level":"GOV","n":7,
 "de":"Mietvertrag und Wohnung","ar":"عقد الإيجار والشقة",
 "goal":"تفهم الإيجار والمصاريف والتأمين ومدة الإخطار قبل ما توقع.",
 "vocab":[
  ["der Mietvertrag","عقد الإيجار","مذكر"],
  ["die Kaution","تأمين الشقة","مؤنث"],
  ["die Nebenkosten","المصاريف الإضافية","جمع"],
  ["die Kaltmiete","الإيجار بدون مصاريف","مؤنث"],
  ["der Vermieter","مالك الشقة","مذكر"],
  ["die Kündigungsfrist","مدة الإخطار","مؤنث"],
  ["die Übergabe","تسليم الشقة","مؤنث"],
  ["der Schlüssel","المفتاح","مذكر"],
  ["renovieren","يجدد","فعل منتظم"],
  ["die Hausordnung","نظام العمارة","مؤنث"]
 ],
 "grammar":{
  "t":"ضمير الملكية في الحالة الثالثة: mit meinem Vermieter",
  "b":"Ich spreche mit meinem Vermieter. · Ich zahle meiner Vermieterin die Miete. · Nach meinem Vertrag sind drei Monate Frist.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich spreche mit meinem Vermieter.","بتكلم مع المالك بتاعي."],
   ["Ich zahle meiner Vermieterin die Miete.","بدفع الإيجار للمالكة."],
   ["Nach meinem Vertrag sind drei Monate Frist.","حسب عقدي المهلة ٣ شهور."]
  ]}
 },
 "dialog":{"t":"معاينة الشقة","lines":[
  ["Vermieter","Die Wohnung hat drei Zimmer und siebzig Quadratmeter.","الشقة ٣ أوض و٧٠ متر."],
  ["Ahmed","Wie hoch sind die Nebenkosten?","المصاريف الإضافية كام؟"],
  ["Vermieter","Kaltmiete achthundert, mit Nebenkosten neunhundertfünfzig.","الإيجار ٨٠٠، ومع المصاريف ٩٥٠."],
  ["Ahmed","Wie viel Kaution muss ich zahlen?","لازم أدفع تأمين قد إيه؟"],
  ["Vermieter","Drei Monatsmieten, und die Übergabe ist am ersten.","٣ شهور إيجار، والتسليم أول الشهر."],
  ["Ahmed","Gut. Dann lese ich den Vertrag und melde mich morgen.","تمام. هقرا العقد وأرد عليك بكرة."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه معنى «Nebenkosten»؟","o":["مصاريف إضافية على الإيجار","الإيجار الأساسي","التأمين","مدة الإخطار"],"a":0},
  {"k":"fill","q":"Die ___ beträgt drei Monatsmieten.","a":"Kaution","hint":"تأمين الشقة"},
  {"k":"fill","q":"Ich spreche mit ___ Vermieter.","a":"meinem","hint":"ضمير ملكية في الحالة الثالثة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["drei","Die","beträgt","Kaution","Monatsmieten"],"a":"Die Kaution beträgt drei Monatsmieten"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie hoch sind die Nebenkosten?"}
 ],
 "speak":"Die Kaltmiete ist achthundert Euro und die Kaution beträgt drei Monatsmieten."
},
{
 "id":"gov-8","level":"GOV","n":8,
 "de":"Zeugnisse anerkennen lassen","ar":"معادلة الشهادات",
 "goal":"تقدم شهادتك للمعادلة، تجهز الأوراق، وتعرف مدة المعالجة.",
 "vocab":[
  ["das Zeugnis","الشهادة","محايد"],
  ["die Anerkennung","المعادلة","مؤنث"],
  ["anerkennen","يعادل / يعترف بـ","فعل منفصل"],
  ["die Übersetzung","الترجمة","مؤنث"],
  ["beglaubigt","معتمد","صفة"],
  ["die Gleichwertigkeit","التكافؤ","مؤنث"],
  ["die Urkunde","الوثيقة","مؤنث"],
  ["der Abschluss","المؤهل الدراسي","مذكر"],
  ["einreichen","يقدم","فعل منفصل"],
  ["die Bearbeitungszeit","مدة المعالجة","مؤنث"]
 ],
 "grammar":{
  "t":"اسم المفعول كصفة: die beglaubigte Übersetzung",
  "b":"die beglaubigte Übersetzung · der anerkannte Abschluss · die eingereichten Unterlagen",
  "table":{"h":["الجملة","معناها"],"r":[
   ["die beglaubigte Übersetzung","الترجمة المعتمدة"],
   ["der anerkannte Abschluss","المؤهل المعادل"],
   ["die eingereichten Unterlagen","المستندات المقدمة"]
  ]}
 },
 "dialog":{"t":"في مكتب معادلة الشهادات","lines":[
  ["Ahmed","Ich möchte meinen Abschluss anerkennen lassen.","عايز أعادل شهادتي."],
  ["Beraterin","Welchen Abschluss haben Sie?","شهادتك إيه؟"],
  ["Ahmed","Einen Bachelor in Maschinenbau aus Ägypten.","بكالوريوس هندسة ميكانيكا من مصر."],
  ["Beraterin","Dann brauchen wir das Zeugnis, die Fächerliste und eine beglaubigte Übersetzung.","يبقى محتاجين الشهادة وقائمة المواد وترجمة معتمدة."],
  ["Ahmed","Wie lange dauert die Bearbeitungszeit?","مدة المعالجة قد إيه؟"],
  ["Beraterin","Etwa drei Monate. Die Gleichwertigkeit prüft die zuständige Stelle.","حوالي ٣ شهور. الجهة المختصة هي اللي بتراجع التكافؤ."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي لازم يكون في الترجمة؟","o":["beglaubigt","privat","handschriftlich","kostenlos"],"a":0},
  {"k":"fill","q":"Ich möchte meinen Abschluss ___ lassen.","a":"anerkennen","hint":"يعادل"},
  {"k":"fill","q":"Wir brauchen eine ___ Übersetzung.","a":"beglaubigte","hint":"معتمدة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Abschluss","möchte","Ich","anerkennen","meinen","lassen"],"a":"Ich möchte meinen Abschluss anerkennen lassen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie lange dauert die Bearbeitungszeit?"}
 ],
 "speak":"Ich möchte meinen Abschluss anerkennen lassen und reiche eine beglaubigte Übersetzung ein."
},
{
 "id":"gov-9","level":"GOV","n":9,
 "de":"Beglaubigungen und Fristen","ar":"التوثيق والمواعيد النهائية",
 "goal":"تتعامل مع المترجم المحلف، تفهم الختم، وتعرف تسلّم الأوراق في الميعاد.",
 "vocab":[
  ["der Übersetzer","المترجم","مذكر"],
  ["beeidigt","محلَّف","صفة"],
  ["beglaubigen","يوثق","فعل منتظم"],
  ["das Original","الأصل","محايد"],
  ["die Abschrift","الصورة","مؤنث"],
  ["der Stempel","الختم","مذكر"],
  ["innerhalb","خلال","حرف جر"],
  ["bis","لحد","حرف جر"],
  ["ab","من","حرف جر"],
  ["fristgerecht","في الميعاد","ظرف"]
 ],
 "grammar":{
  "t":"حروف الجر الزمنية: innerhalb / bis / ab",
  "b":"innerhalb von zwei Wochen · bis zum fünfzehnten · ab dem ersten Mai · fristgerecht einreichen",
  "table":{"h":["الجملة","معناها"],"r":[
   ["innerhalb von zwei Wochen","خلال أسبوعين"],
   ["bis zum fünfzehnten","لحد يوم ١٥"],
   ["ab dem ersten Mai","من أول مايو"]
  ]}
 },
 "dialog":{"t":"عند المترجم المحلف","lines":[
  ["Ahmed","Guten Tag, ich brauche eine beglaubigte Übersetzung.","نهارك سعيد، محتاج ترجمة معتمدة."],
  ["Übersetzer","Welche Dokumente sind es?","إيه المستندات؟"],
  ["Ahmed","Meine Geburtsurkunde und mein Zeugnis.","شهادة الميلاد والشهادة."],
  ["Übersetzer","Bitte das Original und eine Kopie. Der Stempel kommt auf jede Seite.","الأصل وصورة لو سمحت. الختم على كل صفحة."],
  ["Ahmed","Wann ist die Übersetzung fertig?","الترجمة تخلص إمتى؟"],
  ["Übersetzer","Innerhalb von drei Tagen. Sie können sie bis Freitag abholen.","خلال ٣ أيام. تقدر تستلمها لحد الجمعة."]
 ]},
 "ex":[
  {"k":"mcq","q":"مين بيعمل الترجمة المعتمدة؟","o":["ein beeidigter Übersetzer","das Bürgeramt","die Bank","der Vermieter"],"a":0},
  {"k":"fill","q":"Die Übersetzung ist ___ von drei Tagen fertig.","a":"innerhalb","hint":"خلال"},
  {"k":"fill","q":"Sie können sie ___ Freitag abholen.","a":"bis","hint":"لحد"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["eine","brauche","Übersetzung","Ich","beglaubigte"],"a":"Ich brauche eine beglaubigte Übersetzung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Innerhalb von drei Tagen ist die Übersetzung fertig."}
 ],
 "speak":"Ich brauche eine beglaubigte Übersetzung und hole sie innerhalb von drei Tagen ab."
},
{
 "id":"gov-10","level":"GOV","n":10,
 "de":"Beschwerde und Widerspruch","ar":"الشكوى والاعتراض",
 "goal":"تعترض على قرار رسمي في الميعاد، وتكتب الخطاب صح.",
 "vocab":[
  ["die Beschwerde","الشكوى","مؤنث"],
  ["der Widerspruch","الاعتراض","مذكر"],
  ["einlegen","يقدم (اعتراض)","فعل منفصل"],
  ["die Ablehnung","الرفض","مؤنث"],
  ["der Bescheid","القرار الرسمي","مذكر"],
  ["begründen","يعلل","فعل منتظم"],
  ["sich beschweren","يشتكي","فعل انعكاسي"],
  ["die Frist","المهلة","مؤنث"],
  ["die Stelle","الجهة","مؤنث"],
  ["die Antwort","الرد","مؤنث"]
 ],
 "grammar":{
  "t":"الخطاب الرسمي: Sehr geehrte Damen und Herren ... Mit freundlichen Grüßen",
  "b":"Sehr geehrte Damen und Herren, ich lege Widerspruch gegen den Bescheid ein. · Mit freundlichen Grüßen",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Sehr geehrte Damen und Herren,","تحية طيبة للسادة المحترمين،"],
   ["ich lege Widerspruch ein.","أنا مقدم اعتراض."],
   ["Mit freundlichen Grüßen","مع أطيب التحيات"]
  ]}
 },
 "dialog":{"t":"اعتراض على قرار","lines":[
  ["Ahmed","Ich habe einen Bescheid bekommen, der mich ablehnt.","وصلني قرار بيرفض طلبي."],
  ["Beraterin","Dann können Sie innerhalb eines Monats Widerspruch einlegen.","يبقى تقدر تقدم اعتراض خلال شهر."],
  ["Ahmed","Wie begründe ich den Widerspruch?","أعلل الاعتراض إزاي؟"],
  ["Beraterin","Mit den fehlenden Unterlagen und einem kurzen Brief.","بالمستندات الناقصة وخطاب قصير."],
  ["Ahmed","An welche Stelle schicke ich ihn?","أبعته لأني جهة؟"],
  ["Beraterin","An die Stelle, die den Bescheid geschickt hat. Bewahren Sie die Kopie auf.","للجهة اللي بعتت القرار. احتفظ بالصورة."]
 ]},
 "ex":[
  {"k":"mcq","q":"إمتى بتقدم الاعتراض؟","o":["innerhalb eines Monats","innerhalb eines Tages","nach einem Jahr","ohne Frist"],"a":0},
  {"k":"fill","q":"Ich lege Widerspruch gegen den ___ ein.","a":"Bescheid","hint":"القرار الرسمي"},
  {"k":"fill","q":"Sie müssen den Widerspruch ___.","a":"begründen","hint":"يعلل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["lege","Widerspruch","Ich","gegen","den","Bescheid","ein"],"a":"Ich lege Widerspruch gegen den Bescheid ein"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich lege Widerspruch gegen den Bescheid ein."}
 ],
 "speak":"Ich lege Widerspruch gegen den Bescheid ein und begründe ihn mit den fehlenden Unterlagen."
}
]

TRACKS.append({"id":"gov","name":"ألماني الحكومة","desc":"تسجيل العنوان، مواعيد الدوائر، إقامة، ضرايب، تأمين وبنك","lessons":GOV_LESSONS})

STU_LESSONS = [
{
 "id":"stu-1","level":"STU","n":1,
 "de":"Die Immatrikulation","ar":"التسجيل في الجامعة",
 "goal":"تسجل في الجامعة، تجهز الأوراق، وتفهم الرسوم والمواعيد.",
 "vocab":[
  ["die Immatrikulation","التسجيل في الجامعة","مؤنث"],
  ["die Hochschule","الجامعة / المعهد العالي","مؤنث"],
  ["der Studiengang","التخصص","مذكر"],
  ["der Semesterbeitrag","رسوم الفصل","مذكر"],
  ["die Einschreibung","القيد","مؤنث"],
  ["der Studienplatz","مكان الدراسة","مذكر"],
  ["die Zulassung","القبول","مؤنث"],
  ["sich bewerben","يتقدم بطلب","فعل انعكاسي"],
  ["die Unterlagen","المستندات","جمع"],
  ["die Frist","المهلة","مؤنث"]
 ],
 "grammar":{
  "t":"sich bewerben um / sich bewerben bei",
  "b":"Ich bewerbe mich um einen Studienplatz. · Ich bewerbe mich bei der Hochschule. · Die Bewerbung ist bis zum fünfzehnten Juli.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich bewerbe mich um einen Studienplatz.","بتقدم على مكان دراسة."],
   ["Ich bewerbe mich bei der Hochschule.","بتقدم في الجامعة."],
   ["Die Frist endet am fünfzehnten Juli.","المهلة بتنتهي ١٥ يوليو."]
  ]}
 },
 "dialog":{"t":"في مكتب التسجيل","lines":[
  ["Ahmed","Guten Tag, ich möchte mich immatrikulieren.","نهارك سعيد، عايز أسجل في الجامعة."],
  ["Sekretärin","Haben Sie die Zulassung dabei?","معاك القبول؟"],
  ["Ahmed","Ja, und die beglaubigte Übersetzung meines Zeugnisses.","أيوه، والترجمة المعتمدة لشهادتي."],
  ["Sekretärin","Dann fehlt nur noch der Semesterbeitrag.","يبقى ناقص بس رسوم الفصل."],
  ["Ahmed","Wie hoch ist der Beitrag dieses Semester?","الرسوم كام الفصل ده؟"],
  ["Sekretärin","Dreihundert Euro, inklusive Semesterticket. Den Studierendenausweis bekommen Sie sofort.","٣٠٠ يورو، شامل تذكرة المواصلات. كارنيه الطالب هتاخده على طول."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي بيدفع كل فصل؟","o":["der Semesterbeitrag","die Kaution","die Steuer","die Gebühr für den Pass"],"a":0},
  {"k":"fill","q":"Ich möchte mich an der Hochschule ___.","a":"immatrikulieren","hint":"يسجل"},
  {"k":"fill","q":"Ich bewerbe mich ___ einen Studienplatz.","a":"um","hint":"حرف جر مع التقديم"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["mich","um","Ich","einen","bewerbe","Studienplatz"],"a":"Ich bewerbe mich um einen Studienplatz"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich möchte mich immatrikulieren."}
 ],
 "speak":"Ich möchte mich an der Hochschule immatrikulieren und habe alle Unterlagen dabei."
},
{
 "id":"stu-2","level":"STU","n":2,
 "de":"In der Vorlesung","ar":"في المحاضرة",
 "goal":"تحضر محاضرة، تفهم المصطلحات، وتاخد ملاحظات.",
 "vocab":[
  ["die Vorlesung","المحاضرة","مؤنث"],
  ["der Dozent","المحاضر","مذكر"],
  ["das Skript","مذكرة المحاضرة","محايد"],
  ["die Folie","الشريحة","مؤنث"],
  ["mitschreiben","يكتب مع المحاضر","فعل منفصل"],
  ["das Thema","الموضوع","محايد"],
  ["die Prüfungsleistung","درجة الامتحان","مؤنث"],
  ["der Hörsaal","قاعة المحاضرات","مذكر"],
  ["verstehen","يفهم","فعل شاذ"],
  ["wiederholen","يعيد / يراجع","فعل منتظم"]
 ],
 "grammar":{
  "t":"das + صفة + اسم: das wichtigste Thema",
  "b":"Das ist das wichtigste Thema der Vorlesung. · Die letzte Folie zeigt die Hausaufgabe. · Im nächsten Hörsaal ist die Übung.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Das ist das wichtigste Thema.","ده أهم موضوع."],
   ["Die letzte Folie zeigt die Aufgabe.","آخر شريحة بتوضح الواجب."],
   ["Im nächsten Hörsaal ist die Übung.","في القاعة الجاية التمرين."]
  ]}
 },
 "dialog":{"t":"قبل المحاضرة","lines":[
  ["Ahmed","Entschuldigung, ist das der Hörsaal für Makroökonomie?","لو سمحت، دي قاعة الاقتصاد الكلي؟"],
  ["Studentin","Ja, die Vorlesung beginnt in fünf Minuten.","أيوه، المحاضرة بتبدأ بعد ٥ دقايق."],
  ["Ahmed","Schreibt man hier viel mit?","بيكتبوا هنا كتير؟"],
  ["Studentin","Der Dozent lädt das Skript hoch, aber die Beispiele schreibe ich immer mit.","المحاضر بينزل المذكرة، بس الأمثلة بكتبها دايمًا."],
  ["Ahmed","Gibt es eine Anwesenheitspflicht?","الحضور إجباري؟"],
  ["Studentin","In der Vorlesung nicht, im Seminar schon.","في المحاضرة لأ، في السيمينار أيوه."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه معنى «mitschreiben»؟","o":["يكتب ملاحظات مع المحاضرة","يمسح السبورة","يقرا بصوت عالي","يغيب"],"a":0},
  {"k":"fill","q":"Der Dozent lädt das ___ hoch.","a":"Skript","hint":"مذكرة المحاضرة"},
  {"k":"fill","q":"Die Vorlesung beginnt in fünf ___.","a":"Minuten","hint":"دقايق"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["beginnt","Die","in","Vorlesung","Minuten","fünf"],"a":"Die Vorlesung beginnt in fünf Minuten"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das ist das wichtigste Thema der Vorlesung."}
 ],
 "speak":"In der Vorlesung schreibe ich die Beispiele mit und lade das Skript herunter."
},
{
 "id":"stu-3","level":"STU","n":3,
 "de":"Das Seminar","ar":"السيمينار والمناقشة",
 "goal":"تشارك في سيمينار، تعرض موضوع، وتناقش زمايلك.",
 "vocab":[
  ["das Seminar","السيمينار","محايد"],
  ["das Referat","العرض / التقرير","محايد"],
  ["die Diskussion","المناقشة","مؤنث"],
  ["die Gruppe","المجموعة","مؤنث"],
  ["der Vortrag","المحاضرة / العرض","مذكر"],
  ["sich melden","يرفع إيده / يتكلم","فعل انعكاسي"],
  ["die Frage","السؤال","مؤنث"],
  ["die Meinung","الرأي","مؤنث"],
  ["zustimmen","يوافق","فعل منفصل"],
  ["widersprechen","يعارض","فعل شاذ"]
 ],
 "grammar":{
  "t":"التعبير عن الرأي: Ich bin der Meinung, dass ...",
  "b":"Ich bin der Meinung, dass das stimmt. · Meiner Meinung nach ist das falsch. · Da stimme ich dir zu.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich bin der Meinung, dass das stimmt.","أنا رأيي إن ده صح."],
   ["Meiner Meinung nach ist das falsch.","من وجهة نظري ده غلط."],
   ["Da stimme ich dir zu.","في دي أنا موافقك."]
  ]}
 },
 "dialog":{"t":"في السيمينار","lines":[
  ["Dozentin","Wer möchte das Referat nächste Woche übernehmen?","مين عايز ياخد العرض الأسبوع الجاي؟"],
  ["Ahmed","Ich melde mich. Ich habe schon Material gesammelt.","أنا. جمعت مادة بالفعل."],
  ["Dozentin","Gut. Zwanzig Minuten Vortrag, dann Diskussion.","تمام. ٢٠ دقيقة عرض، وبعدها مناقشة."],
  ["Ahmed","Soll ich die Folien vorher schicken?","أبعت الشرائح قبلها؟"],
  ["Dozentin","Ja, bis Montagabend. Und bringen Sie drei Fragen für die Gruppe mit.","أيوه، لحد مساء الاثنين. وهات ٣ أسئلة للمجموعة."],
  ["Ahmed","In Ordnung. Ich bin der Meinung, dass ein Beispiel aus der Praxis hilft.","تمام. أنا شايف إن مثال من الواقع بيساعد."]
 ]},
 "ex":[
  {"k":"mcq","q":"إزاي تقول «أنا موافقك»؟","o":["Da stimme ich dir zu.","Da widerspreche ich dir.","Ich habe keine Meinung.","Das ist mir egal."],"a":0},
  {"k":"fill","q":"Ich melde ___ für das Referat.","a":"mich","hint":"ضمير انعكاسي"},
  {"k":"fill","q":"Zwanzig Minuten Vortrag, dann ___.","a":"Diskussion","hint":"مناقشة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["melde","Ich","mich","für","das","Referat"],"a":"Ich melde mich für das Referat"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich melde mich für das Referat."}
 ],
 "speak":"Ich melde mich für das Referat und bin der Meinung, dass ein Beispiel aus der Praxis hilft."
},
{
 "id":"stu-4","level":"STU","n":4,
 "de":"In der Bibliothek","ar":"في المكتبة",
 "goal":"تستعير كتاب، تمدد الميعاد، وتلاقي مكان تذاكر فيه.",
 "vocab":[
  ["die Bibliothek","المكتبة","مؤنث"],
  ["ausleihen","يستعير","فعل منفصل"],
  ["die Leihfrist","مدة الاستعارة","مؤنث"],
  ["verlängern","يمدد","فعل منتظم"],
  ["das Regal","الرف","محايد"],
  ["der Katalog","الفهرس","مذكر"],
  ["die Signatur","رقم الكتاب في الرف","مؤنث"],
  ["der Leseausweis","كارنيه المكتبة","مذكر"],
  ["die Mahnung","إشعار التأخير","مؤنث"],
  ["die Rückgabe","الإرجاع","مؤنث"]
 ],
 "grammar":{
  "t":"الأمر المؤدب في المكتبة: Leihen Sie ... / Verlängern Sie ...",
  "b":"Leihen Sie das Buch bitte an der Theke aus. · Verlängern Sie die Leihfrist online. · Geben Sie die Bücher pünktlich zurück.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Leihen Sie das Buch an der Theke aus.","استعير الكتاب من الكاونتر."],
   ["Verlängern Sie die Frist online.","مدد المدة أونلاين."],
   ["Geben Sie die Bücher pünktlich zurück.","رجّع الكتب في ميعادها."]
  ]}
 },
 "dialog":{"t":"على كاونتر المكتبة","lines":[
  ["Ahmed","Ich möchte dieses Buch ausleihen.","عايز أستعير الكتاب ده."],
  ["Bibliothekarin","Ihren Leseausweis, bitte. Die Leihfrist ist vier Wochen.","كارنيه المكتبة لو سمحت. مدة الاستعارة ٤ أسابيع."],
  ["Ahmed","Kann ich sie verlängern?","أقدر أمددها؟"],
  ["Bibliothekarin","Zweimal online, jeweils um zwei Wochen.","مرتين أونلاين، كل مرة أسبوعين."],
  ["Ahmed","Und was passiert bei Verspätung?","وبيحصل إيه لو اتأخرت؟"],
  ["Bibliothekarin","Dann kommt eine Mahnung und Sie zahlen pro Tag fünfzig Cent.","بييجي إشعار تأخير وبتدفع ٥٠ سنت في اليوم."]
 ]},
 "ex":[
  {"k":"mcq","q":"مدة الاستعارة قد إيه؟","o":["vier Wochen","vier Tage","vier Monate","ein Jahr"],"a":0},
  {"k":"fill","q":"Ich möchte dieses Buch ___.","a":"ausleihen","hint":"يستعير"},
  {"k":"fill","q":"Die Leihfrist kann ich zweimal ___.","a":"verlängern","hint":"يمدد"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Buch","möchte","Ich","ausleihen","dieses"],"a":"Ich möchte dieses Buch ausleihen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Leihfrist ist vier Wochen."}
 ],
 "speak":"Ich möchte dieses Buch ausleihen und die Leihfrist später verlängern."
},
{
 "id":"stu-5","level":"STU","n":5,
 "de":"Prüfungen und Klausuren","ar":"الامتحانات",
 "goal":"تسجل للامتحان، تفهم نوعه ومدته، وتتعامل مع النتيجة.",
 "vocab":[
  ["die Prüfung","الامتحان","مؤنث"],
  ["die Klausur","الامتحان التحريري","مؤنث"],
  ["die Anmeldung","التسجيل","مؤنث"],
  ["bestehen","ينجح","فعل شاذ"],
  ["durchfallen","يسقط","فعل منفصل"],
  ["die Note","الدرجة","مؤنث"],
  ["der Termin","الميعاد","مذكر"],
  ["die Wiederholung","الإعادة","مؤنث"],
  ["die Hilfsmittel","الوسائل المساعدة","جمع"],
  ["die Ergebnisse","النتائج","جمع"]
 ],
 "grammar":{
  "t":"حروف الجر مع الامتحانات: in / bei / zu",
  "b":"Ich melde mich zur Prüfung an. · In der Klausur sind keine Hilfsmittel erlaubt. · Die Note steht im System.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich melde mich zur Prüfung an.","بسجل للامتحان."],
   ["Keine Hilfsmittel in der Klausur.","ممنوع وسائل مساعدة في الامتحان."],
   ["Die Note steht im System.","الدرجة موجودة على السيستم."]
  ]}
 },
 "dialog":{"t":"قبل الامتحان","lines":[
  ["Ahmed","Bis wann muss ich mich für die Klausur anmelden?","لازم أسجل للامتحان لحد إمتى؟"],
  ["Sekretärin","Bis zum ersten Dezember. Danach ist eine Anmeldung nicht mehr möglich.","لحد أول ديسمبر. بعد كده التسجيل مش ممكن."],
  ["Ahmed","Wie lange dauert die Klausur?","الامتحان مدته قد إيه؟"],
  ["Sekretärin","Neunzig Minuten, ohne Hilfsmittel.","٩٠ دقيقة، بدون وسائل مساعدة."],
  ["Ahmed","Und wenn ich durchfalle?","ولو سقطت؟"],
  ["Sekretärin","Dann können Sie die Prüfung einmal wiederholen.","يبقى تقدر تعيد الامتحان مرة واحدة."]
 ]},
 "ex":[
  {"k":"mcq","q":"لو سقطت في الامتحان، تقدر تعيده كام مرة؟","o":["einmal","zweimal","dreimal","gar nicht"],"a":0},
  {"k":"fill","q":"Ich melde mich ___ Prüfung an.","a":"zur","hint":"تسجيل للامتحان"},
  {"k":"fill","q":"Die Klausur dauert neunzig ___.","a":"Minuten","hint":"دقيقة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["mich","zur","Ich","Prüfung","melde","an"],"a":"Ich melde mich zur Prüfung an"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Klausur dauert neunzig Minuten."}
 ],
 "speak":"Ich melde mich zur Klausur an und wiederhole die Prüfung, wenn ich durchfalle."
},
{
 "id":"stu-6","level":"STU","n":6,
 "de":"Die Sprechstunde beim Professor","ar":"ساعة المكتب مع البروفيسور",
 "goal":"تحجز تقابل الدكتور، تسأل عن الواجب، وتطلب نصيحة.",
 "vocab":[
  ["die Sprechstunde","ساعة المكتب","مؤنث"],
  ["der Professor","البروفيسور","مذكر"],
  ["die Hausarbeit","الواجب / البحث","مؤنث"],
  ["die Beratung","الاستشارة","مؤنث"],
  ["der Termin","الميعاد","مذكر"],
  ["besprechen","يناقش","فعل شاذ"],
  ["die Rückmeldung","الملاحظات / الرد","مؤنث"],
  ["der Vorschlag","الاقتراح","مذكر"],
  ["die Quelle","المصدر","مؤنث"],
  ["die Frist","المهلة","مؤنث"]
 ],
 "grammar":{
  "t":"الطلب المؤدب: Ich würde gern ... / Könnten Sie ...",
  "b":"Ich würde gern einen Termin vereinbaren. · Könnten Sie meine Gliederung kurz ansehen? · Hätten Sie nächste Woche Zeit?",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich würde gern einen Termin vereinbaren.","كنت عايز أحجز ميعاد."],
   ["Könnten Sie meine Gliederung ansehen?","ممكن تشوف تقسيم البحث؟"],
   ["Hätten Sie nächste Woche Zeit?","عندك وقت الأسبوع الجاي؟"]
  ]}
 },
 "dialog":{"t":"في ساعة المكتب","lines":[
  ["Ahmed","Guten Tag, haben Sie kurz Zeit? Es geht um meine Hausarbeit.","نهارك سعيد، عندك دقيقة؟ الموضوع بحثي."],
  ["Professor","Setzen Sie sich. Was ist Ihre Frage?","اقعد. سؤالك إيه؟"],
  ["Ahmed","Ich bin unsicher bei der Gliederung. Könnten Sie sie ansehen?","مش متأكد من التقسيم. ممكن تشوفه؟"],
  ["Professor","Der Aufbau ist gut, aber die Quellen sind zu alt.","البناء كويس، بس المصادر قديمة."],
  ["Ahmed","Haben Sie einen Vorschlag?","عندك اقتراح؟"],
  ["Professor","Ja, schicken Sie mir bis Freitag eine neue Liste, dann gebe ich Rückmeldung.","أيوه، ابعتهولي قائمة جديدة لحد الجمعة وأنا أرد عليك."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه المشكلة في البحث؟","o":["die Quellen sind zu alt","die Gliederung fehlt","die Frist ist zu lang","der Text ist zu kurz"],"a":0},
  {"k":"fill","q":"Ich würde gern einen Termin ___.","a":"vereinbaren","hint":"يحجز"},
  {"k":"fill","q":"Schicken Sie mir bis Freitag eine neue ___.","a":"Liste","hint":"قائمة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["gern","würde","Ich","einen","Termin","vereinbaren"],"a":"Ich würde gern einen Termin vereinbaren"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Könnten Sie meine Gliederung ansehen?"}
 ],
 "speak":"Ich würde gern einen Termin vereinbaren, weil ich eine Frage zur Hausarbeit habe."
},
{
 "id":"stu-7","level":"STU","n":7,
 "de":"Studentenleben und Mensa","ar":"حياة الطلبة والكانتين",
 "goal":"تتعامل في الكانتين، تتعرف على ناس، وتنظم وقتك.",
 "vocab":[
  ["die Mensa","كانتين الجامعة","مؤنث"],
  ["das Gericht","الطبق","محايد"],
  ["die Mensakarte","كارت الكانتين","مؤنث"],
  ["der Preis","السعر","مذكر"],
  ["die Veranstaltung","الفاعلية","مؤنث"],
  ["der Kurs","الكورس","مذكر"],
  ["die Lerngruppe","مجموعة المذاكرة","مؤنث"],
  ["sich treffen","يتقابل","فعل انعكاسي"],
  ["das Semester","الفصل الدراسي","محايد"],
  ["die Freizeit","وقت الفراغ","مؤنث"]
 ],
 "grammar":{
  "t":"mit + الحالة الثالثة: mit meiner Lerngruppe",
  "b":"Ich lerne mit meiner Lerngruppe. · Ich treffe mich mit zwei Kommilitonen. · Mit dem Mensakarte zahle ich weniger.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich lerne mit meiner Lerngruppe.","بذاكر مع مجموعة المذاكرة بتاعتي."],
   ["Ich treffe mich mit zwei Kommilitonen.","بتقابل مع زميلين."],
   ["Mit der Mensakarte zahle ich weniger.","بكارت الكانتين بدفع أقل."]
  ]}
 },
 "dialog":{"t":"في الكانتين","lines":[
  ["Ahmed","Was ist das Gericht heute?","الطبق النهاردة إيه؟"],
  ["Kellnerin","Nudeln mit Gemüse oder Fisch mit Reis.","مكرونة بالخضار أو سمك برز."],
  ["Ahmed","Ich nehme die Nudeln. Was kostet das mit der Mensakarte?","هاخد المكرونة. بتتكلف كام بكارت الكانتين؟"],
  ["Kellnerin","Zwei Euro fünfzig, ohne Karte vier Euro.","٢٫٥٠ يورو، ومن غير الكارت ٤ يورو."],
  ["Ahmed","Gibt es diese Woche eine Veranstaltung für neue Studenten?","فيه فاعلية الأسبوع ده للطلبة الجدد؟"],
  ["Kellnerin","Am Donnerstag um sechs im Foyer, mit Sprachkursen und Lerngruppen.","الخميس الساعة ٦ في المدخل الرئيسي، فيها كورسات لغة ومجموعات مذاكرة."]
 ]},
 "ex":[
  {"k":"mcq","q":"بكام الأكل بكارت الكانتين؟","o":["zwei Euro fünfzig","vier Euro","sechs Euro","umsonst"],"a":0},
  {"k":"fill","q":"Ich lerne mit ___ Lerngruppe.","a":"meiner","hint":"ضمير ملكية في الحالة الثالثة"},
  {"k":"fill","q":"Am Donnerstag gibt es eine ___ für neue Studenten.","a":"Veranstaltung","hint":"فاعلية"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["mit","lerne","Ich","meiner","Lerngruppe"],"a":"Ich lerne mit meiner Lerngruppe"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Was kostet das mit der Mensakarte?"}
 ],
 "speak":"Ich esse in der Mensa und lerne mit meiner Lerngruppe."
},
{
 "id":"stu-8","level":"STU","n":8,
 "de":"Das Studentenwohnheim","ar":"السكن الجامعي",
 "goal":"تقدم على غرفة في السكن الجامعي، تفهم العقد والقواعد.",
 "vocab":[
  ["das Studentenwohnheim","السكن الجامعي","محايد"],
  ["das Zimmer","الغرفة","محايد"],
  ["der Mitbewohner","زميل السكن","مذكر"],
  ["die Wohngemeinschaft","شقة مشتركة","مؤنث"],
  ["die Miete","الإيجار","مؤنث"],
  ["die Warteliste","قائمة الانتظار","مؤنث"],
  ["der Vertrag","العقد","مذكر"],
  ["die Küche","المطبخ","مؤنث"],
  ["die Hausordnung","نظام السكن","مؤنث"],
  ["anmelden","يسجل","فعل منفصل"]
 ],
 "grammar":{
  "t":"الجملة الثانوية مع weil: السبب",
  "b":"Ich suche ein Zimmer, weil die Miete in der Stadt zu hoch ist. · Ich stehe auf der Warteliste, weil alles belegt ist.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich suche ein Zimmer, weil die Miete hoch ist.","بدور على غرفة لأن الإيجار غالي."],
   ["Ich stehe auf der Warteliste.","أنا على قائمة الانتظار."],
   ["Die Küche teilen wir zu dritt.","المطبخ بنتقاسمه تلاتة."]
  ]}
 },
 "dialog":{"t":"في مكتب السكن الجامعي","lines":[
  ["Ahmed","Ich möchte mich für ein Zimmer im Wohnheim anmelden.","عايز أسجل لغرفة في السكن الجامعي."],
  ["Verwaltung","Aktuell sind alle Zimmer belegt. Sie kommen auf die Warteliste.","حاليًا كل الغرف مشغولة. هتتحط على قائمة الانتظار."],
  ["Ahmed","Wie lange dauert das normalerweise?","بياخد قد إيه عادة؟"],
  ["Verwaltung","Zwei bis drei Semester. Eine Wohngemeinschaft wäre schneller.","فصلين لتلاتة. الشقة المشتركة أسرع."],
  ["Ahmed","Was kostet ein Zimmer im Wohnheim?","الغرفة في السكن بتتكلف كام؟"],
  ["Verwaltung","Etwa zweihundertachtzig Euro, alles inklusive. Die Küche teilen Sie mit zwei Mitbewohnern.","حوالي ٢٨٠ يورو، شامل كل حاجة. المطبخ بتتقاسمه مع زميلين."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه أسرع من السكن الجامعي حسب الموظف؟","o":["eine Wohngemeinschaft","die Warteliste","das Wohnheim","ein Hotel"],"a":0},
  {"k":"fill","q":"Ich stehe auf der ___.","a":"Warteliste","hint":"قائمة الانتظار"},
  {"k":"fill","q":"Die Küche teile ich mit zwei ___.","a":"Mitbewohnern","hint":"زمايل السكن"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ein","suche","Ich","Zimmer","im","Wohnheim"],"a":"Ich suche ein Zimmer im Wohnheim"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Aktuell sind alle Zimmer belegt."}
 ],
 "speak":"Ich suche ein Zimmer im Wohnheim, weil die Miete in der Stadt zu hoch ist."
},
{
 "id":"stu-9","level":"STU","n":9,
 "de":"Studiengebühren und Stipendium","ar":"الرسوم والمنح",
 "goal":"تفهم الرسوم، تقدم على منحة، وتعرف شروطها.",
 "vocab":[
  ["das Stipendium","المنحة","محايد"],
  ["die Gebühr","الرسم","مؤنث"],
  ["der Antrag","الطلب","مذكر"],
  ["die Bewerbung","طلب التقديم","مؤنث"],
  ["der Notendurchschnitt","المعدل","مذكر"],
  ["die Förderung","الدعم","مؤنث"],
  ["das Einkommen","الدخل","محايد"],
  ["die Bedingung","الشرط","مؤنث"],
  ["bewilligen","يوافق على","فعل منتظم"],
  ["die Rückzahlung","السداد","مؤنث"]
 ],
 "grammar":{
  "t":"الشرط مع falls / wenn في طلبات المنح",
  "b":"Falls Ihr Einkommen zu hoch ist, bekommen Sie keine Förderung. · Wenn Sie den Antrag stellen, brauchen Sie Zeugnisse.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Falls das Einkommen zu hoch ist, gibt es keine Förderung.","لو الدخل عالي مفيش دعم."],
   ["Wenn Sie den Antrag stellen, brauchen Sie Zeugnisse.","لو قدمت الطلب محتاج شهادات."],
   ["Das Stipendium muss man nicht zurückzahlen.","المنحة مش بترجع تدفعها."]
  ]}
 },
 "dialog":{"t":"في مكتب المنح","lines":[
  ["Ahmed","Ich möchte mich für ein Stipendium bewerben.","عايز أقدم على منحة."],
  ["Berater","Welchen Notendurchschnitt haben Sie?","معدلك كام؟"],
  ["Ahmed","Eins Komma sieben im Bachelor.","١٫٧ في البكالوريوس."],
  ["Berater","Sehr gut. Dann brauchen wir Zeugnisse, Motivationsschreiben und Einkommensnachweis.","ممتاز. يبقى محتاجين الشهادات وخطاب الدوافع وإثبات الدخل."],
  ["Ahmed","Muss ich das Geld zurückzahlen?","لازم أرجّع الفلوس؟"],
  ["Berater","Ein Stipendium nicht. Ein Studienkredit schon.","المنحة لأ. قرض الدراسة أيوه."]
 ]},
 "ex":[
  {"k":"mcq","q":"المنحة بترجع تدفعها؟","o":["Nein, ein Stipendium zahlt man nicht zurück.","Ja, immer.","Nur die Hälfte.","Nur nach zehn Jahren."],"a":0},
  {"k":"fill","q":"Ich möchte mich für ein Stipendium ___.","a":"bewerben","hint":"يتقدم"},
  {"k":"fill","q":"Wir brauchen einen ___.","a":"Einkommensnachweis","hint":"إثبات الدخل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["für","mich","Ich","ein","möchte","Stipendium","bewerben"],"a":"Ich möchte mich für ein Stipendium bewerben"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ein Stipendium muss man nicht zurückzahlen."}
 ],
 "speak":"Ich möchte mich für ein Stipendium bewerben und habe einen Notendurchschnitt von eins Komma sieben."
},
{
 "id":"stu-10","level":"STU","n":10,
 "de":"Abschluss und Zeugnis","ar":"التخرج والشهادة",
 "goal":"تفهم متطلبات التخرج، تقدم البحث النهائي، وتطلب الشهادة.",
 "vocab":[
  ["der Abschluss","التخرج / المؤهل","مذكر"],
  ["die Abschlussarbeit","بحث التخرج","مؤنث"],
  ["die Zulassung","القبول / التصريح","مؤنث"],
  ["abgeben","يسلّم","فعل منفصل"],
  ["verteidigen","يدافع عن","فعل منتظم"],
  ["das Zeugnis","الشهادة","محايد"],
  ["die Urkunde","الوثيقة","مؤنث"],
  ["der Betreuer","المشرف","مذكر"],
  ["die Frist","المهلة","مؤنث"],
  ["der Absolvent","الخريج","مذكر"]
 ],
 "grammar":{
  "t":"nach + الحالة الثالثة / vor + الحالة الثالثة في الترتيب الزمني",
  "b":"Nach der Abgabe habe ich die Verteidigung. · Vor der Verteidigung korrigiere ich die Arbeit. · Nach dem Abschluss bewerbe ich mich.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Nach der Abgabe kommt die Verteidigung.","بعد التسليم بيجي الدفاع."],
   ["Vor der Verteidigung korrigiere ich die Arbeit.","قبل الدفاع بعدل البحث."],
   ["Nach dem Abschluss bewerbe ich mich.","بعد التخرج بتقدم على شغل."]
  ]}
 },
 "dialog":{"t":"مع المشرف","lines":[
  ["Ahmed","Ich möchte meine Abschlussarbeit im März abgeben.","عايز أسلّم بحث التخرج في مارس."],
  ["Betreuer","Haben Sie die Zulassung schon beantragt?","قدمت على التصريح بالفعل؟"],
  ["Ahmed","Noch nicht. Was brauche ich dafür?","لسه. محتاج إيه؟"],
  ["Betreuer","Alle Leistungsnachweise und ein Thema, das ich bestätige.","كل درجات المواد وموضوع أوافق عليه."],
  ["Ahmed","Wann ist die Verteidigung?","الدفاع إمتى؟"],
  ["Betreuer","Etwa vier Wochen nach der Abgabe. Danach bekommen Sie Zeugnis und Urkunde.","حوالي ٤ أسابيع بعد التسليم. بعدها بتاخد الشهادة والوثيقة."]
 ]},
 "ex":[
  {"k":"mcq","q":"إمتى بياخد الطالب الشهادة؟","o":["nach der Verteidigung","vor der Abgabe","am ersten Tag","im ersten Semester"],"a":0},
  {"k":"fill","q":"Ich möchte meine Abschlussarbeit im März ___.","a":"abgeben","hint":"يسلّم"},
  {"k":"fill","q":"Die Verteidigung ist vier Wochen ___ der Abgabe.","a":"nach","hint":"بعد"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["der","die","Nach","Abgabe","kommt","Verteidigung"],"a":"Nach der Abgabe kommt die Verteidigung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Nach der Abgabe kommt die Verteidigung."}
 ],
 "speak":"Ich gebe meine Abschlussarbeit im März ab und habe vier Wochen später die Verteidigung."
}
]

TRACKS.append({"id":"stu","name":"ألماني الدراسة","desc":"تسجيل الجامعة، محاضرات، مكتبة، امتحانات ومنح","lessons":STU_LESSONS})

TRV_LESSONS = [
{
 "id":"trv-1","level":"TRV","n":1,
 "de":"Am Flughafen","ar":"في المطار",
 "goal":"تعمل شيك إن، تسلم الشنطة، وتعدي التفتيش والجوازات.",
 "vocab":[
  ["der Flughafen","المطار","مذكر"],
  ["der Abflug","الإقلاع / المغادرة","مذكر"],
  ["die Ankunft","الوصول","مؤنث"],
  ["die Bordkarte","بطاقة الصعود","مؤنث"],
  ["der Koffer","الشنطة","مذكر"],
  ["aufgeben","يسلّم (الشنطة)","فعل منفصل"],
  ["die Sicherheitskontrolle","التفتيش الأمني","مؤنث"],
  ["der Zoll","الجمارك","مذكر"],
  ["das Gate","بوابة الصعود","محايد"],
  ["die Verspätung","التأخير","مؤنث"]
 ],
 "grammar":{
  "t":"الأسئلة في المطار: Wo / Wann / Wie viel",
  "b":"Wo ist das Gate? · Wann ist der Abflug? · Wie viel Gepäck darf ich aufgeben?",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Wo ist das Gate zwölf?","بوابة ١٢ فين؟"],
   ["Wann ist der Abflug?","الإقلاع إمتى؟"],
   ["Wie viel Gepäck darf ich aufgeben?","أقدر أسلم قد إيه شنط؟"]
  ]}
 },
 "dialog":{"t":"على كاونتر الشيك إن","lines":[
  ["Ahmed","Guten Tag, ich fliege nach Frankfurt.","نهارك سعيد، أنا مسافر فرانكفورت."],
  ["Mitarbeiterin","Ihren Pass und die Buchung, bitte. Wie viele Koffer haben Sie?","الجواز والحجز لو سمحت. معاك كام شنطة؟"],
  ["Ahmed","Zwei Koffer und ein Handgepäck.","شنطتين وشنطة يد."],
  ["Mitarbeiterin","Ein Koffer ist zu schwer. Sie müssen zwanzig Euro zahlen.","شنطة وزنها زيادة. لازم تدفع ٢٠ يورو."],
  ["Ahmed","Und wo ist die Sicherheitskontrolle?","والتفتيش الأمني فين؟"],
  ["Mitarbeiterin","Gleich links. Das Gate ist B zwölf, der Abflug ist um vierzehn Uhr.","على الشمال على طول. البوابة بي ١٢، والإقلاع الساعة ٢."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي بتاخده بعد الشيك إن؟","o":["die Bordkarte","der Koffer","der Zoll","das Handgepäck"],"a":0},
  {"k":"fill","q":"Ich möchte einen Koffer ___.","a":"aufgeben","hint":"يسلّم"},
  {"k":"fill","q":"Das Gate ist B ___.","a":"zwölf","hint":"١٢"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Wann","der","Abflug"],"a":"Wann ist der Abflug"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wo ist die Sicherheitskontrolle?"}
 ],
 "speak":"Ich fliege nach Frankfurt und möchte zwei Koffer aufgeben."
},
{
 "id":"trv-2","level":"TRV","n":2,
 "de":"Mit dem Zug fahren","ar":"السفر بالقطر",
 "goal":"تشتري تذكرة قطر، تعرف الرصيف، وتغيّر القطر.",
 "vocab":[
  ["der Bahnhof","محطة القطر","مذكر"],
  ["der Zug","القطر","مذكر"],
  ["die Fahrkarte","التذكرة","مؤنث"],
  ["das Gleis","الرصيف / الخط","محايد"],
  ["umsteigen","يغيّر القطر","فعل منفصل"],
  ["der Anschluss","القطر الموصل","مذكر"],
  ["die Reservierung","الحجز","مؤنث"],
  ["pünktlich","في الميعاد","صفة"],
  ["die Abfahrt","القيام / المغادرة","مؤنث"],
  ["der Schaffner","الكمسري","مذكر"]
 ],
 "grammar":{
  "t":"mit + الحالة الثالثة لوسيلة المواصلات",
  "b":"Ich fahre mit dem Zug. · Ich fahre mit der Bahn nach Berlin. · Mit dem Auto dauert es länger.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich fahre mit dem Zug nach Berlin.","بسافر برلين بالقطر."],
   ["Mit dem Auto dauert es länger.","بالعربية بياخد وقت أطول."],
   ["Der Zug fährt um acht ab.","القطر بيقوم ٨."]
  ]}
 },
 "dialog":{"t":"في محطة القطر","lines":[
  ["Ahmed","Eine Fahrkarte nach Berlin, bitte.","تذكرة لبرلين لو سمحت."],
  ["Schalter","Hin und zurück oder nur hin?","ذهاب وعودة ولا ذهاب بس؟"],
  ["Ahmed","Nur hin, zweite Klasse. Muss ich umsteigen?","ذهاب بس، درجة تانية. لازم أغير قطر؟"],
  ["Schalter","Ja, in Hannover. Sie haben zwölf Minuten für den Anschluss.","أيوه، في هانوفر. عندك ١٢ دقيقة للقطر الموصل."],
  ["Ahmed","Von welchem Gleis fährt der Zug?","القطر بيقوم من رصيف كام؟"],
  ["Schalter","Gleis sieben, Abfahrt neun Uhr fünfzehn. Der Zug ist pünktlich.","رصيف ٧، القيام ٩:١٥. القطر في الميعاد."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه معنى «umsteigen»؟","o":["يغيّر القطر","يشتري تذكرة","يقعد في مكانه","يتأخر"],"a":0},
  {"k":"fill","q":"Ich fahre mit ___ Zug.","a":"dem","hint":"أداة في الحالة الثالثة"},
  {"k":"fill","q":"Der Zug fährt von Gleis ___.","a":"sieben","hint":"٧"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["nach","Ich","mit","Berlin","fahre","dem","Zug"],"a":"Ich fahre mit dem Zug nach Berlin"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Muss ich umsteigen?"}
 ],
 "speak":"Ich fahre mit dem Zug nach Berlin und muss in Hannover umsteigen."
},
{
 "id":"trv-3","level":"TRV","n":3,
 "de":"Bus und Tram","ar":"الباص والترام",
 "goal":"تركب الباص، تشتري التذكرة، وتعرف تنزل في المحطة الصح.",
 "vocab":[
  ["die Haltestelle","موقف الباص","مؤنث"],
  ["die Linie","خط السير","مؤنث"],
  ["der Fahrplan","جدول المواعيد","مذكر"],
  ["einsteigen","يركب","فعل منفصل"],
  ["aussteigen","ينزل","فعل منفصل"],
  ["entwerten","يختم التذكرة","فعل منتظم"],
  ["der Automat","الماكينة","مذكر"],
  ["die Richtung","الاتجاه","مؤنث"],
  ["der Anschluss","المواصلة","مذكر"],
  ["die Fahrt","الرحلة / المشوار","مؤنث"]
 ],
 "grammar":{
  "t":"الأفعال المنفصلة: einsteigen / aussteigen / umsteigen",
  "b":"Ich steige am Hauptbahnhof ein. · Ich steige an der dritten Haltestelle aus. · Steigen Sie hier um.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich steige am Hauptbahnhof ein.","بركب في المحطة الرئيسية."],
   ["Ich steige an der dritten Haltestelle aus.","بنزل في الموقف التالت."],
   ["Steigen Sie hier um.","غيّر هنا."]
  ]}
 },
 "dialog":{"t":"عند موقف الباص","lines":[
  ["Ahmed","Entschuldigung, fährt diese Linie zum Hauptbahnhof?","لو سمحت، الخط ده بيروح المحطة الرئيسية؟"],
  ["Fahrgast","Nein, dafür nehmen Sie die Linie vier.","لأ، خد الخط ٤."],
  ["Ahmed","Wo kaufe ich die Fahrkarte?","أشتري التذكرة منين؟"],
  ["Fahrgast","Am Automaten oder in der App. Sie müssen sie entwerten.","من الماكينة أو من التطبيق. لازم تختمها."],
  ["Ahmed","Wie viele Haltestellen sind es?","كام موقف؟"],
  ["Fahrgast","Fünf. Steigen Sie an der Haltestelle Rathaus aus.","خمسة. انزل في موقف البلدية."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي لازم تعمله في التذكرة؟","o":["entwerten","wegwerfen","unterschreiben","kopieren"],"a":0},
  {"k":"fill","q":"Ich steige an der dritten Haltestelle ___.","a":"aus","hint":"ينزل"},
  {"k":"fill","q":"Die Fahrkarte kaufe ich am ___.","a":"Automaten","hint":"الماكينة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["diese","Fährt","zum","Linie","Hauptbahnhof"],"a":"Fährt diese Linie zum Hauptbahnhof"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Steigen Sie hier um."}
 ],
 "speak":"Ich steige in die Linie vier ein und an der Haltestelle Rathaus aus."
},
{
 "id":"trv-4","level":"TRV","n":4,
 "de":"Taxi und Fahrdienst","ar":"التاكسي والتوصيل",
 "goal":"تطلب تاكسي، تقول العنوان، وتفهم السعر والوقت.",
 "vocab":[
  ["das Taxi","التاكسي","محايد"],
  ["der Fahrer","السواق","مذكر"],
  ["das Ziel","الوجهة","محايد"],
  ["die Adresse","العنوان","مؤنث"],
  ["der Preis","السعر","مذكر"],
  ["das Trinkgeld","البقشيش","محايد"],
  ["anhalten","يوقف","فعل منفصل"],
  ["der Stau","الزحمة","مذكر"],
  ["die Fahrt","المشوار","مؤنث"],
  ["die Ankunft","الوصول","مؤنث"]
 ],
 "grammar":{
  "t":"إلى + مكان: zum / zur / nach",
  "b":"Zum Flughafen, bitte. · Zur Messe, bitte. · Nach Kreuzberg, bitte.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Zum Flughafen, bitte.","المطار لو سمحت."],
   ["Zur Messe, bitte.","المعرض لو سمحت."],
   ["Wie lange dauert die Fahrt?","المشوار بياخد قد إيه؟"]
  ]}
 },
 "dialog":{"t":"في التاكسي","lines":[
  ["Ahmed","Guten Abend, zum Hotel Adler, bitte.","مساء الخير، فندق أدلر لو سمحت."],
  ["Fahrer","Haben Sie die Adresse? Die Straße gibt es zweimal.","معاك العنوان؟ الشارع ده موجود مرتين."],
  ["Ahmed","Ja, Königstraße achtzehn.","أيوه، كونيج شتراسه ١٨."],
  ["Fahrer","Gut. Es gibt gerade einen Stau, die Fahrt dauert etwa dreißig Minuten.","تمام. فيه زحمة حاليًا، المشوار حوالي ٣٠ دقيقة."],
  ["Ahmed","Was kostet die Fahrt ungefähr?","المشوار بيتكلف حوالي كام؟"],
  ["Fahrer","Etwa fünfundzwanzig Euro. Sie können mit Karte zahlen.","حوالي ٢٥ يورو. تقدر تدفع بالكارت."]
 ]},
 "ex":[
  {"k":"mcq","q":"ليه السواق سأل عن العنوان؟","o":["weil die Straße zweimal existiert","weil das Taxi kaputt ist","weil er kein Geld hat","weil es regnet"],"a":0},
  {"k":"fill","q":"___ Flughafen, bitte.","a":"Zum","hint":"إلى (مذكر)"},
  {"k":"fill","q":"Es gibt gerade einen ___.","a":"Stau","hint":"الزحمة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["zum","Fahren","wir","Hotel","bitte"],"a":"Fahren wir bitte zum Hotel"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie lange dauert die Fahrt?"}
 ],
 "speak":"Zum Hotel Adler, bitte. Wie lange dauert die Fahrt?"
},
{
 "id":"trv-5","level":"TRV","n":5,
 "de":"Im Hotel einchecken","ar":"الشيك إن في الفندق",
 "goal":"تعمل شيك إن، تطلب غرفة، وتسأل عن الفطار والخروج.",
 "vocab":[
  ["das Hotel","الفندق","محايد"],
  ["die Reservierung","الحجز","مؤنث"],
  ["das Einzelzimmer","غرفة فردية","محايد"],
  ["der Schlüssel","المفتاح","مذكر"],
  ["die Rezeption","الاستقبال","مؤنث"],
  ["das Frühstück","الفطار","محايد"],
  ["die Nacht","الليلة","مؤنث"],
  ["auschecken","يعمل خروج","فعل منفصل"],
  ["das Gepäck","الشنط","محايد"],
  ["die Rechnung","الفاتورة","مؤنث"]
 ],
 "grammar":{
  "t":"für + المدة والحالة الرابعة: für zwei Nächte",
  "b":"Ich habe ein Zimmer für zwei Nächte reserviert. · Für eine Nacht kostet es achtzig Euro. · Das Frühstück ist im Preis.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ein Zimmer für zwei Nächte, bitte.","غرفة لمدة ليلتين لو سمحت."],
   ["Das Frühstück ist inklusive.","الفطار شامل."],
   ["Um elf Uhr muss ich auschecken.","الساعة ١١ لازم أعمل خروج."]
  ]}
 },
 "dialog":{"t":"على الاستقبال","lines":[
  ["Ahmed","Guten Abend, ich habe eine Reservierung.","مساء الخير، عندي حجز."],
  ["Rezeption","Auf welchen Namen?","باسم مين؟"],
  ["Ahmed","Auf Maged, für zwei Nächte.","باسم ماجد، لمدة ليلتين."],
  ["Rezeption","Ein Einzelzimmer, dritter Stock. Der Schlüssel ist für Zimmer dreihundertvier.","غرفة فردية، الدور التالت. المفتاح للغرفة ٣٠٤."],
  ["Ahmed","Ist das Frühstück inklusive?","الفطار شامل؟"],
  ["Rezeption","Ja, von sieben bis zehn. Auschecken bis elf Uhr.","أيوه، من ٧ لـ١٠. الخروج لحد ١١."]
 ]},
 "ex":[
  {"k":"mcq","q":"لحد الساعة كام لازم تعمل خروج؟","o":["elf Uhr","sieben Uhr","zehn Uhr","zwölf Uhr"],"a":0},
  {"k":"fill","q":"Ich habe ein Zimmer für zwei ___ reserviert.","a":"Nächte","hint":"ليالي"},
  {"k":"fill","q":"Ist das Frühstück ___?","a":"inklusive","hint":"شامل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["eine","habe","Ich","Reservierung"],"a":"Ich habe eine Reservierung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das Frühstück ist inklusive."}
 ],
 "speak":"Ich habe ein Einzelzimmer für zwei Nächte reserviert und möchte um elf auschecken."
},
{
 "id":"trv-6","level":"TRV","n":6,
 "de":"Nach dem Weg fragen","ar":"السؤال عن الاتجاهات",
 "goal":"تسأل عن الطريق، تفهم الاتجاهات، وتعرف القريب والبعيد.",
 "vocab":[
  ["der Weg","الطريق","مذكر"],
  ["geradeaus","على طول","ظرف"],
  ["links","شمال","ظرف"],
  ["rechts","يمين","ظرف"],
  ["die Kreuzung","التقاطع","مؤنث"],
  ["die Ampel","إشارة المرور","مؤنث"],
  ["in der Nähe","قريب","تعبير"],
  ["weit","بعيد","صفة"],
  ["die Karte","الخريطة","مؤنث"],
  ["die Straße","الشارع","مؤنث"]
 ],
 "grammar":{
  "t":"الأمر للإرشاد: Gehen Sie ... / Nehmen Sie ...",
  "b":"Gehen Sie geradeaus bis zur Ampel. · Nehmen Sie die zweite Straße links. · Es ist gleich um die Ecke.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Gehen Sie geradeaus.","امشي على طول."],
   ["Die zweite Straße links.","تاني شارع شمال."],
   ["Es ist gleich um die Ecke.","على أول ناصية."]
  ]}
 },
 "dialog":{"t":"في الشارع","lines":[
  ["Ahmed","Entschuldigung, wie komme ich zum Museum?","لو سمحت، أوصل المتحف إزاي؟"],
  ["Passantin","Gehen Sie geradeaus bis zur Ampel, dann rechts.","امشي على طول لحد الإشارة، وبعدها يمين."],
  ["Ahmed","Ist es weit?","بعيد؟"],
  ["Passantin","Nein, etwa zehn Minuten zu Fuß.","لأ، حوالي ١٠ دقايق مشي."],
  ["Ahmed","Gibt es hier in der Nähe eine Haltestelle?","فيه موقف قريب من هنا؟"],
  ["Passantin","Ja, gleich hinter der Kreuzung.","أيوه، على طول بعد التقاطع."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه معنى «geradeaus»؟","o":["على طول","ارجع","قف","لف"],"a":0},
  {"k":"fill","q":"Gehen Sie ___ bis zur Ampel.","a":"geradeaus","hint":"على طول"},
  {"k":"fill","q":"Es ist etwa zehn Minuten zu ___.","a":"Fuß","hint":"مشي"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["komme","Wie","zum","ich","Museum"],"a":"Wie komme ich zum Museum"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Es ist gleich um die Ecke."}
 ],
 "speak":"Wie komme ich zum Museum? Gehen Sie geradeaus bis zur Ampel."
},
{
 "id":"trv-7","level":"TRV","n":7,
 "de":"Ein Auto mieten","ar":"تأجير عربية",
 "goal":"تأجر عربية، تفهم التأمين والبنزين وشروط الإرجاع.",
 "vocab":[
  ["mieten","يأجر","فعل منتظم"],
  ["der Führerschein","رخصة السواقة","مذكر"],
  ["die Versicherung","التأمين","مؤنث"],
  ["der Kilometer","الكيلومتر","مذكر"],
  ["der Tank","التانك","مذكر"],
  ["voll","ممتلئ / كامل","صفة"],
  ["die Kaution","التأمين المالي","مؤنث"],
  ["zurückgeben","يرجّع","فعل منفصل"],
  ["der Vertrag","العقد","مذكر"],
  ["die Panne","العطل","مؤنث"]
 ],
 "grammar":{
  "t":"مقارنة: so ... wie / mehr als",
  "b":"Der Kleinwagen ist so teuer wie der Kombi. · Volltanken ist billiger als am Flughafen. · Die Kaution ist höher als letztes Jahr.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Volltanken ist billiger.","تملا التانك أرخص."],
   ["Die Kaution ist höher als letztes Jahr.","التأمين المالي أعلى من السنة اللي فاتت."],
   ["Der Wagen ist so teuer wie der andere.","العربية بنفس سعر التانية."]
  ]}
 },
 "dialog":{"t":"في مكتب التأجير","lines":[
  ["Ahmed","Ich möchte für drei Tage ein Auto mieten.","عايز أأجر عربية ٣ أيام."],
  ["Mitarbeiter","Haben Sie einen Führerschein aus Deutschland oder einen internationalen?","معاك رخصة ألمانية ولا دولية؟"],
  ["Ahmed","Einen internationalen. Ist die Versicherung inklusive?","دولية. التأمين شامل؟"],
  ["Mitarbeiter","Ja, mit dreihundert Euro Selbstbeteiligung. Die Kaution ist fünfhundert Euro.","أيوه، بتحمل ٣٠٠ يورو. التأمين المالي ٥٠٠ يورو."],
  ["Ahmed","Wie viel Benzin ist im Tank?","التانك فيه بنزين قد إيه؟"],
  ["Mitarbeiter","Der Tank ist voll. Geben Sie das Auto bitte voll zurück.","التانك مليان. رجّع العربية مليانة لو سمحت."]
 ]},
 "ex":[
  {"k":"mcq","q":"البنزين بترجّع العربية إزاي؟","o":["voll","leer","halb","mit Diesel"],"a":0},
  {"k":"fill","q":"Ich möchte ein Auto ___.","a":"mieten","hint":"يأجر"},
  {"k":"fill","q":"Die ___ ist fünfhundert Euro.","a":"Kaution","hint":"التأمين المالي"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ein","möchte","Auto","Ich","mieten"],"a":"Ich möchte ein Auto mieten"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Tank ist voll."}
 ],
 "speak":"Ich möchte für drei Tage ein Auto mieten und gebe es voll zurück."
},
{
 "id":"trv-8","level":"TRV","n":8,
 "de":"Am Bahnsteig","ar":"على رصيف القطر",
 "goal":"تلاقي الرصيف والعربية، تفهم الإعلانات، وتلحق القطر.",
 "vocab":[
  ["der Bahnsteig","رصيف القطر","مذكر"],
  ["das Gleis","الخط","محايد"],
  ["der Wagen","العربية","مذكر"],
  ["der Platz","المكان / المقعد","مذكر"],
  ["die Durchsage","الإعلان الصوتي","مؤنث"],
  ["warten","يستنى","فعل منتظم"],
  ["die Tür","الباب","مؤنث"],
  ["der Anschluss","القطر الموصل","مذكر"],
  ["die Verspätung","التأخير","مؤنث"],
  ["die Abfahrt","القيام","مؤنث"]
 ],
 "grammar":{
  "t":"الجملة الثانوية مع dass بعد الإعلانات",
  "b":"Die Durchsage sagt, dass der Zug zehn Minuten Verspätung hat. · Ich höre, dass das Gleis geändert wurde.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Der Zug hat zehn Minuten Verspätung.","القطر متأخر ١٠ دقايق."],
   ["Das Gleis wurde geändert.","الرصيف اتغير."],
   ["Bitte am Bahnsteig warten.","استنى على الرصيف."]
  ]}
 },
 "dialog":{"t":"على الرصيف","lines":[
  ["Ahmed","Entschuldigung, fährt dieser Zug nach München?","لو سمحت، القطر ده بيروح ميونخ؟"],
  ["Fahrgast","Ja, aber er hat heute zwanzig Minuten Verspätung.","أيوه، بس النهاردة متأخر ٢٠ دقيقة."],
  ["Ahmed","Steht das auf der Anzeige?","ده مكتوب على الشاشة؟"],
  ["Fahrgast","Ja, und die Durchsage sagt, dass das Gleis geändert wurde.","أيوه، والإعلان بيقول إن الرصيف اتغير."],
  ["Ahmed","Auf welchem Gleis fährt er jetzt?","بيقوم من رصيف كام دلوقتي؟"],
  ["Fahrgast","Gleis neun. Wagen fünf, direkt vorne.","رصيف ٩. العربية ٥، قدام على طول."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي اتغير؟","o":["das Gleis","der Preis","die Fahrkarte","der Wagen"],"a":0},
  {"k":"fill","q":"Der Zug hat zwanzig Minuten ___.","a":"Verspätung","hint":"تأخير"},
  {"k":"fill","q":"Auf welchem ___ fährt er jetzt?","a":"Gleis","hint":"رصيف / خط"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["nach","dieser","Fährt","München","Zug"],"a":"Fährt dieser Zug nach München"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Zug hat zwanzig Minuten Verspätung."}
 ],
 "speak":"Mein Zug hat zwanzig Minuten Verspätung und fährt von Gleis neun."
},
{
 "id":"trv-9","level":"TRV","n":9,
 "de":"Verspätung und Ausfall","ar":"التأخير والإلغاء",
 "goal":"تتعامل مع قطر متأخر أو ملغي، وتطلب تعويض أو حجز بديل.",
 "vocab":[
  ["die Verspätung","التأخير","مؤنث"],
  ["der Ausfall","الإلغاء","مذكر"],
  ["ausfallen","يتلغي","فعل منفصل"],
  ["streichen","يلغي","فعل شاذ"],
  ["die Entschädigung","التعويض","مؤنث"],
  ["der Ersatz","البديل","مذكر"],
  ["die Information","مكتب الاستعلامات","مؤنث"],
  ["die Umbuchung","تغيير الحجز","مؤنث"],
  ["der Grund","السبب","مذكر"],
  ["die Erstattung","استرداد الفلوس","مؤنث"]
 ],
 "grammar":{
  "t":"weil + السبب في نهاية الجملة",
  "b":"Ich komme später, weil der Zug ausgefallen ist. · Ich brauche eine Umbuchung, weil ich einen Termin habe.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Der Zug ist ausgefallen.","القطر اتلغى."],
   ["Ich brauche eine Umbuchung.","محتاج أغير الحجز."],
   ["Ich bekomme eine Entschädigung.","هاخد تعويض."]
  ]}
 },
 "dialog":{"t":"في مكتب الاستعلامات","lines":[
  ["Ahmed","Mein Zug nach Hamburg ist ausgefallen.","قطري لهامبورج اتلغى."],
  ["Mitarbeiter","Das tut mir leid. Wir haben einen Ersatz in einer Stunde.","أنا آسف. عندنا بديل بعد ساعة."],
  ["Ahmed","Ich habe aber einen Termin um drei.","بس عندي ميعاد الساعة ٣."],
  ["Mitarbeiter","Dann buche ich Sie auf den ICE um, Abfahrt in zwanzig Minuten.","يبقى أحولك على القطر السريع، القيام بعد ٢٠ دقيقة."],
  ["Ahmed","Bekomme ich eine Entschädigung?","هاخد تعويض؟"],
  ["Mitarbeiter","Bei einer Stunde Verspätung ja, fünfundzwanzig Prozent. Das Formular ist online.","لو التأخير ساعة أيوه، ٢٥٪. الاستمارة أونلاين."]
 ]},
 "ex":[
  {"k":"mcq","q":"التعويض كام لو التأخير ساعة؟","o":["fünfundzwanzig Prozent","fünfzig Prozent","zehn Prozent","nichts"],"a":0},
  {"k":"fill","q":"Mein Zug ist ___.","a":"ausgefallen","hint":"اتلغى"},
  {"k":"fill","q":"Ich brauche eine ___.","a":"Umbuchung","hint":"تغيير الحجز"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["nach","Zug","Mein","ist","Hamburg","ausgefallen"],"a":"Mein Zug nach Hamburg ist ausgefallen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Bekomme ich eine Entschädigung?"}
 ],
 "speak":"Mein Zug ist ausgefallen, deshalb brauche ich eine Umbuchung und eine Entschädigung."
},
{
 "id":"trv-10","level":"TRV","n":10,
 "de":"Gepäck verloren","ar":"الشنطة الضايعة",
 "goal":"تبلّغ عن شنطة ضايعة، توصفها، وتفهم التعويض.",
 "vocab":[
  ["das Gepäck","الشنط","محايد"],
  ["verloren","ضايع","صفة"],
  ["die Anzeige","الشاشة / الإعلان","مؤنث"],
  ["der Schalter","الشباك","مذكر"],
  ["der Beleg","الإيصال","مذكر"],
  ["die Entschädigung","التعويض","مؤنث"],
  ["das Fundbüro","مكتب المفقودات","محايد"],
  ["melden","يبلّغ","فعل منتظم"],
  ["beschreiben","يوصف","فعل شاذ"],
  ["die Nummer","الرقم","مؤنث"]
 ],
 "grammar":{
  "t":"وصف شيء: ein schwarzer Koffer mit einem roten Band",
  "b":"Es ist ein schwarzer Koffer. · Er hat ein rotes Band. · Mein Koffer ist groß und schwer.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Es ist ein schwarzer Koffer.","دي شنطة سودا."],
   ["Er hat ein rotes Band.","عليها شريط أحمر."],
   ["Ich habe sie am Band zwei aufgegeben.","سلمتها على بند ٢."]
  ]}
 },
 "dialog":{"t":"في مكتب المفقودات","lines":[
  ["Ahmed","Mein Koffer ist nicht angekommen.","شنطتي مجتش."],
  ["Mitarbeiter","Haben Sie den Beleg vom Check-in?","معاك إيصال الشيك إن؟"],
  ["Ahmed","Ja, hier. Der Flug war LH vier hundert zwölf.","أيوه، اهو. رقم الرحلة أربعة واحد اتنين."],
  ["Mitarbeiter","Wie sieht der Koffer aus?","الشنطة شكلها إيه؟"],
  ["Ahmed","Schwarz, groß, mit einem roten Band.","سودا، كبيرة، وعليها شريط أحمر."],
  ["Mitarbeiter","Wir melden uns innerhalb von zwei Tagen. Die Nummer für die Entschädigung steht hier.","هنتواصل معاك خلال يومين. رقم التعويض مكتوب هنا."]
 ]},
 "ex":[
  {"k":"mcq","q":"فين بتبلّغ عن الشنطة الضايعة؟","o":["am Schalter für verlorenes Gepäck","am Gate","im Hotel","am Zoll"],"a":0},
  {"k":"fill","q":"Mein Koffer ist nicht ___.","a":"angekommen","hint":"وصلت"},
  {"k":"fill","q":"Wie ___ der Koffer aus?","a":"sieht","hint":"شكله إيه"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Mein","nicht","Koffer","angekommen"],"a":"Mein Koffer ist nicht angekommen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie sieht der Koffer aus?"}
 ],
 "speak":"Mein Koffer ist nicht angekommen. Es ist ein schwarzer Koffer mit einem roten Band."
}
]

TRACKS.append({"id":"trv","name":"ألماني السفر","desc":"مطار، قطر، باص، فندق، اتجاهات وتأجير عربية","lessons":TRV_LESSONS})

DAY_LESSONS = [
{
 "id":"day-1","level":"DAY","n":1,
 "de":"Im Supermarkt","ar":"في السوبرماركت",
 "goal":"تتسوق، تلاقي الحاجة، وتدفع من الكاشير صح.",
 "vocab":[
  ["der Supermarkt","السوبرماركت","مذكر"],
  ["der Einkaufswagen","عربة التسوق","مذكر"],
  ["das Regal","الرف","محايد"],
  ["die Kasse","الكاشير","مؤنث"],
  ["die Tüte","الكيس","مؤنث"],
  ["wiegen","يوزن","فعل منتظم"],
  ["das Angebot","العرض","محايد"],
  ["bar","كاش","ظرف"],
  ["der Kassenzettel","إيصال الشراء","مذكر"],
  ["die Karte","الكارت","مؤنث"]
 ],
 "grammar":{
  "t":"الكمية: ein Kilo / eine Flasche / ein Paket",
  "b":"Ich nehme ein Kilo Tomaten. · Eine Flasche Wasser, bitte. · Ein Paket Kaffee.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich nehme ein Kilo Tomaten.","هاخد كيلو طماطم."],
   ["Eine Flasche Wasser, bitte.","إزازة مياه لو سمحت."],
   ["Wo ist das Angebot?","العرض فين؟"]
  ]}
 },
 "dialog":{"t":"في السوبرماركت","lines":[
  ["Ahmed","Entschuldigung, wo finde ich das Mehl?","لو سمحت، ألاقي الدقيق فين؟"],
  ["Mitarbeiter","Regal fünf, neben dem Zucker.","رف ٥، جنب السكر."],
  ["Ahmed","Danke. Wiegen Sie das Obst hier?","شكرًا. الفاكهة بتتوزن هنا؟"],
  ["Mitarbeiter","Ja, an der Waage dort. Und nehmen Sie einen Einkaufswagen.","أيوه، على الميزان هناك. وخد عربة تسوق."],
  ["Ahmed","Zahlen Sie bar oder mit Karte?","بتدفعوا كاش ولا كارت؟"],
  ["Mitarbeiter","Beides. Den Kassenzettel brauchen Sie für die Rückgabe.","الاتنين. الإيصال محتاجه لو رجّعت حاجة."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي محتاجه لو رجّعت حاجة؟","o":["der Kassenzettel","die Tüte","der Wagen","das Regal"],"a":0},
  {"k":"fill","q":"Ich nehme ein ___ Tomaten.","a":"Kilo","hint":"كيلو"},
  {"k":"fill","q":"Wo finde ich das ___?","a":"Mehl","hint":"الدقيق"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["eine","nehme","Ich","Flasche","Wasser"],"a":"Ich nehme eine Flasche Wasser"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wo finde ich das Mehl?"}
 ],
 "speak":"Ich nehme ein Kilo Tomaten und eine Flasche Wasser."
},
{
 "id":"day-2","level":"DAY","n":2,
 "de":"In der Bäckerei","ar":"في المخبز",
 "goal":"تشتري عيش وحلويات، وتسأل عن الطازة والطلب المسبق.",
 "vocab":[
  ["die Bäckerei","المخبز","مؤنث"],
  ["das Brot","العيش","محايد"],
  ["das Brötchen","القرص الصغير","محايد"],
  ["frisch","طازة","صفة"],
  ["die Torte","التورتة","مؤنث"],
  ["die Bestellung","الطلب","مؤنث"],
  ["abholen","يستلم","فعل منفصل"],
  ["das Stück","القطعة","محايد"],
  ["die Tüte","الكيس","مؤنث"],
  ["das Mehl","الدقيق","محايد"]
 ],
 "grammar":{
  "t":"الجمع مع الأعداد: zwei Brötchen / drei Stück",
  "b":"Ich möchte zwei Brötchen. · Drei Stück Kuchen, bitte. · Ein Brot, bitte.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich möchte zwei Brötchen.","عايز قرصين."],
   ["Drei Stück Kuchen, bitte.","٣ قطع كيك لو سمحت."],
   ["Ist das Brot frisch?","العيش طازة؟"]
  ]}
 },
 "dialog":{"t":"في المخبز","lines":[
  ["Ahmed","Guten Morgen, ist das Brot heute frisch?","صباح الخير، العيش النهاردة طازة؟"],
  ["Bäckerin","Ja, es kommt gerade aus dem Ofen.","أيوه، لسه خارج من الفرن."],
  ["Ahmed","Dann nehme ich ein Brot und vier Brötchen.","يبقى هاخد عيش و٤ قرص."],
  ["Bäckerin","Möchten Sie eine Tüte?","عايز كيس؟"],
  ["Ahmed","Ja, bitte. Kann ich eine Torte für Samstag bestellen?","أيوه لو سمحت. أقدر أطلب تورتة للسبت؟"],
  ["Bäckerin","Gern. Bestellen Sie bis Donnerstag, dann können Sie sie Samstag abholen.","بكل سرور. اطلب لحد الخميس وتستلمها السبت."]
 ]},
 "ex":[
  {"k":"mcq","q":"إمتى تقدر تستلم التورتة؟","o":["am Samstag","am Donnerstag","am Montag","sofort"],"a":0},
  {"k":"fill","q":"Ist das Brot ___?","a":"frisch","hint":"طازة"},
  {"k":"fill","q":"Ich nehme vier ___.","a":"Brötchen","hint":"قرص صغير"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["zwei","möchte","Ich","Brötchen"],"a":"Ich möchte zwei Brötchen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das Brot ist heute frisch."}
 ],
 "speak":"Ich möchte ein Brot und vier Brötchen, und eine Torte für Samstag bestellen."
},
{
 "id":"day-3","level":"DAY","n":3,
 "de":"Im Restaurant bestellen","ar":"الطلب في المطعم",
 "goal":"تطلب أكل، تسأل عن المكونات، وتقسّم الحساب.",
 "vocab":[
  ["die Speisekarte","قائمة الأكل","مؤنث"],
  ["bestellen","يطلب","فعل منتظم"],
  ["die Vorspeise","المقبلات","مؤنث"],
  ["das Hauptgericht","الطبق الرئيسي","محايد"],
  ["die Rechnung","الفاتورة","مؤنث"],
  ["getrennt","منفصل","ظرف"],
  ["der Kellner","الجرسون","مذكر"],
  ["die Empfehlung","التوصية","مؤنث"],
  ["ohne","بدون","حرف جر"],
  ["das Trinkgeld","البقشيش","محايد"]
 ],
 "grammar":{
  "t":"ohne + الحالة الرابعة: ohne Zwiebeln",
  "b":"Ich möchte das Gericht ohne Zwiebeln. · Ohne Fleisch, bitte. · Mit oder ohne Eis?",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ohne Zwiebeln, bitte.","بدون بصل لو سمحت."],
   ["Was empfehlen Sie?","بتنصح بإيه؟"],
   ["Wir zahlen getrennt.","هندفع كل واحد لوحده."]
  ]}
 },
 "dialog":{"t":"في المطعم","lines":[
  ["Kellner","Guten Abend, haben Sie schon gewählt?","مساء الخير، اخترتوا؟"],
  ["Ahmed","Was empfehlen Sie als Hauptgericht?","بتنصح بإيه كطبق رئيسي؟"],
  ["Kellner","Der Fisch mit Gemüse ist heute sehr gut.","السمك بالخضار النهاردة حلو جدًا."],
  ["Ahmed","Nehme ich. Aber ohne Zwiebeln, bitte.","هاخده. بس بدون بصل لو سمحت."],
  ["Kellner","Gern. Und zu trinken?","بكل سرور. وتشرب إيه؟"],
  ["Ahmed","Ein Wasser. Und wir zahlen getrennt, bitte.","مياه. وهندفع كل واحد لوحده لو سمحت."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه الطبق اللي اتنصح بيه؟","o":["der Fisch mit Gemüse","die Suppe","das Schnitzel","der Salat"],"a":0},
  {"k":"fill","q":"Ich möchte das Gericht ___ Zwiebeln.","a":"ohne","hint":"بدون"},
  {"k":"fill","q":"Wir zahlen ___, bitte.","a":"getrennt","hint":"منفصل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["empfehlen","Was","Sie"],"a":"Was empfehlen Sie"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wir zahlen getrennt, bitte."}
 ],
 "speak":"Was empfehlen Sie? Ich nehme den Fisch ohne Zwiebeln."
},
{
 "id":"day-4","level":"DAY","n":4,
 "de":"Bei der Post","ar":"في مكتب البريد",
 "goal":"تبعت طرد أو خطاب، تعرف السعر، وتتبع الإرسالية.",
 "vocab":[
  ["die Post","مكتب البريد","مؤنث"],
  ["das Paket","الطرد","محايد"],
  ["der Brief","الخطاب","مذكر"],
  ["die Briefmarke","الطابع","مؤنث"],
  ["verschicken","يرسل","فعل منتظم"],
  ["die Sendungsnummer","رقم الإرسالية","مؤنث"],
  ["abholen","يستلم","فعل منفصل"],
  ["die Filiale","الفرع","مؤنث"],
  ["der Preis","السعر","مذكر"],
  ["die Quittung","الإيصال","مؤنث"]
 ],
 "grammar":{
  "t":"nach + البلد / in + البلد: nach Ägypten, in die Schweiz",
  "b":"Ich schicke das Paket nach Ägypten. · Ich schicke den Brief in die Schweiz. · Wie lange dauert es nach Kairo?",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich schicke das Paket nach Ägypten.","ببعت الطرد مصر."],
   ["Wie lange dauert es nach Kairo?","بياخد قد إيه للقاهرة؟"],
   ["Ich brauche eine Quittung.","محتاج إيصال."]
  ]}
 },
 "dialog":{"t":"على شباك البريد","lines":[
  ["Ahmed","Guten Tag, ich möchte dieses Paket nach Ägypten schicken.","نهارك سعيد، عايز أبعت الطرد ده مصر."],
  ["Mitarbeiter","Stellen Sie es auf die Waage. Es wiegt zwei Kilo.","حطه على الميزان. وزنه ٢ كيلو."],
  ["Ahmed","Wie lange dauert es?","بياخد قد إيه؟"],
  ["Mitarbeiter","Etwa zehn Tage. Mit Sendungsnummer können Sie es verfolgen.","حوالي ١٠ أيام. برقم الإرسالية تقدر تتابعه."],
  ["Ahmed","Was kostet das?","بيكلف كام؟"],
  ["Mitarbeiter","Vierzehn Euro. Die Quittung bekommen Sie gleich.","١٤ يورو. الإيصال هتاخده حالًا."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي يخليك تتابع الطرد؟","o":["die Sendungsnummer","die Briefmarke","die Waage","der Brief"],"a":0},
  {"k":"fill","q":"Ich schicke das Paket ___ Ägypten.","a":"nach","hint":"حرف جر للبلد"},
  {"k":"fill","q":"Das Paket wiegt zwei ___.","a":"Kilo","hint":"كيلو"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Paket","möchte","Ich","dieses","schicken"],"a":"Ich möchte dieses Paket schicken"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie lange dauert es nach Kairo?"}
 ],
 "speak":"Ich möchte dieses Paket nach Ägypten schicken und brauche eine Quittung."
},
{
 "id":"day-5","level":"DAY","n":5,
 "de":"Beim Friseur","ar":"عند الحلاق",
 "goal":"تحجز عند الحلاق، تقول القصّة اللي عايزها، وتفهم السعر.",
 "vocab":[
  ["der Friseur","الحلاق","مذكر"],
  ["der Haarschnitt","قص الشعر","مذكر"],
  ["waschen","يغسل","فعل منتظم"],
  ["schneiden","يقص","فعل شاذ"],
  ["kurz","قصير","صفة"],
  ["die Farbe","اللون / الصبغة","مؤنث"],
  ["der Termin","الميعاد","مذكر"],
  ["warten","يستنى","فعل منتظم"],
  ["der Spiegel","المراية","مذكر"],
  ["das Ergebnis","النتيجة","محايد"]
 ],
 "grammar":{
  "t":"ein bisschen / etwas + صفة: ein bisschen kürzer",
  "b":"Bitte ein bisschen kürzer. · Nur die Seiten, nicht oben. · Etwas mehr Volumen.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Bitte ein bisschen kürzer.","أقصر شوية لو سمحت."],
   ["Nur die Seiten, bitte.","الجوانب بس لو سمحت."],
   ["Nicht zu kurz.","مش قصير أوي."]
  ]}
 },
 "dialog":{"t":"في صالون الحلاقة","lines":[
  ["Ahmed","Guten Tag, ich habe einen Termin um fünf.","نهارك سعيد، عندي ميعاد الساعة ٥."],
  ["Friseurin","Setzen Sie sich. Wie möchten Sie es?","اقعد. عايزه إزاي؟"],
  ["Ahmed","Ein bisschen kürzer, aber nicht zu kurz.","أقصر شوية، بس مش قصير أوي."],
  ["Friseurin","Soll ich die Seiten mit der Maschine schneiden?","أقص الجوانب بالماكينة؟"],
  ["Ahmed","Ja, und oben nur mit der Schere.","أيوه، وفوق بالمقص بس."],
  ["Friseurin","Gut. Waschen auch? Dann sind es zusammen fünfundzwanzig Euro.","تمام. أغسل كمان؟ يبقى الإجمالي ٢٥ يورو."]
 ]},
 "ex":[
  {"k":"mcq","q":"إزاي عايز فوق؟","o":["nur mit der Schere","mit der Maschine","gar nicht","mit Farbe"],"a":0},
  {"k":"fill","q":"Bitte ein bisschen ___.","a":"kürzer","hint":"أقصر"},
  {"k":"fill","q":"Ich habe einen ___ um fünf.","a":"Termin","hint":"ميعاد"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ein","Bitte","bisschen","kürzer"],"a":"Bitte ein bisschen kürzer"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Nicht zu kurz, bitte."}
 ],
 "speak":"Ich möchte einen Haarschnitt: ein bisschen kürzer, aber nicht zu kurz."
},
{
 "id":"day-6","level":"DAY","n":6,
 "de":"Reinigung und Waschsalon","ar":"المغسلة والتنظيف",
 "goal":"تسلم هدوم للتنظيف، تفهم السعر والميعاد، وتتعامل مع البقعة.",
 "vocab":[
  ["die Reinigung","التنظيف الجاف","مؤنث"],
  ["waschen","يغسل","فعل شاذ"],
  ["trocknen","ينشف","فعل منتظم"],
  ["bügeln","يكوي","فعل منتظم"],
  ["der Fleck","البقعة","مذكر"],
  ["das Hemd","القميص","محايد"],
  ["die Maschine","الماكينة","مؤنث"],
  ["das Programm","البرنامج","محايد"],
  ["abholen","يستلم","فعل منفصل"],
  ["der Preis","السعر","مذكر"]
 ],
 "grammar":{
  "t":"können + المصدر في الآخر: können Sie das reinigen?",
  "b":"Können Sie diesen Fleck entfernen? · Das Hemd muss gebügelt werden. · Sie können es morgen abholen.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Können Sie den Fleck entfernen?","تقدروا تشيلوا البقعة؟"],
   ["Das Hemd muss gebügelt werden.","القميص لازم يتكوى."],
   ["Sie können es morgen abholen.","تقدر تستلمه بكرة."]
  ]}
 },
 "dialog":{"t":"في المغسلة","lines":[
  ["Ahmed","Guten Tag, ich habe drei Hemden und eine Hose.","نهارك سعيد، عندي ٣ قمصان وبنطلون."],
  ["Mitarbeiterin","Soll alles gereinigt und gebügelt werden?","كله تنظيف وكوي؟"],
  ["Ahmed","Ja. Auf diesem Hemd ist ein Fleck. Können Sie ihn entfernen?","أيوه. على القميص ده بقعة. تقدروا تشيلوها؟"],
  ["Mitarbeiterin","Wir versuchen es. Wenn nicht, sagen wir Bescheid.","هنحاول. لو مش ممكن هنقولك."],
  ["Ahmed","Wann kann ich es abholen?","أستلمه إمتى؟"],
  ["Mitarbeiterin","Übermorgen. Zusammen achtzehn Euro.","بعد بكرة. الإجمالي ١٨ يورو."]
 ]},
 "ex":[
  {"k":"mcq","q":"إمتى هتستلم الهدوم؟","o":["übermorgen","heute","in einer Stunde","nächste Woche"],"a":0},
  {"k":"fill","q":"Können Sie den ___ entfernen?","a":"Fleck","hint":"البقعة"},
  {"k":"fill","q":"Das Hemd muss ___ werden.","a":"gebügelt","hint":"يتكوى"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["es","kann","Ich","abholen","morgen"],"a":"Ich kann es morgen abholen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wann kann ich es abholen?"}
 ],
 "speak":"Ich möchte drei Hemden reinigen lassen und kann sie übermorgen abholen."
},
{
 "id":"day-7","level":"DAY","n":7,
 "de":"Strom und Gas anmelden","ar":"تسجيل الكهربا والغاز",
 "goal":"تسجل عداد الكهربا والغاز، تفهم الفاتورة والدفع الشهري.",
 "vocab":[
  ["der Strom","الكهربا","مذكر"],
  ["das Gas","الغاز","محايد"],
  ["der Anbieter","الشركة الموردة","مذكر"],
  ["der Zähler","العداد","مذكر"],
  ["anmelden","يسجل","فعل منفصل"],
  ["der Abschlag","الدفعة الشهرية","مذكر"],
  ["die Rechnung","الفاتورة","مؤنث"],
  ["umziehen","ينتقل","فعل منفصل"],
  ["kündigen","يلغي العقد","فعل منتظم"],
  ["der Vertrag","العقد","مذكر"]
 ],
 "grammar":{
  "t":"seit + الحالة الثالثة: seit dem ersten Mai",
  "b":"Ich wohne seit dem ersten Mai hier. · Seit wann sind Sie Kunde? · Seit zwei Wochen ist der Strom an.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich wohne seit dem ersten Mai hier.","ساكن هنا من أول مايو."],
   ["Seit wann sind Sie Kunde?","عميل عندكم من إمتى؟"],
   ["Der Abschlag ist monatlich.","الدفعة الشهرية كل شهر."]
  ]}
 },
 "dialog":{"t":"في شركة الكهربا","lines":[
  ["Ahmed","Ich bin neu in der Wohnung und möchte Strom anmelden.","أنا جديد في الشقة وعايز أسجل الكهربا."],
  ["Mitarbeiter","Seit wann wohnen Sie dort?","ساكن هناك من إمتى؟"],
  ["Ahmed","Seit dem ersten November.","من أول نوفمبر."],
  ["Mitarbeiter","Wie ist die Zählernummer?","رقم العداد إيه؟"],
  ["Ahmed","Sie steht im Vertrag: acht vier zwei null.","مكتوب في العقد: ٨٤٢٠."],
  ["Mitarbeiter","Danke. Der Abschlag ist achtzig Euro pro Monat. Die erste Rechnung kommt in sechs Wochen.","شكرًا. الدفعة ٨٠ يورو في الشهر. أول فاتورة بعد ٦ أسابيع."]
 ]},
 "ex":[
  {"k":"mcq","q":"الدفعة الشهرية كام؟","o":["achtzig Euro","acht Euro","hundert Euro","fünfzig Euro"],"a":0},
  {"k":"fill","q":"Ich möchte Strom ___.","a":"anmelden","hint":"يسجل"},
  {"k":"fill","q":"Ich wohne ___ dem ersten November dort.","a":"seit","hint":"من (زمن)"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Strom","möchte","Ich","anmelden"],"a":"Ich möchte Strom anmelden"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Seit wann wohnen Sie dort?"}
 ],
 "speak":"Ich möchte Strom und Gas anmelden, seit dem ersten November wohne ich dort."
},
{
 "id":"day-8","level":"DAY","n":8,
 "de":"Internet und Handy","ar":"الإنترنت والموبايل",
 "goal":"تتعاقد على إنترنت، تفهم السرعة والحجم، وتتعامل مع عطل.",
 "vocab":[
  ["der Vertrag","العقد","مذكر"],
  ["die SIM-Karte","شريحة الموبايل","مؤنث"],
  ["das Datenvolumen","حجم البيانات","محايد"],
  ["der Router","الراوتر","مذكر"],
  ["die Geschwindigkeit","السرعة","مؤنث"],
  ["einrichten","يجهز","فعل منفصل"],
  ["der Techniker","الفني","مذكر"],
  ["die Störung","العطل","مؤنث"],
  ["monatlich","شهريًا","ظرف"],
  ["kündigen","يلغي","فعل منتظم"]
 ],
 "grammar":{
  "t":"مقارنة السرعة: schneller als / so schnell wie",
  "b":"Die Leitung ist schneller als vorher. · Das WLAN ist nicht so schnell wie versprochen.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Die Leitung ist schneller als vorher.","الخط أسرع من قبل."],
   ["Das WLAN ist langsam.","الواي فاي بطيء."],
   ["Es gibt eine Störung.","فيه عطل."]
  ]}
 },
 "dialog":{"t":"في محل الاتصالات","lines":[
  ["Ahmed","Ich brauche Internet für meine Wohnung.","محتاج إنترنت لشقتي."],
  ["Berater","Wie viel Datenvolumen brauchen Sie?","محتاج حجم بيانات قد إيه؟"],
  ["Ahmed","Ich arbeite von zu Hause, also viel.","بشتغل من البيت، يعني كتير."],
  ["Berater","Dann nehmen Sie die Leitung mit zweihundert Megabit. Der Router ist inklusive.","يبقى خد الخط ٢٠٠ ميجا. الراوتر شامل."],
  ["Ahmed","Wann kommt der Techniker?","الفني بييجي إمتى؟"],
  ["Berater","In zehn Tagen. Wenn es eine Störung gibt, rufen Sie die Hotline an.","بعد ١٠ أيام. لو فيه عطل اتصل بالخط الساخن."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي شامل مع الخط؟","o":["der Router","der Techniker","das Handy","die SIM-Karte"],"a":0},
  {"k":"fill","q":"Ich brauche Internet für meine ___.","a":"Wohnung","hint":"شقة"},
  {"k":"fill","q":"Wenn es eine ___ gibt, rufen Sie an.","a":"Störung","hint":"عطل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Internet","brauche","Ich","für","meine","Wohnung"],"a":"Ich brauche Internet für meine Wohnung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wann kommt der Techniker?"}
 ],
 "speak":"Ich brauche Internet für meine Wohnung, weil ich von zu Hause arbeite."
},
{
 "id":"day-9","level":"DAY","n":9,
 "de":"Nachbarn und Ruhe","ar":"الجيران والهدوء",
 "goal":"تتعامل مع الجيران بأدب، تشتكي من الهدوء المزعج، وتفهم نظام العمارة.",
 "vocab":[
  ["der Nachbar","الجار","مذكر"],
  ["die Ruhe","الهدوء","مؤنث"],
  ["laut","عالي / مزعج","صفة"],
  ["stören","يزعج","فعل منتظم"],
  ["sich beschweren","يشتكي","فعل انعكاسي"],
  ["die Hausordnung","نظام العمارة","مؤنث"],
  ["rücksichtsvoll","يراعي غيره","صفة"],
  ["das Treppenhaus","السلم","محايد"],
  ["putzen","ينظف","فعل منتظم"],
  ["grüßen","يسلم","فعل منتظم"]
 ],
 "grammar":{
  "t":"الطلب المؤدب مع könnten / würden في الشكوى",
  "b":"Könnten Sie bitte leiser sein? · Ich würde mich freuen, wenn es ab zehn Uhr ruhig ist. · Es wäre nett, wenn Sie das Treppenhaus putzen.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Könnten Sie bitte leiser sein?","ممكن تخففوا الصوت؟"],
   ["Ab zehn Uhr ist Ruhezeit.","من ١٠ الهدوء."],
   ["Es wäre nett, wenn Sie das Treppenhaus putzen.","يبقى لطيف لو نظفتوا السلم."]
  ]}
 },
 "dialog":{"t":"عند باب الجار","lines":[
  ["Ahmed","Guten Abend, entschuldigen Sie die Störung.","مساء الخير، آسف على الإزعاج."],
  ["Nachbarin","Kein Problem. Was ist denn?","ولا يهمك. فيه إيه؟"],
  ["Ahmed","Die Musik ist ab elf Uhr sehr laut. Ich muss früh aufstehen.","المزيكا من ١١ عالية جدًا. لازم أصحى بدري."],
  ["Nachbarin","Oh, das tut mir leid. Ich wusste nicht, dass man es hört.","آه، أنا آسفة. ماكنتش أعرف إنها بتتسمع."],
  ["Ahmed","Könnten Sie die Tür zum Treppenhaus schließen?","ممكن تقفلوا باب السلم؟"],
  ["Nachbarin","Natürlich. Ab zehn Uhr mache ich die Musik leiser.","طبعًا. من ١٠ هخفف المزيكا."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي طلبه أحمد من الجارة؟","o":["die Tür schließen und leiser machen","die Wohnung putzen","das Treppenhaus streichen","die Musik lauter machen"],"a":0},
  {"k":"fill","q":"Die Musik ist sehr ___.","a":"laut","hint":"عالي"},
  {"k":"fill","q":"Ab zehn Uhr ist ___.","a":"Ruhezeit","hint":"وقت الهدوء"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","leiser","Könnten","bitte","sein"],"a":"Könnten Sie bitte leiser sein"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Musik ist ab elf Uhr sehr laut."}
 ],
 "speak":"Könnten Sie bitte leiser sein? Die Musik ist ab elf Uhr sehr laut."
},
{
 "id":"day-10","level":"DAY","n":10,
 "de":"Reparatur in der Wohnung","ar":"الصيانة في الشقة",
 "goal":"تبلّغ عن عطل، تحجز للفني، وتفهم مين بيدفع.",
 "vocab":[
  ["die Reparatur","التصليح","مؤنث"],
  ["kaputt","بايت / خربان","صفة"],
  ["der Handwerker","الصنايعي","مذكر"],
  ["die Heizung","الدفاية / التدفئة","مؤنث"],
  ["tropfen","ينقط","فعل منتظم"],
  ["melden","يبلّغ","فعل منتظم"],
  ["der Vermieter","المالك","مذكر"],
  ["dauern","ياخد وقت","فعل منتظم"],
  ["reparieren","يصلح","فعل منتظم"],
  ["der Termin","الميعاد","مذكر"]
 ],
 "grammar":{
  "t":"مبني للمجهول مع müssen: muss repariert werden",
  "b":"Die Heizung muss repariert werden. · Das Fenster muss neu gestrichen werden. · Der Wasserhahn muss ausgetauscht werden.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Die Heizung muss repariert werden.","التدفئة لازم تتصلح."],
   ["Der Wasserhahn tropft.","الحنفية بتنقط."],
   ["Der Vermieter zahlt die Reparatur.","المالك بيدفع التصليح."]
  ]}
 },
 "dialog":{"t":"مع المالك على التليفون","lines":[
  ["Ahmed","Guten Tag, die Heizung im Wohnzimmer ist kaputt.","نهارك سعيد، التدفئة في الصالة بايظة."],
  ["Vermieter","Seit wann funktioniert sie nicht?","من إمتى مش شغالة؟"],
  ["Ahmed","Seit drei Tagen. Und der Wasserhahn im Bad tropft.","من ٣ أيام. والحنفية في الحمام بتنقط."],
  ["Vermieter","Ich schicke einen Handwerker. Er ruft Sie an.","هبعت صنايعي. هيتصل بيك."],
  ["Ahmed","Wer zahlt die Reparatur?","مين بيدفع التصليح؟"],
  ["Vermieter","Das zahlt die Versicherung. Der Handwerker kommt am Donnerstag zwischen acht und zwölf.","التأمين بيدفع. الصنايعي بييجي الخميس بين ٨ و١٢."]
 ]},
 "ex":[
  {"k":"mcq","q":"إمتى بييجي الصنايعي؟","o":["am Donnerstag","am Montag","heute","in einem Monat"],"a":0},
  {"k":"fill","q":"Die Heizung muss ___ werden.","a":"repariert","hint":"تتصلح"},
  {"k":"fill","q":"Der Wasserhahn im Bad ___.","a":"tropft","hint":"بتنقط"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Heizung","Die","kaputt"],"a":"Die Heizung ist kaputt"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Heizung muss repariert werden."}
 ],
 "speak":"Die Heizung ist kaputt und der Wasserhahn tropft. Die Heizung muss repariert werden."
}
]

TRACKS.append({"id":"day","name":"ألماني الحياة اليومية","desc":"سوبرماركت، مطعم، بريد، كهربا وإنترنت وجيران","lessons":DAY_LESSONS})

INS_LESSONS = [
{
 "id":"ins-1","level":"INS","n":1,
 "de":"Die Haftpflichtversicherung","ar":"تأمين المسؤولية",
 "goal":"تفهم تأمين المسؤولية، ليه لازم، وإمتى بيغطي.",
 "vocab":[
  ["die Haftpflicht","المسؤولية","مؤنث"],
  ["der Schaden","الضرر","مذكر"],
  ["der Schadensfall","حالة الضرر","مذكر"],
  ["die Versicherung","التأمين","مؤنث"],
  ["der Vertrag","العقد","مذكر"],
  ["der Beitrag","الاشتراك","مذكر"],
  ["haften","يتحمل المسؤولية","فعل منتظم"],
  ["die Deckung","التغطية","مؤنث"],
  ["die Police","بوليصة التأمين","مؤنث"],
  ["melden","يبلّغ","فعل منتظم"]
 ],
 "grammar":{
  "t":"الشرط مع wenn في التأمين",
  "b":"Wenn Sie einen Schaden verursachen, zahlt die Versicherung. · Wenn die Deckung fehlt, zahlen Sie selbst.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Die Versicherung zahlt den Schaden.","التأمين بيدفع الضرر."],
   ["Sie haften für den Schaden.","أنت مسؤول عن الضرر."],
   ["Ich melde den Schaden sofort.","ببلّغ عن الضرر على طول."]
  ]}
 },
 "dialog":{"t":"مع مستشار التأمين","lines":[
  ["Ahmed","Ich brauche eine Haftpflichtversicherung.","محتاج تأمين مسؤولية."],
  ["Berater","Das ist sinnvoll. Ohne sie zahlen Sie einen Schaden selbst.","ده منطقي. من غيرها بتدفع الضرر من جيبك."],
  ["Ahmed","Was ist versichert?","إيه اللي مؤمَّن؟"],
  ["Berater","Wenn Sie jemandem etwas kaputt machen oder jemanden verletzen.","لو خربت حاجة حد أو سببته."],
  ["Ahmed","Und was kostet der Beitrag?","والاشتراك كام؟"],
  ["Berater","Etwa sechs Euro im Monat, für die ganze Familie.","حوالي ٦ يورو في الشهر، للعيلة كلها."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي بيغطيه تأمين المسؤولية؟","o":["Schäden an anderen Personen und Sachen","nur die eigene Wohnung","nur das Auto","nur die Gesundheit"],"a":0},
  {"k":"fill","q":"Ich ___ für den Schaden.","a":"hafte","hint":"أتحمل المسؤولية"},
  {"k":"fill","q":"Ich brauche eine ___.","a":"Haftpflichtversicherung","hint":"تأمين المسؤولية"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["den","zahlt","Versicherung","Die","Schaden"],"a":"Die Versicherung zahlt den Schaden"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich brauche eine Haftpflichtversicherung."}
 ],
 "speak":"Ich brauche eine Haftpflichtversicherung, weil ich sonst den Schaden selbst zahle."
},
{
 "id":"ins-2","level":"INS","n":2,
 "de":"Die Hausratversicherung","ar":"تأمين محتويات البيت",
 "goal":"تأمن محتويات شقتك، وتفهم اللي مغطى واللي لأ.",
 "vocab":[
  ["der Hausrat","محتويات البيت","مذكر"],
  ["die Wohnung","الشقة","مؤنث"],
  ["der Einbruch","السرقة بالكسر","مذكر"],
  ["das Feuer","الحريق","محايد"],
  ["das Wasser","المياه","محايد"],
  ["ersetzen","يعوّض","فعل منتظم"],
  ["der Wert","القيمة","مذكر"],
  ["die Liste","القائمة","مؤنث"],
  ["der Diebstahl","السرقة","مذكر"],
  ["die Police","البوليصة","مؤنث"]
 ],
 "grammar":{
  "t":"التعداد: sowohl ... als auch",
  "b":"Versichert sind sowohl Feuer als auch Wasser. · Sowohl Einbruch als auch Diebstahl sind gedeckt.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Feuer und Wasser sind gedeckt.","الحريق والمياه مغطيين."],
   ["Die Versicherung ersetzt den Wert.","التأمين بيعوّض القيمة."],
   ["Machen Sie eine Liste.","اعمل قائمة."]
  ]}
 },
 "dialog":{"t":"على التليفون مع شركة التأمين","lines":[
  ["Ahmed","Ich möchte meine Wohnung versichern.","عايز أأمن شقتي."],
  ["Beraterin","Wie groß ist die Wohnung und wie hoch ist der Wert vom Hausrat?","الشقة قد إيه وقيمة المحتويات كام؟"],
  ["Ahmed","Siebzig Quadratmeter, etwa zwanzigtausend Euro.","٧٠ متر، حوالي ٢٠ ألف يورو."],
  ["Beraterin","Sind Feuer, Wasser und Einbruch wichtig?","الحريق والمياه والسرقة مهمين؟"],
  ["Ahmed","Ja. Ist Diebstahl im Treppenhaus auch gedeckt?","أيوه. السرقة في السلم مغطاة كمان؟"],
  ["Beraterin","Nur mit Zusatz. Der Beitrag wäre dann zwölf Euro im Monat.","بس بإضافة. الاشتراك يبقى ١٢ يورو في الشهر."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي محتاج إضافة عشان يبقى مغطى؟","o":["Diebstahl im Treppenhaus","Feuer","Wasser","Einbruch"],"a":0},
  {"k":"fill","q":"Die Versicherung ___ den Wert.","a":"ersetzt","hint":"بتعوّض"},
  {"k":"fill","q":"Machen Sie eine ___ vom Hausrat.","a":"Liste","hint":"قائمة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["meine","möchte","Ich","Wohnung","versichern"],"a":"Ich möchte meine Wohnung versichern"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Feuer und Wasser sind gedeckt."}
 ],
 "speak":"Ich möchte meine Wohnung versichern, Feuer, Wasser und Einbruch sind wichtig."
},
{
 "id":"ins-3","level":"INS","n":3,
 "de":"Die Kfz-Versicherung","ar":"تأمين العربية",
 "goal":"تفهم أنواع تأمين العربية، وتقرر التغطية المناسبة.",
 "vocab":[
  ["das Auto","العربية","محايد"],
  ["die Kfz-Versicherung","تأمين العربية","مؤنث"],
  ["die Teilkasko","تأمين جزئي","مؤنث"],
  ["die Vollkasko","تأمين شامل","مؤنث"],
  ["der Unfall","الحادث","مذكر"],
  ["die Werkstatt","الورشة","مؤنث"],
  ["der Fahrer","السواق","مذكر"],
  ["die Prämie","قسط التأمين","مؤنث"],
  ["die Selbstbeteiligung","تحمّل الشخصي","مؤنث"],
  ["anmelden","يسجل العربية","فعل منفصل"]
 ],
 "grammar":{
  "t":"مقارنة: billiger / teurer / am teuersten",
  "b":"Die Teilkasko ist billiger als die Vollkasko. · Die Vollkasko ist am teuersten, aber sie zahlt am meisten.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Die Teilkasko ist billiger.","التأمين الجزئي أرخص."],
   ["Die Vollkasko zahlt auch eigene Schäden.","الشامل بيدفع أضرارك كمان."],
   ["Die Selbstbeteiligung ist dreihundert Euro.","التحمل الشخصي ٣٠٠ يورو."]
  ]}
 },
 "dialog":{"t":"في وكالة التأمين","lines":[
  ["Ahmed","Ich habe ein Auto gekauft und brauche eine Versicherung.","اشتريت عربية ومحتاج تأمين."],
  ["Berater","Wie alt ist das Auto und wie viel fahren Sie?","العربية موديل كام وبتسوق قد إيه؟"],
  ["Ahmed","Vier Jahre alt, ich fahre etwa zehntausend Kilometer im Jahr.","٤ سنين، وبسوق حوالي ١٠ آلاف كيلومتر في السنة."],
  ["Berater","Dann reicht die Teilkasko. Die Vollkasko wäre teurer.","يبقى الجزئي كافي. الشامل هيبقى أغلى."],
  ["Ahmed","Was ist der Unterschied?","الفرق إيه؟"],
  ["Berater","Die Vollkasko zahlt auch, wenn Sie selbst einen Unfall verursachen.","الشامل بيدفع كمان لو أنت اللي عملت الحادث."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي بيفرق بين الشامل والجزئي؟","o":["Die Vollkasko zahlt auch eigene Unfälle.","Die Teilkasko ist immer teurer.","Der Preis ist gleich.","Die Vollkasko ist Pflicht."],"a":0},
  {"k":"fill","q":"Die Vollkasko ist ___ als die Teilkasko.","a":"teurer","hint":"أغلى"},
  {"k":"fill","q":"Ich brauche eine ___ für mein Auto.","a":"Versicherung","hint":"تأمين"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ein","habe","Ich","Auto","gekauft"],"a":"Ich habe ein Auto gekauft"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Was ist der Unterschied?"}
 ],
 "speak":"Ich brauche eine Kfz-Versicherung, die Teilkasko reicht für mein Auto."
},
{
 "id":"ins-4","level":"INS","n":4,
 "de":"Die Rente","ar":"التقاعد",
 "goal":"تفهم حساب التقاعد، الاشتراكات، ومتى تطلع على المعاش.",
 "vocab":[
  ["die Rente","المعاش","مؤنث"],
  ["die Rentenversicherung","تأمين التقاعد","مؤنث"],
  ["der Beitrag","الاشتراك","مذكر"],
  ["das Rentenalter","سن التقاعد","محايد"],
  ["der Rentenbescheid","قرار المعاش","مذكر"],
  ["einzahlen","يدفع في الحساب","فعل منفصل"],
  ["der Arbeitgeber","صاحب العمل","مذكر"],
  ["die Rente beantragen","يقدم طلب معاش","تعبير"],
  ["die Auskunft","الاستعلام","مؤنث"],
  ["die Jahre","السنين","جمع"]
 ],
 "grammar":{
  "t":"mit + العمر: mit siebenundsechzig",
  "b":"Mit siebenundsechzig kann ich Rente beantragen. · Mit dreißig Jahren zahle ich schon ein.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Mit siebenundsechzig gibt es Rente.","بسن ٦٧ بيبقى فيه معاش."],
   ["Ich zahle jeden Monat ein.","بدفع كل شهر."],
   ["Die Auskunft kommt per Post.","الاستعلام بييجي بالبريد."]
  ]}
 },
 "dialog":{"t":"في مكتب التقاعد","lines":[
  ["Ahmed","Ich möchte wissen, wie viel Rente ich später bekomme.","عايز أعرف هاخد معاش قد إيه بعدين."],
  ["Berater","Wie lange zahlen Sie schon ein?","بتدفع من إمتى؟"],
  ["Ahmed","Seit vier Jahren, in Ägypten habe ich nicht eingezahlt.","من ٤ سنين، وفي مصر مادفعتش."],
  ["Berater","Dann schicken wir Ihnen eine Auskunft. Sie können auch freiwillig einzahlen.","يبقى نبعتلك استعلام. تقدر كمان تدفع اختياري."],
  ["Ahmed","Ab wann kann ich Rente beantragen?","من إمتى أقدر أقدم على المعاش؟"],
  ["Berater","Mit siebenundsechzig. Wenn Sie früher gehen, bekommen Sie weniger.","من ٦٧. لو خرجت بدري هتاخد أقل."]
 ]},
 "ex":[
  {"k":"mcq","q":"إمتى يقدر يقدم على المعاش؟","o":["mit siebenundsechzig","mit fünfzig","mit sechzig","sofort"],"a":0},
  {"k":"fill","q":"Ich zahle jeden Monat in die Rente ___.","a":"ein","hint":"آخر الفعل المنفصل"},
  {"k":"fill","q":"Wir schicken Ihnen eine ___.","a":"Auskunft","hint":"استعلام"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Rente","viel","Wie","bekomme","ich"],"a":"Wie viel Rente bekomme ich"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich zahle jeden Monat in die Rente ein."}
 ],
 "speak":"Ich zahle seit vier Jahren in die Rente ein und möchte wissen, wie viel ich bekomme."
},
{
 "id":"ins-5","level":"INS","n":5,
 "de":"Ein Sparkonto eröffnen","ar":"فتح حساب توفير",
 "goal":"تفتح حساب توفير، تحوّل فلوس عليه، وتعرف الفايدة.",
 "vocab":[
  ["das Sparkonto","حساب التوفير","محايد"],
  ["sparen","يوفّر","فعل منتظم"],
  ["die Zinsen","الفايدة","جمع"],
  ["die Überweisung","التحويل","مؤنث"],
  ["der Dauerauftrag","أمر دفع دائم","مذكر"],
  ["monatlich","شهريًا","ظرف"],
  ["das Guthaben","الرصيد","محايد"],
  ["abheben","يسحب","فعل منفصل"],
  ["die Filiale","الفرع","مؤنث"],
  ["die App","التطبيق","مؤنث"]
 ],
 "grammar":{
  "t":"مبلغ شهري: jeden Monat + المبلغ",
  "b":"Ich überweise jeden Monat hundert Euro. · Ich spare fünfzig Euro pro Monat.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich überweise jeden Monat hundert Euro.","بحوّل ١٠٠ يورو كل شهر."],
   ["Ich spare für ein Auto.","بوفر لعربية."],
   ["Wie hoch sind die Zinsen?","الفايدة كام؟"]
  ]}
 },
 "dialog":{"t":"في البنك","lines":[
  ["Ahmed","Ich möchte ein Sparkonto eröffnen.","عايز أفتح حساب توفير."],
  ["Berater","Wie viel möchten Sie monatlich sparen?","عايز توفر قد إيه شهريًا؟"],
  ["Ahmed","Hundert Euro, per Dauerauftrag.","١٠٠ يورو، بأمر دفع دائم."],
  ["Berater","Gut. Die Zinsen sind im Moment niedrig, etwa ein Prozent.","تمام. الفايدة دلوقتي قليلة، حوالي ١٪."],
  ["Ahmed","Kann ich das Guthaben jederzeit abheben?","أقدر أسحب الرصيد في أي وقت؟"],
  ["Berater","Ja, auf dem Sparkonto jederzeit. Die App zeigt alles.","أيوه، من حساب التوفير في أي وقت. التطبيق بيوضح كل حاجة."]
 ]},
 "ex":[
  {"k":"mcq","q":"الفايدة حوالي كام؟","o":["ein Prozent","zehn Prozent","fünf Prozent","null Prozent"],"a":0},
  {"k":"fill","q":"Ich möchte ein ___ eröffnen.","a":"Sparkonto","hint":"حساب توفير"},
  {"k":"fill","q":"Ich überweise per ___.","a":"Dauerauftrag","hint":"أمر دفع دائم"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Euro","spare","Ich","hundert","Monat","jeden"],"a":"Ich spare jeden Monat hundert Euro"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie hoch sind die Zinsen?"}
 ],
 "speak":"Ich möchte ein Sparkonto eröffnen und jeden Monat hundert Euro sparen."
},
{
 "id":"ins-6","level":"INS","n":6,
 "de":"Überweisungen","ar":"التحويلات البنكية",
 "goal":"تحوّل فلوس، تفهم الآيبان والرسوم، وتتعامل مع تحويل غلط.",
 "vocab":[
  ["die Überweisung","التحويل","مؤنث"],
  ["der Empfänger","المستلم","مذكر"],
  ["die IBAN","رقم الحساب الدولي","مؤنث"],
  ["der Betrag","المبلغ","مذكر"],
  ["der Verwendungszweck","سبب التحويل","مذكر"],
  ["die Gebühr","الرسم","مؤنث"],
  ["ausführen","ينفّذ","فعل منتظم"],
  ["die Bestätigung","التأكيد","مؤنث"],
  ["zurückbuchen","يرجّع المبلغ","فعل منفصل"],
  ["die Frist","المهلة","مؤنث"]
 ],
 "grammar":{
  "t":"an + الحالة الرابعة للشخص: an den Vermieter",
  "b":"Ich überweise die Miete an den Vermieter. · Ich schicke das Geld an meine Familie.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich überweise die Miete an den Vermieter.","بحوّل الإيجار للمالك."],
   ["Der Betrag ist falsch.","المبلغ غلط."],
   ["Bitte geben Sie den Verwendungszweck an.","اكتب سبب التحويل لو سمحت."]
  ]}
 },
 "dialog":{"t":"في البنك","lines":[
  ["Ahmed","Ich habe eine Überweisung an die falsche IBAN gemacht.","عملت تحويل على آيبان غلط."],
  ["Berater","Wann haben Sie die Überweisung ausgeführt?","نفذت التحويل إمتى؟"],
  ["Ahmed","Gestern Nachmittag.","امبارح بعد الضهر."],
  ["Berater","Dann können wir es versuchen. Wir schreiben den Empfänger an.","يبقى نقدر نحاول. بنكتب للمستلم."],
  ["Ahmed","Was kostet das?","بيكلف كام؟"],
  ["Berater","Fünfzehn Euro. Wenn der Empfänger nicht antwortet, dauert es länger.","١٥ يورو. لو المستلم مردش، بياخد وقت أطول."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه أول حاجة بيعملها البنك؟","o":["Er schreibt den Empfänger an.","Er löscht das Konto.","Er ruft die Polizei.","Er zahlt doppelt."],"a":0},
  {"k":"fill","q":"Ich habe eine Überweisung an die falsche ___ gemacht.","a":"IBAN","hint":"رقم الحساب الدولي"},
  {"k":"fill","q":"Bitte geben Sie den ___ an.","a":"Verwendungszweck","hint":"سبب التحويل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","überweise","Ich","Miete","an","den","Vermieter"],"a":"Ich überweise die Miete an den Vermieter"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Betrag ist falsch."}
 ],
 "speak":"Ich habe eine Überweisung an die falsche IBAN gemacht und brauche Hilfe."
},
{
 "id":"ins-7","level":"INS","n":7,
 "de":"Zinsen und Kredit","ar":"الفايدة والقرض",
 "goal":"تفهم الفايدة والقرض والقسط الشهري قبل ما توقّع.",
 "vocab":[
  ["der Kredit","القرض","مذكر"],
  ["die Zinsen","الفايدة","جمع"],
  ["die Rate","القسط","مؤنث"],
  ["die Laufzeit","مدة القرض","مؤنث"],
  ["die Bank","البنك","مؤنث"],
  ["zurückzahlen","يسدد","فعل منفصل"],
  ["der Vertrag","العقد","مذكر"],
  ["die Sicherheit","الضمان","مؤنث"],
  ["die Bonität","الجدارة الائتمانية","مؤنث"],
  ["berechnen","يحسب","فعل منتظم"]
 ],
 "grammar":{
  "t":"المستقبل مع werden + المصدر",
  "b":"Ich werde den Kredit in fünf Jahren zurückzahlen. · Die Bank wird die Zinsen berechnen.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Die Rate ist dreihundert Euro.","القسط ٣٠٠ يورو."],
   ["Die Laufzeit ist fünf Jahre.","المدة ٥ سنين."],
   ["Ich zahle den Kredit zurück.","بسدد القرض."]
  ]}
 },
 "dialog":{"t":"في البنك","lines":[
  ["Ahmed","Ich möchte einen Kredit für ein Auto.","عايز قرض لعربية."],
  ["Berater","Wie viel brauchen Sie und für wie lange?","محتاج كام ولمدة قد إيه؟"],
  ["Ahmed","Zehntausend Euro für fünf Jahre.","١٠ آلاف يورو لمدة ٥ سنين."],
  ["Berater","Die Zinsen liegen bei vier Prozent. Die Rate wäre etwa hundertachtzig Euro.","الفايدة ٤٪. القسط يبقى حوالي ١٨٠ يورو."],
  ["Ahmed","Was passiert, wenn ich nicht zahlen kann?","بيحصل إيه لو مش قدرت أدفع؟"],
  ["Berater","Dann kommen Mahnungen und es wird teurer. Prüfen Sie die Rate genau.","بييجي إنذار وبيغلى. راجع القسط كويس."]
 ]},
 "ex":[
  {"k":"mcq","q":"الفايدة كام في المثال؟","o":["vier Prozent","zehn Prozent","ein Prozent","null Prozent"],"a":0},
  {"k":"fill","q":"Ich möchte einen ___ für ein Auto.","a":"Kredit","hint":"قرض"},
  {"k":"fill","q":"Die ___ ist fünf Jahre.","a":"Laufzeit","hint":"مدة القرض"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["den","zahle","Ich","Kredit","zurück"],"a":"Ich zahle den Kredit zurück"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Rate ist dreihundert Euro."}
 ],
 "speak":"Ich möchte einen Kredit für ein Auto und werde ihn in fünf Jahren zurückzahlen."
},
{
 "id":"ins-8","level":"INS","n":8,
 "de":"Das Haushaltsbudget","ar":"ميزانية البيت",
 "goal":"تعمل ميزانية شهرية، تعرف المصاريف الثابتة، وتوفر.",
 "vocab":[
  ["das Budget","الميزانية","محايد"],
  ["die Ausgaben","المصاريف","جمع"],
  ["die Einnahmen","الدخل","جمع"],
  ["die Miete","الإيجار","مؤنث"],
  ["die Versicherung","التأمين","مؤنث"],
  ["der Strom","الكهربا","مذكر"],
  ["die Lebensmittel","الأكل","جمع"],
  ["sparen","يوفّر","فعل منتظم"],
  ["der Rest","الباقي","مذكر"],
  ["die Liste","القائمة","مؤنث"]
 ],
 "grammar":{
  "t":"أفعال مع خصم: abziehen / dazukommen",
  "b":"Von den Einnahmen ziehe ich die Miete ab. · Die Versicherung kommt noch dazu.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich ziehe die Miete ab.","بخصم الإيجار."],
   ["Die Versicherung kommt dazu.","التأمين بيتضاف."],
   ["Am Ende bleibt wenig übrig.","في الآخر بيفضل قليل."]
  ]}
 },
 "dialog":{"t":"مع مستشار الميزانية","lines":[
  ["Ahmed","Ich habe das Gefühl, dass am Monatsende kein Geld übrig bleibt.","حاسس إن آخر الشهر مفيش فلوس فاضلة."],
  ["Berater","Schreiben Sie alle Ausgaben auf. Wie hoch ist die Miete?","اكتب كل المصاريف. الإيجار كام؟"],
  ["Ahmed","Neunhundertfünfzig Euro mit Nebenkosten.","٩٥٠ يورو مع المصاريف."],
  ["Berater","Und was geben Sie für Lebensmittel aus?","بتصرف قد إيه على الأكل؟"],
  ["Ahmed","Etwa vierhundert Euro.","حوالي ٤٠٠ يورو."],
  ["Berater","Dann bleiben dreihundert übrig. Legen Sie hundert davon sofort zur Seite.","يبقى فاضل ٣٠٠. حط ١٠٠ منهم على جنب على طول."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه نصيحة المستشار؟","o":["sofort hundert Euro zur Seite legen","mehr ausgeben","die Miete nicht zahlen","kein Budget machen"],"a":0},
  {"k":"fill","q":"Schreiben Sie alle ___ auf.","a":"Ausgaben","hint":"المصاريف"},
  {"k":"fill","q":"Am Monatsende bleibt nichts ___.","a":"übrig","hint":"فاضل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","ziehe","Ich","Miete","ab"],"a":"Ich ziehe die Miete ab"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Am Monatsende bleibt nichts übrig."}
 ],
 "speak":"Ich schreibe alle Ausgaben auf und lege hundert Euro sofort zur Seite."
},
{
 "id":"ins-9","level":"INS","n":9,
 "de":"Einen Schaden melden","ar":"الإبلاغ عن ضرر",
 "goal":"تبلّغ عن ضرر، تجهز الأوراق، وتتابع التعويض.",
 "vocab":[
  ["der Schaden","الضرر","مذكر"],
  ["melden","يبلّغ","فعل منتظم"],
  ["das Formular","الاستمارة","محايد"],
  ["der Beleg","الإيصال","مذكر"],
  ["das Foto","الصورة","محايد"],
  ["die Reparatur","التصليح","مؤنث"],
  ["der Kostenvoranschlag","عرض سعر التصليح","مذكر"],
  ["die Prüfung","المراجعة","مؤنث"],
  ["erstatten","يعوّض","فعل منتظم"],
  ["die Nummer","رقم الملف","مؤنث"]
 ],
 "grammar":{
  "t":"nachdem + الماضي: بعد ما",
  "b":"Nachdem ich den Schaden gemeldet habe, kommt ein Prüfer. · Nachdem die Reparatur fertig ist, schicke ich die Rechnung.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich melde den Schaden sofort.","ببلّغ عن الضرر على طول."],
   ["Machen Sie Fotos vom Schaden.","صوّر الضرر."],
   ["Die Versicherung erstattet die Kosten.","التأمين بيعوّض التكلفة."]
  ]}
 },
 "dialog":{"t":"على التليفون مع التأمين","lines":[
  ["Ahmed","Bei mir ist Wasser aus der Heizung gekommen, der Boden ist kaputt.","المياه نزلت من التدفئة، الأرضية بايظة."],
  ["Berater","Wann ist das passiert?","حصل إمتى؟"],
  ["Ahmed","Heute Morgen. Ich habe schon Fotos gemacht.","النهاردة الصبح. صوّرت بالفعل."],
  ["Berater","Gut. Schicken Sie das Formular und den Kostenvoranschlag der Werkstatt.","تمام. ابعت الاستمارة وعرض سعر التصليح من الورشة."],
  ["Ahmed","Wie lange dauert die Prüfung?","المراجعة بتاخد قد إيه؟"],
  ["Berater","Etwa zwei Wochen. Sie bekommen eine Nummer für Ihren Fall.","حوالي أسبوعين. هتاخد رقم لملفك."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي بيتبعت مع الاستمارة؟","o":["der Kostenvoranschlag","die Miete","der Pass","die Steuer-ID"],"a":0},
  {"k":"fill","q":"Ich mache Fotos vom ___.","a":"Schaden","hint":"الضرر"},
  {"k":"fill","q":"Die Versicherung ___ die Kosten.","a":"erstattet","hint":"بتعوّض"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["den","melde","Ich","Schaden","sofort"],"a":"Ich melde den Schaden sofort"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie lange dauert die Prüfung?"}
 ],
 "speak":"Ich melde den Schaden sofort und schicke das Formular mit dem Kostenvoranschlag."
},
{
 "id":"ins-10","level":"INS","n":10,
 "de":"Einen Vertrag kündigen","ar":"إلغاء عقد",
 "goal":"تلغي عقد تأمين أو موبايل في الميعاد، وتاخد تأكيد.",
 "vocab":[
  ["kündigen","يلغي العقد","فعل منتظم"],
  ["die Kündigung","الإلغاء","مؤنث"],
  ["die Frist","المهلة","مؤنث"],
  ["der Vertrag","العقد","مذكر"],
  ["schriftlich","مكتوب","ظرف"],
  ["die Bestätigung","التأكيد","مؤنث"],
  ["der Anbieter","الشركة","مذكر"],
  ["wechseln","يغيّر الشركة","فعل منتظم"],
  ["die Laufzeit","المدة","مؤنث"],
  ["das Schreiben","الخطاب","محايد"]
 ],
 "grammar":{
  "t":"zum + التاريخ للإلغاء: zum dreißigsten November",
  "b":"Ich kündige zum dreißigsten November. · Die Kündigung muss schriftlich sein. · Die Frist beträgt drei Monate.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich kündige zum dreißigsten November.","بلغي من ٣٠ نوفمبر."],
   ["Die Kündigung muss schriftlich sein.","الإلغاء لازم يكون مكتوب."],
   ["Die Frist beträgt drei Monate.","المهلة ٣ شهور."]
  ]}
 },
 "dialog":{"t":"على التليفون مع الشركة","lines":[
  ["Ahmed","Ich möchte meinen Vertrag kündigen.","عايز ألغي عقدي."],
  ["Berater","Der Vertrag läuft noch bis Dezember. Die Frist ist drei Monate.","العقد شغال لحد ديسمبر. المهلة ٣ شهور."],
  ["Ahmed","Also muss ich bis September kündigen?","يبقى لازم ألغي لحد سبتمبر؟"],
  ["Berater","Genau. Schicken Sie die Kündigung schriftlich per Post oder E-Mail.","بالظبط. ابعت الإلغاء مكتوب بالبريد أو الإيميل."],
  ["Ahmed","Bekomme ich eine Bestätigung?","هاخد تأكيد؟"],
  ["Berater","Ja, innerhalb von zwei Wochen. Ohne Bestätigung ist die Kündigung nicht gültig.","أيوه، خلال أسبوعين. من غير تأكيد الإلغاء مش ساري."]
 ]},
 "ex":[
  {"k":"mcq","q":"إمتى لازم يبعت الإلغاء؟","o":["bis September","bis Dezember","bis Januar","sofort im August"],"a":0},
  {"k":"fill","q":"Die Kündigung muss ___ sein.","a":"schriftlich","hint":"مكتوب"},
  {"k":"fill","q":"Die Frist beträgt drei ___.","a":"Monate","hint":"شهور"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["meinen","möchte","Ich","Vertrag","kündigen"],"a":"Ich möchte meinen Vertrag kündigen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Kündigung muss schriftlich sein."}
 ],
 "speak":"Ich möchte meinen Vertrag kündigen und brauche eine schriftliche Bestätigung."
}
]

TRACKS.append({"id":"ins","name":"ألماني التأمينات والمال","desc":"تأمين مسؤولية وبيت وعربية، تقاعد، قروض وميزانية","lessons":INS_LESSONS})

KID_LESSONS = [
{
 "id":"kid-1","level":"KID","n":1,
 "de":"Die Kita-Anmeldung","ar":"تسجيل الطفل في الحضانة",
 "goal":"تسجل طفلك في الحضانة، تعرف الأوراق والمواعيد والرسوم.",
 "vocab":[
  ["die Kita","الحضانة","مؤنث"],
  ["das Kind","الطفل","محايد"],
  ["die Anmeldung","التسجيل","مؤنث"],
  ["der Platz","المكان","مذكر"],
  ["die Warteliste","قائمة الانتظار","مؤنث"],
  ["die Betreuung","الرعاية","مؤنث"],
  ["die Eingewöhnung","فترة التأقلم","مؤنث"],
  ["die Öffnungszeiten","مواعيد العمل","جمع"],
  ["die Gruppe","المجموعة","مؤنث"],
  ["die Erzieherin","المربية","مؤنث"]
 ],
 "grammar":{
  "t":"für + الطفل: für mein Kind",
  "b":"Ich suche einen Platz für mein Kind. · Ich melde mein Kind für die Kita an.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich suche einen Platz für mein Kind.","بدور على مكان لطفلي."],
   ["Ich melde mein Kind an.","بسجل طفلي."],
   ["Die Öffnungszeiten sind von sieben bis fünf.","المواعيد من ٧ لـ٥."]
  ]}
 },
 "dialog":{"t":"في مكتب الحضانة","lines":[
  ["Ahmed","Guten Tag, ich möchte mein Kind für die Kita anmelden.","نهارك سعيد، عايز أسجل طفلي في الحضانة."],
  ["Leiterin","Wie alt ist Ihr Kind?","طفلك عنده كام سنة؟"],
  ["Ahmed","Drei Jahre. Ab wann gibt es einen Platz?","٣ سنين. فيه مكان من إمتى؟"],
  ["Leiterin","Im Moment ist die Warteliste lang. Vielleicht im Frühling.","حاليًا قائمة الانتظار طويلة. يمكن في الربيع."],
  ["Ahmed","Was brauchen Sie von mir?","محتاجين مني إيه؟"],
  ["Leiterin","Die Geburtsurkunde und den Nachweis über den Wohnort. Die Eingewöhnung dauert zwei Wochen.","شهادة الميلاد وإثبات السكن. فترة التأقلم بتاخد أسبوعين."]
 ]},
 "ex":[
  {"k":"mcq","q":"فترة التأقلم بتاخد قد إيه؟","o":["zwei Wochen","zwei Tage","zwei Monate","ein Jahr"],"a":0},
  {"k":"fill","q":"Ich möchte mein Kind ___.","a":"anmelden","hint":"يسجل"},
  {"k":"fill","q":"Die ___ ist im Moment lang.","a":"Warteliste","hint":"قائمة الانتظار"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["einen","suche","Ich","Platz","für","mein","Kind"],"a":"Ich suche einen Platz für mein Kind"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie alt ist Ihr Kind?"}
 ],
 "speak":"Ich möchte mein Kind für die Kita anmelden, es ist drei Jahre alt."
},
{
 "id":"kid-2","level":"KID","n":2,
 "de":"Der Elternabend","ar":"اجتماع أولياء الأمور",
 "goal":"تحضر اجتماع المدرسة، تفهم المواضيع، وتسأل عن طفلك.",
 "vocab":[
  ["der Elternabend","اجتماع أولياء الأمور","مذكر"],
  ["die Eltern","الأهل","جمع"],
  ["die Klasse","الفصل","مؤنث"],
  ["die Lehrerin","المدرسة","مؤنث"],
  ["das Thema","الموضوع","محايد"],
  ["die Note","الدرجة","مؤنث"],
  ["die Frage","السؤال","مؤنث"],
  ["die Elternvertretung","ممثل الأهل","مؤنث"],
  ["die Regeln","القواعد","جمع"],
  ["die Klassenfahrt","رحلة الفصل","مؤنث"]
 ],
 "grammar":{
  "t":"الملكية: das Kind von meinem Sohn / meines Sohnes",
  "b":"Ich bin der Vater von Amir. · Das ist die Lehrerin meines Sohnes.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich bin der Vater von Amir.","أنا والد أمير."],
   ["Wie ist die Note meines Sohnes?","درجة ابني كام؟"],
   ["Wann ist die Klassenfahrt?","رحلة الفصل إمتى؟"]
  ]}
 },
 "dialog":{"t":"في اجتماع الأهل","lines":[
  ["Lehrerin","Guten Abend. Heute geht es um die Klassenfahrt und die Noten.","مساء الخير. النهاردة الكلام عن رحلة الفصل والدرجات."],
  ["Ahmed","Entschuldigung, ich bin der Vater von Amir. Wann ist die Fahrt?","لو سمحت، أنا والد أمير. الرحلة إمتى؟"],
  ["Lehrerin","Im Mai, für drei Tage. Die Kosten sind neunzig Euro.","في مايو، ٣ أيام. التكلفة ٩٠ يورو."],
  ["Ahmed","Wie ist Amir im Unterricht?","أمير في الحصة إزاي؟"],
  ["Lehrerin","Er arbeitet gut mit, aber die Hausaufgaben fehlen manchmal.","بيشارك كويس، بس الواجب ساعات ناقص."],
  ["Ahmed","Danke. Ich spreche mit ihm und achte darauf.","شكرًا. هتكلم معاه وهتابع."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي ناقص عند أمير؟","o":["die Hausaufgaben","die Noten","die Fahrt","die Bücher"],"a":0},
  {"k":"fill","q":"Ich bin der Vater ___ Amir.","a":"von","hint":"حرف جر"},
  {"k":"fill","q":"Die Klassenfahrt ist im ___.","a":"Mai","hint":"شهر مايو"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Wann","die","Klassenfahrt"],"a":"Wann ist die Klassenfahrt"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Er arbeitet gut mit."}
 ],
 "speak":"Ich bin der Vater von Amir und möchte wissen, wie er im Unterricht arbeitet."
},
{
 "id":"kid-3","level":"KID","n":3,
 "de":"Ein Gespräch mit der Lehrerin","ar":"كلام مع المدرسة",
 "goal":"تحجز مقابلة مع المدرسة، تشرح مشكلة، وتتفق على حل.",
 "vocab":[
  ["das Gespräch","المقابلة","محايد"],
  ["die Lehrerin","المدرسة","مؤنث"],
  ["das Verhalten","السلوك","محايد"],
  ["die Leistung","الأداء","مؤنث"],
  ["die Hilfe","المساعدة","مؤنث"],
  ["der Termin","الميعاد","مذكر"],
  ["die Sprache","اللغة","مؤنث"],
  ["die Unterstützung","الدعم","مؤنث"],
  ["besprechen","يناقش","فعل شاذ"],
  ["vereinbaren","يتفق على","فعل منتظم"]
 ],
 "grammar":{
  "t":"الطلب المؤدب: Ich würde gern über ... sprechen",
  "b":"Ich würde gern über die Leistung meines Sohnes sprechen. · Könnten wir einen Termin vereinbaren?",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich würde gern über meinen Sohn sprechen.","كنت عايز أتكلم عن ابني."],
   ["Könnten wir einen Termin vereinbaren?","ممكن نحدد ميعاد؟"],
   ["Er braucht Unterstützung in Deutsch.","محتاج دعم في الألماني."]
  ]}
 },
 "dialog":{"t":"في المدرسة","lines":[
  ["Ahmed","Guten Tag, ich würde gern über meinen Sohn sprechen.","نهارك سعيد، كنت عايز أتكلم عن ابني."],
  ["Lehrerin","Gern. Haben Sie zehn Minuten?","بكل سرور. عندك ١٠ دقايق؟"],
  ["Ahmed","Ja. Er versteht im Unterricht nicht alles.","أيوه. مش بيفهم كل حاجة في الحصة."],
  ["Lehrerin","Das merke ich auch. Sein Deutsch ist noch nicht sicher.","ده ملاحظته كمان. ألمانيته لسه مش متمكنة."],
  ["Ahmed","Was können wir machen?","نعمل إيه؟"],
  ["Lehrerin","Es gibt Förderunterricht zweimal pro Woche. Ich melde ihn an.","فيه حصص دعم مرتين في الأسبوع. هسجله."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي بيتعمله للولد؟","o":["Förderunterricht","Nachhilfe in Mathe","eine Klassenfahrt","kein Unterricht"],"a":0},
  {"k":"fill","q":"Er versteht nicht alles im ___.","a":"Unterricht","hint":"الحصة"},
  {"k":"fill","q":"Ich würde gern über meinen Sohn ___.","a":"sprechen","hint":"يتكلم"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["einen","Könnten","wir","Termin","vereinbaren"],"a":"Könnten wir einen Termin vereinbaren"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Sein Deutsch ist noch nicht sicher."}
 ],
 "speak":"Ich würde gern über meinen Sohn sprechen, weil er im Unterricht nicht alles versteht."
},
{
 "id":"kid-4","level":"KID","n":4,
 "de":"Hausaufgaben und Lernen","ar":"الواجب والمذاكرة",
 "goal":"تساعد طفلك في الواجب، تنظم وقت المذاكرة، وتتعامل مع الصعوبات.",
 "vocab":[
  ["die Hausaufgabe","الواجب","مؤنث"],
  ["lernen","يتعلم","فعل منتظم"],
  ["üben","يتمرن","فعل منتظم"],
  ["das Heft","الكراسة","محايد"],
  ["der Fehler","الغلط","مذكر"],
  ["die Pause","الاستراحة","مؤنث"],
  ["der Tisch","المكتب","مذكر"],
  ["die Zeit","الوقت","مؤنث"],
  ["erklären","يشرح","فعل منتظم"],
  ["schwierig","صعب","صفة"]
 ],
 "grammar":{
  "t":"قبل / بعد: vor dem Essen, nach den Hausaufgaben",
  "b":"Vor dem Essen machen wir die Hausaufgaben. · Nach den Hausaufgaben spielt er eine Stunde.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Vor dem Essen machen wir Hausaufgaben.","قبل الأكل بنعمل الواجب."],
   ["Nach den Hausaufgaben spielt er.","بعد الواجب بيلعب."],
   ["Er macht viele Fehler.","بيعمل أخطاء كتير."]
  ]}
 },
 "dialog":{"t":"على طاولة المذاكرة","lines":[
  ["Ahmed","Amir, hast du heute Hausaufgaben?","أمير، عندك واجب النهاردة؟"],
  ["Amir","Ja, Mathe und Deutsch. Mathe ist schwierig.","أيوه، رياضة وألماني. الرياضة صعبة."],
  ["Ahmed","Zeig mir das Heft. Ich erkläre es dir.","وريني الكراسة. هشرحلك."],
  ["Amir","Dann mache ich eine Pause?","يبقى أخد استراحة؟"],
  ["Ahmed","Erst die Aufgaben, dann zwanzig Minuten Pause.","الأول الواجب، وبعدها ٢٠ دقيقة استراحة."],
  ["Amir","Okay, ich fange an. Die letzte machen wir zusammen.","ماشي، هبدأ. والأخيرة بنعملها مع بعض."]
 ]},
 "ex":[
  {"k":"mcq","q":"إمتى بياخد أمير الاستراحة؟","o":["nach den Aufgaben","vor den Aufgaben","gar nicht","am Abend"],"a":0},
  {"k":"fill","q":"Mathe ist ___.","a":"schwierig","hint":"صعب"},
  {"k":"fill","q":"Zeig mir das ___.","a":"Heft","hint":"الكراسة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["heute","Hast","Hausaufgaben","du"],"a":"Hast du heute Hausaufgaben"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Nach den Hausaufgaben spielt er eine Stunde."}
 ],
 "speak":"Vor dem Essen machen wir die Hausaufgaben und danach spielt er eine Stunde."
},
{
 "id":"kid-5","level":"KID","n":5,
 "de":"Der Schulausflug","ar":"الرحلة المدرسية",
 "goal":"تجهز طفلك للرحلة، توقع الإقرار، وتعرف التفاصيل.",
 "vocab":[
  ["der Ausflug","الرحلة","مذكر"],
  ["die Erlaubnis","الإذن","مؤنث"],
  ["die Unterschrift","التوقيع","مؤنث"],
  ["der Rucksack","الشنطة","مذكر"],
  ["das Essen","الأكل","محايد"],
  ["die Aufsicht","الإشراف","مؤنث"],
  ["die Uhrzeit","الوقت","مؤنث"],
  ["zurückkommen","يرجع","فعل منفصل"],
  ["das Museum","المتحف","محايد"],
  ["die Kosten","التكلفة","جمع"]
 ],
 "grammar":{
  "t":"متى بترجع: um + الوقت / gegen",
  "b":"Wir kommen um vier Uhr zurück. · Der Bus fährt gegen acht los.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Wir kommen um vier zurück.","بنرجع الساعة ٤."],
   ["Bitte unterschreiben Sie hier.","وقّع هنا لو سمحت."],
   ["Die Kosten sind zwölf Euro.","التكلفة ١٢ يورو."]
  ]}
 },
 "dialog":{"t":"في البيت قبل الرحلة","lines":[
  ["Ahmed","Amir, morgen ist der Ausflug ins Museum.","أمير، بكرة الرحلة للمتحف."],
  ["Amir","Muss ich etwas mitbringen?","لازم أجيب حاجة؟"],
  ["Ahmed","Einen Rucksack mit Essen und Wasser. Und die Erlaubnis muss ich unterschreiben.","شنطة فيها أكل ومياه. ولازم أوقّع الإذن."],
  ["Amir","Wann kommt der Bus zurück?","الباص بيرجع إمتى؟"],
  ["Ahmed","Gegen vier. Die Kosten sind zwölf Euro, das habe ich schon bezahlt.","حوالي ٤. التكلفة ١٢ يورو، دفعتها بالفعل."],
  ["Amir","Gut, dann packe ich meinen Rucksack.","تمام، يبقى هجهز شنطتي."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي لازم الأب يوقعه؟","o":["die Erlaubnis","das Heft","die Rechnung","den Pass"],"a":0},
  {"k":"fill","q":"Der Bus kommt gegen vier ___.","a":"zurück","hint":"يرجع"},
  {"k":"fill","q":"Ich muss die Erlaubnis ___.","a":"unterschreiben","hint":"يوقّع"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","morgen","Der","Ausflug","ins","Museum"],"a":"Der Ausflug ist morgen ins Museum"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Muss ich etwas mitbringen?"}
 ],
 "speak":"Morgen ist der Ausflug ins Museum, ich muss die Erlaubnis unterschreiben."
},
{
 "id":"kid-6","level":"KID","n":6,
 "de":"Beim Kinderarzt","ar":"عند دكتور الأطفال",
 "goal":"تحجز لطفلك عند الدكتور، توصف الأعراض، وتفهم العلاج.",
 "vocab":[
  ["der Kinderarzt","دكتور الأطفال","مذكر"],
  ["das Fieber","الحرارة","محايد"],
  ["der Husten","الكحة","مذكر"],
  ["der Ausschlag","الطفح","مذكر"],
  ["messen","يقيس","فعل منتظم"],
  ["das Medikament","الدوا","محايد"],
  ["die Untersuchung","الفحص","مؤنث"],
  ["die Impfung","التطعيم","مؤنث"],
  ["der Termin","الميعاد","مذكر"],
  ["untersuchen","يفحص","فعل منتظم"]
 ],
 "grammar":{
  "t":"من إمتى: seit + الحالة الثالثة",
  "b":"Er hat seit zwei Tagen Fieber. · Seit gestern hustet er.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Er hat seit zwei Tagen Fieber.","عنده حرارة من يومين."],
   ["Seit gestern hustet er.","من امبارح بيكح."],
   ["Messen Sie bitte die Temperatur.","قيس الحرارة لو سمحت."]
  ]}
 },
 "dialog":{"t":"في عيادة الأطفال","lines":[
  ["Ahmed","Guten Tag, mein Sohn hat seit zwei Tagen Fieber.","نهارك سعيد، ابني عنده حرارة من يومين."],
  ["Ärztin","Wie hoch ist das Fieber?","الحرارة كام؟"],
  ["Ahmed","Neununddreißig. Und er hustet viel.","٣٩. وبيكح كتير."],
  ["Ärztin","Ich untersuche ihn kurz. Öffnen Sie bitte den Mund.","هفحصه بسرعة. افتح بقك لو سمحت."],
  ["Ahmed","Braucht er ein Antibiotikum?","محتاج مضاد حيوي؟"],
  ["Ärztin","Nein, es ist ein Virus. Viel trinken und ein Medikament gegen das Fieber.","لأ، ده فيروس. يشرب كتير ودوا للحرارة."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه سبب المرض؟","o":["ein Virus","ein Beinbruch","eine Allergie","ein Unfall"],"a":0},
  {"k":"fill","q":"Er hat ___ zwei Tagen Fieber.","a":"seit","hint":"من (زمن)"},
  {"k":"fill","q":"Er ___, wenn er krank ist.","a":"hustet","hint":"بيكح"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["hat","Mein","seit","Sohn","Fieber","zwei","Tagen"],"a":"Mein Sohn hat seit zwei Tagen Fieber"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie hoch ist das Fieber?"}
 ],
 "speak":"Mein Sohn hat seit zwei Tagen Fieber und hustet viel."
},
{
 "id":"kid-7","level":"KID","n":7,
 "de":"In der Apotheke für Kinder","ar":"أدوية الطفل في الصيدلية",
 "goal":"تشتري دوا لطفلك، تفهم الجرعة، وتعرف إمتى ترجع للدكتور.",
 "vocab":[
  ["die Apotheke","الصيدلية","مؤنث"],
  ["das Rezept","الروشتة","محايد"],
  ["die Dosierung","الجرعة","مؤنث"],
  ["der Saft","الشراب","مذكر"],
  ["der Löffel","المعلقة","مذكر"],
  ["dreimal täglich","٣ مرات يوميًا","تعبير"],
  ["der Wirkstoff","المادة الفعالة","مذكر"],
  ["die Packung","العلبة","مؤنث"],
  ["das Alter","العمر","محايد"],
  ["vertragen","يتحمل","فعل شاذ"]
 ],
 "grammar":{
  "t":"الجرعة: dreimal täglich nach dem Essen",
  "b":"Geben Sie ihm dreimal täglich einen Löffel nach dem Essen. · Zweimal täglich, morgens und abends.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Dreimal täglich nach dem Essen.","٣ مرات يوميًا بعد الأكل."],
   ["Einen Löffel für Kinder.","معلقة للأطفال."],
   ["Haben Sie ein Rezept?","معاك روشتة؟"]
  ]}
 },
 "dialog":{"t":"في الصيدلية","lines":[
  ["Ahmed","Guten Tag, ich brauche etwas gegen Fieber für mein Kind.","نهارك سعيد، محتاج حاجة للحرارة لطفلي."],
  ["Apothekerin","Wie alt ist das Kind?","الطفل عنده كام سنة؟"],
  ["Ahmed","Drei Jahre, er wiegt fünfzehn Kilo.","٣ سنين، ووزنه ١٥ كيلو."],
  ["Apothekerin","Dann dieser Saft. Dreimal täglich ein Löffel nach dem Essen.","يبقى الشراب ده. ٣ مرات يوميًا معلقة بعد الأكل."],
  ["Ahmed","Brauche ich ein Rezept?","محتاج روشتة؟"],
  ["Apothekerin","Nein, das ist frei verkäuflich. Wenn das Fieber nach drei Tagen bleibt, gehen Sie zum Arzt.","لأ، ده من غير روشتة. لو الحرارة فضلت بعد ٣ أيام روح للدكتور."]
 ]},
 "ex":[
  {"k":"mcq","q":"إمتى يرجع للدكتور؟","o":["wenn das Fieber nach drei Tagen bleibt","sofort","in einem Monat","nie"],"a":0},
  {"k":"fill","q":"Dreimal ___ ein Löffel.","a":"täglich","hint":"يوميًا"},
  {"k":"fill","q":"Wie alt ist das ___?","a":"Kind","hint":"الطفل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ein","Brauche","Rezept","ich"],"a":"Brauche ich ein Rezept"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Dreimal täglich ein Löffel nach dem Essen."}
 ],
 "speak":"Ich brauche einen Saft gegen Fieber für mein Kind, dreimal täglich ein Löffel."
},
{
 "id":"kid-8","level":"KID","n":8,
 "de":"Im Sportverein","ar":"في النادي الرياضي",
 "goal":"تسجل طفلك في نادي، تعرف المواعيد والرسوم والمعدات.",
 "vocab":[
  ["der Verein","النادي","مذكر"],
  ["das Training","التمرين","محايد"],
  ["der Trainer","المدرب","مذكر"],
  ["die Mannschaft","الفريق","مؤنث"],
  ["der Beitrag","الاشتراك","مذكر"],
  ["die Ausrüstung","المعدات","مؤنث"],
  ["die Halle","الصالة","مؤنث"],
  ["anfangen","يبدأ","فعل منفصل"],
  ["die Woche","الأسبوع","مؤنث"],
  ["mitmachen","يشارك","فعل منفصل"]
 ],
 "grammar":{
  "t":"الأيام والتكرار: am Montag, jeden Dienstag",
  "b":"Das Training ist am Montag und am Mittwoch. · Jeden Dienstag von fünf bis sechs.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Das Training ist am Montag.","التمرين يوم الاتنين."],
   ["Jeden Mittwoch von fünf bis sechs.","كل أربع من ٥ لـ٦."],
   ["Der Beitrag ist zehn Euro im Monat.","الاشتراك ١٠ يورو في الشهر."]
  ]}
 },
 "dialog":{"t":"في النادي","lines":[
  ["Ahmed","Guten Tag, ich möchte meinen Sohn für Fußball anmelden.","نهارك سعيد، عايز أسجل ابني في الكورة."],
  ["Trainer","Wie alt ist er? Wir haben eine Gruppe für Kinder von sechs bis acht.","عنده كام سنة؟ عندنا مجموعة من ٦ لـ٨."],
  ["Ahmed","Er ist sieben. Wann ist das Training?","٧ سنين. التمرين إمتى؟"],
  ["Trainer","Montag und Mittwoch von fünf bis sechs in der Halle.","الاتنين والأربع من ٥ لـ٦ في الصالة."],
  ["Ahmed","Was braucht er?","محتاج إيه؟"],
  ["Trainer","Sportschuhe und Trikot. Der Beitrag ist zehn Euro im Monat.","جزمة رياضة وفانلة. الاشتراك ١٠ يورو في الشهر."]
 ]},
 "ex":[
  {"k":"mcq","q":"التمرين في أي يوم؟","o":["Montag und Mittwoch","Dienstag und Donnerstag","nur Freitag","jeden Tag"],"a":0},
  {"k":"fill","q":"Der ___ ist zehn Euro im Monat.","a":"Beitrag","hint":"الاشتراك"},
  {"k":"fill","q":"Das Training ist in der ___.","a":"Halle","hint":"الصالة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Wann","das","Training"],"a":"Wann ist das Training"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Er ist sieben Jahre alt."}
 ],
 "speak":"Ich möchte meinen Sohn für Fußball anmelden, er ist sieben Jahre alt."
},
{
 "id":"kid-9","level":"KID","n":9,
 "de":"Ein Streit in der Schule","ar":"مشكلة في المدرسة",
 "goal":"تتعامل مع مشكلة بين الأطفال بهدوء، وتتكلم مع المدرسة والأهل.",
 "vocab":[
  ["der Streit","الخلاف","مذكر"],
  ["sich streiten","يتخانق","فعل انعكاسي"],
  ["ärgern","يزعّل","فعل منتظم"],
  ["entschuldigen","يعتذر","فعل منتظم"],
  ["die Entschuldigung","الاعتذار","مؤنث"],
  ["das Gespräch","المقابلة","محايد"],
  ["die Lösung","الحل","مؤنث"],
  ["zuhören","يسمع","فعل منفصل"],
  ["ruhig","هادي","صفة"],
  ["die Regel","القاعدة","مؤنث"]
 ],
 "grammar":{
  "t":"sich streiten mit + الشخص",
  "b":"Er hat sich mit einem Jungen gestritten. · Ich spreche ruhig mit beiden Kindern.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Er hat sich mit einem Jungen gestritten.","اتخانق مع ولد."],
   ["Er muss sich entschuldigen.","لازم يعتذر."],
   ["Wir suchen eine Lösung.","بندور على حل."]
  ]}
 },
 "dialog":{"t":"في المدرسة بعد المشكلة","lines":[
  ["Lehrerin","Amir hatte heute Streit mit einem Jungen aus der Klasse.","أمير اتخانق النهاردة مع ولد في الفصل."],
  ["Ahmed","Was ist passiert?","حصل إيه؟"],
  ["Lehrerin","Der Junge hat ihn geärgert, dann haben beide geschubst.","الولد زعّله، وبعدها الاتنين زقّوا بعض."],
  ["Ahmed","Hat Amir sich entschuldigt?","أمير اعتذر؟"],
  ["Lehrerin","Noch nicht. Ich möchte mit beiden Eltern sprechen.","لسه. عايزة أتكلم مع أهل الاتنين."],
  ["Ahmed","Gut. Ich spreche heute ruhig mit ihm, und morgen entschuldigt er sich.","تمام. هتكلم معاه النهاردة بهدوء، وبكرة يعتذر."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي هيحصل بكرة؟","o":["Amir entschuldigt sich","Amir bleibt zu Hause","Die Klasse wird geteilt","Nichts"],"a":0},
  {"k":"fill","q":"Der Junge hat ihn ___.","a":"geärgert","hint":"زعّله"},
  {"k":"fill","q":"Er muss sich ___.","a":"entschuldigen","hint":"يعتذر"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Streit","Amir","hatte","mit","einem","Jungen"],"a":"Amir hatte Streit mit einem Jungen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Was ist passiert?"}
 ],
 "speak":"Amir hatte Streit mit einem Jungen, morgen entschuldigt er sich."
},
{
 "id":"kid-10","level":"KID","n":10,
 "de":"Krankmeldung für das Kind","ar":"إجازة مرضية للطفل",
 "goal":"تبلّغ المدرسة أو الحضانة بمرض الطفل، وتاخد شهادة الدكتور.",
 "vocab":[
  ["die Krankmeldung","إبلاغ المرض","مؤنث"],
  ["krank","مريض","صفة"],
  ["die Bescheinigung","الشهادة","مؤنث"],
  ["die Schule","المدرسة","مؤنث"],
  ["anrufen","يتصل","فعل منفصل"],
  ["fehlen","يغيب","فعل منتظم"],
  ["der Tag","اليوم","مذكر"],
  ["die Entschuldigung","عذر الغياب","مؤنث"],
  ["das Sekretariat","مكتب الإدارة","محايد"],
  ["die Rückkehr","الرجوع","مؤنث"]
 ],
 "grammar":{
  "t":"الجملة الثانوية مع dass في الإبلاغ",
  "b":"Ich möchte mitteilen, dass mein Sohn krank ist. · Die Ärztin sagt, dass er drei Tage zu Hause bleiben soll.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Mein Sohn ist heute krank.","ابني مريض النهاردة."],
   ["Er fehlt drei Tage.","هيغيب ٣ أيام."],
   ["Ich bringe die Bescheinigung.","هجيب الشهادة."]
  ]}
 },
 "dialog":{"t":"على تليفون المدرسة","lines":[
  ["Ahmed","Guten Morgen, hier spricht Ahmed, der Vater von Amir.","صباح الخير، أنا أحمد والد أمير."],
  ["Sekretariat","Guten Morgen. Was kann ich für Sie tun?","صباح الخير. أخدمك في إيه؟"],
  ["Ahmed","Mein Sohn ist krank und kommt heute nicht.","ابني مريض ومش جاي النهاردة."],
  ["Sekretariat","Danke für die Meldung. Bringen Sie eine Bescheinigung vom Arzt?","شكرًا على الإبلاغ. هتجيب شهادة من الدكتور؟"],
  ["Ahmed","Ja, ab dem dritten Tag. Die Ärztin sagt, dass er eine Woche zu Hause bleibt.","أيوه، من اليوم التالت. الدكتورة قالت يفضل في البيت أسبوع."],
  ["Sekretariat","Gut. Gute Besserung und melden Sie sich vor der Rückkehr.","تمام. شفاء عاجل، وكلّمنا قبل ما يرجع."]
 ]},
 "ex":[
  {"k":"mcq","q":"إمتى لازم الشهادة من الدكتور؟","o":["ab dem dritten Tag","am ersten Tag","gar nicht","am letzten Tag"],"a":0},
  {"k":"fill","q":"Mein Sohn ist heute ___.","a":"krank","hint":"مريض"},
  {"k":"fill","q":"Er ___ eine Woche zu Hause.","a":"bleibt","hint":"يفضل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Mein","heute","Sohn","krank"],"a":"Mein Sohn ist heute krank"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Mein Sohn ist krank und kommt heute nicht."}
 ],
 "speak":"Mein Sohn ist krank und kommt heute nicht in die Schule."
}
]

TRACKS.append({"id":"kid","name":"ألماني الأطفال والمدرسة","desc":"حضانة، مدرسة، دكتور أطفال، نادي ومشاكل الأطفال","lessons":KID_LESSONS})

JOB_LESSONS = [
{
 "id":"job-1","level":"JOB","n":1,
 "de":"Die Vorbereitung auf das Gespräch","ar":"التحضير للمقابلة",
 "goal":"تجهز نفسك للمقابلة، تعرف الشركة، وتحضر الأوراق.",
 "vocab":[
  ["das Vorstellungsgespräch","مقابلة العمل","محايد"],
  ["die Vorbereitung","التحضير","مؤنث"],
  ["die Stelle","الوظيفة","مؤنث"],
  ["die Firma","الشركة","مؤنث"],
  ["der Lebenslauf","السيرة الذاتية","مذكر"],
  ["die Unterlagen","المستندات","جمع"],
  ["sich informieren","يستعلم","فعل انعكاسي"],
  ["die Website","الموقع الإلكتروني","مؤنث"],
  ["pünktlich","في الميعاد","صفة"],
  ["die Frage","السؤال","مؤنث"]
 ],
 "grammar":{
  "t":"قبل المقابلة: sich informieren über + الحالة الرابعة",
  "b":"Ich informiere mich über die Firma. · Ich bereite mich auf das Gespräch vor.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich informiere mich über die Firma.","بستعلم عن الشركة."],
   ["Ich bereite mich auf das Gespräch vor.","بحضر للمقابلة."],
   ["Ich komme zehn Minuten früher.","باجي قبلها ١٠ دقايق."]
  ]}
 },
 "dialog":{"t":"قبل المقابلة بيوم","lines":[
  ["Ahmed","Morgen habe ich ein Vorstellungsgespräch.","بكرة عندي مقابلة عمل."],
  ["Freund","Hast du dich über die Firma informiert?","استعلمت عن الشركة؟"],
  ["Ahmed","Ja, ich habe die Website gelesen und zwei Fragen vorbereitet.","أيوه، قريت الموقع وحضرت سؤالين."],
  ["Freund","Und deine Unterlagen?","وأوراقك؟"],
  ["Ahmed","Lebenslauf, Zeugnisse und die Einladung habe ich in einer Mappe.","السيرة والشهادات والدعوة في ملف."],
  ["Freund","Gut. Sei zehn Minuten früher da und schalte das Handy aus.","تمام. كون قبلها ١٠ دقايق واقفل الموبايل."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي حضره أحمد؟","o":["zwei Fragen","ein Essen","ein Taxi","eine Rede"],"a":0},
  {"k":"fill","q":"Ich informiere mich ___ die Firma.","a":"über","hint":"حرف جر"},
  {"k":"fill","q":"Ich bereite mich auf das Gespräch ___.","a":"vor","hint":"آخر الفعل المنفصل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["habe","Ich","ein","Vorstellungsgespräch","morgen"],"a":"Ich habe morgen ein Vorstellungsgespräch"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Hast du dich über die Firma informiert?"}
 ],
 "speak":"Ich bereite mich auf das Vorstellungsgespräch vor und informiere mich über die Firma."
},
{
 "id":"job-2","level":"JOB","n":2,
 "de":"Sich vorstellen","ar":"التعريف بنفسك",
 "goal":"تعرف بنفسك باحتراف في دقيقة، وتذكر خبرتك وأهدافك.",
 "vocab":[
  ["sich vorstellen","يعرّف بنفسه","فعل انعكاسي"],
  ["die Erfahrung","الخبرة","مؤنث"],
  ["der Beruf","المهنة","مذكر"],
  ["die Ausbildung","التعليم / التدريب","مؤنث"],
  ["die Aufgabe","المهمة","مؤنث"],
  ["verantwortlich","مسؤول عن","صفة"],
  ["das Team","الفريق","محايد"],
  ["der Schwerpunkt","مجال التركيز","مذكر"],
  ["zurzeit","حاليًا","ظرف"],
  ["die Kenntnisse","المعرفة / المهارات","جمع"]
 ],
 "grammar":{
  "t":"seit + مدة في المضارع: seit fünf Jahren",
  "b":"Ich arbeite seit fünf Jahren als Ingenieur. · Seit zwei Jahren leite ich ein Team.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich arbeite seit fünf Jahren als Ingenieur.","بشتغل مهندس من ٥ سنين."],
   ["Ich bin für die Qualität verantwortlich.","أنا مسؤول عن الجودة."],
   ["Mein Schwerpunkt ist die Planung.","مجال تركيزي التخطيط."]
  ]}
 },
 "dialog":{"t":"في المقابلة","lines":[
  ["Personalchef","Stellen Sie sich bitte kurz vor.","عرّف بنفسك باختصار لو سمحت."],
  ["Ahmed","Ich bin Ahmed Maged, Ingenieur für Maschinenbau.","أنا أحمد ماجد، مهندس ميكانيكا."],
  ["Personalchef","Wo haben Sie bisher gearbeitet?","اشتغلت فين قبل كده؟"],
  ["Ahmed","Seit fünf Jahren in einer Firma in Kairo, zuletzt als Teamleiter.","٥ سنين في شركة في القاهرة، وآخر حاجة كقائد فريق."],
  ["Personalchef","Was waren Ihre Aufgaben?","كانت مهامك إيه؟"],
  ["Ahmed","Ich war für die Planung und die Qualität von drei Linien verantwortlich.","كنت مسؤول عن التخطيط والجودة لثلاثة خطوط."]
 ]},
 "ex":[
  {"k":"mcq","q":"أحمد كان مسؤول عن إيه؟","o":["Planung und Qualität","Marketing und Verkauf","Buchhaltung","Personal"],"a":0},
  {"k":"fill","q":"Ich arbeite ___ fünf Jahren hier.","a":"seit","hint":"من (مدة)"},
  {"k":"fill","q":"Ich bin für die Qualität ___.","a":"verantwortlich","hint":"مسؤول"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["sich","bitte","Stellen","Sie","kurz","vor"],"a":"Stellen Sie sich bitte kurz vor"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Was waren Ihre Aufgaben?"}
 ],
 "speak":"Ich bin Ahmed Maged, Ingenieur für Maschinenbau, und arbeite seit fünf Jahren in diesem Bereich."
},
{
 "id":"job-3","level":"JOB","n":3,
 "de":"Stärken und Schwächen","ar":"نقاط القوة والضعف",
 "goal":"تتكلم عن قوتك بثقة، وتذكر ضعف واحد وتحسنه.",
 "vocab":[
  ["die Stärke","نقطة القوة","مؤنث"],
  ["die Schwäche","نقطة الضعف","مؤنث"],
  ["zuverlässig","موثوق","صفة"],
  ["belastbar","يتحمل الضغط","صفة"],
  ["selbstständig","يشتغل لوحده","صفة"],
  ["die Geduld","الصبر","مؤنث"],
  ["das Detail","التفصيل","محايد"],
  ["verbessern","يحسّن","فعل منتظم"],
  ["die Aufgabe","المهمة","مؤنث"],
  ["die Kritik","النقد","مؤنث"]
 ],
 "grammar":{
  "t":"الوصف بالصفة: Ich bin zuverlässig und arbeite selbstständig",
  "b":"Ich bin zuverlässig und belastbar. · Ich arbeite gern im Team. · Ich achte auf Details.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich bin zuverlässig.","أنا موثوق."],
   ["Ich arbeite selbstständig.","بشتغل لوحدي."],
   ["Ich lerne aus Kritik.","بتعلم من النقد."]
  ]}
 },
 "dialog":{"t":"في المقابلة","lines":[
  ["Personalchef","Was sind Ihre Stärken?","نقاط قوتك إيه؟"],
  ["Ahmed","Ich bin zuverlässig, belastbar und arbeite selbstständig.","أنا موثوق، بتحمل الضغط، وبشتغل لوحدي."],
  ["Personalchef","Und Ihre Schwächen?","ونقاط ضعفك؟"],
  ["Ahmed","Ich war früher zu ungeduldig bei Details.","زمان كنت مش صبور كفاية في التفاصيل."],
  ["Personalchef","Und was haben Sie dagegen gemacht?","وعملت إيه في ده؟"],
  ["Ahmed","Ich mache jetzt Checklisten und lasse die Arbeit einmal prüfen.","بقيت بعمل قوائم مراجعة وبخلي الشغل يتراجع مرة."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي عمله عشان ضعفه؟","o":["Checklisten und eine Prüfung","mehr Pausen","weniger Arbeit","ein neues Team"],"a":0},
  {"k":"fill","q":"Ich bin ___ und belastbar.","a":"zuverlässig","hint":"موثوق"},
  {"k":"fill","q":"Ich will mich ___.","a":"verbessern","hint":"أحسّن نفسي"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["sind","Was","Ihre","Stärken"],"a":"Was sind Ihre Stärken"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich arbeite selbstständig und belastbar."}
 ],
 "speak":"Ich bin zuverlässig und belastbar, und ich lerne aus Kritik."
},
{
 "id":"job-4","level":"JOB","n":4,
 "de":"Über die Erfahrung sprechen","ar":"الكلام عن الخبرة",
 "goal":"تحكي عن خبرتك بمثال واضح، وتوضح نتائج شغلك.",
 "vocab":[
  ["die Erfahrung","الخبرة","مؤنث"],
  ["das Projekt","المشروع","محايد"],
  ["das Ergebnis","النتيجة","محايد"],
  ["die Verantwortung","المسؤولية","مؤنث"],
  ["leiten","يقود","فعل منتظم"],
  ["verbessern","يحسّن","فعل منتظم"],
  ["die Lösung","الحل","مؤنث"],
  ["der Erfolg","النجاح","مذكر"],
  ["das Beispiel","المثال","محايد"],
  ["die Zusammenarbeit","التعاون","مؤنث"]
 ],
 "grammar":{
  "t":"الماضي البسيط للأفعال الضعيفة: leitete / verbesserte",
  "b":"Ich leitete ein Projekt mit acht Personen. · Wir verbesserten die Qualität um zwanzig Prozent.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich leitete ein Projekt mit acht Personen.","قدت مشروع مع ٨ أشخاص."],
   ["Wir verbesserten die Qualität.","حسّنا الجودة."],
   ["Das war ein Erfolg für das Team.","ده كان نجاح للفريق."]
  ]}
 },
 "dialog":{"t":"في المقابلة","lines":[
  ["Personalchef","Erzählen Sie mir von einem Projekt.","احكيلي عن مشروع."],
  ["Ahmed","Ich leitete ein Projekt mit acht Personen in der Produktion.","قدت مشروع مع ٨ أشخاص في الإنتاج."],
  ["Personalchef","Was war das Ziel?","الهدف كان إيه؟"],
  ["Ahmed","Wir wollten die Fehlerquote senken. Am Ende waren es zwanzig Prozent weniger.","كنا عايزين نقلل نسبة الأخطاء. في الآخر بقت أقل ٢٠٪."],
  ["Personalchef","Wie haben Sie das gemacht?","عملت ده إزاي؟"],
  ["Ahmed","Mit einer neuen Checkliste und einer kurzen Schulung für das Team.","بقائمة مراجعة جديدة وتدريب قصير للفريق."]
 ]},
 "ex":[
  {"k":"mcq","q":"النتيجة كانت إيه؟","o":["zwanzig Prozent weniger Fehler","mehr Fehler","keine Änderung","ein neues Team"],"a":0},
  {"k":"fill","q":"Ich ___ ein Projekt mit acht Personen.","a":"leitete","hint":"قدت (ماضي)"},
  {"k":"fill","q":"Wir wollten die Fehlerquote ___.","a":"senken","hint":"نقلل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["von","Erzählen","Sie","einem","mir","Projekt"],"a":"Erzählen Sie mir von einem Projekt"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das war ein Erfolg für das Team."}
 ],
 "speak":"Ich leitete ein Projekt mit acht Personen und wir senkten die Fehlerquote um zwanzig Prozent."
},
{
 "id":"job-5","level":"JOB","n":5,
 "de":"Das Gehalt verhandeln","ar":"التفاوض على الراتب",
 "goal":"تسأل عن الراتب، تقول توقعك، وتتفاوض بهدوء.",
 "vocab":[
  ["das Gehalt","الراتب","محايد"],
  ["die Erwartung","التوقع","مؤنث"],
  ["die Spanne","النطاق","مؤنث"],
  ["das Angebot","العرض","محايد"],
  ["verhandeln","يتفاوض","فعل منتظم"],
  ["die Zulage","البدل","مؤنث"],
  ["die Arbeitszeit","ساعات العمل","مؤنث"],
  ["der Urlaub","الإجازة","مذكر"],
  ["brutto","إجمالي","ظرف"],
  ["netto","صافي","ظرف"]
 ],
 "grammar":{
  "t":"التوقع: Ich stelle mir ... vor",
  "b":"Ich stelle mir ein Gehalt zwischen fünftausend und fünftausendfünfhundert vor. · Brutto oder netto?",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich stelle mir fünftausend Euro vor.","بتصور ٥٠٠٠ يورو."],
   ["Ist das brutto oder netto?","ده إجمالي ولا صافي؟"],
   ["Wie viele Tage Urlaub gibt es?","كام يوم إجازة؟"]
  ]}
 },
 "dialog":{"t":"في المقابلة","lines":[
  ["Personalchef","Wie sind Ihre Gehaltsvorstellungen?","توقعاتك للراتب إيه؟"],
  ["Ahmed","Ich stelle mir ein Gehalt zwischen fünftausend und fünftausendfünfhundert vor.","بتصور راتب بين ٥٠٠٠ و٥٥٠٠."],
  ["Personalchef","Das ist brutto. Wir können fünftausend anbieten.","ده إجمالي. نقدر نعرض ٥٠٠٠."],
  ["Ahmed","Gibt es eine Zulage für die Schichtarbeit?","فيه بدل للشغل بالورديات؟"],
  ["Personalchef","Ja, zweihundert Euro im Monat.","أيوه، ٢٠٠ يورو في الشهر."],
  ["Ahmed","Dann sind fünftausend mit Zulage für mich in Ordnung.","يبقى ٥٠٠٠ مع البدل مناسب ليّا."]
 ]},
 "ex":[
  {"k":"mcq","q":"البدل كام؟","o":["zweihundert Euro","fünfhundert Euro","fünfzig Euro","kein Geld"],"a":0},
  {"k":"fill","q":"Ich stelle ___ ein Gehalt von fünftausend vor.","a":"mir","hint":"ضمير انعكاسي"},
  {"k":"fill","q":"Ist das ___ oder netto?","a":"brutto","hint":"إجمالي"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["sind","Wie","Gehaltsvorstellungen","Ihre"],"a":"Wie sind Ihre Gehaltsvorstellungen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie viele Tage Urlaub gibt es?"}
 ],
 "speak":"Ich stelle mir ein Gehalt zwischen fünftausend und fünftausendfünfhundert Euro vor."
},
{
 "id":"job-6","level":"JOB","n":6,
 "de":"Fragen zur Firma","ar":"أسئلة عن الشركة",
 "goal":"تسأل أسئلة ذكية عن الفريق والمهام والتطوير.",
 "vocab":[
  ["die Abteilung","القسم","مؤنث"],
  ["die Einarbeitung","التدريب الأولي","مؤنث"],
  ["die Weiterbildung","التطوير المهني","مؤنث"],
  ["die Aufgabe","المهمة","مؤنث"],
  ["das Team","الفريق","محايد"],
  ["die Zusammenarbeit","التعاون","مؤنث"],
  ["die Frage","السؤال","مؤنث"],
  ["der Alltag","اليوم العادي","مذكر"],
  ["die Chance","الفرصة","مؤنث"],
  ["die Entwicklung","التطور","مؤنث"]
 ],
 "grammar":{
  "t":"السؤال المؤدب: Wie sieht ... aus? / Wie läuft ...?",
  "b":"Wie sieht ein normaler Arbeitstag aus? · Wie läuft die Einarbeitung?",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Wie sieht der Arbeitstag aus?","يوم الشغل شكله إيه؟"],
   ["Wie läuft die Einarbeitung?","التدريب الأولي بيمشي إزاي؟"],
   ["Gibt es Weiterbildung?","فيه تطوير مهني؟"]
  ]}
 },
 "dialog":{"t":"في المقابلة","lines":[
  ["Personalchef","Haben Sie noch Fragen an uns?","عندك أسئلة تانية؟"],
  ["Ahmed","Ja. Wie viele Personen sind in der Abteilung?","أيوه. كام واحد في القسم؟"],
  ["Personalchef","Zwölf, aufgeteilt in zwei Teams.","١٢، مقسمين على فريقين."],
  ["Ahmed","Wie läuft die Einarbeitung?","التدريب الأولي بيمشي إزاي؟"],
  ["Personalchef","Vier Wochen mit einem Paten und einer Schulung.","٤ أسابيع مع زميل مسؤول وتدريب."],
  ["Ahmed","Gibt es Weiterbildung? Das ist mir wichtig.","فيه تطوير مهني؟ ده مهم ليّا."]
 ]},
 "ex":[
  {"k":"mcq","q":"التدريب الأولي بيمشي إزاي؟","o":["vier Wochen mit einem Paten","einen Tag","gar nicht","sechs Monate allein"],"a":0},
  {"k":"fill","q":"Wie viele Personen sind in der ___?","a":"Abteilung","hint":"القسم"},
  {"k":"fill","q":"Gibt es ___?","a":"Weiterbildung","hint":"تطوير مهني"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","Fragen","Haben","noch","an","uns"],"a":"Haben Sie noch Fragen an uns"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie läuft die Einarbeitung?"}
 ],
 "speak":"Wie läuft die Einarbeitung und gibt es Weiterbildung? Das ist mir wichtig."
},
{
 "id":"job-7","level":"JOB","n":7,
 "de":"Nachfassen nach dem Gespräch","ar":"المتابعة بعد المقابلة",
 "goal":"تبعت إيميل متابعة قصير، وتسأل عن الخطوة الجاية.",
 "vocab":[
  ["die Nachricht","الرسالة","مؤنث"],
  ["die Rückmeldung","الرد","مؤنث"],
  ["die Entscheidung","القرار","مؤنث"],
  ["der Eindruck","الانطباع","مذكر"],
  ["sich bedanken","يشكر","فعل انعكاسي"],
  ["die Einladung","الدعوة","مؤنث"],
  ["der Termin","الميعاد","مذكر"],
  ["die Unterlagen","المستندات","جمع"],
  ["nachfassen","يتابع","فعل منفصل"],
  ["die Absage","الرفض","مؤنث"]
 ],
 "grammar":{
  "t":"خطاب الشكر: Vielen Dank für ...",
  "b":"Vielen Dank für das Gespräch. · Ich freue mich auf Ihre Rückmeldung.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Vielen Dank für das Gespräch.","شكرًا جزيلًا على المقابلة."],
   ["Ich freue mich auf Ihre Antwort.","مستني ردكم."],
   ["Wann können Sie sich melden?","تقدر ترد إمتى؟"]
  ]}
 },
 "dialog":{"t":"إيميل متابعة","lines":[
  ["Ahmed","Guten Tag Herr Weber, vielen Dank für das Gespräch gestern.","نهارك سعيد مستر فيبر، شكرًا على مقابلة امبارح."],
  ["Personalchef","Guten Tag Herr Maged, gern. Es war ein guter Eindruck.","نهارك سعيد مستر ماجد، العفو. كان انطباع كويس."],
  ["Ahmed","Wann kann ich mit einer Rückmeldung rechnen?","أعرف الرد إمتى؟"],
  ["Personalchef","Bis Ende der Woche. Wir sprechen noch mit dem Teamleiter.","لحد آخر الأسبوع. لسه هنتكلم مع قائد الفريق."],
  ["Ahmed","Soll ich noch Unterlagen schicken?","أبعت أوراق تانية؟"],
  ["Personalchef","Nein, danke. Alles ist da.","لأ، شكرًا. كل حاجة موجودة."]
 ]},
 "ex":[
  {"k":"mcq","q":"الرد هييجي إمتى؟","o":["bis Ende der Woche","sofort","in einem Monat","nach einem Jahr"],"a":0},
  {"k":"fill","q":"Vielen Dank für das ___.","a":"Gespräch","hint":"المقابلة"},
  {"k":"fill","q":"Ich freue mich auf Ihre ___.","a":"Rückmeldung","hint":"الرد"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["für","Dank","Vielen","das","Gespräch"],"a":"Vielen Dank für das Gespräch"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wann kann ich mit einer Rückmeldung rechnen?"}
 ],
 "speak":"Vielen Dank für das Gespräch, ich freue mich auf Ihre Rückmeldung."
},
{
 "id":"job-8","level":"JOB","n":8,
 "de":"Eine Gehaltserhöhung bitten","ar":"طلب زيادة الراتب",
 "goal":"تطلب زيادة، تشرح سببها بالنتائج، وتسمع الرد.",
 "vocab":[
  ["die Gehaltserhöhung","زيادة الراتب","مؤنث"],
  ["die Leistung","الأداء","مؤنث"],
  ["das Ergebnis","النتيجة","محايد"],
  ["die Verantwortung","المسؤولية","مؤنث"],
  ["der Vorschlag","الاقتراح","مذكر"],
  ["das Gespräch","المقابلة","محايد"],
  ["begründen","يعلل","فعل منتظم"],
  ["der Vergleich","المقارنة","مذكر"],
  ["die Aufgabe","المهمة","مؤنث"],
  ["übernehmen","يتولى","فعل شاذ"]
 ],
 "grammar":{
  "t":"الطلب المؤدب: Ich möchte ... ansprechen",
  "b":"Ich möchte die Gehaltserhöhung ansprechen. · Ich habe mehr Verantwortung übernommen.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich möchte über mein Gehalt sprechen.","عايز أتكلم عن راتبي."],
   ["Ich habe mehr Verantwortung übernommen.","توليت مسؤولية أكبر."],
   ["Was ist möglich?","إيه الممكن؟"]
  ]}
 },
 "dialog":{"t":"مع المدير","lines":[
  ["Ahmed","Haben Sie kurz Zeit? Ich möchte über mein Gehalt sprechen.","عندك دقيقة؟ عايز أتكلم عن راتبي."],
  ["Chef","Ja, setzen Sie sich. Was ist der Grund?","أيوه، اقعد. السبب إيه؟"],
  ["Ahmed","Ich habe dieses Jahr zwei Projekte übernommen und die Qualität verbessert.","السنة دي توليت مشروعين وحسّنت الجودة."],
  ["Chef","Das stimmt. Was stellen Sie sich vor?","ده صح. بتصور إيه؟"],
  ["Ahmed","Acht Prozent mehr, etwa dreihundert Euro.","زيادة ٨٪، حوالي ٣٠٠ يورو."],
  ["Chef","Ich prüfe es mit der Personalabteilung und antworte nächste Woche.","هراجعها مع الموارد البشرية وأرد الأسبوع الجاي."]
 ]},
 "ex":[
  {"k":"mcq","q":"طلب زيادة قد إيه؟","o":["acht Prozent","zwanzig Prozent","fünf Prozent","nichts"],"a":0},
  {"k":"fill","q":"Ich möchte über mein ___ sprechen.","a":"Gehalt","hint":"الراتب"},
  {"k":"fill","q":"Ich habe zwei Projekte ___.","a":"übernommen","hint":"توليت"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Zeit","Haben","kurz","Sie"],"a":"Haben Sie kurz Zeit"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich möchte über mein Gehalt sprechen."}
 ],
 "speak":"Ich möchte über mein Gehalt sprechen, weil ich zwei Projekte übernommen habe."
},
{
 "id":"job-9","level":"JOB","n":9,
 "de":"Das Mitarbeitergespräch","ar":"تقييم الأداء مع المدير",
 "goal":"تفهم تقييمك، تتكلم عن أهدافك، وتتفق على خطة.",
 "vocab":[
  ["das Mitarbeitergespräch","مقابلة تقييم الأداء","محايد"],
  ["das Ziel","الهدف","محايد"],
  ["die Rückmeldung","الملاحظات","مؤنث"],
  ["die Entwicklung","التطور","مؤنث"],
  ["die Vereinbarung","الاتفاق","مؤنث"],
  ["erreichen","يحقق","فعل منتظم"],
  ["die Kritik","النقد","مؤنث"],
  ["die Stärke","القوة","مؤنث"],
  ["der Bereich","المجال","مذكر"],
  ["die Schulung","التدريب","مؤنث"]
 ],
 "grammar":{
  "t":"الأهداف: Ich möchte ... erreichen",
  "b":"Ich möchte die Fehlerquote senken. · Nächstes Jahr möchte ich eine Schulung machen.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich habe meine Ziele erreicht.","حققت أهدافي."],
   ["Wo sehen Sie sich in zwei Jahren?","شايف نفسك فين بعد سنتين؟"],
   ["Wir treffen eine Vereinbarung.","بنعمل اتفاق."]
  ]}
 },
 "dialog":{"t":"مقابلة التقييم","lines":[
  ["Chef","Sie haben Ihre Ziele dieses Jahr erreicht. Gut gemacht.","حققت أهدافك السنة دي. عمل كويس."],
  ["Ahmed","Danke. Wo sehen Sie noch Verbesserung?","شكرًا. شايف فيه تحسين فين؟"],
  ["Chef","Bei der Dokumentation. Das kostet uns Zeit im Team.","في التوثيق. ده بياخد وقت من الفريق."],
  ["Ahmed","Das sehe ich auch. Ich möchte eine Schulung dazu machen.","أنا شايف ده كمان. عايز أعمل تدريب فيه."],
  ["Chef","Gut. Und was ist Ihr Ziel für nächstes Jahr?","تمام. وهدفك للسنة الجاية إيه؟"],
  ["Ahmed","Ich möchte ein kleines Team leiten.","عايز أقود فريق صغير."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه اللي محتاج تحسين؟","o":["die Dokumentation","die Qualität","das Gehalt","der Urlaub"],"a":0},
  {"k":"fill","q":"Sie haben Ihre Ziele ___.","a":"erreicht","hint":"حققت"},
  {"k":"fill","q":"Ich möchte eine ___ machen.","a":"Schulung","hint":"تدريب"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["sehen","Wo","Sie","Verbesserung"],"a":"Wo sehen Sie Verbesserung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Sie haben Ihre Ziele erreicht."}
 ],
 "speak":"Ich habe meine Ziele erreicht und möchte nächstes Jahr ein kleines Team leiten."
},
{
 "id":"job-10","level":"JOB","n":10,
 "de":"Ein anderes Angebot prüfen","ar":"مقارنة عرض عمل تاني",
 "goal":"تقارن عرضين، تسأل عن التفاصيل، وتاخد قرار.",
 "vocab":[
  ["das Angebot","العرض","محايد"],
  ["der Vertrag","العقد","مذكر"],
  ["die Frist","المهلة","مؤنث"],
  ["die Bedingung","الشرط","مؤنث"],
  ["vergleichen","يقارن","فعل شاذ"],
  ["die Entscheidung","القرار","مؤنث"],
  ["die Kündigungsfrist","مدة الإخطار","مؤنث"],
  ["der Standort","مكان العمل","مذكر"],
  ["die Probezeit","فترة التجربة","مؤنث"],
  ["bedenken","يفكر في","فعل منتظم"]
 ],
 "grammar":{
  "t":"المقارنة: besser als / genauso ... wie",
  "b":"Das Angebot ist besser als das erste. · Der Weg ist genauso lang wie vorher.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Das Angebot ist besser.","العرض أحسن."],
   ["Wie lang ist die Probezeit?","فترة التجربة قد إيه؟"],
   ["Ich brauche Bedenkzeit.","محتاج وقت أفكر."]
  ]}
 },
 "dialog":{"t":"على التليفون مع الشركة التانية","lines":[
  ["Personalchef","Wir möchten Ihnen die Stelle anbieten.","عايزين نعرض عليك الوظيفة."],
  ["Ahmed","Vielen Dank. Können Sie mir die Bedingungen schicken?","شكرًا جزيلًا. ممكن تبعتولي الشروط؟"],
  ["Personalchef","Ja, mit Gehalt, Probezeit und Kündigungsfrist.","أيوه، بالراتب وفترة التجربة ومدة الإخطار."],
  ["Ahmed","Wie lange ist die Probezeit?","فترة التجربة قد إيه؟"],
  ["Personalchef","Sechs Monate, wie üblich. Der Standort ist in der Innenstadt.","٦ شهور، زي المعتاد. مكان العمل في وسط البلد."],
  ["Ahmed","Ich brauche eine Woche Bedenkzeit, dann antworte ich.","محتاج أسبوع أفكر وبعدها أرد."]
 ]},
 "ex":[
  {"k":"mcq","q":"فترة التجربة قد إيه؟","o":["sechs Monate","drei Monate","ein Jahr","zwei Wochen"],"a":0},
  {"k":"fill","q":"Können Sie mir die ___ schicken?","a":"Bedingungen","hint":"الشروط"},
  {"k":"fill","q":"Ich brauche eine Woche ___.","a":"Bedenkzeit","hint":"وقت للتفكير"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Wie","die","Probezeit","lang"],"a":"Wie lang ist die Probezeit"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wir möchten Ihnen die Stelle anbieten."}
 ],
 "speak":"Vielen Dank für das Angebot, ich brauche eine Woche Bedenkzeit."
}
]

TRACKS.append({"id":"job","name":"ألماني المقابلة والترقي","desc":"مقابلة عمل، تفاوض راتب، تقييم أداء وعرض بديل","lessons":JOB_LESSONS})

EXAM_LESSONS = [
{
 "id":"exam-1","level":"EXAM","n":1,
 "de":"Lesen: Texte verstehen","ar":"القراءة وفهم النصوص",
 "goal":"تقرا نص في الامتحان، تلاقي المعلومة بسرعة، وتجاوب صح.",
 "vocab":[
  ["der Text","النص","مذكر"],
  ["die Überschrift","العنوان","مؤنث"],
  ["die Aufgabe","المهمة","مؤنث"],
  ["die Lösung","الحل","مؤنث"],
  ["der Absatz","الفقرة","مذكر"],
  ["die Anzeige","الإعلان","مؤنث"],
  ["passen","يناسب","فعل منتظم"],
  ["die Aussage","العبارة","مؤنث"],
  ["richtig","صح","صفة"],
  ["falsch","غلط","صفة"]
 ],
 "grammar":{
  "t":"الكلمات المفتاحية: Schlüsselwörter suchen",
  "b":"Lesen Sie zuerst die Überschrift. · Suchen Sie die Schlüsselwörter in der Aufgabe.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Lesen Sie zuerst die Aufgabe.","اقرا المهمة الأول."],
   ["Suchen Sie Schlüsselwörter.","دور على الكلمات المفتاحية."],
   ["Ist die Aussage richtig oder falsch?","العبارة صح ولا غلط؟"]
  ]}
 },
 "dialog":{"t":"في حصة التحضير للامتحان","lines":[
  ["Lehrerin","Wie fangen Sie beim Lesen an?","بتبدأ القراءة إزاي؟"],
  ["Ahmed","Ich lese zuerst die Aufgabe, dann den Text.","بقرا المهمة الأول، وبعدها النص."],
  ["Lehrerin","Warum?","ليه؟"],
  ["Ahmed","Dann weiß ich, welche Informationen ich suche.","عشان أعرف أدور على إيه."],
  ["Lehrerin","Genau. Unterstreichen Sie die Schlüsselwörter.","بالظبط. خطّط تحت الكلمات المفتاحية."],
  ["Ahmed","Und wenn ich ein Wort nicht kenne?","ولو مش عارف كلمة؟"],
  ["Lehrerin","Weiterlesen. Der Zusammenhang hilft oft.","كمّل. السياق بيساعد كتير."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه أول حاجة يقراها؟","o":["die Aufgabe","den ganzen Text","die Lösung","das Wörterbuch"],"a":0},
  {"k":"fill","q":"Suchen Sie die ___ in der Aufgabe.","a":"Schlüsselwörter","hint":"الكلمات المفتاحية"},
  {"k":"fill","q":"Ist die Aussage richtig oder ___?","a":"falsch","hint":"غلط"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["zuerst","Ich","die","lese","Aufgabe"],"a":"Ich lese zuerst die Aufgabe"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Zusammenhang hilft oft."}
 ],
 "speak":"Beim Lesen lese ich zuerst die Aufgabe und suche die Schlüsselwörter."
},
{
 "id":"exam-2","level":"EXAM","n":2,
 "de":"Hören: Ansagen und Gespräche","ar":"الاستماع للإعلانات والمحادثات",
 "goal":"تسمع إعلان أو محادثة، تلقط الأرقام والمعلومات المهمة.",
 "vocab":[
  ["die Ansage","الإعلان الصوتي","مؤنث"],
  ["das Gespräch","المحادثة","محايد"],
  ["die Information","المعلومة","مؤنث"],
  ["der Bahnsteig","الرصيف","مذكر"],
  ["die Abfahrt","القيام","مؤنث"],
  ["die Uhrzeit","الوقت","مؤنث"],
  ["verstehen","يفهم","فعل شاذ"],
  ["notieren","يسجّل","فعل منتظم"],
  ["der Zusammenhang","السياق","مذكر"],
  ["die Wiederholung","الإعادة","مؤنث"]
 ],
 "grammar":{
  "t":"الأرقام والأوقات في الاستماع",
  "b":"Der Zug fährt um vierzehn Uhr dreißig. · Gleis neun, Abfahrt in fünf Minuten.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Der Zug fährt um vierzehn Uhr dreißig.","القطر بيقوم ١٤:٣٠."],
   ["Abfahrt in fünf Minuten.","القيام بعد ٥ دقايق."],
   ["Notieren Sie die Uhrzeit.","سجل الوقت."]
  ]}
 },
 "dialog":{"t":"في حصة الاستماع","lines":[
  ["Lehrerin","Sie hören die Ansage zweimal. Was notieren Sie?","هتسمعوا الإعلان مرتين. هتسجلوا إيه؟"],
  ["Ahmed","Gleis, Uhrzeit und Ziel.","الرصيف والوقت والوجهة."],
  ["Lehrerin","Sehr gut. Und was ist die Falle?","ممتاز. والفخ إيه؟"],
  ["Ahmed","Die erste Zahl ist nicht immer die richtige.","أول رقم مش دايمًا الصح."],
  ["Lehrerin","Genau. Hören Sie bis zum Ende.","بالظبط. اسمعوا لآخر الجملة."],
  ["Ahmed","Und wenn ich ein Wort verpasse?","ولو فاتتني كلمة؟"],
  ["Lehrerin","Nicht stehen bleiben. Weiter hören.","متقفش. كمل سمع."]
 ]},
 "ex":[
  {"k":"mcq","q":"الفخ في الاستماع إيه؟","o":["die erste Zahl ist nicht immer richtig","die Stimme ist leise","der Text ist zu lang","es gibt keine Zahlen"],"a":0},
  {"k":"fill","q":"Notieren Sie Gleis und ___.","a":"Uhrzeit","hint":"الوقت"},
  {"k":"fill","q":"Abfahrt in fünf ___.","a":"Minuten","hint":"دقايق"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","die","Notieren","Uhrzeit"],"a":"Notieren Sie die Uhrzeit"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Hören Sie bis zum Ende."}
 ],
 "speak":"Beim Hören notiere ich Gleis, Uhrzeit und Ziel und höre bis zum Ende."
},
{
 "id":"exam-3","level":"EXAM","n":3,
 "de":"Schreiben: formeller Brief","ar":"كتابة إيميل رسمي",
 "goal":"تكتب إيميل رسمي للدائرة أو الشركة بالشكل الصح.",
 "vocab":[
  ["der Brief","الخطاب","مذكر"],
  ["die Anrede","التحية","مؤنث"],
  ["der Betreff","الموضوع","مذكر"],
  ["der Grund","السبب","مذكر"],
  ["die Bitte","الطلب","مؤنث"],
  ["die Unterschrift","التوقيع","مؤنث"],
  ["formell","رسمي","صفة"],
  ["höflich","مؤدب","صفة"],
  ["der Absatz","الفقرة","مذكر"],
  ["die Grußformel","صيغة الختام","مؤنث"]
 ],
 "grammar":{
  "t":"هيكل الخطاب الرسمي",
  "b":"Sehr geehrte Damen und Herren, ... Mit freundlichen Grüßen, Ahmed Maged",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Sehr geehrte Damen und Herren,","تحية طيبة للسادة المحترمين،"],
   ["Ich schreibe Ihnen wegen ...","بكتب لكم بخصوص ..."],
   ["Mit freundlichen Grüßen","مع أطيب التحيات"]
  ]}
 },
 "dialog":{"t":"في حصة الكتابة","lines":[
  ["Lehrerin","Sie müssen einen Brief an die Stadt schreiben. Womit fangen Sie an?","لازم تكتب خطاب للمدينة. بتبدأ بإيه؟"],
  ["Ahmed","Mit dem Betreff und der Anrede.","بالموضوع والتحية."],
  ["Lehrerin","Wie lautet die Anrede?","التحية إزاي؟"],
  ["Ahmed","Sehr geehrte Damen und Herren,","تحية طيبة للسادة المحترمين،"],
  ["Lehrerin","Und der Schluss?","والختام؟"],
  ["Ahmed","Mit freundlichen Grüßen und mein Name.","مع أطيب التحيات واسمي."],
  ["Lehrerin","Achten Sie auf drei Absätze: Grund, Bitte, Schluss.","خلي بالك من ٣ فقرات: السبب، الطلب، الختام."]
 ]},
 "ex":[
  {"k":"mcq","q":"الخطاب الرسمي فيه كام فقرة؟","o":["drei","eine","zehn","keine"],"a":0},
  {"k":"fill","q":"Sehr ___ Damen und Herren,","a":"geehrte","hint":"المحترمين"},
  {"k":"fill","q":"Mit freundlichen ___","a":"Grüßen","hint":"التحيات"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Ihnen","schreibe","Ich","wegen","dem","Termin"],"a":"Ich schreibe Ihnen wegen dem Termin"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Mit freundlichen Grüßen."}
 ],
 "speak":"Ich schreibe Ihnen wegen dem Termin und bitte um eine Antwort."
},
{
 "id":"exam-4","level":"EXAM","n":4,
 "de":"Schreiben: persönliche E-Mail","ar":"كتابة إيميل شخصي",
 "goal":"تكتب إيميل لصاحبك: تحية، سبب، سؤال، ختام.",
 "vocab":[
  ["die E-Mail","الإيميل","مؤنث"],
  ["die Anrede","التحية","مؤنث"],
  ["persönlich","شخصي","صفة"],
  ["die Einladung","الدعوة","مؤنث"],
  ["sich bedanken","يشكر","فعل انعكاسي"],
  ["die Frage","السؤال","مؤنث"],
  ["der Vorschlag","الاقتراح","مذكر"],
  ["antworten","يرد","فعل منتظم"],
  ["der Schluss","الختام","مذكر"],
  ["locker","بسيط / غير رسمي","صفة"]
 ],
 "grammar":{
  "t":"التحية غير الرسمية: Liebe/r ... / Hallo ...",
  "b":"Liebe Sara, hallo Ahmed, ... Bis bald! · Viele Grüße",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Liebe Sara,","عزيزتي سارة،"],
   ["Vielen Dank für deine Einladung.","شكرًا على دعوتك."],
   ["Bis bald!","أشوفك قريب!"]
  ]}
 },
 "dialog":{"t":"في حصة الكتابة","lines":[
  ["Lehrerin","Schreiben Sie eine E-Mail an einen Freund. Wie beginnen Sie?","اكتب إيميل لصاحبك. بتبدأ إزاي؟"],
  ["Ahmed","Mit Lieber Omar, und dann der Grund.","بـ عزيزي عمر، وبعدها السبب."],
  ["Lehrerin","Welcher Gruß am Ende?","أي تحية في الآخر؟"],
  ["Ahmed","Viele Grüße oder bis bald.","تحياتي أو أشوفك قريب."],
  ["Lehrerin","Und wie viele Punkte müssen rein?","وكام نقطة لازم تكون موجودة؟"],
  ["Ahmed","Alle drei: Grund, Frage und Vorschlag.","التلاتة: السبب والسؤال والاقتراح."],
  ["Lehrerin","Sehr gut. Achten Sie auf die Zeitform.","ممتاز. خلي بالك من الزمن."]
 ]},
 "ex":[
  {"k":"mcq","q":"كام نقطة لازم تكون في الإيميل؟","o":["drei","eine","fünf","keine"],"a":0},
  {"k":"fill","q":"___ Sara, wie geht es dir?","a":"Liebe","hint":"عزيزتي"},
  {"k":"fill","q":"Vielen Dank für deine ___.","a":"Einladung","hint":"الدعوة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["für","Dank","Vielen","deine","Einladung"],"a":"Vielen Dank für deine Einladung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Viele Grüße und bis bald!"}
 ],
 "speak":"Liebe Sara, vielen Dank für deine Einladung. Ich komme gern. Bis bald!"
},
{
 "id":"exam-5","level":"EXAM","n":5,
 "de":"Sprechen Teil 1: sich vorstellen","ar":"الكلام جزء ١: التعريف بنفسك",
 "goal":"تعرف بنفسك في الامتحان: اسمك، سكنك، شغلك، هواياتك.",
 "vocab":[
  ["der Name","الاسم","مذكر"],
  ["der Wohnort","مكان السكن","مذكر"],
  ["der Beruf","المهنة","مذكر"],
  ["die Familie","العيلة","مؤنث"],
  ["das Hobby","الهواية","محايد"],
  ["die Sprache","اللغة","مؤنث"],
  ["buchstabieren","يتهجى","فعل منتظم"],
  ["die Frage","السؤال","مؤنث"],
  ["die Antwort","الإجابة","مؤنث"],
  ["kurz","مختصر","صفة"]
 ],
 "grammar":{
  "t":"المضارع البسيط للتعريف: Ich heiße ... Ich wohne in ...",
  "b":"Ich heiße Ahmed Maged. · Ich wohne seit zwei Jahren in Berlin. · Ich arbeite als Ingenieur.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich heiße Ahmed Maged.","اسمي أحمد ماجد."],
   ["Ich wohne in Berlin.","ساكن في برلين."],
   ["Ich arbeite als Ingenieur.","بشتغل مهندس."]
  ]}
 },
 "dialog":{"t":"في الامتحان الشفهي","lines":[
  ["Prüferin","Bitte stellen Sie sich vor.","عرّف بنفسك لو سمحت."],
  ["Ahmed","Ich heiße Ahmed Maged und komme aus Ägypten.","اسمي أحمد ماجد ومن مصر."],
  ["Prüferin","Wo wohnen Sie jetzt?","ساكن فين دلوقتي؟"],
  ["Ahmed","Seit zwei Jahren in Berlin, im Bezirk Neukölln.","من سنتين في برلين، في حي نويكولن."],
  ["Prüferin","Was machen Sie beruflich?","بتشتغل إيه؟"],
  ["Ahmed","Ich arbeite als Ingenieur und lerne abends Deutsch.","بشتغل مهندس وبتعلم ألماني بالليل."],
  ["Prüferin","Buchstabieren Sie bitte Ihren Nachnamen.","تهجى اسم عيلتك لو سمحت."]
 ]},
 "ex":[
  {"k":"mcq","q":"أحمد بيتعلم ألماني إمتى؟","o":["abends","morgens","nie","am Wochenende"],"a":0},
  {"k":"fill","q":"Ich ___ Ahmed Maged.","a":"heiße","hint":"اسمي"},
  {"k":"fill","q":"Ich wohne ___ zwei Jahren in Berlin.","a":"seit","hint":"من (مدة)"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["mich","bitte","Stellen","Sie","vor"],"a":"Stellen Sie mich bitte vor"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich komme aus Ägypten."}
 ],
 "speak":"Ich heiße Ahmed Maged, komme aus Ägypten und wohne seit zwei Jahren in Berlin."
},
{
 "id":"exam-6","level":"EXAM","n":6,
 "de":"Sprechen Teil 2: ein Thema präsentieren","ar":"الكلام جزء ٢: عرض موضوع",
 "goal":"تعرض موضوع في دقيقة ونص: مقدمة، تجربتك، بلدك، رأيك.",
 "vocab":[
  ["das Thema","الموضوع","محايد"],
  ["die Folie","الشريحة","مؤنث"],
  ["die Erfahrung","الخبرة","مؤنث"],
  ["die Meinung","الرأي","مؤنث"],
  ["der Vergleich","المقارنة","مذكر"],
  ["zuerst","أولًا","ظرف"],
  ["danach","بعدها","ظرف"],
  ["schließlich","في النهاية","ظرف"],
  ["der Punkt","النقطة","مذكر"],
  ["die Struktur","الترتيب","مؤنث"]
 ],
 "grammar":{
  "t":"ترتيب العرض: zuerst / danach / schließlich",
  "b":"Zuerst erzähle ich von meiner Erfahrung. · Danach vergleiche ich mit meinem Land. · Schließlich sage ich meine Meinung.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Zuerst erzähle ich von meiner Erfahrung.","أولًا بحكي عن تجربتي."],
   ["Danach vergleiche ich.","بعدها بقارن."],
   ["Schließlich sage ich meine Meinung.","في النهاية بقول رأيي."]
  ]}
 },
 "dialog":{"t":"في الامتحان الشفهي","lines":[
  ["Prüferin","Ihr Thema ist: Sport im Alltag. Wie beginnen Sie?","موضوعك: الرياضة في الحياة اليومية. بتبدأ إزاي؟"],
  ["Ahmed","Ich beginne mit einem Satz zum Thema und meiner Erfahrung.","ببدأ بجملة عن الموضوع وتجربتي."],
  ["Prüferin","Und dann?","وبعدها؟"],
  ["Ahmed","Danach vergleiche ich mit meinem Land.","بعدها بقارن ببلدي."],
  ["Prüferin","Was fehlt noch?","ناقص إيه؟"],
  ["Ahmed","Die Meinung und ein Schlusssatz.","الرأي وجملة ختام."],
  ["Prüferin","Achten Sie auf die Zeit: etwa eineinhalb Minuten.","خلي بالك من الوقت: حوالي دقيقة ونص."]
 ]},
 "ex":[
  {"k":"mcq","q":"العرض بياخد وقت قد إيه؟","o":["etwa eineinhalb Minuten","zehn Minuten","zehn Sekunden","fünf Minuten"],"a":0},
  {"k":"fill","q":"___ erzähle ich von meiner Erfahrung.","a":"Zuerst","hint":"أولًا"},
  {"k":"fill","q":"___ sage ich meine Meinung.","a":"Schließlich","hint":"في النهاية"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ich","Danach","mit","meinem","vergleiche","Land"],"a":"Danach vergleiche ich mit meinem Land"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Zuerst erzähle ich von meiner Erfahrung."}
 ],
 "speak":"Zuerst erzähle ich von meiner Erfahrung, danach vergleiche ich mit meinem Land."
},
{
 "id":"exam-7","level":"EXAM","n":7,
 "de":"Sprechen Teil 3: zusammen planen","ar":"الكلام جزء ٣: التخطيط المشترك",
 "goal":"تتفق مع زميل على خطة: تقترح، توافق، تعترض بأدب.",
 "vocab":[
  ["der Vorschlag","الاقتراح","مذكر"],
  ["vorschlagen","يقترح","فعل منفصل"],
  ["zustimmen","يوافق","فعل منفصل"],
  ["ablehnen","يرفض","فعل منفصل"],
  ["die Alternative","البديل","مؤنث"],
  ["der Termin","الميعاد","مذكر"],
  ["die Aufgabe","المهمة","مؤنث"],
  ["sich einigen","يتفقوا","فعل انعكاسي"],
  ["der Vorteil","الميزة","مذكر"],
  ["der Nachteil","العيب","مذكر"]
 ],
 "grammar":{
  "t":"الاقتراح والموافقة: Wie wäre es mit ...? / Das ist eine gute Idee",
  "b":"Wie wäre es mit Samstag? · Das ist eine gute Idee. · Das passt mir nicht, lieber Sonntag.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Wie wäre es mit Samstag?","إيه رأيك السبت؟"],
   ["Das ist eine gute Idee.","دي فكرة حلوة."],
   ["Das passt mir nicht.","ده مش مناسب ليّا."]
  ]}
 },
 "dialog":{"t":"في الامتحان الشفهي","lines":[
  ["Prüfer","Sie planen mit Ihrem Partner ein Fest. Machen Sie einen Vorschlag.","هتخططوا مع زميلكم حفلة. اعملوا اقتراح."],
  ["Ahmed","Wie wäre es mit Samstag im Park?","إيه رأيك السبت في الحديقة؟"],
  ["Partner","Samstag ist es vielleicht kalt. Lieber drinnen.","السبت يمكن برد. الأفضل جوه."],
  ["Ahmed","Das stimmt. Was hältst du von einem Raum in der Volkshochschule?","صح. رأيك في قاعة في مركز التعليم الشعبي؟"],
  ["Partner","Gute Idee. Und wer bringt das Essen?","فكرة حلوة. ومين هيجيب الأكل؟"],
  ["Ahmed","Jeder bringt etwas mit. Dann einigen wir uns auf Samstag um sechs.","كل واحد يجيب حاجة. يبقى نتفق على السبت الساعة ٦."],
  ["Partner","Einverstanden.","موافق."]
 ]},
 "ex":[
  {"k":"mcq","q":"اتفقوا على إيه في الآخر؟","o":["Samstag um sechs","Sonntag um acht","Freitag um fünf","kein Termin"],"a":0},
  {"k":"fill","q":"Wie ___ es mit Samstag?","a":"wäre","hint":"يكون"},
  {"k":"fill","q":"Das passt mir ___.","a":"nicht","hint":"مش مناسب"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["eine","Das","gute","ist","Idee"],"a":"Das ist eine gute Idee"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie wäre es mit Samstag?"}
 ],
 "speak":"Wie wäre es mit Samstag? Jeder bringt etwas mit, dann einigen wir uns."
},
{
 "id":"exam-8","level":"EXAM","n":8,
 "de":"Redemittel und Konnektoren","ar":"عبارات الربط",
 "goal":"تستخدم أدوات الربط الصح: weil، deshalb، obwohl، trotzdem.",
 "vocab":[
  ["der Konnektor","أداة الربط","مذكر"],
  ["weil","لأن","حرف ربط"],
  ["deshalb","لذلك","ظرف"],
  ["obwohl","رغم إن","حرف ربط"],
  ["trotzdem","برغم كده","ظرف"],
  ["außerdem","كمان","ظرف"],
  ["zum Beispiel","مثلًا","تعبير"],
  ["einerseits","من ناحية","ظرف"],
  ["andererseits","من ناحية تانية","ظرف"],
  ["die Begründung","التعليل","مؤنث"]
 ],
 "grammar":{
  "t":"weil + الفعل في الآخر / deshalb + الفعل في الأول",
  "b":"Ich komme später, weil ich arbeite. · Ich arbeite, deshalb komme ich später.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich komme später, weil ich arbeite.","هتأخر لأني بشتغل."],
   ["Ich arbeite, deshalb komme ich später.","بشتغل، لذلك هتأخر."],
   ["Obwohl es regnet, gehe ich.","رغم إنها بتمطر، بروح."]
  ]}
 },
 "dialog":{"t":"في حصة القواعد","lines":[
  ["Lehrerin","Warum ist „weil“ wichtig?","ليه أداة السبب مهمة؟"],
  ["Ahmed","Weil man damit einen Grund erklärt.","لأنها بتشرح السبب."],
  ["Lehrerin","Und wo steht das Verb?","والفعل بيقف فين؟"],
  ["Ahmed","Am Ende: Ich komme später, weil ich arbeite.","في الآخر: هتأخر لأني بشتغل."],
  ["Lehrerin","Und „deshalb“?","وأداة النتيجة؟"],
  ["Ahmed","Danach kommt das Verb sofort: Ich arbeite, deshalb komme ich später.","بعدها الفعل على طول: بشتغل، لذلك هتأخر."],
  ["Lehrerin","Sehr gut. Nutzen Sie beide im Brief.","ممتاز. استخدمهم في الخطاب."]
 ]},
 "ex":[
  {"k":"mcq","q":"بعد «deshalb» الفعل بيقف فين؟","o":["sofort nach deshalb","am Ende","gar nicht","vor dem Subjekt immer"],"a":0},
  {"k":"fill","q":"Ich komme später, ___ ich arbeite.","a":"weil","hint":"لأن"},
  {"k":"fill","q":"Ich arbeite, ___ komme ich später.","a":"deshalb","hint":"لذلك"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["weil","später,","Ich","komme","ich","arbeite"],"a":"Ich komme später, weil ich arbeite"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Obwohl es regnet, gehe ich."}
 ],
 "speak":"Ich komme später, weil ich arbeite, deshalb brauche ich einen neuen Termin."
},
{
 "id":"exam-9","level":"EXAM","n":9,
 "de":"Zeitmanagement in der Prüfung","ar":"إدارة الوقت في الامتحان",
 "goal":"تقسم وقت الامتحان على الأجزاء، وتاخد وقتك صح.",
 "vocab":[
  ["die Zeit","الوقت","مؤنث"],
  ["der Teil","الجزء","مذكر"],
  ["die Minute","الدقيقة","مؤنث"],
  ["planen","يخطط","فعل منتظم"],
  ["aufpassen","يخلي باله","فعل منفصل"],
  ["die Uhr","الساعة","مؤنث"],
  ["kontrollieren","يراجع","فعل منتظم"],
  ["die Reihenfolge","الترتيب","مؤنث"],
  ["übrig","فاضل","صفة"],
  ["die Panik","الخوف / الذعر","مؤنث"]
 ],
 "grammar":{
  "t":"المتبقي من الوقت: Ich habe noch zehn Minuten übrig",
  "b":"Für den Leseteil habe ich sechzig Minuten. · Ich habe noch zehn Minuten übrig.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich habe noch zehn Minuten.","عندي ١٠ دقايق لسه."],
   ["Ich plane zuerst den Leseteil.","بخطط جزء القراءة الأول."],
   ["Nicht in Panik geraten.","متخافش."]
  ]}
 },
 "dialog":{"t":"في حصة التحضير","lines":[
  ["Lehrerin","Wie teilen Sie die neunzig Minuten auf?","هتقسم الـ٩٠ دقيقة إزاي؟"],
  ["Ahmed","Sechzig für Lesen und Hören, dreißig für Schreiben.","٦٠ للقراءة والاستماع، و٣٠ للكتابة."],
  ["Lehrerin","Und wenn eine Aufgabe zu lange dauert?","ولو مهمة خدت وقت زيادة؟"],
  ["Ahmed","Dann mache ich weiter und komme später zurück.","يبقى أكمل وأرجع لها بعدين."],
  ["Lehrerin","Wichtig ist der Übertragungsbogen.","المهم ورقة نقل الإجابات."],
  ["Ahmed","Ich kontrolliere ihn in den letzten fünf Minuten.","براجعها في آخر ٥ دقايق."],
  ["Lehrerin","Genau so.","بالظبط كده."]
 ]},
 "ex":[
  {"k":"mcq","q":"كام دقيقة للكتابة؟","o":["dreißig","sechzig","zehn","neunzig"],"a":0},
  {"k":"fill","q":"Ich habe noch zehn Minuten ___.","a":"übrig","hint":"فاضل"},
  {"k":"fill","q":"Ich ___ den Bogen am Ende.","a":"kontrolliere","hint":"أراجع"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Minuten","habe","Ich","noch","zehn","übrig"],"a":"Ich habe noch zehn Minuten übrig"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Nicht in Panik geraten."}
 ],
 "speak":"Ich plane sechzig Minuten für Lesen und Hören und dreißig für Schreiben."
},
{
 "id":"exam-10","level":"EXAM","n":10,
 "de":"Die Prüfungssimulation","ar":"محاكاة الامتحان",
 "goal":"تعمل امتحان كامل بالوقت، تراجع غلطك، وتشوف نتيجتك.",
 "vocab":[
  ["die Simulation","المحاكاة","مؤنث"],
  ["die Prüfung","الامتحان","مؤنث"],
  ["der Teil","الجزء","مذكر"],
  ["bestehen","ينجح","فعل شاذ"],
  ["die Punktzahl","مجموع الدرجات","مؤنث"],
  ["das Ergebnis","النتيجة","محايد"],
  ["der Fehler","الغلط","مذكر"],
  ["wiederholen","يعيد","فعل منتظم"],
  ["die Nervosität","التوتر","مؤنث"],
  ["die Vorbereitung","التحضير","مؤنث"]
 ],
 "grammar":{
  "t":"الشرط للنجاح: Wenn ich ... übe, bestehe ich",
  "b":"Wenn ich jeden Tag übe, bestehe ich die Prüfung. · Wenn ich nervös bin, atme ich tief.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Wenn ich jeden Tag übe, bestehe ich.","لو تمرنت كل يوم، هنجح."],
   ["Ich habe sechzig Punkte.","عندي ٦٠ درجة."],
   ["Ich wiederhole die Fehler.","براجع الأخطاء."]
  ]}
 },
 "dialog":{"t":"بعد المحاكاة","lines":[
  ["Lehrerin","Sie haben die Simulation mit siebzig Punkten bestanden.","نجحت في المحاكاة بـ٧٠ درجة."],
  ["Ahmed","Wo habe ich die meisten Fehler?","أكتر أخطاء عندي فين؟"],
  ["Lehrerin","Im Hören, besonders bei den Zahlen.","في الاستماع، خصوصًا الأرقام."],
  ["Ahmed","Dann übe ich Zahlen jeden Tag zehn Minuten.","يبقى هتمرن على الأرقام ١٠ دقايق كل يوم."],
  ["Lehrerin","Und gegen die Nervosität?","وللتوتر؟"],
  ["Ahmed","Ich atme tief und lese die Aufgabe zweimal.","بتنفس بعمق وبقرا المهمة مرتين."],
  ["Lehrerin","Guter Plan. Viel Erfolg!","خطة كويسة. بالتوفيق!"]
 ]},
 "ex":[
  {"k":"mcq","q":"أكتر أخطاء أحمد فين؟","o":["im Hören","im Lesen","im Schreiben","im Sprechen"],"a":0},
  {"k":"fill","q":"Sie haben die Prüfung ___.","a":"bestanden","hint":"نجحت"},
  {"k":"fill","q":"Ich wiederhole die ___.","a":"Fehler","hint":"الأخطاء"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["jeden","übe","Ich","Tag","zehn","Minuten"],"a":"Ich übe jeden Tag zehn Minuten"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Viel Erfolg bei der Prüfung!"}
 ],
 "speak":"Ich habe die Simulation bestanden und übe jetzt jeden Tag zehn Minuten Zahlen."
}
]

TRACKS.append({"id":"exam","name":"ألماني امتحان B1-B2","desc":"قراءة، استماع، كتابة، كلام ومحاكاة امتحان","lessons":EXAM_LESSONS})

FIT_LESSONS = [
{
 "id":"fit-1","level":"FIT","n":1,
 "de":"Im Fitnessstudio anmelden","ar":"الاشتراك في الجيم",
 "goal":"تسجل في جيم، تفهم الاشتراك والمدة وإلغاء العقد.",
 "vocab":[
  ["das Fitnessstudio","الجيم","محايد"],
  ["der Vertrag","العقد","مذكر"],
  ["der Beitrag","الاشتراك","مذكر"],
  ["die Laufzeit","المدة","مؤنث"],
  ["der Trainer","المدرب","مذكر"],
  ["das Gerät","الجهاز","محايد"],
  ["die Umkleide","غرفة تغيير الملابس","مؤنث"],
  ["die Kurs","الكورس","مذكر"],
  ["probetrainieren","يتمرن تجريبي","فعل منفصل"],
  ["kündigen","يلغي","فعل منتظم"]
 ],
 "grammar":{
  "t":"für + المدة: für ein Jahr",
  "b":"Ich möchte für ein Jahr Mitglied werden. · Der Vertrag läuft für zwölf Monate.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich möchte Mitglied werden.","عايز أبقى عضو."],
   ["Der Vertrag läuft zwölf Monate.","العقد ١٢ شهر."],
   ["Kann ich zuerst probetrainieren?","أقدر أتمرن تجريبي الأول؟"]
  ]}
 },
 "dialog":{"t":"في الجيم","lines":[
  ["Ahmed","Guten Tag, ich möchte mich anmelden.","نهارك سعيد، عايز أسجل."],
  ["Trainerin","Gern. Möchten Sie zuerst probetrainieren?","بكل سرور. تحب تتمرن تجريبي الأول؟"],
  ["Ahmed","Ja, gern. Wie hoch ist der Beitrag?","أيوه لو سمحت. الاشتراك كام؟"],
  ["Trainerin","Neunzehn Euro im Monat, für zwölf Monate.","١٩ يورو في الشهر، لمدة ١٢ شهر."],
  ["Ahmed","Und wenn ich umziehe?","ولو انتقلت سكني؟"],
  ["Trainerin","Dann können Sie mit Attest früher kündigen.","يبقى تقدر تلغي بدري بشهادة."]
 ]},
 "ex":[
  {"k":"mcq","q":"الاشتراك كام في الشهر؟","o":["neunzehn Euro","neun Euro","zwanzig Euro","fünfzig Euro"],"a":0},
  {"k":"fill","q":"Ich möchte Mitglied ___.","a":"werden","hint":"أبقى"},
  {"k":"fill","q":"Der Vertrag läuft zwölf ___.","a":"Monate","hint":"شهور"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["mich","möchte","Ich","anmelden"],"a":"Ich möchte mich anmelden"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie hoch ist der Beitrag?"}
 ],
 "speak":"Ich möchte mich im Fitnessstudio anmelden und zuerst probetrainieren."
},
{
 "id":"fit-2","level":"FIT","n":2,
 "de":"Sport im Kurs","ar":"حصة رياضة جماعية",
 "goal":"تلتحق بكورس، تعرف المواعيد، وتفهم مستوى الحصة.",
 "vocab":[
  ["der Kurs","الكورس","مذكر"],
  ["der Anfänger","المبتدئ","مذكر"],
  ["die Stunde","الساعة / الحصة","مؤنث"],
  ["das Training","التمرين","محايد"],
  ["die Matte","السجادة","مؤنث"],
  ["mitmachen","يشارك","فعل منفصل"],
  ["die Pause","الاستراحة","مؤنث"],
  ["die Gruppe","المجموعة","مؤنث"],
  ["anstrengend","مجهد","صفة"],
  ["die Übung","التمرين","مؤنث"]
 ],
 "grammar":{
  "t":"مقارنة الشدة: zu anstrengend / nicht so anstrengend",
  "b":"Der Kurs ist zu anstrengend für mich. · Yoga ist nicht so anstrengend wie Boxen.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Der Kurs ist zu anstrengend.","الكورس مجهد أوي."],
   ["Ich bin Anfänger.","أنا مبتدئ."],
   ["Wann ist die nächste Stunde?","الحصة الجاية إمتى؟"]
  ]}
 },
 "dialog":{"t":"على استقبال الجيم","lines":[
  ["Ahmed","Welche Kurse gibt es am Abend?","فيه كورسات إيه بالليل؟"],
  ["Trainer","Yoga, Boxen und Rückenfit.","يوجا، بوكس، وتقوية الظهر."],
  ["Ahmed","Ich bin Anfänger. Welcher Kurs passt?","أنا مبتدئ. أنهي كورس مناسب؟"],
  ["Trainer","Rückenfit ist gut für Anfänger. Dienstag um sieben.","تقوية الظهر حلو للمبتدئين. الثلاثاء الساعة ٧."],
  ["Ahmed","Was brauche ich mit?","أجيب إيه معايا؟"],
  ["Trainer","Sportkleidung, Handtuch und eine Matte. Wir haben auch Matten.","لبس رياضة وفوطة وسجادة. عندنا سجادات كمان."]
 ]},
 "ex":[
  {"k":"mcq","q":"أنهي كورس مناسب للمبتدئ؟","o":["Rückenfit","Boxen","Marathon","Yoga für Profis"],"a":0},
  {"k":"fill","q":"Ich bin ___.","a":"Anfänger","hint":"مبتدئ"},
  {"k":"fill","q":"Der Kurs ist am Dienstag um ___.","a":"sieben","hint":"٧"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["gibt","Welche","es","Kurse","am","Abend"],"a":"Welche Kurse gibt es am Abend"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Kurs ist zu anstrengend für mich."}
 ],
 "speak":"Ich bin Anfänger und suche einen Kurs, der nicht zu anstrengend ist."
},
{
 "id":"fit-3","level":"FIT","n":3,
 "de":"Eine kleine Verletzung","ar":"إصابة بسيطة",
 "goal":"تتعامل مع إصابة بسيطة، تطلب إسعافات، وتقرر لو محتاج دكتور.",
 "vocab":[
  ["die Verletzung","الإصابة","مؤنث"],
  ["der Knöchel","الكاحل","مذكر"],
  ["das Knie","الركبة","محايد"],
  ["verstauchen","يلوي","فعل منتظم"],
  ["kühlen","يبرّد","فعل منتظم"],
  ["die Schwellung","التورم","مؤنث"],
  ["der Verband","الرباط","مذكر"],
  ["wehtun","يوجع","فعل منفصل"],
  ["die Notaufnahme","الطوارئ","مؤنث"],
  ["der Arzt","الدكتور","مذكر"]
 ],
 "grammar":{
  "t":"الألم: Mir tut ... weh",
  "b":"Mir tut der Knöchel weh. · Mein Knie tut weh. · Es tut sehr weh.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Mir tut der Knöchel weh.","كاحلي بيوجعني."],
   ["Es ist geschwollen.","حصل تورم."],
   ["Kühlen Sie die Stelle.","برّد المكان."]
  ]}
 },
 "dialog":{"t":"في الجيم بعد الإصابة","lines":[
  ["Trainerin","Was ist passiert?","حصل إيه؟"],
  ["Ahmed","Ich bin umgeknickt. Mir tut der Knöchel weh.","لويته. كاحلي بيوجعني."],
  ["Trainerin","Setzen Sie sich. Ich hole Eis.","اقعد. هجيب تلج."],
  ["Trainerin","Es ist schon geschwollen. Kühlen Sie es zwanzig Minuten und legen Sie es hoch.","بقى فيه تورم. برّده ٢٠ دقيقة وارفع رجلك."],
  ["Ahmed","Muss ich zum Arzt?","لازم أروح لدكتور؟"],
  ["Trainerin","Wenn es morgen nicht besser ist, ja.","لو مش أحسن بكرة، أيوه."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه أول حاجة اتعملت؟","o":["kühlen","massieren","rennen","röntgen"],"a":0},
  {"k":"fill","q":"Mir tut der ___ weh.","a":"Knöchel","hint":"الكاحل"},
  {"k":"fill","q":"Es ist schon ___.","a":"geschwollen","hint":"متورم"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["zum","Muss","Arzt","ich"],"a":"Muss ich zum Arzt"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Mir tut der Knöchel weh."}
 ],
 "speak":"Ich bin umgeknickt und mein Knöchel ist geschwollen. Muss ich zum Arzt?"
},
{
 "id":"fit-4","level":"FIT","n":4,
 "de":"Beim Orthopäden","ar":"عند دكتور العظام",
 "goal":"تحجز عند دكتور عظام، تصف الألم، وتفهم العلاج والعلاج الطبيعي.",
 "vocab":[
  ["der Orthopäde","دكتور العظام","مذكر"],
  ["der Rücken","الظهر","مذكر"],
  ["die Wirbelsäule","العمود الفقري","مؤنث"],
  ["das Röntgenbild","الأشعة","محايد"],
  ["die Physiotherapie","العلاج الطبيعي","مؤنث"],
  ["verschreiben","يكتب (دوا/علاج)","فعل منتظم"],
  ["die Schmerzen","الألم","جمع"],
  ["die Bewegung","الحركة","مؤنث"],
  ["die Spritze","الحقنة","مؤنث"],
  ["schonen","يريح","فعل منتظم"]
 ],
 "grammar":{
  "t":"من إمتى وكام مرة: seit drei Wochen / zweimal pro Woche",
  "b":"Ich habe seit drei Wochen Schmerzen im Rücken. · Ich sitze acht Stunden am Tag.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich habe Schmerzen im Rücken.","عندي ألم في الضهر."],
   ["Seit drei Wochen.","من ٣ أسابيع."],
   ["Ich verschreibe Ihnen Physiotherapie.","هكتبلك علاج طبيعي."]
  ]}
 },
 "dialog":{"t":"في عيادة العظام","lines":[
  ["Arzt","Wo haben Sie Schmerzen?","الألم فين؟"],
  ["Ahmed","Im unteren Rücken, seit drei Wochen.","في أسفل الضهر، من ٣ أسابيع."],
  ["Arzt","Sitzen Sie viel bei der Arbeit?","بتقعد كتير في الشغل؟"],
  ["Ahmed","Acht Stunden am Tag am Computer.","٨ ساعات في اليوم على الكمبيوتر."],
  ["Arzt","Das Röntgenbild ist unauffällig. Ich verschreibe Ihnen Physiotherapie.","الأشعة سليمة. هكتبلك علاج طبيعي."],
  ["Arzt","Und im Büro stehen Sie jede Stunde auf und gehen zehn Minuten.","وفي المكتب تقوم كل ساعة وتمشي ١٠ دقايق."]
 ]},
 "ex":[
  {"k":"mcq","q":"الأشعة طلعت إيه؟","o":["unauffällig","gebrochen","kaputt","fehlt"],"a":0},
  {"k":"fill","q":"Ich habe Schmerzen im ___.","a":"Rücken","hint":"الظهر"},
  {"k":"fill","q":"Ich verschreibe Ihnen ___.","a":"Physiotherapie","hint":"علاج طبيعي"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["seit","Schmerzen","Ich","habe","drei","Wochen"],"a":"Ich habe seit drei Wochen Schmerzen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wo haben Sie Schmerzen?"}
 ],
 "speak":"Ich habe seit drei Wochen Schmerzen im unteren Rücken und sitze viel am Computer."
},
{
 "id":"fit-5","level":"FIT","n":5,
 "de":"Ernährung und Diät","ar":"التغذية والدايت",
 "goal":"تتكلم عن أكلك، تفهم نصايح التغذية، وتحدد هدف.",
 "vocab":[
  ["die Ernährung","التغذية","مؤنث"],
  ["die Diät","الدايت","مؤنث"],
  ["das Gewicht","الوزن","محايد"],
  ["das Gemüse","الخضار","محايد"],
  ["das Fett","الدهون","محايد"],
  ["der Zucker","السكر","مذكر"],
  ["abnehmen","يخس","فعل منفصل"],
  ["zunehmen","يزيد وزنه","فعل منفصل"],
  ["die Mahlzeit","الوجبة","مؤنث"],
  ["das Protein","البروتين","محايد"]
 ],
 "grammar":{
  "t":"المقارنة والكمية: weniger Zucker, mehr Gemüse",
  "b":"Ich esse weniger Zucker und mehr Gemüse. · Ich möchte fünf Kilo abnehmen.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich esse weniger Zucker.","بأكل سكر أقل."],
   ["Ich möchte fünf Kilo abnehmen.","عايز أخس ٥ كيلو."],
   ["Wie viele Mahlzeiten am Tag?","كام وجبة في اليوم؟"]
  ]}
 },
 "dialog":{"t":"مع مدرب التغذية","lines":[
  ["Beraterin","Was essen Sie normalerweise am Tag?","بتأكل إيه عادة في اليوم؟"],
  ["Ahmed","Morgens nichts, mittags Brot, abends warm.","الصبح مفيش، الضهر عيش، بالليل أكل سخن."],
  ["Beraterin","Und wie viel Zucker trinken Sie?","بتشرب سكر قد إيه؟"],
  ["Beraterin","Zwei Cola am Tag ist zu viel. Trinken Sie Wasser und essen Sie mehr Gemüse.","٢ كولا في اليوم كتير. اشرب مياه وكل خضار أكتر."],
  ["Ahmed","Und wie nehme ich ab?","وأخس إزاي؟"],
  ["Beraterin","Drei Mahlzeiten, weniger Zucker und dreimal Sport pro Woche.","٣ وجبات، سكر أقل، ورياضة ٣ مرات في الأسبوع."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه نصيحة المدربة للسوائل؟","o":["Wasser statt Cola","mehr Cola","kein Wasser","nur Saft"],"a":0},
  {"k":"fill","q":"Ich möchte fünf Kilo ___.","a":"abnehmen","hint":"أخس"},
  {"k":"fill","q":"Essen Sie mehr ___.","a":"Gemüse","hint":"خضار"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["weniger","Ich","esse","Zucker"],"a":"Ich esse weniger Zucker"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie viele Mahlzeiten am Tag?"}
 ],
 "speak":"Ich esse weniger Zucker, mehr Gemüse und möchte fünf Kilo abnehmen."
},
{
 "id":"fit-6","level":"FIT","n":6,
 "de":"Schlaf und Schlafprobleme","ar":"النوم ومشاكله",
 "goal":"تحكي عن مشكلة نوم، تفهم النصايح، وتغير عاداتك.",
 "vocab":[
  ["der Schlaf","النوم","مذكر"],
  ["einschlafen","ينام","فعل منفصل"],
  ["aufwachen","يصحى","فعل منفصل"],
  ["müde","تعبان","صفة"],
  ["der Bildschirm","الشاشة","مذكر"],
  ["die Routine","الروتين","مؤنث"],
  ["der Kaffee","القهوة","مذكر"],
  ["die Stunde","الساعة","مؤنث"],
  ["entspannen","يسترخي","فعل منتظم"],
  ["das Schlafzimmer","غرفة النوم","محايد"]
 ],
 "grammar":{
  "t":"قبل النوم: vor dem Schlafen",
  "b":"Vor dem Schlafen lese ich. · Ich trinke keinen Kaffee nach sechzehn Uhr.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich kann nicht einschlafen.","مش قادر أنام."],
   ["Ich wache nachts auf.","بصحى بالليل."],
   ["Kein Kaffee nach sechzehn Uhr.","مفيش قهوة بعد ٤ العصر."]
  ]}
 },
 "dialog":{"t":"مع الدكتور","lines":[
  ["Arzt","Wie viele Stunden schlafen Sie?","بتنام كام ساعة؟"],
  ["Ahmed","Etwa fünf, ich wache oft auf.","حوالي ٥، وبصحى كتير."],
  ["Arzt","Wann trinken Sie den letzten Kaffee?","بتشرب آخر قهوة إمتى؟"],
  ["Arzt","Achtzehn Uhr ist zu spät. Kein Kaffee nach sechzehn Uhr und keine Bildschirme im Bett.","٦ متأخر. مفيش قهوة بعد ٤ ومفيش شاشات في السرير."],
  ["Ahmed","Und wenn es nicht hilft?","ولو مجابش نتيجة؟"],
  ["Arzt","Dann machen wir eine Untersuchung im Schlaflabor.","يبقى نعمل فحص في معمل النوم."]
 ]},
 "ex":[
  {"k":"mcq","q":"آخر قهوة تكون إمتى؟","o":["nicht nach sechzehn Uhr","um zweiundzwanzig Uhr","im Bett","morgens"],"a":0},
  {"k":"fill","q":"Ich kann nicht ___.","a":"einschlafen","hint":"أنام"},
  {"k":"fill","q":"Ich wache nachts ___.","a":"auf","hint":"أصحى"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Stunden","Wie","schlafen","viele","Sie"],"a":"Wie viele Stunden schlafen Sie"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Kein Kaffee nach sechzehn Uhr."}
 ],
 "speak":"Ich schlafe nur fünf Stunden, wache oft auf und trinke zu spät Kaffee."
},
{
 "id":"fit-7","level":"FIT","n":7,
 "de":"Schwimmen im Hallenbad","ar":"السباحة في المسبح",
 "goal":"تشتري تذكرة مسبح، تفهم القواعد، وتعرف مواعيد السباحة.",
 "vocab":[
  ["das Hallenbad","المسبح المغطى","محايد"],
  ["das Schwimmbecken","حوض السباحة","محايد"],
  ["die Bahn","الشوط","مؤنث"],
  ["die Karte","التذكرة","مؤنث"],
  ["die Dusche","الدش","مؤنث"],
  ["die Badekappe","غطاء الرأس","مؤنث"],
  ["schwimmen","يعوم","فعل شاذ"],
  ["die Aufsicht","الإشراف","مؤنث"],
  ["die Öffnungszeiten","مواعيد العمل","جمع"],
  ["das Wasser","المياه","محايد"]
 ],
 "grammar":{
  "t":"في + المكان: im Becken, im Wasser",
  "b":"Die Kinder sind im Wasser. · Ich schwimme im Becken drei. · Die Kappe muss im Wasser getragen werden.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Eine Karte für zwei Stunden, bitte.","تذكرة ساعتين لو سمحت."],
   ["Die Kappe ist Pflicht.","غطاء الرأس إجباري."],
   ["Wie tief ist das Becken?","الحوض عمقه قد إيه؟"]
  ]}
 },
 "dialog":{"t":"في المسبح","lines":[
  ["Ahmed","Guten Tag, eine Karte für zwei Stunden, bitte.","نهارك سعيد، تذكرة ساعتين لو سمحت."],
  ["Kassierer","Erwachsener oder Kind?","كبير ولا طفل؟"],
  ["Ahmed","Ein Erwachsener und ein Kind.","كبير وطفل."],
  ["Kassierer","Sechs Euro zusammen. Die Badekappe ist Pflicht.","٦ يورو الإجمالي. غطاء الرأس إجباري."],
  ["Ahmed","Wie tief ist das Becken für Kinder?","حوض الأطفال عمقه قد إيه؟"],
  ["Kassierer","Neunzig Zentimeter, mit Aufsicht.","٩٠ سنتيمتر، وفيه إشراف."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه الإجباري في المسبح؟","o":["die Badekappe","die Schuhe","das Handtuch","die Brille"],"a":0},
  {"k":"fill","q":"Wie ___ ist das Becken?","a":"tief","hint":"عمق"},
  {"k":"fill","q":"Die Badekappe ist ___.","a":"Pflicht","hint":"إجباري"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["eine","möchte","Ich","Karte","kaufen"],"a":"Ich möchte eine Karte kaufen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Badekappe ist Pflicht."}
 ],
 "speak":"Ich möchte eine Karte für zwei Stunden und eine Badekappe für mein Kind."
},
{
 "id":"fit-8","level":"FIT","n":8,
 "de":"Joggen und Laufen","ar":"الجري",
 "goal":"تتكلم عن الجري، تشتري جزمة مناسبة، وتحدد مسافة ووقت.",
 "vocab":[
  ["das Joggen","الجري","محايد"],
  ["die Strecke","المسافة","مؤنث"],
  ["der Kilometer","الكيلومتر","مذكر"],
  ["die Schuhe","الجزمة","جمع"],
  ["der Park","الحديقة","مذكر"],
  ["langsam","بطيء","صفة"],
  ["das Tempo","السرعة","محايد"],
  ["die Ausdauer","التحمل","مؤنث"],
  ["der Muskelkater","شد عضلي بعد التمرين","مذكر"],
  ["aufwärmen","يسخّن","فعل منفصل"]
 ],
 "grammar":{
  "t":"في + المدة: in dreißig Minuten fünf Kilometer",
  "b":"Ich laufe fünf Kilometer in dreißig Minuten. · Ich laufe dreimal pro Woche.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich laufe dreimal pro Woche.","بجري ٣ مرات في الأسبوع."],
   ["Ich laufe fünf Kilometer.","بجري ٥ كيلومتر."],
   ["Wärmen Sie sich vorher auf.","سخّن قبلها."]
  ]}
 },
 "dialog":{"t":"في محل الأحذية الرياضية","lines":[
  ["Ahmed","Ich suche Laufschuhe. Ich laufe dreimal pro Woche.","بدور على جزمة جري. بجري ٣ مرات في الأسبوع."],
  ["Verkäufer","Wie viele Kilometer pro Woche?","كام كيلومتر في الأسبوع؟"],
  ["Ahmed","Etwa fünfzehn. Meistens im Park.","حوالي ١٥. أغلبها في الحديقة."],
  ["Verkäufer","Dann brauchen Sie eine gute Dämpfung. Diese hier sind leicht.","يبقى محتاج امتصاص صدمات كويس. دي خفيفة."],
  ["Ahmed","Und gegen Muskelkater?","وللشد العضلي؟"],
  ["Verkäufer","Langsam anfangen und sich immer aufwärmen.","ابدأ ببطء وسخّن دايمًا."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه نصيحة البائع للشد العضلي؟","o":["langsam anfangen und aufwärmen","schneller laufen","kein Wasser","jeden Tag laufen"],"a":0},
  {"k":"fill","q":"Ich laufe dreimal ___ Woche.","a":"pro","hint":"في (المعدل)"},
  {"k":"fill","q":"Ich laufe fünf ___.","a":"Kilometer","hint":"كيلومتر"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Laufschuhe","suche","Ich"],"a":"Ich suche Laufschuhe"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wärmen Sie sich vorher auf."}
 ],
 "speak":"Ich laufe dreimal pro Woche fünfzehn Kilometer und brauche gute Laufschuhe."
},
{
 "id":"fit-9","level":"FIT","n":9,
 "de":"Massage und Entspannung","ar":"المساج والاسترخاء",
 "goal":"تحجز مساج، تشرح مكان الألم، وتفهم الأنواع والسعر.",
 "vocab":[
  ["die Massage","المساج","مؤنث"],
  ["der Termin","الميعاد","مذكر"],
  ["die Verspannung","الشد العضلي","مؤنث"],
  ["der Nacken","الرقبة","مذكر"],
  ["der Druck","الضغط","مذكر"],
  ["entspannen","يسترخي","فعل منتظم"],
  ["das Öl","الزيت","محايد"],
  ["die Stunde","الساعة","مؤنث"],
  ["sanft","هادي / لطيف","صفة"],
  ["die Entspannung","الاسترخاء","مؤنث"]
 ],
 "grammar":{
  "t":"الطلب: Ich hätte gern eine Massage",
  "b":"Ich hätte gern eine Massage für den Nacken. · Nicht zu stark, bitte.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Ich hätte gern eine Massage.","كنت عايز مساج."],
   ["Nicht zu stark, bitte.","مش قوي أوي لو سمحت."],
   ["Wie lange dauert die Massage?","المساج بياخد قد إيه؟"]
  ]}
 },
 "dialog":{"t":"في مركز المساج","lines":[
  ["Ahmed","Guten Tag, ich hätte gern einen Termin für eine Massage.","نهارك سعيد، كنت عايز ميعاد مساج."],
  ["Masseurin","Wo ist die Verspannung?","الشد فين؟"],
  ["Ahmed","Im Nacken und in den Schultern.","في الرقبة والكتاف."],
  ["Masseurin","Dreißig oder sechzig Minuten?","٣٠ ولا ٦٠ دقيقة؟"],
  ["Ahmed","Dreißig Minuten, und nicht zu stark.","٣٠ دقيقة، ومش قوي أوي."],
  ["Masseurin","Gut. Das sind fünfunddreißig Euro.","تمام. يبقى ٣٥ يورو."]
 ]},
 "ex":[
  {"k":"mcq","q":"المساج بكام؟","o":["fünfunddreißig Euro","fünfzehn Euro","fünfzig Euro","dreißig Euro"],"a":0},
  {"k":"fill","q":"Ich hätte gern einen ___ für eine Massage.","a":"Termin","hint":"ميعاد"},
  {"k":"fill","q":"Die Verspannung ist im ___.","a":"Nacken","hint":"الرقبة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["zu","Nicht","stark"],"a":"Nicht zu stark"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wo ist die Verspannung?"}
 ],
 "speak":"Ich hätte gern eine Massage für den Nacken, dreißig Minuten und nicht zu stark."
},
{
 "id":"fit-10","level":"FIT","n":10,
 "de":"Versicherung und Sport","ar":"التأمين والرياضة",
 "goal":"تفهم تأمين النادي، وتعرف إمتى بيغطي الإصابة.",
 "vocab":[
  ["der Verein","النادي","مذكر"],
  ["die Versicherung","التأمين","مؤنث"],
  ["der Unfall","الحادث","مذكر"],
  ["die Mitgliedschaft","العضوية","مؤنث"],
  ["der Beitrag","الاشتراك","مذكر"],
  ["gedeckt","مغطى","صفة"],
  ["melden","يبلّغ","فعل منتظم"],
  ["die Behandlung","العلاج","مؤنث"],
  ["die Kosten","التكلفة","جمع"],
  ["der Nachweis","إثبات","مذكر"]
 ],
 "grammar":{
  "t":"المبني للمجهول: wird gedeckt / werden übernommen",
  "b":"Die Behandlung wird von der Versicherung gedeckt. · Die Kosten werden übernommen.",
  "table":{"h":["الجملة","معناها"],"r":[
   ["Die Behandlung ist gedeckt.","العلاج مغطى."],
   ["Die Kosten werden übernommen.","التكلفة بتتحمل."],
   ["Melden Sie den Unfall sofort.","بلّغ عن الحادث على طول."]
  ]}
 },
 "dialog":{"t":"مع إدارة النادي","lines":[
  ["Ahmed","Ist meine Verletzung über den Verein versichert?","إصابتي مغطاة بتأمين النادي؟"],
  ["Trainer","Ja, beim Training ist die Mitgliedschaft gedeckt.","أيوه، في التمرين العضوية مغطاة."],
  ["Ahmed","Und beim Wettkampf?","وفي المسابقة؟"],
  ["Trainer","Auch. Sie müssen den Unfall aber sofort melden.","كمان. بس لازم تبلغ عن الحادث على طول."],
  ["Ahmed","Welche Kosten werden übernommen?","أنهي تكاليف بتتحمل؟"],
  ["Trainer","Die Behandlung und der Transport, mit einem Nachweis vom Arzt.","العلاج والنقل، بإثبات من الدكتور."]
 ]},
 "ex":[
  {"k":"mcq","q":"إيه المطلوب مع التكلفة؟","o":["ein Nachweis vom Arzt","die Mitgliedskarte","ein Foto","der Beitrag"],"a":0},
  {"k":"fill","q":"Die Behandlung ist ___.","a":"gedeckt","hint":"مغطى"},
  {"k":"fill","q":"Melden Sie den ___ sofort.","a":"Unfall","hint":"الحادث"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","Sind","Kosten","gedeckt"],"a":"Sind die Kosten gedeckt"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Kosten werden übernommen."}
 ],
 "speak":"Beim Training ist die Mitgliedschaft gedeckt, aber ich muss den Unfall sofort melden."
}
]

TRACKS.append({"id":"fit","name":"ألماني الصحة والرياضة","desc":"جيم، تغذية، نوم، سباحة وإصابات رياضية","lessons":FIT_LESSONS})
# Weg — مسار المطاعم والطبخ (RES) — v3.7
RES_LESSONS = [
 {"id":"res-1","level":"RES","n":1,"de":"Einen Tisch reservieren","ar":"حجز طاولة",
  "goal":"تحجز ترابيزة في مطعم بالتليفون أو على الباب، وتقول الوقت وعدد الأشخاص.",
  "vocab":[["der Tisch","الترابيزة","مذكر"],["die Reservierung","الحجز","مؤنث"],["der Kellner","الجرسون","مذكر"],
   ["die Speisekarte","المنيو","مؤنث"],["das Restaurant","المطعم","محايد"],["der Platz","المكان","مذكر"],
   ["die Uhrzeit","الوقت","مؤنث"],["der Eingang","المدخل","مذكر"],["die Terrasse","التيراس","مؤنث"],["das Fenster","الشباك","محايد"]],
  "grammar":{"t":"حجز طاولة: Ich möchte ... reservieren",
   "b":"Reservieren = يحجز. الكلمة بتيجي في آخر الجملة: Ich möchte einen Tisch für zwei reservieren.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich möchte einen Tisch für zwei reservieren.","عايز أحجز ترابيزة لاتنين."],
     ["Haben Sie um acht noch frei?","فيه مكان الساعة ٨؟"],["Auf den Namen Maged, bitte.","باسم ماجد، لو سمحت."]]}},
  "dialog":{"t":"على باب المطعم","lines":[["Kellner","Guten Abend, haben Sie reserviert?","مساء الخير، حضرتك حاجز؟"],
   ["Ahmed","Ja, einen Tisch für zwei um acht.","أيوه، ترابيزة لاتنين الساعة ٨."],
   ["Kellner","Auf welchen Namen?","باسم مين؟"],
   ["Ahmed","Auf Maged. Wir sitzen gern am Fenster.","باسم ماجد. حابين نقعد جنب الشباك."],
   ["Kellner","Am Fenster ist noch frei. Kommen Sie mit.","جنب الشباك فاضي لسه. اتفضل معايا."],
   ["Ahmed","Danke, und bringen Sie uns bitte die Karte.","شكرًا، وهاتلنا المنيو لو سمحت."]]},
  "ex":[{"k":"mcq","q":"الجرسون بيسأل على إيه الأول؟","o":["على الاسم","على الحجز","على الأكل","على الحساب"],"a":1},
   {"k":"fill","q":"Ich möchte einen Tisch für zwei ___.","a":"reservieren","hint":"أحجز"},
   {"k":"fill","q":"Haben Sie um acht noch ___?","a":"frei","hint":"فاضي"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["einen","möchte","Tisch","Ich","reservieren"],"a":"Ich möchte einen Tisch reservieren"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wir sitzen gern am Fenster."}],
  "speak":"Guten Abend, ich möchte einen Tisch für zwei um acht reservieren."},

 {"id":"res-2","level":"RES","n":2,"de":"Die Speisekarte und die Bestellung","ar":"المنيو والطلب",
  "goal":"تقرا المنيو وتسأل الجرسون عن توصيته وتطلب أكلك ومشروبك.",
  "vocab":[["die Vorspeise","المقبلات","مؤنث"],["das Hauptgericht","الطبق الرئيسي","محايد"],["die Nachspeise","الحلو","مؤنث"],
   ["das Getränk","المشروب","محايد"],["die Suppe","الشوربة","مؤنث"],["der Salat","السلطة","مذكر"],
   ["das Fleisch","اللحمة","محايد"],["der Fisch","السمك","مذكر"],["die Beilage","الطبق الجانبي","مؤنث"],["die Empfehlung","التوصية","مؤنث"]],
  "grammar":{"t":"الطلب: Ich nehme ... / Ich hätte gern ...",
   "b":"Ich nehme = هاخد (حاضر). Ich hätte gern = كنت عايز (أدب أكتر). الاتنين صح في المطعم.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich nehme die Suppe als Vorspeise.","هاخد الشوربة مقبلات."],
     ["Ich hätte gern den Fisch.","كنت عايز السمك."],["Was empfehlen Sie heute?","تنصح بإيه النهاردة؟"]]}},
  "dialog":{"t":"على الترابيزة","lines":[["Kellner","Darf ich Ihnen die Karte bringen?","أجيبلكم المنيو؟"],
   ["Ahmed","Ja, gern. Was empfehlen Sie heute?","أيوه لو سمحت. تنصح بإيه النهاردة؟"],
   ["Kellner","Der Fisch ist frisch, mit Gemüse.","السمك طازة، ومعاه خضار."],
   ["Ahmed","Dann nehme ich den Fisch und einen Salat.","يبقى هاخد السمك وسلطة."],
   ["Kellner","Möchten Sie etwas trinken?","تحب تشرب حاجة؟"],
   ["Ahmed","Ein Wasser, bitte.","مياه لو سمحت."]]},
  "ex":[{"k":"mcq","q":"أحمد طلب إيه؟","o":["den Fisch","das Steak","die Suppe","das Hähnchen"],"a":0},
   {"k":"fill","q":"Ich ___ gern den Fisch.","a":"hätte","hint":"كنت عايز"},
   {"k":"fill","q":"Was ___ Sie heute?","a":"empfehlen","hint":"تنصح"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["nehme","Ich","den","Fisch"],"a":"Ich nehme den Fisch"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Fisch ist frisch, mit Gemüse."}],
  "speak":"Dann nehme ich den Fisch und einen Salat, und ein Wasser bitte."},

 {"id":"res-3","level":"RES","n":3,"de":"Kaffee und Frühstück","ar":"قهوة وفطار",
  "goal":"تطلب فطار في كافيه: قهوة، كايزر، بيض، وتقول إضافات زي من غير سكر.",
  "vocab":[["der Kaffee","القهوة","مذكر"],["das Brötchen","الكايزر","محايد"],["das Ei","البيضة","محايد"],
   ["die Butter","الزبدة","مؤنث"],["der Käse","الجبنة","مذكر"],["der Saft","العصير","مذكر"],
   ["der Tee","الشاي","مذكر"],["das Müsli","الموسلي","محايد"],["die Marmelade","المربى","مؤنث"],["die Rechnung","الحساب","مؤنث"]],
  "grammar":{"t":"الإضافات: mit / ohne / ein bisschen",
   "b":"mit = مع، ohne = من غير، ein bisschen = شوية صغيرة. بتيجي بعد الأكل اللي بتضيفه.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich möchte einen Kaffee mit Milch.","عايز قهوة باللبن."],
     ["Ein Brötchen ohne Butter, bitte.","كايزر من غير زبدة لو سمحت."],["Nur ein bisschen Zucker.","سكر شوية صغيرة بس."]]}},
  "dialog":{"t":"في الكافيه الصبح","lines":[["Kellnerin","Guten Morgen, was darf es sein?","صباح الخير، تأمر بإيه؟"],
   ["Ahmed","Einen Kaffee mit Milch und ein Brötchen mit Käse.","قهوة باللبن وكايزر بالجبنة."],
   ["Kellnerin","Möchten Sie ein Ei dazu?","تحب بيضة معاهم؟"],
   ["Ahmed","Ja, weich gekocht, bitte.","أيوه، مسلوقة سايحة لو سمحت."],
   ["Kellnerin","Sonst noch etwas?","حاجة تانية؟"],
   ["Ahmed","Nein danke, und die Rechnung gleich mit.","لأ شكرًا، والحساب معاهم على طول."]]},
  "ex":[{"k":"mcq","q":"قهوة أحمد إزاي؟","o":["mit Milch","ohne Milch","mit Zucker","schwarz"],"a":0},
   {"k":"fill","q":"Einen Kaffee ___ Milch, bitte.","a":"mit","hint":"مع"},
   {"k":"fill","q":"Die ___ bitte gleich mit.","a":"Rechnung","hint":"الحساب"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Brötchen","ein","mit","Käse"],"a":"ein Brötchen mit Käse"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Was darf es sein?"}],
  "speak":"Guten Morgen, einen Kaffee mit Milch und ein Brötchen mit Käse, bitte."},

 {"id":"res-4","level":"RES","n":4,"de":"Bezahlen und Trinkgeld","ar":"الدفع والبقشيش",
  "goal":"تطلب الحساب، تسأل هل مع بعض ولا منفصل، وتدفع وتسيب بقشيش صح.",
  "vocab":[["die Rechnung","الحساب","مؤنث"],["das Trinkgeld","البقشيش","محايد"],["die Karte","الكارت","مؤنث"],
   ["das Bargeld","الكاش","محايد"],["der Betrag","المبلغ","مذكر"],["die Bedienung","الخدمة","مؤنث"],
   ["der Kassenzettel","إيصال الكاشير","مذكر"],["das Wechselgeld","الباقي","محايد"],["die Quittung","الفاتورة","مؤنث"],["das Portemonnaie","المحفظة","محايد"]],
  "grammar":{"t":"الدفع: zusammen oder getrennt?",
   "b":"zusammen = الحساب كله مع بعض. getrennt = كل واحد يدفع حصته. Stimmt so = خلّي الباقي (بقشيش).",
   "table":{"h":["الجملة","معناها"],"r":[["Die Rechnung, bitte.","الحساب لو سمحت."],
     ["Zusammen oder getrennt?","مع بعض ولا كل واحد لوحده؟"],["Stimmt so.","خلّي الباقي."]]}},
  "dialog":{"t":"آخر الوجبة","lines":[["Ahmed","Die Rechnung, bitte.","الحساب لو سمحت."],
   ["Kellner","Zusammen oder getrennt?","مع بعض ولا منفصل؟"],
   ["Ahmed","Zusammen. Was macht das?","مع بعض. الحساب كام؟"],
   ["Kellner","Vierundzwanzig Euro fünfzig.","٢٤ يورو و٥٠ سنت."],
   ["Ahmed","Hier, fünfundzwanzig, stimmt so.","اتفضل، ٢٥، خلّي الباقي."],
   ["Kellner","Vielen Dank! Einen schönen Abend noch.","شكرًا جزيلًا! مساء سعيد."]]},
  "ex":[{"k":"mcq","q":"الحساب كان كام؟","o":["vierundzwanzig Euro fünfzig","fünfundzwanzig Euro","zwanzig Euro","vierzig Euro"],"a":0},
   {"k":"fill","q":"Zusammen oder ___?","a":"getrennt","hint":"منفصل"},
   {"k":"fill","q":"Stimmt ___.","a":"so","hint":"كده (خلّي الباقي)"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Die","bitte","Rechnung"],"a":"Die Rechnung bitte"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das macht vierundzwanzig Euro fünfzig."}],
  "speak":"Die Rechnung bitte. Zusammen, und stimmt so."},

 {"id":"res-5","level":"RES","n":5,"de":"Eine Beschwerde im Restaurant","ar":"شكوى في المطعم",
  "goal":"تشتكي من أكلة بشكل مؤدب وتطلب بديل من غير ما تعمل مشكلة.",
  "vocab":[["die Beschwerde","الشكوى","مؤنث"],["die Suppe","الشوربة","مؤنث"],["das Haar","الشعرة","محايد"],
   ["das Essen","الأكل","محايد"],["die Entschuldigung","الاعتذار","مؤنث"],["der Ersatz","البديل","مذكر"],
   ["der Koch","الطباخ","مذكر"],["die Qualität","الجودة","مؤنث"],["der Teller","الطبق","مذكر"],["die Portion","الحصة","مؤنث"]],
  "grammar":{"t":"الشكوى بأدب: Entschuldigung, aber ...",
   "b":"ابدأ بـ Entschuldigung وبعدها المشكلة على طول، وبعدها اطلب الحل بـ Könnten Sie ...?",
   "table":{"h":["الجملة","معناها"],"r":[["Entschuldigung, die Suppe ist kalt.","معلش، الشوربة باردة."],
     ["Das Essen ist leider nicht in Ordnung.","الأكل للأسف مش مظبوط."],["Könnten Sie das bitte ändern?","ممكن تغيّرها لو سمحت؟"]]}},
  "dialog":{"t":"في وسط الأكل","lines":[["Ahmed","Entschuldigung, die Suppe ist kalt.","معلش، الشوربة باردة."],
   ["Kellner","Oh, das tut mir leid. Ich bringe sofort eine neue.","آه، أنا آسف. هجيب واحدة جديدة على طول."],
   ["Ahmed","Danke. Und das Brot ist leider hart.","شكرًا. والعيش للأسف ناشف."],
   ["Kellner","Ich spreche mit der Küche. Möchten Sie etwas anderes?","هكلم المطبخ. تحب حاجة تانية؟"],
   ["Ahmed","Nein, eine neue Suppe reicht.","لأ، شوربة جديدة كفاية."],
   ["Kellner","Natürlich, und die Suppe geht aufs Haus.","طبعًا، والشوربة على حساب المطعم."]]},
  "ex":[{"k":"mcq","q":"المشكلة في الشوربة إيه؟","o":["باردة","مالحة","حارة","ناقصة"],"a":0},
   {"k":"fill","q":"Die Suppe ist ___.","a":"kalt","hint":"باردة"},
   {"k":"fill","q":"Die Suppe geht aufs ___.","a":"Haus","hint":"على حساب المطعم"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Die","kalt","Suppe"],"a":"Die Suppe ist kalt"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das tut mir leid, ich bringe eine neue."}],
  "speak":"Entschuldigung, die Suppe ist kalt. Könnten Sie das bitte ändern?"},

 {"id":"res-6","level":"RES","n":6,"de":"Ein deutsches Rezept","ar":"وصفة ألمانية",
  "goal":"تفهم وصفة ألمانية بالمقادير والخطوات وتشرحها لصاحبك.",
  "vocab":[["das Rezept","الوصفة","محايد"],["die Zutat","المكوّن","مؤنث"],["das Mehl","الدقيق","محايد"],
   ["das Ei","البيضة","محايد"],["die Milch","اللبن","مؤنث"],["der Zucker","السكر","مذكر"],
   ["der Teig","العجين","مذكر"],["der Ofen","الفرن","مذكر"],["die Pfanne","الطاسة","مؤنث"],["der Löffel","المعلقة","مذكر"]],
  "grammar":{"t":"الوصفة: صيغة الأمر + zuerst / dann / danach",
   "b":"في الوصفة بتستخدم صيغة الأمر الرسمية: Nehmen Sie ... / Mischen Sie ... / Backen Sie ...",
   "table":{"h":["الجملة","معناها"],"r":[["Nehmen Sie zwei Eier.","خد بيضتين."],
     ["Mischen Sie das Mehl mit der Milch.","اخلط الدقيق باللبن."],["Backen Sie den Kuchen zwanzig Minuten.","اخبز الكيكة ٢٠ دقيقة."]]}},
  "dialog":{"t":"في المطبخ","lines":[["Ahmed","Was backen wir heute?","هنخبز إيه النهاردة؟"],
   ["Freundin","Einen Apfelkuchen. Hast du das Rezept?","كيكة تفاح. معاك الوصفة؟"],
   ["Ahmed","Ja. Wie viel Mehl brauchen wir?","أيوه. محتاجين دقيق قد إيه؟"],
   ["Freundin","Zweihundert Gramm, drei Eier und etwas Milch.","٢٠٠ جرام، ٣ بيضات، وشوية لبن."],
   ["Ahmed","Und wie lange bleibt der Kuchen im Ofen?","والكيكة تقعد في الفرن قد إيه؟"],
   ["Freundin","Vierzig Minuten bei hundertachtzig Grad.","٤٠ دقيقة على ١٨٠ درجة."]]},
  "ex":[{"k":"mcq","q":"الكيكة تقعد في الفرن قد إيه؟","o":["vierzig Minuten","zwanzig Minuten","eine Stunde","zehn Minuten"],"a":0},
   {"k":"fill","q":"Mischen Sie das ___ mit der Milch.","a":"Mehl","hint":"الدقيق"},
   {"k":"fill","q":"Der Kuchen bleibt im ___.","a":"Ofen","hint":"الفرن"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","Nehmen","zwei","Eier"],"a":"Nehmen Sie zwei Eier"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Vierzig Minuten bei hundertachtzig Grad."}],
  "speak":"Nehmen Sie zwei Eier und mischen Sie das Mehl mit der Milch."},

 {"id":"res-7","level":"RES","n":7,"de":"Im Supermarkt","ar":"في السوبر ماركت",
  "goal":"تلاقي حاجة في السوبر ماركت وتسأل عن السعر والعروض وتشتري.",
  "vocab":[["der Supermarkt","السوبر ماركت","مذكر"],["das Regal","الرف","محايد"],["die Kasse","الكاشير","مؤنث"],
   ["die Tüte","الكيس","مؤنث"],["das Angebot","العرض","محايد"],["der Preis","السعر","مذكر"],
   ["die Waage","الميزان","مؤنث"],["das Gemüse","الخضار","محايد"],["das Obst","الفاكهة","محايد"],["der Einkaufswagen","عربية السوبر","مذكر"]],
  "grammar":{"t":"السؤال في السوبر: Wo finde ich ...? / Haben Sie ...?",
   "b":"Wo finde ich = ألاقي فين. Haben Sie = عندكم. وبعدها الاسم في حالة النصب (den/die/das).",
   "table":{"h":["الجملة","معناها"],"r":[["Wo finde ich das Mehl?","ألاقي الدقيق فين؟"],
     ["Haben Sie noch Äpfel?","عندكم تفاح لسه؟"],["Das ist heute im Angebot.","ده عليه عرض النهاردة."]]}},
  "dialog":{"t":"جوّه السوبر ماركت","lines":[["Ahmed","Entschuldigung, wo finde ich das Mehl?","معلش، ألاقي الدقيق فين؟"],
   ["Verkäuferin","Gehen Sie geradeaus, dann links, im dritten Regal.","امشي على طول، وبعدين شمال، في الرف التالت."],
   ["Ahmed","Danke. Haben Sie auch frische Eier?","شكرًا. عندكم بيض طازة كمان؟"],
   ["Verkäuferin","Ja, hinten bei der Kühlung.","أيوه، ورا عند التبريد."],
   ["Ahmed","Und wie viel kostet das Kilo Äpfel?","وكيلو التفاح بكام؟"],
   ["Verkäuferin","Zwei Euro neunzig, heute im Angebot.","٢ يورو و٩٠، عليه عرض النهاردة."]]},
  "ex":[{"k":"mcq","q":"الدقيق في أي رف؟","o":["im dritten Regal","im ersten Regal","im zweiten Regal","im letzten Regal"],"a":0},
   {"k":"fill","q":"Wo ___ ich das Mehl?","a":"finde","hint":"ألاقي"},
   {"k":"fill","q":"Heute im ___.","a":"Angebot","hint":"عرض"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","Haben","Eier","frische"],"a":"Haben Sie frische Eier"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Gehen Sie geradeaus, dann links."}],
  "speak":"Entschuldigung, wo finde ich das Mehl? Und haben Sie frische Eier?"},

 {"id":"res-8","level":"RES","n":8,"de":"Allergien und vegetarisch","ar":"الحساسية والأكل النباتي",
  "goal":"تقول عندك حساسية من حاجة، وتسأل هل الطبق نباتي أو من غير لبن/جلوتين.",
  "vocab":[["die Allergie","الحساسية","مؤنث"],["die Nuss","المكسرات","مؤنث"],["das Gluten","الجلوتين","محايد"],
   ["die Laktose","اللاكتوز","مؤنث"],["das Fleisch","اللحمة","محايد"],["das Gemüse","الخضار","محايد"],
   ["der Käse","الجبنة","مذكر"],["die Soße","الصوص","مؤنث"],["der Nachtisch","الحلو","مذكر"],["die Zutat","المكوّن","مؤنث"]],
  "grammar":{"t":"الحساسية: Ich bin allergisch gegen ... / ohne ...",
   "b":"gegen + الاسم = من (الحساسية). و ohne = من غير. Ist das ...frei? = ده من غير ...؟",
   "table":{"h":["الجملة","معناها"],"r":[["Ich bin allergisch gegen Nüsse.","عندي حساسية من المكسرات."],
     ["Ist das glutenfrei?","ده من غير جلوتين؟"],["Ich esse kein Fleisch.","أنا مش باكل لحمة."]]}},
  "dialog":{"t":"بيسأل الجرسون","lines":[["Ahmed","Ich bin allergisch gegen Nüsse. Ist die Soße ohne Nüsse?","عندي حساسية من المكسرات. الصوص من غير مكسرات؟"],
   ["Kellner","Ich frage in der Küche nach.","هسأل في المطبخ."],
   ["Ahmed","Danke. Und gibt es ein vegetarisches Gericht?","شكرًا. وفيه طبق نباتي؟"],
   ["Kellner","Ja, der Gemüseteller mit Reis.","أيوه، طبق الخضار بالرز."],
   ["Ahmed","Ist der auch ohne Milch?","ده كمان من غير لبن؟"],
   ["Kellner","Ja, ganz ohne Milch und ohne Käse.","أيوه، من غير لبن ولا جبنة خالص."]]},
  "ex":[{"k":"mcq","q":"أحمد عنده حساسية من إيه؟","o":["von Nüssen","von Milch","von Gluten","von Eiern"],"a":0},
   {"k":"fill","q":"Ich bin allergisch ___ Nüsse.","a":"gegen","hint":"من"},
   {"k":"fill","q":"Gibt es ein ___ Gericht?","a":"vegetarisches","hint":"نباتي"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ohne","Soße","Die","ist","Nüsse"],"a":"Die Soße ist ohne Nüsse"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich frage in der Küche nach."}],
  "speak":"Ich bin allergisch gegen Nüsse. Ist die Soße ohne Nüsse?"},

 {"id":"res-9","level":"RES","n":9,"de":"Die Kantine im Büro","ar":"كانتين الشغل",
  "goal":"تطلب أكل في كانتين الشغل بسرعة وتفهم طبق اليوم وتتعامل مع الزحمة.",
  "vocab":[["die Kantine","كانتين الشغل","مؤنث"],["das Tablett","الصينية","محايد"],["die Auswahl","الاختيارات","مؤنث"],
   ["das Tagesgericht","طبق اليوم","محايد"],["die Schlange","الطابور","مؤنث"],["die Kollegin","الزميلة","مؤنث"],
   ["die Pause","البريك","مؤنث"],["der Nachtisch","الحلو","مذكر"],["das Wasser","المياه","محايد"],["der Preis","السعر","مذكر"]],
  "grammar":{"t":"في الكانتين: طلب سريع + الوقت",
   "b":"في الكانتين الكلام قصير: Ich nehme ... / Nur die Suppe, bitte. والوقت بـ dauert = بياخد.",
   "table":{"h":["الجملة","معناها"],"r":[["Was gibt es heute als Tagesgericht?","إيه طبق النهاردة؟"],
     ["Ich nehme das Menü eins.","هاخد منيو واحد."],["Die Pause dauert dreißig Minuten.","البريك ٣٠ دقيقة."]]}},
  "dialog":{"t":"قبل البريك","lines":[["Kollegin","Kommst du mit in die Kantine?","تيجي معايا الكانتين؟"],
   ["Ahmed","Ja, gleich. Was gibt es heute?","أيوه، على طول. فيه إيه النهاردة؟"],
   ["Kollegin","Tagesgericht ist Hähnchen mit Reis.","طبق اليوم فراخ بالرز."],
   ["Ahmed","Gut. Ich nehme nur die Suppe, ich habe wenig Zeit.","تمام. هاخد شوربة بس، وقتي ضيق."],
   ["Kollegin","Die Schlange ist lang, wir haben dreißig Minuten.","الطابور طويل، ومعانا ٣٠ دقيقة."],
   ["Ahmed","Dann beeilen wir uns.","يبقى نستعجل."]]},
  "ex":[{"k":"mcq","q":"أحمد هياخد إيه؟","o":["die Suppe","das Hähnchen","das Menü","den Salat"],"a":0},
   {"k":"fill","q":"Was gibt es heute als ___?","a":"Tagesgericht","hint":"طبق اليوم"},
   {"k":"fill","q":"Die Pause ___ dreißig Minuten.","a":"dauert","hint":"بتاخد (وقت)"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["nehme","Ich","die","Suppe"],"a":"Ich nehme die Suppe"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Schlange ist lang, wir haben dreißig Minuten."}],
  "speak":"Ich nehme nur die Suppe, ich habe wenig Zeit."},

 {"id":"res-10","level":"RES","n":10,"de":"Ein Fest und Gäste","ar":"عزومة وضيافة",
  "goal":"تعزم صاحبك على حفلة، تقول الميعاد وتطلب منه يجيب حاجة معاه.",
  "vocab":[["das Fest","الحفلة","محايد"],["der Gast","الضيف","مذكر"],["die Einladung","العزومة","مؤنث"],
   ["der Kuchen","الكيكة","مذكر"],["das Geschenk","الهدية","محايد"],["der Tisch","الترابيزة","مذكر"],
   ["die Kerze","الشمعة","مؤنث"],["das Getränk","المشروب","محايد"],["der Gruß","السلام/التحية","مذكر"],["die Feier","الاحتفال","مؤنث"]],
  "grammar":{"t":"العزومة: einladen + mitbringen",
   "b":"einladen = يعزم (الفعل بينفصل: Ich lade dich ein). mitbringen = يجيب معاه (Bring bitte ... mit).",
   "table":{"h":["الجملة","معناها"],"r":[["Ich lade dich zu meiner Feier ein.","بدعوك لحفلتي."],
     ["Bring bitte einen Salat mit.","هات معاك سلطة لو سمحت."],["Vielen Dank für die Einladung.","شكرًا على العزومة."]]}},
  "dialog":{"t":"بين صحاب","lines":[["Ahmed","Ich lade dich zu meiner Feier am Samstag ein.","بدعوك لحفلتي يوم السبت."],
   ["Freund","Danke! Wann fängt es an?","شكرًا! بتبدأ الساعة كام؟"],
   ["Ahmed","Um sieben. Bring bitte einen Salat mit.","الساعة ٧. هات معاك سلطة لو سمحت."],
   ["Freund","Mache ich. Wie viele Gäste kommen?","هعمل كده. هييجي كام ضيف؟"],
   ["Ahmed","Etwa zwölf. Und ich backe einen Kuchen.","حوالي ١٢. وأنا هعمل كيكة."],
   ["Freund","Super, dann bringe ich noch Getränke mit.","جامد، يبقى هجيب مشروبات كمان معايا."]]},
  "ex":[{"k":"mcq","q":"الحفلة بتبدأ الساعة كام؟","o":["um sieben","um acht","um sechs","um zehn"],"a":0},
   {"k":"fill","q":"Ich ___ dich zur Feier ein.","a":"lade","hint":"بدعو"},
   {"k":"fill","q":"Bring bitte einen ___ mit.","a":"Salat","hint":"سلطة"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["fängt","Wann","es","an"],"a":"Wann fängt es an"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Vielen Dank für die Einladung."}],
  "speak":"Ich lade dich zu meiner Feier am Samstag ein. Bring bitte einen Salat mit."},
]

TRACKS.append({"id":"res","name":"ألماني المطاعم والطبخ","desc":"حجز، منيو، فطار، دفع، شكوى، وصفات وسوبر ماركت","lessons":RES_LESSONS})
# Weg — مسار السيارات والمرور (CAR) — v3.8
CAR_LESSONS = [
 {"id":"car-1","level":"CAR","n":1,"de":"Den Führerschein machen","ar":"رخصة القيادة",
  "goal":"تتكلم عن مدرسة السواقة والامتحان والقواعد الأساسية في الطريق.",
  "vocab":[["der Führerschein","الرخصة","مذكر"],["die Fahrschule","مدرسة السواقة","مؤنث"],["die Prüfung","الامتحان","مؤنث"],
   ["der Fahrlehrer","مدرب السواقة","مذكر"],["das Auto","العربية","محايد"],["die Regel","القاعدة","مؤنث"],
   ["das Schild","اللافتة","محايد"],["der Verkehr","المرور","مذكر"],["die Stunde","الحصة","مؤنث"],["der Antrag","الطلب","مذكر"]],
  "grammar":{"t":"السماح والمنع: man darf / man muss",
   "b":"man = الواحد (الناس عمومًا). darf = مسموح، muss = لازم، nicht dürfen = ممنوع.",
   "table":{"h":["الجملة","معناها"],"r":[["Man darf hier nicht parken.","ممنوع الركن هنا."],
     ["Man muss den Führerschein mitnehmen.","لازم تاخد الرخصة معاك."],["In der Stadt darf man fünfzig fahren.","في المدينة مسموح تمشي ٥٠."]]}},
  "dialog":{"t":"بعد حصة سواقة","lines":[["Ahmed","Ich mache den Führerschein in Deutschland.","أنا بطلع الرخصة في ألمانيا."],
   ["Freund","Wie viele Fahrstunden hast du schon?","خدت كام حصة سواقة لحد دلوقتي؟"],
   ["Ahmed","Zehn. Die Prüfung ist nächsten Monat.","عشرة. الامتحان الشهر الجاي."],
   ["Freund","Und was ist am schwersten?","وأصعب حاجة إيه؟"],
   ["Ahmed","Die Theorie. Es gibt viele Regeln und Schilder.","النظري. فيه قواعد ولافتات كتير."],
   ["Freund","Übe jeden Tag eine halbe Stunde, dann klappt es.","اتمرن نص ساعة كل يوم وهيبقى تمام."]]},
  "ex":[{"k":"mcq","q":"أحمد خد كام حصة سواقة؟","o":["zehn","fünf","zwanzig","zwölf"],"a":0},
   {"k":"fill","q":"Ich mache den ___ in Deutschland.","a":"Führerschein","hint":"الرخصة"},
   {"k":"fill","q":"Man ___ hier nicht parken.","a":"darf","hint":"مسموح"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Die","ist","Prüfung","Monat","nächsten"],"a":"Die Prüfung ist nächsten Monat"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Man muss den Führerschein mitnehmen."}],
  "speak":"Ich mache den Führerschein, und die Prüfung ist nächsten Monat."},

 {"id":"car-2","level":"CAR","n":2,"de":"Ein Auto kaufen","ar":"شراء عربية",
  "goal":"تسأل عن سعر العربية وعمرها وعداد الكيلومترات وتطلب تجربة سواقة.",
  "vocab":[["das Auto","العربية","محايد"],["der Preis","السعر","مذكر"],["der Kilometerstand","عداد الكيلومترات","مذكر"],
   ["der Motor","الموتور","مذكر"],["das Baujahr","سنة الصنع","محايد"],["die Probefahrt","تجربة السواقة","مؤنث"],
   ["der Händler","التاجر","مذكر"],["der Vertrag","العقد","مذكر"],["die Garantie","الضمان","مؤنث"],["das Modell","الموديل","محايد"]],
  "grammar":{"t":"المقارنة عند الشراء: günstiger als / am günstigsten",
   "b":"günstig = رخيص. günstiger als = أرخص من. am günstigsten = الأرخص. وبنسأل بـ Wie alt / Wie viel.",
   "table":{"h":["الجملة","معناها"],"r":[["Dieses Auto ist günstiger als das andere.","العربية دي أرخص من التانية."],
     ["Wie viel Kilometer hat das Auto?","العربية عاملة كام كيلو؟"],["Kann ich eine Probefahrt machen?","ممكن أعمل تجربة سواقة؟"]]}},
  "dialog":{"t":"عند معرض عربيات","lines":[["Händler","Guten Tag, wie kann ich helfen?","نهارك سعيد، أساعدك بإيه؟"],
   ["Ahmed","Ich suche ein kleines Auto für die Stadt.","بدور على عربية صغيرة للمدينة."],
   ["Händler","Dieses Modell ist günstig und hat nur vierzigtausend Kilometer.","الموديل ده رخيص وعامّل ٤٠ ألف كيلو بس."],
   ["Ahmed","Wie alt ist es?","عندها قد إيه؟"],
   ["Händler","Drei Jahre, mit Garantie für ein Jahr.","٣ سنين، ومعاها ضمان سنة."],
   ["Ahmed","Kann ich eine Probefahrt machen?","ممكن أعمل تجربة سواقة؟"]]},
  "ex":[{"k":"mcq","q":"العربية عاملة كام كيلو؟","o":["vierzigtausend","dreißigtausend","fünfzigtausend","vierhundert"],"a":0},
   {"k":"fill","q":"Kann ich eine ___ machen?","a":"Probefahrt","hint":"تجربة سواقة"},
   {"k":"fill","q":"Dieses Auto ist ___ als das andere.","a":"günstiger","hint":"أرخص"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["suche","Ich","Auto","ein","kleines"],"a":"Ich suche ein kleines Auto"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Dieses Modell hat nur vierzigtausend Kilometer."}],
  "speak":"Ich suche ein kleines Auto für die Stadt. Kann ich eine Probefahrt machen?"},

 {"id":"car-3","level":"CAR","n":3,"de":"Die Autoversicherung","ar":"تأمين العربية",
  "goal":"تعمل تأمين للعربية وتفهم القسط والتغطية وإيه اللي بيتغطى في الحادث.",
  "vocab":[["die Versicherung","التأمين","مؤنث"],["der Vertrag","العقد","مذكر"],["der Beitrag","القسط","مذكر"],
   ["der Schaden","الضرر","مذكر"],["die Deckung","التغطية","مؤنث"],["die Police","البوليسة","مؤنث"],
   ["die Teilkasko","تأمين جزئي","مؤنث"],["die Vollkasko","تأمين شامل","مؤنث"],["der Unfall","الحادث","مذكر"],["die Nummer","الرقم","مؤنث"]],
  "grammar":{"t":"التأمين: versichert sein / decken",
   "b":"versichert = مؤمّن. decken = يغطي. Beitrag = القسط السنوي. Vollkasko أغلى وبتغطي عربيتك كمان.",
   "table":{"h":["الجملة","معناها"],"r":[["Das Auto ist voll versichert.","العربية مؤمّنة شامل."],
     ["Die Versicherung deckt den Schaden.","التأمين بيغطي الضرر."],["Wie hoch ist der Beitrag pro Jahr?","القسط في السنة كام؟"]]}},
  "dialog":{"t":"في شركة التأمين","lines":[["Berater","Guten Tag, wie kann ich helfen?","نهارك سعيد، أساعدك بإيه؟"],
   ["Ahmed","Ich brauche eine Versicherung für mein Auto.","محتاج تأمين لعربيتي."],
   ["Berater","Fahren Sie viel in der Stadt oder auch auf der Autobahn?","بتسوق كتير في المدينة ولا على الأوتوبان كمان؟"],
   ["Ahmed","Meistens in der Stadt, etwa achttausend Kilometer pro Jahr.","أغلب الوقت في المدينة، حوالي ٨ آلاف كيلو في السنة."],
   ["Berater","Dann passt die Teilkasko. Der Beitrag ist dreihundert Euro pro Jahr.","يبقى التأمين الجزئي مناسب. القسط ٣٠٠ يورو في السنة."],
   ["Ahmed","Und was ist bei einem Unfall gedeckt?","وإيه اللي مغطى في حالة حادث؟"]]},
  "ex":[{"k":"mcq","q":"القسط السنوي كام؟","o":["dreihundert Euro","vierhundert Euro","dreißig Euro","achthundert Euro"],"a":0},
   {"k":"fill","q":"Die Versicherung ___ den Schaden.","a":"deckt","hint":"بتغطي"},
   {"k":"fill","q":"Wie hoch ist der ___ pro Jahr?","a":"Beitrag","hint":"القسط"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["brauche","Ich","Versicherung","eine"],"a":"Ich brauche eine Versicherung"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das Auto ist voll versichert."}],
  "speak":"Ich brauche eine Versicherung für mein Auto. Was ist bei einem Unfall gedeckt?"},

 {"id":"car-4","level":"CAR","n":4,"de":"Tanken und laden","ar":"بنزين وشحن",
  "goal":"تسأل عن محطة بنزين أو شحن، وتقول الكمية وتفهم السعر للتر.",
  "vocab":[["die Tankstelle","محطة البنزين","مؤنث"],["das Benzin","البنزين","محايد"],["der Diesel","الديزل","مذكر"],
   ["der Strom","الكهربا","مذكر"],["die Ladestation","محطة الشحن","مؤنث"],["der Liter","اللتر","مذكر"],
   ["der Preis","السعر","مذكر"],["die Säule","العمود/الطلمبة","مؤنث"],["die Karte","الكارت","مؤنث"],["die Rechnung","الحساب","مؤنث"]],
  "grammar":{"t":"الكمية والسعر: Liter, Euro, voll tanken",
   "b":"voll = مليان. Ich tanke ... = أحط بنزين. السعر بيتقال pro Liter = للتر.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich tanke vierzig Liter Benzin.","أحط ٤٠ لتر بنزين."],
     ["Machen Sie bitte voll.","املأها لو سمحت."],["Wo ist die nächste Ladestation?","أقرب محطة شحن فين؟"]]}},
  "dialog":{"t":"على الطريق","lines":[["Ahmed","Wo ist die nächste Tankstelle?","أقرب محطة بنزين فين؟"],
   ["Freundin","Zwei Straßen weiter, dann rechts.","شارعين قدام، وبعدين يمين."],
   ["Ahmed","Danke. Der Tank ist fast leer.","شكرًا. التانك فاضي تقريبًا."],
   ["Freundin","Tankst du Benzin oder Diesel?","بتحط بنزين ولا ديزل؟"],
   ["Ahmed","Benzin. Vierzig Liter, bitte voll.","بنزين. ٤٠ لتر، واملاها لو سمحت."],
   ["Freundin","Der Preis ist heute hoch, fast zwei Euro pro Liter.","السعر النهاردة عالي، تقريبًا ٢ يورو للتر."]]},
  "ex":[{"k":"mcq","q":"أحمد بيحط إيه؟","o":["Benzin","Diesel","Strom","Gas"],"a":0},
   {"k":"fill","q":"Machen Sie bitte ___.","a":"voll","hint":"مليان"},
   {"k":"fill","q":"Wo ist die nächste ___?","a":"Ladestation","hint":"محطة شحن"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Der","fast","Tank","leer"],"a":"Der Tank ist fast leer"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Tank ist fast leer."}],
  "speak":"Vierzig Liter Benzin, bitte voll. Wo ist die nächste Tankstelle?"},

 {"id":"car-5","level":"CAR","n":5,"de":"In der Werkstatt","ar":"في الورشة",
  "goal":"توصف عطل في العربية، تاخد ميعاد في الورشة وتسأل عن تكلفة الإصلاح.",
  "vocab":[["die Werkstatt","الورشة","مؤنث"],["die Bremse","الفرامل","مؤنث"],["der Reifen","الكاوتش","مذكر"],
   ["das Öl","الزيت","محايد"],["der Termin","الميعاد","مذكر"],["die Reparatur","الإصلاح","مؤنث"],
   ["das Geräusch","الصوت","محايد"],["der Motor","الموتور","مذكر"],["der Mechaniker","الميكانيكي","مذكر"],["die Kosten","التكلفة","مؤنث"]],
  "grammar":{"t":"وصف العطل: Es macht ein Geräusch / etwas ist kaputt",
   "b":"kaputt = بايظ. ein Geräusch machen = بيعمل صوت. seit = من (مدة).",
   "table":{"h":["الجملة","معناها"],"r":[["Die Bremse macht ein Geräusch.","الفرامل بتعمل صوت."],
     ["Der Reifen ist kaputt.","الكاوتش بايظ."],["Wann ist ein Termin frei?","فيه ميعاد فاضي إمتى؟"]]}},
  "dialog":{"t":"في الورشة","lines":[["Ahmed","Guten Tag, mein Auto macht ein Geräusch beim Bremsen.","نهارك سعيد، عربيتي بتعمل صوت وقت الفرملة."],
   ["Mechaniker","Seit wann?","من إمتى؟"],
   ["Ahmed","Seit drei Tagen. Und das Öl ist auch alt.","من ٣ أيام. والزيت قديم كمان."],
   ["Mechaniker","Wir schauen es an. Bringen Sie es morgen um acht.","هنبص عليها. هاتها بكرة الساعة ٨."],
   ["Ahmed","Wie viel kostet die Reparatur?","الإصلاح هيكلف كام؟"],
   ["Mechaniker","Etwa hundertfünfzig Euro, je nach Teilen.","حوالي ١٥٠ يورو، على حسب القطع."]]},
  "ex":[{"k":"mcq","q":"العربية بتعمل صوت إمتى؟","o":["beim Bremsen","beim Tanken","beim Parken","beim Starten"],"a":0},
   {"k":"fill","q":"Die Bremse macht ein ___.","a":"Geräusch","hint":"صوت"},
   {"k":"fill","q":"Wann ist ein ___ frei?","a":"Termin","hint":"ميعاد"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Das","alt","Öl"],"a":"Das Öl ist alt"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Mein Auto macht ein Geräusch beim Bremsen."}],
  "speak":"Mein Auto macht ein Geräusch beim Bremsen. Wann ist ein Termin frei?"},

 {"id":"car-6","level":"CAR","n":6,"de":"Bußgeld und Parken","ar":"مخالفة وركن",
  "goal":"تتعامل مع مخالفة ركن أو سرعة، وتفهم الغرامة وإزاي تدفعها.",
  "vocab":[["das Bußgeld","الغرامة","محايد"],["der Parkplatz","مكان الركن","مذكر"],["das Halteverbot","ممنوع الوقوف","محايد"],
   ["die Polizei","الشرطة","مؤنث"],["der Strafzettel","ورقة المخالفة","مذكر"],["die Geschwindigkeit","السرعة","مؤنث"],
   ["die Zone","المنطقة","مؤنث"],["das Kennzeichen","نمرة العربية","محايد"],["der Führerschein","الرخصة","مذكر"],["die Frist","المدة","مؤنث"]],
  "grammar":{"t":"الممنوعات: verboten / erlaubt / zu schnell",
   "b":"verboten = ممنوع. erlaubt = مسموح. zu schnell = بسرعة زيادة. beträgt = بيساوي (مبلغ).",
   "table":{"h":["الجملة","معناها"],"r":[["Hier ist Parken verboten.","الركن هنا ممنوع."],
     ["Sie haben zu schnell gefahren.","حضرتك سقت بسرعة زيادة."],["Das Bußgeld beträgt dreißig Euro.","الغرامة ٣٠ يورو."]]}},
  "dialog":{"t":"على جنب الطريق","lines":[["Polizist","Guten Tag, Sie haben hier geparkt.","نهارك سعيد، حضرتك ركنت هنا."],
   ["Ahmed","Oh, ist das ein Halteverbot?","آه، ده ممنوع وقوف؟"],
   ["Polizist","Ja, das Schild steht dort. Das Bußgeld ist fünfunddreißig Euro.","أيوه، اللافتة هناك. الغرامة ٣٥ يورو."],
   ["Ahmed","Kann ich mit Karte zahlen?","ممكن أدفع بالكارت؟"],
   ["Polizist","Nein, per Überweisung. Sie bekommen einen Brief.","لأ، بتحويل بنكي. هيوصلك خطاب."],
   ["Ahmed","Alles klar, das mache ich sofort.","تمام، هعملها على طول."]]},
  "ex":[{"k":"mcq","q":"الغرامة كام؟","o":["fünfunddreißig Euro","dreißig Euro","fünfzig Euro","fünfzehn Euro"],"a":0},
   {"k":"fill","q":"Hier ist Parken ___.","a":"verboten","hint":"ممنوع"},
   {"k":"fill","q":"Sie haben zu schnell ___.","a":"gefahren","hint":"سقت"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","Brief","einen","bekommen"],"a":"Sie bekommen einen Brief"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das Bußgeld ist fünfunddreißig Euro."}],
  "speak":"Entschuldigung, ich habe das Schild nicht gesehen. Wie hoch ist das Bußgeld?"},

 {"id":"car-7","level":"CAR","n":7,"de":"Ein kleiner Unfall","ar":"حادث بسيط",
  "goal":"تتعامل مع حادث بسيط: تطمن على الناس، تتبادل البيانات وتعبّي نموذج التأمين.",
  "vocab":[["der Unfall","الحادث","مذكر"],["der Schaden","الضرر","مذكر"],["die Polizei","الشرطة","مؤنث"],
   ["die Versicherung","التأمين","مؤنث"],["das Formular","النموذج","محايد"],["der Zeuge","الشاهد","مذكر"],
   ["der Abschleppwagen","الونش","مذكر"],["das Licht","النور","محايد"],["die Straße","الشارع","مؤنث"],["der Krankenwagen","الإسعاف","مذكر"]],
  "grammar":{"t":"بعد الحادث: Was ist passiert? / Niemand ist verletzt",
   "b":"verletzt = مصاب. passiert = حصل. hinten draufgefahren = خبطت فيه من ورا.",
   "table":{"h":["الجملة","معناها"],"r":[["Es war ein kleiner Unfall.","كان حادث بسيط."],
     ["Niemand ist verletzt.","محدش اتصاب."],["Brauchen wir die Polizei?","محتاجين الشرطة؟"]]}},
  "dialog":{"t":"حادث بسيط","lines":[["Ahmed","Entschuldigung, ich bin Ihnen leicht hinten draufgefahren.","معلش، أنا خبطتك خبطة خفيفة من ورا."],
   ["Fahrerin","Ist jemand verletzt?","حد اتصاب؟"],
   ["Ahmed","Nein, niemand. Nur das Licht ist kaputt.","لأ، محدش. النور بس اللي اتكسر."],
   ["Fahrerin","Dann füllen wir das Formular für die Versicherung aus.","يبقى نعبّي نموذج التأمين."],
   ["Ahmed","Gut. Brauchen wir die Polizei?","تمام. محتاجين الشرطة؟"],
   ["Fahrerin","Bei so einem kleinen Schaden nicht.","في ضرر بسيط زي ده، لأ."]]},
  "ex":[{"k":"mcq","q":"إيه اللي اتكسر؟","o":["das Licht","die Bremse","der Reifen","das Fenster"],"a":0},
   {"k":"fill","q":"Es war ein kleiner ___.","a":"Unfall","hint":"حادث"},
   {"k":"fill","q":"Niemand ist ___.","a":"verletzt","hint":"اتصاب"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","Brauchen","Polizei","wir"],"a":"Brauchen wir die Polizei"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Nur das Licht ist kaputt."}],
  "speak":"Es war ein kleiner Unfall. Niemand ist verletzt, nur das Licht ist kaputt."},

 {"id":"car-8","level":"CAR","n":8,"de":"Zug und Fahrkarte","ar":"القطار والتذكرة",
  "goal":"تشتري تذكرة قطار، تعرف الرصيف والميعاد وتفهم لو فيه تأخير.",
  "vocab":[["der Zug","القطار","مذكر"],["die Fahrkarte","التذكرة","مؤنث"],["der Bahnhof","المحطة","مذكر"],
   ["das Gleis","الرصيف","محايد"],["die Abfahrt","القيام","مؤنث"],["die Ankunft","الوصول","مؤنث"],
   ["der Wagen","العربية (قطار)","مذكر"],["der Sitzplatz","رقم الكرسي","مذكر"],["die Verspätung","التأخير","مؤنث"],["das Ticket","التذكرة","محايد"]],
  "grammar":{"t":"القطار: von ... nach ..., um ... Uhr",
   "b":"von Gleis = من رصيف. um ... Uhr = الساعة. hin und zurück = رايح جاي. pünktlich = في الميعاد.",
   "table":{"h":["الجملة","معناها"],"r":[["Der Zug fährt um neun von Gleis drei.","القطار بيقوم ٩ من رصيف ٣."],
     ["Hin und zurück, bitte.","رايح جاي لو سمحت."],["Der Zug hat zwanzig Minuten Verspätung.","القطار متأخر ٢٠ دقيقة."]]}},
  "dialog":{"t":"في شباك التذاكر","lines":[["Ahmed","Eine Fahrkarte nach München, bitte.","تذكرة لميونخ لو سمحت."],
   ["Schalter","Einfach oder hin und zurück?","روحة بس ولا رايح جاي؟"],
   ["Ahmed","Hin und zurück, heute Abend.","رايح جاي، النهاردة بالليل."],
   ["Schalter","Der Zug fährt um achtzehn Uhr von Gleis fünf.","القطار بيقوم ٦ المغرب من رصيف ٥."],
   ["Ahmed","Hat er Verspätung?","فيه تأخير؟"],
   ["Schalter","Nein, er ist pünktlich. Wagen vier, Sitzplatz zweiunddreißig.","لأ، في الميعاد. عربية ٤، كرسي ٣٢."]]},
  "ex":[{"k":"mcq","q":"القطار من رصيف كام؟","o":["Gleis fünf","Gleis drei","Gleis vier","Gleis zwei"],"a":0},
   {"k":"fill","q":"Einfach oder hin und ___?","a":"zurück","hint":"جاي"},
   {"k":"fill","q":"Der Zug hat zwanzig Minuten ___.","a":"Verspätung","hint":"تأخير"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["fährt","Der","um","Zug","achtzehn","Uhr"],"a":"Der Zug fährt um achtzehn Uhr"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Zug ist pünktlich."}],
  "speak":"Eine Fahrkarte nach München, hin und zurück, bitte."},

 {"id":"car-9","level":"CAR","n":9,"de":"Bus und U-Bahn","ar":"الباص والمترو",
  "goal":"تسأل عن الخط والاتجاه، وتعرف تغيّر فين، وتشتري تذكرة من الماكينة.",
  "vocab":[["der Bus","الباص","مذكر"],["die U-Bahn","المترو","مؤنث"],["die Haltestelle","المحطة","مؤنث"],
   ["der Fahrplan","جدول المواعيد","مذكر"],["die Monatskarte","اشتراك الشهر","مؤنث"],["der Automat","الماكينة","مذكر"],
   ["die Linie","الخط","مؤنث"],["der Umstieg","التغيير","مذكر"],["die Richtung","الاتجاه","مؤنث"],["das Ticket","التذكرة","محايد"]],
  "grammar":{"t":"المواصلات: mit der U-Bahn fahren / umsteigen",
   "b":"mit + وسيلة = بـ. umsteigen = يغيّر. in Richtung = في اتجاه.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich fahre mit der U-Bahn zur Arbeit.","بروح الشغل بالمترو."],
     ["Sie müssen am Hauptbahnhof umsteigen.","لازم تغيّر في المحطة الرئيسية."],["Welche Linie fährt zum Zentrum?","أنهي خط بيروح وسط البلد؟"]]}},
  "dialog":{"t":"على المحطة","lines":[["Ahmed","Entschuldigung, welche Linie fährt zum Zentrum?","معلش، أنهي خط بيروح وسط البلد؟"],
   ["Frau","Nehmen Sie die U2 bis zum Hauptbahnhof.","خد خط المترو ٢ لحد المحطة الرئيسية."],
   ["Ahmed","Muss ich dort umsteigen?","لازم أغيّر هناك؟"],
   ["Frau","Ja, dann die U5 in Richtung Ost.","أيوه، وبعدين خط ٥ في اتجاه الشرق."],
   ["Ahmed","Wie viel kostet eine Fahrkarte?","التذكرة بكام؟"],
   ["Frau","Drei Euro zwanzig, am Automaten.","٣ يورو و٢٠، من الماكينة."]]},
  "ex":[{"k":"mcq","q":"لازم يغيّر فين؟","o":["am Hauptbahnhof","am Zentrum","am Markt","am Ostbahnhof"],"a":0},
   {"k":"fill","q":"Sie müssen am Hauptbahnhof ___.","a":"umsteigen","hint":"تغيّر"},
   {"k":"fill","q":"Welche ___ fährt zum Zentrum?","a":"Linie","hint":"خط"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["kostet","Wie","eine","viel","Fahrkarte"],"a":"Wie viel kostet eine Fahrkarte"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Nehmen Sie die U2 bis zum Hauptbahnhof."}],
  "speak":"Entschuldigung, welche Linie fährt zum Zentrum? Muss ich umsteigen?"},

 {"id":"car-10","level":"CAR","n":10,"de":"Auf der Autobahn","ar":"على الأوتوبان",
  "goal":"تخطط لطريق طويل، تفهم الزحمة وأعمال الطريق وتختار طريق بديل.",
  "vocab":[["die Autobahn","الأوتوبان","مؤنث"],["die Auffahrt","المدخل","مؤنث"],["die Ausfahrt","المخرج","مؤنث"],
   ["die Spur","الحارة","مؤنث"],["der Stau","الزحمة","مذكر"],["die Baustelle","أعمال الطريق","مؤنث"],
   ["die Raststätte","استراحة الطريق","مؤنث"],["das Tempo","السرعة","محايد"],["der Lkw","التريلا","مذكر"],["die Umleitung","التحويلة","مؤنث"]],
  "grammar":{"t":"على الطريق: Richtung / Achtung, Baustelle",
   "b":"Richtung = ناحية. Achtung = خد بالك. Es gibt einen Stau = فيه زحمة. Landstraße = طريق فرعي.",
   "table":{"h":["الجملة","معناها"],"r":[["Wir fahren Richtung Hamburg.","إحنا رايحين ناحية هامبورج."],
     ["Achtung, Baustelle auf der A7.","خد بالك، أعمال طريق على A7."],["Es gibt einen Stau von zehn Kilometern.","فيه زحمة ١٠ كيلو."]]}},
  "dialog":{"t":"قبل السفر","lines":[["Ahmed","Wie kommen wir am schnellsten nach Hamburg?","نوصل هامبورج أسرع إزاي؟"],
   ["Freund","Über die A7, aber es gibt einen Stau.","عن طريق الطريق السريع ٧، بس فيه زحمة."],
   ["Ahmed","Wie lang ist der Stau?","الزحمة قد إيه؟"],
   ["Freund","Zehn Kilometer, wegen einer Baustelle.","١٠ كيلو، بسبب أعمال طريق."],
   ["Ahmed","Dann fahren wir über die Landstraße.","يبقى نمشي على الطريق الفرعي."],
   ["Freund","Gute Idee, und wir halten an der nächsten Raststätte.","فكرة حلوة، ونقف عند أقرب استراحة."]]},
  "ex":[{"k":"mcq","q":"الزحمة قد إيه؟","o":["zehn Kilometer","fünf Kilometer","zwanzig Kilometer","zehn Minuten"],"a":0},
   {"k":"fill","q":"Es gibt einen ___ von zehn Kilometern.","a":"Stau","hint":"زحمة"},
   {"k":"fill","q":"Wir fahren ___ Hamburg.","a":"Richtung","hint":"ناحية"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Der","lang","Stau"],"a":"Der Stau ist lang"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Achtung, Baustelle auf der A7."}],
  "speak":"Es gibt einen Stau von zehn Kilometern. Dann fahren wir über die Landstraße."},
]

TRACKS.append({"id":"car","name":"ألماني السيارات والمرور","desc":"رخصة، شراء عربية، تأمين، بنزين، ورشة، مخالفات، قطار وأوتوبان","lessons":CAR_LESSONS})
# Weg — مسار الهوايات والفنون (HOB) — v3.9
HOB_LESSONS = [
 {"id":"hob-1","level":"HOB","n":1,"de":"Musik und ein Instrument","ar":"موسيقى وآلة",
  "goal":"تتكلم عن آلة بتعزفها، من امتى، وبتتمرن قد إيه في الأسبوع.",
  "vocab":[["die Musik","الموسيقى","مؤنث"],["das Instrument","الآلة","محايد"],["die Gitarre","الجيتار","مؤنث"],
   ["das Klavier","البيانو","محايد"],["die Geige","الكمان","مؤنث"],["der Kurs","الكورس","مذكر"],
   ["der Lehrer","المدرس","مذكر"],["das Lied","الأغنية","محايد"],["das Konzert","الحفلة الموسيقية","محايد"],["die Note","النوتة","مؤنث"]],
  "grammar":{"t":"العزف: spielen + Instrument / seit",
   "b":"spielen = يعزف أو يلعب (على حسب الكلمة). seit = من (مدة). einmal pro Woche = مرة في الأسبوع.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich spiele seit zwei Jahren Gitarre.","بقالي سنتين بعزف جيتار."],
     ["Sie spielt sehr gut Klavier.","هي بتعزف بيانو حلو جدًا."],["Ich nehme einmal pro Woche Unterricht.","باخد درس مرة في الأسبوع."]]}},
  "dialog":{"t":"عن الموسيقى","lines":[["Ahmed","Spielst du ein Instrument?","بتعزف آلة؟"],
   ["Lena","Ja, Klavier. Und du?","أيوه، بيانو. وأنت؟"],
   ["Ahmed","Ich lerne Gitarre, seit zwei Jahren.","بتعلم جيتار، بقالي سنتين."],
   ["Lena","Wie oft übst du?","بتتمرن قد إيه؟"],
   ["Ahmed","Jeden Tag zwanzig Minuten, und einmal pro Woche Kurs.","كل يوم ٢٠ دقيقة، ومرة في الأسبوع كورس."],
   ["Lena","Super. Kommst du am Samstag zum Konzert mit?","جامد. تيجي معايا الحفلة السبت؟"]]},
  "ex":[{"k":"mcq","q":"لينا بتعزف إيه؟","o":["Klavier","Gitarre","Geige","Flöte"],"a":0},
   {"k":"fill","q":"Ich spiele seit zwei Jahren ___.","a":"Gitarre","hint":"جيتار"},
   {"k":"fill","q":"Wie oft ___ du?","a":"übst","hint":"بتتمرن"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ein","Spielst","Instrument","du"],"a":"Spielst du ein Instrument"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich nehme einmal pro Woche Unterricht."}],
  "speak":"Ich lerne Gitarre seit zwei Jahren und übe jeden Tag zwanzig Minuten."},

 {"id":"hob-2","level":"HOB","n":2,"de":"Ein Malkurs","ar":"كورس رسم",
  "goal":"تسأل عن كورس رسم: الميعاد، المدة، التكلفة، وإيه اللي تجيبه معاك.",
  "vocab":[["das Bild","الصورة","محايد"],["die Farbe","اللون","مؤنث"],["der Pinsel","الفرشاة","مذكر"],
   ["die Leinwand","الكانفاس","مؤنث"],["der Kurs","الكورس","مذكر"],["die Kunst","الفن","مؤنث"],
   ["das Papier","الورق","محايد"],["der Stift","القلم","مذكر"],["die Ausstellung","المعرض","مؤنث"],["das Atelier","الورشة/الأتيليه","محايد"]],
  "grammar":{"t":"الرسم: malen / zeichnen / mit + المادة",
   "b":"malen = يرسم بالألوان. zeichnen = يرسم بالقلم. mit = بـ (الأداة).",
   "table":{"h":["الجملة","معناها"],"r":[["Ich male mit Ölfarben.","برسم بألوان زيت."],
     ["Sie zeichnet mit einem Stift.","هي بترسم بقلم."],["Der Kurs dauert zehn Wochen.","الكورس ١٠ أسابيع."]]}},
  "dialog":{"t":"في مركز فنون","lines":[["Ahmed","Ich suche einen Malkurs für Anfänger.","بدور على كورس رسم للمبتدئين."],
   ["Lehrerin","Der Kurs ist dienstags, von sechs bis acht.","الكورس يوم الثلاثاء، من ٦ لـ ٨."],
   ["Ahmed","Was brauche ich mitzubringen?","محتاج أجيب إيه معايا؟"],
   ["Lehrerin","Nur Papier und einen Stift, die Farben haben wir hier.","ورق وقلم بس، الألوان عندنا هنا."],
   ["Ahmed","Wie viel kostet der Kurs?","الكورس بكام؟"],
   ["Lehrerin","Neunzig Euro für zehn Wochen.","٩٠ يورو لعشرة أسابيع."]]},
  "ex":[{"k":"mcq","q":"الكورس يوم إيه؟","o":["dienstags","montags","samstags","freitags"],"a":0},
   {"k":"fill","q":"Der Kurs ___ zehn Wochen.","a":"dauert","hint":"بياخد (وقت)"},
   {"k":"fill","q":"Ich male mit ___.","a":"Farben","hint":"ألوان"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["suche","Ich","Malkurs","einen"],"a":"Ich suche einen Malkurs"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Was brauche ich mitzubringen?"}],
  "speak":"Ich suche einen Malkurs für Anfänger. Was muss ich mitbringen?"},

 {"id":"hob-3","level":"HOB","n":3,"de":"Fotografieren","ar":"التصوير",
  "goal":"تتكلم عن صور مش مظبوطة، وتفهم النور والعدسة والإضاءة.",
  "vocab":[["die Kamera","الكاميرا","مؤنث"],["das Foto","الصورة","محايد"],["das Objektiv","العدسة","محايد"],
   ["das Licht","النور","محايد"],["der Auslöser","زر التصوير","مذكر"],["der Hintergrund","الخلفية","مذكر"],
   ["das Motiv","الموضوع/المشهد","محايد"],["die Speicherkarte","كارت الميموري","مؤنث"],["der Akku","البطارية","مذكر"],["das Stativ","الحامل","محايد"]],
  "grammar":{"t":"التصوير: ein Foto machen / bei diesem Licht",
   "b":"ein Foto machen = يصوّر. bei = في (ظرف الحالة). zu dunkel = ضلمة أكتر من اللازم.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich mache ein Foto von der Brücke.","بصوّر الكوبري."],
     ["Bei diesem Licht ist es schwierig.","في النور ده صعب."],["Die Kamera hat einen vollen Akku.","الكاميرا شحنة فل."]]}},
  "dialog":{"t":"بعد يوم تصوير","lines":[["Ahmed","Die Fotos gestern sind nichts geworden.","صور امبارح مطلعتش حلوة."],
   ["Freund","Warum?","ليه؟"],
   ["Ahmed","Es war zu dunkel und ich hatte kein Stativ.","كان ضلمة زيادة ومعايا مفيش حامل."],
   ["Freund","Bei wenig Licht brauchst du eine längere Zeit.","في النور القليل محتاج وقت تعريض أطول."],
   ["Ahmed","Und welches Objektiv passt für die Stadt?","وأنهي عدسة تنفع للمدينة؟"],
   ["Freund","Ein kleines, dreißig Millimeter reicht.","عدسة صغيرة ٣٠ مللي كفاية."]]},
  "ex":[{"k":"mcq","q":"الصور مطلعتش حلوة ليه؟","o":["weil es dunkel war","weil die Kamera neu war","weil er kein Objektiv hatte","weil es regnete"],"a":0},
   {"k":"fill","q":"Es war zu ___.","a":"dunkel","hint":"ضلمة"},
   {"k":"fill","q":"Die Kamera hat einen vollen ___.","a":"Akku","hint":"بطارية"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Foto","Ich","ein","mache"],"a":"Ich mache ein Foto"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Bei wenig Licht brauchst du eine längere Zeit."}],
  "speak":"Es war zu dunkel, deshalb sind die Fotos nichts geworden."},

 {"id":"hob-4","level":"HOB","n":4,"de":"Der Buchclub","ar":"نادي الكتاب",
  "goal":"تقول رأيك في رواية، وتتفق على ميعاد مع نادي الكتاب.",
  "vocab":[["das Buch","الكتاب","محايد"],["der Roman","الرواية","مذكر"],["die Geschichte","القصة","مؤنث"],
   ["der Autor","المؤلف","مذكر"],["die Seite","الصفحة","مؤنث"],["das Kapitel","الفصل","محايد"],
   ["die Meinung","الرأي","مؤنث"],["die Bibliothek","المكتبة","مؤنث"],["das Ende","النهاية","محايد"],["der Leser","القارئ","مذكر"]],
  "grammar":{"t":"إبداء الرأي: Ich finde ... / Mir gefällt ...",
   "b":"Ich finde = أنا شايف إن. Mir gefällt = عاجبني. Vergleich: ... als = أكتر من.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich finde das Ende sehr gut.","أنا شايف النهاية حلوة جدًا."],
     ["Mir gefällt der Anfang nicht.","أنا مش عاجبني البداية."],["Das Buch ist spannender als der Film.","الكتاب مشوّق أكتر من الفيلم."]]}},
  "dialog":{"t":"قبل اجتماع النادي","lines":[["Ahmed","Hast du den Roman für Donnerstag gelesen?","قريت الرواية بتاعة الخميس؟"],
   ["Sara","Ja, bis Kapitel zwölf. Was denkst du über das Ende?","أيوه، لحد الفصل ١٢. رأيك في النهاية إيه؟"],
   ["Ahmed","Ich finde es zu schnell, aber die Geschichte ist stark.","أنا شايفها سريعة زيادة، بس القصة قوية."],
   ["Sara","Mir gefällt der Autor sehr. Er schreibt einfach.","أنا عاجبني المؤلف جدًا. بيكتب بسيط."],
   ["Ahmed","Treffen wir uns Donnerstag in der Bibliothek?","نتقابل الخميس في المكتبة؟"],
   ["Sara","Ja, um sieben. Ich bringe die Fragen mit.","أيوه، الساعة ٧. وهجيب الأسئلة معايا."]]},
  "ex":[{"k":"mcq","q":"سارة قريت لحد فين؟","o":["bis Kapitel zwölf","bis Kapitel zehn","bis zum Ende","bis Seite zwölf"],"a":0},
   {"k":"fill","q":"Mir ___ der Autor sehr.","a":"gefällt","hint":"عاجبني"},
   {"k":"fill","q":"Das Buch ist ___ als der Film.","a":"spannender","hint":"أكتر تشويق"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["finde","Ich","Ende","das","gut"],"a":"Ich finde das Ende gut"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wir treffen uns in der Bibliothek."}],
  "speak":"Ich finde das Ende zu schnell, aber die Geschichte ist stark."},

 {"id":"hob-5","level":"HOB","n":5,"de":"Kino und Theater","ar":"سينما ومسرح",
  "goal":"تسأل عن ميعاد الفيلم وتشتري تذاكر وتعرف القاعة والكرسي.",
  "vocab":[["der Film","الفيلم","مذكر"],["das Kino","السينما","محايد"],["die Karte","التذكرة","مؤنث"],
   ["die Vorstellung","العرض","مؤنث"],["der Schauspieler","الممثل","مذكر"],["das Theater","المسرح","محايد"],
   ["die Reihe","الصف","مؤنث"],["der Platz","الكرسي","مذكر"],["die Komödie","الكوميديا","مؤنث"],["der Saal","القاعة","مذكر"]],
  "grammar":{"t":"التذاكر: Wann läuft ...? / Ich hätte gern zwei Karten",
   "b":"läuft = بيتعرض. Ich hätte gern = كنت عايز (أدب). Reihe und Platz = الصف والكرسي.",
   "table":{"h":["الجملة","معناها"],"r":[["Wann läuft der Film?","الفيلم بيتعرض إمتى؟"],
     ["Ich hätte gern zwei Karten für acht.","عايز تذكرتين للساعة ٨."],["Der Saal ist fast voll.","القاعة تقريبًا فل."]]}},
  "dialog":{"t":"في شباك السينما","lines":[["Ahmed","Wann läuft die Komödie heute Abend?","الكوميديا بتتعرض إمتى النهاردة بالليل؟"],
   ["Kasse","Um sieben und um neun Uhr fünfzehn.","الساعة ٧ والساعة ٩ وربع."],
   ["Ahmed","Zwei Karten für neun Uhr fünfzehn, bitte.","تذكرتين للساعة ٩ وربع لو سمحت."],
   ["Kasse","Reihe acht, Plätze zwölf und dreizehn.","صف ٨، كراسي ١٢ و١٣."],
   ["Ahmed","Ist der Film auf Deutsch?","الفيلم بالألماني؟"],
   ["Kasse","Ja, ohne Untertitel.","أيوه، من غير ترجمة."]]},
  "ex":[{"k":"mcq","q":"أحمد خد تذاكر للساعة كام؟","o":["neun Uhr fünfzehn","sieben Uhr","acht Uhr","neun Uhr"],"a":0},
   {"k":"fill","q":"Zwei Karten für neun Uhr ___, bitte.","a":"fünfzehn","hint":"ربع"},
   {"k":"fill","q":"Der ___ ist fast voll.","a":"Saal","hint":"القاعة"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["läuft","Wann","Film","der"],"a":"Wann läuft der Film"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ist der Film auf Deutsch?"}],
  "speak":"Ich hätte gern zwei Karten für neun Uhr fünfzehn, bitte."},

 {"id":"hob-6","level":"HOB","n":6,"de":"Wandern in den Bergen","ar":"المشي في الجبل",
  "goal":"تخطط لطلعة جبل: مدة الطريق، مكان الراحة، اللبس والجو.",
  "vocab":[["die Wanderung","الطلعة/المشوار","مؤنث"],["der Berg","الجبل","مذكر"],["der Weg","الطريق","مذكر"],
   ["die Schuhe","الجزمة","مؤنث"],["der Rucksack","الشنطة","مذكر"],["die Hütte","الكوخ","مؤنث"],
   ["das Wetter","الجو","محايد"],["der Gipfel","القمة","مذكر"],["die Karte","الخريطة","مؤنث"],["die Pause","الراحة","مؤنث"]],
  "grammar":{"t":"الطلعة: bis zur Hütte / man sollte",
   "b":"bis = لحد. man sollte = المفروض/لازم. dauern = بياخد وقت.",
   "table":{"h":["الجملة","معناها"],"r":[["Wir wandern bis zur Hütte.","هنمشي لحد الكوخ."],
     ["Der Weg dauert drei Stunden.","الطريق ٣ ساعات."],["Man sollte feste Schuhe tragen.","لازم تلبس جزمة ثابتة."]]}},
  "dialog":{"t":"قبل الطلعة","lines":[["Ahmed","Wie lang ist die Wanderung?","الطلعة قد إيه؟"],
   ["Freund","Bis zum Gipfel etwa drei Stunden.","للقمة حوالي ٣ ساعات."],
   ["Ahmed","Und wo machen wir Pause?","ونرتاح فين؟"],
   ["Freund","An der Hütte, dort gibt es Suppe und Wasser.","عند الكوخ، فيه شوربة ومياه."],
   ["Ahmed","Wie ist das Wetter morgen?","الجو بكرة إيه؟"],
   ["Freund","Sonnig, aber nimm eine Jacke mit.","شمس، بس هات جاكيت معاك."]]},
  "ex":[{"k":"mcq","q":"الطريق للقمة قد إيه؟","o":["etwa drei Stunden","eine Stunde","fünf Stunden","dreißig Minuten"],"a":0},
   {"k":"fill","q":"Man sollte feste ___ tragen.","a":"Schuhe","hint":"جزم"},
   {"k":"fill","q":"Wir machen Pause an der ___.","a":"Hütte","hint":"الكوخ"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Das","morgen","Wetter","gut"],"a":"Das Wetter ist morgen gut"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Weg dauert drei Stunden."}],
  "speak":"Die Wanderung bis zum Gipfel dauert etwa drei Stunden."},

 {"id":"hob-7","level":"HOB","n":7,"de":"Garten und Pflanzen","ar":"البستنة والنباتات",
  "goal":"تتكلم عن نبات عندك تعبان، وتسأل عن الري والتسميد والمكان.",
  "vocab":[["der Garten","الجنينة","مذكر"],["die Pflanze","النبات","مؤنث"],["die Blume","الوردة","مؤنث"],
   ["der Baum","الشجرة","مذكر"],["die Erde","التربة","مؤنث"],["das Wasser","المياه","محايد"],
   ["der Topf","الأصيص","مذكر"],["der Samen","البذرة","مذكر"],["der Balkon","البلكونة","مذكر"],["die Ernte","الحصاد","مؤنث"]],
  "grammar":{"t":"النباتات: gießen / wachsen / brauchen",
   "b":"gießen = يسقي. wachsen = ينمو. brauchen = يحتاج. zweimal pro Woche = مرتين في الأسبوع.",
   "table":{"h":["الجملة","معناها"],"r":[["Die Pflanzen brauchen viel Wasser.","النباتات محتاجة مياه كتير."],
     ["Ich gieße die Blumen jeden Abend.","باسقي الورد كل مسا."],["Der Baum wächst sehr schnell.","الشجرة بتنمو بسرعة جدًا."]]}},
  "dialog":{"t":"على البلكونة","lines":[["Ahmed","Meine Pflanze auf dem Balkon wird gelb.","نباتي على البلكونة بيصفر."],
   ["Nachbarin","Wie oft gießt du sie?","بتسقيها قد إيه؟"],
   ["Ahmed","Jeden Tag, vielleicht zu viel.","كل يوم، يمكن كتير زيادة."],
   ["Nachbarin","Dann gieße nur zweimal pro Woche und stell sie in die Sonne.","يبقى اسقيها مرتين في الأسبوع بس وحطها في الشمس."],
   ["Ahmed","Und braucht sie neue Erde?","ومحتاجة تربة جديدة؟"],
   ["Nachbarin","Ja, im Frühling, mit einem größeren Topf.","أيوه، في الربيع، مع أصيص أكبر."]]},
  "ex":[{"k":"mcq","q":"النبات بيصفر ليه؟","o":["zu viel Wasser","zu wenig Sonne","keine Erde","zu viel Wind"],"a":0},
   {"k":"fill","q":"Ich ___ die Blumen jeden Abend.","a":"gieße","hint":"باسقي"},
   {"k":"fill","q":"Der Baum ___ schnell.","a":"wächst","hint":"بينمو"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["brauchen","Die","Wasser","Pflanzen"],"a":"Die Pflanzen brauchen Wasser"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Gieße nur zweimal pro Woche."}],
  "speak":"Meine Pflanze wird gelb, ich gieße sie vielleicht zu viel."},

 {"id":"hob-8","level":"HOB","n":8,"de":"Nähen und Basteln","ar":"خياطة وأشغال يد",
  "goal":"تصلّح حاجة في هدومك وتطلب أدوات وتفهم الخطوات.",
  "vocab":[["die Nadel","الإبرة","مؤنث"],["der Faden","الخيط","مذكر"],["der Stoff","القماش","مذكر"],
   ["die Maschine","الماكينة","مؤنث"],["die Schere","المقص","مؤنث"],["der Knopf","الزرار","مذكر"],
   ["das Kleid","الفستان","محايد"],["die Naht","الخياطة/الدرزة","مؤنث"],["das Werkzeug","العدة","محايد"],["die Anleitung","الشرح/التعليمات","مؤنث"]],
  "grammar":{"t":"الإصلاح: annähen / aus + المادة",
   "b":"annähen = يخيط على. aus Baumwolle = من قطن. zu kurz = قصير أكتر من اللازم.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich nähe einen Knopf an.","بخيّط زرار."],
     ["Das Kleid ist aus Baumwolle.","الفستان من قطن."],["Hast du eine Schere für mich?","معاك مقص ليا؟"]]}},
  "dialog":{"t":"بنجصلّح قميص","lines":[["Ahmed","Kannst du mir helfen? Mein Hemd hat ein Loch.","تقدر تساعدني؟ قميصي فيه خرم."],
   ["Freundin","Klar. Hast du Nadel und Faden?","أكيد. معاك إبرة وخيط؟"],
   ["Ahmed","Ja, aber der Faden ist zu kurz.","أيوه، بس الخيط قصير."],
   ["Freundin","Nimm diesen hier. Und schneide den Stoff gerade.","خد ده. وقص القماش على طول."],
   ["Ahmed","Wie lange dauert das?","هياخد وقت قد إيه؟"],
   ["Freundin","Zehn Minuten, dann ist die Naht fertig.","١٠ دقايق وتكون الدرزة خلصت."]]},
  "ex":[{"k":"mcq","q":"إيه مشكلة القميص؟","o":["ein Loch","ein Knopf fehlt","die Farbe","die Größe"],"a":0},
   {"k":"fill","q":"Mein Hemd hat ein ___.","a":"Loch","hint":"خرم"},
   {"k":"fill","q":"Das Kleid ist aus ___.","a":"Baumwolle","hint":"قطن"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Nadel","Hast","Faden","du","und"],"a":"Hast du Nadel und Faden"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Zehn Minuten, dann ist die Naht fertig."}],
  "speak":"Mein Hemd hat ein Loch. Kannst du mir helfen?"},

 {"id":"hob-9","level":"HOB","n":9,"de":"Tanzen","ar":"الرقص",
  "goal":"تتكلم عن كورس رقص: نوع الرقص، الميعاد، وهل محتاج شريك.",
  "vocab":[["der Tanz","الرقصة","مذكر"],["der Kurs","الكورس","مذكر"],["die Musik","الموسيقى","مؤنث"],
   ["der Schritt","الخطوة","مذكر"],["der Partner","الشريك","مذكر"],["das Paar","الجوز","محايد"],
   ["der Saal","القاعة","مذكر"],["die Stunde","الحصة","مؤنث"],["der Rhythmus","الإيقاع","مذكر"],["die Übung","التمرين","مؤنث"]],
  "grammar":{"t":"الرقص: zusammen / seit / gut in",
   "b":"zusammen = مع بعض. seit einem Jahr = بقالي سنة. gut in = شاطر في.",
   "table":{"h":["الجملة","معناها"],"r":[["Wir tanzen seit einem Jahr zusammen.","بقالنا سنة بنرقص مع بعض."],
     ["Der Schritt ist nicht schwer.","الخطوة مش صعبة."],["Ich bin nicht gut im Tango.","أنا مش شاطر في التانجو."]]}},
  "dialog":{"t":"قبل الكورس","lines":[["Ahmed","Ich fange nächste Woche einen Tanzkurs an.","هبدأ كورس رقص الأسبوع الجاي."],
   ["Sara","Welchen Tanz lernst du?","بتتعلم رقص إيه؟"],
   ["Ahmed","Salsa, jeden Mittwoch eine Stunde.","سالسا، كل أربع حصة ساعة."],
   ["Sara","Braucht man einen Partner?","محتاج شريك؟"],
   ["Ahmed","Nein, man kann auch allein kommen.","لأ، ممكن تيجي لوحدك كمان."],
   ["Sara","Dann komme ich mit, ich möchte auch tanzen.","يبقى هاجي معاك، أنا كمان عايزة أرقص."]]},
  "ex":[{"k":"mcq","q":"أحمد بيتعلم رقص إيه؟","o":["Salsa","Tango","Walzer","Hip-Hop"],"a":0},
   {"k":"fill","q":"Der ___ ist nicht schwer.","a":"Schritt","hint":"الخطوة"},
   {"k":"fill","q":"Wir tanzen seit einem Jahr ___.","a":"zusammen","hint":"مع بعض"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["einen","Ich","Tanzkurs","fange","an"],"a":"Ich fange einen Tanzkurs an"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Man kann auch allein kommen."}],
  "speak":"Ich fange nächste Woche einen Tanzkurs an, jeden Mittwoch eine Stunde."},

 {"id":"hob-10","level":"HOB","n":10,"de":"Museum und Ausstellung","ar":"متحف ومعرض",
  "goal":"تسأل عن مواعيد المتحف وسعر الدخول والجولة الإرشادية.",
  "vocab":[["das Museum","المتحف","محايد"],["die Ausstellung","المعرض","مؤنث"],["das Ticket","التذكرة","محايد"],
   ["der Eingang","المدخل","مذكر"],["das Werk","العمل الفني","محايد"],["der Künstler","الفنان","مذكر"],
   ["die Führung","الجولة الإرشادية","مؤنث"],["der Saal","القاعة","مذكر"],["das Schild","اللافتة","محايد"],["der Katalog","الكتالوج","مذكر"]],
  "grammar":{"t":"المتحف: geöffnet / Eintritt / dauert",
   "b":"geöffnet = فاتح. geschlossen = مقفول. Eintritt = الدخول. täglich = كل يوم.",
   "table":{"h":["الجملة","معناها"],"r":[["Das Museum ist bis achtzehn Uhr geöffnet.","المتحف فاتح لحد ٦."],
     ["Der Eintritt kostet zwölf Euro.","الدخول بـ١٢ يورو."],["Die Führung beginnt um elf.","الجولة بتبدأ الساعة ١١."]]}},
  "dialog":{"t":"على باب المتحف","lines":[["Ahmed","Wann ist das Museum geöffnet?","المتحف فاتح إمتى؟"],
   ["Kasse","Täglich von zehn bis achtzehn Uhr, montags geschlossen.","كل يوم من ١٠ لـ ٦، ومقفول الاثنين."],
   ["Ahmed","Was kostet der Eintritt?","الدخول بكام؟"],
   ["Kasse","Zwölf Euro, mit Führung achtzehn.","١٢ يورو، ومع الجولة ١٨."],
   ["Ahmed","Wann beginnt die Führung?","الجولة بتبدأ إمتى؟"],
   ["Kasse","Um elf, sie dauert eine Stunde.","الساعة ١١، وبتاخد ساعة."]]},
  "ex":[{"k":"mcq","q":"المتحف مقفول يوم إيه؟","o":["montags","sonntags","freitags","dienstags"],"a":0},
   {"k":"fill","q":"Der ___ kostet zwölf Euro.","a":"Eintritt","hint":"الدخول"},
   {"k":"fill","q":"Die Führung ___ eine Stunde.","a":"dauert","hint":"بتاخد (وقت)"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Das","geöffnet","Museum"],"a":"Das Museum ist geöffnet"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Führung beginnt um elf."}],
  "speak":"Wann ist das Museum geöffnet und was kostet der Eintritt?"},
]

TRACKS.append({"id":"hob","name":"ألماني الهوايات والفنون","desc":"موسيقى، رسم، تصوير، كتب، سينما، جبل، بستنة، خياطة، رقص ومتاحف","lessons":HOB_LESSONS})
# Weg — مسار المحادثة المتقدمة (ADV) — v4.0
ADV_LESSONS = [
 {"id":"adv-1","level":"ADV","n":1,"de":"Die eigene Meinung sagen","ar":"إبداء الرأي",
  "goal":"تقول رأيك في شغل بجملة واضحة وتدعمه بسبب ومثال.",
  "vocab":[["die Meinung","الرأي","مؤنث"],["das Argument","الحجة","محايد"],["der Standpunkt","وجهة النظر","مذكر"],
   ["der Vorteil","الميزة","مذكر"],["der Nachteil","العيب","مذكر"],["der Grund","السبب","مذكر"],
   ["das Beispiel","المثال","محايد"],["die Diskussion","المناقشة","مؤنث"],["die Zustimmung","الموافقة","مؤنث"],["der Zweifel","الشك","مذكر"]],
  "grammar":{"t":"إبداء الرأي: Meiner Meinung nach / Ich sehe das anders",
   "b":"Meiner Meinung nach = في رأيي. Ich sehe das anders = أنا شايف غير كده. zustimmen = يوافق.",
   "table":{"h":["الجملة","معناها"],"r":[["Meiner Meinung nach ist das zu teuer.","في رأيي ده غالي زيادة."],
     ["Ich sehe das anders.","أنا شايف غير كده."],["Da stimme ich Ihnen zu.","أنا متفق مع حضرتك."]]}},
  "dialog":{"t":"في اجتماع مع المدير","lines":[["Ahmed","Meiner Meinung nach sollten wir das Projekt später starten.","في رأيي نبدأ المشروع بعدين."],
   ["Chef","Warum?","ليه؟"],
   ["Ahmed","Weil das Team noch nicht fertig ist und die Zeit zu kurz ist.","لأن الفريق لسه مش جاهز والوقت قصير."],
   ["Chef","Ich sehe das anders. Der Kunde wartet schon.","أنا شايف غير كده. العميل مستني."],
   ["Ahmed","Da haben Sie recht, aber ein schlechter Start kostet mehr.","معاك حق، بس بداية وحشة بتكلف أكتر."],
   ["Chef","Guter Punkt, dann sprechen wir morgen darüber.","نقطة كويسة، يبقى نتكلم بكرة."]]},
  "ex":[{"k":"mcq","q":"أحمد شايف إيه؟","o":["dass sie später starten sollten","dass sie früher starten sollten","dass das Projekt zu teuer ist","dass der Kunde warten kann"],"a":0},
   {"k":"fill","q":"Meiner ___ nach ist das zu teuer.","a":"Meinung","hint":"رأي"},
   {"k":"fill","q":"Da stimme ich Ihnen ___.","a":"zu","hint":"متفق"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["sehe","Ich","anders","das"],"a":"Ich sehe das anders"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Da haben Sie recht."}],
  "speak":"Meiner Meinung nach sollten wir das Projekt später starten."},

 {"id":"adv-2","level":"ADV","n":2,"de":"Höflich widersprechen","ar":"الاعتراض بأدب",
  "goal":"تعترض على زميل من غير ما تزعّله، وتقترح حل وسط.",
  "vocab":[["der Widerspruch","الاعتراض","مذكر"],["das Missverständnis","سوء الفهم","محايد"],["die Sicht","الرؤية","مؤنث"],
   ["der Einwand","التحفظ","مذكر"],["die Kritik","النقد","مؤنث"],["die Lösung","الحل","مؤنث"],
   ["der Kompromiss","الحل الوسط","مذكر"],["die Rücksicht","المراعاة","مؤنث"],["das Gespräch","الكلام/المحادثة","محايد"],["der Ton","النبرة","مذكر"]],
  "grammar":{"t":"الاعتراض بأدب: Ich verstehe ... aber / anderer Meinung",
   "b":"ابدأ بالاعتراف بوجهة نظره (Ich verstehe deinen Punkt)، وبعدها اعترض بـ aber.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich verstehe Ihren Punkt, aber ich sehe es anders.","فاهم وجهة نظرك، بس أنا شايف غير كده."],
     ["Da bin ich anderer Meinung.","أنا رأيي مختلف."],["Vielleicht können wir einen Kompromiss finden.","يمكن نلاقي حل وسط."]]}},
  "dialog":{"t":"نقاش على التصميم","lines":[["Sara","Wir müssen das Design ändern, es ist zu dunkel.","لازم نغيّر التصميم، ضلمة زيادة."],
   ["Ahmed","Ich verstehe deinen Punkt, aber die Kunden mögen das dunkle Design.","فاهمة وجهة نظرك، بس العملاء بيحبوا التصميم الغامق."],
   ["Sara","Trotzdem wirken die Farben traurig.","برضه الألوان طالعة حزينة."],
   ["Ahmed","Da bin ich anderer Meinung. Die Farben sind ruhig, nicht traurig.","أنا رأيي مختلف. الألوان هادية مش حزينة."],
   ["Sara","Vielleicht können wir einen Kompromiss finden?","يمكن نلاقي حل وسط؟"],
   ["Ahmed","Ja, wir testen beide Versionen mit zehn Nutzern.","أيوه، نجرب النسختين مع ١٠ مستخدمين."]]},
  "ex":[{"k":"mcq","q":"سارة عايزة تغيّر إيه؟","o":["das Design","den Text","den Preis","die Schrift"],"a":0},
   {"k":"fill","q":"Da bin ich anderer ___.","a":"Meinung","hint":"رأي"},
   {"k":"fill","q":"Vielleicht finden wir einen ___.","a":"Kompromiss","hint":"حل وسط"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["verstehe","Ich","Punkt","deinen"],"a":"Ich verstehe deinen Punkt"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wir testen beide Versionen."}],
  "speak":"Ich verstehe deinen Punkt, aber ich sehe es anders."},

 {"id":"adv-3","level":"ADV","n":3,"de":"Im Meeting unterbrechen","ar":"المقاطعة في الاجتماع",
  "goal":"تاخد الكلام في اجتماع بشكل مؤدب وتضيف نقطة مهمة.",
  "vocab":[["die Besprechung","الاجتماع","مؤنث"],["der Punkt","النقطة","مذكر"],["die Tagesordnung","جدول الأعمال","مؤنث"],
   ["der Beitrag","المداخلة","مذكر"],["die Frage","السؤال","مؤنث"],["die Zeit","الوقت","مؤنث"],
   ["das Protokoll","المحضر","محايد"],["der Vorschlag","الاقتراح","مذكر"],["die Entscheidung","القرار","مؤنث"],["die Runde","الجولة","مؤنث"]],
  "grammar":{"t":"المقاطعة المؤدبة: Darf ich kurz etwas dazu sagen?",
   "b":"dazu sagen = يضيف على الموضوع. einig sein = متفقين. Entscheidung = قرار.",
   "table":{"h":["الجملة","معناها"],"r":[["Darf ich kurz etwas dazu sagen?","ممكن أقول حاجة سريعة عن ده؟"],
     ["Können wir das später klären?","نقدر نحلها بعدين؟"],["Wir sind uns noch nicht einig.","إحنا لسه مش متفقين."]]}},
  "dialog":{"t":"في اجتماع","lines":[["Chef","Der nächste Punkt ist das Budget.","النقطة اللي بعدها هي الميزانية."],
   ["Ahmed","Darf ich kurz etwas dazu sagen?","ممكن أقول حاجة سريعة؟"],
   ["Chef","Ja, bitte.","أيوه، اتفضل."],
   ["Ahmed","Das Budget deckt die Tests nicht. Wir brauchen zwanzig Prozent mehr.","الميزانية مش مغطية الاختبارات. محتاجين ٢٠٪ زيادة."],
   ["Chef","Das ist ein wichtiger Punkt, aber heute entscheiden wir nicht.","دي نقطة مهمة، بس النهاردة مش هنقرر."],
   ["Ahmed","Verstanden, dann schicke ich die Zahlen bis morgen.","فهمت، يبقى هبعت الأرقام بكرة."]]},
  "ex":[{"k":"mcq","q":"أحمد محتاج كام زيادة؟","o":["zwanzig Prozent","zehn Prozent","zwei Prozent","fünfzig Prozent"],"a":0},
   {"k":"fill","q":"Darf ich kurz etwas dazu ___?","a":"sagen","hint":"أقول"},
   {"k":"fill","q":"Wir sind uns noch nicht ___.","a":"einig","hint":"متفقين"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Der","nächste","Punkt","ist","das","Budget"],"a":"Der nächste Punkt ist das Budget"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Dann schicke ich die Zahlen bis morgen."}],
  "speak":"Darf ich kurz etwas dazu sagen? Das Budget deckt die Tests nicht."},

 {"id":"adv-4","level":"ADV","n":4,"de":"Verhandeln","ar":"التفاوض",
  "goal":"تفاوض على سعر وخصم ومدة تسليم وتقفل على عرض.",
  "vocab":[["das Angebot","العرض","محايد"],["der Rabatt","الخصم","مذكر"],["die Bedingung","الشرط","مؤنث"],
   ["die Frist","المدة","مؤنث"],["der Preis","السعر","مذكر"],["die Menge","الكمية","مؤنث"],
   ["die Lieferung","التسليم","مؤنث"],["der Vertrag","العقد","مذكر"],["die Alternative","البديل","مؤنث"],["der Spielraum","مجال التفاوض","مذكر"]],
  "grammar":{"t":"التفاوض: Wenn Sie ..., dann können wir ...",
   "b":"Wenn ... dann = لو ... يبقى. Spielraum = مساحة للتغيير في السعر.",
   "table":{"h":["الجملة","معناها"],"r":[["Wenn Sie hundert Stück nehmen, geben wir zehn Prozent Rabatt.","لو خدت ١٠٠ قطعة، نعمل خصم ١٠٪."],
     ["Das ist unser letztes Angebot.","ده آخر عرض عندنا."],["Da ist kein Spielraum mehr.","مفيش مجال للتفاوض أكتر."]]}},
  "dialog":{"t":"تفاوض على توريد","lines":[["Ahmed","Ihr Angebot ist zu hoch. Können Sie etwas machen?","عرضكم عالي. تقدروا تعملوا حاجة؟"],
   ["Verkäufer","Bei hundert Stück geben wir zehn Prozent Rabatt.","عند ١٠٠ قطعة نعمل خصم ١٠٪."],
   ["Ahmed","Und wenn wir zweihundert nehmen?","ولو خدنا ٢٠٠؟"],
   ["Verkäufer","Dann fünfzehn Prozent, aber die Lieferung dauert zwei Wochen.","يبقى ١٥٪، بس التسليم بياخد أسبوعين."],
   ["Ahmed","Das ist okay, wenn die Qualität gleich bleibt.","ده تمام، لو الجودة زي ما هي."],
   ["Verkäufer","Garantiert. Ich schicke den Vertrag heute.","مضمون. هبعت العقد النهاردة."]]},
  "ex":[{"k":"mcq","q":"الخصم لو خد ٢٠٠ قطعة كام؟","o":["fünfzehn Prozent","zehn Prozent","zwanzig Prozent","fünf Prozent"],"a":0},
   {"k":"fill","q":"Wenn Sie hundert Stück ___, geben wir Rabatt.","a":"nehmen","hint":"تاخد"},
   {"k":"fill","q":"Ich schicke den ___ heute.","a":"Vertrag","hint":"العقد"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Angebot","Ihr","zu","hoch"],"a":"Ihr Angebot ist zu hoch"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Da ist kein Spielraum mehr."}],
  "speak":"Wenn wir zweihundert Stück nehmen, können Sie dann fünfzehn Prozent Rabatt geben?"},

 {"id":"adv-5","level":"ADV","n":5,"de":"Sich entschuldigen und begründen","ar":"الاعتذار والتبرير",
  "goal":"تعتذر عن تأخير أو غلط، تقول السبب، وتقول إيه اللي هتعمله.",
  "vocab":[["die Entschuldigung","الاعتذار","مؤنث"],["der Grund","السبب","مذكر"],["der Fehler","الغلط","مذكر"],
   ["die Verzögerung","التأخير","مؤنث"],["die Ursache","السبب الجذري","مؤنث"],["die Lösung","الحل","مؤنث"],
   ["die Nachricht","الرسالة","مؤنث"],["die Verantwortung","المسؤولية","مؤنث"],["der Termin","الميعاد","مذكر"],["die Folge","النتيجة","مؤنث"]],
  "grammar":{"t":"الاعتذار: Es tut mir leid, dass ... / wegen",
   "b":"Es tut mir leid, dass = أنا آسف إن. wegen + السبب = بسبب. Verantwortung übernehmen = يتحمل المسؤولية.",
   "table":{"h":["الجملة","معناها"],"r":[["Es tut mir leid, dass die Datei fehlt.","أنا آسف إن الملف ناقص."],
     ["Wegen eines Fehlers im System hat es länger gedauert.","بسبب خطأ في النظام خد وقت أطول."],["Ich übernehme die Verantwortung.","أنا هتحمل المسؤولية."]]}},
  "dialog":{"t":"مكالمة مع عميل","lines":[["Kunde","Wo bleibt die Lieferung? Der Termin war Montag.","التسليم فين؟ الميعاد كان الاتنين."],
   ["Ahmed","Es tut mir leid, dass die Lieferung fehlt.","أنا آسف إن التسليم اتأخر."],
   ["Kunde","Was ist passiert?","حصل إيه؟"],
   ["Ahmed","Wegen eines Fehlers im System hat es länger gedauert.","بسبب خطأ في النظام خد وقت أطول."],
   ["Kunde","Und wann kommt sie jetzt?","وهتيجي إمتى دلوقتي؟"],
   ["Ahmed","Morgen früh, ich übernehme die Verantwortung und melde mich um acht.","بكرة الصبح، وأنا هتحمل المسؤولية وهكلمك الساعة ٨."]]},
  "ex":[{"k":"mcq","q":"الغلط كان فين؟","o":["im System","beim Kunden","in der Lieferung","im Vertrag"],"a":0},
   {"k":"fill","q":"Es tut mir leid, ___ die Lieferung fehlt.","a":"dass","hint":"إن"},
   {"k":"fill","q":"Ich übernehme die ___.","a":"Verantwortung","hint":"المسؤولية"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["kommt","Wann","sie","jetzt"],"a":"Wann kommt sie jetzt"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich melde mich um acht."}],
  "speak":"Es tut mir leid, dass die Lieferung fehlt. Wegen eines Fehlers im System hat es länger gedauert."},

 {"id":"adv-6","level":"ADV","n":6,"de":"Eine schriftliche Beschwerde","ar":"شكوى مكتوبة رسمية",
  "goal":"تكتب شكوى رسمية قصيرة: المشكلة، الطلب، والمدة.",
  "vocab":[["die Beschwerde","الشكوى","مؤنث"],["der Brief","الخطاب","مذكر"],["der Empfänger","المستلم","مذكر"],
   ["die Frist","المدة","مؤنث"],["die Rückerstattung","رد المبلغ","مؤنث"],["der Mangel","العيب","مذكر"],
   ["die Forderung","المطلب","مؤنث"],["der Anhang","المرفق","مذكر"],["die Bestellnummer","رقم الطلب","مؤنث"],["die Antwort","الرد","مؤنث"]],
  "grammar":{"t":"الأسلوب الرسمي: Sehr geehrte / Ich fordere Sie auf",
   "b":"Sehr geehrte Damen und Herren = السادة المحترمين. fordern = يطالب. innerhalb von = خلال.",
   "table":{"h":["الجملة","معناها"],"r":[["Sehr geehrte Damen und Herren,","السادة المحترمين،"],
     ["Ich fordere Sie auf, den Betrag zu erstatten.","أطالبكم برد المبلغ."],["Ich erwarte eine Antwort bis Freitag.","متوقع رد لحد الجمعة."]]}},
  "dialog":{"t":"بيكتب شكوى","lines":[["Ahmed","Ich schreibe eine Beschwerde an den Shop.","هكتب شكوى للمتجر."],
   ["Sara","Was ist das Problem?","المشكلة إيه؟"],
   ["Ahmed","Der Artikel ist beschädigt angekommen.","المنتج وصل بايظ."],
   ["Sara","Hast du die Bestellnummer?","معاك رقم الطلب؟"],
   ["Ahmed","Ja, und ein Foto als Anhang.","أيوه، وصورة كمرفق."],
   ["Sara","Dann schreib: Ich fordere eine Rückerstattung innerhalb von vierzehn Tagen.","يبقى اكتب: أطالب برد المبلغ خلال ١٤ يوم."]]},
  "ex":[{"k":"mcq","q":"المشكلة إيه؟","o":["Der Artikel ist beschädigt","Die Lieferung ist zu spät","Die Farbe ist falsch","Die Größe passt nicht"],"a":0},
   {"k":"fill","q":"Ich fordere eine ___ innerhalb von vierzehn Tagen.","a":"Rückerstattung","hint":"رد المبلغ"},
   {"k":"fill","q":"Sehr geehrte Damen und ___,","a":"Herren","hint":"السادة"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Der","beschädigt","Artikel","angekommen"],"a":"Der Artikel ist beschädigt angekommen"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich erwarte eine Antwort bis Freitag."}],
  "speak":"Sehr geehrte Damen und Herren, ich fordere eine Rückerstattung."},

 {"id":"adv-7","level":"ADV","n":7,"de":"Das Vorstellungsgespräch","ar":"مقابلة العمل",
  "goal":"تعرف نفسك في مقابلة، تتكلم عن خبرتك وقوتك وتجاوب على الأسئلة الصعبة.",
  "vocab":[["das Vorstellungsgespräch","مقابلة العمل","محايد"],["die Erfahrung","الخبرة","مؤنث"],["die Stärke","القوة","مؤنث"],
   ["die Schwäche","الضعف","مؤنث"],["die Aufgabe","المهمة","مؤنث"],["das Unternehmen","الشركة","محايد"],
   ["die Stelle","الوظيفة","مؤنث"],["die Verantwortung","المسؤولية","مؤنث"],["das Gehalt","المرتب","محايد"],["die Frage","السؤال","مؤنث"]],
  "grammar":{"t":"في المقابلة: Ich habe ... Jahre Erfahrung / Meine Stärke ist",
   "b":"Erfahrung in = خبرة في. Stärke/Schwäche = قوة/ضعف. Wo sehen Sie sich = شايف نفسك فين.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich habe fünf Jahre Erfahrung in diesem Bereich.","عندي ٥ سنين خبرة في المجال ده."],
     ["Meine Stärke ist die klare Kommunikation.","قوتي هي التواصل الواضح."],["Wo sehen Sie sich in fünf Jahren?","شايف نفسك فين بعد ٥ سنين؟"]]}},
  "dialog":{"t":"في المقابلة","lines":[["Personalchefin","Erzählen Sie etwas über sich.","احكيلي عن نفسك."],
   ["Ahmed","Ich habe fünf Jahre Erfahrung als Entwickler und arbeite gern im Team.","عندي ٥ سنين خبرة كمطوّر وبحب الشغل في فريق."],
   ["Personalchefin","Was ist Ihre größte Schwäche?","أكبر ضعف عندك إيه؟"],
   ["Ahmed","Ich plane manchmal zu viel, deshalb arbeite ich jetzt mit klaren Fristen.","ساعات بخطط أكتر من اللازم، عشان كده بشتغل بمهل واضحة."],
   ["Personalchefin","Und warum wollen Sie zu uns?","وليه عايز تيجي عندنا؟"],
   ["Ahmed","Weil Ihre Produkte echte Probleme lösen und ich Verantwortung übernehmen möchte.","لأن منتجاتكم بتحل مشاكل حقيقية وعايز أتحمل مسؤولية."]]},
  "ex":[{"k":"mcq","q":"أحمد عنده كام سنة خبرة؟","o":["fünf Jahre","drei Jahre","zehn Jahre","zwei Jahre"],"a":0},
   {"k":"fill","q":"Meine ___ ist die klare Kommunikation.","a":"Stärke","hint":"قوة"},
   {"k":"fill","q":"Ich arbeite gern im ___.","a":"Team","hint":"فريق"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Sie","Wo","sich","sehen","in","fünf","Jahren"],"a":"Wo sehen Sie sich in fünf Jahren"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich möchte Verantwortung übernehmen."}],
  "speak":"Ich habe fünf Jahre Erfahrung und arbeite gern im Team."},

 {"id":"adv-8","level":"ADV","n":8,"de":"Konflikt mit einer Kollegin","ar":"خلاف مع زميلة",
  "goal":"تفتح موضوع حساس مع زميل بهدوء وتوصل لاتفاق واضح.",
  "vocab":[["der Konflikt","الخلاف","مذكر"],["die Kollegin","الزميلة","مؤنث"],["die Kritik","النقد","مؤنث"],
   ["das Missverständnis","سوء الفهم","محايد"],["die Erwartung","التوقع","مؤنث"],["die Absprache","الاتفاق","مؤنث"],
   ["die Lösung","الحل","مؤنث"],["das Gespräch","الكلام","محايد"],["der Respekt","الاحترام","مذكر"],["die Rückmeldung","الملاحظات/الرد","مؤنث"]],
  "grammar":{"t":"حل الخلاف: Ich habe das Gefühl, dass ... / unter vier Augen",
   "b":"das Gefühl haben = حاسس. unter vier Augen = على انفراد. Absprache = اتفاق واضح.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich habe das Gefühl, dass wir aneinander vorbeireden.","حاسس إننا مش بنفهم بعض."],
     ["Können wir kurz unter vier Augen sprechen?","ممكن نتكلم شوية على انفراد؟"],["Was erwarten Sie von mir?","متوقع مني إيه؟"]]}},
  "dialog":{"t":"على انفراد","lines":[["Ahmed","Hast du fünf Minuten? Ich habe das Gefühl, dass wir aneinander vorbeireden.","عندك ٥ دقايق؟ حاسس إننا مش بنفهم بعض."],
   ["Kollegin","Ja, gern. Was ist das Problem?","أيوه، اتفضل. المشكلة إيه؟"],
   ["Ahmed","Bei der letzten Aufgabe habe ich deine Rückmeldung erst am Freitag bekommen.","في المهمة الأخيرة وصلتني ملاحظاتك يوم الجمعة بس."],
   ["Kollegin","Das tut mir leid, ich dachte, die Frist sei Montag.","أنا آسفة، كنت فاكرة الميعاد الاتنين."],
   ["Ahmed","Dann machen wir eine klare Absprache für das nächste Mal.","يبقى نعمل اتفاق واضح للمرة الجاية."],
   ["Kollegin","Einverstanden, ich schicke die Rückmeldung immer zwei Tage vorher.","موافقة، هبعت الملاحظات دايمًا قبلها بيومين."]]},
  "ex":[{"k":"mcq","q":"المشكلة كانت في إيه؟","o":["die Rückmeldung kam zu spät","die Aufgabe war falsch","die Frist war zu kurz","die Kollegin war krank"],"a":0},
   {"k":"fill","q":"Ich habe das Gefühl, dass wir aneinander ___.","a":"vorbeireden","hint":"مش بنفهم بعض"},
   {"k":"fill","q":"Machen wir eine klare ___.","a":"Absprache","hint":"اتفاق"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["wir","Können","kurz","sprechen"],"a":"Können wir kurz sprechen"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich schicke die Rückmeldung zwei Tage vorher."}],
  "speak":"Ich habe das Gefühl, dass wir aneinander vorbeireden. Können wir kurz sprechen?"},

 {"id":"adv-9","level":"ADV","n":9,"de":"Netzwerken","ar":"التواصل المهني",
  "goal":"تعرّف بنفسك في حدث شغل، تسأل عن شغل الطرف التاني، وتتبادلوا كروت.",
  "vocab":[["das Netzwerk","الشبكة المهنية","محايد"],["der Kontakt","التواصل","مذكر"],["die Veranstaltung","الحدث","مؤنث"],
   ["das Unternehmen","الشركة","محايد"],["die Visitenkarte","كارت العمل","مؤنث"],["das Interesse","الاهتمام","محايد"],
   ["der Austausch","التبادل","مذكر"],["die Empfehlung","التوصية","مؤنث"],["das Ziel","الهدف","محايد"],["der Eindruck","الانطباع","مذكر"]],
  "grammar":{"t":"التقديم: Darf ich mich vorstellen? / Ich arbeite bei",
   "b":"sich vorstellen = يقدّم نفسه. Woran arbeiten Sie? = بتشتغل على إيه؟ Kontakte tauschen = تبادل أرقام.",
   "table":{"h":["الجملة","معناها"],"r":[["Darf ich mich vorstellen? Ich bin Ahmed.","ممكن أعرّف نفسي؟ أنا أحمد."],
     ["Ich arbeite bei einer kleinen Firma in Berlin.","بشتغل في شركة صغيرة في برلين."],["Woran arbeiten Sie gerade?","بتشتغل على إيه دلوقتي؟"]]}},
  "dialog":{"t":"في حدث شغل","lines":[["Ahmed","Darf ich mich vorstellen? Ich bin Ahmed, Entwickler bei einer kleinen Firma.","ممكن أعرّف نفسي؟ أنا أحمد، مطوّر في شركة صغيرة."],
   ["Frau","Freut mich. Und was machen Sie genau?","تشرفنا. وبتعمل إيه بالظبط؟"],
   ["Ahmed","Wir bauen Apps für Sprachlernen. Und Sie?","بنعمل تطبيقات لتعليم اللغات. وحضرتك؟"],
   ["Frau","Ich leite ein Team für Produktdesign.","بترأس فريق لتصميم المنتجات."],
   ["Ahmed","Interessant. Woran arbeiten Sie gerade?","مثير للاهتمام. بتشتغلوا على إيه دلوقتي؟"],
   ["Frau","An einer neuen App. Wir sollten Kontakte tauschen.","على تطبيق جديد. لازم نتبادل أرقام بعض."]]},
  "ex":[{"k":"mcq","q":"الست بتشتغل إيه؟","o":["Teamleiterin für Produktdesign","Entwicklerin","Lehrerin","Verkäuferin"],"a":0},
   {"k":"fill","q":"Darf ich mich ___? Ich bin Ahmed.","a":"vorstellen","hint":"أعرّف نفسي"},
   {"k":"fill","q":"Wir sollten Kontakte ___.","a":"tauschen","hint":"نتبادل"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["arbeiten","Woran","Sie","gerade"],"a":"Woran arbeiten Sie gerade"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Freut mich, ich leite ein Team."}],
  "speak":"Darf ich mich vorstellen? Ich bin Ahmed und baue Apps für Sprachlernen."},

 {"id":"adv-10","level":"ADV","n":10,"de":"Ein schwieriges Telefonat","ar":"مكالمة صعبة",
  "goal":"تتعامل مع مكالمة خدمة عملاء: تشرح المشكلة وتفهم لو النت وحش وتطلب إعادة.",
  "vocab":[["das Telefonat","المكالمة","محايد"],["der Anruf","الاتصال","مذكر"],["die Verbindung","الخط/الاتصال","مؤنث"],
   ["der Rückruf","المعاودة","مذكر"],["die Warteschleife","الانتظار على الخط","مؤنث"],["die Auskunft","المعلومة","مؤنث"],
   ["die Bestätigung","التأكيد","مؤنث"],["die Nummer","الرقم","مؤنث"],["der Kunde","العميل","مذكر"],["das Problem","المشكلة","محايد"]],
  "grammar":{"t":"التليفون: Könnten Sie das wiederholen? / Ich verbinde Sie",
   "b":"verbinden = يوصل (بالقسم). wiederholen = يعيد. zurückrufen = يعاود الاتصال.",
   "table":{"h":["الجملة","معناها"],"r":[["Könnten Sie das bitte wiederholen?","ممكن تعيد لو سمحت؟"],
     ["Ich verbinde Sie mit der Technik.","هوّصلك بالقسم الفني."],["Ich rufe später zurück.","هتصل تاني بعدين."]]}},
  "dialog":{"t":"مكالمة خدمة عملاء","lines":[["Ahmed","Guten Tag, ich habe ein Problem mit meinem Vertrag.","نهارك سعيد، عندي مشكلة في العقد."],
   ["Service","Könnten Sie die Vertragsnummer nennen?","ممكن تقول رقم العقد؟"],
   ["Ahmed","Ja, die Nummer ist drei-vier-null-zwei.","أيوه، الرقم ٣٤٠٢."],
   ["Service","Danke. Ich verbinde Sie mit der Technik, bitte bleiben Sie in der Leitung.","شكرًا. هوّصلك بالقسم الفني، استنى على الخط لو سمحت."],
   ["Ahmed","Die Verbindung ist schlecht, könnten Sie das wiederholen?","الخط وحش، ممكن تعيد؟"],
   ["Service","Ich rufe Sie in zehn Minuten zurück.","هعاود الاتصال بك بعد ١٠ دقايق."]]},
  "ex":[{"k":"mcq","q":"الخدمة عملت إيه؟","o":["sie verbindet ihn mit der Technik","sie beendet das Gespräch","sie schickt eine E-Mail","sie gibt einen Rabatt"],"a":0},
   {"k":"fill","q":"Könnten Sie das bitte ___?","a":"wiederholen","hint":"تعيد"},
   {"k":"fill","q":"Ich rufe Sie in zehn Minuten ___.","a":"zurück","hint":"تاني (أعاود)"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Die","schlecht","Verbindung"],"a":"Die Verbindung ist schlecht"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Bitte bleiben Sie in der Leitung."}],
  "speak":"Die Verbindung ist schlecht, könnten Sie das bitte wiederholen?"},
]

TRACKS.append({"id":"adv","name":"ألماني المحادثة المتقدمة","desc":"رأي، اعتراض بأدب، اجتماعات، تفاوض، شكوى رسمية، مقابلات ومكالمات صعبة","lessons":ADV_LESSONS})
# Weg — مسار القانون والبيروقراطية (LAW) — v4.1
LAW_LESSONS = [
 {"id":"law-1","level":"LAW","n":1,"de":"Die Anmeldung","ar":"تسجيل العنوان",
  "goal":"تسجّل عنوانك في المصلحة وتجيب الأوراق الصح وتاخد ميعاد.",
  "vocab":[["die Anmeldung","تسجيل العنوان","مؤنث"],["das Amt","المصلحة الحكومية","محايد"],["der Termin","الميعاد","مذكر"],
   ["der Ausweis","البطاقة","مذكر"],["das Formular","النموذج","محايد"],["die Wohnung","الشقة","مؤنث"],
   ["der Vermieter","صاحب الشقة","مذكر"],["die Bestätigung","التأكيد","مؤنث"],["die Frist","المدة","مؤنث"],["der Antrag","الطلب","مذكر"]],
  "grammar":{"t":"التسجيل: sich anmelden / innerhalb von",
   "b":"sich anmelden = يسجّل نفسه. innerhalb von vierzehn Tagen = خلال ١٤ يوم. mitbringen = يجيب معاه.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich möchte mich anmelden.","عايز أسجّل عنواني."],
     ["Das müssen Sie innerhalb von vierzehn Tagen machen.","لازم تعمل ده خلال ١٤ يوم."],["Bringen Sie den Ausweis und den Mietvertrag mit.","هات البطاقة وعقد السكن معاك."]]}},
  "dialog":{"t":"في المصلحة","lines":[["Ahmed","Guten Tag, ich möchte mich anmelden.","نهارك سعيد، عايز أسجّل عنواني."],
   ["Beamtin","Haben Sie einen Termin?","عندك ميعاد؟"],
   ["Ahmed","Nein. Muss ich einen Termin machen?","لأ. لازم أعمل ميعاد؟"],
   ["Beamtin","Ja, online. Und bringen Sie den Ausweis und den Mietvertrag mit.","أيوه، أونلاين. وهات البطاقة وعقد السكن معاك."],
   ["Ahmed","Die Bestätigung vom Vermieter auch?","وتأكيد صاحب الشقة كمان؟"],
   ["Beamtin","Ja, unterschrieben, sonst geht es nicht.","أيوه، وممضي، وإلا مش هينفع."]]},
  "ex":[{"k":"mcq","q":"أحمد لازم يجيب إيه؟","o":["den Ausweis und den Mietvertrag","nur den Ausweis","das Formular und ein Foto","die Steuer-ID"],"a":0},
   {"k":"fill","q":"Ich möchte mich ___.","a":"anmelden","hint":"أسجّل"},
   {"k":"fill","q":"Innerhalb von vierzehn ___.","a":"Tagen","hint":"أيام"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["einen","Haben","Termin","Sie"],"a":"Haben Sie einen Termin"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Bringen Sie den Ausweis mit."}],
  "speak":"Guten Tag, ich möchte mich anmelden. Haben Sie einen Termin?"},

 {"id":"law-2","level":"LAW","n":2,"de":"Aufenthalt und Visum","ar":"الإقامة والتأشيرة",
  "goal":"تمدّد الإقامة أو التأشيرة وتعرف الأوراق والمدة والرسم.",
  "vocab":[["der Aufenthalt","الإقامة","مذكر"],["das Visum","التأشيرة","محايد"],["die Aufenthaltserlaubnis","تصريح الإقامة","مؤنث"],
   ["die Ausländerbehörde","مصلحة الأجانب","مؤنث"],["die Verlängerung","التمديد","مؤنث"],["der Pass","الباسبور","مذكر"],
   ["der Nachweis","الإثبات","مذكر"],["die Frist","المدة","مؤنث"],["der Grund","السبب","مذكر"],["die Gebühr","الرسم","مؤنث"]],
  "grammar":{"t":"الإقامة: verlängern / gültig bis",
   "b":"verlängern = يمدد. gültig bis = ساري لحد. Unterlagen = المستندات.",
   "table":{"h":["الجملة","معناها"],"r":[["Mein Visum ist bis März gültig.","تأشيرتي سارية لحد مارس."],
     ["Ich möchte die Aufenthaltserlaubnis verlängern.","عايز أمدد تصريح الإقامة."],["Welche Unterlagen brauchen Sie?","محتاجين أنهي مستندات؟"]]}},
  "dialog":{"t":"في مصلحة الأجانب","lines":[["Ahmed","Guten Tag, ich möchte meinen Aufenthalt verlängern.","نهارك سعيد، عايز أمدد إقامتي."],
   ["Beamtin","Bis wann ist Ihr Pass gültig?","باسبورك ساري لحد إمتى؟"],
   ["Ahmed","Bis zwanzig-vierundzwanzig, und das Visum bis März.","لحد ٢٠٢٤، والتأشيرة لحد مارس."],
   ["Beamtin","Dann brauchen wir einen Nachweis über die Arbeit und die Wohnung.","يبقى محتاجين إثبات الشغل والسكن."],
   ["Ahmed","Und wie hoch ist die Gebühr?","والرسم كام؟"],
   ["Beamtin","Hundert Euro, und die Entscheidung dauert vier Wochen.","١٠٠ يورو، والقرار بياخد ٤ أسابيع."]]},
  "ex":[{"k":"mcq","q":"التأشيرة سارية لحد إمتى؟","o":["bis März","bis Mai","bis zwanzig-vierundzwanzig","bis April"],"a":0},
   {"k":"fill","q":"Ich möchte meinen Aufenthalt ___.","a":"verlängern","hint":"أمدد"},
   {"k":"fill","q":"Wie hoch ist die ___?","a":"Gebühr","hint":"الرسم"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Pass","Ihr","gültig"],"a":"Ihr Pass ist gültig"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Entscheidung dauert vier Wochen."}],
  "speak":"Ich möchte meinen Aufenthalt verlängern. Welche Unterlagen brauchen Sie?"},

 {"id":"law-3","level":"LAW","n":3,"de":"Steuern und Steuer-ID","ar":"الضرائب والرقم الضريبي",
  "goal":"تلاقي رقمك الضريبي وتعرف ميعاد الإقرار الضريبي والاسترداد.",
  "vocab":[["die Steuer","الضريبة","مؤنث"],["die Steuer-ID","الرقم الضريبي","مؤنث"],["die Steuererklärung","الإقرار الضريبي","مؤنث"],
   ["das Finanzamt","مصلحة الضرائب","محايد"],["der Bescheid","الخطاب الرسمي","مذكر"],["die Frist","المدة","مؤنث"],
   ["der Betrag","المبلغ","مذكر"],["die Erstattung","المبلغ المسترد","مؤنث"],["die Lohnsteuer","ضريبة المرتب","مؤنث"],["der Antrag","الطلب","مذكر"]],
  "grammar":{"t":"الضرائب: die Steuererklärung abgeben",
   "b":"abgeben = يقدّم. Erstattung = فلوس ترجعلك. Bescheid = الخطاب الرسمي بالقرار.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich gebe die Steuererklärung bis Mai ab.","بقدّم الإقرار الضريبي لحد مايو."],
     ["Die Steuer-ID steht auf dem Bescheid.","الرقم الضريبي مكتوب على الخطاب."],["Ich habe eine Erstattung bekommen.","استلمت مبلغ مسترد."]]}},
  "dialog":{"t":"في المكتب","lines":[["Ahmed","Wo finde ich meine Steuer-ID?","ألاقي رقمي الضريبي فين؟"],
   ["Kollege","Sie steht auf dem Brief vom Finanzamt.","مكتوب على الخطاب بتاع مصلحة الضرائب."],
   ["Ahmed","Ich habe den Brief nicht mehr.","الخطاب مش معايا خلاص."],
   ["Kollege","Dann ruf beim Finanzamt an, mit dem Namen und der Adresse.","يبقى كلم مصلحة الضرائب بالاسم والعنوان."],
   ["Ahmed","Und wann muss ich die Steuererklärung abgeben?","وأقدّم الإقرار الضريبي إمتى؟"],
   ["Kollege","Bis Ende Mai, sonst kommt ein Bescheid mit einer Frist.","لحد آخر مايو، وإلا هيوصلك خطاب بمدة."]]},
  "ex":[{"k":"mcq","q":"الرقم الضريبي مكتوب فين؟","o":["auf dem Brief vom Finanzamt","auf dem Pass","auf dem Mietvertrag","auf der Rechnung"],"a":0},
   {"k":"fill","q":"Ich gebe die Steuererklärung bis Mai ___.","a":"ab","hint":"أقدّم"},
   {"k":"fill","q":"Ich habe eine ___ bekommen.","a":"Erstattung","hint":"مبلغ مسترد"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["steht","Sie","auf","dem","Brief"],"a":"Sie steht auf dem Brief"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Bis Ende Mai, sonst kommt ein Bescheid."}],
  "speak":"Wo finde ich meine Steuer-ID? Sie steht auf dem Brief vom Finanzamt."},

 {"id":"law-4","level":"LAW","n":4,"de":"Der Mietvertrag","ar":"عقد السكن",
  "goal":"تفهم عقد سكن: الإيجار، التأمين، المصاريف الإضافية ومدة الإلغاء.",
  "vocab":[["der Mietvertrag","عقد السكن","مذكر"],["die Miete","الإيجار","مؤنث"],["die Kaution","التأمين","مؤنث"],
   ["die Nebenkosten","المصاريف الإضافية","مؤنث"],["der Vermieter","صاحب الشقة","مذكر"],["die Kündigung","الإلغاء","مؤنث"],
   ["die Frist","المدة","مؤنث"],["der Schaden","الضرر","مذكر"],["die Wohnung","الشقة","مؤنث"],["die Übergabe","التسليم","مؤنث"]],
  "grammar":{"t":"الإيجار: Die Miete beträgt / Kündigungsfrist",
   "b":"beträgt = بيساوي (مبلغ). Kündigungsfrist = مدة الإلغاء. schriftlich = مكتوب.",
   "table":{"h":["الجملة","معناها"],"r":[["Die Miete beträgt neunhundert Euro.","الإيجار ٩٠٠ يورو."],
     ["Die Kündigungsfrist ist drei Monate.","مدة الإلغاء ٣ شهور."],["Die Kaution ist drei Monatsmieten.","التأمين ٣ شهور إيجار."]]}},
  "dialog":{"t":"بياخد شقة","lines":[["Ahmed","Ich möchte die Wohnung mieten. Was steht im Vertrag?","عايز أستأجر الشقة. مكتوب إيه في العقد؟"],
   ["Vermieter","Die Miete ist neunhundert Euro plus Nebenkosten.","الإيجار ٩٠٠ يورو زايد المصاريف."],
   ["Ahmed","Und wie hoch ist die Kaution?","والتأمين كام؟"],
   ["Vermieter","Drei Monatsmieten, also zweitausendsiebenhundert Euro.","٣ شهور إيجار، يعني ٢٧٠٠ يورو."],
   ["Ahmed","Wie lange ist die Kündigungsfrist?","مدة الإلغاء قد إيه؟"],
   ["Vermieter","Drei Monate, schriftlich.","٣ شهور، ومكتوب."]]},
  "ex":[{"k":"mcq","q":"التأمين كام؟","o":["drei Monatsmieten","zwei Monatsmieten","eine Monatsmiete","vier Monatsmieten"],"a":0},
   {"k":"fill","q":"Die Miete ___ neunhundert Euro.","a":"beträgt","hint":"بتساوي"},
   {"k":"fill","q":"Die Kündigungsfrist ist drei ___.","a":"Monate","hint":"شهور"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","die","hoch","Kaution","Wie"],"a":"Wie hoch ist die Kaution"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Kündigung muss schriftlich sein."}],
  "speak":"Wie hoch ist die Kaution und wie lange ist die Kündigungsfrist?"},

 {"id":"law-5","level":"LAW","n":5,"de":"Die Krankenversicherung","ar":"التأمين الصحي",
  "goal":"تعمل تأمين صحي حكومي وتفهم القسط ونص صاحب العمل والأوراق.",
  "vocab":[["die Krankenversicherung","التأمين الصحي","مؤنث"],["die Krankenkasse","شركة التأمين الصحي","مؤنث"],["der Beitrag","القسط","مذكر"],
   ["die Karte","الكارت","مؤنث"],["die Leistung","التغطية","مؤنث"],["der Antrag","الطلب","مذكر"],
   ["die Mitgliedschaft","العضوية","مؤنث"],["das Einkommen","الدخل","محايد"],["der Arbeitgeber","صاحب العمل","مذكر"],["die Bescheinigung","الشهادة","مؤنث"]],
  "grammar":{"t":"التأمين الصحي: gesetzlich / pflichtversichert",
   "b":"gesetzlich = حكومي. pflichtversichert = التأمين إجباري عليك. hängt von ... ab = بيعتمد على.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich bin gesetzlich krankenversichert.","أنا مؤمّن صحي حكومي."],
     ["Der Beitrag hängt vom Einkommen ab.","القسط بيعتمد على الدخل."],["Die Karte gilt ab dem ersten Tag.","الكارت شغال من أول يوم."]]}},
  "dialog":{"t":"في شركة التأمين","lines":[["Ahmed","Ich arbeite jetzt in Deutschland und brauche eine Krankenversicherung.","بشتغل في ألمانيا دلوقتي ومحتاج تأمين صحي."],
   ["Berater","Sind Sie angestellt?","حضرتك موظف؟"],
   ["Ahmed","Ja, seit dem ersten Oktober.","أيوه، من أول أكتوبر."],
   ["Berater","Dann sind Sie pflichtversichert. Der Arbeitgeber zahlt die Hälfte.","يبقى التأمين إجباري عليك. صاحب العمل بيدفع النص."],
   ["Ahmed","Was muss ich mitbringen?","أجيب إيه معايا؟"],
   ["Berater","Den Vertrag, die Bescheinigung vom Arbeitgeber und Ihren Ausweis.","العقد، وشهادة من صاحب العمل، وبطاقتك."]]},
  "ex":[{"k":"mcq","q":"مين بيدفع نص القسط؟","o":["der Arbeitgeber","die Krankenkasse","das Amt","der Vermieter"],"a":0},
   {"k":"fill","q":"Ich bin gesetzlich ___.","a":"krankenversichert","hint":"مؤمّن صحي"},
   {"k":"fill","q":"Der Beitrag hängt vom ___ ab.","a":"Einkommen","hint":"الدخل"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["brauche","Ich","Krankenversicherung","eine"],"a":"Ich brauche eine Krankenversicherung"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Arbeitgeber zahlt die Hälfte."}],
  "speak":"Ich arbeite seit Oktober und brauche eine Krankenversicherung."},

 {"id":"law-6","level":"LAW","n":6,"de":"Die Arbeitsagentur","ar":"مكتب العمل",
  "goal":"تسجّل إنك بدون شغل في مكتب العمل وتعرف الأوراق وميعاد الإعانة.",
  "vocab":[["die Arbeitsagentur","مكتب العمل","مؤنث"],["die Arbeitslosigkeit","البطالة","مؤنث"],["das Arbeitslosengeld","إعانة البطالة","محايد"],
   ["die Stelle","الوظيفة","مؤنث"],["die Bewerbung","طلب التقديم","مؤنث"],["der Termin","الميعاد","مذكر"],
   ["die Beratung","الاستشارة","مؤنث"],["die Frist","المدة","مؤنث"],["der Nachweis","الإثبات","مذكر"],["die Vermittlung","التوظيف","مؤنث"]],
  "grammar":{"t":"مكتب العمل: sich arbeitslos melden",
   "b":"sich arbeitslos melden = يسجّل إنه بدون شغل. sofort = على طول. Unterlagen = المستندات.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich muss mich arbeitslos melden.","لازم أسجّل إنني بدون شغل."],
     ["Melden Sie sich sofort, nicht später.","سجّل على طول، مش بعدين."],["Bringen Sie die Kündigung mit.","هات ورقة إنهاء العمل."]]}},
  "dialog":{"t":"في مكتب العمل","lines":[["Ahmed","Ich habe meine Stelle verloren. Was muss ich tun?","خسرت شغلي. أعمل إيه؟"],
   ["Berater","Sie müssen sich sofort arbeitslos melden.","لازم تسجّل إنك بدون شغل على طول."],
   ["Ahmed","Welche Unterlagen brauche ich?","محتاج أنهي أوراق؟"],
   ["Berater","Die Kündigung, den Arbeitsvertrag und Ihren Ausweis.","ورقة الإنهاء، وعقد العمل، وبطاقتك."],
   ["Ahmed","Und wann kommt das Geld?","والفلوس تيجي إمتى؟"],
   ["Berater","Ab dem Tag der Meldung, wenn alle Papiere da sind.","من يوم التسجيل، لو كل الأوراق موجودة."]]},
  "ex":[{"k":"mcq","q":"لازم يجيب إيه؟","o":["die Kündigung und den Vertrag","nur den Ausweis","die Steuer-ID","das Visum"],"a":0},
   {"k":"fill","q":"Ich muss mich arbeitslos ___.","a":"melden","hint":"أسجّل"},
   {"k":"fill","q":"Melden Sie sich ___, nicht später.","a":"sofort","hint":"على طول"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["habe","Ich","Stelle","meine","verloren"],"a":"Ich habe meine Stelle verloren"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Bringen Sie die Kündigung mit."}],
  "speak":"Ich habe meine Stelle verloren. Was muss ich tun?"},

 {"id":"law-7","level":"LAW","n":7,"de":"Urkunden und Übersetzung","ar":"الوثائق والترجمة",
  "goal":"تطلب ترجمة معتمدة لوثيقة وتعرف المدة والسعر وهل تتعتمد.",
  "vocab":[["die Urkunde","الوثيقة الرسمية","مؤنث"],["die Übersetzung","الترجمة","مؤنث"],["der Übersetzer","المترجم","مذكر"],
   ["die Beglaubigung","التصديق","مؤنث"],["die Geburtsurkunde","شهادة الميلاد","مؤنث"],["die Heiratsurkunde","شهادة الزواج","مؤنث"],
   ["das Original","الأصل","محايد"],["die Kopie","النسخة","مؤنث"],["das Amt","المصلحة","محايد"],["die Anerkennung","الاعتماد","مؤنث"]],
  "grammar":{"t":"الوثائق: beglaubigte Übersetzung",
   "b":"beglaubigt = معتمدة. beeidigt = مترجم محلّف. anerkannt = معتمدة من الجهة.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich brauche eine beglaubigte Übersetzung.","محتاج ترجمة معتمدة."],
     ["Das Original und eine Kopie, bitte.","الأصل وصورة لو سمحت."],["Die Urkunde muss anerkannt werden.","الوثيقة لازم تتعتمد."]]}},
  "dialog":{"t":"عند مترجم","lines":[["Ahmed","Ich brauche eine beglaubigte Übersetzung meiner Geburtsurkunde.","محتاج ترجمة معتمدة لشهادة الميلاد."],
   ["Übersetzer","Haben Sie das Original dabei?","معاك الأصل؟"],
   ["Ahmed","Ja, und eine Kopie.","أيوه، وصورة."],
   ["Übersetzer","Die Übersetzung dauert drei Tage und kostet fünfundvierzig Euro.","الترجمة بتاخد ٣ أيام وبـ٤٥ يورو."],
   ["Ahmed","Wird sie vom Amt anerkannt?","هتتعتمد من المصلحة؟"],
   ["Übersetzer","Ja, ich bin beeidigt, die Übersetzung gilt überall.","أيوه، أنا مترجم محلّف، والترجمة معتمدة في أي مكان."]]},
  "ex":[{"k":"mcq","q":"الترجمة بتاخد قد إيه؟","o":["drei Tage","eine Woche","einen Tag","vier Tage"],"a":0},
   {"k":"fill","q":"Ich brauche eine ___ Übersetzung.","a":"beglaubigte","hint":"معتمدة"},
   {"k":"fill","q":"Haben Sie das ___ dabei?","a":"Original","hint":"الأصل"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["brauche","Ich","Übersetzung","eine"],"a":"Ich brauche eine Übersetzung"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Übersetzung gilt überall."}],
  "speak":"Ich brauche eine beglaubigte Übersetzung meiner Geburtsurkunde."},

 {"id":"law-8","level":"LAW","n":8,"de":"Gericht und Bußgeld","ar":"المحكمة والغرامة",
  "goal":"تعترض على غرامة في الميعاد وتفهم الجلسة والحكم.",
  "vocab":[["das Gericht","المحكمة","محايد"],["der Bescheid","القرار","مذكر"],["das Bußgeld","الغرامة","محايد"],
   ["der Einspruch","الاعتراض","مذكر"],["die Frist","المدة","مؤنث"],["der Anwalt","المحامي","مذكر"],
   ["die Verhandlung","الجلسة","مؤنث"],["der Zeuge","الشاهد","مذكر"],["das Urteil","الحكم","محايد"],["die Akte","الملف","مؤنث"]],
  "grammar":{"t":"الاعتراض: Einspruch einlegen",
   "b":"Einspruch einlegen = يقدّم اعتراض. gültig = نافذ. Frist = المدة المسموحة.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich lege Einspruch gegen den Bescheid ein.","بقدّم اعتراض على القرار."],
     ["Die Frist ist zwei Wochen.","المدة أسبوعين."],["Ohne Einspruch wird das Urteil gültig.","من غير اعتراض الحكم بيبقى نافذ."]]}},
  "dialog":{"t":"مع محامي","lines":[["Ahmed","Ich habe einen Bescheid über ein Bußgeld bekommen.","وصلني قرار بغرامة."],
   ["Anwalt","Wie hoch ist das Bußgeld?","الغرامة كام؟"],
   ["Ahmed","Hundertzwanzig Euro, aber ich war nicht zu schnell.","١٢٠ يورو، بس أنا مكنتش بسرعة."],
   ["Anwalt","Dann legen wir Einspruch ein. Die Frist ist zwei Wochen.","يبقى نقدّم اعتراض. المدة أسبوعين."],
   ["Ahmed","Brauchen wir einen Zeugen?","محتاجين شاهد؟"],
   ["Anwalt","Ein Foto vom Schild wäre besser als ein Zeuge.","صورة للافتة أحسن من شاهد."]]},
  "ex":[{"k":"mcq","q":"الغرامة كام؟","o":["hundertzwanzig Euro","einhundert Euro","zweihundert Euro","zwölf Euro"],"a":0},
   {"k":"fill","q":"Ich lege ___ gegen den Bescheid ein.","a":"Einspruch","hint":"اعتراض"},
   {"k":"fill","q":"Die Frist ist zwei ___.","a":"Wochen","hint":"أسابيع"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Frist","Die","zwei","Wochen"],"a":"Die Frist ist zwei Wochen"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ein Foto wäre besser als ein Zeuge."}],
  "speak":"Ich lege Einspruch gegen den Bescheid ein."},

 {"id":"law-9","level":"LAW","n":9,"de":"Die Vollmacht","ar":"التوكيل",
  "goal":"توكّل حد يروح المصلحة بدالك وتعرف إيه اللي التوكيل محتاجه.",
  "vocab":[["die Vollmacht","التوكيل","مؤنث"],["der Vertreter","الوكيل","مذكر"],["die Unterschrift","التوقيع","مؤنث"],
   ["das Dokument","المستند","محايد"],["die Kopie","النسخة","مؤنث"],["der Antrag","الطلب","مذكر"],
   ["das Amt","المصلحة","محايد"],["die Person","الشخص","مؤنث"],["die Erlaubnis","الإذن","مؤنث"],["der Ausweis","البطاقة","مذكر"]],
  "grammar":{"t":"التوكيل: bevollmächtigen / für mich",
   "b":"bevollmächtigen = يوكّل. für mich = بدالي. reicht = كفاية.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich bevollmächtige meinen Bruder.","بوكّل أخويا."],
     ["Er kann für mich unterschreiben.","يقدر يوقّع بدالي."],["Die Vollmacht braucht Ihre Unterschrift.","التوكيل محتاج توقيعك."]]}},
  "dialog":{"t":"بيسأل صاحبه","lines":[["Ahmed","Ich kann nächste Woche nicht zum Amt gehen.","مش هقدر أروح المصلحة الأسبوع الجاي."],
   ["Freund","Kann jemand anders für dich gehen?","حد تاني يقدر يروح بدالك؟"],
   ["Ahmed","Ja, mein Bruder. Braucht er eine Vollmacht?","أيوه، أخويا. محتاج توكيل؟"],
   ["Freund","Ja, mit deiner Unterschrift und einer Kopie deines Ausweises.","أيوه، بتوقيعك وصورة من بطاقتك."],
   ["Ahmed","Reicht eine Kopie oder das Original?","صورة كفاية ولا الأصل؟"],
   ["Freund","Eine Kopie reicht meistens, aber ruf vorher an.","الصورة كفاية في الغالب، بس كلمهم قبلها."]]},
  "ex":[{"k":"mcq","q":"مين هيروح بداله؟","o":["sein Bruder","sein Freund","seine Frau","der Anwalt"],"a":0},
   {"k":"fill","q":"Die Vollmacht braucht Ihre ___.","a":"Unterschrift","hint":"توقيع"},
   {"k":"fill","q":"Er kann für mich ___.","a":"unterschreiben","hint":"يوقّع"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["kann","Er","mich","für","unterschreiben"],"a":"Er kann für mich unterschreiben"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Eine Kopie reicht meistens."}],
  "speak":"Mein Bruder geht für mich zum Amt. Braucht er eine Vollmacht?"},

 {"id":"law-10","level":"LAW","n":10,"de":"Widerspruch gegen einen Bescheid","ar":"الاعتراض على قرار",
  "goal":"تعترض رسميًا على رفض طلب وتكتب التبرير وتجيب الإثباتات.",
  "vocab":[["der Widerspruch","الاعتراض الرسمي","مذكر"],["der Bescheid","القرار","مذكر"],["die Begründung","التبرير","مؤنث"],
   ["die Frist","المدة","مؤنث"],["die Behörde","الجهة الرسمية","مؤنث"],["der Antrag","الطلب","مذكر"],
   ["die Ablehnung","الرفض","مؤنث"],["das Schreiben","الخطاب","محايد"],["die Entscheidung","القرار","مؤنث"],["der Nachweis","الإثبات","مذكر"]],
  "grammar":{"t":"الاعتراض الرسمي: Widerspruch einlegen und begründen",
   "b":"Widerspruch einlegen = يقدّم اعتراض. begründen = يبرر. neu entscheiden = يقرر من جديد.",
   "table":{"h":["الجملة","معناها"],"r":[["Ich lege Widerspruch gegen den Bescheid ein.","بقدّم اعتراض رسمي على القرار."],
     ["Die Begründung schicke ich schriftlich.","التبرير هبعته مكتوب."],["Die Behörde muss neu entscheiden.","الجهة لازم تقرر من جديد."]]}},
  "dialog":{"t":"بعد رفض الطلب","lines":[["Ahmed","Mein Antrag wurde abgelehnt.","طلبي اترفض."],
   ["Beraterin","Haben Sie den Bescheid schriftlich?","القرار وصلك مكتوب؟"],
   ["Ahmed","Ja, mit einer Frist von einem Monat.","أيوه، ومعاه مدة شهر."],
   ["Beraterin","Dann legen Sie Widerspruch ein und begründen ihn kurz.","يبقى قدّم اعتراض وبرره باختصار."],
   ["Ahmed","Welche Nachweise lege ich dazu?","أحط معاه أنهي إثباتات؟"],
   ["Beraterin","Den Arbeitsvertrag und die Bestätigung vom Vermieter.","عقد العمل وتأكيد صاحب الشقة."]]},
  "ex":[{"k":"mcq","q":"المدة قد إيه؟","o":["ein Monat","zwei Wochen","drei Monate","ein Jahr"],"a":0},
   {"k":"fill","q":"Ich lege ___ gegen den Bescheid ein.","a":"Widerspruch","hint":"اعتراض رسمي"},
   {"k":"fill","q":"Die Behörde muss neu ___.","a":"entscheiden","hint":"تقرر"},
   {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["wurde","Mein","abgelehnt","Antrag"],"a":"Mein Antrag wurde abgelehnt"},
   {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Begründung schicke ich schriftlich."}],
  "speak":"Mein Antrag wurde abgelehnt. Ich lege Widerspruch ein."},
]

TRACKS.append({"id":"law","name":"ألماني القانون والبيروقراطية","desc":"تسجيل، إقامة، ضرائب، عقد سكن، تأمين صحي، مكتب عمل، وثائق، محكمة، توكيل واعتراض","lessons":LAW_LESSONS})
