# -*- coding: utf-8 -*-
# دروس A2 إضافية — مواقف أوسع ومهارات حياة (النسخة 2.1)

L = [
{
 "id":"a2-6","level":"A2","n":6,
 "de":"Die Versicherung","ar":"التأمين",
 "goal":"تفهم أنواع التأمين، تسأل عن التكلفة، وتشرح مشكلة بحصل لك.",
 "vocab":[
  ["die Versicherung","التأمين","مؤنث"],
  ["versichert sein","مؤمَّن","Ich bin versichert."],
  ["die Krankenkasse","شركة التأمين الصحي","مؤنث"],
  ["der Beitrag","القسط الشهري","مذكر"],
  ["der Schaden","الضرر / الخسارة","مذكر"],
  ["melden","يبلّغ","فعل منتظم"],
  ["die Police","وثيقة التأمين","مؤنث"],
  ["gültig","ساري","صفة: Die Police ist gültig."],
  ["der Antrag","الطلب","مذكر"],
  ["die Bestätigung","التأكيد / الإيصال","مؤنث"]
 ],
 "grammar":{
  "t":"السبب بـ weil (فعل في الآخر)",
  "b":"لما تشرح السبب بـ weil، الفعل المصرف بيروح آخر الجملة: Ich brauche einen Termin, weil ich krank bin. ولو استخدمت denn، الترتيب عادي: Ich komme nicht, denn ich habe keine Zeit.",
  "table":{"h":["الجملة","معناها"],"r":[["Ich rufe an, weil ich einen Termin brauche.","بتصل لأني محتاج ميعاد."],["Ich habe keine Zeit, denn ich arbeite.","معنديش وقت لأني بشتغل."],["Weil es regnet, bleiben wir zu Hause.","لأن الدنيا بتمطر، قاعدين في البيت."]]}
 },
 "dialog":{
  "t":"في شركة التأمين",
  "lines":[
   ["Ahmed","Guten Tag. Ich bin neu hier und möchte mich versichern.","نهارك سعيد. أنا جديد هنا وعايز أأمّن نفسي."],
   ["Beraterin","Guten Tag. Sind Sie bei einer Krankenkasse versichert?","نهارك سعيد. أنت مؤمَّن في شركة تأمين صحي؟"],
   ["Ahmed","Noch nicht. Ich brauche einen Antrag.","لسه. محتاج الطلب."],
   ["Beraterin","Kein Problem. Der Beitrag ist 110 Euro im Monat.","مفيش مشكلة. القسط 110 يورو في الشهر."],
   ["Ahmed","Was muss ich tun, wenn ich einen Schaden habe?","لازم أعمل إيه لو حصل لي ضرر؟"],
   ["Beraterin","Sie müssen es sofort melden. Die Police ist ab heute gültig.","لازم تبلّغ على طول. الوثيقة سارية من النهارده."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تقول «القسط 110 يورو في الشهر»؟","o":["Der Beitrag ist 110 Euro im Monat.","Der Antrag ist 110 Euro im Monat.","Die Police ist 110 Euro im Monat.","Der Schaden ist 110 Euro im Monat."],"a":0},
  {"k":"fill","q":"Ich rufe an, ___ ich einen Termin brauche.","a":"weil","hint":"السبب مع الفعل في الآخر"},
  {"k":"fill","q":"Ich muss den Schaden sofort ___.","a":"melden","hint":"يبلّغ"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["krank","weil","bin","Ich","komme"],"a":"Ich komme weil ich krank bin"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich bin bei der Krankenkasse versichert."}
 ],
 "speak":"Ich brauche einen Termin, weil ich krank bin."
},
{
 "id":"a2-7","level":"A2","n":7,
 "de":"Beim Arzt: es tut weh","ar":"عند الدكتور: الأعراض",
 "goal":"توصف الأعراض بدقة، وتتكلم عن فترة المرض، وتفهم الروشتة.",
 "vocab":[
  ["die Schmerzen","الآلام","جمع: starke Schmerzen"],
  ["der Rücken","الظهر","مذكر"],
  ["der Magen","المعدة","مذكر"],
  ["weh tun","يوجع","Mir tut der Rücken weh."],
  ["der Termin bekommen","ياخد ميعاد","Ich bekomme einen Termin."],
  ["die Krankschreibung","إجازة مرضية","مؤنث"],
  ["ansteckend","معدي","صفة"],
  ["das Medikament","الدوا","محايد"],
  ["seit einer Woche","من أسبوع","Seit + Dativ"],
  ["untersuchen","يفحص","فعل منتظم"]
 ],
 "grammar":{
  "t":"seit + Dativ (من إمتى)",
  "b":"لتحديد مدة المرض بنستخدم seit + Dativ: seit einer Woche · seit zwei Tagen · seit einem Monat. وبنستخدم معاها المضارع في الألماني: Ich habe seit einer Woche Kopfschmerzen.",
  "table":{"h":["التعبير","معناه"],"r":[["seit einem Tag","من يوم"],["seit einer Woche","من أسبوع"],["seit zwei Monaten","من شهرين"]]}
 },
 "dialog":{
  "t":"في العيادة",
  "lines":[
   ["Ärztin","Was fehlt Ihnen denn?","إيه اللي تعبانك؟"],
   ["Ahmed","Mein Rücken tut weh, seit einer Woche.","ظهري بيوجعني من أسبوع."],
   ["Ärztin","Haben Sie auch Fieber? Ist es ansteckend?","عندك حرارة كمان؟ الموضوع معدي؟"],
   ["Ahmed","Nein, kein Fieber. Aber ich kann nicht schlafen.","لأ، مفيش حرارة. بس مش قادر أنام."],
   ["Ärztin","Ich untersuche Sie jetzt. Sie brauchen ein Medikament.","هفحصك دلوقتي. محتاج دوا."],
   ["Ahmed","Und bekomme ich eine Krankschreibung?","وهاخد إجازة مرضية؟"]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الجملة الصح عن الوجع؟","o":["Mir tut der Rücken weh.","Mir tut den Rücken weh.","Ich tut der Rücken weh.","Der Rücken tut mich weh."],"a":0},
  {"k":"fill","q":"Ich habe ___ einer Woche Kopfschmerzen.","a":"seit","hint":"من إمتى + Dativ"},
  {"k":"fill","q":"Sie brauchen ein ___.","a":"Medikament","hint":"الدوا"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["der","tut","Rücken","Mir","weh"],"a":"Mir tut der Rücken weh"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich brauche eine Krankschreibung."}
 ],
 "speak":"Mein Rücken tut weh, seit einer Woche."
},
{
 "id":"a2-8","level":"A2","n":8,
 "de":"Auf der Bank: Probleme lösen","ar":"البنك: حل المشاكل",
 "goal":"تشرح مشكلة في الحساب، تطلب مساعدة، وتفهم المدة والرسوم.",
 "vocab":[
  ["die Überweisung","التحويل البنكي","مؤنث"],
  ["die Gebühr","الرسوم","مؤنث"],
  ["gesperrt","موقوف / مقفول","صفة"],
  ["die Karte ist gesperrt","الكارت مقفول","passiv"],
  ["der Kontoauszug","كشف الحساب","مذكر"],
  ["die Filiale","الفرع","مؤنث"],
  ["beantragen","يقدّم طلب","فعل منتظم"],
  ["die Bearbeitung","المعالجة","مؤنث"],
  ["dauern","يستغرق وقت","فعل منتظم"],
  ["sich wenden an","يتوجه لـ","Ich wende mich an die Bank."]
 ],
 "grammar":{
  "t":"الماضي البسيط لـ sein و haben",
  "b":"في الكلام عن الماضي القريب بنستخدم war (كان) و hatte (كان عنده): Ich war gestern in der Filiale. · Ich hatte ein Problem mit der Karte. وده أسهل من Perfekt مع الأفعال دي.",
  "table":{"h":["الضمير","sein (war)","haben (hatte)"],"r":[["ich","war","hatte"],["du","warst","hattest"],["er/sie","war","hatte"],["wir","waren","hatten"],["sie/Sie","waren","hatten"]]}
 },
 "dialog":{
  "t":"في الفرع",
  "lines":[
   ["Ahmed","Guten Tag. Meine Karte ist gesperrt.","نهارك سعيد. الكارت بتاعي مقفول."],
   ["Berater","Wann ist das passiert?","ده حصل إمتى؟"],
   ["Ahmed","Gestern. Ich war im Ausland und hatte kein Internet.","امبارح. كنت برة وكان مفيش نت."],
   ["Berater","Ich beantrage eine neue Karte. Das dauert fünf Tage.","هطلب كارت جديد. بياخد خمس أيام."],
   ["Ahmed","Kostet das eine Gebühr?","فيه رسوم؟"],
   ["Berater","Nein, die erste Karte ist kostenlos. Hier ist der Kontoauszug.","لأ، أول كارت مجاني. اتفضل كشف الحساب."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى gesperrt؟","o":["مقفول / موقوف","مفتوح","جديد","مجاني"],"a":0},
  {"k":"fill","q":"Ich ___ gestern in der Filiale.","a":"war","hint":"ماضي sein مع ich"},
  {"k":"fill","q":"Ich ___ ein Problem mit der Karte.","a":"hatte","hint":"ماضي haben مع ich"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["gesperrt","Karte","ist","Meine"],"a":"Meine Karte ist gesperrt"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das dauert fünf Tage."}
 ],
 "speak":"Meine Karte ist gesperrt. Ich brauche eine neue Karte."
},
{
 "id":"a2-9","level":"A2","n":9,
 "de":"Ein Teilzeitjob","ar":"شغل جزئي",
 "goal":"تتكلم عن شغلك، مواعيدك، وتتفق مع المدير على الشيفتات.",
 "vocab":[
  ["der Teilzeitjob","شغل جزئي","مذكر"],
  ["der Vertrag","العقد","مذكر"],
  ["die Schicht","الشيفت","مؤنث"],
  ["verdienen","يكسب","فعل منتظم"],
  ["der Lohn","الأجر","مذكر"],
  ["die Arbeitszeit","وقت الشغل","مؤنث"],
  ["kündigen","يستقيل","فعل منتظم"],
  ["die Erfahrung","الخبرة","مؤنث"],
  ["flexibel","مرن","صفة"],
  ["die Pause","البريك","مؤنث"]
 ],
 "grammar":{
  "t":"الماضي المركب Perfekt: haben + Partizip II",
  "b":"عشان تحكي عن شغل عملته قبل كده: Ich habe als Verkäufer gearbeitet. · Ich habe drei Jahre in einem Café gearbeitet. الأفعال المنتظمة بتاخد ge...t: gearbeitet، gelernt، gemacht.",
  "table":{"h":["الجملة","معناها"],"r":[["Ich habe als Verkäufer gearbeitet.","اشتغلت بائع."],["Ich habe zwei Jahre in Berlin gelebt.","عشت سنتين في برلين."],["Ich habe viel gelernt.","اتعلمت كتير."]]}
 },
 "dialog":{
  "t":"مقابلة شغل جزئي",
  "lines":[
   ["Chefin","Haben Sie schon Erfahrung im Verkauf?","عندك خبرة في البيع قبل كده؟"],
   ["Ahmed","Ja, ich habe zwei Jahre in einem Supermarkt gearbeitet.","أيوه، اشتغلت سنتين في سوبر ماركت."],
   ["Chefin","Wie viele Stunden können Sie arbeiten?","تقدر تشتغل كام ساعة؟"],
   ["Ahmed","Zwanzig Stunden pro Woche. Ich bin flexibel.","عشرين ساعة في الأسبوع. أنا مرن."],
   ["Chefin","Gut. Der Lohn ist 13 Euro pro Stunde.","تمام. الأجر 13 يورو في الساعة."],
   ["Ahmed","Das passt. Wann kann ich den Vertrag unterschreiben?","ده مناسب. أوقّع العقد إمتى؟"]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تحكي إنك اشتغلت قبل كده؟","o":["Ich habe als Verkäufer gearbeitet.","Ich bin als Verkäufer gearbeitet.","Ich habe als Verkäufer arbeiten.","Ich war als Verkäufer gearbeitet."],"a":0},
  {"k":"fill","q":"Ich ___ zwei Jahre in einem Supermarkt gearbeitet.","a":"habe","hint":"haben مع ich في Perfekt"},
  {"k":"fill","q":"Der ___ ist 13 Euro pro Stunde.","a":"Lohn","hint":"الأجر"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["flexibel","Ich","bin"],"a":"Ich bin flexibel"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich arbeite zwanzig Stunden pro Woche."}
 ],
 "speak":"Ich habe zwei Jahre im Verkauf gearbeitet."
},
{
 "id":"a2-10","level":"A2","n":10,
 "de":"Die Anmeldung","ar":"تسجيل السكن",
 "goal":"تعمل Anmeldung في البلدية، تجهّز الأوراق، وتسأل عن المواعيد.",
 "vocab":[
  ["die Anmeldung","تسجيل السكن","مؤنث"],
  ["das Amt","المصلحة الحكومية","محايد"],
  ["das Formular","الاستمارة","محايد"],
  ["ausfüllen","يملأ","فعل منفصل: ich fülle aus"],
  ["der Ausweis","إثبات الهوية","مذكر"],
  ["die Wohnungsgeberbestätigung","تأكيد المالك","مؤنث: ورقة من صاحب السكن"],
  ["der Termin vereinbaren","يحجز ميعاد","فعل + اسم"],
  ["die Frist","المهلة","مؤنث"],
  ["die Kopie","النسخة / الصورة","مؤنث"],
  ["zuständig","مسؤول / مختص","صفة"]
 ],
 "grammar":{
  "t":"الأفعال المنفصلة في الماضي Perfekt",
  "b":"الفعل المنفصل في Perfekt بيرجع ملزوق: ausfüllen ← Ich habe das Formular ausgefüllt. · anmelden ← Ich habe mich angemeldet. الـge بتدخل بين البادئة والفعل.",
  "table":{"h":["المضارع","Perfekt"],"r":[["Ich fülle das Formular aus.","Ich habe das Formular ausgefüllt."],["Ich melde mich an.","Ich habe mich angemeldet."],["Ich rufe an.","Ich habe angerufen."]]}
 },
 "dialog":{
  "t":"في البلدية",
  "lines":[
   ["Ahmed","Guten Tag. Ich möchte mich anmelden.","نهارك سعيد. عايز أسجّل سكني."],
   ["Beamter","Haben Sie einen Termin?","عندك ميعاد؟"],
   ["Ahmed","Nein. Ich habe das Formular schon ausgefüllt.","لأ. أنا مليت الاستمارة خلاص."],
   ["Beamter","Gut. Brauchen Sie einen Ausweis und die Bestätigung vom Vermieter.","تمام. محتاج إثبات هوية وتأكيد من صاحب السكن."],
   ["Ahmed","Hier bitte. Und welche Frist habe ich?","اتفضل. وإيه المهلة عندي؟"],
   ["Beamter","Zwei Wochen nach dem Umzug. Ihr Termin ist in Zimmer 4.","أسبوعين بعد النقل. ميعادك في أوضة 4."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه Perfekt الصح لـ ausfüllen؟","o":["Ich habe das Formular ausgefüllt.","Ich habe das Formular ausgefüllen.","Ich bin das Formular ausgefüllt.","Ich habe ausgefüllt das Formular."],"a":0},
  {"k":"fill","q":"Ich ___ das Formular ausgefüllt.","a":"habe","hint":"haben + Partizip II"},
  {"k":"fill","q":"Sie brauchen einen ___ und die Bestätigung.","a":"Ausweis","hint":"إثبات الهوية"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["mich","Ich","anmelden","möchte"],"a":"Ich möchte mich anmelden"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich habe einen Termin vereinbart."}
 ],
 "speak":"Ich möchte mich anmelden. Ich habe das Formular ausgefüllt."
}
]

L += [
{
 "id":"a2-11","level":"A2","n":11,
 "de":"Mit dem Zug reisen","ar":"السفر بالقطر",
 "goal":"تحجز تذكرة قطر، تعرف المنصة والتحويلات، وتتصرف لو القطر اتأخر.",
 "vocab":[
  ["die Fahrkarte","تذكرة السفر","مؤنث"],
  ["das Gleis","الرصيف / المنصة","محايد"],
  ["der Anschluss","القطر الموصل","مذكر"],
  ["umsteigen","يغيّر","فعل منفصل"],
  ["die Abfahrt","القيام / المغادرة","مؤنث"],
  ["die Ankunft","الوصول","مؤنث"],
  ["reservieren","يحجز","فعل منتظم"],
  ["der Sitzplatz","مكان القعدة","مذكر"],
  ["die Ermäßigung","الخصم","مؤنث"],
  ["streiken","يعمل إضراب","فعل منتظم"]
 ],
 "grammar":{
  "t":"حروف الجر الزمنية: um / am / im",
  "b":"um للساعة: um 14 Uhr. am لليوم والتاريخ: am Montag، am 5. Mai. im للشهر والسنة: im Juli، im Jahr 2026. و von ... bis للمدة: von 8 bis 12 Uhr.",
  "table":{"h":["الحرف","الاستخدام","مثال"],"r":[["um","الساعة","um 14 Uhr"],["am","اليوم / التاريخ","am Montag"],["im","الشهر / السنة","im Juli"],["von ... bis","من ... لـ","von 8 bis 12 Uhr"]]}
 },
 "dialog":{
  "t":"في محطة القطر",
  "lines":[
   ["Ahmed","Guten Tag. Ich möchte eine Fahrkarte nach München.","نهارك سعيد. عايز تذكرة لميونخ."],
   ["Schalter","Hin und zurück oder nur hin?","رايح جاي ولا رايح بس؟"],
   ["Ahmed","Nur hin, bitte. Gibt es eine Ermäßigung?","رايح بس لو سمحت. فيه خصم؟"],
   ["Schalter","Ja, mit der Karte 20 Prozent. Die Abfahrt ist um 14 Uhr von Gleis 7.","أيوه، بالكارت 20%. القيام الساعة 2 من رصيف 7."],
   ["Ahmed","Muss ich umsteigen?","لازم أغيّر؟"],
   ["Schalter","Ja, in Stuttgart. Der Anschluss wartet zehn Minuten.","أيوه، في شتوتجارت. القطر الموصل بيستنى عشر دقايق."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصح؟","o":["Der Zug fährt um 14 Uhr ab.","Der Zug fährt am 14 Uhr ab.","Der Zug fährt im 14 Uhr ab.","Der Zug fährt von 14 Uhr ab."],"a":0},
  {"k":"fill","q":"Die Abfahrt ist ___ Gleis 7.","a":"von","hint":"von Gleis"},
  {"k":"fill","q":"Muss ich in Stuttgart ___? (umsteigen)","a":"umsteigen","hint":"مع müssen الفعل في الآخر زي ما هو"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["nach","Fahrkarte","Ich","München","möchte","eine"],"a":"Ich möchte eine Fahrkarte nach München"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Zug hat zwanzig Minuten Verspätung."}
 ],
 "speak":"Ich möchte eine Fahrkarte nach München, nur hin."
},
{
 "id":"a2-12","level":"A2","n":12,
 "de":"Umzug und Nachbarn","ar":"النقل والجيران",
 "goal":"تنقل شقة، تتعامل مع الجيران، وتطلب مساعدة في النقل.",
 "vocab":[
  ["der Umzug","النقل / الانتقال","مذكر"],
  ["die Nachbarn","الجيران","جمع"],
  ["die Möbel","الأثاث","جمع"],
  ["tragen","يشيل","فعل شاذ: du trägst"],
  ["die Klingel","الجرس","مؤنث"],
  ["der Lärm","الضوضاء","مذكر"],
  ["sich beschweren","يشتكي","فعل انعكاسي"],
  ["die Mülltonne","سلة الزبالة","مؤنث"],
  ["helfen","يساعد","فعل شاذ: du hilfst"],
  ["die Hausordnung","نظام البيت","مؤنث"]
 ],
 "grammar":{
  "t":"حروف المكان: in / auf / neben + Dativ و Akkusativ",
  "b":"لو بتقول فين (مكان ثابت) استخدم Dativ: Die Möbel stehen im Wohnzimmer. · Das Bild hängt an der Wand. ولو بتقول رايح فين استخدم Akkusativ: Ich stelle die Möbel ins Wohnzimmer.",
  "table":{"h":["فين؟ (Dativ)","رايح فين؟ (Akkusativ)"],"r":[["im Zimmer","ins Zimmer"],["auf dem Tisch","auf den Tisch"],["neben der Tür","neben die Tür"]]}
 },
 "dialog":{
  "t":"يوم النقل",
  "lines":[
   ["Nachbar","Guten Tag! Sie sind neu hier, oder?","نهارك سعيد! حضرتك جديد هنا، صح؟"],
   ["Ahmed","Ja, ich bin heute eingezogen. Ich heiße Ahmed.","أيوه، أنا نقلت النهارده. اسمي أحمد."],
   ["Nachbar","Willkommen! Kann ich Ihnen helfen? Die Möbel sind schwer.","أهلاً بيك! أقدر أساعدك؟ الأثاث تقيل."],
   ["Ahmed","Sehr gern. Die Kisten kommen ins Wohnzimmer.","بكل سرور. الكراتين رايحة الصالة."],
   ["Nachbar","Achtung: Ab 22 Uhr gilt die Hausordnung, kein Lärm.","خد بالك: من 10 بالليل نظام البيت، مفيش صوت."],
   ["Ahmed","Danke für den Hinweis. Die Klingel funktioniert noch nicht.","شكرًا على التنبيه. الجرس لسه مش شغال."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصح لما تقول الموبيليا رايحة فين؟","o":["Die Möbel kommen ins Wohnzimmer.","Die Möbel kommen im Wohnzimmer.","Die Möbel kommen in dem Wohnzimmer.","Die Möbel kommen auf Wohnzimmer."],"a":0},
  {"k":"fill","q":"Die Möbel stehen ___ Wohnzimmer.","a":"im","hint":"in + dem = im (مكان ثابت)"},
  {"k":"fill","q":"Können Sie mir ___? (helfen)","a":"helfen","hint":"مع können الفعل زي ما هو"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","gilt","Ab","Uhr","22","Hausordnung"],"a":"Ab 22 Uhr gilt die Hausordnung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Nachbarn sind sehr freundlich."}
 ],
 "speak":"Ich bin heute eingezogen. Die Kisten kommen ins Wohnzimmer."
},
{
 "id":"a2-13","level":"A2","n":13,
 "de":"Ein Termin beim Amt","ar":"ميعاد في المصلحة",
 "goal":"تتفق على ميعاد، تأجّله، وتفهم الأوراق المطلوبة.",
 "vocab":[
  ["der Termin","الميعاد","مذكر"],
  ["verschieben","يأجّل","فعل شاذ: du verschiebst"],
  ["die Unterlagen","الأوراق","جمع دايمًا"],
  ["das Formular","الاستمارة","محايد"],
  ["die Bestätigung","التأكيد","مؤنث"],
  ["erreichbar sein","يكون متاح","Ich bin erreichbar."],
  ["der Schalter","الشباك","مذكر"],
  ["die Wartezeit","وقت الانتظار","مؤنث"],
  ["der Beamte","الموظف الحكومي","مذكر"],
  ["notwendig","ضروري","صفة"]
 ],
 "grammar":{
  "t":"الجملة التابعة بـ dass",
  "b":"بعد أفعال زي sagen و denken و glauben بنستخدم dass والفعل بيروح الآخر: Ich glaube, dass ich einen Termin brauche. · Er sagt, dass die Unterlagen notwendig sind.",
  "table":{"h":["الجملة","معناها"],"r":[["Ich glaube, dass ich einen Termin brauche.","أعتقد إني محتاج ميعاد."],["Sie sagt, dass das Formular notwendig ist.","هي بتقول إن الاستمارة ضرورية."],["Ich hoffe, dass es schnell geht.","أتمنى إنه يخلص بسرعة."]]}
 },
 "dialog":{
  "t":"مكالمة مع المصلحة",
  "lines":[
   ["Ahmed","Guten Tag. Ich möchte einen Termin verschieben.","نهارك سعيد. عايز أجّل ميعاد."],
   ["Beamtin","Wie ist Ihr Name und die Nummer?","اسمك والرقم إيه؟"],
   ["Ahmed","Ahmed Hassan, Nummer 4711. Ich glaube, dass ich krank bin.","أحمد حسن، رقم 4711. أعتقد إني تعبان."],
   ["Beamtin","Kein Problem. Welche Unterlagen haben Sie?","مفيش مشكلة. إيه الأوراق اللي معاك؟"],
   ["Ahmed","Ausweis, Anmeldung und das Formular. Ist noch etwas notwendig?","إثبات هوية وتسجيل سكن والاستمارة. فيه حاجة تانية ضرورية؟"],
   ["Beamtin","Nein. Der neue Termin ist am Montag um 9 Uhr, Schalter 3.","لأ. الميعاد الجديد يوم الاتنين الساعة 9، شباك 3."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تقول «أعتقد إني محتاج ميعاد»؟","o":["Ich glaube, dass ich einen Termin brauche.","Ich glaube, dass ich brauche einen Termin.","Ich glaube, dass ich einen Termin brauchen.","Ich glaube, ich dass einen Termin brauche."],"a":0},
  {"k":"fill","q":"Ich glaube, ___ das Formular notwendig ist.","a":"dass","hint":"الجملة التابعة"},
  {"k":"fill","q":"Ich möchte den Termin ___.","a":"verschieben","hint":"يأجّل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["einen","brauche","dass","ich","Termin","Ich","glaube"],"a":"Ich glaube dass ich einen Termin brauche"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der neue Termin ist am Montag."}
 ],
 "speak":"Ich glaube, dass ich einen neuen Termin brauche."
},
{
 "id":"a2-14","level":"A2","n":14,
 "de":"Reklamation im Geschäft","ar":"شكوى وإرجاع",
 "goal":"ترجّع حاجة، تشرح العيب، وتطلب استرجاع الفلوس.",
 "vocab":[
  ["die Reklamation","الشكوى","مؤنث"],
  ["defekt","عيب / بايظ","صفة"],
  ["umtauschen","يستبدل","فعل منفصل"],
  ["der Kassenzettel","إيصال الشراء","مذكر"],
  ["die Garantie","الضمان","مؤنث"],
  ["zurückgeben","يرجّع","فعل منفصل"],
  ["die Rückerstattung","استرجاع الفلوس","مؤنث"],
  ["kaputt","مكسور","صفة"],
  ["die Frist","المهلة","مؤنث"],
  ["sich entschuldigen","يعتذر","فعل انعكاسي"]
 ],
 "grammar":{
  "t":"Perfekt مع sein (الحركة والتغيّر)",
  "b":"بعض الأفعال بتاخد sein مش haben: gehen، fahren، kommen، aufstehen، passieren. أمثلة: Ich bin zum Geschäft gegangen. · Das ist gestern passiert. والباقي haben: Ich habe das Handy gekauft.",
  "table":{"h":["الجملة","معناها"],"r":[["Ich bin zum Geschäft gegangen.","رحت المحل."],["Das ist gestern passiert.","ده حصل امبارح."],["Ich habe das Handy gekauft.","أنا اشتريت الموبايل."]]}
 },
 "dialog":{
  "t":"في المحل",
  "lines":[
   ["Ahmed","Guten Tag. Ich möchte dieses Handy zurückgeben.","نهارك سعيد. عايز أرجّع الموبايل ده."],
   ["Verkäufer","Was ist das Problem?","المشكلة إيه؟"],
   ["Ahmed","Es ist defekt. Der Bildschirm ist kaputt.","فيه عيب. الشاشة مكسورة."],
   ["Verkäufer","Haben Sie den Kassenzettel?","معاك إيصال الشراء؟"],
   ["Ahmed","Ja, hier. Ich habe es vor drei Tagen gekauft.","أيوه، اتفضل. اشتريته من تلات أيام."],
   ["Verkäufer","Die Garantie gilt. Sie bekommen eine Rückerstattung.","الضمان ساري. هتاخد استرجاع فلوس."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الجملة الصح؟","o":["Ich bin zum Geschäft gegangen.","Ich habe zum Geschäft gegangen.","Ich bin zum Geschäft gehen.","Ich habe gegangen zum Geschäft."],"a":0},
  {"k":"fill","q":"Das ___ gestern passiert.","a":"ist","hint":"passieren بياخد sein"},
  {"k":"fill","q":"Haben Sie den ___?","a":"Kassenzettel","hint":"إيصال الشراء"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Bildschirm","Der","kaputt"],"a":"Der Bildschirm ist kaputt"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Garantie gilt noch."}
 ],
 "speak":"Das Handy ist defekt. Ich möchte es zurückgeben."
},
{
 "id":"a2-15","level":"A2","n":15,
 "de":"Bewerbung und Vorstellung","ar":"التقديم على شغل",
 "goal":"تكتب وتقول تعريف بنفسك في مقابلة شغل بسيطة، وتسأل عن التفاصيل.",
 "vocab":[
  ["die Bewerbung","طلب التقديم","مؤنث"],
  ["der Lebenslauf","السيرة الذاتية","مذكر"],
  ["die Stelle","الوظيفة","مؤنث"],
  ["sich bewerben","يقدّم على شغل","فعل انعكاسي: ich bewerbe mich"],
  ["die Ausbildung","التعليم المهني","مؤنث"],
  ["die Stärke","نقطة القوة","مؤنث"],
  ["zuverlässig","موثوق","صفة"],
  ["die Teamarbeit","العمل الجماعي","مؤنث"],
  ["die Arbeitszeit","وقت الشغل","مؤنث"],
  ["sich vorstellen","يعرّف بنفسه","فعل انعكاسي"]
 ],
 "grammar":{
  "t":"المقارنة: besser / am besten",
  "b":"لما تقارن نفسك أو تشرح تفضيل: Ich arbeite besser im Team. · Am besten arbeite ich morgens. الصفات: gut ← besser ← am besten، و gern ← lieber ← am liebsten.",
  "table":{"h":["الصفة","المقارنة","الأعلى"],"r":[["gut","besser","am besten"],["gern","lieber","am liebsten"],["viel","mehr","am meisten"]]}
 },
 "dialog":{
  "t":"مقابلة شغل",
  "lines":[
   ["Chef","Guten Tag. Stellen Sie sich bitte vor.","نهارك سعيد. عرّفني بنفسك لو سمحت."],
   ["Ahmed","Ich heiße Ahmed Hassan. Ich habe mich für die Stelle beworben.","اسمي أحمد حسن. أنا قدّمت على الوظيفة."],
   ["Chef","Welche Erfahrung haben Sie?","عندك إيه من خبرة؟"],
   ["Ahmed","Ich habe eine Ausbildung im Verkauf und zwei Jahre Erfahrung.","عندي تعليم مهني في البيع وسنتين خبرة."],
   ["Chef","Was sind Ihre Stärken?","إيه نقاط قوتك؟"],
   ["Ahmed","Ich bin zuverlässig und arbeite am besten im Team.","أنا موثوق وبشتغل أحسن في فريق."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى zuverlässig؟","o":["موثوق","سريع","غالي","جديد"],"a":0},
  {"k":"fill","q":"Ich habe mich für die Stelle ___.","a":"beworben","hint":"Partizip II من sich bewerben"},
  {"k":"fill","q":"Am ___ arbeite ich im Team.","a":"besten","hint":"أعلى درجة من gut"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["mich","Ich","beworben","habe"],"a":"Ich habe mich beworben"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Was sind Ihre Stärken?"}
 ],
 "speak":"Ich bin zuverlässig und arbeite am besten im Team."
}
]
