# -*- coding: utf-8 -*-
"""Weg 7.1 patch: per-word note (57), my plan (58), mistake search (59)."""
import io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
JS = os.path.join(HERE, 'app.js')
CSS = os.path.join(HERE, 'app.css')
BUILD = os.path.join(HERE, 'build.py')
SW = os.path.join(HERE, 'sw.js')

def read(p):
    return io.open(p, encoding='utf-8').read()

def write(p, s):
    io.open(p, 'w', encoding='utf-8').write(s)

js = read(JS)
orig_len = len(js)

def rep(old, new, cnt=1):
    global js
    assert js.count(old) == cnt, (js.count(old), old[:90])
    js = js.replace(old, new, cnt)

# ---------------------------------------------------------------- 1. new block
BLOCK = r'''/* ---------- v7.1: ملاحظة لكل كلمة (بند ٥٧) ---------- */
let WN_OPEN='';
function wnGet(de){const m=S.wn||{};return m[de]||''}
function wnCount(){const m=S.wn||{};return Object.keys(m).filter(function(k){return !!m[k]}).length}
function wnSet(de,v){
  if(!S.wn)S.wn={};
  const t=String(v||'').trim();
  if(t)S.wn[de]=t.slice(0,300);else delete S.wn[de];
  save();
}
function wnOpen(de){WN_OPEN=(WN_OPEN===de?'':de);window.scrollTo(0,0);render()}
function wnEditor(de){
  if(WN_OPEN!==de)return '';
  return `<div class="wnbox"><textarea class="inp wnote" maxlength="300" placeholder="ملاحظتك على الكلمة… (مثال: زي House بس بـ au)" oninput="wnSet('${esc(de)}',this.value)">${esc(wnGet(de))}</textarea>
    <div class="rowline" style="margin-top:6px"><span class="small">بتتحفظ لوحدها على جهازك</span>
    <button class="btn ghost" style="width:auto;margin:0;padding:6px 14px" onclick="wnOpen('${esc(de)}')">تمام</button></div></div>`;
}
function wnBtn(de){
  return `<button class="star ${wnGet(de)?'on':''}" title="ملاحظة" onclick="wnOpen('${esc(de)}')">${ic('pen',15)}</button>`;
}

/* ---------- v7.1: خطتي النهارده (بند ٥٨) ---------- */
function myMisInLevel(lv){
  const ids=byLevel(lv).map(function(x){return x.id});
  return misArr().filter(function(m){
    const w=String(m.w||'');
    if(w.indexOf('اختبار درس')!==0)return false;
    return ids.some(function(id){return w.indexOf(id)>-1});
  }).length;
}
function myWeakLevel(){
  let best=null;
  LIDS.forEach(function(lv){
    const ls=byLevel(lv);
    const doneN=ls.filter(function(x){return S.done[x.id]}).length;
    const qa=quizAvg(lv);
    if(!doneN||!qa)return;
    const acc=Math.round(qa.avg*100/5);
    const miss=myMisInLevel(lv);
    const score=acc-miss*3;
    if(!best||score<best.score)best={lv:lv,acc:acc,n:qa.n,miss:miss,score:score};
  });
  return best;
}
function myPlanSteps(){
  const due=dueCount(), hard=hardList().length, mis=misArr().length, nl=nextLesson();
  const allDone=totalDone()===LESSONS.length;
  const lessonToday=allDone||!!(S.doneAt&&S.doneAt[nl.id]===today());
  const stp=(S.step&&S.step[nl.id])||0;
  return [
    {ic:'refresh',t:savedCount()?('راجع '+due+' كلمة مستحقة'):'احفظ أول كلمة ليك',
     s:savedCount()?(due?'من قاموسك — المراجعة المتباعدة بتثبّت اللي حفظته':'مفيش كلمات مستحقة النهارده'):'دوس ★ على أي كلمة في أي درس',
     done:savedCount()>0&&due===0,act:savedCount()?"go('review')":"go('dict')"},
    {ic:'zap',t:hard?('درّب '+hard+' كلمة صعبة'):'مفيش كلمات صعبة عليك',
     s:hard?'الكلمات اللي غلطت فيها أكتر من مرة':'كل كلماتك ماشية تمام',
     done:hard===0,act:hard?'startReviewHard()':''},
    {ic:'book',t:'الدرس الجاي: '+nl.de,
     s:lessonToday?'خلّصت درس النهارده ✓':('واقف عند خطوة '+(stp+1)+' من ٦'),
     done:lessonToday,act:"go('lesson','"+nl.id+"')"},
    {ic:'target',t:mis?('راجع '+mis+' غلطة مسجّلة'):'مفيش أخطاء مسجّلة',
     s:'كل سؤال غلطت فيه بيتسجل هنا لوحده',done:mis===0,act:mis?"go('mis')":''},
    {ic:'sun',t:'تحدي اليوم',s:dcDoneToday()?'خلصت تحدي النهارده ✓':'٨ أسئلة كل يوم وسلسلة أيام',
     done:dcDoneToday(),act:dcDoneToday()?'':"go('daily')"}
  ];
}
function myPlanDone(){return myPlanSteps().filter(function(x){return x.done}).length}
function viewMyPlan(){
  const steps=myPlanSteps(), dn=myPlanDone(), p=pct(dn,steps.length);
  const weak=myWeakLevel(), g=goal();
  const weakLesson=weak?(byLevel(weak.lv).find(function(x){return !S.done[x.id]})||null):null;
  const left=Math.ceil((g.min*60-g.sec)/60);
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">خطتي النهارده</h2>
    <p class="lsub">خطوات محسوبة من تقدّمك الحقيقي</p></div></div>
  <div class="card" style="margin-top:12px">
    <div style="display:flex;align-items:center;justify-content:space-between">
      <b style="font-size:14px">${dn} من ${steps.length} خطوات</b><span class="pill gold">${p}%</span></div>
    <div class="bar" style="margin-top:10px"><i style="width:${p}%"></i></div>
    <p class="small" style="margin-top:10px">${dn===steps.length?'خلصت كل خطوات النهارده — تحب تراجع كمان شوية؟':'ابدأ من أول خطوة لسه مفتوحة، والباقي بيتحدّث لوحده.'}</p>
  </div>
  <div style="margin-top:12px">
    ${steps.map(function(s,i){return `<div class="tstep ${s.done?'done':''}"${s.act?' onclick="'+s.act+'"':''}>
      <div class="tn">${s.done?ic('check',16):(i+1)}</div>
      <div class="tt"><b>${esc(s.t)}</b><span>${esc(s.s)}</span></div>
      <div class="pgo" style="color:var(--muted)">${s.act?'›':'✓'}</div></div>`}).join('')}
  </div>
  ${weak?`<div class="sectitle"><h2>أضعف مستوى عندك</h2><span class="pill">${weak.lv}</span></div>
  <div class="card tight">
    <div class="rowline"><b>دقة اختبارات ${weak.lv}</b><span>${weak.acc}%</span></div>
    <div class="rowline"><b>اختبارات محسوبة</b><span>${weak.n}</span></div>
    <div class="rowline"><b>أخطاء مسجّلة في المستوى</b><span>${weak.miss}</span></div>
    ${weakLesson?`<button class="btn" style="margin-top:10px" onclick="go('lesson','${weakLesson.id}')">${ic('book',16)} قوّي ${weak.lv} من هنا</button>`:`<p class="small" style="margin-top:10px">خلصت دروس المستوى ده — راجع امتحاناته.</p>`}
  </div>`:`<div class="flash" style="margin-top:14px">اعمل اختبار درس أو امتحان، وبعدها أقدر أقولك أضعف مستوى عندك.</div>`}
  <div class="sectitle"><h2>هدف اليوم</h2><span class="pill">${goalMins()} من ${g.min} دقيقة</span></div>
  <div class="card tight"><div class="bar"><i style="width:${goalPct()}%"></i></div>
    <p class="small" style="margin-top:8px">${goalPct()>=100?'هدف النهارده خلص ✓':('فاضل '+(left>0?left:0)+' دقيقة على هدفك')}</p></div>
  <div class="rowline" style="margin-top:14px"><a onclick="go('plan')">خطة الـ٣٠ يوم ›</a><a onclick="go('progress')">تقدّمي لكل مستوى ›</a></div>
  </div>`;
}

/* ---------- v7.1: بحث في أخطائي (بند ٥٩) ---------- */
let MISQ='',MISF='all';
function misKind(w){
  w=String(w||'');
  if(w.indexOf('امتحان جوته')===0)return 'exam';
  if(w.indexOf('اختبار درس')===0)return 'lesson';
  return 'other';
}
function misMatch(m){
  if(MISF!=='all'&&misKind(m.w)!==MISF)return false;
  const q=MISQ.trim();
  if(!q)return true;
  const nq=norm(q);
  return norm(m.q).includes(nq)||norm(m.c).includes(nq)||norm(m.ch).includes(nq)||norm(m.w).includes(nq)||
    String(m.q).includes(q)||String(m.c).includes(q);
}
function misFiltered(){return misArr().filter(misMatch)}
function misSetQ(v){MISQ=v;const el=document.getElementById('mislist');if(el)el.innerHTML=misRows()}
function misSetF(f){MISF=f;window.scrollTo(0,0);render()}
function misRows(){
  const list=misFiltered();
  if(!list.length)return `<div class="empty">مفيش غلطة بالبحث ده${MISQ?' — جرّب كلمة تانية':''}.</div>`;
  return `<div class="small" style="margin:8px 0">${list.length} غلطة</div>`+list.slice(0,60).map(function(m){
    return `<div class="card" style="margin-top:10px">
    ${m.w?`<span class="pill">${esc(m.w)}</span>`:''}
    <p style="font-size:15px;margin:8px 0 6px">${esc(m.q)}</p>
    <div class="rowline"><b>الصح</b><span style="color:var(--ok)">${esc(m.c)}</span></div>
    ${m.ch?`<div class="rowline"><b>اللي اخترته</b><span style="color:var(--bad)">${esc(m.ch)}</span></div>`:''}
  </div>`}).join('')+(list.length>60?`<p class="small center" style="margin-top:10px">بتشوف أحدث ٦٠ غلطة من ${list.length}</p>`:'');
}

function dictRows(){'''
rep('function dictRows(){', BLOCK)

