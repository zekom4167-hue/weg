# -*- coding: utf-8 -*-
"""Weg 7.6 — وضع الاستماع · سجل جلسات المراجعة · تصدير كلماتي CSV"""
import io

P = '/downloads/weg/src/app.js'
s = io.open(P, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)


# ---------- 1) render(): إيقاف الاستماع عند الخروج + المسارين الجديدين ----------
rep("""  if(route.v!=='rt'&&RT.int){clearInterval(RT.int);RT.int=null;RT.on=false}""",
    """  if(route.v!=='rt'&&RT.int){clearInterval(RT.int);RT.int=null;RT.on=false}
  if(route.v!=='listen'&&LN.on){LN.on=false;clearTimeout(LN.t);LN.t=null}""")

rep("""  else if(v==='progress')html=viewProgress();""",
    """  else if(v==='progress')html=viewProgress();
  else if(v==='listen')html=viewListen();
  else if(v==='rvlog')html=viewRvLog();""")

# ---------- 2) شاشة «أكتر» + البحث السريع ----------
rep("""    [ic('zap',20),'مراجعة ٦٠ ثانية','دقيقة واحدة وكلماتك المستحقة','rt'],""",
    """    [ic('zap',20),'مراجعة ٦٠ ثانية','دقيقة واحدة وكلماتك المستحقة','rt'],
    [ic('speaker',20),'وضع الاستماع','اسمع كلماتك ورا بعض من غير شاشة','listen'],
    [ic('chart',20),'سجل جلسات المراجعة','كل جلسة بتاريخها ودقتها','rvlog'],""")

rep("""['أكتر','more','dots'],['كل الامتحانات','exams','cap'],['المواقف العملية','tracks','map']""",
    """['وضع الاستماع','listen','speaker'],['سجل المراجعة','rvlog','chart'],
 ['أكتر','more','dots'],['كل الامتحانات','exams','cap'],['المواقف العملية','tracks','map']""")

# ---------- 3) زر تصدير كلماتي CSV في شاشة التقدم ----------
rep("""  '<button class="btn ghost" style="margin:0 0 10px" onclick="exportProgress()">'+ic('download',16)+' نزّل ملخص تقدّمي في ملف</button>'+""",
    """  '<button class="btn ghost" style="margin:0 0 10px" onclick="exportProgress()">'+ic('download',16)+' نزّل ملخص تقدّمي في ملف</button>'+
  '<button class="btn ghost" style="margin:0 0 10px" onclick="exportWordsCsv()">'+ic('download',16)+' نزّل كلماتي ملف CSV</button>'+""")

# ---------- 4) تسجيل الجلسة في سجل المراجعة ----------
rep("""  RV.i++;RV.flip=false;
  save();
  if(RV.i>=RV.queue.length)RV.end=true;""",
    """  RV.i++;RV.flip=false;
  save();
  if(RV.i>=RV.queue.length){RV.end=true;rvLogPush()}""")

rep("""function endReview(){
  RV={mode:null,queue:[],i:0,ok:0,no:0,flip:false,end:false};""",
    """function endReview(){
  rvLogPush();
  RV={mode:null,queue:[],i:0,ok:0,no:0,flip:false,end:false};""")

