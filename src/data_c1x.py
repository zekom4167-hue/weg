# -*- coding: utf-8 -*-
# دروس C1 إضافية — نصوص أكاديمية وتحليل (النسخة 2.4)

L = [
{
 "id":"c1-6","level":"C1","n":6,
 "de":"Wissenschaftlich schreiben","ar":"الكتابة الأكاديمية",
 "goal":"تكتب فقرة أكاديمية، تربط الأفكار، وتصيغ استنتاج.",
 "vocab":[
  ["die Untersuchung","الدراسة / الفحص","مؤنث"],
  ["die Hypothese","الفرضية","مؤنث"],
  ["der Befund","النتيجة / المعطى","مذكر"],
  ["die Schlussfolgerung","الاستنتاج","مؤنث"],
  ["belegen","يثبت / يدعم","فعل منتظم"],
  ["die Fragestellung","السؤال البحثي","مؤنث"],
  ["die Vorgehensweise","طريقة العمل","مؤنث"],
  ["aussagekräftig","ذو دلالة","صفة"],
  ["die Einschränkung","القيد / التحفظ","مؤنث"],
  ["zusammenfassen","يلخّص","فعل منفصل"]
 ],
 "grammar":{
  "t":"الأسلوب الاسمي مقابل الفعلي (Nominalstil / Verbalstil)",
  "b":"الكتابة الأكاديمية بتميل للاسمي: nach der Auswertung der Daten statt nachdem die Daten ausgewertet wurden. الأسلوب الاسمي بيخلي النص مركز، لكن الإفراط فيه بيصعّب الفهم، فبنوازن بينهم.",
  "table":{"h":["فعلي","اسمي"],"r":[["Nachdem die Daten ausgewertet wurden, ...","Nach der Auswertung der Daten ..."],["Weil die Stichprobe klein ist, ...","Wegen der kleinen Stichprobe ..."],["Bevor man interpretiert, ...","Vor der Interpretation ..."]]}
 },
 "dialog":{
  "t":"مراجعة فقرة بحثية",
  "lines":[
   ["Dozentin","Wie lautet Ihre Fragestellung?","السؤال البحثي بتاعك إيه؟"],
   ["Ahmed","Die Fragestellung lautet: Wie wirkt sich Homeoffice auf die Produktivität aus?","السؤال: إزاي بيأثر الشغل من البيت على الإنتاجية؟"],
   ["Dozentin","Und die Hypothese?","والفرضية؟"],
   ["Ahmed","Meine Hypothese ist, dass flexible Modelle die Produktivität erhöhen.","فرضيتي إن النماذج المرنة بتزوّد الإنتاجية."],
   ["Dozentin","Belegen Ihre Befunde das?","نتايجك بتدعم ده؟"],
   ["Ahmed","Teilweise. Nach der Auswertung der Daten sehe ich eine Einschränkung.","جزئيًا. بعد تحليل البيانات بشوف تحفظ مهم."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصيغة الأكاديمية الأفضل؟","o":["Nach der Auswertung der Daten zeigt sich ein klarer Befund.","Nachdem die Daten ausgewertet wurden, zeigt sich ein klarer Befund.","Nach auswerten Daten zeigt sich Befund klar.","Daten auswerten danach Befund."],"a":0},
  {"k":"fill","q":"Meine ___ ist, dass flexible Modelle die Produktivität erhöhen.","a":"Hypothese","hint":"الفرضية"},
  {"k":"fill","q":"Die Befunde ___ die Hypothese teilweise.","a":"belegen","hint":"يدعم"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","lautet","Fragestellung","Wie"],"a":"Wie lautet die Fragestellung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Nach der Auswertung der Daten zeigt sich ein Befund."}
 ],
 "speak":"Meine Hypothese ist, dass flexible Modelle die Produktivität erhöhen."
},
{
 "id":"c1-7","level":"C1","n":7,
 "de":"Argumentieren und abwägen","ar":"الحجة والموازنة",
 "goal":"تبني حجة متوازنة، تعترف بنقطة الخصم، وتوصل لموقف.",
 "vocab":[
  ["das Argument","الحجة","محايد"],
  ["abwägen","يوازن","فعل شاذ: du wägst ab"],
  ["allerdings","على أي حال / لكن","رابط"],
  ["zumal","خصوصًا إن","رابط"],
  ["insofern","من هذه الناحية","رابط"],
  ["der Einwand","الاعتراض","مذكر"],
  ["stichhaltig","متين / مقنع","صفة"],
  ["die Gegenposition","الموقف المضاد","مؤنث"],
  ["überzeugend","مقنع","صفة"],
  ["die Schlussfolgerung","الاستنتاج","مؤنث"]
 ],
 "grammar":{
  "t":"روابط الحجة: zumal / allerdings / insofern",
  "b":"allerdings بترجع الكلام شوية: Das ist sinnvoll, allerdings nur kurzfristig. · zumal بتضيف سبب أقوى: Das Modell ist riskant, zumal die Datenlage dünn ist. · insofern بتحصر: Insofern stimme ich zu, als die Kosten sinken.",
  "table":{"h":["الرابط","وظيفته"],"r":[["allerdings","تحفظ / تراجع جزئي"],["zumal","سبب إضافي أقوى"],["insofern","تحصير الحكم على شرط"]]}
 },
 "dialog":{
  "t":"مناقشة حجة",
  "lines":[
   ["Kollege","Ich finde das Projekt überzeugend.","أنا شايف المشروع مقنع."],
   ["Ahmed","Allerdings nur kurzfristig, zumal die Datenlage dünn ist.","لكن على المدى القصير بس، خصوصًا إن البيانات قليلة."],
   ["Kollege","Was ist Ihr Einwand?","اعتراضك إيه؟"],
   ["Ahmed","Insofern stimme ich zu, als die Kosten sinken, aber die Qualität leidet.","أوافق من ناحية إن التكاليف بتقل، بس الجودة بتتأثر."],
   ["Kollege","Ist der Einwand stichhaltig?","الاعتراض متين؟"],
   ["Ahmed","Ja. Deshalb schlage ich eine Testphase vor.","أيوه. عشان كده باقترح مرحلة تجريب."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه وظيفة allerdings؟","o":["تحفظ أو تراجع جزئي","تأكيد قوي","سؤال","ترتيب زمني"],"a":0},
  {"k":"fill","q":"Das ist sinnvoll, ___ nur kurzfristig.","a":"allerdings","hint":"لكن / تحفظ"},
  {"k":"fill","q":"Der Einwand ist ___.","a":"stichhaltig","hint":"متين"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["die","dünn","ist","zumal","Datenlage"],"a":"zumal die Datenlage dünn ist"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ich schlage eine Testphase vor."}
 ],
 "speak":"Das ist sinnvoll, allerdings nur kurzfristig, zumal die Datenlage dünn ist."
},
{
 "id":"c1-8","level":"C1","n":8,
 "de":"Einen Text analysieren","ar":"تحليل نص",
 "goal":"تحلّل نص، تصف أسلوبه وحججه، وتقيّم فكرته.",
 "vocab":[
  ["der Textauszug","المقتطف","مذكر"],
  ["die Aussage","المضمون / القول","مؤنث"],
  ["die Absicht","المقصد","مؤنث"],
  ["der Aufbau","البنية","مذكر"],
  ["sprachlich","لغويًا","صفة"],
  ["die These","الأطروحة","مؤنث"],
  ["sich beziehen auf","يشير إلى","فعل انعكاسي + حرف"],
  ["die Ironie","السخرية","مؤنث"],
  ["verdeutlichen","يُوضّح","فعل منتظم"],
  ["die Wertung","التقييم","مؤنث"]
 ],
 "grammar":{
  "t":"بدائل المبني للمجهول (Passiv-Ersatzformen)",
  "b":"بدل Passiv بنستخدم: lassen sich + مصدر: Der Text lässt sich leicht lesen. · sein + zu + مصدر: Die These ist zu prüfen. · sich lassen: Die Absicht lässt sich erkennen.",
  "table":{"h":["الجملة","معناها"],"r":[["Der Text lässt sich leicht lesen.","النص سهل يتقرأ."],["Die These ist zu prüfen.","الأطروحة لازم تتحقق."],["Die Absicht lässt sich klar erkennen.","المقصد واضح يتشاف."]]}
 },
 "dialog":{
  "t":"تحليل نص",
  "lines":[
   ["Dozent","Was ist die These des Textauszugs?","أطروحة المقتطف إيه؟"],
   ["Ahmed","Die These lässt sich in einem Satz zusammenfassen: Digitalisierung spart Zeit.","الأطروحة تتلخص في جملة: الرقمنة بتوفر وقت."],
   ["Dozent","Und der Aufbau?","والبنية؟"],
   ["Ahmed","Der Text ist klar gegliedert: Einleitung, Beispiel, Wertung.","النص منظم: مقدمة ومثال وتقييم."],
   ["Dozent","Gibt es Ironie?","فيه سخرية؟"],
   ["Ahmed","Ja, die Absicht lässt sich an der Wortwahl erkennen.","أيوه، المقصد يبان من اختيار الكلمات."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه البديل الصح لـ «Der Text kann leicht gelesen werden»؟","o":["Der Text lässt sich leicht lesen.","Der Text lässt leicht lesen sich.","Der Text ist leicht lesen.","Der Text lässt sich leicht gelesen."],"a":0},
  {"k":"fill","q":"Die These ist zu ___.","a":"prüfen","hint":"sein + zu + مصدر"},
  {"k":"fill","q":"Die ___ lässt sich klar erkennen.","a":"Absicht","hint":"المقصد"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["These","Die","lässt","zusammenfassen","sich"],"a":"Die These lässt sich zusammenfassen"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Text ist klar gegliedert."}
 ],
 "speak":"Die These lässt sich in einem Satz zusammenfassen."
},
{
 "id":"c1-9","level":"C1","n":9,
 "de":"Referat und Präsentation","ar":"العرض والتقديم الأكاديمي",
 "goal":"تقدّم موضوع أكاديمي، تنظم الأفكار، وتجيب على أسئلة بثقة.",
 "vocab":[
  ["das Referat","العرض الأكاديمي","محايد"],
  ["der Gliederungspunkt","نقطة في البنية","مذكر"],
  ["zur Verfügung stellen","يتيح","تعبير"],
  ["die These aufstellen","يطرح أطروحة","تعبير"],
  ["die Rückmeldung","التعقيب","مؤنث"],
  ["eingehen auf","يتناول","فعل + حرف"],
  ["die Vertiefung","التعمق","مؤنث"],
  ["anschaulich","واضح / محسوس","صفة"],
  ["das Handout","الملخص المطبوع","محايد"],
  ["die Diskussion leiten","يدير المناقشة","تعبير"]
 ],
 "grammar":{
  "t":"تراكيب اسم + فعل (Funktionsverbgefüge)",
  "b":"بدل فعل واحد بنستخدم اسم + فعل: eine Frage stellen، zur Verfügung stellen، in Frage stellen، Bezug nehmen auf. دي صيغة رسمية شائعة في الأكاديمي والإداري.",
  "table":{"h":["التراكيب","المعنى"],"r":[["eine Frage stellen","يسأل"],["zur Verfügung stellen","يتيح"],["Bezug nehmen auf","يشير إلى"],["in Frage stellen","يشكك في"]]}
 },
 "dialog":{
  "t":"بعد العرض",
  "lines":[
   ["Professor","Ihr Referat war anschaulich. Gehen Sie auf die Kritik ein?","عرضك كان واضح. هتتناول النقد؟"],
   ["Ahmed","Gern. Ich möchte auf zwei Punkte eingehen.","بكل سرور. عايز أتناول نقطتين."],
   ["Professor","Stellen Sie Ihre These noch einmal klar.","اطرح أطروحتك تاني بوضوح."],
   ["Ahmed","Meine These lautet, dass Sprachkurse die Integration fördern.","أطروحتي إن كورسات اللغة بتدعم الاندماج."],
   ["Professor","Stellen Sie das Handout zur Verfügung?","هتتيح الملخص؟"],
   ["Ahmed","Ja, ich stelle es heute zur Verfügung und leite die Diskussion.","أيوه، هتيحه النهارده وهَدير المناقشة."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه التركيب الصح؟","o":["eine Frage stellen","eine Frage machen","eine Frage geben","eine Frage nehmen"],"a":0},
  {"k":"fill","q":"Ich möchte auf zwei Punkte ___.","a":"eingehen","hint":"يتناول + auf"},
  {"k":"fill","q":"Ich stelle das Handout zur ___.","a":"Verfügung","hint":"zur Verfügung stellen"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["These","Meine","lautet","klar"],"a":"Meine These lautet klar"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Ihr Referat war anschaulich."}
 ],
 "speak":"Ich möchte auf zwei Punkte eingehen und die Diskussion leiten."
},
{
 "id":"c1-10","level":"C1","n":10,
 "de":"Karriere und Verantwortung","ar":"المسار المهني والمسؤولية",
 "goal":"تتكلم عن قرارات مهنية صعبة، توزن المخاطر، وتتفاوض بثقة.",
 "vocab":[
  ["die Entscheidung","القرار","مؤنث"],
  ["die Verantwortung tragen","يتحمّل المسؤولية","تعبير"],
  ["die Perspektive","المنظور / الأفق","مؤنث"],
  ["abwägen","يوازن","فعل شاذ"],
  ["die Konsequenz","النتيجة / التبعة","مؤنث"],
  ["die Führungskraft","القيادي","مؤنث"],
  ["die Vereinbarkeit","التوفيق بين","مؤنث"],
  ["die Erwartung","التوقع","مؤنث"],
  ["die Weiterentwicklung","التطور المستمر","مؤنث"],
  ["die Zufriedenheit","الرضا","مؤنث"]
 ],
 "grammar":{
  "t":"Konjunktiv II للمسافة والتهذيب في العمل",
  "b":"في المواقف الرسمية بنستخدم Konjunktiv II عشان نخفف الحكم: Ich würde vorschlagen, dass wir die Entscheidung verschieben. · Es wäre sinnvoll, die Erwartungen zu klären. · Könnten wir das später besprechen?",
  "table":{"h":["الجملة","معناها"],"r":[["Ich würde vorschlagen, dass wir warten.","كنت أقترح نستنى."],["Es wäre sinnvoll, das zu klären.","كان هيبقى منطقي نوضح ده."],["Könnten wir das später besprechen?","نقدر نتكلم فيه بعدين؟"]]}
 },
 "dialog":{
  "t":"مناقشة قرار مهني",
  "lines":[
   ["Chefin","Sie haben zwei Angebote. Wie wägen Sie ab?","عندك عرضين. بتوازن بينهم إزاي؟"],
   ["Ahmed","Ich würde die Perspektive langfristig bewerten, nicht nur das Gehalt.","هقيّم الأفق على المدى الطويل، مش الراتب بس."],
   ["Chefin","Und die Verantwortung?","والمسؤولية؟"],
   ["Ahmed","Als Führungskraft trägt man Verantwortung für das Team.","القيادي بيتحمّل مسؤولية الفريق."],
   ["Chefin","Was wäre Ihnen wichtiger: Zufriedenheit oder Weiterentwicklung?","إيه الأهم عندك: الرضا ولا التطور؟"],
   ["Ahmed","Es wäre sinnvoll, beides zu verbinden.","كان هيبقى منطقي نجمع الاتنين."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصيغة المؤدبة للاقتراح؟","o":["Ich würde vorschlagen, dass wir warten.","Ich schlage vor, dass wir warten müssen.","Ich will, dass wir warten.","Wir warten."],"a":0},
  {"k":"fill","q":"Es ___ sinnvoll, die Erwartungen zu klären.","a":"wäre","hint":"Konjunktiv II من sein"},
  {"k":"fill","q":"Als Führungskraft ___ man Verantwortung.","a":"trägt","hint":"من tragen مع man"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["langfristig","Perspektive","Ich","die","bewerte"],"a":"Ich bewerte die Perspektive langfristig"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Könnten wir das später besprechen?"}
 ],
 "speak":"Ich würde vorschlagen, dass wir die Entscheidung verschieben."
}
]

L += [
{
 "id":"c1-11","level":"C1","n":11,
 "de":"Medienkritik","ar":"نقد الإعلام",
 "goal":"تحلّل تغطية إعلامية، تنقل تصريحات، وتقيّم المصداقية.",
 "vocab":[
  ["die Berichterstattung","التغطية","مؤنث"],
  ["die Zuspitzung","التضخيم / التصعيد","مؤنث"],
  ["die Quelle","المصدر","مؤنث"],
  ["die Verzerrung","التشويه","مؤنث"],
  ["die Sorgfaltspflicht","واجب الدقة","مؤنث"],
  ["die Reichweite","الانتشار","مؤنث"],
  ["die Kritik üben","يوجه نقد","تعبير"],
  ["die Öffentlichkeit","الرأي العام","مؤنث"],
  ["nachvollziehbar","مفهوم / قابل للتتبع","صفة"],
  ["die Verantwortung","المسؤولية","مؤنث"]
 ],
 "grammar":{
  "t":"الكلام غير المباشر: Konjunktiv I للتحفظ",
  "b":"لما تنقل كلام ومش عايز تتبناه: Der Sender behauptet, die Quelle sei geprüft worden. · Die Kritiker sagen, die Berichterstattung verzerre das Bild. صيغة Konjunktiv I (sei، habe، verzerre) بتعلن إن ده كلام غيرك.",
  "table":{"h":["مباشر","غير مباشر"],"r":[["Die Quelle ist geprüft.","Er behauptet, die Quelle sei geprüft."],["Die Berichterstattung verzerrt das Bild.","Sie sagen, sie verzerre das Bild."],["Wir haben gründlich recherchiert.","Der Sender erklärt, man habe gründlich recherchiert."]]}
 },
 "dialog":{
  "t":"تحليل تغطية",
  "lines":[
   ["Kollegin","Wie bewerten Sie die Berichterstattung?","بتقيّم التغطية إزاي؟"],
   ["Ahmed","Der Sender behauptet, die Quelle sei geprüft worden, aber das ist nicht nachvollziehbar.","القناة بتقول إن المصدر اتفحص، بس ده مش قابل للتتبع."],
   ["Kollegin","Gibt es eine Verzerrung?","فيه تشويه؟"],
   ["Ahmed","Ja, durch Zuspitzung in der Überschrift.","أيوه، عن طريق التضخيم في العنوان."],
   ["Kollegin","Und die Verantwortung der Redaktion?","ومسؤولية التحرير؟"],
   ["Ahmed","Die Sorgfaltspflicht gilt trotz des Drucks der Reichweite.","واجب الدقة ساري رغم ضغط الانتشار."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصح في نقل كلام غيرك؟","o":["Der Sender behauptet, die Quelle sei geprüft.","Der Sender behauptet, die Quelle ist geprüft gewesen.","Der Sender behauptet die Quelle sei geprüft.","Der Sender behauptet, dass sei die Quelle geprüft."],"a":0},
  {"k":"fill","q":"Sie sagen, die Berichterstattung ___ das Bild. (verzerren, Konjunktiv I)","a":"verzerre","hint":"Konjunktiv I"},
  {"k":"fill","q":"Die ___ gilt auch bei hoher Reichweite.","a":"Sorgfaltspflicht","hint":"واجب الدقة"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["eine","gibt","Verzerrung","Es"],"a":"Es gibt eine Verzerrung"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Das ist nicht nachvollziehbar."}
 ],
 "speak":"Der Sender behauptet, die Quelle sei geprüft worden."
},
{
 "id":"c1-12","level":"C1","n":12,
 "de":"Umweltpolitik","ar":"السياسة البيئية",
 "goal":"تناقش سياسة بيئية، تذكر أرقام، وتقترح إجراءات عملية.",
 "vocab":[
  ["die Klimapolitik","سياسة المناخ","مؤنث"],
  ["die Vorgabe","التوجيه / الحد","مؤنث"],
  ["die Emission","الانبعاث","مؤنث"],
  ["die Subvention","الدعم المالي","مؤنث"],
  ["verbindlich","ملزم","صفة"],
  ["die Bilanz","الحصيلة","مؤنث"],
  ["die Zielvorgabe","الهدف المحدد","مؤنث"],
  ["umsetzen","ينفّذ","فعل منفصل"],
  ["die Akzeptanz","القبول","مؤنث"],
  ["die Verlagerung","النقل / التحويل","مؤنث"]
 ],
 "grammar":{
  "t":"الصفة الممتدة (Partizipialattribute)",
  "b":"بنحط جملة وصفية قبل الاسم: die von der Regierung beschlossenen Vorgaben = التوجيهات اللي الحكومة أقرتها. الشكل: Partizip II + نهاية الصفة قبل الاسم.",
  "table":{"h":["الجملة","معناها"],"r":[["die von der Regierung beschlossenen Vorgaben","التوجيهات اللي الحكومة أقرتها"],["die stark gestiegenen Emissionen","الانبعاثات اللي زادت بقوة"],["die noch offenen Fragen","الأسئلة اللي لسه مفتوحة"]]}
 },
 "dialog":{
  "t":"نقاش سياسة",
  "lines":[
   ["Kollege","Sind die von der Regierung beschlossenen Vorgaben realistisch?","التوجيهات اللي الحكومة أقرتها واقعية؟"],
   ["Ahmed","Teilweise. Die stark gestiegenen Emissionen zeigen, dass wir schneller handeln müssen.","جزئيًا. الانبعاثات اللي زادت بتبيّن إن لازم نتحرك أسرع."],
   ["Kollege","Welche Maßnahmen schlagen Sie vor?","بتقترح إيه إجراءات؟"],
   ["Ahmed","Verbindliche Zielvorgaben und Subventionen für den Nahverkehr.","أهداف ملزمة ودعم للمواصلات العامة."],
   ["Kollege","Und die Akzeptanz in der Bevölkerung?","والقبول عند الناس؟"],
   ["Ahmed","Die steigt, wenn die Maßnahmen sozial ausgeglichen werden.","بيزيد لو الإجراءات متوازنة اجتماعيًا."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى «die stark gestiegenen Emissionen»؟","o":["الانبعاثات اللي زادت بقوة","الانبعاثات اللي هتقل","الانبعاثات القديمة","الانبعاثات الممنوعة"],"a":0},
  {"k":"fill","q":"Die Vorgaben müssen ___ werden.","a":"umgesetzt","hint":"Partizip II من umsetzen"},
  {"k":"fill","q":"Die ___ in der Bevölkerung steigt.","a":"Akzeptanz","hint":"القبول"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["schneller","Wir","handeln","müssen"],"a":"Wir müssen schneller handeln"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Zielvorgaben sind verbindlich."}
 ],
 "speak":"Wir brauchen verbindliche Zielvorgaben und Subventionen."
},
{
 "id":"c1-13","level":"C1","n":13,
 "de":"Interkulturelle Kommunikation","ar":"التواصل بين الثقافات",
 "goal":"تتكلم عن فروق ثقافية في الشغل، تتفادى سوء الفهم، وتشرح توقعاتك.",
 "vocab":[
  ["die Erwartung","التوقع","مؤنث"],
  ["die Direktheit","المباشرة","مؤنث"],
  ["das Missverständnis","سوء الفهم","محايد"],
  ["die Hierarchie","التسلسل الهرمي","مؤنث"],
  ["der Umgang","التعامل","مذكر"],
  ["die Rückmeldung","التعقيب","مؤنث"],
  ["vermeiden","يتجنب","فعل شاذ: du vermeidest"],
  ["die Anpassung","التكيّف","مؤنث"],
  ["respektvoll","باحترام","صفة"],
  ["die Erwartungshaltung","نمط التوقعات","مؤنث"]
 ],
 "grammar":{
  "t":"حروف الجر مع Genitiv + الاسمية",
  "b":"في النصوص الرسمية: aufgrund der unterschiedlichen Erwartungshaltungen، hinsichtlich der Hierarchie، trotz des Missverständnisses. الحروف دي بتاخد Genitiv وبتخلي الأسلوب أكاديمي.",
  "table":{"h":["الحرف","مثال"],"r":[["aufgrund","aufgrund der Erwartungen"],["hinsichtlich","hinsichtlich der Hierarchie"],["trotz","trotz des Missverständnisses"],["während","während der Besprechung"]]}
 },
 "dialog":{
  "t":"ورشة تواصل",
  "lines":[
   ["Trainerin","Wo entstehen Missverständnisse im Team?","سوء الفهم بيحصل فين في الفريق؟"],
   ["Ahmed","Aufgrund der unterschiedlichen Erwartungshaltungen bei der Rückmeldung.","بسبب اختلاف نمط التوقعات في التعقيب."],
   ["Trainerin","Was hilft gegen Direktheit, die verletzt?","إيه اللي بيساعد ضد المباشرة اللي بتجرح؟"],
   ["Ahmed","Respektvolle Formulierungen und klare Regeln im Umgang.","صياغات باحترام وقواعد واضحة في التعامل."],
   ["Trainerin","Und die Hierarchie?","والتسلسل الهرمي؟"],
   ["Ahmed","Hinsichtlich der Hierarchie brauchen wir klare Anpassung, nicht Vermeidung.","بخصوص التسلسل محتاجين تكيّف واضح، مش تجنّب."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الصح؟","o":["aufgrund der unterschiedlichen Erwartungen","aufgrund die unterschiedlichen Erwartungen","aufgrund dem unterschiedlichen Erwartungen","aufgrund den unterschiedlichen Erwartungen"],"a":0},
  {"k":"fill","q":"___ der Hierarchie brauchen wir klare Regeln.","a":"Hinsichtlich","hint":"بخصوص"},
  {"k":"fill","q":"Wir müssen Missverständnisse ___.","a":"vermeiden","hint":"يتجنب"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["Respektvoll","Umgang","im","ist","wichtig"],"a":"Respektvoll im Umgang ist wichtig"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Wo entstehen Missverständnisse?"}
 ],
 "speak":"Aufgrund der unterschiedlichen Erwartungen entstehen Missverständnisse."
},
{
 "id":"c1-14","level":"C1","n":14,
 "de":"Statistik und Daten","ar":"الإحصاء والبيانات",
 "goal":"تقرأ جدول أو رسم بياني، تصف اتجاهًا، وتستنتج بحذر.",
 "vocab":[
  ["die Statistik","الإحصاء","مؤنث"],
  ["der Anteil","النسبة","مذكر"],
  ["der Rückgang","التراجع","مذكر"],
  ["der Anstieg","الزيادة","مذكر"],
  ["im Vergleich zu","بالمقارنة بـ","تعبير"],
  ["durchschnittlich","في المتوسط","صفة"],
  ["die Tendenz","الاتجاه","مؤنث"],
  ["signifikant","دال إحصائيًا","صفة"],
  ["die Datenlage","وضع البيانات","مؤنث"],
  ["die Prognose","التوقع","مؤنث"]
 ],
 "grammar":{
  "t":"وصف الأرقام: Passiv + Nominalstil",
  "b":"في وصف البيانات: Der Anteil der Teilnehmer wurde um zehn Prozent erhöht. · Ein leichter Anstieg ist zu beobachten. · Die Werte lassen sich nur teilweise vergleichen.",
  "table":{"h":["الجملة","معناها"],"r":[["Ein Anstieg ist zu beobachten.","فيه زيادة ملحوظة."],["Der Anteil wurde erhöht.","النسبة اتزودت."],["Die Werte lassen sich vergleichen.","القيم ممكن تتقارن."]]}
 },
 "dialog":{
  "t":"تحليل بيانات",
  "lines":[
   ["Kollegin","Was zeigt die Statistik?","الإحصاء بيوضح إيه؟"],
   ["Ahmed","Im Vergleich zum Vorjahr ist ein leichter Anstieg zu beobachten.","بالمقارنة بالسنة اللي فاتت فيه زيادة بسيطة."],
   ["Kollegin","Ist der Rückgang bei den Jüngeren signifikant?","التراجع عند الشباب دال إحصائيًا؟"],
   ["Ahmed","Nein, die Datenlage reicht dafür nicht.","لأ، البيانات مش كفاية لكده."],
   ["Kollegin","Welche Tendenz sehen Sie?","بتشوف إيه اتجاه؟"],
   ["Ahmed","Eine vorsichtige Prognose: Der Anteil bleibt stabil.","توقع حذر: النسبة هتفضل ثابتة."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه معنى «ein leichter Anstieg ist zu beobachten»؟","o":["فيه زيادة بسيطة ملحوظة","فيه تراجع بسيط","مفيش تغيير","البيانات غلط"],"a":0},
  {"k":"fill","q":"Der Anteil wurde um zehn Prozent ___.","a":"erhöht","hint":"Partizip II من erhöhen"},
  {"k":"fill","q":"Die Datenlage ist nicht ___.","a":"signifikant","hint":"دال"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["zeigt","Statistik","Was","die"],"a":"Was zeigt die Statistik"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Der Anteil bleibt stabil."}
 ],
 "speak":"Im Vergleich zum Vorjahr ist ein leichter Anstieg zu beobachten."
},
{
 "id":"c1-15","level":"C1","n":15,
 "de":"Abschluss: Vorstellungsgespräch","ar":"الختام: مقابلة عمل بمستوى عالي",
 "goal":"تدير مقابلة عمل بمستوى C1، تشرح قراراتك، وتتفاوض باحتراف.",
 "vocab":[
  ["die Laufbahn","المسار المهني","مؤنث"],
  ["die Kompetenz","الكفاءة","مؤنث"],
  ["die Eigenverantwortung","المسؤولية الذاتية","مؤنث"],
  ["die Schnittstelle","نقطة التقاطع","مؤنث"],
  ["ausbauen","يطوّر / يوسّع","فعل منفصل"],
  ["die Zielsetzung","تحديد الهدف","مؤنث"],
  ["die Erwartung","التوقع","مؤنث"],
  ["überzeugen","يقنع","فعل منتظم"],
  ["die Verhandlung","المفاوضة","مؤنث"],
  ["die Perspektive","الأفق","مؤنث"]
 ],
 "grammar":{
  "t":"بناء الحجة في المقابلة: Konnektoren + Konjunktiv II",
  "b":"اجمع بين الروابط والأسلوب المؤدب: Da ich drei Jahre Erfahrung habe, würde ich die Stelle gern übernehmen. · Obwohl die Aufgabe komplex ist, sehe ich eine klare Perspektive. · Sofern wir uns einigen, könnte ich im Mai anfangen.",
  "table":{"h":["الجملة","معناها"],"r":[["Da ich Erfahrung habe, würde ich gern starten.","بما إن عندي خبرة، أحب أبدأ."],["Obwohl die Aufgabe komplex ist, sehe ich eine Perspektive.","رغم إن المهمة معقدة، شايف أفق."],["Sofern wir uns einigen, könnte ich im Mai anfangen.","لو اتفقنا، أقدر أبدأ في مايو."]]}
 },
 "dialog":{
  "t":"مقابلة C1",
  "lines":[
   ["Chefin","Warum passt diese Stelle zu Ihrer Laufbahn?","ليه الوظيفة دي مناسبة لمسارك؟"],
   ["Ahmed","Da ich an der Schnittstelle von Vertrieb und Technik gearbeitet habe, passe ich gut.","بما إني اشتغلت عند تقاطع البيع والتقني، أنا مناسب."],
   ["Chefin","Wo wollen Sie sich ausbauen?","عايز تطوّر نفسك فين؟"],
   ["Ahmed","In der Führung und in der Zielsetzung für Teams.","في القيادة وتحديد الأهداف للفرق."],
   ["Chefin","Was erwarten Sie von uns?","بتتوقع مننا إيه؟"],
   ["Ahmed","Klare Erwartungen. Sofern wir uns einigen, könnte ich im Mai anfangen.","توقعات واضحة. لو اتفقنا، أقدر أبدأ في مايو."]
  ]
 },
 "ex":[
  {"k":"mcq","q":"إيه الجملة الصح؟","o":["Da ich Erfahrung habe, würde ich gern starten.","Da ich Erfahrung habe, ich würde gern starten.","Weil ich Erfahrung habe, würde ich gern starten würde.","Da habe ich Erfahrung, würde gern starten."],"a":0},
  {"k":"fill","q":"___ wir uns einigen, könnte ich im Mai anfangen.","a":"Sofern","hint":"بشرط"},
  {"k":"fill","q":"Ich möchte meine Kompetenzen ___.","a":"ausbauen","hint":"يطوّر"},
  {"k":"order","q":"رتّب الكلمات لتكوين جملة صحيحة:","w":["von","erwarte","Was","Sie","uns"],"a":"Was erwarten Sie von uns"},
  {"k":"listen","q":"اسمع الجملة واكتبها:","a":"Die Stelle passt zu meiner Laufbahn."}
 ],
 "speak":"Da ich an der Schnittstelle gearbeitet habe, passe ich gut zu dieser Stelle."
}
]
