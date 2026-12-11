# -*- coding: utf-8 -*-
# دروس 9.1 — درس A2 جديد ودرس B1 جديد

L = [
{"id":"a2-18","level":"A2","n":18,
 "de":"Das Wetter und die Jahreszeiten","ar":"الجو والفصول",
 "goal":"تتكلم عن الجو في كل فصل، تقارن بين الأيام، وتفهم نشرة الجو.",
 "vocab":[
  ["das Wetter","الجو","محايد"],
  ["die Sonne","الشمس","مؤنث"],
  ["der Regen","المطر","مذكر"],
  ["der Schnee","التلج","مذكر"],
  ["der Wind","الهوا","مذكر"],
  ["warm","دفا","صفة (المقارنة: wärmer)"],
  ["kalt","برد","صفة (المقارنة: kälter)"],
  ["die Temperatur","درجة الحرارة","مؤنث"],
  ["der Nebel","الشبورة","مذكر"],
  ["die Jahreszeit","الفصل","مؤنث"]
 ],
 "grammar":{
  "t":"المقارنة: -er + als",
  "b":"لما تقارن حاجتين: الصفة بتاخد -er وبعدها als (من): Heute ist es wärmer als gestern. الصفات القصيرة بتاخد umlaut (warm ← wärmer، kalt ← kälter، groß ← größer). ولو التساوي: genauso warm wie. والأعلى: am wärmsten.",
  "table":{
   "h":["الصفة","المقارنة","الأعلى"],
   "r":[
    ["warm","wärmer als","am wärmsten"],
    ["kalt","kälter als","am kältesten"],
    ["gut","besser als","am besten"],
    ["viel Regen","mehr Regen als","am meisten"]
   ]
  }
 },
 "dialog":{
  "t":"نشرة الجو",
  "lines":[
   ["Kollegin","Wie wird das Wetter am Wochenende?","الجو هيبقى إيه في الويك إند؟"],
   ["Mohamed","Am Samstag ist es wärmer als heute, bis 22 Grad.","يوم السبت هيبقى دفا من النهارده، لحد ٢٢ درجة."],
   ["Kollegin","Und am Sonntag?","ويوم الأحد؟"],
   ["Mohamed","Am Sonntag gibt es Regen und viel Wind.","يوم الأحد فيه مطر وهوا كتير."],
   ["Kollegin","Dann nehme ich lieber die Jacke mit.","يبقى أخد الجاكيت أحسن."],
   ["Mohamed","Gute Idee. Im Herbst ist es abends kälter als morgens.","فكرة حلوة. في الخريف بالليل بيبقى برد من الصبح."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى der Nebel؟","o":["الشبورة","التلج","الهوا","المطر"],"a":0},
  {"k":"fill","q":"Heute ist es ___ als gestern. (warm)","a":"wärmer","hint":"مقارنة الصفة warm"},
  {"k":"fill","q":"Im Winter ist es kälter ___ im Herbst.","a":"als","hint":"كلمة المقارنة اللي معناها «من»"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["es","Morgen","wird","regnen"],"a":"Morgen wird es regnen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Am Sonntag gibt es Regen und Wind."}
 ],
 "speak":"Am Samstag ist es wärmer als heute."
},
{"id":"b1-18","level":"B1","n":18,
 "de":"Technik im Alltag","ar":"التكنولوجيا في الحياة اليومية",
 "goal":"تتكلم عن الأجهزة والتطبيقات، تسأل عن مشكلة تقنية، وتفهم حل بسيط.",
 "vocab":[
  ["das Gerät","الجهاز","محايد"],
  ["der Akku","البطارية","مذكر"],
  ["sich anmelden","يسجّل دخول","فعل انعكاسي: ich melde mich an"],
  ["herunterladen","ينزّل","فعل منفصل: ich lade herunter"],
  ["speichern","يحفظ","فعل منتظم"],
  ["die Verbindung","الاتصال","مؤنث"],
  ["aktualisieren","يحدّث","فعل منتظم"],
  ["das Passwort","الباسورد","محايد"],
  ["die Einstellung","الإعداد","مؤنث"],
  ["funktionieren","يشتغل","فعل منتظم"]
 ],
 "grammar":{
  "t":"ترتيب الكلمات: الزمان قبل المكان قبل الطريقة",
  "b":"لما الجملة فيها أكتر من معلومة، الترتيب الغالب: الزمان ← السبب ← المكان ← الطريقة (TeKaMoLo): Ich fahre morgen mit dem Zug nach Berlin. ولو بدأت بالزمان، الفعل بييجي بعده والفاعل بعده: Morgen fahre ich nach Berlin. المكان اللي فيه حرف جر عادةً بييجي بعد الزمان.",
  "table":{
   "h":["النوع","السؤال","مثال"],
   "r":[
    ["الزمان","إمتى؟","morgen"],
    ["السبب","ليه؟","wegen der Arbeit"],
    ["المكان","فين؟","nach Berlin"],
    ["الطريقة","إزاي؟","mit dem Zug"]
   ]
  }
 },
 "dialog":{
  "t":"مشكلة في اللابتوب",
  "lines":[
   ["Kollege","Mein Gerät funktioniert seit heute Morgen nicht mehr.","جهازي مش شغال من الصبح النهارده."],
   ["Layla","Was zeigt der Bildschirm?","الشاشة بتقول إيه؟"],
   ["Kollege","Nichts. Der Akku ist leer, aber das Kabel ist drin.","مفيش حاجة. البطارية فاضية والكابل راكب."],
   ["Layla","Lade die Einstellungen herunter und aktualisiere die Verbindung.","نزّل الإعدادات وحدّث الاتصال."],
   ["Kollege","Und wenn das nicht hilft?","ولو ده ماساعدش؟"],
   ["Layla","Dann melde dich morgen beim Support an und speichere vorher alles.","يبقى بكرة سجّل دخول على الدعم، واحفظ كل حاجة قبلها."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى der Akku؟","o":["البطارية","الشاشة","الكابل","الزر"],"a":0},
  {"k":"fill","q":"Ich fahre morgen ___ dem Zug nach Berlin.","a":"mit","hint":"الطريقة: mit + Dativ"},
  {"k":"fill","q":"Bitte ___ Sie die Datei vor dem Update. (speichern)","a":"speichern","hint":"صيغة الأمر مع Sie"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["morgen","ich","an","melde","mich"],"a":"morgen melde ich mich an"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Mein Gerät funktioniert nicht mehr."}
 ],
 "speak":"Ich lade die Einstellungen herunter und aktualisiere die Verbindung."
}
]