# ---------- 5) الكود الجديد قبل render() ----------
NEW = r"""
/* ---------- v7.6: وضع الاستماع ---------- */
let LN={on:false,i:0,list:[],t:null};
function lnQueue(){
  const due=dueList();
  return (due.length?due:Object.keys(S.saved||{})).slice();
}
function lnStart(){
  LN.list=lnQueue();
  if(!LN.list.length){toast('احفظ كلمات الأول وبعدين اسمعها');return}
  LN.i=0;LN.on=true;render();lnPlay();
}
function lnPlay(){
  clearTimeout(LN.t);LN.t=null;
  if(!LN.on)return;
  if(LN.i>=LN.list.length){
    LN.on=false;LN.i=0;toast('خلصت الكلمات');render();return;
  }
  const k=LN.list[LN.i];
  if(k)speak(k);
  render();
  const wait=1500+String(k||'').length*110;
  LN.t=setTimeout(function(){LN.i++;lnPlay()},wait);
}
function lnStop(){LN.on=false;clearTimeout(LN.t);LN.t=null;window.scrollTo(0,0);render()}
function lnStep(d){
  const list=LN.list.length?LN.list:lnQueue();
  if(!list.length)return;
  LN.list=list;
  LN.i=Math.min(Math.max(LN.i+d,0),list.length-1);
  if(LN.on){lnPlay()}else{speak(list[LN.i]||'');render()}
}
function lnRepeat(){const k=LN.list[LN.i];if(k)speak(k)}
function viewListen(){
  const list=LN.list.length?LN.list:lnQueue();
  const k=list[LN.i];
  const w=k?normW(S.saved[k]||{}):null;
  const pctv=list.length?Math.round((LN.i+1)*100/list.length):0;
  const next=list.slice(LN.i+1,LN.i+4);
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('review')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">وضع الاستماع</h2>
    <p class="lsub">كلماتك بالصوت واحدة ورا التانية — من غير ما تلمس الشاشة</p></div></div>
  ${list.length?`
  <div class="card center" style="margin-top:12px">
    <div class="small">${LN.i+1} من ${list.length}${LN.on?' · شغّال':''}</div>
    <div class="bar" style="margin-top:8px"><i style="width:${pctv}%"></i></div>
    <div class="big center" style="margin:18px 0 6px;direction:ltr">${esc(k||'')}</div>
    <div class="center" style="min-height:30px"><div style="font-size:19px;font-weight:700">${esc(w?w.ar:'')}</div></div>
    ${(S.wn&&S.wn[k])?`<div class="small" style="margin-top:6px;color:var(--gold);unicode-bidi:plaintext">✎ ${esc(S.wn[k])}</div>`:''}
  </div>
  <div class="actions" style="margin-top:10px">
    <button class="btn ghost" onclick="lnStep(-1)">السابق</button>
    <button class="btn ${LN.on?'':'gold'}" onclick="${LN.on?'lnStop()':'lnStart()'}">${ic('speaker',16)} ${LN.on?'وقّف':'شغّل الكل'}</button>
    <button class="btn ghost" onclick="lnStep(1)">التالي</button>
  </div>
  <div class="actions" style="margin-top:8px">
    <button class="btn ghost" onclick="lnRepeat()">${ic('speaker',16)} اسمعها تاني</button>
  </div>
  ${next.length?`<div class="card tight" style="margin-top:12px">
    <div class="rowline"><b>الجاي</b><span>${next.length} كلمة</span></div>
    <p class="small" style="margin-top:6px;unicode-bidi:plaintext">${next.map(function(x){return esc(x)}).join(' · ')}</p>
  </div>`:''}
  <p class="small center" style="margin-top:14px">بيشتغل من غير نت — الصوت من جهازك.</p>
  `:`<div class="card" style="margin-top:14px"><b>مفيش كلمات لسه</b>
    <p class="small" style="margin-top:6px">دوس ★ على أي كلمة في أي درس، وبعدها ارجع هنا تسمعها بالصوت.</p>
    <button class="btn" style="margin-top:10px" onclick="go('dict')">${ic('book',16)} افتح القاموس</button></div>`}
  </div>`;
}

/* ---------- v7.6: سجل جلسات المراجعة ---------- */
function rvLogPush(){
  if(!RV.mode||RV.logged)return;
  const tot=RV.ok+RV.no;
  if(!tot)return;
  RV.logged=true;
  S.rvLog=(S.rvLog||[]);
  const now=new Date();
  S.rvLog.unshift({d:today(),t:('0'+now.getHours()).slice(-2)+':'+('0'+now.getMinutes()).slice(-2),
    n:tot,ok:RV.ok,no:RV.no,mode:RV.mode});
  if(S.rvLog.length>40)S.rvLog.length=40;
  save();
}
function viewRvLog(){
  const log=S.rvLog||[];
  const tot=log.reduce(function(a,x){return a+(x.n||0)},0);
  const okAll=log.reduce(function(a,x){return a+(x.ok||0)},0);
  const acc=tot?Math.round(okAll*100/tot):0;
  const best=log.reduce(function(a,x){const p=x.n?Math.round(x.ok*100/x.n):0;return p>a?p:a},0);
  const modeName=function(m){return m==='all'?'تدريب حر':m==='early'?'مراجعة بدري':m==='hard'?'أصعب الكلمات':m==='lesson'?'كلمات درس':'مراجعة النهارده'};
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('review')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">سجل جلسات المراجعة</h2>
    <p class="lsub">آخر ${log.length} جلسة — كام كلمة ودقتك كام</p></div></div>
  ${log.length?`
  <div class="stats" style="margin-top:12px">
    <div class="statbox"><b>${log.length}</b><span>جلسة</span></div>
    <div class="statbox"><b>${tot}</b><span>كلمة راجعتها</span></div>
    <div class="statbox"><b>${acc}%</b><span>الدقة</span></div>
  </div>
  <div class="card tight" style="margin-top:12px">
    <div class="rowline"><b>أحسن جلسة</b><span>${best}%</span></div>
    <div class="rowline"><b>إجمالي اللي عرفته</b><span>${okAll} كلمة</span></div>
  </div>
  <div class="card tight" style="margin-top:12px">
    ${log.map(function(x){
      const p=x.n?Math.round(x.ok*100/x.n):0;
      return `<div class="rowline"><b>${esc(x.d)} · ${esc(x.t||'')}</b><span>${p}% · ${x.n} كلمة · ${esc(modeName(x.mode))}</span></div>`;
    }).join('')}
  </div>
  <button class="btn ghost" style="margin-top:12px" onclick="if(confirm('تمسح سجل الجلسات؟')){S.rvLog=[];save();render()}">امسح السجل</button>
  `:`<div class="card" style="margin-top:14px"><b>مفيش جلسات لسه</b>
    <p class="small" style="margin-top:6px">أول ما تخلّص مراجعة، هتظهر هنا بتاريخها ودقتها.</p>
    <button class="btn gold" style="margin-top:10px" onclick="go('review')">${ic('refresh',16)} ابدأ مراجعة</button></div>`}
  </div>`;
}

/* ---------- v7.6: تصدير كلماتي CSV ---------- */
function exportWordsCsv(){
  const ks=Object.keys(S.saved||{});
  if(!ks.length){toast('مفيش كلمات محفوظة لسه');return}
  const idx=vocabIndex();
  const rows=[['الكلمة','المعنى','المستوى','الدرس','الصندوق','الاستحقاق','أخطاء','ملاحظة']];
  ks.forEach(function(k){
    const w=normW(S.saved[k]);
    const v=idx[k]||{};
    const ls=v.lesson?lesson(v.lesson):null;
    rows.push([k,w.ar||'',v.level||'',ls?ls.de:'',w.box,w.due||'',w.lapses,(S.wn&&S.wn[k])||'']);
  });
  const csv='\ufeff'+rows.map(function(r){
    return r.map(function(c){return '"'+String(c).replace(/"/g,'""')+'"'}).join(',');
  }).join('\r\n');
  saveBlob(new Blob([csv],{type:'text/csv;charset=utf-8'}),'weg-words.csv');
  toast('اتصدّرت '+ks.length+' كلمة');
}

"""
rep("function render(){\n  if(route.v!=='game'&&GMI)", NEW + "function render(){\n  if(route.v!=='game'&&GMI)")

io.open(P, 'w', encoding='utf-8').write(s)
print('app.js patched', len(s.encode('utf-8')))
