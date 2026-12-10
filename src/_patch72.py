# -*- coding: utf-8 -*-
"""Weg 7.2 patch: notes export (60), hardest-first dictionary (61), exam CSV (62)."""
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

BLOCK = r'''/* ---------- v7.2: ملاحظاتي في ملف (بند ٦٠) ---------- */
function notesWordList(){
  const m=S.wn||{};
  return Object.keys(m).filter(function(k){return !!m[k]}).sort(function(a,b){return a.localeCompare(b)}).map(function(k){
    const w=S.saved[k]||{};
    return {de:k,ar:w.ar||'',note:m[k],lesson:w.lesson||''};
  });
}
function notesLessonList(){
  const m=S.notes||{};
  return Object.keys(m).filter(function(k){return !!String(m[k]||'').trim()}).map(function(k){
    const l=lesson(k);
    return {id:k,title:l?l.de:k,level:l?l.level:'',note:String(m[k]).trim()};
  });
}
function notesTxt(){
  const wl=notesWordList(), ll=notesLessonList(), out=[];
  out.push('Weg — ملاحظاتي');
  out.push('التاريخ: '+today());
  out.push('');
  out.push('كلمات عليها ملاحظة ('+wl.length+')');
  out.push('------------------------------');
  if(!wl.length)out.push('مفيش كلمات عليها ملاحظة.');
  wl.forEach(function(w,i){
    out.push((i+1)+'. '+w.de+(w.ar?' — '+w.ar:''));
    out.push('   ملاحظتي: '+w.note);
    if(w.lesson)out.push('   الدرس: '+w.lesson);
  });
  out.push('');
  out.push('ملاحظات الدروس ('+ll.length+')');
  out.push('------------------------------');
  if(!ll.length)out.push('مفيش ملاحظات على الدروس.');
  ll.forEach(function(l,i){
    out.push((i+1)+'. '+(l.level?l.level+' · ':'')+l.title);
    out.push('   '+l.note.replace(/\n/g,'\n   '));
  });
  out.push('');
  out.push('محمد ماجد — Weg');
  return out.join('\n');
}
function exportNotes(){
  const wl=notesWordList(), ll=notesLessonList();
  if(!wl.length&&!ll.length){toast('مفيش ملاحظات لسه');return}
  saveBlob(new Blob(['\ufeff'+notesTxt()],{type:'text/plain;charset=utf-8'}),'weg-notes.txt');
  toast('اتصدّرت '+(wl.length+ll.length)+' ملاحظة');
}
function viewNotes(){
  const wl=notesWordList(), ll=notesLessonList(), tot=wl.length+ll.length;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">ملاحظاتي</h2><p class="lsub">${tot} ملاحظة — كلمات ودروس</p></div></div>
  ${tot
    ?`<button class="btn gold" style="margin-top:12px" onclick="exportNotes()">${ic('download',16)} نزّل كل ملاحظاتي في ملف</button>`
    :`<div class="card tight" style="margin-top:12px"><p class="small">لسه مفيش ملاحظات. دوس ✎ جنب أي كلمة في القاموس، أو زرار القلم جوه أي درس.</p></div>
      <button class="btn" style="margin-top:12px" onclick="go('dict')">افتح القاموس</button>`}
  ${wl.length?`<div class="sectitle"><h2>كلمات (${wl.length})</h2><a onclick="go('dict')">القاموس ›</a></div>
    ${wl.map(function(w){return `<div class="card tight" style="margin-top:10px">
      <div style="display:flex;align-items:flex-start;gap:10px">
        <button class="iconbtn" onclick="speak('${esc(w.de)}')">${ic('speaker',16)}</button>
        <div style="flex:1;min-width:0">
          <p class="rmde">${esc(w.de)}</p>
          ${w.ar?`<p class="rmar">${esc(w.ar)}</p>`:''}
          <p style="margin-top:6px;color:var(--gold);font-size:13px;unicode-bidi:plaintext;text-align:right">✎ ${esc(w.note)}</p>
        </div>
      </div></div>`}).join('')}`:''}
  ${ll.length?`<div class="sectitle"><h2>دروس (${ll.length})</h2></div>
    ${ll.map(function(l){return `<div class="card tight" style="margin-top:10px">
      <div style="display:flex;align-items:center;gap:8px"><b style="font-size:14px">${esc(l.title)}</b>${l.level?`<span class="pill">${l.level}</span>`:''}</div>
      <p class="small" style="margin-top:6px;white-space:pre-wrap;unicode-bidi:plaintext;text-align:right">${esc(l.note)}</p>
      <button class="btn ghost" style="margin-top:8px" onclick="go('lesson','${l.id}')">افتح الدرس</button>
    </div>`}).join('')}`:''}
  </div>`;
}

/* ---------- v7.2: ترتيب قاموسي بالأصعب (بند ٦١) ---------- */
let RV_SORT='recent';
function rvSort(m){RV_SORT=(m==='hard'?'hard':'recent');window.scrollTo(0,0);render()}
function rvDictKeys(){
  const keys=Object.keys(S.saved||{});
  if(RV_SORT!=='hard')return keys;
  return keys.slice().sort(function(a,b){
    const A=normW(S.saved[a]),B=normW(S.saved[b]);
    if(B.lapses!==A.lapses)return B.lapses-A.lapses;
    if(A.box!==B.box)return A.box-B.box;
    const ra=A.seen?A.ok/A.seen:0, rb=B.seen?B.ok/B.seen:0;
    if(ra!==rb)return ra-rb;
    return B.seen-A.seen;
  });
}

/* ---------- v7.2: تصدير سجل الامتحانات (بند ٦٢) ---------- */
function exportExamsCsv(){
  const h=(S.gexH||[]);
  if(!h.length){toast('مفيش امتحانات في السجل لسه');return}
  const rows=[['التاريخ','المستوى','النتيجة','الحالة']];
  h.forEach(function(x){rows.push([x.date||'',x.id||'',x.label||'',x.pass?'ناجح':'مش ناجح'])});
  const csv='\ufeff'+rows.map(function(r){return r.map(function(c){return '"'+String(c).replace(/"/g,'""')+'"'}).join(',')}).join('\r\n');
  saveBlob(new Blob([csv],{type:'text/csv;charset=utf-8'}),'weg-exams.csv');
  toast('اتصدّر '+h.length+' محاولة كملف CSV');
}

function dictRows(){'''
rep('function dictRows(){', BLOCK)

