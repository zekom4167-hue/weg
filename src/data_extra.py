# -*- coding: utf-8 -*-

# A0: الأصوات والحروف للأجانب
ALPHABET = {
 "t":"الأصوات الألمانية الصعبة على الناطقين بالعربية",
 "b":"الألماني بيتكتب زي ما بيتنطق تقريباً، لكن فيه أصوات مش موجودة في العربي. اتدرّب على دول الأول، وبعدها الكلمات هتبقى أسهل بكتير.",
 "items":[
  {"s":"ch","ex":"Buch, ich, Licht","ar":"صوت زي 'خ' خفيفة بعد a/o/u، وزي 'ش' خفيفة جداً بعد i/e"},
  {"s":"ü","ex":"für, über, müde","ar":"زي 'إي' بس بضم الشفايف"},
  {"s":"ö","ex":"schön, können, hören","ar":"زي 'إيه' بضم الشفايف"},
  {"s":"ä","ex":"Bär, Käse, spät","ar":"زي 'إيه' مفتوحة"},
  {"s":"ß","ex":"Straße, heißen","ar":"زي s مضاعفة (س قوية)"},
  {"s":"r","ex":"rot, arbeiten, Vater","ar":"في أول الكلمة من الحلق، وفي آخرها خفيفة زي 'أ'"},
  {"s":"w","ex":"was, wohnen","ar":"زي v الإنجليزي (ف)"},
  {"s":"v","ex":"Vater, viel","ar":"زي f (ف)"},
  {"s":"z","ex":"Zeit, Zug","ar":"زي ts (تس)"},
  {"s":"sch","ex":"Schule, Fisch","ar":"زي 'ش'"},
  {"s":"ei / ie","ex":"mein / Liebe","ar":"ei = آي، ie = إي طويلة"},
  {"s":"eu / äu","ex":"neu, Häuser","ar":"زي 'أوي'"}
 ]}