# ------------------------------------------------------- 2. dict filter + rows
rep("  if(dl==='saved')list=list.filter(w=>S.saved[w.de]);",
    "  if(dl==='saved')list=list.filter(w=>S.saved[w.de]);\n  else if(dl==='wnotes')list=list.filter(w=>!!wnGet(w.de));")
rep("  if(q)list=list.filter(w=>norm(w.de).includes(nq)||w.ar.includes(q)||norm(w.note||'').includes(nq));",
    "  if(q)list=list.filter(w=>norm(w.de).includes(nq)||w.ar.includes(q)||norm(w.note||'').includes(nq)||norm(wnGet(w.de)).includes(nq));")
rep("""    <div class="w"><b>${esc(w.de)}</b><span>${esc(w.ar)}</span>${w.note?`<em>${esc(w.note)}</em>`:''}</div>
    <span class="pill" style="margin-inline-end:6px">${w.level}</span>
    <button class="star ${S.saved[w.de]?'on':''}" onclick="toggleSave('${esc(w.de)}','${esc(w.ar)}','${esc(w.note||'')}')">★</button>
  </div>`).join('')""",
    """    <div class="w"><b>${esc(w.de)}</b><span>${esc(w.ar)}</span>${w.note?`<em>${esc(w.note)}</em>`:''}${wnGet(w.de)?`<em class="wnline">✎ ${esc(wnGet(w.de))}</em>`:''}</div>
    <span class="pill" style="margin-inline-end:6px">${w.level}</span>
    ${wnBtn(w.de)}
    <button class="star ${S.saved[w.de]?'on':''}" onclick="toggleSave('${esc(w.de)}','${esc(w.ar)}','${esc(w.note||'')}')">★</button>
  </div>${wnEditor(w.de)}`).join('')""")