# --- review dictionary: sort chips, key-based delete, lapses shown
rep("""  ${keys.length?`<div class="sectitle"><h2>قاموسي (${keys.length})</h2><a onclick="go('dict')">بحث ›</a></div>
    ${keys.map((k,i)=>{const w=normW(S.saved[k]);return `<div class="vocab">""",
    """  ${keys.length?`<div class="sectitle"><h2>قاموسي (${keys.length})</h2><a onclick="go('dict')">بحث ›</a></div>
    <div class="chips" style="margin-bottom:2px">
      <button class="chip ${RV_SORT==='recent'?'sel':''}" onclick="rvSort('recent')">ترتيب الإضافة</button>
      <button class="chip ${RV_SORT==='hard'?'sel':''}" onclick="rvSort('hard')">الأصعب الأول</button>
    </div>
    ${rvDictKeys().map(function(k){const w=normW(S.saved[k]);return `<div class="vocab">""")
rep("""      <div class="w"><b>${esc(k)}</b><span>${esc(w.ar)}</span><em>${boxDots(w)} ${w.m?'متقنة':dueText(w)} · صح ${w.ok}/${w.seen}</em>${wnGet(k)?`<em class="wnline">✎ ${esc(wnGet(k))}</em>`:''}</div>
      ${wnBtn(k)}
      <button class="star on" onclick="rvDel(${i})">★</button></div>${wnEditor(k)}`}).join('')}`:''}""",
    """      <div class="w"><b>${esc(k)}</b><span>${esc(w.ar)}</span><em>${boxDots(w)} ${w.m?'متقنة':dueText(w)} · صح ${w.ok}/${w.seen}${w.lapses?' · غلط '+w.lapses:''}</em>${wnGet(k)?`<em class="wnline">✎ ${esc(wnGet(k))}</em>`:''}</div>
      ${wnBtn(k)}
      <button class="star on" onclick="rvDel('${esc(k)}')">★</button></div>${wnEditor(k)}`}).join('')}`:''}""")