# جدول تصريف الأفعال
VERBS = [
 {"inf":"sein","ar":"يكون","praes":["bin","bist","ist","sind","seid","sind"],"praet":["war","warst","war","waren","wart","waren"],"perf":"ist gewesen"},
 {"inf":"haben","ar":"يملك","praes":["habe","hast","hat","haben","habt","haben"],"praet":["hatte","hattest","hatte","hatten","hattet","hatten"],"perf":"hat gehabt"},
 {"inf":"werden","ar":"يصبح","praes":["werde","wirst","wird","werden","werdet","werden"],"praet":["wurde","wurdest","wurde","wurden","wurdet","wurden"],"perf":"ist geworden"},
 {"inf":"gehen","ar":"يذهب","praes":["gehe","gehst","geht","gehen","geht","gehen"],"praet":["ging","gingst","ging","gingen","gingt","gingen"],"perf":"ist gegangen"},
 {"inf":"kommen","ar":"يجي","praes":["komme","kommst","kommt","kommen","kommt","kommen"],"praet":["kam","kamst","kam","kamen","kamt","kamen"],"perf":"ist gekommen"},
 {"inf":"machen","ar":"يعمل","praes":["mache","machst","macht","machen","macht","machen"],"praet":["machte","machtest","machte","machten","machtet","machten"],"perf":"hat gemacht"},
 {"inf":"arbeiten","ar":"يشتغل","praes":["arbeite","arbeitest","arbeitet","arbeiten","arbeitet","arbeiten"],"praet":["arbeitete","arbeitetest","arbeitete","arbeiteten","arbeitetet","arbeiteten"],"perf":"hat gearbeitet"},
 {"inf":"sprechen","ar":"يتكلم","praes":["spreche","sprichst","spricht","sprechen","sprecht","sprechen"],"praet":["sprach","sprachst","sprach","sprachen","spracht","sprachen"],"perf":"hat gesprochen"},
 {"inf":"fahren","ar":"يسوق / يسافر","praes":["fahre","fährst","fährt","fahren","fahrt","fahren"],"praet":["fuhr","fuhrst","fuhr","fuhren","fuhrt","fuhren"],"perf":"ist gefahren"},
 {"inf":"lesen","ar":"يقرأ","praes":["lese","liest","liest","lesen","lest","lesen"],"praet":["las","last","las","lasen","last","lasen"],"perf":"hat gelesen"},
 {"inf":"schreiben","ar":"يكتب","praes":["schreibe","schreibst","schreibt","schreiben","schreibt","schreiben"],"praet":["schrieb","schriebst","schrieb","schrieben","schriebt","schrieben"],"perf":"hat geschrieben"},
 {"inf":"essen","ar":"يأكل","praes":["esse","isst","isst","essen","esst","essen"],"praet":["aß","aßt","aß","aßen","aßt","aßen"],"perf":"hat gegessen"},
 {"inf":"trinken","ar":"يشرب","praes":["trinke","trinkst","trinkt","trinken","trinkt","trinken"],"praet":["trank","trankst","trank","tranken","trankt","tranken"],"perf":"hat getrunken"},
 {"inf":"sehen","ar":"يشوف","praes":["sehe","siehst","sieht","sehen","seht","sehen"],"praet":["sah","sahst","sah","sahen","saht","sahen"],"perf":"hat gesehen"},
 {"inf":"geben","ar":"يدّي","praes":["gebe","gibst","gibt","geben","gebt","geben"],"praet":["gab","gabst","gab","gaben","gabt","gaben"],"perf":"hat gegeben"},
 {"inf":"nehmen","ar":"ياخد","praes":["nehme","nimmst","nimmt","nehmen","nehmt","nehmen"],"praet":["nahm","nahmst","nahm","nahmen","nahmt","nahmen"],"perf":"hat genommen"},
 {"inf":"können","ar":"يقدر","praes":["kann","kannst","kann","können","könnt","können"],"praet":["konnte","konntest","konnte","konnten","konntet","konnten"],"perf":"hat gekonnt"},
 {"inf":"müssen","ar":"لازم","praes":["muss","musst","muss","müssen","müsst","müssen"],"praet":["musste","musstest","musste","mussten","musstet","mussten"],"perf":"hat gemusst"},
 {"inf":"dürfen","ar":"مسموح له","praes":["darf","darfst","darf","dürfen","dürft","dürfen"],"praet":["durfte","durftest","durfte","durften","durftet","durften"],"perf":"hat gedurft"},
 {"inf":"wollen","ar":"عايز","praes":["will","willst","will","wollen","wollt","wollen"],"praet":["wollte","wolltest","wollte","wollten","wolltet","wollten"],"perf":"hat gewollt"},
 {"inf":"sollen","ar":"المفروض","praes":["soll","sollst","soll","sollen","sollt","sollen"],"praet":["sollte","solltest","sollte","sollten","solltet","sollten"],"perf":"hat gesollt"},
 {"inf":"mögen","ar":"يحب","praes":["mag","magst","mag","mögen","mögt","mögen"],"praet":["mochte","mochtest","mochte","mochten","mochtet","mochten"],"perf":"hat gemocht"},
 {"inf":"aufstehen","ar":"يستيقظ","praes":["stehe auf","stehst auf","steht auf","stehen auf","steht auf","stehen auf"],"praet":["stand auf","standst auf","stand auf","standen auf","standet auf","standen auf"],"perf":"ist aufgestanden"},
 {"inf":"anrufen","ar":"يتصل","praes":["rufe an","rufst an","ruft an","rufen an","ruft an","rufen an"],"praet":["rief an","riefst an","rief an","riefen an","rieft an","riefen an"],"perf":"hat angerufen"}
]