# dict chips + subtitle
rep("  const levels=['all','saved',...LIDS];", "  const levels=['all','saved','wnotes',...LIDS];")
rep("""<p class="small">${allVocab().length} كلمة من كل الدروس — ابحث بالعربي أو الألماني، اسمع النطق، واحفظ اللي تحبه.</p>""",
    """<p class="small">${allVocab().length} كلمة من كل الدروس — ابحث بالعربي أو الألماني، اسمع النطق، واحفظ اللي تحبه${wnCount()?' · '+wnCount()+' كلمة عليها ملاحظتك':''}.</p>""")
rep("""<button class="chip ${dl===l?'sel':''}" onclick="dl='${l}';dLimit=80;renderDictList();$$('.chips .chip').forEach(b=>b.classList.remove('sel'));this.classList.add('sel')">${l==='all'?'الكل':l==='saved'?'المحفوظة':l}</button>""",
    """<button class="chip ${dl===l?'sel':''}" onclick="dl='${l}';dLimit=80;renderDictList();$$('.chips .chip').forEach(b=>b.classList.remove('sel'));this.classList.add('sel')">${l==='all'?'الكل':l==='saved'?'المحفوظة':l==='wnotes'?'ملاحظاتي':l}</button>""")

# ------------------------------------------------------- 3. review dictionary rows
rep("""    ${keys.map((k,i)=>{const w=normW(S.saved[k]);return `<div class="vocab">
      <button class="speak" onclick="speak('${esc(k)}')">${ic('speaker',16)}</button>
      <div class="w"><b>${esc(k)}</b><span>${esc(w.ar)}</span><em>${boxDots(w)} ${w.m?'متقنة':dueText(w)} · صح ${w.ok}/${w.seen}</em></div>
      <button class="star on" onclick="rvDel(${i})">★</button></div>`}).join('')}`:''}""",
    """    ${keys.map((k,i)=>{const w=normW(S.saved[k]);return `<div class="vocab">
      <button class="speak" onclick="speak('${esc(k)}')">${ic('speaker',16)}</button>
      <div class="w"><b>${esc(k)}</b><span>${esc(w.ar)}</span><em>${boxDots(w)} ${w.m?'متقنة':dueText(w)} · صح ${w.ok}/${w.seen}</em>${wnGet(k)?`<em class="wnline">✎ ${esc(wnGet(k))}</em>`:''}</div>
      ${wnBtn(k)}
      <button class="star on" onclick="rvDel(${i})">★</button></div>${wnEditor(k)}`}).join('')}`:''}""")

