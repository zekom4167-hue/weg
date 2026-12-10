# -*- coding: utf-8 -*-
import json, sys, importlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import data_tracks
import data_goethe_a1, data_goethe_a2, data_goethe_b1
import data_a1, data_a1x, data_a2, data_a2x, data_b1, data_b1x, data_b2, data_b2x, data_c1, data_c1x, data_c2, data_c2x, data_extra

TRACK_LESSONS = [l for t in data_tracks.TRACKS for l in t["lessons"]]
lessons = data_a1.L + data_a1x.L + data_a2.L + data_a2x.L + data_b1.L + data_b1x.L + data_b2.L + data_b2x.L + data_c1.L + data_c1x.L + data_c2.L + data_c2x.L + TRACK_LESSONS

ROADMAP_RAW = [
 ["1","النسخة الأولى — 30 درس A1–C2","المفردات والقواعد والحوارات والتمارين والنطق ومراجعة الكلمات"],
 ["2","استماع أطول + سرعات صوت","جمل أطول وسرعة بطيئة للمبتدئين"],
 ["3","قاموس بحث فوري","تدور على أي كلمة عربي أو ألماني وتلاقيها"],
 ["4","مراجعة متباعدة كاملة","6 صناديق تكرار ومواعيد مراجعة ذكية"],
 ["5","اختبار قصير بعد كل درس","5 أسئلة ونتيجة فورية"],
 ["6","شغل بدون نت (PWA)","تثبيت على الشاشة الرئيسية ويفتح أوفلاين"],
 ["7","تذكير يومي","إشعار بموعد درسك"],
 ["8","إحصائيات أسبوعية","أيام النشاط وعدد الكلمات الجديدة"],
 ["9","حوارات تفاعلية","تسمع وتختار ردك وتكمل المحادثة"],
 ["10","تصحيح النطق","تسجّل صوتك وتقارن"],
 ["11","10 دروس A1 إضافية","مواقف: المطار، الفندق، السكن"],
 ["12","10 دروس A2 إضافية","مواقف: البنك، التأمين، الطبيب"],
 ["13","10 دروس B1 إضافية","مواقف: الشغل، المدرسة، الحكومة"],
 ["14","10 دروس B2 إضافية","مواقف: التفاوض، الإعلام، المجتمع"],
 ["15","10 دروس C1 إضافية","نصوص أكاديمية وتحليل"],
 ["16","10 دروس C2 إضافية","أسلوب وأدب ونقد"],
 ["17","ألماني الشغل","جلسات مقابلات عمل ومصطلحات مهنية"],
 ["18","ألماني طبي","مواعيد، أعراض، تأمين صحي"],
 ["19","ألماني الحكومة","Anmeldung، ضرائب، أوراق الإقامة"],
 ["20","مفردات أكاديمية","كلمات الجامعة والبحث"],
 ["21","تمارين كتابة","تكتب نص والتطبيق يديك ملاحظات"],
 ["22","نموذج Goethe A1 كامل","قراءة وسماع وكتابة وكلام"],
 ["23","نموذج Goethe A2 كامل","بنفس الشكل"],
 ["24","نموذج Goethe B1 كامل","بنفس الشكل"],
 ["25","نموذج Goethe B2 كامل","بنفس الشكل"],
 ["26","نموذج Goethe C1 كامل","بنفس الشكل"],
 ["27","نموذج Goethe C2 كامل","بنفس الشكل"],
 ["28","بطاقات بالصور","تعلّم المفردات بالصور"],
 ["29","لعبة مفردات","تحدي سريع بين كلماتك"],
 ["30","تحدي يومي","مهمة صغيرة كل يوم"],
 ["31","لوحة إنجازات","شارات ونقاط"],
 ["32","نسخة احتياطية","تصدير واستيراد تقدّمك"],
 ["33","مزامنة بين الأجهزة","نفس التقدّم على الموبايل والكمبيوتر"],
 ["34","هدف يومي","تحدد عدد دقايق وتتابع"],
 ["35","خطة 30 يوم","جدول جاهز من A1 لـ B1"],
 ["36","حزمة السفر","جمل المطار والفندق والمطعم"],
 ["37","حزمة العمل","إيميلات ومكالمات واجتماعات"],
 ["38","حزمة الدراسة","جامعة وسكن وطالب"],
 ["39","قواعد مصورة","شرح بالأشكال والجداول"],
 ["40","كل الأفعال الشاذة","جدول كامل ومصنّف"],
 ["41","قاموس موسّع","مفردات أكتر لكل مستوى"],
 ["42","عبارات جاهزة","Redemittel للكلام والكتابة"],
 ["43","تدريب الأرقام والأسعار","سماع أرقام ومواقف شراء"],
 ["44","محاكي مقابلة عمل","أسئلة شائعة وإجابات نموذجية"],
 ["45","صوت أبطأ","وضع النطق التعليمي"],
 ["46","ترجمة بالضغط","دوس على أي كلمة تشوف معناها"],
 ["47","وضع تلقائي","نهاري/ليلي حسب الوقت"],
 ["48","دعم التابلت والكمبيوتر","واجهة أوسع"],
 ["49","تحسين السرعة","أخف وأسرع على الموبايل"],
 ["50","النسخة الكاملة","كل المحتوى والامتحانات والمراجعة النهائية"],
 ["51","خطوة اختبار جوه الدرس","ست خطوات لكل درس وآخرها اختبار ٥ أسئلة"],
 ["52","مراجعة أذكى وجدول ٧ أيام","صناديق أوضح وكلمات صعبة وجدول أسبوعي"],
 ["53","بحث سريع في كل حاجة","شاشة بحث واحدة للدروس والكلمات والشاشات + ملف أخف"],
 ["54","بنك الأخطاء واختبار كلماتي","كل غلطة بتتسجل لوحدها واختبار من كلماتك المحفوظة"],
 ["55","المراجعة النهائية وسجل الامتحانات","اختبار ٢٠ سؤال + كل محاولة بتاريخها ودرجتها"],
 ["56","مراجعة ٦٠ ثانية وملاحظات الدروس","دقيقة مراجعة سريعة وملاحظة لكل درس"],
 ["57","ملاحظة لكل كلمة","تكتب ملاحظتك على أي كلمة وتظهر معاها في القاموس"],
 ["58","خطتي النهارده","خطوات اليوم محسوبة من تقدّمك وأضعف مستوى عندك"],
 ["59","بحث في أخطائي","تدور في غلطاتك وتفلترها بالدروس والامتحانات"],
 ["60","ملاحظاتي في ملف","تصدير ملاحظات الكلمات والدروس كلها في ملف واحد"],
 ["61","قاموسي بالأصعب الأول","ترتيب كلماتك باللي بتغلط فيه أكتر"],
 ["62","تصدير سجل الامتحانات","سجل امتحاناتك كملف CSV بتاريخه ودرجته"],
 ["63","تقويم الالتزام","٣٠ يوم في مربعات — تعرف التزمت إمتى وقطعت إمتى"],
 ["64","راجع أخطاءك كبطاقات","بطاقة لكل غلطة، والإجابة مخبية لحد ما تفكر"],
 ["65","ملخص تقدّمي في ملف","تصدير ملخص كامل لتقدّمك في ملف نص مقروء"],
 ["66","ملاحظاتك في البحث","ابحث بكلام من ملاحظتك والدرس يطلعلك"],
 ["67","المستحق بكرة","شوف كلمات بكرة وراجعهم بدري لو حبيت"],
 ["68","كلمات كل مستوى","عدد كلمات كل مستوى والمحفوظ منهم في شاشة المستويات"],
 ["69","المستحق بكرة من الرئيسية","زرار في الرئيسية بيقول كام كلمة مستحقة بكرة وتراجعهم بدري"],
 ["70","سياق الكلمة في المراجعة","المستوى والدرس بيظهروا جوه كارت المراجعة"],
 ["71","أصعب كلماتك في كل مستوى","صفحة تقدّمي بتوريك أصعب ٣ كلمات في كل مستوى"]
]