# اختبار تحديد المستوى
PLACEMENT = [
 {"q":"___ du Student?","o":["Bist","Ist","Sein","Bin"],"a":0,"lvl":"A1"},
 {"q":"Das ist ___ Tasche.","o":["meine","mein","meinen","meiner"],"a":0,"lvl":"A1"},
 {"q":"Ich möchte ___ Kaffee, bitte.","o":["einen","ein","eine","einem"],"a":0,"lvl":"A1"},
 {"q":"___ Montag habe ich einen Termin.","o":["Am","Um","Im","An"],"a":0,"lvl":"A1"},
 {"q":"Ich stehe um sechs Uhr ___.","o":["auf","an","ein","aus"],"a":0,"lvl":"A2"},
 {"q":"Gestern ___ ich zum Arzt gegangen.","o":["bin","habe","war","hatte"],"a":0,"lvl":"A2"},
 {"q":"Das Buch liegt ___ dem Tisch.","o":["auf","in","an","über"],"a":0,"lvl":"A2"},
 {"q":"Ich fahre ___ dem Bus zur Arbeit.","o":["mit","in","auf","bei"],"a":0,"lvl":"A2"},
 {"q":"Ich komme später, ___ ich noch arbeite.","o":["weil","denn","deshalb","trotzdem"],"a":0,"lvl":"B1"},
 {"q":"Das Papier ___ recycelt.","o":["wird","werden","ist","hat"],"a":0,"lvl":"B1"},
 {"q":"Der Mann, ___ hier arbeitet, ist mein Lehrer.","o":["der","den","dem","das"],"a":0,"lvl":"B1"},
 {"q":"___ ich Zeit habe, gehe ich zur Behörde.","o":["Wenn","Dass","Weil","Ob"],"a":0,"lvl":"B1"},
 {"q":"Wenn ich Zeit gehabt ___, wäre ich gekommen.","o":["hätte","hatte","habe","würde"],"a":0,"lvl":"B2"},
 {"q":"Die Daten müssen geschützt ___.","o":["werden","worden","sein","haben"],"a":0,"lvl":"B2"},
 {"q":"Das ist ein ___ Film.","o":["guter","gute","gutes","guten"],"a":0,"lvl":"B2"},
 {"q":"Er sagt, er ___ zufrieden.","o":["sei","ist","wäre","war"],"a":0,"lvl":"B2"},
 {"q":"Die Studie ___, dass Stress die Leistung senkt.","o":["zeige","zeigt","zeigen","zeigte"],"a":0,"lvl":"C1"},
 {"q":"Der Ausstoß muss gesenkt ___.","o":["werden","sein","haben","worden"],"a":0,"lvl":"C1"},
 {"q":"Man fördert Demokratie, ___ man Bürger beteiligt.","o":["indem","sofern","zumal","anstatt"],"a":0,"lvl":"C1"},
 {"q":"Hätte er zugehört, ___ es nicht passiert.","o":["wäre","war","ist","würde"],"a":0,"lvl":"C2"},
 {"q":"Wir entscheiden morgen, es ___ denn, etwas ändert sich.","o":["sei","ist","wäre","wird"],"a":0,"lvl":"C2"},
 {"q":"Die Frist ist ___. (einhalten)","o":["einzuhalten","eingehalten","einhalten","halt"],"a":0,"lvl":"C2"}
]

# الامتحانات الرسمية
EXAMS = [
 {"n":"Goethe-Zertifikat A1","lvl":"A1","d":"امتحان المبتدئين: تعرّف بنفسك، أسئلة بسيطة عن اليومي. مناسب للسفر والبداية.","parts":"قراءة وكتابة + سماع + كلام","note":"النجاح من 60%"},
 {"n":"Goethe-Zertifikat A2","lvl":"A2","d":"تواصل بسيط في مواقف مألوفة: التسوق، العمل، العيلة.","parts":"قراءة + كتابة + سماع + كلام","note":"مطلوب أحياناً لم الشمل"},
 {"n":"Goethe-Zertifikat B1","lvl":"B1","d":"الأهم للعمل والإقامة: تقدر تتعامل مع معظم مواقف الحياة اليومية.","parts":"قراءة + سماع + كتابة + كلام","note":"بيطلبه كثير من أصحاب العمل"},
 {"n":"Goethe-Zertifikat B2","lvl":"B2","d":"لغة عمل جيدة: تناقش، تكتب نصوص واضحة، تفهم نصوص معقدة.","parts":"قراءة + سماع + كتابة + كلام","note":"مطلوب للدراسة في بعض التخصصات"},
 {"n":"Goethe-Zertifikat C1","lvl":"C1","d":"إتقان مهني: تستخدم اللغة بمرونة في الدراسة والعمل.","parts":"قراءة + سماع + كتابة + كلام","note":"مطلوب للدراسة والتخصصات الطبية"},
 {"n":"Goethe-Zertifikat C2 (GDS)","lvl":"C2","d":"أعلى مستوى رسمي: قريب من الناطق الأصلي.","parts":"قراءة + سماع + كتابة + كلام","note":"للتدريس والوظائف الأكاديمية"},
 {"n":"telc Deutsch","lvl":"A1–C1","d":"سلسلة امتحانات موازية لـ Goethe، منتشرة في ألمانيا وبتشمل امتحانات مهنية (Beruf).","parts":"حسب المستوى","note":"راجع المركز المعتمد"},
 {"n":"TestDaF","lvl":"B2–C1","d":"امتحان جامعي للدراسة في ألمانيا، درجاته من TDN 3 لـ TDN 5.","parts":"قراءة + سماع + كتابة + كلام","note":"مطلوب في جامعات كتير"},
 {"n":"DSH","lvl":"B2–C1","d":"امتحان لغة للقبول الجامعي بتعمله الجامعات نفسها.","parts":"قراءة + سماع + كتابة + كلام","note":"بتحدده كل جامعة"},
 {"n":"ÖSD","lvl":"A1–C2","d":"امتحان نمساوي معترف به دولياً، قريب في المستويات من Goethe.","parts":"حسب المستوى","note":"مناسب للنمسا"},
 {"n":"DTZ (Deutsch-Test für Zuwanderer)","lvl":"A2–B1","d":"امتحان اندماج للمهاجرين في ألمانيا، بتموّله دورات الاندماج.","parts":"قراءة + سماع + كتابة + كلام","note":"بيحدد مستوى A2 أو B1"},
 {"n":"Goethe-Test PRO","lvl":"A1–C1","d":"اختبار تحديد مستوى سريع في اللغة للعمل، مش شهادة رسمية.","parts":"قراءة + سماع","note":"للتقييم الداخلي للشركات"}
]

