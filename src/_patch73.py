# -*- coding: utf-8 -*-
"""Weg 7.3 patch: 30-day consistency calendar (63), mistake flashcards (64), progress text export (65)."""
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))
JS = os.path.join(HERE, 'app.js')
BUILD = os.path.join(HERE, 'build.py')
SW = os.path.join(HERE, 'sw.js')

def read(p): return io.open(p, encoding='utf-8').read()
def write(p, s): io.open(p, 'w', encoding='utf-8').write(s)

js = read(JS)
n0 = len(js)

def rep(old, new, cnt=1):
    global js
    assert js.count(old) == cnt, (js.count(old), old[:100])
    js = js.replace(old, new, cnt)

BLOCK = r'''/* ---------- v7.3: تقويم الالتزام ٣٠ يوم (بند ٦٣) ---------- */
function calDays(n){
  const out=[];
  for(let i=n-1;i>=0;i--){
    const dt=new Date();dt.setHours(12,0,0,0);dt.setDate(dt.getDate()-i);
    const key=dt.toISOString().slice(0,10);
    const rec=(S.log||{})[key]||{};
    out.push({key:key,v:dayTotal(rec),dow:dt.getDay(),isToday:i===0});
  }
  return out;
}
function calStreakNow(){
  const d=calDays(400);
  let i=d.length-1;
  if(d[i].v===0)i--;               /* النهارده لسه فاضي — السلسلة بتتحسب من امبارح */
  let n=0;
  for(;i>=0;i--){if(d[i].v>0)n++;else break}
  return n;
}
function calLongest(n){
  const d=calDays(n||30);
  let best=0,cur=0;
  d.forEach(function(x){if(x.v>0){cur++;if(cur>best)best=cur}else cur=0});
  return best;
}
function calActive(n){
  return calDays(n||30).filter(function(x){return x.v>0}).length;
}
function calHeat(v,max){
  if(!v)return 'var(--card2)';
  const k=Math.min(4,Math.max(0,Math.ceil(v/Math.max(1,max)*4)-1));
  return ['rgba(242,183,5,.22)','rgba(242,183,5,.42)','rgba(242,183,5,.66)','rgba(224,62,62,.78)','var(--red)'][k];
}
function viewCalendar(){
  const d=calDays(30), maxv=Math.max(1,...d.map(function(x){return x.v}));
  const act=calActive(30), longest=calLongest(30), now=calStreakNow();
  const total=d.reduce(function(a,x){return a+x.v},0);
  const best=d.slice().sort(function(a,b){return b.v-a.v})[0];
  const pad=d[0].dow;
  const cells=new Array(pad).fill('<div></div>').concat(d.map(function(x){
    return `<div title="${x.key}" style="aspect-ratio:1;border-radius:7px;background:${calHeat(x.v,maxv)};border:1px solid ${x.isToday?'var(--gold)':'var(--line)'}"></div>`;
  }));
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">تقويم الالتزام</h2><p class="lsub">٣٠ يوم — كل مربع يوم من نشاطك</p></div></div>
  <div class="stats" style="margin-top:12px">
    <div class="statbox"><b>${act}</b><span>يوم فيه نشاط</span></div>
    <div class="statbox"><b>${now}</b><span>سلسلة دلوقتي</span></div>
    <div class="statbox"><b>${longest}</b><span>أطول سلسلة</span></div>
  </div>
  <div class="card" style="margin-top:12px">
    <div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:14px">آخر ٣٠ يوم</b><span class="pill">${total} نشاط</span></div>
    <div style="display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin-top:12px">
      ${WDAYS.map(function(w){return `<div class="small center" style="font-size:9.5px">${w}</div>`}).join('')}
      ${cells.join('')}
    </div>
    <p class="small" style="margin-top:12px">المربع الغامق يعني يوم فيه نشاط أكتر. الإطار الذهبي على النهارده.</p>
  </div>
  <div class="card tight" style="margin-top:12px">
    <div class="rowline"><b>إجمالي النشاط في ٣٠ يوم</b><span>${total}</span></div>
    <div class="rowline"><b>أفضل يوم</b><span>${best.v?esc(best.key)+' · '+best.v:'—'}</span></div>
    <div class="rowline"><b>أيام من غير نشاط</b><span>${30-act}</span></div>
  </div>
  ${act?`<div class="flash" style="margin-top:12px">${now>=3?'سلسلة '+now+' يوم — كمّلها النهارده عشان ماتكسرش.':'أي نشاط صغير بيسجل — درس، كلمة، أو مراجعة.'}</div>`
       :`<div class="flash" style="margin-top:12px">التقويم فاضي لسه. ابدأ درس واحد النهارده وهتلاقي أول مربع اتلوّن.</div>
         <button class="btn" style="margin-top:10px" onclick="go('levels')">ابدأ من المستويات</button>`}
  </div>`;
}

/* ---------- v7.3: مراجعة الأخطاء كبطاقات (بند ٦٤) ---------- */
let MC={i:0,flip:false,end:false};
function misKeyed(){
  const m=S.mis||{};
  return Object.keys(m).map(function(k){const x=m[k]||{};return {k:k,q:x.q||'',c:x.c||'',ch:x.ch||'',w:x.w||'',d:x.d||''}})
    .sort(function(a,b){return a.d<b.d?1:-1});
}
function mcStart(){MC={i:0,flip:false,end:false};window.scrollTo(0,0);go('miscards')}
function mcFlip(){MC.flip=true;render()}
function mcNext(){MC.i++;MC.flip=false;window.scrollTo(0,0);render()}
function mcDrop(){
  const list=misKeyed();
  const it=list[MC.i];
  if(it&&S.mis&&S.mis[it.k]){delete S.mis[it.k];save();toast('اتشالت من الأخطاء')}
  mcNext();
}
function viewMisCards(){
  const list=misKeyed();
  if(!list.length)return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('mis')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">راجع أخطاءك</h2><p class="lsub">بطاقة ورا بطاقة</p></div></div>
    <div class="card tight" style="margin-top:12px"><p class="small">مفيش أخطاء مسجّلة. اعمل اختبار درس أو امتحان، وأي غلطة هتظهر هنا كبطاقة.</p></div>
    <button class="btn" style="margin-top:12px" onclick="go('wordsquiz')">اختبار كلماتي</button></div>`;
  if(MC.i>=list.length)MC.i=list.length-1;
  const it=list[MC.i];
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('mis')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">راجع أخطاءك</h2><p class="lsub">اقرا السؤال، فكر، وبعدين شوف الإجابة</p></div></div>
  <div style="display:flex;align-items:center;justify-content:space-between;margin:14px 0 8px;gap:8px">
    <b style="font-size:15px">بطاقة ${MC.i+1} من ${list.length}</b>
    ${it.w?`<span class="pill">${esc(it.w)}</span>`:''}
  </div>
  <div class="bar"><i style="width:${pct(MC.i+1,list.length)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <p style="font-size:16px;line-height:1.8">${esc(it.q)}</p>
    ${MC.flip
      ?`<div class="rowline" style="margin-top:10px"><b>الصح</b><span style="color:var(--ok)">${esc(it.c)}</span></div>
        ${it.ch?`<div class="rowline"><b>اللي اخترته</b><span style="color:var(--bad)">${esc(it.ch)}</span></div>`:''}`
      :`<p class="small" style="margin-top:10px">الإجابة مخبية — جرّب تجاوب في دماغك الأول.</p>`}
    <div class="actions" style="margin-top:12px">
      ${MC.flip
        ?`<button class="btn ghost" onclick="mcNext()">لسه محتاجها</button>
          <button class="btn" onclick="mcDrop()">${ic('check',16)} فهمتها — شيلها</button>`
        :`<button class="btn gold" onclick="mcFlip()">${ic('eye',16)} اعرض الإجابة</button>`}
    </div>
  </div>
  <p class="small center" style="margin-top:10px">«فهمتها — شيلها» بتمسح الغلطة من سجلك، لأنها بقت مفهومة.</p>
  </div>`;
}

/* ---------- v7.3: ملخص تقدّمي في ملف (بند ٦٥) ---------- */
function progressTxt(){
  const out=[], done=totalDone(), all=LESSONS.length;
  const saved=Object.keys(S.saved||{}), due=dueCount(), mast=masteredCount();
  const wl=notesWordList(), ll=notesLessonList();
  const gx=(S.gex||{});
  const hardest=Object.keys(S.saved||{}).map(function(k){return {de:k,l:normW(S.saved[k]).lapses||0}})
    .filter(function(x){return x.l>0}).sort(function(a,b){return b.l-a.l}).slice(0,5);
  out.push('Weg — ملخص تقدّمي');
  out.push('التاريخ: '+today());
  out.push('الإصدار: '+DATA.version);
  out.push('');
  out.push('الكورس');
  out.push('------------------------------');
  out.push('دروس مكتملة: '+done+' من '+all+' ('+pct(done,all)+'%)');
  DATA.levels.forEach(function(l){
    const ls=byLevel(l.id),d=levelDone(l.id);
    out.push('  '+l.n+': '+d+' من '+ls.length+' درس');
  });
  out.push('');
  out.push('الكلمات');
  out.push('------------------------------');
  out.push('محفوظة: '+saved.length+' · متقنة: '+mast+' · مستحقة النهارده: '+due);
  out.push('دقة المراجعة: '+reviewAcc()+'%');
  if(hardest.length){
    out.push('أصعب الكلمات:');
    hardest.forEach(function(x){out.push('  '+x.de+' — غلط '+x.l+' مرة')});
  }
  out.push('');
  out.push('الامتحانات');
  out.push('------------------------------');
  ['A1','A2','B1'].forEach(function(id){
    const b=gx[id];
    out.push('  '+id+': '+(b?(b.label||(b.total+' من 100'))+' — '+(b.pass?'ناجح':'مش ناجح'):'لسه'));
  });
  out.push('');
  out.push('الالتزام');
  out.push('------------------------------');
  out.push('أيام نشاط في آخر ٣٠ يوم: '+calActive(30));
  out.push('سلسلة دلوقتي: '+calStreakNow()+' يوم · أطول سلسلة في ٣٠ يوم: '+calLongest(30));
  out.push('أخطاء مسجّلة: '+misArr().length);
  out.push('ملاحظات: '+wl.length+' على كلمات · '+ll.length+' على دروس');
  out.push('');
  out.push('محمد ماجد — Weg');
  return out.join('\n');
}
function exportProgress(){
  saveBlob(new Blob(['\ufeff'+progressTxt()],{type:'text/plain;charset=utf-8'}),'weg-progress.txt');
  toast('اتصدّر ملخص تقدّمك');
}

function dictRows(){'''
rep('function dictRows(){', BLOCK)