# ------------------------------------------------------- 4. viewMis replacement
start = js.index('function viewMis(){')
end = js.index('/* كلماتي: اختبار من الكلمات المحفوظة */')
NEWMIS = r'''function viewMis(){
  const list=misArr();
  const fl=[['all','الكل'],['lesson','اختبارات الدروس'],['exam','امتحانات جوته'],['other','اختبار كلماتي']];
  if(!list.length)return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">أخطائي</h2><p class="lsub">كل سؤال غلطت فيه بيتسجل هنا لوحده</p></div></div>
    <div class="card tight" style="margin-top:12px"><p class="small">مفيش أخطاء لحد دلوقتي. اعمل اختبار درس أو امتحان جوته، وأي غلطة هتظهر هنا عشان تراجعها.</p></div>
    <button class="btn" style="margin-top:12px" onclick="go('wordsquiz')">اختبار كلماتي · ١٠ أسئلة</button></div>`;
  const shown=misFiltered().length;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">أخطائي</h2><p class="lsub">راجع الغلطات قبل ما تنساها</p></div></div>
  <div class="card" style="margin-top:12px">
    <div class="rowline"><b>إجمالي الأخطاء المسجّلة</b><span>${list.length}</span></div>
    ${MISQ||MISF!=='all'?`<div class="rowline"><b>النتيجة الحالية</b><span>${shown} غلطة</span></div>`:''}
  </div>
  <input class="inp" id="misq" style="direction:rtl;text-align:start;margin-top:10px" placeholder="ابحث في غلطاتك… (كلمة، إجابة، اسم اختبار)" value="${esc(MISQ)}" oninput="misSetQ(this.value)">
  <div class="chips" style="margin-top:10px">${fl.map(function(f){
    return `<button class="chip ${MISF===f[0]?'sel':''}" onclick="misSetF('${f[0]}')">${f[1]}</button>`}).join('')}</div>
  <div id="mislist">${misRows()}</div>
  <button class="btn ghost" style="margin-top:14px" onclick="if(confirm('تمسح كل الأخطاء المسجّلة؟')){MISQ='';MISF='all';clearMis()}">امسح السجل</button>
  </div>`;
}

'''
js = js[:start] + NEWMIS + js[end:]

# ------------------------------------------------------- 5. route
rep("  else if(v==='plan')html=viewPlan();",
    "  else if(v==='plan')html=viewPlan();\n  else if(v==='myplan')html=viewMyPlan();")

# ------------------------------------------------------- 6. more menu
rep("""  const rows=[[ic('chart',20),'تقدّمي لكل مستوى','شريط تقدم كل مستوى + الشهادات','progress'],""",
    """  const rows=[[ic('map',20),'خطتي النهارده','خطوات اليوم على مقاس تقدّمك','myplan'],
    [ic('chart',20),'تقدّمي لكل مستوى','شريط تقدم كل مستوى + الشهادات','progress'],""")
rep("""[ic('map',20),'خريطة التحديثات','50 نسخة على 50 أسبوع','roadmap'],""",
    """[ic('map',20),'خريطة التحديثات',DATA.roadmap.length+' نسخة — كل واحدة بميزة حقيقية','roadmap'],""")