# خريطة المستويات
LEVELS = [
 {"id":"A1","n":"A1","t":"البداية المطلقة","d":"الحروف والأصوات، التحيات، التعريف بالنفس، الأرقام، الأكل، التسوق، الوقت.","eq":"يعادل تقريباً 0–1 في IELTS أو A1 في Duolingo"},
 {"id":"A2","n":"A2","t":"الحياة اليومية","d":"الروتين، السكن، المواصلات، الصحة، الشغل والتليفون، الماضي البسيط.","eq":"يعادل تقريباً 2–3 IELTS أو 30–50 في Duolingo"},
 {"id":"B1","n":"B1","t":"الاستقلال","d":"الأوراق الحكومية، الرأي والمناقشة، السفر، التعليم، البيئة، المبني للمجهول.","eq":"يعادل تقريباً 4–5 IELTS أو 60–75 في Duolingo"},
 {"id":"B2","n":"B2","t":"الطلاقة العملية","d":"الشغل والمقابلات، الصحة، الإعلام، الفن، المجتمع، تصريف الصفات والكلام المنقول.","eq":"يعادل تقريباً 5.5–6.5 IELTS أو 80–95 في Duolingo"},
 {"id":"C1","n":"C1","t":"الإتقان","d":"البحث العلمي، الاقتصاد، السياسة، الاستدامة، الأدب، الأسلوب الأكاديمي.","eq":"يعادل تقريباً 7–8 IELTS أو 100–115 في Duolingo"},
 {"id":"C2","n":"C2","t":"قريب من الناطق الأصلي","d":"الفلسفة، الترجمة، الكتابة الأكاديمية، التفاوض، الامتحان النهائي.","eq":"يعادل تقريباً 8.5–9 IELTS أو 120+ في Duolingo"}
]

# نصائح الدراسة
TIPS = [
 "٢٥ دقيقة في اليوم أفضل من ٣ ساعات مرة في الأسبوع. ثبّت وقت يومي.",
 "اسمع الجملة ٣ مرات وكررها بصوت عالي (shadowing) قبل ما تقراها.",
 "احفظ الاسم بأداته: der Tisch، مش Tisch لوحده.",
 "اكتب ٥ جمل جديدة كل يوم بالمفردات اللي اتعلمتها.",
 "المراجعة أهم من الجديد: راجع كلمات الأمس قبل الدرس الجديد.",
 "اتكلم مع نفسك بالألماني وأنت بتعمل حاجات عادية (الطبخ، الطريق).",
 "شوف أفلام أو فيديوهات ألمانية بترجمة ألمانية، مش عربي، عشان تتعوّد على الأصوات.",
 "امتحن نفسك بعد كل مستوى بـ اختبار تحديد المستوى في التطبيق."
]