ROADMAP_DONE = {28,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,29,30,31,32,34,35,36,40,42,43,20,22,23,24,25,26,27,46,47,48,37,38,39,41,44,45}
ROADMAP = [[r[0], r[1], r[2], int(r[0]) in ROADMAP_DONE] for r in ROADMAP_RAW]

data = {
 "version": "7.5",
 "levels": data_extra.LEVELS,
 "lessons": lessons,
 "verbs": data_extra.VERBS,
 "placement": data_extra.PLACEMENT,
 "exams": data_extra.EXAMS,
 "alphabet": data_extra.ALPHABET,
 "tips": data_extra.TIPS,
 "roadmap": ROADMAP,
 "tracks": data_tracks.TRACKS,
 "goethe": {"A1": data_goethe_a1.G, "A2": data_goethe_a2.G, "B1": data_goethe_b1.G},
 "doneCount": len(ROADMAP_DONE),
}

# ---- validation ----
errors = []
ids = set()
vocab_count = 0
for l in lessons:
    for k in ("id","level","n","de","ar","goal","vocab","grammar","dialog","ex","speak"):
        if k not in l: errors.append(f"{l.get('id','?')}: missing {k}")
    if l["id"] in ids: errors.append("dup id "+l["id"])
    ids.add(l["id"])
    vocab_count += len(l["vocab"])
    for v in l["vocab"]:
        if len(v) != 3: errors.append(f"{l['id']}: vocab tuple {v}")
    g = l["grammar"]
    if "t" not in g or "b" not in g: errors.append(f"{l['id']}: grammar keys")
    if "table" in g:
        t = g["table"]
        if len(t["h"]) != len(t["r"][0]): errors.append(f"{l['id']}: grammar table width")
        for r in t["r"]:
            if len(r) != len(t["h"]): errors.append(f"{l['id']}: table row width {r}")
    for line in l["dialog"]["lines"]:
        if len(line) != 3: errors.append(f"{l['id']}: dialog line {line}")
    for e in l["ex"]:
        if e["k"] not in ("mcq","fill","order","listen"): errors.append(f"{l['id']}: ex kind {e['k']}")
        if e["k"] == "mcq" and not (0 <= e["a"] < len(e["o"])): errors.append(f"{l['id']}: mcq answer index")
        if e["k"] in ("fill","order","listen") and not e.get("a"): errors.append(f"{l['id']}: missing answer")
        if e["k"] == "order" and not e.get("w"): errors.append(f"{l['id']}: order words")