# ------------------------------------------------------- 7. home card
rep("""  <div class="card tight" onclick="go('review')" style="display:flex;align-items:center;gap:12px">
    <div style="color:var(--gold)">${ic('refresh',22)}</div>""",
    """  <div class="card tight" onclick="go('myplan')" style="display:flex;align-items:center;gap:12px">
    <div style="color:var(--gold)">${ic('map',22)}</div>
    <div style="flex:1">
      <b style="font-size:14px">خطتي النهارده</b>
      <p>${myPlanDone()} من ${myPlanSteps().length} خطوات خلصتها</p>
    </div>
    <div style="color:var(--muted)">›</div>
  </div>

  <div class="card tight" onclick="go('review')" style="display:flex;align-items:center;gap:12px">
    <div style="color:var(--gold)">${ic('refresh',22)}</div>""")

write(JS, js)
print('app.js', orig_len, '->', len(js))

# ---------------------------------------------------------------- css
css = read(CSS)
assert 'v7.1' not in css
css += '''
/* ---------- v7.1 ---------- */
.wnbox{margin:-2px 0 10px;padding:0 2px}
textarea.wnote{min-height:64px;resize:vertical;line-height:1.75;font-family:inherit;font-size:14px;direction:rtl}
.vocab .w em.wnline{color:var(--gold);opacity:.92;margin-top:3px;white-space:pre-wrap;word-break:break-word}
.tstep{display:flex;align-items:center;gap:12px;background:var(--card);border:1px solid var(--line);
  border-radius:14px;padding:11px 12px;margin:8px 0}
.tstep.done{opacity:.6}
.tstep .tn{width:34px;height:34px;border-radius:11px;background:var(--card2);color:var(--muted);
  display:grid;place-items:center;flex:none;font-size:13px;font-weight:700}
.tstep.done .tn{background:rgba(44,122,75,.22);color:var(--ok)}
.tstep .tt{flex:1;min-width:0}
.tstep .tt b{display:block;font-size:14px;line-height:1.55;word-break:break-word}
.tstep .tt span{display:block;font-size:11.5px;color:#9aa0ab;margin-top:3px;line-height:1.55}
'''
write(CSS, css)
print('app.css ->', len(css))

# ---------------------------------------------------------------- build.py
b = read(BUILD)
rep_b = lambda o, n: None
assert b.count(' ["50","النسخة الكاملة"') == 1
i = b.index(' ["50","النسخة الكاملة"')
j = b.index('\n', i)
add = '''
 ["51","خطوة اختبار جوه الدرس","ست خطوات لكل درس وآخرها اختبار ٥ أسئلة"],
 ["52","مراجعة أذكى وجدول ٧ أيام","صناديق أوضح وكلمات صعبة وجدول أسبوعي"],
 ["53","بحث سريع في كل حاجة","شاشة بحث واحدة للدروس والكلمات والشاشات + ملف أخف"],
 ["54","بنك الأخطاء واختبار كلماتي","كل غلطة بتتسجل لوحدها واختبار من كلماتك المحفوظة"],
 ["55","المراجعة النهائية وسجل الامتحانات","اختبار ٢٠ سؤال + كل محاولة بتاريخها ودرجتها"],
 ["56","مراجعة ٦٠ ثانية وملاحظات الدروس","دقيقة مراجعة سريعة وملاحظة لكل درس"],
 ["57","ملاحظة لكل كلمة","تكتب ملاحظتك على أي كلمة وتظهر معاها في القاموس"],
 ["58","خطتي النهارده","خطوات اليوم محسوبة من تقدّمك وأضعف مستوى عندك"],
 ["59","بحث في أخطائي","تدور في غلطاتك وتفلترها بالدروس والامتحانات"]'''
b = b[:j] + add + b[j:]
b = b.replace('ROADMAP_DONE = {28,49,50,51,52,53,54,55,56,', 'ROADMAP_DONE = {28,49,50,51,52,53,54,55,56,57,58,59,')
b = b.replace('"version": "7.0"', '"version": "7.1"')
assert '"version": "7.1"' in b and '57,58,59' in b
write(BUILD, b)
print('build.py ok')

# ---------------------------------------------------------------- sw.js
s = read(SW)
s = s.replace('v7.0', 'v7.1').replace("'weg-v7.0'", "'weg-v7.1'")
s = s.replace('weg-v7.0', 'weg-v7.1')
assert 'v7.1' in s and 'v7.0' not in s
write(SW, s)
print('sw.js ok:', [l for l in s.split('\n')[:3]])
