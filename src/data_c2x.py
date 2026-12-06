# -*- coding: utf-8 -*-
# دروس C2 إضافية — أسلوب وأدب ونقد (النسخة 2.5)

L = [
{
 "id":"c2-6","level":"C2","n":6,
 "de":"Stil und Register","ar":"الأسلوب والمستوى اللغوي",
 "goal":"تفرّق بين الأسلوب الرسمي والعامي، وتختار المستوى المناسب للموقف.",
 "vocab":[
  ["das Register","المستوى اللغوي","محايد"],
  ["gehoben","رفيع / فصيح","صفة"],
  ["umgangssprachlich","عامي","صفة"],
  ["die Nuance","الفارق الدقيق","مؤنث"],
  ["angemessen","مناسب","صفة"],
  ["die Wendung","التعبير / العبارة","مؤنث"],
  ["salopp","متراخٍ في الأسلوب","صفة"],
  ["die Distanz","المسافة","مؤنث"],
  ["die Anrede","طريقة المخاطبة","مؤنث"],
  ["treffend","دقيق / مناسب","صفة"]
 ],
 "grammar":{
  "t":"المستويات: gehoben / neutral / umgangssprachlich",
  "b":"نفس المعنى بثلاث مستويات: Ich bin ermüdet (gehoben) · Ich bin müde (neutral) · Ich bin total fertig (umgangssprachlich). اختيار المستوى بيعتمد على المخاطب والموقف، والخطأ فيه بيغيّر الانطباع مش المعلومة.",
  "table":{"h":["رفيع","محايد","عامي"],"r":[["Ich bin ermüdet.","Ich bin müde.","Ich bin total fertig."],["Das ist bedauerlich.","Das ist schade.","Das ist echt blöd."],["Ich möchte Sie bitten.","Bitte.","Kannst du mal?"]]}
 },
 "dialog":{
  "t":"مراجعة أسلوب",
  "lines":[
   ["Lektorin","Ist diese Formulierung im Bericht angemessen?","الصياغة دي مناسبة في التقرير؟"],
   ["Ahmed","Nein, «total fertig» ist zu salopp für einen Bericht.","لأ، «total fertig» متراخية جدًا لتقرير."],
   ["Lektorin","Welche Wendung wäre treffend?","إيه التعبير المناسب؟"],
   ["Ahmed","«Die Belastung war erheblich» passt besser.","«العبء كان كبير» أنسب."],
   ["Lektorin","Und die Anrede?","وطريقة المخاطبة؟"],
   ["Ahmed","Wir bleiben bei «Sie», um Distanz zu wahren.","نفضل «Sie» للحفاظ على المسافة."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الأسلوب المناسب في تقرير رسمي؟","o":["Die Belastung war erheblich.","Die Belastung war echt krass.","Ich war total fertig.","Das war blöd."],"a":0},
  {"k":"fill","q":"«Total fertig» ist zu ___ für einen Bericht.","a":"salopp","hint":"متراخٍ"},
  {"k":"fill","q":"Wir bleiben bei «Sie», um ___ zu wahren.","a":"Distanz","hint":"المسافة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Formulierung","Diese","angemessen"],"a":"Diese Formulierung ist angemessen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Belastung war erheblich."}
 ],
 "speak":"Für einen Bericht ist ein gehobener Stil angemessen."
},
{
 "id":"c2-7","level":"C2","n":7,
 "de":"Ironie und Untertreibung","ar":"السخرية والتهوين",
 "goal":"تفهم السخرية في نص، وتستخدم التهوين بأسلوب راقٍ.",
 "vocab":[
  ["die Ironie","السخرية","مؤنث"],
  ["die Untertreibung","التهوين","مؤنث"],
  ["ironisch","ساخر","صفة"],
  ["wörtlich","حرفيًا","صفة"],
  ["übertreiben","يبالغ","فعل شاذ: du übertreibst"],
  ["der Unterton","النبرة الخفية","مذكر"],
  ["die Anspielung","التلميح","مؤنث"],
  ["beißend","لاذع","صفة"],
  ["die Selbstironie","السخرية من النفس","مؤنث"],
  ["durchschauen","يكشف / يفهم المخفي","فعل منفصل"]
 ],
 "grammar":{
  "t":"المقارنة غير الواقعية: als ob / als wenn",
  "b":"عشان تقول حاجة كأنها حصلت وهي مش حقيقية: Es klingt, als ob er zufrieden wäre. · Er tut, als wenn nichts passiert wäre. بعد als ob بييجي Konjunktiv II.",
  "table":{"h":["الجملة","معناها"],"r":[["Es klingt, als ob er zufrieden wäre.","بيبان كأنه راضي."],["Er tut, als wenn nichts passiert wäre.","بيعمل كأن مفيش حاجة حصلت."],["Sie sagt das ironisch, als ob es ein Kompliment wäre.","بتقولها بسخرية كأنها مجاملة."]]}
 },
 "dialog":{
  "t":"تحليل نبرة",
  "lines":[
   ["Kollegin","War das ein Kompliment oder Ironie?","كانت مجاملة ولا سخرية؟"],
   ["Ahmed","Der Unterton war beißend. Es klang, als ob er zufrieden wäre.","النبرة كانت لاذعة. بيبان كأنه راضي."],
   ["Kollegin","Also eine Untertreibung?","يعني تهوين؟"],
   ["Ahmed","Ja. Man muss die Anspielung durchschauen.","أيوه. لازم تفهم التلميح."],
   ["Kollegin","Und wenn man es wörtlich nimmt?","ولو خدتها حرفيًا؟"],
   ["Ahmed","Dann wirkt der Text naiv. Ironie braucht Kontext.","يبقى النص ساذج. السخرية محتاجة سياق."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصح بعد als ob؟","o":["Es klingt, als ob er zufrieden wäre.","Es klingt, als ob er ist zufrieden.","Es klingt, als ob er zufrieden ist wäre.","Es klingt als ob wäre er zufrieden gewesen sein."],"a":0},
  {"k":"fill","q":"Er tut, als ___ nichts passiert wäre.","a":"ob","hint":"als ob"},
  {"k":"fill","q":"Der Unterton war ___.","a":"beißend","hint":"لاذع"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","durchschauen","muss","Anspielung","Man"],"a":"Man muss die Anspielung durchschauen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das war Ironie, keine Kritik."}
 ],
 "speak":"Es klingt, als ob er zufrieden wäre, aber es ist Ironie."
},
{
 "id":"c2-8","level":"C2","n":8,
 "de":"Essay und Kommentar","ar":"المقال والتعليق",
 "goal":"تكتب مقدمة مقال، تبني حجة، وتختم بموقف واضح.",
 "vocab":[
  ["der Essay","المقال الأدبي","مذكر"],
  ["der Kommentar","التعليق","مذكر"],
  ["die Einleitung","المقدمة","مؤنث"],
  ["der Schluss","الخاتمة","مذكر"],
  ["die Zuspitzung","التصعيد / الحدّة","مؤنث"],
  ["pointiert","حاد / واضح","صفة"],
  ["die These","الأطروحة","مؤنث"],
  ["der rote Faden","الخيط الرابط","تعبير"],
  ["die Überleitung","الانتقال","مؤنث"],
  ["der Leser","القارئ","مذكر"]
 ],
 "grammar":{
  "t":"ربط الأفكار: Überleitungen und roter Faden",
  "b":"عشان النص يبقى متماسك: Zunächst ... Anschließend ... Entscheidend ist jedoch ... Abschließend lässt sich festhalten ... الأدوات دي بتخلق الخيط الرابط وتوجه القارئ.",
  "table":{"h":["المرحلة","التعبير"],"r":[["البداية","Zunächst ist festzuhalten, dass ..."],["التوسع","Anschließend zeigt sich ..."],["التشديد","Entscheidend ist jedoch ..."],["الخاتمة","Abschließend lässt sich festhalten, dass ..."]]}
 },
 "dialog":{
  "t":"مراجعة مقال",
  "lines":[
   ["Lektor","Wie beginnt Ihr Essay?","مقالك بيبدأ إزاي؟"],
   ["Ahmed","Zunächst ist festzuhalten, dass das Thema alle betrifft.","أولًا لازم نثبت إن الموضوع بيهم الكل."],
   ["Lektor","Und der rote Faden?","والخيط الرابط؟"],
   ["Ahmed","Jede Überleitung führt zur zentralen These.","كل انتقال بيوصل للأطروحة الأساسية."],
   ["Lektor","Ist der Schluss pointiert genug?","الخاتمة حادة كفاية؟"],
   ["Ahmed","Abschließend lässt sich festhalten, dass die Zuspitzung nötig war.","في الختام نقدر نقول إن الحدّة كانت ضرورية."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه التعبير المناسب للخاتمة؟","o":["Abschließend lässt sich festhalten, dass ...","Zunächst ist festzuhalten, dass ...","Anschließend zeigt sich ...","Am Anfang war ..."],"a":0},
  {"k":"fill","q":"Jede ___ führt zur zentralen These.","a":"Überleitung","hint":"الانتقال"},
  {"k":"fill","q":"Der Schluss ist ___ genug.","a":"pointiert","hint":"حاد"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["der","Faden","Wo","rote","ist"],"a":"Wo ist der rote Faden"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Entscheidend ist jedoch die These."}
 ],
 "speak":"Abschließend lässt sich festhalten, dass das Thema alle betrifft."
},
{
 "id":"c2-9","level":"C2","n":9,
 "de":"Rhetorik: These und Synthese","ar":"البلاغة: الأطروحة والتركيب",
 "goal":"تبني حجة جدلية كاملة، تعارض، وتوصل لتركيب.",
 "vocab":[
  ["die Antithese","النقيض","مؤنث"],
  ["die Synthese","التركيب","مؤنث"],
  ["die Widerlegung","الدحض","مؤنث"],
  ["das Plädoyer","المرافعة / الدفاع","محايد"],
  ["rhetorisch","بلاغيًا","صفة"],
  ["die Beweisführung","سوق الأدلة","مؤنث"],
  ["die Prämisse","المقدمة المنطقية","مؤنث"],
  ["schlüssig","متماسك منطقيًا","صفة"],
  ["die Gegenrede","الرد المضاد","مؤنث"],
  ["der Konsens","التوافق","مذكر"]
 ],
 "grammar":{
  "t":"بناء الجدل: zwar ... aber / einerseits ... andererseits",
  "b":"للاعتراف بالخصم ثم الرد: Zwar ist das Argument plausibel, aber die Prämisse ist falsch. · Einerseits spart das Zeit, andererseits erhöht es das Risiko. البنية دي بتخلي الحجة متوازنة ومقنعة.",
  "table":{"h":["البنية","مثال"],"r":[["zwar ... aber","Zwar stimmt das, aber es fehlt Beweis."],["einerseits ... andererseits","Einerseits spart es Zeit, andererseits kostet es Qualität."],["nicht nur ... sondern auch","Das ist nicht nur teuer, sondern auch riskant."]]}
 },
 "dialog":{
  "t":"مناظرة",
  "lines":[
   ["Moderator","Wie lautet Ihre Antithese?","النقيض بتاعك إيه؟"],
   ["Ahmed","Zwar ist das Argument plausibel, aber die Prämisse ist falsch.","رغم إن الحجة مقبولة، بس المقدمة المنطقية غلط."],
   ["Moderator","Führen Sie den Beweis.","قدّم الدليل."],
   ["Ahmed","Die Beweisführung zeigt: Die Kosten steigen, die Qualität sinkt.","سوق الأدلة بيوضح إن التكاليف بتزيد والجودة بتقل."],
   ["Moderator","Ist Ihre Synthese schlüssig?","التركيب بتاعك متماسك؟"],
   ["Ahmed","Ja: Wir begrenzen das Risiko und schaffen Konsens.","أيوه: نحدد المخاطر ونوصل لتوافق."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه البنية الصح للاعتراف بالخصم؟","o":["Zwar stimmt das, aber es fehlt der Beweis.","Zwar stimmt das, aber fehlt es der Beweis.","Zwar das stimmt, aber es fehlt Beweis.","Zwar stimmt das, jedoch es fehlt Beweis."],"a":0},
  {"k":"fill","q":"Die ___ zeigt, dass die Kosten steigen.","a":"Beweisführung","hint":"سوق الأدلة"},
  {"k":"fill","q":"Ist Ihre Synthese ___?","a":"schlüssig","hint":"متماسك"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Prämisse","Die","falsch"],"a":"Die Prämisse ist falsch"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wir schaffen einen Konsens."}
 ],
 "speak":"Zwar ist das Argument plausibel, aber die Prämisse ist falsch."
},
{
 "id":"c2-10","level":"C2","n":10,
 "de":"Zitieren und paraphrasieren","ar":"الاقتباس وإعادة الصياغة",
 "goal":"تقتبس بدقة، تعيد الصياغة بأمانة، وتتجنب السرقات العلمية.",
 "vocab":[
  ["das Zitat","الاقتباس","محايد"],
  ["paraphrasieren","يعيد الصياغة","فعل منتظم"],
  ["die Quellenangabe","الإشارة للمصدر","مؤنث"],
  ["das Plagiat","السرقة العلمية","محايد"],
  ["wörtlich übernehmen","ينقل حرفيًا","تعبير"],
  ["die Fußnote","الحاشية","مؤنث"],
  ["sinngemäß","بالمعنى","صفة"],
  ["die Urheberschaft","حق المؤلف","مؤنث"],
  ["belegen","يوثّق","فعل منتظم"],
  ["die Verfälschung","التحريف","مؤنث"]
 ],
 "grammar":{
  "t":"نقل الكلام في النص العلمي",
  "b":"الاقتباس الحرفي بيتحط بين علامات تنصيص مع مصدر: «...» (Müller 2024, S. 12). وإعادة الصياغة بتبدأ بـ Der Autor argumentiert, dass ... أو Laut Müller ... من غير تغيير المعنى.",
  "table":{"h":["الأسلوب","مثال"],"r":[["حرفي","«Sprache ist Macht» (Müller 2024, S. 12)."],["إعادة صياغة","Müller argumentiert, dass Sprache Macht sei."],["إشارة عامة","Laut Müller ist Sprache ein Machtinstrument."]]}
 },
 "dialog":{
  "t":"مراجعة مصادر",
  "lines":[
   ["Dozent","Haben Sie dieses Zitat belegt?","وثّقت الاقتباس ده؟"],
   ["Ahmed","Ja, mit Quellenangabe in der Fußnote.","أيوه، بالإشارة للمصدر في الحاشية."],
   ["Dozent","Und die zweite Stelle?","والمكان التاني؟"],
   ["Ahmed","Die habe ich sinngemäß paraphrasiert.","أعدت صياغتها بالمعنى."],
   ["Dozent","Achten Sie auf Verfälschung.","خد بالك من التحريف."],
   ["Ahmed","Ich bleibe nah am Original und vermeide Plagiate.","بفضل قريب من الأصل وبأتجنب السرقة العلمية."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إزاي تعيد الصياغة بأمانة؟","o":["Müller argumentiert, dass Sprache Macht sei.","Müller sagt irgendwas über Sprache.","Sprache ist Macht, ohne Quelle.","Müller denkt, Sprache ist toll."],"a":0},
  {"k":"fill","q":"Die Stelle ist mit einer ___ belegt.","a":"Fußnote","hint":"الحاشية"},
  {"k":"fill","q":"Ich habe den Text sinngemäß ___.","a":"paraphrasiert","hint":"Partizip II"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","angegeben","Quelle","Ist"],"a":"Ist die Quelle angegeben"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich vermeide Plagiate."}
 ],
 "speak":"Müller argumentiert, dass Sprache Macht sei."
}
]

L += [
{
 "id":"c2-11","level":"C2","n":11,
 "de":"Wortbildung und Nuancen","ar":"تكوين الكلمات والفوارق",
 "goal":"تفكّك الكلمات الطويلة، تفهم البادئات، وتستخدم الفوارق الدقيقة.",
 "vocab":[
  ["die Vorsilbe","البادئة","مؤنث"],
  ["die Nachsilbe","اللاحقة","مؤنث"],
  ["die Ableitung","الاشتقاق","مؤنث"],
  ["die Zusammensetzung","التركيب","مؤنث"],
  ["unentbehrlich","لا غنى عنه","صفة"],
  ["die Bedeutungsnuance","فارق المعنى","مؤنث"],
  ["vermeintlich","المزعوم / الظاهر","صفة"],
  ["die Herkunft","الأصل","مؤنث"],
  ["geläufig","شائع / مألوف","صفة"],
  ["die Verkürzung","الاختصار","مؤنث"]
 ],
 "grammar":{
  "t":"البادئات اللي بتغيّر المعنى: un-, miss-, ver-, be-",
  "b":"البادئة بتغيّر المعنى جذريًا: möglich ← unmöglich، verstehen ← missverstehen، stehen ← bestehen. ومن غير ما تعرف البادئة، الكلمة الطويلة بتبقى غامضة.",
  "table":{"h":["الأصل","بالبادئة"],"r":[["möglich","unmöglich"],["verstehen","missverstehen"],["stehen","bestehen"],["deutlich","unmissverständlich"]]}
 },
 "dialog":{
  "t":"تحليل كلمة",
  "lines":[
   ["Lektorin","Was bedeutet «unentbehrlich»?","«unentbehrlich» معناها إيه؟"],
   ["Ahmed","Ohne die Vorsilbe «un-» bedeutet «entbehrlich» verzichtbar, also das Gegenteil.","من غير البادئة «un-» الكلمة معناها ممكن نستغنى عنه، يعني العكس."],
   ["Lektorin","Ist die Ableitung geläufig?","الاشتقاق مألوف؟"],
   ["Ahmed","Ja, aber die Bedeutungsnuance ist wichtig.","أيوه، بس فارق المعنى مهم."],
   ["Lektorin","Und «vermeintlich»?","و«vermeintlich»؟"],
   ["Ahmed","Das heißt: nur scheinbar, nicht wirklich.","معناها: ظاهريًا بس، مش حقيقي."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه عكس «entbehrlich»؟","o":["unentbehrlich","entbehrlicher","beentbehrlich","missentbehrlich"],"a":0},
  {"k":"fill","q":"«Vermeintlich» heißt: nur ___, nicht wirklich.","a":"scheinbar","hint":"ظاهريًا"},
  {"k":"fill","q":"Die ___ der Wörter hilft beim Lesen.","a":"Wortbildung","hint":"تكوين الكلمات"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Nuance","Die","wichtig"],"a":"Die Nuance ist wichtig"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Ableitung ist geläufig."}
 ],
 "speak":"Die Vorsilbe verändert die Bedeutung völlig."
},
{
 "id":"c2-12","level":"C2","n":12,
 "de":"Metaphern und Bildsprache","ar":"الاستعارات والصور البلاغية",
 "goal":"تفهم صورة بلاغية، تفسّرها، وتستخدمها بوعي.",
 "vocab":[
  ["die Metapher","الاستعارة","مؤنث"],
  ["das Bild","الصورة البلاغية","محايد"],
  ["die Bildsprache","لغة الصور","مؤنث"],
  ["veranschaulichen","يوضّح بالصور","فعل منتظم"],
  ["die Wirkung","الأثر","مؤنث"],
  ["die Übertragung","النقل المجازي","مؤنث"],
  ["treffend","دقيق","صفة"],
  ["die Abstraktion","التجريد","مؤنث"],
  ["der Vergleich","التشبيه","مذكر"],
  ["die Doppeldeutigkeit","الغموض / الازدواج","مؤنث"]
 ],
 "grammar":{
  "t":"التشبيه بـ wie وals",
  "b":"التشبيه: Er arbeitet wie eine Maschine (تشبيه حقيقي). وللمقارنة: Er arbeitet schneller als ich. الاستعارة بتحذف wie: Er ist eine Maschine.",
  "table":{"h":["الأسلوب","مثال"],"r":[["تشبيه","Er arbeitet wie eine Maschine."],["مقارنة","Er arbeitet schneller als ich."],["استعارة","Er ist eine Maschine."]]}
 },
 "dialog":{
  "t":"تحليل صورة",
  "lines":[
   ["Lektor","Welche Metapher verwendet der Autor?","المؤلف استخدم إيه استعارة؟"],
   ["Ahmed","«Die Stadt ist ein Meer» – eine kühne Übertragung.","«المدينة بحر» – نقل مجازي جريء."],
   ["Lektor","Welche Wirkung hat das Bild?","الأثر إيه؟"],
   ["Ahmed","Es veranschaulicht etwas Abstraktes und bleibt doppeldeutig.","بيوضّح حاجة مجردة ويفضل فيه ازدواج معنى."],
   ["Lektor","Ist der Vergleich treffend?","التشبيه دقيق؟"],
   ["Ahmed","Teilweise. Er arbeitet wie ein Bild, das offen bleibt.","جزئيًا. بيعمل زي صورة مفتوحة للتفسير."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الفرق بين التشبيه والاستعارة؟","o":["التشبيه فيه wie، والاستعارة بتحذفه","الاستعارة أطول","التشبيه للماضي","مفيش فرق"],"a":0},
  {"k":"fill","q":"Er arbeitet ___ eine Maschine.","a":"wie","hint":"أداة التشبيه"},
  {"k":"fill","q":"Das Bild hat eine starke ___.","a":"Wirkung","hint":"الأثر"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["ist","Stadt","Die","Meer","ein"],"a":"Die Stadt ist ein Meer"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Metapher veranschaulicht das Abstrakte."}
 ],
 "speak":"Die Stadt ist ein Meer – eine kühne Metapher."
},
{
 "id":"c2-13","level":"C2","n":13,
 "de":"Rezension schreiben","ar":"كتابة مراجعة",
 "goal":"تراجع كتاب أو فيلم، توزن نقاط القوة والضعف، وتحكم بحياد.",
 "vocab":[
  ["die Rezension","المراجعة","مؤنث"],
  ["der Inhalt","المحتوى","مذكر"],
  ["die Handlung","الحبكة","مؤنث"],
  ["überzeugend","مقنع","صفة"],
  ["die Schwäche","نقطة الضعف","مؤنث"],
  ["die Stärke","نقطة القوة","مؤنث"],
  ["empfehlenswert","يُنصح به","صفة"],
  ["die Erzählweise","طريقة السرد","مؤنث"],
  ["das Urteil","الحكم","محايد"],
  ["die Wertung","التقييم","مؤنث"]
 ],
 "grammar":{
  "t":"التقييم بأسلوب متوازن",
  "b":"في المراجعة بنوازن: Einerseits überzeugt die Erzählweise, andererseits schwächelt die Handlung. · Das Urteil fällt differenziert aus. · Trotz der Schwächen ist das Buch empfehlenswert.",
  "table":{"h":["الجملة","معناها"],"r":[["Die Erzählweise überzeugt.","طريقة السرد مقنعة."],["Die Handlung schwächelt.","الحبكة ضعيفة."],["Trotz der Schwächen ist es empfehlenswert.","رغم نقاط الضعف يُنصح به."]]}
 },
 "dialog":{
  "t":"نقاش مراجعة",
  "lines":[
   ["Redakteur","Wie fällt Ihr Urteil aus?","حكمك إيه؟"],
   ["Ahmed","Einerseits überzeugt die Erzählweise, andererseits schwächelt die Handlung.","من ناحية السرد مقنع، ومن ناحية الحبكة ضعيفة."],
   ["Redakteur","Und der Inhalt?","والمحتوى؟"],
   ["Ahmed","Der Inhalt ist stark, die Wertung bleibt differenziert.","المحتوى قوي، والتقييم متوازن."],
   ["Redakteur","Ist das Buch empfehlenswert?","الكتاب يُنصح بيه؟"],
   ["Ahmed","Trotz der Schwächen ja.","رغم نقاط الضعف أيوه."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى «Das Urteil fällt differenziert aus»؟","o":["الحكم متوازن / مفصّل","الحكم سلبي","مفيش حكم","الحكم سريع"],"a":0},
  {"k":"fill","q":"Einerseits überzeugt die ___, andererseits schwächelt die Handlung.","a":"Erzählweise","hint":"طريقة السرد"},
  {"k":"fill","q":"Trotz der Schwächen ist es ___.","a":"empfehlenswert","hint":"يُنصح به"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Handlung","Die","schwächelt"],"a":"Die Handlung schwächelt"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Inhalt ist stark."}
 ],
 "speak":"Einerseits überzeugt die Erzählweise, andererseits schwächelt die Handlung."
},
{
 "id":"c2-14","level":"C2","n":14,
 "de":"Modalpartikeln und Feinheiten","ar":"أدوات التلطيف والفوارق",
 "goal":"تستخدم أدوات التلطيف بدقة، وتفهم أثرها على النبرة.",
 "vocab":[
  ["die Modalpartikel","أداة التلطيف","مؤنث"],
  ["doch","بس / أصلًا","أداة توكيد"],
  ["ja","أصلًا / طبعًا","أداة توكيد"],
  ["halt","بس كده","أداة تلطيف"],
  ["eben","بالظبط","أداة تلطيف"],
  ["wohl","غالبًا / أظن","أداة تحفظ"],
  ["eigentlich","في الحقيقة","أداة تحفظ"],
  ["die Nuancierung","التفريق الدقيق","مؤنث"],
  ["der Tonfall","نبرة الصوت","مذكر"],
  ["die Feinheit","الفارق اللطيف","مؤنث"]
 ],
 "grammar":{
  "t":"أدوات التلطيف (Modalpartikeln) في الكلام",
  "b":"الأدوات دي مش بتغيّر المعنى لكن النبرة: Das ist ja interessant (تعجب). · Das ist wohl richtig (تحفظ). · Komm doch mit! (تشجيع). · Das ist halt so (تقبل). من غيرها الكلام بيبان جاف.",
  "table":{"h":["الأداة","الأثر"],"r":[["ja","تعجب / توكيد ودّي"],["doch","تشجيع / تصحيح لطيف"],["wohl","تحفظ / تخمين"],["halt","تقبل واقع"]]}
 },
 "dialog":{
  "t":"نبرة في الحوار",
  "lines":[
   ["Kollegin","Kommst du morgen mit?","هتيجي بكرة معانا؟"],
   ["Ahmed","Ich komme doch mit, das ist ja klar.","هاجي طبعًا، ده واضح."],
   ["Kollegin","Du klingst müde.","صوتك تعبان."],
   ["Ahmed","Ich bin wohl etwas erschöpft, das ist halt so.","أظن إني متعب شوية، وده طبيعي."],
   ["Kollegin","Willst du eigentlich mitkommen?","عايز تيجي في الحقيقة؟"],
   ["Ahmed","Ja, ich will ja, aber später.","أيوه عايز، بس بعدين."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه أثر «wohl»؟","o":["تحفظ / تخمين","تأكيد قوي","سؤال","ترتيب"],"a":0},
  {"k":"fill","q":"Das ist ___ richtig, ich bin nicht sicher.","a":"wohl","hint":"تحفظ"},
  {"k":"fill","q":"Komm ___ mit! (تشجيع)","a":"doch","hint":"أداة تشجيع"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["so","ist","Das","halt"],"a":"Das ist halt so"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das ist ja klar."}
 ],
 "speak":"Ich bin wohl etwas erschöpft, das ist halt so."
},
{
 "id":"c2-15","level":"C2","n":15,
 "de":"Debatte auf hohem Niveau","ar":"مناظرة بمستوى عالٍ",
 "goal":"تدير مناظرة كاملة: تفتح، تعارض، ترد، وتختم بموقف.",
 "vocab":[
  ["die Debatte eröffnen","يفتتح المناظرة","تعبير"],
  ["der Redebeitrag","المداخلة","مذكر"],
  ["die Zwischenfrage","السؤال المتخلل","مؤنث"],
  ["das Argument entkräften","يفنّد الحجة","تعبير"],
  ["die Schlussrede","الكلمة الختامية","مؤنث"],
  ["der Standpunkt","الموقف","مذكر"],
  ["die Sache auf den Punkt bringen","يوجز الفكرة","تعبير"],
  ["differenziert","متوازن / مفصّل","صفة"],
  ["die Überzeugungskraft","قوة الإقناع","مؤنث"],
  ["der Ausgleich","التوازن","مذكر"]
 ],
 "grammar":{
  "t":"أدوات المناظرة: Reihenfolge, Einwand, Schluss",
  "b":"بنية المداخلة: Zunächst möchte ich betonen, dass ... · Dem möchte ich entgegenhalten, dass ... · Lassen Sie mich auf den Punkt bringen: ... · Abschließend plädiere ich dafür, dass ...",
  "table":{"h":["المرحلة","التعبير"],"r":[["الافتتاح","Zunächst möchte ich betonen, dass ..."],["الاعتراض","Dem möchte ich entgegenhalten, dass ..."],["الإيجاز","Lassen Sie mich auf den Punkt bringen: ..."],["الختام","Abschließend plädiere ich dafür, dass ..."]]}
 },
 "dialog":{
  "t":"مناظرة ختامية",
  "lines":[
   ["Moderator","Sie eröffnen die Debatte.","حضرتك هتفتح المناظرة."],
   ["Ahmed","Zunächst möchte ich betonen, dass beide Seiten ein Ziel haben.","أولًا عايز أأكد إن الطرفين ليهم نفس الهدف."],
   ["Moderator","Ihr Gegner hat einen Einwand.","خصمك عنده اعتراض."],
   ["Ahmed","Dem möchte ich entgegenhalten, dass die Daten das Gegenteil zeigen.","على ده بأرد إن البيانات بتقول العكس."],
   ["Moderator","Bitte bringen Sie es auf den Punkt.","لخّص الفكرة."],
   ["Ahmed","Abschließend plädiere ich für einen differenzierten Ausgleich.","في الختام بأدعو لتوازن متوازن ومفصّل."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه التعبير المناسب للاعتراض؟","o":["Dem möchte ich entgegenhalten, dass ...","Zunächst möchte ich betonen, dass ...","Abschließend plädiere ich dafür, dass ...","Ich weiß nicht."],"a":0},
  {"k":"fill","q":"Lassen Sie mich auf den ___ bringen.","a":"Punkt","hint":"auf den Punkt bringen"},
  {"k":"fill","q":"Abschließend ___ ich für einen Ausgleich.","a":"plädiere","hint":"يدعو لـ"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","eröffnen","Debatte","Wir"],"a":"Wir eröffnen die Debatte"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Daten zeigen das Gegenteil."}
 ],
 "speak":"Abschließend plädiere ich für einen differenzierten Ausgleich."
}
]
