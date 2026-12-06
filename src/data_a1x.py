# -*- coding: utf-8 -*-
# دروس A1 إضافية — مواقف الحياة اليومية (النسخة 2.0)

L = [
{
 "id":"a1-6","level":"A1","n":6,
 "de":"Am Flughafen","ar":"في المطار",
 "goal":"تعمل تشيك إن، تسأل عن البوابة، وتفهم لو الرحلة اتأخرت.",
 "vocab":[
  ["der Flughafen","المطار","مذكر: der"],
  ["das Flugzeug","الطيارة","محايد: das"],
  ["der Flug","الرحلة الجوية","مذكر"],
  ["das Ticket","التذكرة","محايد"],
  ["der Koffer","الشنطة","مذكر"],
  ["der Pass","جواز السفر","مذكر"],
  ["einchecken","يعمل تشيك إن","فعل منفصل: ich checke ein"],
  ["der Abflug","الإقلاع / المغادرة","مذكر"],
  ["das Gate","بوابة الطيران","محايد"],
  ["die Verspätung","التأخير","مؤنث: die"]
 ],
 "grammar":{
  "t":"الأفعال المنفصلة (trennbare Verben)",
  "b":"أفعال زي einchecken و abfliegen بيتقسموا: الجزء الأول بياخد التصريف، والبادئة (ein / ab) بتروح آخر الجملة. أمثلة: Ich checke ein. · Der Flug fliegt um 9 Uhr ab. ولو سألت، الفعل بييجي الأول: Wann fliegt der Flug ab?",
  "table":{"h":["الجملة","معناها"],"r":[["Ich checke um acht Uhr ein.","أنا بعمل تشيك إن الساعة 8."],["Der Flug fliegt um neun Uhr ab.","الرحلة بتقلع الساعة 9."],["Wann steigst du ein?","إمتى بتركب؟"]]}
 },
 "dialog":{
  "t":"عند التشيك إن",
  "lines":[
   ["Ahmed","Guten Tag! Ich möchte einchecken.","نهارك سعيد! عايز أعمل تشيك إن."],
   ["Mitarbeiterin","Guten Tag. Ihren Pass, bitte.","نهارك سعيد. جواز السفر، لو سمحت."],
   ["Ahmed","Hier bitte. Mein Koffer ist groß.","اتفضل. الشنطة بتاعتي كبيرة."],
   ["Mitarbeiterin","Kein Problem. Der Flug hat 20 Minuten Verspätung.","مفيش مشكلة. الرحلة متأخرة 20 دقيقة."],
   ["Ahmed","Und wo ist das Gate?","وفين البوابة؟"],
   ["Mitarbeiterin","Gate B12. Der Abflug ist um 15 Uhr.","بوابة B12. الإقلاع الساعة 3 العصر."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى Verspätung؟","o":["التأخير","الإقلاع","الشنطة","البوابة"],"a":0},
  {"k":"fill","q":"Ich ___ um acht Uhr ___. (einchecken)","a":"checke ein","hint":"الفعل المنفصل: التصريف في المكان التاني، والبادئة آخر الجملة"},
  {"k":"fill","q":"Der Flug ___ um neun Uhr ab.","a":"fliegt","hint":"من الفعل abfliegen"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ein","Ich","checke"],"a":"Ich checke ein"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wo ist das Gate?"}
 ],
 "speak":"Ich möchte einchecken. Wo ist das Gate?"
},
{
 "id":"a1-7","level":"A1","n":7,
 "de":"Im Hotel","ar":"في الفندق",
 "goal":"تحجز أوضة، تسأل عن الفطار، وتدفع الحساب.",
 "vocab":[
  ["das Hotel","الفندق","محايد"],
  ["das Zimmer","الأوضة","محايد"],
  ["die Rezeption","الاستقبال","مؤنث"],
  ["der Schlüssel","المفتاح","مذكر"],
  ["die Nacht","الليلة","مؤنث: zwei Nächte"],
  ["die Reservierung","الحجز","مؤنث"],
  ["das Frühstück","الفطار","محايد"],
  ["der Aufzug","الأسانسير","مذكر"],
  ["frei","فاضي / متاح","Das Zimmer ist frei."],
  ["bezahlen","يدفع","فعل منتظم"]
 ],
 "grammar":{
  "t":"الفعل möchten (أريد / أحب)",
  "b":"möchten أسلوب مؤدب لطلب حاجة. تصريفه: ich möchte، du möchtest، er/sie möchte، wir möchten، ihr möchtet، sie/Sie möchten. وبعده المفعول في حالة Akkusativ: Ich möchte ein Zimmer. / Ich möchte einen Kaffee.",
  "table":{"h":["الضمير","möchten"],"r":[["ich","möchte"],["du","möchtest"],["er / sie / es","möchte"],["wir","möchten"],["ihr","möchtet"],["sie / Sie","möchten"]]}
 },
 "dialog":{
  "t":"في الاستقبال",
  "lines":[
   ["Ahmed","Guten Abend. Ich habe eine Reservierung.","مساء الخير. عندي حجز."],
   ["Rezeption","Guten Abend. Wie ist Ihr Name?","مساء الخير. اسم حضرتك إيه؟"],
   ["Ahmed","Ahmed Hassan. Ich möchte ein Zimmer für zwei Nächte.","أحمد حسن. عايز أوضة لمدة ليلتين."],
   ["Rezeption","Ein Einzelzimmer ist frei. Mit Frühstück?","فيه أوضة فردية فاضية. بالفطار؟"],
   ["Ahmed","Ja, gern. Was kostet die Nacht?","أيوه، لو سمحت. الليلة بكام؟"],
   ["Rezeption","60 Euro. Der Aufzug ist dort links.","60 يورو. الأسانسير هناك على الشمال."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تقول «عايز أوضة» بأدب؟","o":["Ich möchte ein Zimmer.","Ich bin ein Zimmer.","Ich habe ein Zimmer.","Ich gehe ein Zimmer."],"a":0},
  {"k":"fill","q":"Ich ___ ein Zimmer für zwei Nächte.","a":"möchte","hint":"من الفعل möchten"},
  {"k":"fill","q":"Das Zimmer ___ 60 Euro.","a":"kostet","hint":"من الفعل kosten"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ein","möchte","Ich","Zimmer"],"a":"Ich möchte ein Zimmer"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ist das Frühstück inklusive?"}
 ],
 "speak":"Ich möchte ein Zimmer für zwei Nächte."
},
{
 "id":"a1-8","level":"A1","n":8,
 "de":"Wohnung suchen","ar":"تدور على سكن",
 "goal":"تسأل عن أوضة أو شقة، تفهم الإيجار، وتعرف إيه اللي موجود في المكان.",
 "vocab":[
  ["die Wohnung","الشقة","مؤنث"],
  ["das Haus","البيت","محايد"],
  ["die Miete","الإيجار","مؤنث"],
  ["der Vermieter","المالك / صاحب المكان","مذكر"],
  ["die Küche","المطبخ","مؤنث"],
  ["das Bad","الحمام","محايد"],
  ["der Balkon","البلكونة","مذكر"],
  ["möbliert","مفروش","صفة"],
  ["die Anzeige","الإعلان","مؤنث"],
  ["die Nebenkosten","مصاريف إضافية","جمع دايمًا"]
 ],
 "grammar":{
  "t":"التعبير es gibt (فيه / موجود)",
  "b":"عشان تقول فيه إيه في المكان: es gibt + Akkusativ. أمثلة: Es gibt eine Küche. · Es gibt einen Balkon. · Es gibt kein Bad. (النفي بـ kein). لاحظ إن المفعول بيتغيّر: eine / einen / ein.",
  "table":{"h":["الجملة","معناها"],"r":[["Es gibt eine Küche.","فيه مطبخ."],["Es gibt einen Balkon.","فيه بلكونة."],["Es gibt kein Bad.","مفيش حمام."]]}
 },
 "dialog":{
  "t":"معاينة شقة",
  "lines":[
   ["Ahmed","Guten Tag. Ich rufe wegen der Anzeige an.","نهارك سعيد. باتصل بخصوص الإعلان."],
   ["Vermieterin","Guten Tag. Die Wohnung ist noch frei.","نهارك سعيد. الشقة لسه فاضية."],
   ["Ahmed","Wie viele Zimmer hat die Wohnung?","الشقة فيها كام أوضة؟"],
   ["Vermieterin","Zwei Zimmer, eine Küche und ein Bad.","أوضتين ومطبخ وحمام."],
   ["Ahmed","Gibt es einen Balkon? Und wie hoch ist die Miete?","فيه بلكونة؟ والإيجار كام؟"],
   ["Vermieterin","Ja, es gibt einen Balkon. Die Miete ist 700 Euro.","أيوه، فيه بلكونة. الإيجار 700 يورو."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الجملة الصح؟","o":["Es gibt einen Balkon.","Es gibt ein Balkon.","Es gibt eine Balkon.","Es gibt Balkon einen."],"a":0},
  {"k":"fill","q":"Es ___ eine Küche und ein Bad.","a":"gibt","hint":"من es gibt"},
  {"k":"fill","q":"Ich suche ___ Wohnung mit zwei Zimmern.","a":"eine","hint":"مؤنث نكرة في Akkusativ"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["einen","gibt","Es","Balkon"],"a":"Es gibt einen Balkon"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie hoch ist die Miete?"}
 ],
 "speak":"Ich suche eine Wohnung mit zwei Zimmern."
},
{
 "id":"a1-9","level":"A1","n":9,
 "de":"Im Restaurant","ar":"في المطعم",
 "goal":"تطلب أكل، تسأل عن الحساب، وتتكلم بأدب مع الجرسون.",
 "vocab":[
  ["das Restaurant","المطعم","محايد"],
  ["die Speisekarte","قائمة الأكل","مؤنث"],
  ["der Kellner","الجرسون","مذكر"],
  ["bestellen","يطلب","فعل منتظم"],
  ["das Essen","الأكل","محايد"],
  ["die Rechnung","الحساب / الفاتورة","مؤنث"],
  ["das Wasser","المية","محايد"],
  ["der Tisch","الترابيزة","مذكر"],
  ["lecker","لذيذ","صفة شائعة"],
  ["zusammen","مع بعض","Wir zahlen zusammen."]
 ],
 "grammar":{
  "t":"حالة Akkusativ مع أداة النكرة",
  "b":"لما تطلب حاجة، المفعول بيبقى في Akkusativ: المذكر ein ← einen، والمؤنث eine ← eine، والمحايد ein ← ein. أمثلة: Ich nehme einen Kaffee. · Ich nehme eine Suppe. · Ich nehme ein Wasser.",
  "table":{"h":["النوع","Nominativ","Akkusativ"],"r":[["مذكر","ein","einen"],["مؤنث","eine","eine"],["محايد","ein","ein"]]}
 },
 "dialog":{
  "t":"في المطعم",
  "lines":[
   ["Kellner","Guten Abend. Möchten Sie bestellen?","مساء الخير. تحب تطلب؟"],
   ["Ahmed","Ja. Ich nehme eine Suppe und einen Salat.","أيوه. هاخد شوربة وسلطة."],
   ["Kellner","Und zu trinken?","وللشرب؟"],
   ["Ahmed","Ein Wasser, bitte.","مية، لو سمحت."],
   ["Kellner","Sehr gern. Das Essen kommt gleich.","بكل سرور. الأكل جاي حالًا."],
   ["Ahmed","Danke. Die Rechnung, bitte, wenn es geht.","شكرًا. الحساب لو سمحت لما تخلص."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تطلب قهوة صح؟","o":["Ich nehme einen Kaffee.","Ich nehme eine Kaffee.","Ich nehme ein Kaffee.","Ich nehme Kaffee einen."],"a":0},
  {"k":"fill","q":"Ich nehme ___ Suppe.","a":"eine","hint":"مؤنث في Akkusativ"},
  {"k":"fill","q":"Die ___, bitte!","a":"Rechnung","hint":"الحساب"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["einen","nehme","Ich","Salat"],"a":"Ich nehme einen Salat"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das Essen ist sehr lecker."}
 ],
 "speak":"Ich möchte bestellen: eine Suppe und ein Wasser."
},
{
 "id":"a1-10","level":"A1","n":10,
 "de":"Mit Bus und Bahn","ar":"المواصلات",
 "goal":"تسأل عن المحطة، تركب وتنزل، وتعرف تغيّر القطر.",
 "vocab":[
  ["der Bus","الأتوبيس","مذكر"],
  ["die U-Bahn","المترو","مؤنث"],
  ["der Zug","القطر","مذكر"],
  ["die Haltestelle","موقف الأتوبيس","مؤنث"],
  ["der Bahnhof","محطة القطر","مذكر"],
  ["einsteigen","يركب","فعل منفصل: ich steige ein"],
  ["aussteigen","ينزل","فعل منفصل"],
  ["umsteigen","يغيّر","فعل منفصل"],
  ["die Fahrkarte","تذكرة السفر","مؤنث"],
  ["pünktlich","في الميعاد","صفة"]
 ],
 "grammar":{
  "t":"einsteigen / aussteigen / umsteigen",
  "b":"التلاتة أفعال منفصلة: البادئة (ein / aus / um) بتروح آخر الجملة. Ich steige am Hauptbahnhof um. ولما تسأل: Wo steige ich um? وكمان بنقول mit dem Bus / mit der U-Bahn (حالة Dativ بعد mit).",
  "table":{"h":["الجملة","معناها"],"r":[["Ich steige in den Bus ein.","أنا بركب الأتوبيس."],["Ich steige am Markt aus.","بنزل عند السوق."],["Ich steige am Bahnhof um.","بغيّر عند المحطة."]]}
 },
 "dialog":{
  "t":"عند المحطة",
  "lines":[
   ["Ahmed","Entschuldigung, wo ist die Haltestelle?","لو سمحت، فين الموقف؟"],
   ["Frau","Gehen Sie geradeaus, dann links.","امشي على طول، بعدين شمال."],
   ["Ahmed","Fährt der Bus zum Bahnhof?","الأتوبيس بيروح لمحطة القطر؟"],
   ["Frau","Ja, Linie 5. Sie müssen am Markt umsteigen.","أيوه، خط 5. لازم تغيّر عند السوق."],
   ["Ahmed","Wo kaufe ich eine Fahrkarte?","أشتري التذكرة منين؟"],
   ["Frau","Im Bus oder am Automaten.","في الأتوبيس أو من الماكينة."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى umsteigen؟","o":["يغيّر وسيلة المواصلات","يركب","ينزل","يدفع"],"a":0},
  {"k":"fill","q":"Ich ___ am Hauptbahnhof ___. (umsteigen)","a":"steige um","hint":"الفعل المنفصل"},
  {"k":"fill","q":"Der Zug fährt ___ 10 Uhr.","a":"um","hint":"قبل الساعة بنستخدم um"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ein","Ich","steige"],"a":"Ich steige ein"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wo muss ich umsteigen?"}
 ],
 "speak":"Wo muss ich umsteigen?"
}
]

L += [
{
 "id":"a1-11","level":"A1","n":11,
 "de":"Einkaufen","ar":"التسوّق",
 "goal":"تشتري حاجة، تسأل عن السعر والمقاس، وتدفع بالكارت.",
 "vocab":[
  ["der Supermarkt","السوبر ماركت","مذكر"],
  ["der Preis","السعر","مذكر"],
  ["teuer","غالي","صفة"],
  ["günstig","رخيص / مناسب","صفة"],
  ["die Größe","المقاس","مؤنث"],
  ["anprobieren","يقيس / يجرب","فعل منفصل: ich probiere an"],
  ["die Kasse","الكاشير","مؤنث"],
  ["die Tüte","الكيس","مؤنث"],
  ["mit Karte","بالكارت","طريقة دفع"],
  ["das Sonderangebot","عرض خاص","محايد"]
 ],
 "grammar":{
  "t":"المقارنة: teuer ← teurer ← am teuersten",
  "b":"لما تقارن الأسعار: الصفة بتاخد er للمقارنة و am ...sten للأعلى. teuer ← teurer ← am teuersten، و günstig ← günstiger ← am günstigsten. أمثلة: Das Hemd ist teurer als die Hose. · Diese Jacke ist am günstigsten.",
  "table":{"h":["الصفة","المقارنة","الأعلى"],"r":[["teuer","teurer","am teuersten"],["günstig","günstiger","am günstigsten"],["groß","größer","am größten"]]}
 },
 "dialog":{
  "t":"في المحل",
  "lines":[
   ["Ahmed","Entschuldigung, was kostet dieses Hemd?","لو سمحت، القميص ده بكام؟"],
   ["Verkäufer","Es kostet 25 Euro. Es ist im Sonderangebot.","بـ25 يورو. عليه عرض خاص."],
   ["Ahmed","Das ist günstig. Haben Sie es in Größe M?","ده رخيص. عندك منه مقاس M؟"],
   ["Verkäufer","Ja. Möchten Sie es anprobieren?","أيوه. تحب تقيسه؟"],
   ["Ahmed","Ja, gern. Wo ist die Kasse?","أيوه لو سمحت. الكاشير فين؟"],
   ["Verkäufer","Dort rechts. Sie können mit Karte zahlen.","هناك على اليمين. تقدر تدفع بالكارت."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى günstig؟","o":["رخيص / مناسب","غالي","كبير","جديد"],"a":0},
  {"k":"fill","q":"Was ___ dieses Hemd?","a":"kostet","hint":"من الفعل kosten"},
  {"k":"fill","q":"Ich möchte es ___. (anprobieren)","a":"anprobieren","hint":"مع möchten الفعل بييجي آخر الجملة زي ما هو"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["mit","Ich","zahle","Karte"],"a":"Ich zahle mit Karte"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das ist zu teuer."}
 ],
 "speak":"Was kostet das? Ich zahle mit Karte."
},
{
 "id":"a1-12","level":"A1","n":12,
 "de":"Beim Arzt","ar":"عند الدكتور",
 "goal":"تقول إنك تعبان، توصف الأعراض، وتفهم تعليمات الدوا.",
 "vocab":[
  ["der Arzt","الدكتور","مذكر: die Ärztin"],
  ["die Praxis","العيادة","مؤنث"],
  ["der Termin","الميعاد","مذكر"],
  ["krank","تعبان / مريض","صفة"],
  ["das Fieber","الحرارة","محايد"],
  ["der Husten","الكحة","مذكر"],
  ["die Kopfschmerzen","صداع","جمع دايمًا"],
  ["die Tablette","القرص / الحباية","مؤنث"],
  ["das Rezept","الروشتة","محايد"],
  ["sich fühlen","يحس","فعل انعكاسي: ich fühle mich"]
 ],
 "grammar":{
  "t":"عندي وجع: Ich habe ...",
  "b":"لتوصيف الأعراض بنستخدم Ich habe + Akkusativ: Ich habe Fieber. · Ich habe Husten. · Ich habe Kopfschmerzen. ولو عايز تقول بتوجعك فين: Mir tut der Kopf weh. · Mir tun die Beine weh. (جمع بـ tun).",
  "table":{"h":["الجملة","معناها"],"r":[["Ich habe Fieber.","عندي حرارة."],["Mir tut der Kopf weh.","دماغي بتوجعني."],["Mir tun die Beine weh.","رجليّا بتوجعني."]]}
 },
 "dialog":{
  "t":"في العيادة",
  "lines":[
   ["Arzt","Guten Tag. Was fehlt Ihnen?","نهارك سعيد. إيه اللي تعبانك؟"],
   ["Ahmed","Ich fühle mich nicht gut. Ich habe Fieber und Husten.","حاسس إني مش كويس. عندي حرارة وكحة."],
   ["Arzt","Seit wann?","من إمتى؟"],
   ["Ahmed","Seit drei Tagen. Und ich habe Kopfschmerzen.","من تلات أيام. وعندي صداع."],
   ["Arzt","Sie brauchen Tabletten und Ruhe. Hier ist das Rezept.","محتاج أقراص وراحة. اتفضل الروشتة."],
   ["Ahmed","Danke. Wann muss ich wiederkommen?","شكرًا. لازم أرجع إمتى؟"]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تقول «عندي حرارة»؟","o":["Ich habe Fieber.","Ich bin Fieber.","Ich gehe Fieber.","Ich mache Fieber."],"a":0},
  {"k":"fill","q":"Ich fühle ___ nicht gut.","a":"mich","hint":"فعل انعكاسي مع ich"},
  {"k":"fill","q":"Ich brauche einen ___.","a":"Termin","hint":"ميعاد"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Kopfschmerzen","habe","Ich"],"a":"Ich habe Kopfschmerzen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich fühle mich nicht gut."}
 ],
 "speak":"Ich habe Fieber und Kopfschmerzen."
},
{
 "id":"a1-13","level":"A1","n":13,
 "de":"Bei der Bank","ar":"في البنك",
 "goal":"تفتح حساب، تسأل عن الرسوم، وتسحب فلوس.",
 "vocab":[
  ["die Bank","البنك","مؤنث"],
  ["das Konto","الحساب البنكي","محايد"],
  ["eröffnen","يفتح (حساب)","فعل منتظم"],
  ["die Karte","الكارت","مؤنث"],
  ["abheben","يسحب فلوس","فعل منفصل: ich hebe ab"],
  ["überweisen","يحوّل","فعل منفصل"],
  ["die Gebühr","الرسوم","مؤنث"],
  ["der Automat","الماكينة","مذكر"],
  ["das Geld","الفلوس","محايد"],
  ["die Unterschrift","التوقيع","مؤنث"]
 ],
 "grammar":{
  "t":"أفعال البنك المنفصلة",
  "b":"abheben و überweisen أفعال منفصلة: Ich hebe 100 Euro ab. · Ich überweise das Geld morgen. ولما تسأل: Kann ich hier Geld abheben? ولاحظ المبلغ بعد abheben في Akkusativ: Ich hebe einen Betrag ab.",
  "table":{"h":["الجملة","معناها"],"r":[["Ich möchte ein Konto eröffnen.","عايز أفتح حساب."],["Ich hebe 100 Euro ab.","بسحب 100 يورو."],["Ich überweise das Geld.","بحوّل الفلوس."]]}
 },
 "dialog":{
  "t":"في البنك",
  "lines":[
   ["Ahmed","Guten Tag. Ich möchte ein Konto eröffnen.","نهارك سعيد. عايز أفتح حساب."],
   ["Berater","Guten Tag. Haben Sie einen Pass und eine Anmeldung?","نهارك سعيد. معاك جواز السفر وإثبات سكن؟"],
   ["Ahmed","Ja, hier bitte. Kostet das Konto Gebühren?","أيوه، اتفضل. الحساب عليه رسوم؟"],
   ["Berater","Nein, das Konto ist kostenlos. Sie bekommen eine Karte.","لأ، الحساب مجاني. هتاخد كارت."],
   ["Ahmed","Kann ich hier Geld abheben?","أقدر أسحب فلوس من هنا؟"],
   ["Berater","Ja, am Automaten draußen. Mit Karte und PIN.","أيوه، من الماكينة برة. بالكارت والرقم السري."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى abheben؟","o":["يسحب فلوس","يحوّل","يفتح حساب","يدفع"],"a":0},
  {"k":"fill","q":"Ich möchte ein Konto ___.","a":"eröffnen","hint":"يفتح حساب"},
  {"k":"fill","q":"Ich ___ 100 Euro ___. (abheben)","a":"hebe ab","hint":"فعل منفصل"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Geld","Ich","abhebe"],"a":"Ich hebe Geld ab"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich möchte ein Konto eröffnen."}
 ],
 "speak":"Ich möchte ein Konto eröffnen."
},
{
 "id":"a1-14","level":"A1","n":14,
 "de":"Am Telefon","ar":"على التليفون",
 "goal":"ترد على التليفون، تسأل عن حد، وتسيب رسالة.",
 "vocab":[
  ["das Telefon","التليفون","محايد"],
  ["anrufen","يتصل","فعل منفصل: ich rufe an"],
  ["die Nachricht","الرسالة","مؤنث"],
  ["zurückrufen","يعاود الاتصال","فعل منفصل"],
  ["der Anrufbeantworter","الرد الآلي","مذكر"],
  ["besetzt","مشغول","صفة"],
  ["die Nummer","الرقم","مؤنث"],
  ["sprechen","يتكلم","فعل شاذ: du sprichst"],
  ["warten","يستنى","فعل منتظم"],
  ["der Termin","الميعاد","مذكر"]
 ],
 "grammar":{
  "t":"anrufen و zurückrufen",
  "b":"فعل anrufen منفصل: Ich rufe dich morgen an. ولما تيجي مع modal زي können، الفعل بيرجع زي ما هو في آخر الجملة: Kann ich später anrufen? لاحظ الفرق: Ich rufe an (منفصل) · Ich möchte anrufen (ماينفصلش مع modal).",
  "table":{"h":["الجملة","معناها"],"r":[["Ich rufe dich morgen an.","هاتصل بيك بكرة."],["Kann ich später anrufen?","أقدر أتصل بعدين؟"],["Ich rufe zurück.","هعاود الاتصال."]]}
 },
 "dialog":{
  "t":"مكالمة",
  "lines":[
   ["Ahmed","Guten Tag, hier spricht Ahmed Hassan.","نهارك سعيد، أنا أحمد حسن."],
   ["Frau","Guten Tag. Was kann ich für Sie tun?","نهارك سعيد. أقدر أساعدك بإيه؟"],
   ["Ahmed","Ich möchte einen Termin für Montag.","عايز ميعاد يوم الاتنين."],
   ["Frau","Einen Moment, bitte. Die Leitung ist besetzt.","لحظة لو سمحت. الخط مشغول."],
   ["Ahmed","Kein Problem. Können Sie mich zurückrufen?","مفيش مشكلة. تقدري تعاودي الاتصال بيا؟"],
   ["Frau","Ja, gern. Wie ist Ihre Nummer?","أيوه بكل سرور. رقمك كام؟"]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى besetzt؟","o":["مشغول","مفتوح","متأخر","مجاني"],"a":0},
  {"k":"fill","q":"Ich ___ dich morgen ___. (anrufen)","a":"rufe an","hint":"فعل منفصل"},
  {"k":"fill","q":"Können Sie mich ___? (zurückrufen)","a":"zurückrufen","hint":"مع können الفعل ما بينفصلش"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["später","Kann","anrufen","ich"],"a":"Kann ich später anrufen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wie ist Ihre Nummer?"}
 ],
 "speak":"Ich möchte einen Termin. Können Sie mich zurückrufen?"
},
{
 "id":"a1-15","level":"A1","n":15,
 "de":"Freunde treffen","ar":"مقابلة الأصحاب",
 "goal":"تتفق مع صاحبك على الخروج، تقترح وقت ومكان، وتعتذر لو مشغول.",
 "vocab":[
  ["der Freund","الصاحب","مذكر: die Freundin"],
  ["treffen","يقابل","فعل شاذ: du triffst"],
  ["die Zeit","الوقت","مؤنث"],
  ["frei haben","يكون فاضي","Ich habe frei."],
  ["die Lust","الرغبة","Lust haben = يكون عايز"],
  ["vorschlagen","يقترح","فعل منفصل: ich schlage vor"],
  ["leider","للأسف","ظرف"],
  ["die Verabredung","الموعد / الاتفاق","مؤنث"],
  ["spät","متأخر","صفة"],
  ["das Café","الكافيه","محايد"]
 ],
 "grammar":{
  "t":"اقتراح: Wollen wir ...? / Hast du Lust ...?",
  "b":"عشان تقترح خروج: Wollen wir ins Kino gehen? أو Hast du Lust, ins Café zu gehen? وللاعتذار: Leider habe ich keine Zeit. / Ich bin leider beschäftigt. وكمان: um acht Uhr (الساعة 8) و am Freitag (يوم الجمعة).",
  "table":{"h":["الجملة","معناها"],"r":[["Wollen wir ins Kino gehen?","نروح السينما؟"],["Hast du Lust?","عندك رغبة/عايز؟"],["Leider habe ich keine Zeit.","للأسف معنديش وقت."]]}
 },
 "dialog":{
  "t":"اتفاق على خروجة",
  "lines":[
   ["Ahmed","Hallo Sara! Hast du am Freitag Zeit?","أهلاً سارة! عندك وقت يوم الجمعة؟"],
   ["Sara","Ja, ich habe frei. Was schlägst du vor?","أيوه، أنا فاضية. بتقترح إيه؟"],
   ["Ahmed","Wollen wir ins Café gehen? Um sieben Uhr?","نروح الكافيه؟ الساعة 7؟"],
   ["Sara","Gern. Aber um sieben ist es voll. Um acht?","بكل سرور. بس الساعة 7 بيكون زحمة. الساعة 8؟"],
   ["Ahmed","Perfekt. Treffen wir uns am Bahnhof?","تمام. نتقابل عند المحطة؟"],
   ["Sara","Ja. Bis Freitag!","أيوه. أشوفك الجمعة!"]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تقترح خروجة؟","o":["Wollen wir ins Kino gehen?","Ich habe keine Zeit.","Ich bin müde.","Wo ist das Kino?"],"a":0},
  {"k":"fill","q":"Leider ___ ich keine Zeit.","a":"habe","hint":"من الفعل haben"},
  {"k":"fill","q":"Ich habe am Freitag ___.","a":"frei","hint":"فاضي"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ins","Wollen","gehen","wir","Kino"],"a":"Wollen wir ins Kino gehen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Hast du am Freitag Zeit?"}
 ],
 "speak":"Wollen wir ins Café gehen? Um acht Uhr?"
}
]