levels_found = sorted({l["level"] for l in lessons})
if not set(["A1","A2","B1","B2","C1","C2"]).issubset(set(levels_found)):
    errors.append("levels: "+str(levels_found))
if len(lessons) < 30: errors.append(f"only {len(lessons)} lessons")

if errors:
    print("VALIDATION ERRORS:")
    for e in errors: print(" -", e)
    sys.exit(1)

here = os.path.dirname(os.path.abspath(__file__))
cssf = os.path.join(here,"app.min.css" if os.path.exists(os.path.join(here,"app.min.css")) else "app.css")
css = open(cssf,encoding="utf-8").read()
jsf = os.path.join(here,"app.min.js" if os.path.exists(os.path.join(here,"app.min.js")) else "app.js")
js = open(jsf,encoding="utf-8").read()
shell = open(os.path.join(here,"shell.html"),encoding="utf-8").read()
blob = json.dumps(data, ensure_ascii=False, separators=(",",":"))
html = shell.replace("{{CSS}}",css).replace("{{JS}}",js).replace("{{DATA}}",blob)
out = os.path.join(here,"index.html")
open(out,"w",encoding="utf-8").write(html)
print(f"OK lessons={len(lessons)} vocab={vocab_count} verbs={len(data['verbs'])} placement={len(data['placement'])} size={len(html)//1024}KB")
