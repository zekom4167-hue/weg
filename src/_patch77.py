# -*- coding: utf-8 -*-
"""Weg 7.7 — توقّع المراجعة ٧ أيام · إملاء اسمع واكتب · دقة كل مستوى"""
import io

P = '/downloads/weg/src/app.js'
s = io.open(P, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)


# ---------- 1) توقّع المراجعة في شاشة المراجعة ----------
rep("""  <div class="sectitle"><h2>الصناديق الستة</h2><span class="pill">دقة عامة ${reviewAcc()}%</span></div>""",
    """  ${reviewForecastCard()}
  <div class="sectitle"><h2>الصناديق الستة</h2><span class="pill">دقة عامة ${reviewAcc()}%</span></div>""")

# ---------- 2) دقة كل مستوى في التقدّم ----------
rep("""        '<span>'+ic('refresh',13)+' مراجعة: '+dueInLevel(l.id)+' مستنية</span>'+""",
    """        '<span>'+ic('refresh',13)+' مراجعة: '+dueInLevel(l.id)+' مستنية</span>'+
        (levelAcc(l.id)?'<span>'+ic('check',13)+' دقة: '+levelAcc(l.id)+'%</span>':'')+""")

# ---------- 3) شاشة «أكتر» + البحث السريع ----------
rep("""    [ic('speaker',20),'وضع الاستماع','اسمع كلماتك ورا بعض من غير شاشة','listen'],""",
    """    [ic('speaker',20),'وضع الاستماع','اسمع كلماتك ورا بعض من غير شاشة','listen'],
    [ic('pen',20),'إملاء بالسماع','تسمع الكلمة وتكتبها بالألماني','dictation'],""")

rep(""" ['وضع الاستماع','listen','speaker'],['سجل المراجعة','rvlog','chart'],""",
    """ ['وضع الاستماع','listen','speaker'],['سجل المراجعة','rvlog','chart'],['إملاء بالسماع','dictation','pen'],""")

# ---------- 4) المسار في render ----------
rep("""  else if(v==='listen')html=viewListen();""",
    """  else if(v==='listen')html=viewListen();
  else if(v==='dictation')html=viewDictation();""")