rep("""function rvDel(i){
  const k=Object.keys(S.saved)[i];
  if(k){delete S.saved[k];save();toast('اتشالت من المحفوظات');render()}
}""",
    """function rvDel(k){
  if(typeof k==='number')k=Object.keys(S.saved)[k];
  if(k&&S.saved[k]){delete S.saved[k];save();toast('اتشالت من المحفوظات');render()}
}""")

# --- review session card: personal note when revealed
rep("""        ?`<div style="font-size:19px;font-weight:700">${esc(w.ar)}</div>${w.note?`<div class="small" style="margin-top:4px">${fmt(w.note)}</div>`:''}`""",
    """        ?`<div style="font-size:19px;font-weight:700">${esc(w.ar)}</div>${w.note?`<div class="small" style="margin-top:4px">${fmt(w.note)}</div>`:''}${wnGet(k)?`<div style="margin-top:6px;color:var(--gold);font-size:13px;unicode-bidi:plaintext">✎ ${esc(wnGet(k))}</div>`:''}`""")

# --- exam history: CSV export button
rep("""  <button class="btn ghost" style="margin-top:14px" onclick="if(confirm('تمسح سجل الامتحانات؟')){S.gexH=[];save();render()}">امسح السجل</button>""",
    """  <button class="btn" style="margin-top:14px" onclick="exportExamsCsv()">${ic('download',16)} نزّل السجل كملف CSV</button>
  <button class="btn ghost" style="margin-top:10px" onclick="if(confirm('تمسح سجل الامتحانات؟')){S.gexH=[];save();render()}">امسح السجل</button>""")

# --- route + more menu
rep("  else if(v==='myplan')html=viewMyPlan();",
    "  else if(v==='myplan')html=viewMyPlan();\n  else if(v==='notes')html=viewNotes();")
rep("""  const rows=[[ic('map',20),'خطتي النهارده','خطوات اليوم على مقاس تقدّمك','myplan'],""",
    """  const rows=[[ic('map',20),'خطتي النهارده','خطوات اليوم على مقاس تقدّمك','myplan'],
    [ic('pen',20),'ملاحظاتي','كل ملاحظاتك في شاشة واحدة وملف واحد','notes'],""")

write(JS, js)
print('app.js', n0, '->', len(js))

# ---------------- build.py: roadmap 60-62 + version
b = read(BUILD)
i = b.index(' ["59","بحث في أخطائي"')
j = b.index('\n', i)
add = '''
 ["60","ملاحظاتي في ملف","تصدير ملاحظات الكلمات والدروس كلها في ملف واحد"],
 ["61","قاموسي بالأصعب الأول","ترتيب كلماتك باللي بتغلط فيه أكتر"],
 ["62","تصدير سجل الامتحانات","سجل امتحاناتك كملف CSV بتاريخه ودرجته"]'''
b = b[:j] + add + b[j:]
b = b.replace('ROADMAP_DONE = {28,49,50,51,52,53,54,55,56,57,58,59,',
              'ROADMAP_DONE = {28,49,50,51,52,53,54,55,56,57,58,59,60,61,62,')
b = b.replace('"version": "7.1"', '"version": "7.2"')
assert '"version": "7.2"' in b and '60,61,62' in b
write(BUILD, b)
print('build.py ok')

# ---------------- sw.js
s = read(SW).replace('v7.1', 'v7.2')
assert 'weg-v7.2' in s and 'v7.1' not in s
write(SW, s)
print('sw.js ok')