# routes
rep("  else if(v==='notes')html=viewNotes();",
    "  else if(v==='notes')html=viewNotes();\n  else if(v==='calendar')html=viewCalendar();\n  else if(v==='miscards')html=viewMisCards();")

# more menu rows
rep("""    [ic('pen',20),'ملاحظاتي','كل ملاحظاتك في شاشة واحدة وملف واحد','notes'],""",
    """    [ic('pen',20),'ملاحظاتي','كل ملاحظاتك في شاشة واحدة وملف واحد','notes'],
    [ic('chart',20),'تقويم الالتزام','٣٠ يوم من نشاطك في مربعات','calendar'],
    [ic('refresh',20),'راجع أخطاءك','بطاقة لكل غلطة — والإجابة مخبية','miscards'],""")

# mistake screen: entry button for flashcards
rep("""  <div id="mislist">${misRows()}</div>""",
    """  <button class="btn gold" style="margin-top:10px" onclick="mcStart()">${ic('refresh',16)} راجعها كبطاقات · ${list.length}</button>
  <div id="mislist">${misRows()}</div>""")

# progress screen: export summary button
rep("""  '<div class="sectitle"><h2>مستوى بمستوى</h2></div>'+rows+""",
    """  '<button class="btn ghost" style="margin:0 0 10px" onclick="exportProgress()">'+ic('download',16)+' نزّل ملخص تقدّمي في ملف</button>'+
  '<div class="sectitle"><h2>مستوى بمستوى</h2></div>'+rows+""")

write(JS, js)
print('app.js', n0, '->', len(js))

# build.py
b = read(BUILD)
i = b.index(' ["62","تصدير سجل الامتحانات"')
j = b.index('\n', i)
add = '''
 ["63","تقويم الالتزام","٣٠ يوم في مربعات — تعرف التزمت إمتى وقطعت إمتى"],
 ["64","راجع أخطاءك كبطاقات","بطاقة لكل غلطة، والإجابة مخبية لحد ما تفكر"],
 ["65","ملخص تقدّمي في ملف","تصدير ملخص كامل لتقدّمك في ملف نص مقروء"]'''
b = b[:j] + add + b[j:]
b = b.replace('ROADMAP_DONE = {28,49,50,51,52,53,54,55,56,57,58,59,60,61,62,',
              'ROADMAP_DONE = {28,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,')
b = b.replace('"version": "7.2"', '"version": "7.3"')
assert '"version": "7.3"' in b and '63,64,65' in b
write(BUILD, b)
print('build.py ok')

s = read(SW).replace('v7.2', 'v7.3')
assert 'weg-v7.3' in s and 'v7.2' not in s
write(SW, s)
print('sw.js ok')