# ---------- 5) الكود الجديد ----------
NEW = r"""
/* ---------- v7.7: توقّع المراجعة ٧ أيام ---------- */
function dueForecast(days){
  const out=[];
  for(let i=0;i<days;i++)out.push({d:dayAdd(i),n:0,lbl:i===0?'النهارده':i===1?'بكرة':i===2?'بعد بكرة':'بعد '+i+' يوم'});
  const t=today();
  Object.keys(S.saved||{}).forEach(function(k){
    const w=normW(S.saved[k]);
    if(w.m)return;
    if(!w.due||w.due<=t){out[0].n++;return}
    for(let i=1;i<out.length;i++){
      if(w.due===out[i].d){out[i].n++;return}
    }
  });
  return out;
}
function reviewForecastCard(){
  const f=dueForecast(7);
  const total=f.reduce(function(a,x){return a+x.n},0);
  if(!total)return '';
  const max=Math.max(1,...f.map(function(x){return x.n}));
  return `<div class="sectitle"><h2>اللي جاي في ٧ أيام</h2><span class="pill">${total} كلمة</span></div>
  <div class="card tight">
    ${f.map(function(x){
      return `<div style="display:flex;align-items:center;gap:9px;padding:5px 0">
        <span class="small" style="min-width:62px">${x.lbl}</span>
        <div style="flex:1"><div class="bar"><i style="width:${pct(x.n,max)}%"></i></div></div>
        <span class="small" style="min-width:44px;text-align:end">${x.n} كلمة</span>
      </div>`;
    }).join('')}
    <p class="small" style="margin-top:8px">التوقّع محسوب من مواعيد كلماتك المحفوظة — بيتغيّر مع كل مراجعة.</p>
  </div>`;
}

/* ---------- v7.7: دقة كل مستوى ---------- */
function levelAcc(lv){
  const idx=vocabIndex();
  let ok=0,seen=0;
  Object.keys(S.saved||{}).forEach(function(k){
    const v=idx[k];
    if(!v||v.level!==lv)return;
    const w=normW(S.saved[k]);
    ok+=w.ok;seen+=w.seen;
  });
  return seen?Math.round(ok*100/seen):0;
}

/* ---------- v7.7: إملاء بالسماع ---------- */
let DCT={on:false,list:[],i:0,val:'',ok:0,no:0,done:false,res:[]};
function dctPool(){
  const ks=Object.keys(S.saved||{});
  if(ks.length>=4)return ks.slice();
  return allVocab().slice(0,60).map(function(v){return v.de});
}
function dctStart(){
  const pool=dctPool();
  if(pool.length<4){toast('محتاج ٤ كلمات على الأقل');return}
  DCT={on:true,list:shuffleArr(pool.slice()).slice(0,10),i:0,val:'',ok:0,no:0,done:false,res:[]};
  if(route.v!=='dictation'){go('dictation');return}
  speak(DCT.list[0]);render();
}
function dctStop(){
  DCT={on:false,list:[],i:0,val:'',ok:0,no:0,done:false,res:[]};
  if(route.v!=='dictation'){go('dictation');return}
  render();
}
function dctSet(v){DCT.val=v}
function dctKey(e){if(e&&e.key==='Enter'){e.preventDefault();dctCheck()}}
function dctHear(){const k=DCT.list[DCT.i];if(k)speak(k)}
function dctBare(w){return norm(String(w).replace(/^(der|die|das)\s+/,'').trim())}
function dctCheck(){
  const k=DCT.list[DCT.i];
  if(!k||DCT.done)return;
  const got=norm(String(DCT.val||'').trim());
  if(!got){toast('اكتب الكلمة الأول');return}
  const good=got===dctBare(k)||got===norm(k);
  if(good){DCT.ok++}else{DCT.no++}
  DCT.res.push({de:k,got:String(DCT.val||'').trim(),good:good});
  DCT.val='';
  if(DCT.i+1>=DCT.list.length){DCT.done=true;render();return}
  DCT.i++;
  window.scrollTo(0,0);
  render();
  speak(DCT.list[DCT.i]);
}
function viewDictation(){
  if(!DCT.on&&!DCT.done){
    const pool=dctPool();
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">إملاء بالسماع</h2>
      <p class="lsub">تسمع الكلمة وتكتبها بالألماني — ١٠ كلمات</p></div></div>
    <div class="card" style="margin-top:14px">
      <b>إزاي بيشتغل</b>
      <p class="small" style="margin-top:6px">هتسمع كلمة ألمانية من كلماتك المحفوظة، وتكتبها في الخانة. مش شرط تكتب أداة التعريف (der/die/das).</p>
      <p class="small" style="margin-top:6px">${pool.length>=4?'عندك '+pool.length+' كلمة جاهزة للإملاء.':'محتاج ٤ كلمات على الأقل — احفظ كلمات الأول.'}</p>
      <button class="btn gold" style="margin-top:12px" onclick="dctStart()">${ic('pen',16)} ابدأ الإملاء</button>
    </div>
    <p class="small center" style="margin-top:14px">الصوت من جهازك — بيشتغل من غير نت.</p>
    </div>`;
  }
  if(DCT.done){
    const tot=DCT.ok+DCT.no, acc=tot?Math.round(DCT.ok*100/tot):0;
    const wrong=DCT.res.filter(function(x){return !x.good});
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">نتيجة الإملاء</h2>
      <p class="lsub">${DCT.ok} صح من ${tot} كلمة</p></div></div>
    <div class="card center" style="margin-top:14px">
      <div class="ring big">${ring(acc)}<b>${acc}%</b></div>
      <p style="margin-top:8px">${DCT.ok} صح · ${DCT.no} غلط</p>
    </div>
    ${wrong.length?`<div class="sectitle"><h2>الكلمات اللي اتكتبت غلط</h2></div>
    <div class="card tight">
      ${wrong.map(function(x){
        return `<div class="rowline"><b style="direction:ltr">${esc(x.de)}</b><span style="direction:ltr">${esc(x.got||'—')}</span></div>`;
      }).join('')}
    </div>`:'<div class="flash" style="margin-top:12px">كل الكلمات صح — إملاء ممتاز.</div>'}
    <button class="btn gold" style="margin-top:12px" onclick="dctStart()">${ic('refresh',16)} جرّب تاني</button>
    <button class="btn ghost" style="margin-top:8px" onclick="dctStop()">رجوع</button>
    </div>`;
  }
  const k=DCT.list[DCT.i];
  const v=vocabIndex()[k]||{};
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="dctStop()">›</button>
    <div><h2 class="ltitle" style="font-size:19px">إملاء بالسماع</h2>
    <p class="lsub">${DCT.i+1} من ${DCT.list.length}</p></div></div>
  <div class="bar" style="margin-top:10px"><i style="width:${pct(DCT.i,DCT.list.length)}%"></i></div>
  <div class="card center" style="margin-top:12px">
    <p class="small">اسمع الكلمة واكتبها</p>
    <button class="btn gold" style="margin-top:10px" onclick="dctHear()">${ic('speaker',18)} اسمع تاني</button>
    <p class="small" style="margin-top:10px">${v.ar?esc(v.ar):''}</p>
    <input class="inp" id="dctin" style="margin-top:12px;direction:ltr;text-align:center;font-size:17px"
      placeholder="اكتب الكلمة بالألماني…" value="${esc(DCT.val)}"
      oninput="dctSet(this.value)" onkeydown="dctKey(event)" autocomplete="off" autocorrect="off" spellcheck="false">
    <div class="actions" style="margin-top:10px">
      <button class="btn" onclick="dctCheck()">${ic('check',16)} تحقّق</button>
    </div>
  </div>
  <p class="small center" style="margin-top:12px">${DCT.ok} صح · ${DCT.no} غلط لحد دلوقتي</p>
  </div>`;
}

"""
rep("function render(){\n  if(route.v!=='game'&&GMI)", NEW + "function render(){\n  if(route.v!=='game'&&GMI)")

io.open(P, 'w', encoding='utf-8').write(s)
print('app.js 7.7 patched', len(s))
