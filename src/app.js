/* Weg — تطبيق كورس الألماني */
const $ = (s,r=document)=>r.querySelector(s);
const $$ = (s,r=document)=>[...r.querySelectorAll(s)];
const KEY='weg_state_v1';
const DEF={done:{},saved:{},xp:0,streak:0,lastDay:null,theme:'dark',tmode:'dark',ex:{},rate:0.92,qz:{},qzTry:{},doneAt:{},gex:{},name:'',step:{},mis:{},fs:'m',gexH:[],notes:{}};
let S = Object.assign({},DEF,JSON.parse(localStorage.getItem(KEY)||'{}'));
if(!S.step)S.step={};if(!S.mis)S.mis={};if(!S.fs)S.fs='m';if(!S.gexH)S.gexH=[];if(!S.notes)S.notes={};
try{document.documentElement.setAttribute('data-fs',S.fs)}catch(e){}
function save(){localStorage.setItem(KEY,JSON.stringify(S))}
function toast(t){let el=$('#toast');el.textContent=t;el.classList.add('show');clearTimeout(el._t);el._t=setTimeout(()=>el.classList.remove('show'),1800)}
function today(){return new Date().toISOString().slice(0,10)}
function qDeb(fn){clearTimeout(qDeb._t);qDeb._t=setTimeout(fn,90)}


/* ---------- icons ---------- */
const ICONS={
 pen:'<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4z"/>',
 home:'<path d="M3 10.6 12 3l9 7.6V21H3z"/><path d="M9 21v-7h6v7"/>',
 book:'<path d="M4 5a2 2 0 0 1 2-2h12v18H6a2 2 0 0 1-2-2z"/><path d="M8 7h8M8 11h8"/>',
 refresh:'<path d="M4 12a8 8 0 0 1 13.7-5.7L20 8"/><path d="M20 3v5h-5"/><path d="M20 12a8 8 0 0 1-13.7 5.7L4 16"/><path d="M4 21v-5h5"/>',
 ruler:'<path d="M3 15 15 3l6 6L9 21z"/><path d="M7 11l2 2M11 7l2 2"/>',
 dots:'<circle cx="5" cy="12" r="1.8" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.8" fill="currentColor" stroke="none"/><circle cx="19" cy="12" r="1.8" fill="currentColor" stroke="none"/>',
 speaker:'<path d="M4 9v6h4l5 4V5L8 9H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7"/>',
 flame:'<path d="M12 3c3 4 5 6 5 9a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5 0 2 1 3 2 3 0-3 1-5.5 1-7.5z"/>',
 sun:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5 19 19M19 5l-1.5 1.5M6.5 17.5 5 19"/>',
 moon:'<path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a6.8 6.8 0 0 0 10.5 10.5z"/>',
 target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4" fill="currentColor" stroke="none"/>',
 cap:'<path d="M2 9l10-4 10 4-10 4z"/><path d="M6 11v5c0 1.2 2.7 2 6 2s6-.8 6-2v-5"/>',
 map:'<path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15M15 6v15"/>',
 bulb:'<path d="M9.5 18h5M10.5 21h3"/><path d="M12 3a6 6 0 0 0-3.2 11.1V16h6.4v-1.9A6 6 0 0 0 12 3z"/>',
 info:'<circle cx="12" cy="12" r="9"/><path d="M12 11v6"/><circle cx="12" cy="7.8" r="1.1" fill="currentColor" stroke="none"/>',
 check:'<path d="M20 6.5 9.2 17.3 4 12.1"/>',
 search:'<circle cx="11" cy="11" r="7"/><path d="M20 20l-4.2-4.2"/>',
 abc:'<text x="12" y="16" font-size="9" font-family="Arial" font-weight="bold" text-anchor="middle" fill="currentColor" stroke="none">ABC</text>',
 eye:'<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 download:'<path d="M12 4v10"/><path d="M8 11l4 4 4-4"/><path d="M4 20h16"/>',
 bell:'<path d="M18 16V11a6 6 0 1 0-12 0v5l-2 3h16z"/><path d="M9.5 19.5a2.5 2.5 0 0 0 5 0"/>',
 chart:'<path d="M4 20V11M10 20V5M16 20v-6M22 20H2"/>',
 zap:'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 star:'<path d="M12 3.6l2.6 5.3 5.9.8-4.3 4.1 1 5.8L12 16.9 6.8 19.6l1-5.8L3.5 9.7l5.9-.8z"/>'
};
function ic(n,size=20){
  return `<svg viewBox="0 0 24 24" width="${size}" height="${size}" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-3px;flex:none">${ICONS[n]||''}</svg>`;
}

/* ---------- speech ---------- */
let voice=null;
function pickVoice(){
  const vs=speechSynthesis.getVoices()||[];
  voice=vs.find(v=>/de[-_]DE/i.test(v.lang))||vs.find(v=>/^de/i.test(v.lang))||null;
}
if('speechSynthesis' in window){pickVoice();speechSynthesis.onvoiceschanged=pickVoice}
function speak(t,rate){
  if(!('speechSynthesis' in window)){toast('الصوت مش متاح على المتصفح ده');return}
  speechSynthesis.cancel();
  const u=new SpeechSynthesisUtterance(t);
  const base=(S.rate||0.92);
  u.lang='de-DE';u.rate=Math.max(0.4,Math.min(1.5,base*(rate||1)));u.pitch=1;
  if(voice)u.voice=voice;
  speechSynthesis.speak(u);
}

/* ---------- data helpers ---------- */
const LESSONS=DATA.lessons;
const byLevel=l=>LESSONS.filter(x=>x.level===l);
const LIDS=DATA.levels.map(l=>l.id);
function lesson(id){return LESSONS.find(l=>l.id===id)}
function allVocab(){return LESSONS.flatMap(l=>l.vocab.map(v=>({de:v[0],ar:v[1],note:v[2],lesson:l.id,level:l.level})))}
function levelDone(l){const ls=byLevel(l);return ls.filter(x=>S.done[x.id]).length}
function pct(a,b){return b?Math.round(a*100/b):0}
function fmt(s){
  s=String(s);
  const re=/[A-Za-z\u00C0-\u017F][A-Za-z\u00C0-\u017F0-9'\u2019\-]*(?:[ \/][A-Za-z\u00C0-\u017F0-9'\u2019\-]+)*/g;
  let out='',last=0,m;
  while((m=re.exec(s))){
    out+=esc(s.slice(last,m.index))+'<bdi>'+esc(m[0])+'</bdi>';
    last=m.index+m[0].length;
  }
  return out+esc(s.slice(last));
}
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'\u2019'}[c]))}
function wordOfDay(){
  const all=allVocab();const d=new Date();
  const seed=d.getFullYear()*372+(d.getMonth()+1)*31+d.getDate();
  return all[seed%all.length];
}
function nextLesson(){
  for(const l of LESSONS){if(!S.done[l.id])return l}
  return LESSONS[LESSONS.length-1];
}
function totalDone(){return LESSONS.filter(l=>S.done[l.id]).length}
function savedCount(){return Object.keys(S.saved).length}
function dueCount(){const t=today();return Object.values(S.saved).filter(w=>!w.due||w.due<=t).length}

/* ---------- offline / install (v1.5) ---------- */
let OFF = navigator.onLine === false;
let INSTALL_EVT = null;
window.addEventListener('online',function(){OFF=false;render()});
window.addEventListener('offline',function(){OFF=true;render()});
window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();INSTALL_EVT=e;render()});
function offlineBar(){
  return OFF?'<div class="offbar">'+ic('info',14)+' انت أوفلاين — كل حاجة شغالة، وتقدّمك محفوظ على جهازك</div>':'';
}
function installApp(){
  if(INSTALL_EVT){
    INSTALL_EVT.prompt();
    INSTALL_EVT.userChoice.then(function(){INSTALL_EVT=null;render()});
    return;
  }
  toast('من قائمة المتصفح ⋮ اختار «إضافة للشاشة الرئيسية»');
}

/* ---------- shell ---------- */
function header(){
  return `<div class="flagline"><i></i><i></i><i></i></div>
  <div class="wrap hd">
    <div class="brand">
      <div class="logo">W</div>
      <div><h1>Weg</h1><small>طريقك للألماني · A1–C2</small></div>
    </div>
    <span class="hdmm" title="محمد ماجد، مالك ومطوّر">${mmMark(26)}</span>
    <button class="iconbtn" onclick="go('jump')" title="تنقّل سريع">${ic('search',18)}</button>
    <div class="stat">${ic('flame',15)} ${S.streak}</div>
    <button class="iconbtn" onclick="toggleTheme()">${S.theme==='dark'?ic('sun',18):ic('moon',18)}</button>
  </div>`;
}
function nav(active){
  const items=[['home',ic('home',20),'الرئيسية'],['levels',ic('book',20),'المستويات'],['review',ic('refresh',20),'المراجعة'],['grammar',ic('ruler',20),'القواعد'],['more',ic('dots',20),'أكتر']];
  const dc=dueCount();
  return `<nav><div class="in">${items.map(([k,e,t])=>`<button class="${active===k?'on':''}" onclick="go('${k}')"><b>${e}</b>${t}${k==='review'&&dc?`<i class="nb">${dc}</i>`:''}</button>`).join('')}</div></nav>`;
}
function toggleTheme(){
  const cur=effTheme();
  S.tmode=cur==='dark'?'light':'dark';S.theme=S.tmode;save();
  applyTheme();lastEff=effTheme();render();
}

/* ---------- quick jump / instant search (v6.6) ---------- */
let jq='';
const JSCREENS=[
 ['المراجعة','review','refresh'],['القاموس','dict','book'],['المستويات','levels','book'],
 ['القواعد','grammar','ruler'],['الأفعال الشاذة','irregular','abc'],['جدول الأفعال','verbs','book'],
 ['امتحانات جوته','goethe','cap'],['تقدّمي لكل مستوى','progress','chart'],['الشهادة','cert','cap'],
 ['خطة ٣٠ يوم','plan','map'],['التحدي اليومي','daily','zap'],['مفردات أكاديمية','acadvocab','book'],
 ['بطاقات بالصور','piccards','eye'],['الأرقام والأسعار','nums','abc'],['عبارات جاهزة','phrases','bulb'],
 ['حروف الجر','prep','book'],['Artikel','artikel','book'],['الأصوات','sounds','speaker'],
 ['الكتابة','writelist','pen'],['الألعاب','game','star'],['الإنجازات','achv','star'],
 ['النسخ الاحتياطي','backup','download'],['بدون نت','offline','download'],['عن التطبيق','about','info'],
 ['خريطة النسخ','roadmap','map'],['التذكير اليومي','reminder','bell'],['الهدف اليومي','goal','target'],
 ['تحديد المستوى','placement','target'],['إحصائياتي','stats','chart'],['المظهر','theme','moon'],
 ['وضع الاستماع','listen','speaker'],['سجل المراجعة','rvlog','chart'],['إملاء بالسماع','dictation','pen'],
 ['أكتر','more','dots'],['كل الامتحانات','exams','cap'],['المواقف العملية','tracks','map']
];
function jrow(onclick,icon,title,sub){
  return `<button class="jrow" onclick="${onclick}"><span class="ji">${ic(icon,18)}</span><span class="jt"><b>${title}</b>${sub?`<em>${sub}</em>`:''}</span><span class="jg">›</span></button>`;
}
function jumpResults(){
  const q=jq.trim(), nq=norm(q);
  const sc=q?JSCREENS.filter(x=>x[0].includes(q)||norm(x[0]).includes(nq)):JSCREENS.slice(0,6);
  const ls=q?LESSONS.filter(l=>norm(l.de).includes(nq)||String(l.ar).includes(q)||norm(l.goal||'').includes(nq)).slice(0,10):[];
  let ws=[];
  if(q){
    const seen={};
    allVocab().forEach(w=>{const k=norm(w.de)+'|'+w.ar;if(seen[k])return;
      if(norm(w.de).includes(nq)||String(w.ar).includes(q)){seen[k]=1;ws.push(w)}});
    ws=ws.slice(0,8);
  }
  if(!sc.length&&!ls.length&&!ws.length)return `<div class="empty">مفيش نتيجة لـ «${esc(q)}». جرّب كلمة ألمانية أو عربية أو اسم شاشة.</div>`;
  let out='';
  if(sc.length)out+=`<div class="jgroup"><h3>شاشات</h3>${sc.map(x=>jrow(`go('${x[1]}')`,x[2],esc(x[0]),'')).join('')}</div>`;
  if(ls.length)out+=`<div class="jgroup"><h3>دروس</h3>${ls.map(l=>jrow(`go('lesson','${l.id}')`,'book',esc(l.de),`${l.level} · ${esc(l.ar)}`)).join('')}</div>`;
  if(ws.length)out+=`<div class="jgroup"><h3>كلمات</h3>${ws.map(w=>jrow(`goWord('${esc(w.de)}')`,'abc',esc(w.de),`${esc(w.ar)} · ${w.level}`)).join('')}</div>`;
  const ch=q?contentHits(q,nq,8):[];
  if(ch.length)out+=`<div class="jgroup"><h3>جوه الدروس</h3>${ch.map(h=>jrow(`goStep('${h.id}',${h.step})`,'book',esc(h.t),esc(h.s))).join('')}</div>`;
  return out;
}
function renderJump(){const el=$('#jres');if(el)el.innerHTML=jumpResults()}
function goWord(de){dq=de;dl='all';go('dict')}
function viewJump(){
  return `<div class="wrap">
  <h2 class="jh">تنقّل سريع</h2>
  <p class="small">اكتب اسم درس أو كلمة أو شاشة، والوصول في ثانية.</p>
  <input class="inp" id="jqi" autocomplete="off" placeholder="مثال: Haus، الماضي، جوته…" value="${esc(jq)}" oninput="jq=this.value;qDeb(renderJump)">
  <div id="jres">${jumpResults()}</div></div>`;
}

/* ---------- v6.7: أخطائي · استكمال · بطاقات · كلماتي · حجم الخط ---------- */
function setFs(v){S.fs=v;save();document.documentElement.setAttribute('data-fs',v);render()}
function addMis(key,q,correct,chosen,where){
  if(!S.mis)S.mis={};
  S.mis[String(key).slice(0,140)]={q:String(q||''),c:String(correct||''),ch:String(chosen||''),w:String(where||''),d:today()};
  save();
}
function misArr(){const m=S.mis||{};return Object.keys(m).map(function(k){return m[k]}).sort(function(a,b){return a.d<b.d?1:(a.d>b.d?-1:0)})}
function clearMis(){S.mis={};save();render()}
function viewMis(){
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
    <div class="rowline"><b>عدد الأخطاء المسجّلة</b><span>${list.length}</span></div>
    ${MISQ||MISF!=='all'?`<div class="rowline"><b>النتيجة الحالية</b><span>${shown} غلطة</span></div>`:''}
  </div>
  <input class="inp" id="misq" style="direction:rtl;text-align:start;margin-top:10px" placeholder="ابحث في غلطاتك… (كلمة، إجابة، اسم اختبار)" value="${esc(MISQ)}" oninput="misSetQ(this.value)">
  <div class="chips" style="margin-top:10px">${fl.map(function(f){
    return `<button class="chip ${MISF===f[0]?'sel':''}" onclick="misSetF('${f[0]}')">${f[1]}</button>`}).join('')}</div>
  <button class="btn gold" style="margin-top:10px" onclick="mcStart()">${ic('refresh',16)} راجعها كبطاقات · ${list.length}</button>
  <div id="mislist">${misRows()}</div>
  <button class="btn ghost" style="margin-top:14px" onclick="if(confirm('تمسح كل الأخطاء المسجّلة؟')){MISQ='';MISF='all';clearMis()}">امسح السجل</button>
  </div>`;
}

/* كلماتي: اختبار من الكلمات المحفوظة */
let WQ={qs:[],i:0,ans:null,score:0,done:false};
function savedWords(){return Object.keys(S.saved||{}).map(function(k){return Object.assign({de:k},S.saved[k])})}
function wqBuild(){
  const all=savedWords();
  if(all.length<4)return [];
  const pick=all.slice();
  for(let i=pick.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));const t=pick[i];pick[i]=pick[j];pick[j]=t}
  const qs=[];
  pick.slice(0,10).forEach(function(w){
    const others=all.filter(function(x){return x.de!==w.de&&x.ar&&x.ar!==w.ar}).map(function(x){return x.ar});
    const uniq=[];others.forEach(function(a){if(uniq.indexOf(a)<0)uniq.push(a)});
    if(uniq.length<3)return;
    const wrong=[];
    while(wrong.length<3&&uniq.length){const k=uniq.splice(Math.floor(Math.random()*uniq.length),1)[0];wrong.push(k)}
    const opts=[w.ar].concat(wrong);
    for(let i=opts.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));const t=opts[i];opts[i]=opts[j];opts[j]=t}
    qs.push({q:'إيه معنى الكلمة دي؟',word:w.de,opts:opts,ans:opts.indexOf(w.ar)});
  });
  return qs;
}
function wqStart(){WQ={qs:wqBuild(),i:0,ans:null,score:0,done:false};window.scrollTo(0,0);render()}
function wqPick(j){
  if(WQ.ans!==null)return;
  WQ.ans=j;
  const q=WQ.qs[WQ.i];
  if(j===q.ans)WQ.score++;
  else addMis('wq|'+q.word,q.word+' — إيه معناها؟',q.opts[q.ans],q.opts[j],'اختبار كلماتي');
  render();
}
function wqNext(){
  if(WQ.i+1>=WQ.qs.length){WQ.done=true;S.xp+=WQ.score*3;save();window.scrollTo(0,0);render();return}
  WQ.i++;WQ.ans=null;window.scrollTo(0,0);render();
}
function viewWordsQuiz(){
  const n=WQ.qs.length;
  if(!n)return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">اختبار كلماتي</h2><p class="lsub">١٠ أسئلة من الكلمات اللي حفظتها</p></div></div>
    <div class="card tight" style="margin-top:12px"><p class="small">محتاج ٤ كلمات محفوظة على الأقل عشان أقدر أعملك اختبار. احفظ كلمات من الدروس الأول (النجمة جنب أي كلمة).</p></div>
    <button class="btn" style="margin-top:12px" onclick="go('dict')">افتح القاموس واحفظ كلمات</button></div>`;
  if(WQ.done){
    const p=pct(WQ.score,n);
    return `<div class="wrap center" style="padding-top:26px">
    <div style="color:${WQ.score>=n-1?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(WQ.score>=n-1?'check':'target',48)}</div>
    <h2 style="margin:10px 0 2px">${WQ.score} من ${n}</h2>
    <p class="small">${WQ.score===n?'كلماتك ثابتة — تمام':WQ.score>=Math.ceil(n*0.7)?'كويس، راجع الغلطات وهتلاقيها في «أخطائي»':'محتاجة مراجعة — افتح بطاقات المراجعة'}</p>
    <div class="bar" style="margin:12px 0 8px"><i style="width:${p}%"></i></div>
    <div class="actions" style="margin-top:12px">
      <button class="btn ghost" onclick="wqStart()">${ic('refresh',15)} أعد الاختبار</button>
      <button class="btn" onclick="go('mis')">شوف أخطائي</button>
    </div></div>`;
  }
  const q=WQ.qs[WQ.i],answered=WQ.ans!==null,right=answered&&WQ.ans===q.ans;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:18px">اختبار كلماتي</h2><p class="lsub">سؤال ${WQ.i+1} من ${n}</p></div></div>
  <div class="bar" style="margin-top:10px"><i style="width:${pct(WQ.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <span class="pill gold">${esc(q.q)}</span>
    <div class="center" style="margin:14px 0 4px"><span style="font-size:26px;font-weight:800;direction:ltr">${esc(q.word)}</span></div>
    <div style="margin-top:12px">${q.opts.map(function(o,j){
      let cls='qopt';
      if(answered){if(j===q.ans)cls+=' good';else if(j===WQ.ans)cls+=' bad'}
      return `<button class="${cls}" onclick="wqPick(${j})" ${answered?'disabled':''}>${esc(o)}</button>`;
    }).join('')}</div>
  </div>
  ${answered?`<div class="card tight center" style="margin-top:10px"><b style="color:${right?'var(--ok)':'var(--bad)'}">${right?'صح':'الغلط اتسجل في أخطائي'}</b></div>
  <button class="btn" style="margin-top:12px;width:100%" onclick="wqNext()">${WQ.i+1>=n?'شوف النتيجة':'السؤال اللي بعده'}</button>`:''}
  </div>`;
}

/* بطاقات المراجعة (اقلب البطاقة) */
let CD={on:false,i:0,flip:false,list:[]};
function cdStart(){CD={on:true,i:0,flip:false,list:dueObjs().slice(0,25)};window.scrollTo(0,0);render()}
function cdFlip(){CD.flip=!CD.flip;render()}
function cdNext(){CD.i++;CD.flip=false;window.scrollTo(0,0);render()}
function dueObjs(){const t=today();return savedWords().filter(function(w){return !w.due||w.due<=t})}
function viewCards(){
  if(!CD.on||!CD.list.length)return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">بطاقات المراجعة</h2><p class="lsub">اقلب البطاقة وراجع كلماتك المستحقة</p></div></div>
    <div class="card tight" style="margin-top:12px"><p class="small">${CD.on?'مفيش كلمات مستحقة للمراجعة دلوقتي — تمام.':'مفيش كلمات مستحقة. لو حفظت كلمات جديدة هتظهر هنا.'}</p></div>
    <button class="btn" style="margin-top:12px" onclick="cdStart()">${ic('refresh',15)} ابدأ المراجعة</button>
    <button class="btn ghost" style="margin-top:8px" onclick="go('review')">مراجعة بالاختيار</button></div>`;
  const w=CD.list[CD.i];
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">بطاقات المراجعة</h2><p class="lsub">بطاقة ${CD.i+1} من ${CD.list.length}</p></div></div>
  <div class="bar" style="margin-top:10px"><i style="width:${pct(CD.i,CD.list.length)}%"></i></div>
  <div class="flipcard" onclick="cdFlip()">
    <div class="fcw" style="direction:ltr">${esc(w.de)}</div>
    ${CD.flip?`<div class="fca">${esc(w.ar||'')}</div>${w.note?`<div class="fcn">${esc(w.note)}</div>`:''}`:`<div class="fch">دوس على البطاقة تشوف المعنى</div>`}
    <button class="speak" style="margin-top:10px" onclick="event.stopPropagation();speak3('${esc(w.de)}')">${ic('speaker',16)}</button>
  </div>
  <div class="actions" style="margin-top:12px">
    <button class="btn ghost" onclick="cdFlip()">${CD.flip?'اخفي المعنى':'اقلب البطاقة'}</button>
    <button class="btn" onclick="cdNext()">${CD.i+1>=CD.list.length?'خلصت':'البطاقة اللي بعدها'}</button>
  </div></div>`;
}


/* نطق ×٣: بطيء مرتين وبعدين عادي */
function speak3(t){
  speak(t,0.65);
  setTimeout(function(){speak(t,0.65)},1200);
  setTimeout(function(){speak(t,1)},2400);
}

/* بحث في دروس المستوى */
let lvq='';
function lvRows(id){
  const q=lvq.trim(),nq=norm(q);
  const ls=byLevel(id).filter(function(x){return !q||norm(x.de).includes(nq)||String(x.ar).includes(q)||norm(x.goal||'').includes(nq)});
  if(!ls.length)return `<div class="empty">مفيش درس بالاسم ده في المستوى. جرّب كلمة تانية.</div>`;
  return ls.map(function(x,i){const ok=S.done[x.id];return `<button class="lesson ${ok?'ok':''}" onclick="go('lesson','${x.id}')">
    <div class="num">${ok?'✓':i+1}</div>
    <div class="t"><b>${esc(x.de)}</b><span>${esc(x.ar)}</span></div>
    <div class="go">${qzBest(x.id)!==null?`<span class="pill gold">${qzBest(x.id)}/5</span> `:''}›</div></button>`}).join('');
}
function renderLvList(id){const el=$('#lvlist');if(el)el.innerHTML=lvRows(id)}

/* ---------- v6.8: المراجعة النهائية ---------- */
function shuffleArr(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));const t=a[i];a[i]=a[j];a[j]=t}return a}
function wordQuestion(w,pool){
  const uniq=[];
  pool.forEach(function(a){if(a&&a!==w.ar&&uniq.indexOf(a)<0)uniq.push(a)});
  if(uniq.length<3)return null;
  const wrong=[];
  while(wrong.length<3&&uniq.length)wrong.push(uniq.splice(Math.floor(Math.random()*uniq.length),1)[0]);
  const opts=shuffleArr([w.ar].concat(wrong));
  return {q:'إيه معنى الكلمة دي؟',word:w.de,opts:opts,ans:opts.indexOf(w.ar)};
}
function finalBuild(){
  const ws=savedWords().filter(function(w){return w.ar});
  const pool=ws.map(function(w){return w.ar});
  misArr().forEach(function(m){if(m.ch)pool.push(m.ch)});
  const qs=[];
  // 1) إعادة أسئلة الأخطاء
  shuffleArr(misArr().filter(function(m){return m.q&&m.c})).slice(0,6).forEach(function(m){
    const uniq=[];
    pool.forEach(function(a){if(a&&a!==m.c&&uniq.indexOf(a)<0)uniq.push(a)});
    if(uniq.length<3)return;
    const wrong=[];
    while(wrong.length<3&&uniq.length)wrong.push(uniq.splice(Math.floor(Math.random()*uniq.length),1)[0]);
    const opts=shuffleArr([m.c].concat(wrong));
    qs.push({q:m.q,word:'',opts:opts,ans:opts.indexOf(m.c)});
  });
  // 2) كلمات محفوظة
  shuffleArr(ws.slice()).slice(0,10).forEach(function(w){
    const q=wordQuestion(w,pool);
    if(q)qs.push(q);
  });
  // 3) أسئلة من دروس مختلفة لو النتيجة قليلة
  if(qs.length<20){
    const ex=[];
    LESSONS.forEach(function(l){(l.ex||[]).forEach(function(e){
      if(e.k==='mcq'&&e.o&&e.o.length>1&&e.q)ex.push({q:e.q,word:'',opts:e.o.slice(),ans:e.a});
    })});
    shuffleArr(ex).slice(0,20-qs.length).forEach(function(q){qs.push(q)});
  }
  return shuffleArr(qs).slice(0,20);
}
let FQ={qs:[],i:0,ans:null,score:0,done:false};
function fqStart(){FQ={qs:finalBuild(),i:0,ans:null,score:0,done:false};window.scrollTo(0,0);render()}
function fqPick(j){
  if(FQ.ans!==null)return;
  FQ.ans=j;
  const q=FQ.qs[FQ.i];
  if(j===q.ans)FQ.score++;
  else addMis('fq|'+q.q,q.q,q.opts[q.ans],q.opts[j],'المراجعة النهائية');
  render();
}
function fqNext(){
  if(FQ.i+1>=FQ.qs.length){FQ.done=true;S.xp+=FQ.score*4;save();window.scrollTo(0,0);render();return}
  FQ.i++;FQ.ans=null;window.scrollTo(0,0);render();
}
function viewFinal(){
  const due=dueObjs().length, saved=savedWords().length, mis=misArr().length;
  const weak=LESSONS.filter(function(l){const q=qzBest(l.id);return q!==null&&q<5}).length;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">المراجعة النهائية</h2>
    <p class="lsub">كل اللي ذاكرته في مكان واحد — جرّب نفسك قبل ما تكمّل</p></div></div>
  <div class="card" style="margin-top:12px">
    <div class="rowline"><b>كلمات محفوظة</b><span>${saved}</span></div>
    <div class="rowline"><b>مستحقة للمراجعة</b><span>${due}</span></div>
    <div class="rowline"><b>أخطاء مسجّلة</b><span>${mis}</span></div>
    <div class="rowline"><b>دروس بدرجة أقل من ٥/٥</b><span>${weak}</span></div>
    <div class="rowline"><b>الدروس المكتملة</b><span>${totalDone()} من ${LESSONS.length}</span></div>
  </div>
  <button class="btn gold" style="margin-top:14px;width:100%" onclick="fqStart()">${ic('target',16)} اختبار نهائي · ٢٠ سؤال</button>
  <p class="small" style="margin-top:8px">الأسئلة بتتجمّع من أخطائك ومن الكلمات اللي حفظتها ومن دروس المستويات كلها.</p>
  <div class="actions" style="margin-top:12px">
    <button class="btn ghost" onclick="go('mis')">أخطائي</button>
    <button class="btn ghost" onclick="go('cards')">بطاقات المراجعة</button>
    <button class="btn ghost" onclick="go('review')">مراجعة الكلمات</button>
  </div>
  </div>`;
}
function viewFinalTest(){
  const n=FQ.qs.length;
  if(!n)return `<div class="wrap"><div class="card tight"><p class="small">مفيش أسئلة كفاية لسه — احفظ كلمات من الدروس الأول.</p></div>
    <button class="btn" style="margin-top:12px" onclick="go('final')">رجوع</button></div>`;
  if(FQ.done){
    const p=pct(FQ.score,n);
    return `<div class="wrap center" style="padding-top:24px">
    <div style="color:${FQ.score>=Math.ceil(n*0.8)?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(FQ.score>=Math.ceil(n*0.8)?'check':'target',50)}</div>
    <h2 style="margin:10px 0 2px">${FQ.score} من ${n}</h2>
    <p class="small">${FQ.score===n?'تمام — جاهز للخطوة اللي بعدها':FQ.score>=Math.ceil(n*0.8)?'نتيجة كويسة، راجع الغلطات وخلاص':'راجع أخطاءك وكلماتك وبعدين جرّب تاني'}</p>
    <div class="bar" style="margin:12px 0 8px"><i style="width:${p}%"></i></div>
    <div class="actions" style="margin-top:12px">
      <button class="btn ghost" onclick="fqStart()">${ic('refresh',15)} أعد الاختبار</button>
      <button class="btn" onclick="go('mis')">شوف أخطائي</button>
    </div></div>`;
  }
  const q=FQ.qs[FQ.i],answered=FQ.ans!==null,right=answered&&FQ.ans===q.ans;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('final')">›</button>
    <div><h2 class="ltitle" style="font-size:18px">الاختبار النهائي</h2><p class="lsub">سؤال ${FQ.i+1} من ${n}</p></div></div>
  <div class="bar" style="margin-top:10px"><i style="width:${pct(FQ.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <p style="font-size:15px;margin:2px 0 0">${esc(q.q)}</p>
    ${q.word?`<div class="center" style="margin:12px 0 2px"><span style="font-size:26px;font-weight:800;direction:ltr">${esc(q.word)}</span></div>`:''}
    <div style="margin-top:12px">${q.opts.map(function(o,j){
      let cls='qopt';
      if(answered){if(j===q.ans)cls+=' good';else if(j===FQ.ans)cls+=' bad'}
      return `<button class="${cls}" onclick="fqPick(${j})" ${answered?'disabled':''}>${esc(o)}</button>`;
    }).join('')}</div>
  </div>
  ${answered?`<div class="card tight center" style="margin-top:10px"><b style="color:${right?'var(--ok)':'var(--bad)'}">${right?'صح':'الغلط اتسجل في أخطائي'}</b></div>
  <button class="btn" style="margin-top:12px;width:100%" onclick="fqNext()">${FQ.i+1>=n?'شوف النتيجة':'السؤال اللي بعده'}</button>`:''}
  </div>`;
}

/* ---------- v6.9: سجل الامتحانات · اختصارات الكيبورد · بحث جوه المحتوى ---------- */
function viewGexh(){
  const h=(S.gexH||[]);
  const best=(S.gex||{});
  if(!h.length)return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('goethe')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">سجل الامتحانات</h2><p class="lsub">كل محاولة بتتسجل بتاريخها ودرجتها</p></div></div>
    <div class="card tight" style="margin-top:12px"><p class="small">لسه ماعملتش أي امتحان جوته. ابدأ بـ A1 وشوف نتيجتك.</p></div>
    <button class="btn gold" style="margin-top:12px" onclick="go('goethe')">امتحانات جوته</button></div>`;
  const pass=h.filter(function(x){return x.pass}).length;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('goethe')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">سجل الامتحانات</h2><p class="lsub">${h.length} محاولة · نجحت في ${pass}</p></div></div>
  <div class="card" style="margin-top:12px">
    ${['A1','A2','B1'].map(function(id){const b=best[id];return `<div class="rowline"><b>${id}</b><span>${b?esc(b.label||(b.total+' من 100'))+' · '+(b.pass?'ناجح':'مش ناجح'):'لسه'}</span></div>`}).join('')}
  </div>
  ${h.map(function(x){return `<div class="card" style="margin-top:10px">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px">
      <b style="font-size:15px">${esc(x.id)}</b>
      <span class="pill ${x.pass?'gold':''}">${x.pass?'ناجح':'مش ناجح'}</span></div>
    <div class="rowline" style="margin-top:6px"><b>النتيجة</b><span>${esc(x.label||(x.total+' من 100'))}</span></div>
    <div class="rowline"><b>التاريخ</b><span>${esc(x.date)}</span></div>
  </div>`}).join('')}
  <button class="btn" style="margin-top:14px" onclick="exportExamsCsv()">${ic('download',16)} نزّل السجل كملف CSV</button>
  <button class="btn ghost" style="margin-top:10px" onclick="if(confirm('تمسح سجل الامتحانات؟')){S.gexH=[];save();render()}">امسح السجل</button>
  </div>`;
}
function contentHits(q,nq,limit){
  const out=[],pre=[];
  /* v7.4: ملاحظاتك جزء من البحث */
  const nm=S.notes||{}, wm=S.wn||{};
  Object.keys(nm).forEach(function(id){
    const t=String(nm[id]||'').trim();
    if(!t)return;
    if(norm(t).includes(nq)||t.includes(q)){
      const l=lesson(id);
      pre.push({id:id,step:0,t:'ملاحظة درس: '+(l?l.de:id),s:t.slice(0,70)+(t.length>70?'…':'')});
    }
  });
  if(Object.keys(wm).length){
    const idx={};
    allVocab().forEach(function(w){if(idx[w.de]===undefined)idx[w.de]=w});
    Object.keys(wm).forEach(function(de){
      const t=String(wm[de]||'').trim();
      if(!t)return;
      if(norm(t).includes(nq)||t.includes(q)){
        const v=idx[de];
        pre.push({id:v?v.lesson:(LESSONS[0]&&LESSONS[0].id),step:0,t:'ملاحظة على: '+de,s:t.slice(0,70)+(t.length>70?'…':'')+(v?' · '+v.level:'')});
      }
    });
  }
  for(let i=0;i<LESSONS.length;i++){
    const l=LESSONS[i];
    for(let v=0;v<l.vocab.length;v++){
      const w=l.vocab[v];
      if(norm(w[0]).includes(nq)||String(w[1]).includes(q)){
        out.push({id:l.id,step:0,t:w[0],s:w[1]+' · '+l.level});
      }
    }
    const g=l.grammar||{};
    if(norm(g.t||'').includes(nq)||String(g.b||'').includes(q)||norm(g.b||'').includes(nq)){
      out.push({id:l.id,step:1,t:g.t||l.de,s:'قواعد · '+l.level});
    }
    const dl=(l.dialog&&l.dialog.lines)||[];
    for(let d=0;d<dl.length;d++){
      const line=dl[d];
      const txt=(line[0]||'')+' '+(line[1]||'');
      if(norm(txt).includes(nq)||String(line[1]||'').includes(q)){
        out.push({id:l.id,step:2,t:line[0]||'',s:(line[1]||'')+' · حوار · '+l.level});
        break;
      }
    }
    if(out.length>=limit*3)break;
  }
  return pre.concat(out).slice(0,limit);
}
function goStep(id,step){if(!S.step)S.step={};S.step[id]=step;save();go('lesson',id)}
document.addEventListener('keydown',function(e){
  const t=e.target||{};
  if(t.tagName==='INPUT'||t.tagName==='TEXTAREA'||t.isContentEditable)return;
  const k=e.key;
  if(k>='1'&&k<='4'){
    const opts=document.querySelectorAll('#main .qopt');
    const el=opts[+k-1];
    if(el&&!el.disabled){el.click();e.preventDefault()}
    return;
  }
  if(k==='Enter'){
    const btns=[].slice.call(document.querySelectorAll('#main .btn'));
    const nx=btns.filter(function(b){return /بعده|بعدها|النتيجة|التالي/.test(b.textContent)})[0];
    if(nx){nx.click();e.preventDefault()}
  }
});

/* ---------- v7.0: مراجعة ٦٠ ثانية · ملاحظة لكل درس ---------- */
function srsMark(de,ok){
  const w=S.saved[de];
  if(!w)return;
  if(ok){
    w.box=Math.min(6,(w.box||1)+1);
    w.ok=(w.ok||0)+1;
    w.m=w.box>=5;
    const days=[1,1,3,7,16,35][Math.min(5,w.box-1)]||1;
    const d=new Date();d.setDate(d.getDate()+days);
    w.due=d.toISOString().slice(0,10);
  }else{
    w.box=1;w.lapses=(w.lapses||0)+1;w.m=false;w.due=today();
  }
  w.seen=(w.seen||0)+1;
  save();
}
let RT={on:false,done:false,left:60,i:0,right:0,wrong:0,list:[],int:null};
function rtStart(){
  let list=dueObjs();
  if(!list.length)list=savedWords();
  if(!list.length){toast('احفظ كلمات الأول من أي درس');return}
  shuffleArr(list);
  RT={on:true,done:false,left:60,i:0,right:0,wrong:0,list:list,int:null};
  if(RT.int)clearInterval(RT.int);
  RT.int=setInterval(function(){
    RT.left--;
    const el=$('#rtclock');if(el)el.textContent=RT.left;
    const bar=$('#rtbar');if(bar)bar.style.width=Math.max(0,RT.left/60*100)+'%';
    if(RT.left<=0)rtEnd();
  },1000);
  window.scrollTo(0,0);render();
}
function rtEnd(){
  if(RT.int){clearInterval(RT.int);RT.int=null}
  RT.on=false;RT.done=true;
  S.xp+=(RT.right||0)*2;save();
  window.scrollTo(0,0);render();
}
function rtMark(ok){
  const w=RT.list[RT.i];
  if(!w)return rtEnd();
  srsMark(w.de,ok);
  if(ok)RT.right++;else RT.wrong++;
  RT.i++;
  if(RT.i>=RT.list.length||RT.left<=0)return rtEnd();
  window.scrollTo(0,0);render();
}
function viewRt(){
  if(RT.done)return `<div class="wrap center" style="padding-top:26px">
    <div style="color:${RT.right>=Math.max(1,RT.right+RT.wrong)*0.7?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic('zap',50)}</div>
    <h2 style="margin:10px 0 2px">${RT.right} كلمة في ٦٠ ثانية</h2>
    <p class="small">عرفت ${RT.right} · مش عارف ${RT.wrong}. الكلمات اللي مش عارفها رجعت للصندوق الأول وهتيجي تاني النهارده.</p>
    <div class="actions" style="margin-top:14px">
      <button class="btn gold" onclick="rtStart()">${ic('refresh',15)} ٦٠ ثانية كمان</button>
      <button class="btn ghost" onclick="go('review')">المراجعة الكاملة</button>
    </div></div>`;
  if(!RT.on)return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">مراجعة ٦٠ ثانية</h2><p class="lsub">أسرع طريقة تلمّ فيها كلماتك</p></div></div>
    <div class="card tight" style="margin-top:12px"><p class="small">دقيقة واحدة، بطاقة ورا بطاقة: «عرفتها» أو «مش عارف». اللي تعرفه بيطلع صندوق، واللي تغلط فيه بيرجع تاني النهارده.</p></div>
    <div class="stats" style="margin-top:12px">
      <div class="statbox"><b>${dueObjs().length}</b><span>مستحقة</span></div>
      <div class="statbox"><b>${savedWords().length}</b><span>محفوظة</span></div>
      <div class="statbox"><b>60</b><span>ثانية</span></div>
    </div>
    <button class="btn gold" style="margin-top:14px;width:100%" onclick="rtStart()">${ic('zap',16)} ابدأ الدقيقة</button></div>`;
  const w=RT.list[RT.i];
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:14px 0 6px">
    <b style="font-size:15px">مراجعة ٦٠ ثانية</b>
    <span class="pill gold" id="rtclock">${RT.left}</span>
  </div>
  <div class="bar"><i id="rtbar" style="width:${Math.max(0,RT.left/60*100)}%"></i></div>
  <div class="flipcard" style="cursor:default">
    <div class="fcw" style="direction:ltr">${esc(w.de)}</div>
    <div class="fch">${RT.i+1} من ${RT.list.length}</div>
    <button class="speak" style="margin-top:10px" onclick="speak3('${esc(w.de)}')">${ic('speaker',16)}</button>
  </div>
  <div class="actions" style="margin-top:14px">
    <button class="btn ghost" onclick="rtMark(false)">مش عارف</button>
    <button class="btn gold" onclick="rtMark(true)">عرفتها</button>
  </div>
  <p class="small center" style="margin-top:10px">عرفت ${RT.right} · مش عارف ${RT.wrong}</p>
  </div>`;
}
let LN_ON=false;
function toggleNote(){LN_ON=!LN_ON;render()}
function setNote(id,v){if(!S.notes)S.notes={};S.notes[id]=v;save()}

/* ---------- router ---------- */
let route={v:'home',id:null};
function go(v,id){route={v,id};location.hash='#/'+v+(id?'/'+id:'');window.scrollTo(0,0);render()}
function parseHash(){
  const p=(location.hash||'#/home').replace(/^#\/?/,'').split('/');
  route={v:p[0]||'home',id:p[1]||null,step:p[2]!==undefined?+p[2]:null};
}
window.addEventListener('hashchange',()=>{parseHash();render()});

/* ---------- views ---------- */
function viewHome(){
  const nl=nextLesson();
  const done=totalDone(), all=LESSONS.length, p=pct(done,all);
  const w=wordOfDay();
  const lv=DATA.levels.find(x=>x.id===nl.level);
  return `<div class="wrap">
  <div class="hero">
    <div class="greet">Guten Tag</div>
    <div class="big">${done===all?'خلصت كل الدروس!':'كمّل من حيث وقفت'}</div>
    <div class="sub">${done===all?'مبروك، راجع بقى كل يوم عشان ماتنساش':'درسك الجاي: '+esc(nl.de)}</div>
    <div class="row">
      <div class="ring">${ring(p)}<b>${p}%</b></div>
      <div style="flex:1">
        <button class="btn" onclick="go('lesson','${nl.id}')">${done===all?'مراجعة درس':((S.step&&S.step[nl.id])?'كمّل الدرس':'ابدأ الدرس')}</button>
      </div>
    </div>
  </div>

  <button class="jsearch" onclick="go('jump')"><span>${ic('search',18)}</span><b>ابحث عن درس، كلمة، أو شاشة…</b></button>

  ${idStrip()}

  <div class="stats">
    <div class="statbox"><b>${S.xp}</b><span>نقطة XP</span></div>
    <div class="statbox"><b>${done}/${all}</b><span>دروس مكتملة</span></div>
    <div class="statbox"><b>${savedCount()}</b><span>كلمة محفوظة</span></div>
  </div>

  <div class="card tight" onclick="go('goal')" style="display:flex;align-items:center;gap:12px">
    <div style="color:var(--gold)">${ic('target',22)}</div>
    <div style="flex:1">
      <b style="font-size:14px">هدف اليوم</b>
      <p id="goaltxt">${goalMins()} من ${goal().min} دقيقة</p>
      <div class="bar" style="margin-top:8px"><i id="goalbar" style="width:${goalPct()}%"></i></div>
    </div>
    <div style="color:var(--muted)">›</div>
  </div>

  ${dueCount()?`<button class="btn gold" style="margin-bottom:10px;width:100%" onclick="go('rt')">${ic('zap',16)} مراجعة ٦٠ ثانية · ${dueCount()} كلمة مستنية</button>`:''}
  ${(function(){const tm=dueTomorrowList();return tm.length?`<button class="btn ghost" style="margin-bottom:10px;width:100%" onclick="startReviewList(dueTomorrowList(),'early')">${ic('refresh',16)} بكرة عندك ${tm.length} كلمة — راجعهم بدري</button>`:''})()}
  ${sotdCard()}

  <div class="card tight" onclick="go('myplan')" style="display:flex;align-items:center;gap:12px">
    <div style="color:var(--gold)">${ic('map',22)}</div>
    <div style="flex:1">
      <b style="font-size:14px">خطتي النهارده</b>
      <p>${myPlanDone()} من ${myPlanSteps().length} خطوات خلصتها</p>
    </div>
    <div style="color:var(--muted)">›</div>
  </div>

  <div class="card tight" onclick="go('review')" style="display:flex;align-items:center;gap:12px">
    <div style="color:var(--gold)">${ic('refresh',22)}</div>
    <div style="flex:1">
      <b style="font-size:14px">مراجعة النهارده</b>
      <p>${dueCount()?`${dueCount()} كلمة مستنية تراجعها`:'مفيش كلمات مستحقة — احفظ كلمات من الدروس'}</p>
    </div>
    <div style="color:var(--muted)">›</div>
  </div>

  <div class="card tight" onclick="go('reminder')" style="display:flex;align-items:center;gap:12px">
    <div style="color:var(--gold)">${ic('bell',22)}</div>
    <div style="flex:1">
      <b style="font-size:14px">تذكير يومي</b>
      <p>${rem().on?'كل يوم '+fmtTime(rem().time)+(doneToday()?' · ذاكرت النهارده ✓':' · لسه ماذاكرتش النهارده'):'مقفول — دوس تظبطه'}</p>
    </div>
    <div style="color:var(--muted)">›</div>
  </div>

  <div class="card tight" onclick="go('progress')" style="display:flex;align-items:center;gap:12px">
    <div style="color:var(--gold)">${ic('chart',22)}</div>
    <div style="flex:1">
      <b style="font-size:14px">تقدّمي لكل مستوى</b>
      <p>شريط لكل مستوى + شهادات الإتمام</p>
    </div>
    <div style="color:var(--muted)">›</div>
  </div>

  <div class="sectitle"><h2>كلمة اليوم</h2><span class="pill gold">${w.level}</span></div>
  <div class="vocab">
    <button class="speak" onclick="speak('${esc(w.de)}')">${ic('speaker',16)}</button>
    <div class="w"><b>${esc(w.de)}</b><span>${esc(w.ar)}</span>${w.note?`<em>${esc(w.note)}</em>`:''}</div>
    <button class="star ${S.saved[w.de]?'on':''}" onclick="toggleSave('${esc(w.de)}','${esc(w.ar)}','${esc(w.note||'')}')">★</button>
  </div>

  <div class="sectitle"><h2>مستواك</h2><a onclick="go('levels')">كل المستويات ›</a></div>
  <div class="lvl" onclick="go('level','${lv.id}')">
    <div class="badge">${lv.n}</div>
    <div class="info"><b>${lv.n} · ${esc(lv.t)}</b><span>${esc(lv.d)}</span>
      <div class="bar"><i style="width:${pct(levelDone(lv.id),byLevel(lv.id).length)}%"></i></div></div>
    <div class="go">›</div>
  </div>

  <div class="grid">
    <button class="tile" onclick="go('placement')"><span class="em">${ic('target',22)}</span><b>اختبار تحديد المستوى</b><span>22 سؤال</span></button>
    <button class="tile" onclick="go('verbs')"><span class="em">${ic('abc',22)}</span><b>مصرّف الأفعال</b><span>${DATA.verbs.length} فعل</span></button>
    <button class="tile" onclick="go('dict')"><span class="em">${ic('search',22)}</span><b>القاموس</b><span>${allVocab().length} كلمة</span></button>
    <button class="tile" onclick="go('grammar')"><span class="em">${ic('ruler',22)}</span><b>القواعد</b><span>${LESSONS.length}+ موضوع</span></button>
    <button class="tile" onclick="go('exams')"><span class="em">${ic('cap',22)}</span><b>الامتحانات</b><span>Goethe · telc · TestDaF</span></button>
    <button class="tile" onclick="go('plan')"><span class="em">${ic('map',22)}</span><b>خطة ٣٠ يوم</b><span>${planCount().done} من 30 يوم</span></button>
  </div>
    <p class="small center" style="margin:18px 0 8px">نسخة ${DATA.version} · ${DATA.lessons.length} درس · ${allVocab().length} كلمة</p>
  </div>`;
}
function ring(p){
  const r=32,c=2*Math.PI*r,off=c*(1-p/100);
  return `<svg width="74" height="74"><circle cx="37" cy="37" r="${r}" stroke="var(--card2)" stroke-width="7" fill="none"/>
  <circle cx="37" cy="37" r="${r}" stroke="url(#g)" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="${c}" stroke-dashoffset="${off}"/>
  <defs><linearGradient id="g"><stop offset="0" stop-color="#f2b705"/><stop offset="1" stop-color="#e03e3e"/></linearGradient></defs></svg>`;
}
function lvlLabel(x){return x==='WORK'?'مسار الشغل':x==='MED'?'مسار طبي':x==='GOV'?'مسار حكومي':x==='STU'?'مسار دراسة':x==='TRV'?'مسار سفر':x==='DAY'?'مسار يومي':x==='INS'?'مسار تأمين':x==='KID'?'مسار أطفال':x==='JOB'?'مسار مقابلات':x==='EXAM'?'مسار امتحان':x==='FIT'?'مسار صحة':x==='RES'?'مسار مطاعم':x==='CAR'?'مسار سيارات':x==='HOB'?'مسار هوايات':x==='ADV'?'مسار محادثة':x==='LAW'?'مسار قانون':x}
function viewLevels(){
  return `<div class="wrap">
  <h2 style="font-size:20px;margin:18px 0 4px">المستويات</h2>
  <p class="small">من الصفر (A1) لحد الإتقان (C2) — نفس تقسيم الإطار الأوروبي CEFR.</p>
  ${DATA.levels.map(l=>{
    const ls=byLevel(l.id),d=levelDone(l.id);
    const wc=ls.reduce(function(a,x){return a+x.vocab.length},0);
    const sv=savedInLevel(l.id);
    return `<div class="lvl ${d===ls.length?'done':''}" onclick="go('level','${l.id}')">
      <div class="badge">${l.n}</div>
      <div class="info"><b>${esc(l.t)}</b><span>${esc(l.d)}</span>
      <span style="font-size:11px">${wc} كلمة · ${sv} محفوظة · ${ls.length} درس</span>
      <div class="bar"><i style="width:${pct(d,ls.length)}%"></i></div></div>
      <div class="go">${d}/${ls.length}</div></div>`}).join('')}
  <p class="small center" style="margin-top:16px">التقديرات مقاربة، مش معادلة رسمية.</p>
  </div>`;
}
function viewLevel(id){
  const l=DATA.levels.find(x=>x.id===id);
  const ls=byLevel(id);
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('levels')">›</button>
    <div><h2 class="ltitle" style="font-size:18px">${l.n} · ${esc(l.t)}</h2>
    <p class="lsub">${esc(l.eq)}</p></div></div>
  <div class="card tight"><p>${esc(l.d)}</p></div>
  <div class="card tight">
    <div style="display:flex;justify-content:space-between;align-items:baseline">
      <b style="font-size:13px">تقدّمك في ${l.n}</b>
      <span class="small">${levelDone(id)} من ${ls.length} · ${pct(levelDone(id),ls.length)}%</span>
    </div>
    <div class="bar big" style="margin-top:9px"><i style="width:${pct(levelDone(id),ls.length)}%"></i></div>
    <div class="pgstats" style="margin-top:8px">
      <span>${ic('cap',13)} اختبارات: ${quizAvg(id)?quizAvg(id).avg+' من 5':'لسه'}</span>
      <span>${ic('star',13)} كلمات محفوظة: ${savedInLevel(id)}</span>
      <span>${ic('refresh',13)} مراجعة مستنية: ${dueInLevel(id)}</span>
    </div>
    ${levelComplete(id)?`<button class="btn sm gold" style="margin-top:10px" onclick="go('cert','${id}')">${ic('cap',14)} شهادة المستوى جاهزة</button>`:''}
  </div>
  <input class="inp" id="lvq" style="direction:rtl;text-align:start;margin:6px 0 10px" placeholder="دوّر على درس في ${l.n}…" value="${esc(lvq)}" oninput="lvq=this.value;qDeb(function(){renderLvList('${id}')})">
  <div id="lvlist">${lvRows(id)}</div>
  </div>`;
}

/* ---------- lesson player ---------- */
let L={step:0,id:null};
function viewLesson(id){
  if(L.id!==id){L={step:Math.min(5,(S.step&&S.step[id])||0),id:id};exState={}}
  if(route.step!==null&&route.step!==undefined&&!isNaN(route.step))L.step=Math.max(0,Math.min(5,route.step));
  const l=lesson(id);if(!l)return `<div class="wrap"><p>الدرس مش موجود</p></div>`;
  const steps=['مفردات','قواعد','حوار','استماع','تمارين','اختبار'];
  let body='';
  if(L.step===0)body=stepVocab(l);
  else if(L.step===1)body=stepGrammar(l);
  else if(L.step===2)body=stepDialog(l);
  else if(L.step===3)body=stepListen(l);
  else if(L.step===4)body=stepEx(l);
  else body=stepQuiz(l);
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('level','${l.level}')">›</button>
    <div><p class="lsub">${lvlLabel(l.level)} · درس ${l.n}</p><h2 class="ltitle">${esc(l.de)}</h2></div>
    <button class="iconbtn" onclick="toggleNote()" title="ملاحظة على الدرس">${ic('pen',18)}</button></div>
  ${LN_ON||(S.notes&&S.notes[l.id])?`<div class="card tight" style="margin-top:10px">
    <b style="font-size:13px">ملاحظتي على الدرس</b>
    <textarea class="inp" style="margin-top:8px;min-height:76px;resize:vertical" placeholder="اكتب أي حاجة عايز تفتكرها من الدرس…" oninput="setNote('${l.id}',this.value)">${esc((S.notes&&S.notes[l.id])||'')}</textarea>
  </div>`:''}
  <div class="steps">${steps.map((s,i)=>`<i class="${i<=L.step?'on':''}"></i>`).join('')}</div>
  ${body}
  <div class="actions" style="margin-top:12px">
    ${(()=>{const i=LESSONS.findIndex(x=>x.id===l.id);const pv=i>0?LESSONS[i-1]:null,nx=i>=0&&i<LESSONS.length-1?LESSONS[i+1]:null;return (pv?`<button class="btn ghost" onclick="go('lesson','${pv.id}')">‹ الدرس السابق</button>`:'')+(nx?`<button class="btn ghost" onclick="go('lesson','${nx.id}')">الدرس اللي بعده ›</button>`:'')})()}
  </div>
  ${L.step<5?`<button class="btn ghost" style="margin-top:14px" onclick="wrStart('${l.id}')">${ic('pen',16)} تمرين كتابة · 5 جمل${wrBest(l.id)!==null?' · أحسن نتيجة '+wrBest(l.id)+'/5':''}</button>`:''}
  </div>`;
}
function stepVocab(l){
  return `<p class="small">${esc(l.ar)} — ${fmt(l.goal)}</p>
  <button class="btn gold" style="margin:10px 0 4px" onclick="speakStart('${l.id}')">${ic('speaker',16)} تدريب النطق · سجّل وقارن</button>
  ${l.vocab.map(v=>`<div class="vocab">
    <button class="speak" onclick="speak('${esc(v[0])}')">${ic('speaker',16)}</button>
    <button class="speak x3" title="اسمعها ٣ مرات" onclick="speak3('${esc(v[0])}')">×3</button>
    <div class="w"><b>${esc(v[0])}</b><span>${esc(v[1])}</span>${v[2]?`<em>${esc(v[2])}</em>`:''}</div>
    <button class="star ${S.saved[v[0]]?'on':''}" onclick="toggleSave('${esc(v[0])}','${esc(v[1])}','${esc(v[2]||'')}','${l.id}')">★</button>
  </div>`).join('')}
  <button class="btn ghost" style="margin-top:10px;width:100%" onclick="saveAllLesson('${l.id}')">${ic('star',16)} احفظ كل كلمات الدرس في المراجعة</button>
  ${lessonSavedKeys(l.id).length?`<button class="btn" style="margin-top:8px;width:100%" onclick="rvLesson('${l.id}')">${ic('refresh',16)} راجع كلمات الدرس (${lessonSavedKeys(l.id).length})</button>`:''}
  <div class="actions">
    <button class="btn ghost" onclick="speakAll(${JSON.stringify(l.vocab.map(v=>v[0])).replace(/"/g,'&quot;')})">${ic('speaker',16)} اسمع الكل</button>
    <button class="btn" onclick="nextStep()">التالي: القواعد</button>
  </div>`;
}
function speakAll(arr){arr.forEach((w,i)=>setTimeout(()=>speak(w),i*1500))}
function stepGrammar(l){
  const g=l.grammar;
  return `<div class="card gram"><b class="gt">${esc(g.t)}</b><p>${fmt(g.b)}</p>
    ${g.table?`<table><tr>${g.table.h.map(h=>`<th>${esc(h)}</th>`).join('')}</tr>
      ${g.table.r.map(r=>`<tr>${r.map(c=>`<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table>`:''}
  </div>
  <div class="actions">
    <button class="btn ghost" onclick="prevStep()">رجوع</button>
    <button class="btn" onclick="nextStep()">التالي: الحوار</button>
  </div>`;
}
function stepDialog(l){
  return `<div class="card tight" style="display:flex;align-items:center;justify-content:space-between">
    <b style="font-size:14px">${esc(l.dialog.t)}</b>
    <button class="btn sm gold" onclick='playDialog(${JSON.stringify(l.dialog.lines.map(x=>x[1])).replace(/"/g,"&quot;")})'>▶ اسمع الحوار</button>
  </div>
  <div class="dlg">${l.dialog.lines.map((x,xi)=>`<div class="line">
    <div class="who">${esc(x[0])}<button class="star ${ssHas(x[1])?'on':''}" title="احفط الجملة" onclick="ssToggleAt('${l.id}',${xi})">★</button></div>
    <div class="de" onclick="speak('${esc(x[1])}')">${esc(x[1])} ${ic('speaker',14)}</div>
    <div class="ar">${fmt(x[2])}</div></div>`).join('')}</div>
  ${speedRow()}
  <button class="btn gold" style="margin-top:10px" onclick="dlgStart('${l.id}')">${ic('speaker',16)} حوار تفاعلي · اختار ردك${dlgBest(l.id)!==null?' · أحسن '+dlgBest(l.id)+'/5':''}</button>
  <div class="actions">
    <button class="btn ghost" onclick="prevStep()">رجوع</button>
    <button class="btn" onclick="nextStep()">التالي: الاستماع</button>
  </div>`;
}
function playDialog(lines){lines.forEach((t,i)=>setTimeout(()=>speak(t),i*2600))}

/* ---------- listening step (v1.1) ---------- */
let lst={};
function listenState(l){
  if(!lst[l.id]){
    const lines=l.dialog.lines;
    const n=lines.length;
    const idx=[0,Math.min(2,n-1),Math.min(4,n-1)].filter((v,i,a)=>a.indexOf(v)===i);
    const shuffled=idx.slice().sort((a,b)=>((a*3+1)%7)-((b*3+1)%7));
    const li=n>1?1:0;
    const raw=lines[li][1].replace(/[.,!?]+$/,'');
    const words=raw.split(' ');
    const bi=Math.max(1,Math.min(words.length-1,Math.floor(words.length/2)));
    const blank=words[bi].replace(/[.,!?]/g,'');
    const masked=words.map((w,k)=>k===bi?'___':w).join(' ')+'.';
    lst[l.id]={idx,shuffled,li,blank,masked,built:[],okA:false,chkA:false,okB:false,chkB:false,val:''};
  }
  return lst[l.id];
}
function speedRow(){
  const opts=[[0.7,'بطيء'],[0.85,'متوسط'],[1,'عادي'],[1.15,'سريع']];
  const cur=S.rate||0.92;
  return `<div class="card tight"><div class="small" style="margin-bottom:8px">سرعة الصوت</div>
  <div class="chips">${opts.map(([v,t])=>`<button class="chip ${Math.abs(cur-v)<0.04?'sel':''}" onclick="setRate(${v})">${t}</button>`).join('')}</div></div>`;
}
function setRate(v){S.rate=v;save();toast('سرعة الصوت '+Math.round(v*100)+'%');render()}
function lstAdd(i){const st=lst[L.id];if(!st)return;if(st.built.includes(i))return;st.built.push(i);st.chkA=false;render()}
function lstUn(j){const st=lst[L.id];if(!st)return;st.built.splice(j,1);st.chkA=false;render()}
function lstCheck(){
  const st=lst[L.id];if(!st)return;
  st.okA=st.built.length===st.idx.length&&st.built.every((v,k)=>v===st.idx[k]);
  st.chkA=true;if(st.okA)S.xp+=4;save();render();
}
function lstCheckB(){
  const st=lst[L.id];if(!st)return;
  const el=$('#lb');if(el)st.val=el.value;
  st.okB=(st.val||'').trim().toLowerCase().replace(/[.,!?]/g,'')===st.blank.toLowerCase();
  st.chkB=true;if(st.okB)S.xp+=4;save();render();
}
function stepListen(l){
  const st=listenState(l);
  const lines=l.dialog.lines;
  const say=JSON.stringify(lines.map(x=>x[1])).replace(/"/g,'&quot;');
  return `<div class="card tight">
    <b style="font-size:14px">استماع مطوّل: ${esc(l.dialog.t)}</b>
    <p class="small" style="margin:6px 0 10px">اسمع الحوار كامل من غير ما تقرا، وبعدين جاوب على السؤالين.</p>
    <button class="btn gold" onclick='playDialog(${say})'>▶ اسمع الحوار كامل</button>
  </div>
  ${speedRow()}
  <div class="ex">
    <div class="q">١. رتّب الأسطر بالترتيب اللي سمعته:</div>
    <div class="build">${st.built.map((i,j)=>`<button class="chip" onclick="lstUn(${j})">${esc(lines[i][1])}</button>`).join('')}</div>
    <div class="chips">${st.shuffled.map(i=>`<button class="chip ${st.built.includes(i)?'used':''}" onclick="lstAdd(${i})">${esc(lines[i][1])}</button>`).join('')}</div>
    ${st.chkA?`<div class="fb ${st.okA?'ok':'bad'}">${st.okA?'✓ ترتيب صح':'✗ الترتيب الصح: '+st.idx.map(i=>esc(lines[i][1])).join(' ← ')}</div>`:''}
    ${st.chkA?'':`<div class="actions"><button class="btn ghost sm" onclick="lstCheck()">تحقّق</button></div>`}
  </div>
  <div class="ex">
    <div class="q">٢. اسمع السطر ده واكتب الكلمة الناقصة:<span class="de">${esc(st.masked)}</span></div>
    <button class="btn ghost sm" onclick="speak('${esc(lines[st.li][1])}')">${ic('speaker',16)} اسمع السطر</button>
    <input class="inp" style="margin-top:8px" id="lb" value="${esc(st.val||'')}" placeholder="الكلمة الناقصة" oninput="lst[L.id].val=this.value">
    ${st.chkB?`<div class="fb ${st.okB?'ok':'bad'}">${st.okB?'✓ صح':'✗ الصح: '+esc(st.blank)}</div>`:''}
    ${st.chkB?'':`<div class="actions"><button class="btn ghost sm" onclick="lstCheckB()">تحقّق</button></div>`}
  </div>
  <div class="actions">
    <button class="btn ghost" onclick="prevStep()">رجوع</button>
    <button class="btn" onclick="nextStep()">التالي: التمارين</button>
  </div>`;
}

function stepEx(l){
  return `${l.ex.map((e,i)=>exHtml(e,i)).join('')}
  <div class="card tight center">
    <b style="font-size:14px">جملة النطق</b>
    <p style="direction:ltr;font-size:15px;color:var(--ink);margin:6px 0">${esc(l.speak)}</p>
    <button class="btn gold sm" onclick="speak('${esc(l.speak)}',0.8)">${ic('speaker',16)} اسمعها وكررها</button>
  </div>
  <div class="actions">
    <button class="btn ghost" onclick="prevStep()">رجوع</button>
    <button class="btn" onclick="nextStep()">التالي: الاختبار ›</button>
  </div>`;
}
let exState={};
function exHtml(e,i){
  const st=exState[i]||{};
  let inner='',prompt='';
  if(e.k==='mcq'){
    prompt=`<div class="q">${i+1}. ${esc(e.q)}</div>`;
    inner=`<div class="opts">${e.o.map((o,j)=>{
      let c='opt';if(st.sel===j)c+=' sel';
      if(st.checked){if(j===e.a)c+=' right';else if(st.sel===j)c+=' wrong'}
      return `<button class="${c}" onclick="pick(${i},${j},${e.a})">${esc(o)}</button>`}).join('')}</div>`;
  }else if(e.k==='fill'){
    prompt=`<div class="q">${i+1}. اكمل الفراغ:<span class="de">${esc(e.q)}</span>${e.hint?`<span class="small">تلميح: ${esc(e.hint)}</span>`:''}</div>`;
    inner=`<input class="inp" id="in${i}" value="${esc(st.val||'')}" placeholder="اكتب الإجابة" oninput="exState[${i}]={...(exState[${i}]||{}),val:this.value}">`;
  }else if(e.k==='order'){
    prompt=`<div class="q">${i+1}. ${esc(e.q)}</div>`;
    inner=`<div class="build" id="bd${i}">${(st.built||[]).map((w,j)=>`<button class="chip" onclick="unbuild(${i},${j})">${esc(w)}</button>`).join('')}</div>
    <div class="chips">${e.w.map((w,j)=>`<button class="chip ${(st.used||[]).includes(j)?'used':''}" onclick="build(${i},${j},'${esc(w)}')">${esc(w)}</button>`).join('')}</div>`;
  }else{
    prompt=`<div class="q">${i+1}. ${esc(e.q)}</div>`;
    inner=`<button class="btn ghost sm" onclick="speak('${esc(e.a)}',0.85)">${ic('speaker',16)} اسمع</button>
    <input class="inp" style="margin-top:8px" id="in${i}" value="${esc(st.val||'')}" placeholder="اكتب اللي سمعته" oninput="exState[${i}]={...(exState[${i}]||{}),val:this.value}">`;
  }
  const fb=st.checked?`<div class="fb ${st.ok?'ok':'bad'}">${st.ok?'✓ صح':'✗ الصح: '+esc(e.a)}</div>`:'';
  return `<div class="ex">${prompt}${inner}${fb}
    <div class="actions">${st.checked?'':`<button class="btn ghost sm" onclick="checkEx(${i})">تحقّق</button>`}</div>
  </div>`;
}
function pick(i,j,a){
  exState[i]={sel:j,checked:true,ok:j===a};
  if(j===a)S.xp+=2;save();render();
}
function build(i,j,w){
  const st=exState[i]||{};st.built=[...(st.built||[]),w];st.used=[...(st.used||[]),j];st.checked=false;exState[i]=st;render();
}
function unbuild(i,j){
  const st=exState[i];st.built.splice(j,1);st.checked=false;exState[i]=st;render();
}
function checkEx(i){
  const l=lesson(L.id),e=l.ex[i],st=exState[i]||{};
  let ok=false;
  if(e.k==='fill'){const v=($('#in'+i)?.value||st.val||'').trim();st.val=v;ok=v.toLowerCase()===e.a.toLowerCase()}
  else if(e.k==='order'){ok=(st.built||[]).join(' ')===e.a}
  else if(e.k==='listen'){const v=($('#in'+i)?.value||st.val||'').trim().replace(/[.,!?]/g,'').toLowerCase();st.val=v;ok=v===e.a.replace(/[.,!?]/g,'').toLowerCase()}
  st.checked=true;st.ok=ok;exState[i]=st;if(ok)S.xp+=3;save();render();
}
function nextStep(){L.step=Math.min(5,L.step+1);route.step=null;if(L.id){S.step[L.id]=L.step;save()}window.scrollTo(0,0);render()}
function prevStep(){L.step=Math.max(0,L.step-1);route.step=null;if(L.id){S.step[L.id]=L.step;save()}window.scrollTo(0,0);render()}
function finishLesson(id){
  const first=!S.done[id];
  S.done[id]=true;
  if(!S.doneAt)S.doneAt={};
  if(!S.doneAt[id])S.doneAt[id]=today();
  S.lastStudy=today();
  if(first)logInc('l');
  if(first)S.xp+=25;
  const t=today();
  if(S.lastDay!==t){
    const y=new Date(Date.now()-864e5).toISOString().slice(0,10);
    S.streak=(S.lastDay===y?S.streak:0)+1;S.lastDay=t;
  }
  save();
  const l=lesson(id);
  const idx=LIDS.indexOf(l.level);
  const nxt=LESSONS[LESSONS.indexOf(l)+1];
  render();
  toast(first?'✓ اتحفظ الدرس +25 XP':'الدرس محفوظ');
  setTimeout(()=>{
    $('#main').innerHTML=`<div class="wrap center" style="padding-top:40px">
      <div style="color:var(--ok);display:flex;justify-content:center">${ic('check',56)}</div>
      <h2 style="margin:10px 0 4px">Sehr gut!</h2>
      <p class="small">خلصت درس «${esc(l.de)}»</p>
      <div class="stats" style="margin-top:18px">
        <div class="statbox"><b>${S.xp}</b><span>XP</span></div>
        <div class="statbox"><b>${S.streak}</b><span>يوم متواصل</span></div>
        <div class="statbox"><b>${totalDone()}/${LESSONS.length}</b><span>دروس</span></div>
      </div>
      ${nxt?`<button class="btn" style="margin-top:16px" onclick="go('lesson','${nxt.id}')">الدرس الجاي: ${esc(nxt.de)}</button>`:''}
      <button class="btn ghost" style="margin-top:8px" onclick="go('home')">الرئيسية</button>
    </div>`;
  },60);
}

/* ---------- saved words / spaced repetition (v1.3) ---------- */
const BOXES=[
  {n:1,days:0, t:'نفس اليوم', hint:'ترجع تاني النهارده'},
  {n:2,days:1, t:'يوم واحد',  hint:'ترجع بكره'},
  {n:3,days:3, t:'3 أيام',    hint:'ترجع بعد 3 أيام'},
  {n:4,days:7, t:'أسبوع',     hint:'ترجع بعد أسبوع'},
  {n:5,days:16,t:'16 يوم',    hint:'ترجع بعد 16 يوم'},
  {n:6,days:35,t:'35 يوم',    hint:'ترجع بعد 35 يوم'}
];
const MASTER_DAYS=90;
function dayAdd(n){const d=new Date();d.setHours(12,0,0,0);d.setDate(d.getDate()+n);return d.toISOString().slice(0,10)}
function daysLeft(due){
  if(!due)return 0;
  const a=new Date(due+'T12:00:00').getTime(), b=new Date(today()+'T12:00:00').getTime();
  return Math.round((a-b)/864e5);
}
function normW(w){
  w=w||{};
  return {ar:w.ar||'',note:w.note||'',box:Math.min(Math.max(w.box||1,1),6),due:w.due||today(),
    seen:w.seen||0,ok:w.ok||0,lapses:w.lapses||0,m:!!w.m};
}
function dueList(){const t=today();return Object.keys(S.saved).filter(k=>{const w=normW(S.saved[k]);return !w.due||w.due<=t})}
function masteredCount(){return Object.keys(S.saved).filter(k=>normW(S.saved[k]).m).length}
function reviewAcc(){
  let ok=0,seen=0;
  Object.keys(S.saved).forEach(k=>{const w=normW(S.saved[k]);ok+=w.ok;seen+=w.seen});
  return seen?Math.round(ok*100/seen):0;
}
function dueText(w){
  const n=daysLeft(w.due);
  if(w.m)return 'متقنة · بعد '+n+' يوم';
  if(n<=0)return 'مستحقة النهارده';
  if(n===1)return 'بكرة';
  return 'بعد '+n+' يوم';
}
function boxDots(w){
  let h='';
  for(let i=1;i<=6;i++)h+='<i class="bd'+(i<=w.box?' on':'')+'"></i>';
  return '<span class="dots">'+h+'</span>';
}
function shuffleArr(a){
  for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));const t=a[i];a[i]=a[j];a[j]=t}
  return a;
}
function toggleSave(de,ar,note,lid){
  if(S.saved[de]){delete S.saved[de];toast('اتشالت من المحفوظات')}
  else{S.saved[de]={ar,note,lesson:lid||'',box:1,due:today(),seen:0,ok:0,lapses:0,m:false};logInc('w');toast('اتحفظت في المراجعة ★')}
  save();render();
}
let RV={mode:null,queue:[],i:0,ok:0,no:0,flip:false,end:false};
function masteredList(){return Object.keys(S.saved||{}).filter(function(k){return normW(S.saved[k]).m})}
function rvMastered(){
  const ks=masteredList();
  if(!ks.length){toast('مفيش كلمات متقنة لحد دلوقتي');return}
  startReviewList(ks,'mastered');
}

function startReview(mode){
  const pool=(mode==='all'?Object.keys(S.saved):dueList()).slice();
  if(!pool.length){toast('مفيش كلمات للمراجعة');return}
  RV={mode:mode,queue:shuffleArr(pool),i:0,ok:0,no:0,flip:false,end:false};
  if(route.v!=='review'){go('review');return}
  window.scrollTo(0,0);render();
}
function endReview(){
  rvLogPush();
  RV={mode:null,queue:[],i:0,ok:0,no:0,flip:false,end:false};
  if(route.v!=='review'){go('review');return}
  window.scrollTo(0,0);render();
}
function rvFlip(){RV.flip=true;render()}
function rvSpeak(){const k=RV.queue[RV.i];if(k)speak(k)}
function rvDel(k){
  if(typeof k==='number')k=Object.keys(S.saved)[k];
  if(k&&S.saved[k]){delete S.saved[k];save();toast('اتشالت من المحفوظات');render()}
}
function rvGrade(ok){
  const k=RV.queue[RV.i];
  if(!k||!S.saved[k])return;
  const w=normW(S.saved[k]);
  w.seen++; if(ok)w.ok++; else w.lapses++;
  if(ok){
    if(w.box>=6){w.box=6;w.m=true;w.due=dayAdd(MASTER_DAYS)}
    else{w.box++;w.due=dayAdd(BOXES[w.box-1].days)}
  }else{w.box=1;w.m=false;w.due=dayAdd(0)}
  S.saved[k]=w;
  if(ok){RV.ok++;S.xp+=2}else{RV.no++}
  S.lastStudy=today();
  logInc('r');
  RV.i++;RV.flip=false;
  save();
  if(RV.i>=RV.queue.length){RV.end=true;rvLogPush()}
  window.scrollTo(0,0);render();
}
function dueTomorrowList(){
  const t=dayAdd(1);
  return Object.keys(S.saved||{}).filter(function(k){
    const w=normW(S.saved[k]);
    return !w.m&&w.due===t;
  });
}
function startReviewList(list,mode){
  if(!list||!list.length){toast('مفيش كلمات في القائمة');return}
  RV={mode:mode||'early',queue:shuffleArr(list.slice()),i:0,ok:0,no:0,flip:false,end:false};
  if(route.v!=='review'){go('review');return}
  window.scrollTo(0,0);render();
}
function viewSession(){
  if(RV.end){
    const tot=RV.ok+RV.no,acc=tot?Math.round(RV.ok*100/tot):0;
    const rest=dueList().length;
    return `<div class="wrap">
    <h2 style="font-size:20px;margin:18px 0 6px">خلصت الجلسة</h2>
    <div class="card center">
      <div style="color:var(--gold);display:grid;place-items:center;margin-bottom:4px">${ic('check',34)}</div>
      <b style="font-size:18px">${RV.ok} صح · ${RV.no} غلط</b>
      <p class="small" style="margin-top:4px">دقة ${acc}% في ${tot} كلمة</p>
      <div class="bar" style="margin-top:12px"><i style="width:${acc}%"></i></div>
    </div>
    <div class="card tight">
      <div class="rowline"><b>مستحقة النهارده</b><span>${rest} كلمة</span></div>
      <div class="rowline"><b>كلمات متقنة</b><span>${masteredCount()}</span></div>
      <div class="rowline"><b>نقاط XP</b><span>${S.xp}</span></div>
    </div>
    ${rest?`<button class="btn gold" style="margin-top:12px" onclick="startReview('due')">كمّل الباقي · ${rest} كلمة</button>`:''}
    <button class="btn ghost" style="margin-top:10px" onclick="endReview()">رجوع للمراجعة</button>
    </div>`;
  }
  const k=RV.queue[RV.i];
  const w=normW(S.saved[k]||{});
  const box=BOXES[w.box-1];
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <b style="font-size:15px">${RV.mode==='all'?'تدريب حر':RV.mode==='early'?'مراجعة بدري':RV.mode==='lesson'?'كلمات الدرس':RV.mode==='dict'?'غلطات الإملاء':RV.mode==='mastered'?'كلمات متقنة':'مراجعة النهارده'}</b>
    <span class="pill">${RV.i+1} من ${RV.queue.length}</span>
  </div>
  <div class="bar"><i style="width:${pct(RV.i,RV.queue.length)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <div class="small center">${boxDots(w)} صندوق ${w.box} · ${box.t}</div>
    ${(function(){
      const vw=vocabIndex()[k];
      if(!vw)return '';
      const ls=lesson(vw.lesson);
      return `<div class="small center" style="margin-top:4px">${vw.level}${ls?' · '+esc(ls.de):''}</div>`;
    })()}
    <div class="big center" style="margin:16px 0 6px;direction:ltr">${esc(k)}</div>
    <div class="center" style="min-height:46px;padding:4px 0">
      ${RV.flip
        ?`<div style="font-size:19px;font-weight:700">${esc(w.ar)}</div>${w.note?`<div class="small" style="margin-top:4px">${fmt(w.note)}</div>`:''}${wnGet(k)?`<div style="margin-top:6px;color:var(--gold);font-size:13px;unicode-bidi:plaintext">✎ ${esc(wnGet(k))}</div>`:''}
        ${(function(){const c=ctxFor(k);if(!c)return '';return `<div style="margin-top:8px;padding-top:8px;border-top:1px solid var(--line)"><div class="small">في جملة من الدروس</div><div style="direction:ltr;text-align:start;font-size:13.5px;margin-top:3px">${esc(c.de)}</div><div class="small" style="margin-top:2px">${esc(c.ar)}</div></div>`})()}`
        :`<div class="small">${box.hint} · فكر الأول بعدين اعرض الإجابة</div>`}
    </div>
    <div class="actions" style="margin-top:10px">
      <button class="btn ghost" onclick="rvSpeak()">${ic('speaker',16)} اسمع</button>
      ${RV.flip?'':`<button class="btn gold" onclick="rvFlip()">${ic('eye',16)} اعرض المعنى</button>`}
    </div>
    ${RV.flip
      ?`<div class="actions" style="margin-top:8px">
        <button class="btn ghost" onclick="rvGrade(false)">مش فاكرها</button>
        <button class="btn" onclick="rvGrade(true)">عرفتها ✓</button></div>`
      :''}
  </div>
  <button class="btn ghost" style="margin-top:10px" onclick="endReview()">إنهاء الجلسة</button>
  </div>`;
}
function viewReview(){
  if(RV.mode)return viewSession();
  const due=dueList(), keys=Object.keys(S.saved), m=masteredCount();
  const dist=BOXES.map(b=>({n:b.n,t:b.t,hint:b.hint,
    c:keys.filter(k=>{const w=normW(S.saved[k]);return !w.m&&w.box===b.n}).length}));
  const maxc=Math.max(1,...dist.map(d=>d.c));
  return `<div class="wrap">
  <h2 style="font-size:20px;margin:18px 0 4px">المراجعة المتباعدة</h2>
  <p class="small">6 صناديق. كل مرة تعرف الكلمة، تطلع صندوق وتيجي بعد مدة أطول. تغلط، ترجع للصندوق الأول وتيجي تاني النهارده.</p>
  <div class="stats" style="margin-top:12px">
    <div class="statbox"><b>${due.length}</b><span>مستحقة النهارده</span></div>
    <div class="statbox"><b>${keys.length}</b><span>كلمة محفوظة</span></div>
    <div class="statbox"><b>${m}</b><span>كلمة متقنة</span></div>
  </div>
  ${due.length
    ?`<button class="btn gold" style="margin-top:12px" onclick="startReview('due')">${ic('refresh',18)} ابدأ مراجعة النهارده · ${due.length} كلمة</button>`
    :`<div class="flash">${keys.length?'مفيش كلمات مستحقة النهارده. أقرب موعد بكره — أو ابدأ تدريب حر دلوقتي.':'لسه ماحفظتش كلمات. دوس ★ على أي كلمة في أي درس وهيخش نظام المراجعة.'}</div>`}
  ${keys.length?`<button class="btn ghost" style="margin-top:10px" onclick="startReview('all')">${ic('refresh',16)} راجع كل الكلمات (${keys.length})</button>`:''}
  ${m?`<button class="btn ghost" style="margin-top:10px" onclick="rvMastered()">${ic('star',16)} راجع المتقنة (${m})</button>`:''}
  ${(function(){
    const tm=dueTomorrowList();
    if(!tm.length)return '';
    return `<div class="card tight" style="margin-top:10px">
      <div style="display:flex;align-items:flex-start;gap:10px">
        <div style="color:var(--gold)">${ic('refresh',20)}</div>
        <div style="flex:1;min-width:0"><b style="font-size:13.5px">بكرة: ${tm.length} كلمة مستحقة</b>
          <p class="small" style="margin-top:3px">${tm.slice(0,4).map(function(x){return esc(x)}).join(' · ')}${tm.length>4?' …':''}</p></div>
      </div>
      <button class="btn ghost" style="margin-top:10px" onclick="startReviewList(dueTomorrowList(),'early')">راجعهم بدري</button>
    </div>`;
  })()}
  ${reviewExtra()}

  <div class="sectitle"><h2>الصناديق الستة</h2><span class="pill">دقة عامة ${reviewAcc()}%</span></div>
  <div class="card tight">
    ${dist.map(d=>`<div style="display:flex;align-items:center;gap:9px;padding:7px 0">
      <span class="pill" style="min-width:26px;justify-content:center">${d.n}</span>
      <div style="flex:1;min-width:0">
        <div style="display:flex;justify-content:space-between;gap:8px"><b style="font-size:12.5px">${d.t}</b><span class="small">${d.c} كلمة</span></div>
        <div class="bar" style="margin-top:5px"><i style="width:${pct(d.c,maxc)}%"></i></div>
      </div></div>`).join('')}
    <div class="rowline" style="margin-top:4px"><b>متقنة بعد الصندوق 6</b><span>${m} كلمة · كل ${MASTER_DAYS} يوم</span></div>
  </div>

  ${keys.length?`<div class="sectitle"><h2>قاموسي (${keys.length})</h2><a onclick="go('dict')">بحث ›</a></div>
    <div class="chips" style="margin-bottom:2px">
      <button class="chip ${RV_SORT==='recent'?'sel':''}" onclick="rvSort('recent')">ترتيب الإضافة</button>
      <button class="chip ${RV_SORT==='hard'?'sel':''}" onclick="rvSort('hard')">الأصعب الأول</button>
    </div>
    ${rvDictKeys().map(function(k){const w=normW(S.saved[k]);return `<div class="vocab">
      <button class="speak" onclick="speak('${esc(k)}')">${ic('speaker',16)}</button>
      <div class="w"><b>${esc(k)}</b><span>${esc(w.ar)}</span><em>${boxDots(w)} ${w.m?'متقنة':dueText(w)} · صح ${w.ok}/${w.seen}${w.lapses?' · غلط '+w.lapses:''}</em>${wnGet(k)?`<em class="wnline">✎ ${esc(wnGet(k))}</em>`:''}</div>
      ${wnBtn(k)}
      <button class="star on" onclick="rvDel('${esc(k)}')">★</button></div>${wnEditor(k)}`}).join('')}`:''}
  </div>`;
}

/* ---------- grammar ---------- */
const CORE=[
 {t:"الحالات الأربع (Kasus)",b:"الألماني بيغيّر شكل الأسماء والأدوات حسب وظيفتها: الفاعل Nominativ، المفعول المباشر Akkusativ، المفعول غير المباشر Dativ، والملكية Genitiv.",
  table:{h:["الحالة","السؤال","مثال"],r:[["Nominativ","wer؟ (مين)","Der Mann kommt."],["Akkusativ","wen؟ (مين، مفعول)","Ich sehe den Mann."],["Dativ","wem؟ (لمين)","Ich helfe dem Mann."],["Genitiv","wessen؟ (بتاع مين)","Das Auto des Mannes."]]}},
 {t:"أدوات التعريف والتنكير",b:"der/die/das للمعرفة، وein/eine للنكرة. في الجمع مفيش أداة نكرة، وبنستخدم keine للنفي.",
  table:{h:["","مذكر","مؤنث","محايد","جمع"],r:[["Nominativ","der / ein","die / eine","das / ein","die / —"],["Akkusativ","den / einen","die / eine","das / ein","die / —"],["Dativ","dem / einem","der / einer","dem / einem","den / —"]]}},
 {t:"الضمائر الشخصية",b:"في Dativ وAkkusativ الضمائر بتتغير، ومهم تحفظها لأنها بتيجي كتير.",
  table:{h:["Nominativ","Akkusativ","Dativ"],r:[["ich","mich","mir"],["du","dich","dir"],["er / sie / es","ihn / sie / es","ihm / ihr / ihm"],["wir","uns","uns"],["ihr","euch","euch"],["sie / Sie","sie / Sie","ihnen / Ihnen"]]}},
 {t:"ترتيب الجملة",b:"القاعدة الذهبية: الفعل في المكان التاني في الجملة الخبرية. لو بدأت بظرف زمان أو مكان، الفاعل بييجي بعده والفعل يفضل تاني. وفي السؤال بنعم/لا الفعل بييجي الأول.",
  table:{h:["النوع","المثال"],r:[["خبرية","Ich fahre heute nach Berlin."],["بدأت بزمن","Heute fahre ich nach Berlin."],["سؤال نعم/لا","Fährst du heute nach Berlin?"],["سؤال بأداة","Wann fährst du nach Berlin?"],["ثانوية","…, weil ich heute nach Berlin fahre."]]}},
 {t:"حروف الجر",b:"كل حرف جر ليه حالة ثابتة، ومجموعة الـ Wechsel بتاخد Dativ للمكان وAkkusativ للحركة.",
  table:{h:["النوع","الحروف"],r:[["Akkusativ","durch, für, gegen, ohne, um"],["Dativ","aus, bei, mit, nach, seit, von, zu"],["Genitiv","wegen, trotz, während, statt"],["Wechsel","in, an, auf, über, unter, vor, hinter, neben, zwischen"]]}},
 {t:"الأزمنة",b:"في الكلام بنستخدم Perfekt للماضي، وPräteritum في الكتابة (ما عدا war/hatte اللي بنقولهم في الكلام كتير). والمستقبل بـ werden + المصدر.",
  table:{h:["الزمن","الصيغة","مثال"],r:[["Präsens","الفعل","Ich arbeite."],["Perfekt","haben/sein + P II","Ich habe gearbeitet."],["Präteritum","صيغة الماضي","Ich arbeitete."],["Futur I","werden + Inf.","Ich werde arbeiten."]]}}
];
function viewGrammar(){
  const items=[...CORE,...LESSONS.map(l=>({t:`${l.level} · ${l.grammar.t}`,b:l.grammar.b,table:l.grammar.table,id:l.id}))];
  return `<div class="wrap">
  <h2 style="font-size:20px;margin:18px 0 4px">القواعد</h2>
  <p class="small">${items.length} موضوع — الأساسيات الأول، وبعدها قواعد كل درس.</p>
  ${items.map((g,i)=>`<div class="card gram">
    <b class="gt">${esc(g.t)}</b><p>${fmt(g.b)}</p>
    ${g.table?`<table><tr>${g.table.h.map(h=>`<th>${esc(h)}</th>`).join('')}</tr>
      ${g.table.r.map(r=>`<tr>${r.map(c=>`<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table>`:''}
  </div>`).join('')}
  </div>`;
}

/* ---------- verbs ---------- */
function verbList(q){
  const P=['ich','du','er/sie/es','wir','ihr','sie/Sie'];
  const list=DATA.verbs.filter(v=>!q||v.inf.includes(q)||v.ar.includes(q));
  return list.map(v=>`<div class="card tight">
    <div style="display:flex;align-items:center;gap:10px">
      <button class="speak" onclick="speak('${esc(v.inf)}')">${ic('speaker',16)}</button>
      <div style="flex:1"><b style="direction:ltr;display:block;text-align:start">${esc(v.inf)}</b><span class="small">${esc(v.ar)}</span></div>
      <span class="pill">${esc(v.perf)}</span>
    </div>
    <table style="margin-top:8px"><tr><th>الضمير</th><th>المضارع</th><th>الماضي</th></tr>
      ${P.map((p,i)=>`<tr><td style="direction:rtl">${p}</td><td>${esc(v.praes[i])}</td><td>${esc(v.praet[i])}</td></tr>`).join('')}
    </table></div>`).join('')||'<div class="empty">مفيش فعل بالاسم ده</div>';
}
function viewVerbs(q=''){
  return `<div class="wrap">
  <h2 style="font-size:20px;margin:18px 0 8px">مصرّف الأفعال</h2>
  <input class="inp" style="direction:rtl;text-align:start" placeholder="دوّر على فعل بالعربي أو الألماني…" value="${esc(q)}" oninput="renderVerbs(this.value)">
  <div id="vlist">${verbList(q)}</div>
  </div>`;
}
function renderVerbs(q){const el=$('#vlist');if(el)el.innerHTML=verbList(q)}


/* ---------- dictionary (v1.2) ---------- */
let dq='',dl='all',dLimit=80;
function norm(s){return String(s).toLowerCase().replace(/ä/g,'a').replace(/ö/g,'o').replace(/ü/g,'u').replace(/ß/g,'ss').replace(/[ًٌٍَُِّْ]/g,'')}
/* ---------- v7.1: ملاحظة لكل كلمة (بند ٥٧) ---------- */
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

/* ---------- v7.2: ملاحظاتي في ملف (بند ٦٠) ---------- */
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
function wnDel(de){
  wnSet(de,'');
  toast('الملاحظة اتشالت');
  render();
}
function noteDel(id){
  if(!S.notes||!S.notes[id])return;
  delete S.notes[id];
  save();
  toast('ملاحظة الدرس اتشالت');
  render();
}
let NTS={q:''};
function ntMatch(x,q){
  const f=[x.de,x.ar,x.note,x.title,x.level];
  for(let i=0;i<f.length;i++){if(String(f[i]||'').toLowerCase().indexOf(q)>=0)return true}
  return false;
}
function notesWordFiltered(){
  const q=String(NTS.q||'').trim().toLowerCase();
  const l=notesWordList();
  return q?l.filter(function(x){return ntMatch(x,q)}):l;
}
function notesLessonFiltered(){
  const q=String(NTS.q||'').trim().toLowerCase();
  const l=notesLessonList();
  return q?l.filter(function(x){return ntMatch(x,q)}):l;
}
function ntCountLine(){
  const w=notesWordFiltered().length,l=notesLessonFiltered().length;
  return (NTS.q?('نتايج البحث: '+(w+l)+' ملاحظة'):((w+l)+' ملاحظة — كلمات ودروس'));
}
function ntSetQ(v){
  NTS.q=v;
  const c=document.getElementById('ntcount');if(c)c.textContent=ntCountLine();
  const el=document.getElementById('ntlist');if(el)el.innerHTML=ntRows();
}
function ntRows(){
  const wl=notesWordFiltered(), ll=notesLessonFiltered();
  if(!wl.length&&!ll.length)return `<div class="empty">مفيش ملاحظة فيها «${esc(NTS.q)}». جرّب كلمة تانية.</div>`;
  return `${wl.length?`<div class="sectitle"><h2>كلمات (${wl.length})</h2><a onclick="go('dict')">القاموس ›</a></div>
    ${wl.map(function(w){return `<div class="card tight" style="margin-top:10px">
      <div style="display:flex;align-items:flex-start;gap:10px">
        <button class="iconbtn" onclick="speak('${esc(w.de)}')">${ic('speaker',16)}</button>
        <div style="flex:1;min-width:0">
          <p class="rmde">${esc(w.de)}</p>
          ${w.ar?`<p class="rmar">${esc(w.ar)}</p>`:''}
          <p style="margin-top:6px;color:var(--gold);font-size:13px;unicode-bidi:plaintext;text-align:right">✎ ${esc(w.note)}</p>
        </div>
        <button class="star" title="شيل الملاحظة" onclick="wnDel('${esc(w.de)}')">×</button>
      </div></div>`}).join('')}`:''}
  ${ll.length?`<div class="sectitle"><h2>دروس (${ll.length})</h2></div>
    ${ll.map(function(l){return `<div class="card tight" style="margin-top:10px">
      <div style="display:flex;align-items:center;gap:8px"><b style="font-size:14px">${esc(l.title)}</b>${l.level?`<span class="pill">${l.level}</span>`:''}</div>
      <p class="small" style="margin-top:6px;white-space:pre-wrap;unicode-bidi:plaintext;text-align:right">${esc(l.note)}</p>
      <div class="actions" style="margin-top:8px">
        <button class="btn ghost" onclick="go('lesson','${l.id}')">افتح الدرس</button>
        <button class="btn ghost" onclick="noteDel('${l.id}')">شيل الملاحظة</button>
      </div>
    </div>`}).join('')}`:''}`;
}
/* ---------- v8.2: جملة السياق + جمل محفوظة (بنود 86-87) ---------- */
let CTXI=null;
function ctxIndex(){
  if(CTXI)return CTXI;
  const idx={};
  LESSONS.forEach(function(l){
    ((l.dialog||{}).lines||[]).forEach(function(ln){
      const de=String(ln[1]||'').trim();
      if(!de)return;
      const words=norm(de).split(/[^a-z\u00e4\u00f6\u00fc\u00df]+/).filter(Boolean);
      const seen={};
      words.forEach(function(w){
        if(seen[w]||w.length<3)return;
        seen[w]=1;
        if(!idx[w])idx[w]={de:de,ar:String(ln[2]||''),lid:l.id};
      });
    });
  });
  CTXI=idx;
  return idx;
}
function ctxFor(word){
  const w=norm(String(word||'')).split(/\s+/)[0];
  if(!w||w.length<3)return null;
  return ctxIndex()[w]||null;
}
function ssMap(){if(!S.ssent)S.ssent={};return S.ssent}
function ssHas(de){return !!ssMap()[String(de||'').trim()]}
function ssCount(){return Object.keys(ssMap()).length}
function ssToggleAt(lid,i){
  const l=lesson(lid);
  const ln=l&&l.dialog&&l.dialog.lines?l.dialog.lines[i]:null;
  if(!ln)return;
  const de=String(ln[1]||'').trim();
  if(!de)return;
  const m=ssMap();
  if(m[de]){delete m[de];toast('اتشالت من الجمل المحفوظة')}
  else{m[de]={ar:String(ln[2]||''),lid:lid,who:String(ln[0]||''),d:today()};logInc('w');toast('اتحفطت في الجمل المحفوظة')}
  save();render();
}
function ssDel(de){delete ssMap()[de];save();render()}
function ssList(){
  const m=ssMap();
  return Object.keys(m).map(function(k){return {de:k,ar:m[k].ar||'',lid:m[k].lid||'',who:m[k].who||'',d:m[k].d||'',note:m[k].note||''}})
    .sort(function(a,b){return a.d<b.d?1:(a.d>b.d?-1:0)});
}
function ssPlayAll(){
  const l=ssList();
  if(!l.length){toast('مفيش جمل محفوظة');return}
  l.slice(0,8).forEach(function(x,i){setTimeout(function(){speak(x.de)},i*2600)});
  toast('بيسمع '+Math.min(8,l.length)+' جملة');
}
/* ---------- v8.3: بطاقات الجمل + الوقت المتوقع (بنود 88-89) ---------- */
let SSC={on:false,i:0,flip:false};
function ssCardsStart(){
  const l=ssList();
  if(!l.length){toast('مفيش جمل محفوظة لسه');return}
  SSC={on:true,i:0,flip:false};
  if(route.v!=='sscards'){go('sscards');return}
  speak(l[0].de);render();
}
function ssCardsFlip(){SSC.flip=true;render()}
function ssCardsNext(){
  const l=ssList();
  if(SSC.i+1>=l.length){SSC={on:false,i:0,flip:false};toast('خلصت الجمل المحفوظة');go('sents');return}
  SSC.i++;SSC.flip=false;window.scrollTo(0,0);speak(l[SSC.i].de);render();
}
function viewSsCards(){
  const l=ssList();
  if(!l.length){
    return `<div class="wrap"><div class="lhead"><button class="back" onclick="go('sents')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">بطاقات الجمل</h2></div></div>
      <div class="empty">مفيش جمل محفوظة. دوس ★ جنب أي سطر جوّه حوار.</div></div>`;
  }
  const i=Math.min(SSC.i,l.length-1),x=l[i];
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('sents')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">بطاقات الجمل</h2>
    <p class="lsub">${i+1} من ${l.length}</p></div></div>
  <div class="bar" style="margin-top:10px"><i style="width:${pct(i,l.length)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <p class="small center">اقرا الجملة وافهمها قبل ما تشوف الترجمة</p>
    <div style="direction:ltr;text-align:start;font-size:18px;font-weight:700;margin:14px 0 8px">${esc(x.de)}</div>
    ${SSC.flip
      ?`<div style="font-size:15px;margin-top:6px">${esc(x.ar)}</div>${x.who?`<div class="small" style="margin-top:4px">${esc(x.who)}</div>`:''}`
      :`<div class="small">الترجمة مخبية — جرّب تفهمها الأول</div>`}
    <div class="actions" style="margin-top:12px">
      <button class="btn ghost" onclick="speak('${esc(x.de)}')">${ic('speaker',16)} اسمع</button>
      ${SSC.flip?'':`<button class="btn gold" onclick="ssCardsFlip()">${ic('eye',16)} اعرض الترجمة</button>`}
    </div>
    <input class="inp" id="ssnote" style="margin-top:12px" placeholder="ملاحظتك على الجملة…" value="${esc(x.note || '')}">
    <button class="btn ghost sm" style="margin-top:8px" onclick="ssNote('${esc(x.de)}',document.getElementById('ssnote').value)">احفظ الملاحظة</button>
  </div>
  <div class="actions" style="margin-top:12px">
    ${i>0?`<button class="btn ghost" onclick="SSC.i=${i-1};SSC.flip=false;render()">اللي قبلها</button>`:''}
    <button class="btn" onclick="ssCardsNext()">${i+1>=l.length?'خلصت':'الجملة اللي بعدها'}</button>
  </div>
  ${x.lid?`<button class="btn ghost" style="margin-top:10px" onclick="go('lesson','${x.lid}')">افتح الدرس</button>`:''}
  </div>`;
}
function etaTxt(min){
  min=Math.max(0,Math.round(min));
  if(min<60)return min+'د';
  const h=Math.round(min/60);
  return h+'س';
}

/* ---------- v8.4: جملة اليوم + تصدير الجمل + بحث وفلتر (بنود 90-92) ---------- */
function ssAdd(de, ar, lid, who){
  const k = String(de || '').trim();
  if (!k) return;
  const m = ssMap();
  if (m[k]) { delete m[k]; toast('اتشالت من الجمل المحفوظة') }
  else { m[k] = {ar: String(ar || ''), lid: lid || '', who: who || '', d: today()}; logInc('w'); toast('اتحفطت في الجمل المحفوظة') }
  save(); render();
}
function sentOfDay(){
  const pool = sdPool();
  if (!pool.length) return null;
  const d = today();
  let h = 7;
  for (let k = 0; k < d.length; k++) h = (h * 31 + d.charCodeAt(k)) % 100003;
  return pool[h % pool.length];
}
function sotdCard(){
  const x = sentOfDay();
  if (!x) return '';
  const on = ssHas(x.de);
  return `<div class="card tight" style="margin-bottom:10px">
    <div style="display:flex;align-items:flex-start;gap:10px">
      <div style="color:var(--gold)">${ic('star', 22)}</div>
      <div style="flex:1;min-width:0">
        <b style="font-size:14px">جملة اليوم</b>
        <p style="direction:ltr;text-align:start;font-size:14.5px;font-weight:700;margin-top:6px">${esc(x.de)}</p>
        <p class="small" style="margin-top:4px">${esc(x.ar)}</p>
      </div>
    </div>
    <div class="actions" style="margin-top:10px">
      <button class="btn ghost sm" onclick="speak('${esc(x.de)}')">${ic('speaker', 14)} اسمع</button>
      <button class="btn ghost sm" onclick="ssAdd('${esc(x.de)}','${esc(x.ar)}','${x.lid}','${esc(x.who)}')">${on ? '★ محفوظة' : '★ احفظها'}</button>
      ${x.lid ? `<button class="btn ghost sm" onclick="go('lesson','${x.lid}')">الدرس</button>` : ''}
    </div>
  </div>`;
}
function sentsCsvTxt(){
  const rows = [['الجملة', 'الترجمة', 'المستوى', 'الدرس', 'المتحدث', 'تاريخ الحفظ', 'ملاحظتي']];
  ssList().forEach(function(x){
    const ls = x.lid ? lesson(x.lid) : null;
    rows.push([x.de, x.ar, ls ? ls.level : '', ls ? ls.de : '', x.who, x.d, x.note || '']);
  });
  return '\ufeff' + rows.map(function(r){
    return r.map(function(c){ return '"' + String(c).replace(/"/g, '""') + '"' }).join(',');
  }).join('\r\n');
}
function exportSentsCsv(){
  const l = ssList();
  if (!l.length) { toast('مفيش جمل محفوظة لسه'); return }
  saveBlob(new Blob([sentsCsvTxt()], {type: 'text/csv;charset=utf-8'}), 'weg-sentences.csv');
  toast('اتصدّرت ' + l.length + ' جملة');
}
let SSF = {q: '', lv: 'all'};
function ssLevelOf(x){
  const ls = x.lid ? lesson(x.lid) : null;
  return ls ? ls.level : '';
}
function ssFiltered(){
  const q = norm(String(SSF.q || ''));
  return ssList().filter(function(x){
    if (SSF.lv !== 'all' && ssLevelOf(x) !== SSF.lv) return false;
    if (!q) return true;
    return norm(x.de).indexOf(q) >= 0 || norm(x.ar).indexOf(q) >= 0;
  });
}
function ssLevelCounts(){
  const c = {};
  ssList().forEach(function(x){ const v = ssLevelOf(x); if (v) c[v] = (c[v] || 0) + 1 });
  return c;
}
function ssRows(){
  const l = ssFiltered();
  if (!l.length) return `<div class="card tight" style="margin-top:12px"><p class="small">مفيش جمل مطابقة للبحث أو الفلتر ده.</p></div>`;
  return l.map(function(x){ return `<div class="card tight" style="margin-top:10px">
    <div style="display:flex;align-items:flex-start;gap:10px">
      <button class="iconbtn" onclick="speak('${esc(x.de)}')">${ic('speaker', 16)}</button>
      <div style="flex:1;min-width:0">
        <p style="direction:ltr;text-align:start;font-weight:700;font-size:14px">${esc(x.de)}</p>
        <p class="small" style="margin-top:4px">${esc(x.ar)}</p>
        ${x.note ? `<p class="small" style="margin-top:4px;color:var(--gold)">✎ ${esc(x.note)}</p>` : ''}
      </div>
      <button class="star" title="شيل الجملة" onclick="ssDel('${esc(x.de)}')">×</button>
    </div>
    ${x.lid ? `<button class="btn ghost sm" style="margin-top:8px" onclick="go('lesson','${x.lid}')">افتح الدرس</button>` : ''}
  </div>` }).join('');
}
function ssSyncList(){
  const el = $('#sslist');
  if (el) el.innerHTML = ssRows();
  const c = $('#sscnt');
  if (c) c.textContent = ssFiltered().length + ' من ' + ssList().length + ' جملة';
}
function ssSetQ(v){ SSF.q = v; ssSyncList() }
function ssSetLv(v){ SSF.lv = v; render() }

function viewSents(){
  const all = ssList();
  if (!all.length) {
    return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">جمل محفوظة</h2>
    <p class="lsub">0 جملة من حوارات الدروس</p></div></div>
  <div class="card tight" style="margin-top:12px"><p class="small">لسه مفيش جمل محفوظة. دوس ★ جنب أي سطر جوّه حوار درس وهيتحفط هنا.</p></div>
  <button class="btn" style="margin-top:12px" onclick="go('levels')">افتح المستويات</button>
  </div>`;
  }
  const l = ssFiltered(), cnt = ssLevelCounts();
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">جمل محفوظة</h2>
    <p class="lsub" id="sscnt">${l.length} من ${all.length} جملة</p></div></div>
  <button class="btn gold" style="margin-top:12px" onclick="ssPlayAll()">${ic('speaker', 16)} اسمعهم ورا بعض</button>
  <button class="btn" style="margin-top:8px" onclick="ssCardsStart()">${ic('eye', 16)} راجعهم كبطاقات (${all.length})</button>
  <button class="btn ghost" style="margin-top:8px" onclick="exportSentsCsv()">${ic('download', 16)} نزّل جملك في ملف CSV</button>
  <input class="inp" id="ssq" style="margin-top:12px" placeholder="ابحث في جملك… ألماني أو عربي" value="${esc(SSF.q)}" oninput="ssSetQ(this.value)">
  <div class="chips" style="margin-top:10px">
    <button class="chip ${SSF.lv === 'all' ? 'sel' : ''}" onclick="ssSetLv('all')">الكل ${all.length}</button>
    ${['A1', 'A2', 'B1', 'B2', 'C1', 'C2'].filter(function(v){ return cnt[v] }).map(function(v){
      return `<button class="chip ${SSF.lv === v ? 'sel' : ''}" onclick="ssSetLv('${v}')">${v} ${cnt[v]}</button>`;
    }).join('')}
  </div>
  <div id="sslist">${ssRows()}</div>
  </div>`;
}

/* ---------- v8.5: استماع واختار المعنى + أفعال مع حروف الجر (بنود 93-94) ---------- */
let LQ = {on: false, list: [], i: 0, pick: -1, ok: 0, no: 0, done: false};
function lqStart(){
  const pool = sdPool();
  if (pool.length < 8) { toast('محتاج جمل أكتر'); return }
  const done = S.done || {};
  const mine = pool.filter(function(x){ return done[x.lid] });
  const src = mine.length >= 8 ? mine : pool;
  const pick = shuffleArr(src.slice()).slice(0, 8);
  const list = pick.map(function(x){
    const seen = {};
    seen[x.ar] = 1;
    const others = [];
    shuffleArr(pool.filter(function(p){ return p.de !== x.de })).forEach(function(p){
      if (others.length >= 3 || seen[p.ar]) return;
      seen[p.ar] = 1;
      others.push(p.ar);
    });
    const opts = shuffleArr([x.ar].concat(others));
    return {de: x.de, ar: x.ar, opts: opts, ans: opts.indexOf(x.ar), lid: x.lid};
  });
  LQ = {on: true, list: list, i: 0, pick: -1, ok: 0, no: 0, done: false, wrong: []};
  if (route.v !== 'lquiz') { go('lquiz'); return }
  speak(list[0].de); render();
}
function lqStop(){ LQ = {on: false, list: [], i: 0, pick: -1, ok: 0, no: 0, done: false}; render() }
function lqHear(){ const it = LQ.list[LQ.i]; if (it) speak(it.de) }
function lqPick(j){
  if (LQ.pick >= 0) return;
  const it = LQ.list[LQ.i];
  if (!it) return;
  LQ.pick = j;
  if (j === it.ans) { LQ.ok++; logInc('q') } else { LQ.no++; if (!LQ.wrong) LQ.wrong = []; LQ.wrong.push({de: it.de, ar: it.ar, lid: it.lid}) }
  render();
}
function lqNext(){
  if (LQ.i + 1 >= LQ.list.length) { LQ.done = true; if (LQ.t60 !== undefined) { lq60Stop(); lq60Finish() } else { lqLogPush() } render(); return }
  LQ.i++; LQ.pick = -1; window.scrollTo(0, 0); speak(LQ.list[LQ.i].de); render();
}
/* ---------- v8.7: سجل جلسات الاستماع + حفظ الجمل الغلط (بنود 97-98) ---------- */
function lqLogPush(){
  if (!S.lqlog) S.lqlog = [];
  S.lqlog.unshift({d: today(), ok: LQ.ok, n: LQ.ok + LQ.no});
  if (S.lqlog.length > 40) S.lqlog.length = 40;
  save();
}
function lqAvg(){
  const l = S.lqlog || [];
  if (!l.length) return null;
  let ok = 0, n = 0;
  l.forEach(function(x){ ok += x.ok || 0; n += x.n || 0 });
  return {ok: ok, n: n, pct: n ? Math.round(ok * 100 / n) : 0, sessions: l.length};
}
function lqSaveWrong(){
  const w = LQ.wrong || [];
  if (!w.length) { toast('مفيش جمل غلط'); return }
  const m = ssMap();
  let added = 0;
  w.forEach(function(x){
    if (m[x.de]) return;
    m[x.de] = {ar: x.ar || '', lid: x.lid || '', who: '', d: today(), note: 'من اختبار الاستماع'};
    added++;
  });
  save();
  toast(added ? 'اتحفظت ' + added + ' جملة في جمل محفوظة' : 'الجمل كانت محفوظة قبل كده');
  render();
}
/* ---------- v8.8: تحدي ٦٠ ثانية + تصدير سجل الاستماع (بنود 99-100) ---------- */
let LQT = null;
function lq60Stop(){ if (LQT) { clearInterval(LQT); LQT = null } }
function lq60Finish(){
  if (!S.lq60) S.lq60 = {best: 0, plays: 0};
  S.lq60.plays = (S.lq60.plays || 0) + 1;
  if (LQ.ok > (S.lq60.best || 0)) S.lq60.best = LQ.ok;
  save();
}
function lq60Start(){
  const pool = sdPool();
  if (pool.length < 8) { toast('محتاج جمل أكتر'); return }
  const done = S.done || {};
  const mine = pool.filter(function(x){ return done[x.lid] });
  const src = mine.length >= 8 ? mine : pool;
  const pick = shuffleArr(src.slice()).slice(0, 20);
  const list = pick.map(function(x){
    const seen = {};
    seen[x.ar] = 1;
    const others = [];
    shuffleArr(pool.filter(function(p){ return p.de !== x.de })).forEach(function(p){
      if (others.length >= 3 || seen[p.ar]) return;
      seen[p.ar] = 1;
      others.push(p.ar);
    });
    const opts = shuffleArr([x.ar].concat(others));
    return {de: x.de, ar: x.ar, opts: opts, ans: opts.indexOf(x.ar), lid: x.lid};
  });
  lq60Stop();
  LQ = {on: true, list: list, i: 0, pick: -1, ok: 0, no: 0, done: false, wrong: [], t60: 60};
  if (route.v !== 'lquiz') go('lquiz');
  speak(list[0].de);
  LQT = setInterval(function(){
    LQ.t60 = (LQ.t60 || 0) - 1;
    if (LQ.t60 <= 0) { LQ.t60 = 0; lq60Stop(); LQ.done = true; lq60Finish() }
    render();
  }, 1000);
  render();
}
function lqLogCsvTxt(){
  const rows = [['التاريخ', 'صح', 'إجمالي', 'النسبة']];
  (S.lqlog || []).forEach(function(x){
    rows.push([x.d, x.ok, x.n, (x.n ? Math.round(x.ok * 100 / x.n) : 0) + '%']);
  });
  return '\ufeff' + rows.map(function(r){
    return r.map(function(c){ return '"' + String(c).replace(/"/g, '""') + '"' }).join(',');
  }).join('\r\n');
}
function exportLqLog(){
  const l = S.lqlog || [];
  if (!l.length) { toast('مفيش جلسات لسه'); return }
  saveBlob(new Blob([lqLogCsvTxt()], {type: 'text/csv;charset=utf-8'}), 'weg-listening.csv');
  toast('اتصدّر ' + l.length + ' جلسة');
}
function viewLqLog(){
  const l = S.lqlog || [], a = lqAvg();
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('lquiz')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">سجل جلسات الاستماع</h2>
    <p class="lsub">${l.length} جلسة</p></div></div>
  ${a ? `<div class="card tight" style="margin-top:12px;text-align:center">
      <div style="font-size:30px;font-weight:800;color:var(--gold)">${a.pct}%</div>
      <p class="small" style="margin-top:4px">متوسط دقتك في ${a.sessions} جلسة · ${a.ok} من ${a.n} جملة</p>
      <button class="btn ghost" style="margin-top:10px" onclick="exportLqLog()">${ic('download', 16)} نزّل السجل في ملف CSV</button>
    </div>
    ${l.map(function(x){ return `<div class="card tight" style="margin-top:8px;display:flex;align-items:center;gap:10px">
      <div style="flex:1"><b style="font-size:14px">${x.ok} من ${x.n}</b>
        <p class="small" style="margin-top:2px">${esc(x.d)}</p></div>
      <div style="color:var(--gold);font-weight:800">${x.n ? Math.round(x.ok * 100 / x.n) : 0}%</div>
    </div>` }).join('')}`
    : `<div class="card tight" style="margin-top:12px"><p class="small">لسه مفيش جلسات. ابدأ جلسة استماع وهتتسجل هنا لوحدها.</p></div>
      <button class="btn gold" style="margin-top:12px" onclick="lqStart()">ابدأ جلسة استماع</button>`}
  ${(S.lq60 && S.lq60.best) ? `<div class="card tight" style="margin-top:8px;text-align:center"><p class="small">أحسن نتيجة في تحدي ٦٠ ثانية — ${S.lq60.best} جملة</p></div>` : ''}
  </div>`;
}
function viewLQuiz(){
  const l = LQ.list;
  if (!l.length) {
    return `<div class="wrap"><div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">استماع واختار المعنى</h2></div></div>
      <div class="card tight" style="margin-top:12px"><p class="small">تسمع جملة من حوارات الدروس وتختار الترجمة الصح من أربع. ٨ جمل في الجلسة.</p></div>
      <button class="btn gold" style="margin-top:12px" onclick="lqStart()">${ic('speaker', 16)} ابدأ ٨ جمل</button>
      <button class="btn ghost" style="margin-top:8px" onclick="lq60Start()">${ic('zap', 16)} تحدي ٦٠ ثانية</button>
      ${(S.lqlog && S.lqlog.length) ? `<button class="btn ghost" style="margin-top:8px" onclick="go('lqlog')">سجل جلساتك — متوسط ${lqAvg().pct}%</button>` : ''}</div>`;
  }
  if (LQ.done) {
    const tot = LQ.ok + LQ.no;
    return `<div class="wrap"><div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">استماع واختار المعنى</h2><p class="lsub">النتيجة</p></div></div>
      <div class="card" style="margin-top:12px;text-align:center">
        <div style="font-size:34px;font-weight:800;color:var(--gold)">${LQ.ok}/${tot}</div>
        <p class="small" style="margin-top:6px">${LQ.no ? `فيه ${LQ.no} جملة تسمعها تاني` : 'كله صح — سمعك بقى أحسن'}</p>
        ${(LQ.t60 !== undefined) ? `<p class="small" style="margin-top:4px;color:var(--gold)">تحدي ٦٠ ثانية — أحسن نتيجة ${(S.lq60 && S.lq60.best) || LQ.ok} جملة</p>` : ''}
        <button class="btn gold" style="margin-top:12px" onclick="lqStart()">جلسة تانية</button>
        <button class="btn ghost" style="margin-top:8px" onclick="lq60Start()">تحدي ٦٠ ثانية</button>
        ${(LQ.wrong && LQ.wrong.length) ? `<button class="btn" style="margin-top:8px" onclick="lqSaveWrong()">احفظ الجمل اللي غلطت فيها (${LQ.wrong.length})</button>` : ''}
        <button class="btn ghost" style="margin-top:8px" onclick="go('lqlog')">شوف سجل جلساتك</button>
      </div></div>`;
  }
  const it = l[LQ.i];
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">${(LQ.t60 !== undefined) ? 'تحدي ٦٠ ثانية' : 'استماع واختار المعنى'}</h2>
    <p class="lsub">${(LQ.t60 !== undefined) ? 'باقي ' + LQ.t60 + ' ثانية · ' + LQ.ok + ' صح' : (LQ.i + 1) + ' من ' + l.length}</p></div></div>
  <div class="bar" style="margin-top:10px"><i style="width:${pct(LQ.i, l.length)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <p class="small">اسمع الجملة واختار الترجمة الصح</p>
    <button class="btn gold" style="margin-top:12px" onclick="lqHear()">${ic('speaker', 16)} اسمع تاني</button>
    <div style="margin-top:12px;display:flex;flex-direction:column;gap:8px">
      ${it.opts.map(function(o, j){
        const st = LQ.pick < 0 ? 'ghost' : (j === it.ans ? 'gold' : 'ghost');
        const mark = LQ.pick < 0 ? '' : (j === it.ans ? ' ✓' : (j === LQ.pick ? ' ✗' : ''));
        return `<button class="btn ${st}" ${LQ.pick >= 0 ? 'disabled' : ''} onclick="lqPick(${j})">${esc(o)}${mark}</button>`;
      }).join('')}
    </div>
    ${LQ.pick >= 0 ? `<div class="fb ${LQ.pick === it.ans ? 'ok' : 'bad'}">${LQ.pick === it.ans ? '✓ صح' : '✗ الصح: ' + esc(it.ar)}</div>
      <p class="small" style="direction:ltr;text-align:start;margin-top:8px;font-weight:700">${esc(it.de)}</p>` : ''}
  </div>
  ${LQ.pick >= 0 ? `<button class="btn" style="margin-top:12px" onclick="lqNext()">${LQ.i + 1 >= l.length ? 'شوف النتيجة' : 'الجملة اللي بعدها'}</button>` : ''}
  </div>`;
}

const VPREP = [
  {v: 'warten', p: 'auf', c: 'Akk', ex: 'Ich warte auf den Bus.', ar: 'بستنى الأتوبيس'},
  {v: 'sich freuen', p: 'auf', c: 'Akk', ex: 'Ich freue mich auf den Urlaub.', ar: 'متحمس للأجازة'},
  {v: 'sich freuen', p: 'über', c: 'Akk', ex: 'Ich freue mich über dein Geschenk.', ar: 'مبسوط من هديتك'},
  {v: 'denken', p: 'an', c: 'Akk', ex: 'Ich denke oft an dich.', ar: 'بفكر فيك كتير'},
  {v: 'sich interessieren', p: 'für', c: 'Akk', ex: 'Er interessiert sich für Musik.', ar: 'مهتم بالمزيكا'},
  {v: 'sich beschäftigen', p: 'mit', c: 'Dat', ex: 'Sie beschäftigt sich mit dem Projekt.', ar: 'مشغولة بالمشروع'},
  {v: 'anfangen', p: 'mit', c: 'Dat', ex: 'Wir fangen mit der Arbeit an.', ar: 'بنبدأ بالشغل'},
  {v: 'aufhören', p: 'mit', c: 'Dat', ex: 'Hör mit dem Lärm auf.', ar: 'بطل الدوشة'},
  {v: 'sich ärgern', p: 'über', c: 'Akk', ex: 'Ich ärgere mich über den Stau.', ar: 'متضايق من الزحمة'},
  {v: 'sich bewerben', p: 'um', c: 'Akk', ex: 'Er bewirbt sich um die Stelle.', ar: 'بيتقدم للوظيفة'},
  {v: 'sich bewerben', p: 'bei', c: 'Dat', ex: 'Ich bewerbe mich bei der Firma.', ar: 'بتقدم للشركة'},
  {v: 'gehören', p: 'zu', c: 'Dat', ex: 'Das gehört zu meiner Arbeit.', ar: 'ده جزء من شغلي'},
  {v: 'sich erinnern', p: 'an', c: 'Akk', ex: 'Ich erinnere mich an den Tag.', ar: 'فاكر اليوم ده'},
  {v: 'bitten', p: 'um', c: 'Akk', ex: 'Ich bitte um Hilfe.', ar: 'بطلب مساعدة'},
  {v: 'sich bedanken', p: 'für', c: 'Akk', ex: 'Ich bedanke mich für die Hilfe.', ar: 'بشكر على المساعدة'},
  {v: 'sich entscheiden', p: 'für', c: 'Akk', ex: 'Wir entscheiden uns für das Hotel.', ar: 'قررنا على الفندق'},
  {v: 'teilnehmen', p: 'an', c: 'Dat', ex: 'Ich nehme an dem Kurs teil.', ar: 'بشارك في الكورس'},
  {v: 'sich treffen', p: 'mit', c: 'Dat', ex: 'Ich treffe mich mit Freunden.', ar: 'بتقابل مع أصحابي'},
  {v: 'sprechen', p: 'über', c: 'Akk', ex: 'Wir sprechen über das Problem.', ar: 'بنتكلم عن المشكلة'},
  {v: 'sich kümmern', p: 'um', c: 'Akk', ex: 'Sie kümmert sich um die Kinder.', ar: 'بتهتم بالأطفال'},
  {v: 'sich verlassen', p: 'auf', c: 'Akk', ex: 'Ich verlasse mich auf dich.', ar: 'بعتمد عليك'},
  {v: 'sich gewöhnen', p: 'an', c: 'Akk', ex: 'Ich gewöhne mich an das Wetter.', ar: 'بتعود على الجو'},
  {v: 'achten', p: 'auf', c: 'Akk', ex: 'Achte auf die Straße.', ar: 'خد بالك من الطريق'},
  {v: 'aufpassen', p: 'auf', c: 'Akk', ex: 'Pass auf die Kinder auf.', ar: 'خد بالك من الأطفال'},
  {v: 'sich fürchten', p: 'vor', c: 'Dat', ex: 'Ich fürchte mich vor Hunden.', ar: 'بخاف من الكلاب'},
  {v: 'warnen', p: 'vor', c: 'Dat', ex: 'Er warnt vor dem Risiko.', ar: 'بيحذر من المخاطرة'},
  {v: 'sich beschweren', p: 'über', c: 'Akk', ex: 'Ich beschwere mich über den Lärm.', ar: 'بشتكي من الدوشة'},
  {v: 'sich sorgen', p: 'um', c: 'Akk', ex: 'Sie sorgt sich um ihren Sohn.', ar: 'قلقانة على ابنها'},
  {v: 'leiden', p: 'an', c: 'Dat', ex: 'Er leidet an einer Allergie.', ar: 'بيعاني من حساسية'},
  {v: 'sich beziehen', p: 'auf', c: 'Akk', ex: 'Ich beziehe mich auf den Brief.', ar: 'بستند على الخطاب'},
  {v: 'sich einigen', p: 'auf', c: 'Akk', ex: 'Wir einigen uns auf einen Preis.', ar: 'اتفقنا على سعر'},
  {v: 'berichten', p: 'über', c: 'Akk', ex: 'Er berichtet über die Reise.', ar: 'بيتكلم عن الرحلة'},
  {v: 'sich verabreden', p: 'mit', c: 'Dat', ex: 'Ich verabrede mich mit Ali.', ar: 'بواعد علي'},
  {v: 'sich entschuldigen', p: 'bei', c: 'Dat', ex: 'Ich entschuldige mich bei dir.', ar: 'بتأسفلك'},
  {v: 'sich entschuldigen', p: 'für', c: 'Akk', ex: 'Ich entschuldige mich für den Fehler.', ar: 'بتأسف على الغلط'},
  {v: 'sich melden', p: 'bei', c: 'Dat', ex: 'Ich melde mich bei dir.', ar: 'هكلمك'},
  {v: 'sich verlieben', p: 'in', c: 'Akk', ex: 'Er hat sich in sie verliebt.', ar: 'حبها'},
  {v: 'gratulieren', p: 'zu', c: 'Dat', ex: 'Ich gratuliere dir zum Geburtstag.', ar: 'مبروك عليك عيد ميلادك'},
  {v: 'sich unterhalten', p: 'über', c: 'Akk', ex: 'Wir unterhalten uns über den Film.', ar: 'بنتكلم عن الفيلم'},
  {v: 'sich erholen', p: 'von', c: 'Dat', ex: 'Ich erhole mich von der Reise.', ar: 'بستريح من السفر'}
];
let VP = {on: false, list: [], i: 0, pick: -1, ok: 0, no: 0, done: false};
function vpStart(){
  const preps = [];
  VPREP.forEach(function(x){ if (preps.indexOf(x.p) < 0) preps.push(x.p) });
  const list = shuffleArr(VPREP.slice()).slice(0, 10).map(function(x){
    const others = shuffleArr(preps.filter(function(p){ return p !== x.p })).slice(0, 3);
    const opts = shuffleArr([x.p].concat(others));
    return {x: x, opts: opts, ans: opts.indexOf(x.p)};
  });
  VP = {on: true, list: list, i: 0, pick: -1, ok: 0, no: 0, done: false};
  render();
}
function vpPick(j){
  if (VP.pick >= 0) return;
  const it = VP.list[VP.i];
  if (!it) return;
  VP.pick = j;
  if (j === it.ans) { VP.ok++; logInc('q') } else { VP.no++ }
  render();
}
function vpNext(){
  if (VP.i + 1 >= VP.list.length) { VP.done = true; render(); return }
  VP.i++; VP.pick = -1; window.scrollTo(0, 0); render();
}
function viewVPrep(){
  const quiz = VP.on ? `<div class="card" style="margin-top:12px">
    ${VP.done ? `<div style="text-align:center">
      <div style="font-size:30px;font-weight:800;color:var(--gold)">${VP.ok}/${VP.ok + VP.no}</div>
      <p class="small" style="margin-top:6px">${VP.no ? `راجع ${VP.no} فعل تاني` : 'كله صح'}</p>
      <button class="btn gold" style="margin-top:12px" onclick="vpStart()">اختبر نفسك تاني</button>
      <button class="btn ghost" style="margin-top:8px" onclick="VP.on=false;render()">شوف القايمة كلها</button>
    </div>` : (function(){
      const it = VP.list[VP.i];
      return `<p class="small">${VP.i + 1} من ${VP.list.length} — الفعل ده بياخد أي حرف جر؟</p>
      <div style="margin-top:10px;font-size:17px;font-weight:800;direction:ltr;text-align:start">${esc(it.x.v)} …</div>
      <div style="margin-top:4px;font-size:14px">${esc(it.x.ar)}</div>
      <div style="margin-top:12px;display:flex;flex-direction:column;gap:8px">
        ${it.opts.map(function(o, j){
          const mark = VP.pick < 0 ? '' : (j === it.ans ? ' ✓' : (j === VP.pick ? ' ✗' : ''));
          return `<button class="btn ${VP.pick < 0 ? 'ghost' : (j === it.ans ? 'gold' : 'ghost')}" ${VP.pick >= 0 ? 'disabled' : ''} onclick="vpPick(${j})">${esc(o)}${mark}</button>`;
        }).join('')}
      </div>
      ${VP.pick >= 0 ? `<div class="fb ${VP.pick === it.ans ? 'ok' : 'bad'}">${VP.pick === it.ans ? '✓ صح' : '✗ الصح: ' + esc(it.x.p)}</div>
        <p class="small" style="direction:ltr;text-align:start;margin-top:8px;font-weight:700">${esc(it.x.ex)}</p>
        <p class="small">${esc(it.x.ar)} · ${esc(it.x.c)}</p>
        <button class="btn" style="margin-top:12px" onclick="vpNext()">${VP.i + 1 >= VP.list.length ? 'شوف النتيجة' : 'اللي بعده'}</button>` : ''}`;
    })()}
  </div>` : '';
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">أفعال مع حروف الجر</h2>
    <p class="lsub">${VPREP.length} فعل بحرف الجر الصح</p></div></div>
  <div class="card tight" style="margin-top:12px"><p class="small">فيه أفعال ألماني معناها بيتغير حسب حرف الجر. القايمة دي أشهر الأفعال اللي بتتسأل في B1 وB2.</p></div>
  ${VP.on ? '' : `<button class="btn gold" style="margin-top:12px" onclick="vpStart()">${ic('zap', 16)} اختبر نفسك — ١٠ أسئلة</button>`}
  ${quiz}
  ${VP.on && !VP.done ? '' : VPREP.map(function(x){
    return `<div class="card tight" style="margin-top:10px">
      <div style="display:flex;align-items:baseline;gap:8px;justify-content:space-between">
        <div style="direction:ltr;text-align:start;font-weight:800;font-size:15px">${esc(x.v)} <span style="color:var(--gold)">${esc(x.p)}</span></div>
        <div class="small">${esc(x.c)}</div>
      </div>
      <p class="small" style="margin-top:6px">${esc(x.ar)}</p>
      <p class="small" style="direction:ltr;text-align:start;margin-top:4px">${esc(x.ex)}</p>
    </div>`;
  }).join('')}
  </div>`;
}

/* ---------- v8.6: كلماتي في جمل + ملاحظة على الجملة (بنود 95-96) ---------- */
function wctxRows(){
  const out = [];
  Object.keys(S.saved || {}).forEach(function(k){
    const c = ctxFor(k);
    if (!c) return;
    if (norm(c.de).indexOf(norm(k)) < 0) return;
    out.push({w: k, c: c, ar: (normW(S.saved[k]).ar || '')});
  });
  return out.sort(function(a, b){ return a.w < b.w ? -1 : 1 });
}
function viewWCtx(){
  const rows = wctxRows();
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">كلماتي في جمل</h2>
    <p class="lsub">${rows.length} كلمة بجملة من الحوارات</p></div></div>
  ${rows.length ? `<div class="card tight" style="margin-top:12px"><p class="small">كل كلمة حفظتها ومعاها جملة حقيقية من الدروس — اسمعها وشوف الكلمة في مكانها.</p></div>
    ${rows.map(function(r){ return `<div class="card tight" style="margin-top:10px">
      <div style="display:flex;align-items:flex-start;gap:10px">
        <div style="flex:1;min-width:0">
          <p style="direction:ltr;text-align:start;font-weight:800;font-size:15px">${esc(r.w)}</p>
          <p class="small" style="margin-top:2px">${esc(r.ar)}</p>
          <p class="small" style="direction:ltr;text-align:start;margin-top:8px">${esc(r.c.de)}</p>
          <p class="small" style="margin-top:2px">${esc(r.c.ar)}</p>
        </div>
        <button class="iconbtn" onclick="speak('${esc(r.c.de)}')">${ic('speaker', 16)}</button>
      </div>
      ${r.c.lid ? `<button class="btn ghost sm" style="margin-top:8px" onclick="go('lesson','${r.c.lid}')">افتح الدرس</button>` : ''}
    </div>` }).join('')}`
    : `<div class="card tight" style="margin-top:12px"><p class="small">لسه مفيش كلمات محفوظة ليها جمل في الحوارات. احفظ كلمات من الدروس الأول.</p></div>
      <button class="btn" style="margin-top:12px" onclick="go('levels')">افتح المستويات</button>`}
  </div>`;
}
function ssNote(de, note){
  const m = ssMap(), k = String(de || '').trim();
  if (!m[k]) return;
  m[k].note = String(note || '').trim();
  save();
  toast(m[k].note ? 'الملاحظة اتحفظت' : 'الملاحظة اتشالت');
}

function viewNotes(){
  const all=notesWordList().length+notesLessonList().length;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">ملاحظاتي</h2><p class="lsub" id="ntcount">${ntCountLine()}</p></div></div>
  ${all
    ?`<input class="inp" id="ntq" style="direction:rtl;text-align:start;margin-top:12px" placeholder="ابحث في ملاحظاتك… (كلمة أو نص الملاحظة)" value="${esc(NTS.q)}" oninput="ntSetQ(this.value)">
      <button class="btn gold" style="margin-top:10px" onclick="exportNotes()">${ic('download',16)} نزّل كل ملاحظاتي في ملف</button>`
    :`<div class="card tight" style="margin-top:12px"><p class="small">لسه مفيش ملاحظات. دوس ✎ جنب أي كلمة في القاموس، أو زرار القلم جوه أي درس.</p></div>
      <button class="btn" style="margin-top:12px" onclick="go('dict')">افتح القاموس</button>`}
  <div id="ntlist">${ntRows()}</div>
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

/* ---------- v7.3: تقويم الالتزام ٣٠ يوم (بند ٦٣) ---------- */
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
    <div class="rowline"><b>أفضل يوم</b><span>${best.v?esc(arDate(best.key))+' · '+best.v+' نشاط':'—'}</span></div>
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
    .sort(function(a,b){return a.d<b.d?1:(a.d>b.d?-1:0)});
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

/* ---------- v7.5: فهرس الكلمات · أصعب كلمات كل مستوى ---------- */
let VOC_IDX=null;
function vocabIndex(){
  if(!VOC_IDX){
    VOC_IDX={};
    allVocab().forEach(function(w){if(VOC_IDX[w.de]===undefined)VOC_IDX[w.de]=w});
  }
  return VOC_IDX;
}
function hardInLevel(lv,limit){
  const ids={};
  byLevel(lv).forEach(function(x){ids[x.id]=1});
  return Object.keys(S.saved||{}).map(function(k){
    return {de:k,w:normW(S.saved[k]),lesson:(S.saved[k]||{}).lesson||''};
  }).filter(function(x){
    return ids[x.lesson]&&!x.w.m&&(x.w.lapses>0||x.w.box<=2);
  }).sort(function(a,b){
    if(b.w.lapses!==a.w.lapses)return b.w.lapses-a.w.lapses;
    if(a.w.box!==b.w.box)return a.w.box-b.w.box;
    return a.de<b.de?-1:(a.de>b.de?1:0);
  }).slice(0,limit||3);
}

function dictRows(){
  const q=dq.trim();
  const nq=norm(q);
  let list=allVocab();
  if(dl==='saved')list=list.filter(w=>S.saved[w.de]);
  else if(dl==='wnotes')list=list.filter(w=>!!wnGet(w.de));
  else if(dl!=='all')list=list.filter(w=>w.level===dl);
  if(q)list=list.filter(w=>norm(w.de).includes(nq)||w.ar.includes(q)||norm(w.note||'').includes(nq)||norm(wnGet(w.de)).includes(nq));
  if(!list.length)return `<div class="empty">مفيش كلمة بالبحث ده. جرّب كلمة تانية أو غيّر المستوى.</div>`;
  const shown=list.slice(0,dLimit), more=list.length-shown.length;
  return `<div class="small" style="margin:8px 0">${list.length} كلمة${more?' · بتشوف أول '+shown.length:''}</div>`+shown.map(w=>`<div class="vocab">
    <button class="speak" onclick="speak('${esc(w.de)}')">${ic('speaker',16)}</button>
    <div class="w"><b>${esc(w.de)}</b><span>${esc(w.ar)}</span>${w.note?`<em>${esc(w.note)}</em>`:''}${wnGet(w.de)?`<em class="wnline">✎ ${esc(wnGet(w.de))}</em>`:''}</div>
    <span class="pill" style="margin-inline-end:6px">${w.level}</span>
    ${wnBtn(w.de)}
    <button class="star ${S.saved[w.de]?'on':''}" onclick="toggleSave('${esc(w.de)}','${esc(w.ar)}','${esc(w.note||'')}')">★</button>
  </div>${wnEditor(w.de)}`).join('')+(more?`<button class="btn ghost" style="margin-top:6px" onclick="dLimit+=160;renderDictList()">عرض ${Math.min(160,more)} كلمة كمان (فاضل ${more})</button>`:'');
}
function viewDict(){
  if(!dq)dLimit=80;
  const levels=['all','saved','wnotes',...LIDS];
  return `<div class="wrap">
  <h2 style="font-size:20px;margin:18px 0 4px">القاموس</h2>
  <p class="small">${allVocab().length} كلمة من كل الدروس — ابحث بالعربي أو الألماني، اسمع النطق، واحفظ اللي تحبه${wnCount()?' · '+wnCount()+' كلمة عليها ملاحظتك':''}.</p>
  <input class="inp" id="dq" style="direction:rtl;text-align:start;margin-top:10px" placeholder="اكتب كلمة… (مثال: Haus أو بيت)" value="${esc(dq)}" oninput="dq=this.value;dLimit=80;qDeb(renderDictList)">
  <div class="chips" style="margin-top:10px">${levels.map(l=>`<button class="chip ${dl===l?'sel':''}" onclick="dl='${l}';dLimit=80;renderDictList();$$('.chips .chip').forEach(b=>b.classList.remove('sel'));this.classList.add('sel')">${l==='all'?'الكل':l==='saved'?'المحفوظة':l==='wnotes'?'ملاحظاتي':l}</button>`).join('')}</div>
  <div id="dlist">${dictRows()}</div>
  </div>`;
}
function renderDictList(){const el=$('#dlist');if(el)el.innerHTML=dictRows()}

/* ---------- placement ---------- */
let PT={i:0,score:{},res:null};
function viewPlacement(){
  if(PT.res)return `<div class="wrap center" style="padding-top:30px">
    <div style="color:var(--red);display:flex;justify-content:center">${ic('target',52)}</div>
    <h2>مستواك المقترح: ${PT.res.lvl}</h2>
    <p class="small">${esc(PT.res.msg)}</p>
    <div class="stats"><div class="statbox"><b>${PT.res.correct}</b><span>صح</span></div>
      <div class="statbox"><b>${DATA.placement.length}</b><span>سؤال</span></div>
      <div class="statbox"><b>${PT.res.lvl}</b><span>المستوى</span></div></div>
    <button class="btn" style="margin-top:14px" onclick="go('level','${PT.res.lvl}')">ابدأ من ${PT.res.lvl}</button>
    <button class="btn ghost" style="margin-top:8px" onclick="PT={i:0,score:{},res:null};render()">أعد الاختبار</button>
  </div>`;
  const q=DATA.placement[PT.i];
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('home')">›</button>
    <div><h2 class="ltitle" style="font-size:18px">اختبار تحديد المستوى</h2>
    <p class="lsub">سؤال ${PT.i+1} من ${DATA.placement.length}</p></div></div>
  <div class="steps">${DATA.placement.map((_,i)=>`<i class="${i<=PT.i?'on':''}"></i>`).join('')}</div>
  <div class="ex"><div class="q" style="direction:ltr;text-align:start;font-size:16px">${esc(q.q)}</div>
    <div class="opts">${q.o.map((o,j)=>`<button class="opt" onclick="ptAnswer(${j},${q.a})">${esc(o)}</button>`).join('')}</div>
  </div></div>`;
}
function ptAnswer(j,a){
  const q=DATA.placement[PT.i];
  if(j===a)PT.score[q.lvl]=(PT.score[q.lvl]||0)+1;
  PT.i++;
  if(PT.i>=DATA.placement.length){
    const levels=['A1','A2','B1','B2','C1','C2'];
    let lvl='A1';
    levels.forEach(l=>{if((PT.score[l]||0)>=2)lvl=l});
    const correct=Object.values(PT.score).reduce((a,b)=>a+b,0);
    PT.res={lvl,correct,msg:`جاوبت ${correct} صح. ابدأ من ${lvl} وراجع اللي قبله بسرعة — الاختبار تقديري، مش امتحان رسمي.`};
  }
  render();
}

/* ---------- exams / more / about ---------- */
function viewExams(){
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
  <h2 class="ltitle" style="font-size:19px">الامتحانات الرسمية</h2></div>
  <p class="small">كل امتحان بيقيس مستوى معين. ده دليل مختصر، والأسعار والمواعيد بتتغير — راجع الموقع الرسمي.</p>
  ${DATA.exams.map(e=>`<div class="card">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px">
      <b style="font-size:14.5px">${esc(e.n)}</b><span class="pill gold">${esc(e.lvl)}</span></div>
    <p style="margin-top:6px">${fmt(e.d)}</p>
    <div class="small" style="margin-top:6px">${esc(e.parts)} · ${esc(e.note)}</div>
  </div>`).join('')}
  <button class="lesson" onclick="EXM.phase='intro';go('exama1')" style="margin-top:6px"><div class="num" style="font-size:16px">${ic('cap',20)}</div><div class="t"><b>نموذج امتحان A1 جاهز</b><span>جرّبه الآن: ٢٠ سؤال بعدّاد وقت</span></div><div class="go">›</div></button><button class="lesson" onclick="EXN.phase='intro';go('exama2')" style="margin-top:6px"><div class="num" style="font-size:16px">${ic('cap',20)}</div><div class="t"><b>نموذج امتحان A2 جاهز</b><span>جرّبه الآن: ٢٠ سؤال بعدّاد وقت</span></div><div class="go">›</div></button><button class="lesson" onclick="EXD.phase='intro';go('exama3')" style="margin-top:6px"><div class="num" style="font-size:16px">${ic('cap',20)}</div><div class="t"><b>نموذج امتحان B1 جاهز</b><span>جرّبه الآن: ٢٠ سؤال بعدّاد وقت</span></div><div class="go">›</div></button><button class="lesson" onclick="EXF.phase='intro';go('exama4')" style="margin-top:6px"><div class="num" style="font-size:16px">${ic('cap',20)}</div><div class="t"><b>نموذج امتحان B2 جاهز</b><span>جرّبه الآن: ٢٠ سؤال بعدّاد وقت</span></div><div class="go">›</div></button><button class="lesson" onclick="EXQ.phase='intro';go('exama5')" style="margin-top:6px"><div class="num" style="font-size:16px">${ic('cap',20)}</div><div class="t"><b>نموذج امتحان C1 جاهز</b><span>جرّبه الآن: ٢٠ سؤال بعدّاد وقت</span></div><div class="go">›</div></button><button class="lesson" onclick="EXS.phase='intro';go('exama6')" style="margin-top:6px"><div class="num" style="font-size:16px">${ic('cap',20)}</div><div class="t"><b>نموذج امتحان C2 جاهز</b><span>جرّبه الآن: ٢٠ سؤال بعدّاد وقت</span></div><div class="go">›</div></button>
  </div>`;
}
function viewTracks(){
  const ts=(DATA.tracks||[]).filter(t=>!route.id||t.id===route.id);
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:18px">مسارات متخصصة</h2>
    <p class="lsub">دروس مواقف حقيقية في الشغل</p></div></div>
  ${ts.map(t=>`<div class="card tight" style="margin-top:12px">
    <b style="font-size:15px">${esc(t.name)}</b>
    <p class="small" style="margin-top:4px">${esc(t.desc)}</p>
    <div class="rowline" style="margin-top:8px"><b>عدد الدروس</b><span>${t.lessons.length}</span></div>
  </div>
  ${t.lessons.map((x,i)=>{const ok=S.done[x.id];return `<button class="lesson ${ok?'ok':''}" onclick="go('lesson','${x.id}')">
    <div class="num">${ok?'✓':i+1}</div>
    <div class="t"><b>${esc(x.de)}</b><span>${esc(x.ar)}</span></div>
    <div class="go">›</div></button>`}).join('')}`).join('')}
  </div>`;
}
function viewMore(){
  const rows=[[ic('map',20),'خطتي النهارده','خطوات اليوم على مقاس تقدّمك','myplan'],
    [ic('pen',20),'ملاحظاتي','كل ملاحظاتك في شاشة واحدة وملف واحد','notes'],
    [ic('chart',20),'تقويم الالتزام','٣٠ يوم من نشاطك في مربعات','calendar'],
    [ic('refresh',20),'راجع أخطاءك','بطاقة لكل غلطة — والإجابة مخبية','miscards'],
    [ic('chart',20),'تقدّمي لكل مستوى','شريط تقدم كل مستوى + الشهادات','progress'],
    [ic('cap',20),'امتحانات جوته','A1 · A2 · B1 بنفس شكل الامتحان الرسمي','goethe'],
    [ic('cap',20),'شهادة الإتمام','بتتفتح لما تخلّص المستوى أو الكورس','cert'],
    [ic('download',20),'بدون نت','نزّل الكورس كله على جهازك','offline'],
    [ic('search',20),'القاموس','ابحث في كل المفردات','dict'],
    [ic('book',20),'مسارات متخصصة','ألماني الشغل — 10 دروس مواقف','tracks'],
    [ic('cap',20),'الامتحانات الرسمية','Goethe, telc, TestDaF','exams'],
    [ic('abc',20),'مصرّف الأفعال',DATA.verbs.length+' فعل بأهم الأزمنة','verbs'],
    [ic('speaker',20),'الأصوات والحروف','A0 — أصوات صعبة على العرب','sounds'],
    [ic('bell',20),'تذكير يومي','ميعاد ثابت ماتكسرش السلسلة','reminder'],
    [ic('pen',20),'تمارين كتابة','اكتب الجملة بالألماني وصحّح','writelist'],
    [ic('zap',20),'لعبة المفردات','تحدي سريع بين كلماتك','game'],
    [ic('star',20),'الإنجازات','شارات بتتفتح مع كل خطوة','achv'],
    [ic('target',20),'هدف يومي','تحدد دقايق وتتابع نفسك','goal'],
    [ic('abc',20),'تدريب الأرقام','أرقام وأسعار بالسماع','nums'],
    [ic('bell',20),'الساعة بالألماني','كام الساعة؟ اختار الجملة الصح','clock'],
    [ic('download',20),'نسخة احتياطية','صدّر تقدّمك واسترجعه','backup'],
    [ic('speaker',20),'عبارات جاهزة','جمل للكلام والكتابة والامتحان','phrases'],
    [ic('abc',20),'الأفعال الشاذة','أهم تلات صيغ لكل فعل','irregular'],
    [ic('map',20),'خطة ٣٠ يوم','من A1 لـ B1 — درس كل يوم','plan'],
    [ic('zap',20),'مراجعة ٦٠ ثانية','دقيقة واحدة وكلماتك المستحقة','rt'],
    [ic('speaker',20),'وضع الاستماع','اسمع كلماتك ورا بعض من غير شاشة','listen'],
    [ic('pen',20),'إملاء بالسماع','تسمع الكلمة وتكتبها بالألماني','dictation'],
    [ic('pen',20),'إملاء الجمل','تسمع جملة كاملة وتكتبها','sdict'],
    [ic('star',20),'جمل محفوظة','احفط أي سطر من الحوارات واسمعه وقت ما تحب','sents'],
    [ic('speaker',20),'استماع واختار المعنى','تسمع جملة وتختار الترجمة الصح','lquiz'],
    [ic('chart',20),'سجل جلسات الاستماع','دقتك في كل جلسة استماع ومتوسطها','lqlog'],
    [ic('abc',20),'أفعال مع حروف الجر',VPREP.length+' فعل بحرف الجر الصح واختبار','vprep'],
    [ic('book',20),'كلماتي في جمل','كل كلمة حفظتها في جملة حقيقية من الدروس','wctx'],
    [ic('chart',20),'سجل جلسات المراجعة','كل جلسة بتاريخها ودقتها','rvlog'],
    [ic('cap',20),'سجل الامتحانات','كل محاولة بتاريخها ودرجتها','gexh'],
    [ic('check',20),'المراجعة النهائية','اختبار ٢٠ سؤال من كل اللي ذاكرته','final'],
    [ic('target',20),'أخطائي','كل سؤال غلطت فيه — راجعه','mis'],
    [ic('star',20),'اختبار كلماتي','١٠ أسئلة من الكلمات اللي حفظتها','wordsquiz'],
    [ic('refresh',20),'بطاقات المراجعة','اقلب البطاقة وراجع المستحق','cards'],
    [ic('sun',20),'المظهر','داكن · فاتح · تلقائي · حجم الخط','theme'],
    [ic('search',20),'ترجمة بالضغط','الصق نص ألماني ودوس على أي كلمة','tap'],
    [ic('target',20),'تحدي يومي','٨ أسئلة كل يوم وسلسلة','daily'],
    [ic('book',20),'مفردات أكاديمية','٦٣ كلمة أكاديمية باختبار وأمثلة','acadvocab'],
    [ic('search',20),'بطاقات بالصور','٢٣ كلمة بالصورة والمقال باختبار','piccards'],
    [ic('abc',20),'مدرّب المقالات','der · die · das من كلمات دروسك','artikel'],
    [ic('abc',20),'مدرّب حروف الجر',PRP.length+' جملة مع القاعدة','prep'],
    [ic('cap',20),'نموذج امتحان A1','٢٠ سؤال في ٤ أقسام بعدّاد','exama1'],
    [ic('cap',20),'نموذج امتحان A2','٢٠ سؤال في ٤ أقسام بعدّاد','exama2'],
    [ic('cap',20),'نموذج امتحان B1','٢٠ سؤال في ٤ أقسام بعدّاد','exama3'],
    [ic('cap',20),'نموذج امتحان B2','٢٠ سؤال في ٤ أقسام بعدّاد','exama4'],
    [ic('cap',20),'نموذج امتحان C1','٢٠ سؤال في ٤ أقسام بعدّاد','exama5'],
    [ic('cap',20),'نموذج امتحان C2','٢٠ سؤال في ٤ أقسام بعدّاد','exama6'],
    [ic('chart',20),'إحصائيات الأسبوع','نشاطك في آخر 7 أيام','stats'],
    [ic('map',20),'خريطة التحديثات',DATA.roadmap.length+' نسخة — كل واحدة بميزة حقيقية','roadmap'],
    [ic('bulb',20),'نصائح الدراسة','8 قواعد تفرق فعلاً','tips'],
    [ic('info',20),'عن التطبيق','الإصدار والمطوّر','about']];
  return `<div class="wrap">
  <h2 style="font-size:20px;margin:18px 0 8px">أكتر</h2>
  ${rows.map(([e,t,s,v])=>`<button class="lesson" onclick="go('${v}')">
    <div class="num" style="font-size:16px">${e}</div>
    <div class="t"><b>${t}</b><span>${s}</span></div><div class="go">›</div></button>`).join('')}
  <div class="card tight" style="margin-top:16px">
    <div style="display:flex;align-items:flex-start;gap:10px">
      <div style="color:var(--gold)">${ic('download',22)}</div>
      <div style="flex:1;min-width:0"><b style="font-size:14px">ثبّت Weg على شاشتك</b>
        <p style="margin-top:4px">${INSTALL_EVT?'دوس تحت: التطبيق يتحط جنب تطبيقاتك ويفتح من غير نت.':'من قائمة المتصفح ⋮ اختار «إضافة للشاشة الرئيسية» — وبعدها يفتح من غير نت.'}</p></div>
    </div>
    <button class="btn gold" style="margin-top:10px" onclick="installApp()">${ic('download',16)} ثبّت التطبيق</button>
  </div>
  <div class="card tight" style="margin-top:12px">
    <div class="rowline"><b>الحالة</b><span>${totalDone()}/${LESSONS.length} درس · ${S.xp} XP</span></div>
    <div class="rowline"><b>الإصدار</b><span>${DATA.version}</span></div>
    <div class="rowline"><b>المستويات</b><span>A1 → C2</span></div>
  </div>
  <button class="btn ghost" style="margin-top:14px" onclick="if(confirm('هتمسح كل التقدّم والكلمات المحفوظة. متأكد؟')){localStorage.removeItem('weg_state_v1');location.reload()}">مسح التقدّم</button>
  </div>`;
}
function viewSounds(){
  const a=DATA.alphabet;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
  <h2 class="ltitle" style="font-size:19px">الأصوات والحروف</h2></div>
  <div class="card"><p>${fmt(a.b)}</p></div>
  ${a.items.map(x=>`<div class="vocab">
    <button class="speak" onclick="speak('${esc(x.ex.split(',')[0].trim())}')">${ic('speaker',16)}</button>
    <div class="w"><b>${esc(x.s)}</b><span>${esc(x.ex)}</span><em>${esc(x.ar)}</em></div></div>`).join('')}
  </div>`;
}
function viewTips(){
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
  <h2 class="ltitle" style="font-size:19px">نصائح الدراسة</h2></div>
  ${DATA.tips.map((t,i)=>`<div class="card tight"><div style="display:flex;gap:10px">
    <b class="gold">${i+1}</b><p style="color:var(--ink)">${fmt(t)}</p></div></div>`).join('')}
  </div>`;
}
function viewRoadmap(){
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
  <h2 class="ltitle" style="font-size:19px">خريطة التحديثات</h2></div>
  <p class="small">كل نسخة بتنزل بميزة حقيقية متجرّبة، مش بس رقم جديد.</p>
  ${DATA.roadmap.map((r,i)=>`<div class="lesson ${r[3]?'ok':''}">
    <div class="num">${r[0]}</div>
    <div class="t"><b>${esc(r[1])}</b><span>${esc(r[2])}</span></div>
    <div class="go">${r[3]?'✓':''}</div></div>`).join('')}
  </div>`;
}
function viewAbout(){
  return `<div class="wrap">
  <div class="center" style="padding:24px 0 8px">
    <div class="logo" style="width:64px;height:64px;font-size:30px;margin:0 auto;border-radius:18px">W</div>
    <h2 style="margin:12px 0 2px">Weg · فيج</h2>
    <p class="small">طريقك للألماني — من الصفر لـ C2</p>
    <span class="pill">نسخة ${DATA.version}</span>
  </div>
  <div class="card" style="text-align:center;border:1px solid #c9a86a33">
    <div class="mm-lg"><svg viewBox="0 0 64 64" class="mm" aria-hidden="true"><rect x="1.6" y="1.6" width="60.8" height="60.8" rx="16" fill="#15161b" stroke="#c9a86a" stroke-width="2.6"/><path d="M13 45V21l9 13 9-13v24" fill="none" stroke="#f0d9a8" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M33 45V21l9 13 9-13v24" fill="none" stroke="#f0d9a8" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
    <b style="display:block;font-size:15px;color:#f4e6c8;margin-top:10px">محمد ماجد، مالك ومطوّر</b>
    <p class="small" style="margin:5px 0 0;letter-spacing:1.4px;color:#c9a86a;font-size:10.5px">ENG/ MOHAMED MAGED · OWNER &amp; DEVELOPER</p>
  </div>
  <div class="card">
    <div class="rowline"><b>المحتوى</b><span>${LESSONS.length} درس · ${allVocab().length} كلمة · ${LESSONS.length} قاعدة</span></div>
    <div class="rowline"><b>المستويات</b><span>A1 · A2 · B1 · B2 · C1 · C2</span></div>
    <div class="rowline"><b>المنهج</b><span>متوافق مع مستويات معهد جوته</span></div>
    <div class="rowline"><b>الصوت</b><span>نطق ألماني من المتصفح</span></div>
    <div class="rowline"><b>البيانات</b><span>محفوظة على جهازك فقط</span></div>
    <div class="rowline"><b>بدون نت</b><span>شغال أوفلاين بعد أول فتحة</span></div>
  </div>
  <div class="card"><b style="font-size:14px">ملاحظة صريحة</b>
    <p style="margin-top:6px">المنهج مرتّب على مستويات معهد جوته الرسمية، وامتحانات A1 وA2 وB1 هنا نماذج تدريب بنفس شكل الامتحان الرسمي ووقته ودرجاته. التطبيق مش تابع لمعهد جوته ولا معتمد منه، والشهادة شهادة إتمام من التطبيق. المواعيد والأسعار الرسمية ليها موقعها — راجعها قبل الحجز.</p>
  </div>
  <p class="small center" style="margin:18px 0">صُنع لـ محمد ماجد · ${new Date().getFullYear()}</p>
  </div>`;
}

/* ---------- lesson quiz (v1.4) ---------- */
function qzHash(s){let h=7;for(let i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))%99991;return h}
function qzRand(seed){let x=(seed*9301+49297)%233280||1;return function(){x=(x*9301+49297)%233280;return x/233280}}
function qzShuffle(a,R){for(let i=a.length-1;i>0;i--){const j=Math.floor(R()*(i+1));const t=a[i];a[i]=a[j];a[j]=t}return a}
function qzBuild(id){
  const l=lesson(id);if(!l)return [];
  const R=qzRand(qzHash(id));
  const all=allVocab();
  const sameLevel=all.filter(x=>x.level===l.level);
  const pool=sameLevel.length>=12?sameLevel:all;
  const vocab=qzShuffle(l.vocab.slice(),R);
  const distract=(val,field)=>{
    const opts=[val];let g=0;
    while(opts.length<3&&g++<300){
      const o=pool[Math.floor(R()*pool.length)];
      if(o[field]!==val&&opts.indexOf(o[field])<0)opts.push(o[field]);
    }
    return qzShuffle(opts,R);
  };
  const qs=[];
  for(let i=0;i<3&&i<vocab.length;i++){
    const v=vocab[i];
    const opts=distract(v[1],'ar');
    qs.push({tag:'معنى الكلمة',q:'إيه معنى الكلمة دي؟',word:v[0],ltr:true,opts:opts,ans:opts.indexOf(v[1])});
  }
  const rv=vocab[3]||vocab[vocab.length-1];
  if(rv){
    const opts=distract(rv[0],'de');
    qs.push({tag:'من عربي لألماني',q:'إيه الكلمة الألمانية اللي معناها كده؟',word:rv[1],ltr:false,opts:opts,ans:opts.indexOf(rv[0])});
  }
  const mcq=(l.ex||[]).find(e=>e.k==='mcq');
  if(mcq){qs.push({tag:'من الدرس',q:mcq.q,word:'',ltr:true,opts:mcq.o.slice(),ans:mcq.a})}
  else{
    const w=vocab[5]||vocab[vocab.length-1];
    const opts=distract(w[0],'de');
    qs.push({tag:'من عربي لألماني',q:'إيه الكلمة الألمانية اللي معناها كده؟',word:w[1],ltr:false,opts:opts,ans:opts.indexOf(w[0])});
  }
  return qs;
}
let QZ={id:null,qs:[],i:0,ans:null,score:0,done:false};
function qzStart(id){
  if(!S.qz)S.qz={};
  QZ={id:id,qs:qzBuild(id),i:0,ans:null,score:0,done:false};
  if(route.v!=='quiz'||route.id!==id){go('quiz',id);return}
  window.scrollTo(0,0);render();
}
function qzPick(j){
  if(QZ.ans!==null)return;
  QZ.ans=j;
  if(j===QZ.qs[QZ.i].ans)QZ.score++;
  render();
}
function qzNext(){
  if(QZ.i+1>=QZ.qs.length){
    QZ.done=true;
    if(!S.qz)S.qz={};
    S.qz[QZ.id]=Math.max(S.qz[QZ.id]||0,QZ.score);
    S.xp+=QZ.score*3;
    S.lastStudy=today();
    logInc('q',QZ.qs.length);
    save();window.scrollTo(0,0);render();return;
  }
  QZ.i++;QZ.ans=null;window.scrollTo(0,0);render();
}
function qzBest(id){return S.qz&&S.qz[id]!==undefined?S.qz[id]:null}
function viewQuiz(id){
  if(QZ.id!==id)QZ={id:id,qs:qzBuild(id),i:0,ans:null,score:0,done:false};
  const l=lesson(id);
  if(!l||!QZ.qs.length)return `<div class="wrap"><p class="empty">الاختبار مش متاح للدرس ده</p></div>`;
  const n=QZ.qs.length;
  if(QZ.done){
    const sc=QZ.score,p=pct(sc,n);
    const msg=sc===n?'ممتاز، الدرس ده تمام':sc>=n-1?'كويس جدًا، غلطة واحدة':sc>=Math.ceil(n/2)?'محتاج مراجعة سريعة للدرس':'راجع الدرس تاني قبل ما تكمّل';
    const best=qzBest(id);
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${sc>=n-1?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(sc>=n-1?'check':'target',48)}</div>
      <h2 style="margin:10px 0 2px">${sc} من ${n}</h2>
      <p class="small">${msg}</p>
    </div>
    <div class="card">
      <div class="rowline"><b>النتيجة</b><span>${p}%</span></div>
      <div class="bar" style="margin:6px 0 10px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>أحسن نتيجة</b><span>${best} من ${n}</span></div>
      <div class="rowline"><b>نقاط المكسب</b><span><bdi>+${sc*3} XP</bdi></span></div>
    </div>
    <button class="btn" style="margin-top:12px" onclick="qzStart('${id}')">${ic('refresh',16)} أعد الاختبار</button>
    <button class="btn ghost" style="margin-top:8px" onclick="go('lesson','${id}')">رجوع للدرس</button>
    </div>`;
  }
  const q=QZ.qs[QZ.i];
  const answered=QZ.ans!==null;
  const right=answered&&QZ.ans===q.ans;
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${lvlLabel(l.level)} · درس ${l.n}</p><b style="font-size:15px">اختبر نفسك</b></div>
    <span class="pill">${QZ.i+1} من ${n}</span>
  </div>
  <div class="bar"><i style="width:${pct(QZ.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <span class="pill gold">${q.tag}</span>
    <p style="font-size:15px;margin:8px 0 0;color:var(--ink)">${esc(q.q)}</p>
    ${q.word?`<div class="center" style="margin:14px 0 2px"><span style="font-size:${q.ltr?26:22}px;font-weight:800;direction:${q.ltr?'ltr':'rtl'}">${esc(q.word)}</span></div>`:''}
    <div style="margin-top:12px">
      ${q.opts.map((o,j)=>{
        let cls='qopt';
        if(answered){if(j===q.ans)cls+=' good';else if(j===QZ.ans)cls+=' bad'}
        return `<button class="${cls}" onclick="qzPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v">${esc(o)}</span></button>`;
      }).join('')}
    </div>
    ${answered?`<div class="actions" style="margin-top:12px">
      <button class="btn" onclick="qzNext()">${QZ.i+1>=n?'شوف النتيجة':'السؤال اللي بعده'}</button></div>`:''}
  </div>
  <p class="small center" style="margin-top:10px">${answered?(right?'✓ إجابة صح':'✗ الإجابة الصح: '+esc(q.opts[q.ans])):'اختار إجابة واحدة'}</p>
  </div>`;
}

/* ---------- writing practice (v4.2) ---------- */
let WR={id:null,items:[],i:0,val:'',checked:false,ok:false,score:0,done:false};
function wrNorm(s){
  return String(s).toLowerCase()
    .replace(/[.,!?;:„“”"'’\-–—()]/g,' ')
    .replace(/\s+/g,' ').trim();
}
function wrBuild(id){
  const l=lesson(id);if(!l)return [];
  const pool=[];
  (l.dialog&&l.dialog.lines?l.dialog.lines:[]).forEach(function(x){if(x[1]&&x[2])pool.push({de:x[1],ar:x[2]})});
  (l.grammar&&l.grammar.table?l.grammar.table.r:[]).forEach(function(r){if(r.length>=2&&r[0]&&r[1])pool.push({de:r[0],ar:r[1]})});
  const seen={},out=[];
  pool.forEach(function(p){
    const k=wrNorm(p.de);
    if(!seen[k]&&p.de.length<=72&&p.de.split(' ').length>=3){seen[k]=1;out.push(p)}
  });
  return out.slice(0,5);
}
function wrBest(id){return S.wr&&S.wr[id]!==undefined?S.wr[id]:null}
function wrStart(id){
  const items=wrBuild(id);
  if(!items.length){toast('الدرس ده مفيهوش جمل كفاية للتمرين');return}
  WR={id:id,items:items,i:0,val:'',checked:false,ok:false,score:0,done:false};
  if(route.v!=='write'||route.id!==id){go('write',id);return}
  window.scrollTo(0,0);render();
}
function wrInput(v){WR.val=v}
function wrCheck(){
  const it=WR.items[WR.i];
  if(!WR.val.trim()){toast('اكتب الجملة الأول');return}
  WR.checked=true;WR.ok=wrNorm(WR.val)===wrNorm(it.de);
  if(WR.ok){WR.score++;S.xp+=3}
  save();render();
}
function wrShow(){WR.checked=true;WR.ok=false;render()}
function wrRetry(){WR.checked=false;WR.ok=false;render()}
function wrNext(){
  if(WR.i+1>=WR.items.length){
    WR.done=true;
    const n=WR.items.length;
    if(!S.wr)S.wr={};
    if(S.wr[WR.id]===undefined||WR.score>S.wr[WR.id])S.wr[WR.id]=WR.score;
    save();render();return;
  }
  WR.i++;WR.val='';WR.checked=false;WR.ok=false;window.scrollTo(0,0);render();
}
function viewWrite(id){
  if(!WR.id||WR.id!==id)WR={id:id,items:wrBuild(id),i:0,val:'',checked:false,ok:false,score:0,done:false};
  const l=lesson(id);
  if(!l||!WR.items.length)return `<div class="wrap"><p class="empty">تمرين الكتابة مش متاح للدرس ده</p>
    <button class="btn ghost" style="margin-top:10px" onclick="go('more')">رجوع</button></div>`;
  const n=WR.items.length;
  if(WR.done){
    const sc=WR.score,p=pct(sc,n);
    const msg=sc===n?'كلهم صح، كتابتك مظبوطة':sc>=n-1?'كويس جدًا، غلطة واحدة':sc>=Math.ceil(n/2)?'محتاج مراجعة سريعة':'راجع الدرس تاني وارجع اكتب';
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${sc>=n-1?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(sc>=n-1?'check':'target',48)}</div>
      <h2 style="margin:10px 0 2px">${sc} من ${n}</h2>
      <p class="small">${msg}</p>
    </div>
    <div class="card">
      <div class="rowline"><b>النتيجة</b><span>${p}%</span></div>
      <div class="bar" style="margin:6px 0 10px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>أحسن نتيجة</b><span>${wrBest(id)} من ${n}</span></div>
      <div class="rowline"><b>نقاط المكسب</b><span>+${sc*3} XP</span></div>
    </div>
    <button class="btn" style="margin-top:12px" onclick="wrStart('${id}')">${ic('refresh',16)} أعد التمرين</button>
    <button class="btn ghost" style="margin-top:8px" onclick="go('lesson','${id}')">رجوع للدرس</button>
    </div>`;
  }
  const it=WR.items[WR.i];
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${lvlLabel(l.level)} · درس ${l.n}</p><b style="font-size:15px">تمرين كتابة</b></div>
    <span class="pill">${WR.i+1} من ${n}</span>
  </div>
  <div class="bar"><i style="width:${pct(WR.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <span class="pill gold">اكتب بالألماني</span>
    <p style="font-size:16px;margin:10px 0 0;color:var(--ink);line-height:1.9">${fmt(it.ar)}</p>
    <input id="wrin" class="qin" type="text" dir="ltr" autocomplete="off" spellcheck="false"
      value="${esc(WR.val)}" oninput="wrInput(this.value)" onkeydown="if(event.key==='Enter')wrCheck()"
      placeholder="Schreib den Satz auf Deutsch ..." style="margin-top:14px">
    ${WR.checked?`<div class="card" style="margin-top:12px;background:${WR.ok?'#12351f':'#3a1a1a'};border:1px solid ${WR.ok?'#2c7a4b':'#7a2c2c'}">
      <b style="font-size:13px;color:${WR.ok?'var(--ok)':'#ff9c9c'}">${WR.ok?'✓ صح كده':'✗ الإجابة الصح'}</b>
      <p style="margin:8px 0 0;direction:ltr;font-weight:700;color:var(--ink)">${esc(it.de)}</p>
      ${WR.ok?'':`<div class="rowline" style="margin-top:10px"><b>إجابتك</b><span style="direction:ltr;display:inline-block;color:#ffb3b3">${esc(WR.val)}</span></div>`}
    </div>`:''}
    <div class="actions" style="margin-top:14px">
      ${WR.checked
        ? `<button class="btn" onclick="wrNext()">${WR.i+1>=n?'شوف النتيجة':'الجملة اللي بعدها'}</button>
           ${WR.ok?'':`<button class="btn ghost" onclick="wrRetry()">جرّب تاني</button>`}`
        : `<button class="btn" onclick="wrCheck()">${ic('check',16)} صحّح</button>
           <button class="btn ghost" onclick="wrShow()">شوف الحل</button>`}
    </div>
  </div>
  <p class="small center" style="margin-top:10px">${WR.checked?(WR.ok?'<bdi>+3 XP</bdi>':'شوف الإجابة الصح وحاول تاني'):'اكتب الجملة كاملة بالألماني'}</p>
  </div>`;
}
function viewWriteList(){
  const tracks=(DATA.tracks||[]);
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:18px">تمارين كتابة</h2>
    <p class="lsub">اكتب الجملة بالألماني والتطبيق يصحّح</p></div></div>
  ${tracks.map(function(t){
    const ok=t.lessons.filter(function(x){return wrBest(x.id)!==null}).length;
    return `<div class="card tight" style="margin-top:12px">
      <b style="font-size:14px">${esc(t.name)}</b>
      <p class="small" style="margin-top:4px">${ok} من ${t.lessons.length} درس اتكتبوا</p>
      <div class="rowline" style="margin-top:8px"><b>ابدأ</b><span>${t.lessons[0]?`<button class="btn ghost" style="padding:6px 12px;font-size:12px" onclick="wrStart('${t.lessons[0].id}')">أول درس</button>`:''}</span></div>
    </div>`;
  }).join('')}
  <div class="card tight" style="margin-top:12px"><b style="font-size:14px">المستويات الأساسية</b>
    <p class="small" style="margin-top:4px">A1 → C2</p>
    <button class="btn ghost" style="margin-top:8px;padding:8px 14px;font-size:13px" onclick="go('levels')">اختار مستوى</button>
  </div>
  </div>`;
}

/* ---------- vocab game (v4.3) ---------- */
let GM={on:false,level:'all',t:60,cur:null,ans:null,score:0,streak:0,bestStreak:0,done:false,right:0,asked:0};
let GMI=null;
function gmBest(lv){return S.game&&S.game.best&&S.game.best[lv]!==undefined?S.game.best[lv]:null}
function gmPool(lv){
  const all=allVocab().filter(function(v){return v.de&&v.ar});
  return lv==='all'?all:all.filter(function(v){return v.level===lv});
}
function gmShuffle(a){
  for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));const t=a[i];a[i]=a[j];a[j]=t}
  return a;
}
function gmOptions(word,pool){
  const seen={},others=[];
  pool.forEach(function(v){if(v.ar!==word.ar&&!seen[v.ar]){seen[v.ar]=1;others.push(v.ar)}});
  const opts=gmShuffle(others).slice(0,3);
  opts.push(word.ar);
  return gmShuffle(opts);
}
function gmNext(){
  const pool=gmPool(GM.level);
  if(pool.length<4){GM.done=true;GM.on=false;return}
  let w=pool[Math.floor(Math.random()*pool.length)];
  if(GM.cur&&pool.length>4){let g=0;while(w.ar===GM.cur.ar&&g++<8)w=pool[Math.floor(Math.random()*pool.length)]}
  GM.cur={de:w.de,ar:w.ar,opts:gmOptions(w,pool)};
  GM.ans=null;
}
function gmStart(lv){
  GM={on:true,level:lv||GM.level||'all',t:60,cur:null,ans:null,score:0,streak:0,bestStreak:0,done:false,right:0,asked:0};
  gmNext();
  if(GMI)clearInterval(GMI);
  GMI=setInterval(gmTick,1000);
  if(route.v!=='game'){go('game');return}
  window.scrollTo(0,0);render();
}
function gmTick(){
  if(!GM.on||GM.done){if(GMI){clearInterval(GMI);GMI=null}return}
  GM.t--;
  if(GM.t<=0){gmEnd();return}
  render();
}
function gmEnd(){
  GM.done=true;GM.on=false;
  if(GMI){clearInterval(GMI);GMI=null}
  if(!S.game)S.game={best:{}};
  if(!S.game.best)S.game.best={};
  const b=S.game.best[GM.level];
  if(b===undefined||GM.score>b)S.game.best[GM.level]=GM.score;
  if(GM.score>0){S.xp+=GM.score;S.lastStudy=today();logInc('game',GM.score)}
  save();render();
}
function gmPick(j){
  if(GM.ans!==null||!GM.cur)return;
  GM.ans=j;GM.asked++;
  const ok=GM.cur.opts[j]===GM.cur.ar;
  if(ok){GM.score++;GM.right++;GM.streak++;if(GM.streak>GM.bestStreak)GM.bestStreak=GM.streak}
  else GM.streak=0;
  render();
  setTimeout(function(){if(!GM.on||GM.done)return;gmNext();render()},ok?420:950);
}
function viewGame(){
  const lv=GM.level||'all';
  if(!GM.on&&!GM.done){
    const levels=DATA.levels.map(function(l){return l.id});
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">لعبة المفردات</h2>
      <p class="lsub">٦٠ ثانية · اختار المعنى الصح بسرعة</p></div></div>
    <div class="card" style="margin-top:12px">
      <div class="center" style="color:var(--gold);display:flex;justify-content:center">${ic('zap',44)}</div>
      <p class="small center" style="margin-top:8px">كل إجابة صح = نقطة و XP. السلسلة المتتالية بتزوّد حماسك.</p>
      <div class="rowline" style="margin-top:10px"><b>أحسن نتيجة</b><span>${gmBest(lv)===null?'—':gmBest(lv)+' نقطة'}</span></div>
    </div>
    <p class="small" style="margin:14px 0 6px">اختار المستوى</p>
    <div class="chips">${['all'].concat(levels).map(function(x){return `<button class="chip ${lv===x?'sel':''}" onclick="GM.level='${x}';render()">${x==='all'?'كل المستويات':x}</button>`}).join('')}</div>
    <button class="btn gold" style="margin-top:16px" onclick="gmStart('${lv}')">${ic('zap',16)} ابدأ التحدي</button>
    </div>`;
  }
  if(GM.done){
    const best=gmBest(GM.level),p=GM.asked?pct(GM.right,GM.asked):0;
    const msg=GM.score>=15?'ممتاز، سرعتك حلوة':GM.score>=8?'كويس — جرّب تكسر رقمك':'كل مرة بتسرع أكتر';
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:var(--gold);display:flex;justify-content:center">${ic('zap',48)}</div>
      <h2 style="margin:10px 0 2px">${GM.score} نقطة</h2>
      <p class="small">${msg}</p>
    </div>
    <div class="card">
      <div class="rowline"><b>إجابات صح</b><span>${GM.right} من ${GM.asked} · ${p}%</span></div>
      <div class="bar" style="margin:6px 0 10px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>أطول سلسلة</b><span>${GM.bestStreak}</span></div>
      <div class="rowline"><b>أحسن نتيجة</b><span>${best===null?'—':best+' نقطة'}</span></div>
      <div class="rowline"><b>نقاط المكسب</b><span><bdi>+${GM.score} XP</bdi></span></div>
    </div>
    <button class="btn gold" style="margin-top:12px" onclick="gmStart('${GM.level}')">${ic('refresh',16)} العب تاني</button>
    <button class="btn ghost" style="margin-top:8px" onclick="GM.done=false;GM.on=false;render()">غيّر المستوى</button>
    </div>`;
  }
  const c=GM.cur||{de:'',ar:'',opts:[]};
  const answered=GM.ans!==null;
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${lv==='all'?'كل المستويات':lv} · لعبة مفردات</p><b style="font-size:15px">${ic('zap',15)} ${GM.score} نقطة</b></div>
    <span class="pill gold" style="font-size:14px">${GM.t} ث</span>
  </div>
  <div class="bar"><i style="width:${pct(GM.t,60)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <div class="center">
      <span style="font-size:26px;font-weight:800;direction:ltr;display:inline-block">${esc(c.de)}</span>
      <div style="margin-top:6px"><button class="iconbtn" onclick="speak('${esc(c.de)}')">${ic('speaker',18)}</button></div>
    </div>
    <div style="margin-top:12px">
      ${c.opts.map(function(o,j){
        let cls='qopt';
        if(answered){if(o===c.ar)cls+=' good';else if(j===GM.ans)cls+=' bad'}
        return `<button class="${cls}" onclick="gmPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v">${esc(o)}</span></button>`;
      }).join('')}
    </div>
  </div>
  <div style="display:flex;justify-content:space-between;margin-top:10px">
    <span class="small">${ic('flame',14)} سلسلة ${GM.streak}</span>
    <span class="small">${GM.right} صح من ${GM.asked}</span>
  </div>
  </div>`;
}

/* ---------- achievements (v4.4) ---------- */
function achList(){
  const d=totalDone(), sv=savedCount(), xp=S.xp||0, st=S.streak||0;
  const qzN=Object.keys(S.qz||{}).length, wrN=Object.keys(S.wr||{}).length;
  const gmBest=Math.max(0,Object.keys((S.game&&S.game.best)||{}).map(function(k){return Number(S.game.best[k])||0}).concat([0]).reduce(function(a,b){return Math.max(a,b)},0));
  function lvDone(l){const ls=byLevel(l);return {cur:ls.filter(function(x){return S.done[x.id]}).length,goal:ls.length}}
  const a1=lvDone('A1'),b1=lvDone('B1'),c2=lvDone('C2');
  return [
    {ic:'book',  t:'أول درس',        s:'خلصت أول درس',            cur:d,   goal:1},
    {ic:'book',  t:'10 دروس',        s:'عشرة دروس خلصوا',          cur:d,   goal:10},
    {ic:'book',  t:'50 درس',         s:'نص الطريق',                cur:d,   goal:50},
    {ic:'book',  t:'100 درس',        s:'مية درس ورا بعض',          cur:d,   goal:100},
    {ic:'cap',   t:'الكورس كامل',    s:'كل دروس الكورس',         cur:d,   goal:250},
    {ic:'star',  t:'100 كلمة',       s:'كلمات محفوظة للمراجعة',    cur:sv,  goal:100},
    {ic:'star',  t:'500 كلمة',       s:'حفظت نص المفردات',         cur:sv,  goal:500},
    {ic:'flame', t:'سلسلة 3 أيام',   s:'3 أيام متواصلة',           cur:st,  goal:3},
    {ic:'flame', t:'سلسلة 7 أيام',   s:'أسبوع كامل',               cur:st,  goal:7},
    {ic:'flame', t:'سلسلة 30 يوم',   s:'شهر متواصل',               cur:st,  goal:30},
    {ic:'star',  t:'100 XP',         s:'أول مية نقطة',             cur:xp,  goal:100},
    {ic:'star',  t:'1000 XP',        s:'ألف نقطة',                 cur:xp,  goal:1000},
    {ic:'target',t:'أول اختبار',     s:'اختبرت درس',               cur:qzN, goal:1},
    {ic:'target',t:'10 اختبارات',    s:'عشرة اختبارات',            cur:qzN, goal:10},
    {ic:'pen',   t:'أول تمرين كتابة',s:'كتبت جملة وصحّحتها',       cur:wrN, goal:1},
    {ic:'pen',   t:'10 تمارين كتابة',s:'عشرة تمارين',              cur:wrN, goal:10},
    {ic:'zap',   t:'أول لعبة',       s:'لعبت تحدي المفردات',       cur:(gmBest>0?1:0), goal:1},
    {ic:'zap',   t:'15 نقطة لعبة',   s:'سرعة في التحدي',           cur:gmBest, goal:15},
    {ic:'cap',   t:'A1 كامل',        s:'خلصت مستوى A1',            cur:a1.cur, goal:a1.goal},
    {ic:'cap',   t:'B1 كامل',        s:'خلصت مستوى B1',            cur:b1.cur, goal:b1.goal},
    {ic:'cap',   t:'C2 كامل',        s:'وصلت للاحتراف',            cur:c2.cur, goal:c2.goal}
  ];
}
function achEarned(){return achList().filter(function(a){return a.cur>=a.goal}).length}
function viewAchv(){
  const list=achList(), got=achEarned(), n=list.length, p=pct(got,n);
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">الإنجازات</h2>
    <p class="lsub">شارات بتتفتح لوحدها مع كل خطوة</p></div></div>
  <div class="card" style="margin-top:12px">
    <div style="display:flex;align-items:center;justify-content:space-between">
      <b style="font-size:14px">${got} من ${n} شارة</b>
      <span class="pill gold">${p}%</span>
    </div>
    <div class="bar" style="margin-top:10px"><i style="width:${p}%"></i></div>
    <p class="small" style="margin-top:10px">${got===n?'كل الشارات اتفتحت — إنجاز حقيقي':got>=n/2?'نص الطريق خلص، كمّل':'كل درس وكلمة بتقرّبك لشارة جديدة'}</p>
  </div>
  <div class="agrid">
    ${list.map(function(a){
      const ok=a.cur>=a.goal, pp=pct(Math.min(a.cur,a.goal),a.goal);
      return `<div class="achv ${ok?'on':''}">
        <div class="ai">${ic(a.ic,20)}</div>
        <b>${a.t}</b>
        <span>${a.s}</span>
        <div class="bar"><i style="width:${pp}%"></i></div>
        <small>${Math.min(a.cur,a.goal)} من ${a.goal}</small>
      </div>`;
    }).join('')}
  </div>
  <button class="btn ghost" style="margin-top:14px" onclick="go('stats')">${ic('chart',16)} شوف إحصائياتك</button>
  </div>`;
}

/* ---------- daily goal (v4.5) ---------- */
function goal(){
  if(!S.goal||typeof S.goal!=='object')S.goal={min:15,day:today(),sec:0,hist:{}};
  const g=S.goal;
  if(!g.hist)g.hist={};
  if(!g.min)g.min=15;
  if(g.day!==today()){g.day=today();g.sec=0}
  return g;
}
function goalMins(){return Math.floor(goal().sec/60)}
function goalPct(){const g=goal();return pct(Math.min(g.sec,g.min*60),g.min*60)}
function goalDone(){const g=goal();return g.sec>=g.min*60}
function goalTick(){
  if(document.hidden)return;
  const g=goal();
  g.sec+=30;g.hist[g.day]=g.sec;save();
  const bar=document.getElementById('goalbar');
  if(bar)bar.style.width=goalPct()+'%';
  const txt=document.getElementById('goaltxt');
  if(txt)txt.textContent=goalMins()+' من '+g.min+' دقيقة';
}
function setGoal(m){const g=goal();g.min=+m||15;save();toast('هدفك اليومي بقى '+g.min+' دقيقة');render()}
function goalWeek(){
  const g=goal(),out=[];
  for(let i=6;i>=0;i--){
    const d=new Date();d.setDate(d.getDate()-i);
    const k=d.toISOString().slice(0,10);
    out.push({k:k,v:i===0?Math.floor(g.sec/60):Math.floor((g.hist[k]||0)/60),isToday:i===0});
  }
  return out;
}
function viewGoal(){
  const g=goal(),mins=goalMins(),p=goalPct(),wk=goalWeek();
  const maxv=Math.max(g.min,...wk.map(function(x){return x.v}),1);
  const hit=wk.filter(function(x){return x.v>=g.min}).length;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('home')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">هدفك اليومي</h2>
    <p class="lsub">تحدد دقايق وتتابع نفسك</p></div></div>
  <div class="card" style="margin-top:12px">
    <div style="display:flex;align-items:center;justify-content:space-between">
      <b style="font-size:14px" id="goaltxt">${mins} من ${g.min} دقيقة</b>
      <span class="pill ${goalDone()?'gold':''}">${p}%</span>
    </div>
    <div class="bar" style="margin-top:10px"><i id="goalbar" style="width:${p}%"></i></div>
    <p class="small" style="margin-top:10px">${goalDone()?'خلصت هدف النهارده — أي دقيقة زيادة بتحسب':'فاضل '+Math.max(0,g.min-mins)+' دقيقة على هدف النهارده'}</p>
  </div>
  <p class="small" style="margin:16px 0 6px">هدفك اليومي</p>
  <div class="chips">${[5,10,15,20,30,45,60].map(function(m){return `<button class="chip ${g.min===m?'sel':''}" onclick="setGoal(${m})">${m} دقيقة</button>`}).join('')}</div>
  <div class="card" style="margin-top:14px">
    <div style="display:flex;align-items:center;justify-content:space-between">
      <b style="font-size:14px">آخر 7 أيام</b>
      <span class="pill">${hit} من 7 أيام وصلت الهدف</span>
    </div>
    <div style="display:flex;gap:6px;align-items:flex-end;height:104px;margin-top:14px">
      ${wk.map(function(d){
        const h=d.v?Math.max(8,Math.round(d.v/maxv*100)):4;
        const ok=d.v>=g.min;
        return `<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;height:100%;justify-content:flex-end">
          <span class="small" style="font-size:9.5px;${ok?'color:var(--gold)':'opacity:.5'}">${d.v||''}</span>
          <div style="width:100%;border-radius:6px;height:${h}%;background:${ok?'linear-gradient(180deg,var(--gold),var(--red))':'var(--card2)'}"></div>
          <span class="small" style="font-size:10px;${d.isToday?'color:var(--ink);font-weight:700':''}">${d.isToday?'النهارده':['ح','ن','ت','ر','خ','ج','س'][new Date(d.k).getDay()]}</span>
        </div>`}).join('')}
    </div>
  </div>
  <p class="small center" style="margin-top:12px">الوقت بيتحسب وانت فاتح التطبيق بس — من غير ما تفتحه مفيش دقايق.</p>
  </div>`;
}

/* ---------- numbers & prices trainer (v4.6) ---------- */
const NU20=['null','eins','zwei','drei','vier','fünf','sechs','sieben','acht','neun','zehn','elf','zwölf','dreizehn','vierzehn','fünfzehn','sechzehn','siebzehn','achtzehn','neunzehn'];
const NT={20:'zwanzig',30:'dreißig',40:'vierzig',50:'fünfzig',60:'sechzig',70:'siebzig',80:'achtzig',90:'neunzig'};
function nu100(n){
  if(n<20)return NU20[n];
  const t=Math.floor(n/10)*10,r=n%10;
  return r?(r===1?'ein':NU20[r])+'und'+NT[t]:NT[t];
}
function nu1000(n){
  if(n<100)return nu100(n);
  const h=Math.floor(n/100),r=n%100;
  return (h===1?'ein':NU20[h])+'hundert'+(r?nu100(r):'');
}
function deNum(n){
  n=Math.floor(Math.abs(n));
  if(n===0)return 'null';
  if(n<1000)return nu1000(n);
  const th=Math.floor(n/1000),r=n%1000;
  return (th===1?'ein':nu1000(th))+'tausend'+(r?nu1000(r):'');
}
function dePrice(c){
  const e=Math.floor(c/100),ct=c%100;
  const ew=e===1?'ein':deNum(e);
  const cw=deNum(ct);
  return ew+' Euro'+(ct?' '+cw:'');
}
function numRound(mode){
  const items=[];
  for(let i=0;i<8;i++){
    let v,mins;
    if(mode==='price'){v=(Math.floor(Math.random()*90)+1)*100+Math.floor(Math.random()*99);mins=v;}
    else {v=Math.floor(Math.random()*9000)+21;}
    const say=mode==='price'?dePrice(v):deNum(v);
    const opts=[v];
    const cands=[v+1,v-1,v+10,v-10,v+100,v-100,(v%100>=10)?v-((v%10)-(v%10===0?1:0)):v+3];
    cands.forEach(function(c){if(c>0&&opts.indexOf(c)<0&&opts.length<4)opts.push(c)});
    let guard=0;
    while(opts.length<4&&guard++<50){const c=v+Math.floor(Math.random()*20)-10;if(c>0&&opts.indexOf(c)<0)opts.push(c)}
    for(let j=opts.length-1;j>0;j--){const k=Math.floor(Math.random()*(j+1));const t=opts[j];opts[j]=opts[k];opts[k]=t}
    items.push({v:v,say:say,opts:opts,mode:mode});
  }
  return items;
}
let NUM={mode:'num',items:[],i:0,ans:null,score:0,done:false};
function numStart(mode){
  NUM={mode:mode||NUM.mode||'num',items:numRound(mode||NUM.mode||'num'),i:0,ans:null,score:0,done:false};
  if(route.v!=='nums'){go('nums');return}
  window.scrollTo(0,0);render();
}
function numPick(j){
  if(NUM.ans!==null)return;
  NUM.ans=j;
  if(NUM.items[NUM.i].opts[j]===NUM.items[NUM.i].v){NUM.score++;S.xp+=2}
  save();render();
}
function numNext(){
  if(NUM.i+1>=NUM.items.length){NUM.done=true;save();window.scrollTo(0,0);render();return}
  NUM.i++;NUM.ans=null;window.scrollTo(0,0);render();
}
function numFmt(v){return v>=100?(Math.floor(v/100)+','+String(v%100).padStart(2,'0')):String(v)}
function viewNums(){
  if(!NUM.items.length||NUM.done===undefined)NUM={mode:NUM.mode||'num',items:numRound(NUM.mode||'num'),i:0,ans:null,score:0,done:false};
  const n=NUM.items.length;
  if(NUM.done){
    const p=pct(NUM.score,n);
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${NUM.score>=n-1?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic('abc',46)}</div>
      <h2 style="margin:10px 0 2px">${NUM.score} من ${n}</h2>
      <p class="small">${NUM.score===n?'كلهم صح، ودتك مظبوطة':NUM.score>=n-2?'كويس جدًا':'كمّل تدريب والأرقام هتبقى سهلة'}</p>
    </div>
    <div class="card">
      <div class="rowline"><b>النتيجة</b><span>${p}%</span></div>
      <div class="bar" style="margin:6px 0 10px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>نقاط المكسب</b><span><bdi>+${NUM.score*2} XP</bdi></span></div>
    </div>
    <button class="btn" style="margin-top:12px" onclick="numStart('${NUM.mode}')">${ic('refresh',16)} جولة جديدة</button>
    <button class="btn ghost" style="margin-top:8px" onclick="go('more')">رجوع</button>
    </div>`;
  }
  const it=NUM.items[NUM.i],answered=NUM.ans!==null;
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${NUM.mode==='price'?'أسعار وشرا':'أرقام ألمانية'}</p><b style="font-size:15px">تدريب الأرقام</b></div>
    <span class="pill">${NUM.i+1} من ${n}</span>
  </div>
  <div class="bar"><i style="width:${pct(NUM.i,n)}%"></i></div>
  <div class="chips" style="margin-top:10px">
    <button class="chip ${NUM.mode==='num'?'sel':''}" onclick="numStart('num')">أرقام</button>
    <button class="chip ${NUM.mode==='price'?'sel':''}" onclick="numStart('price')">أسعار</button>
  </div>
  <div class="card" style="margin-top:12px">
    <span class="pill gold">${it.mode==='price'?'السعر بالألماني':'الرقم بالألماني'}</span>
    <div class="center" style="margin-top:12px">
      <div class="numsay" style="font-size:${it.say.length<=12?26:it.say.length<=18?22:it.say.length<=26?18:15}px">${esc(it.say)}</div>
      <div style="margin-top:8px"><button class="iconbtn" onclick="speak('${esc(it.say)}')">${ic('speaker',18)}</button></div>
    </div>
    <div style="margin-top:14px">
      ${it.opts.map(function(o,j){
        let cls='qopt';
        if(answered){if(o===it.v)cls+=' good';else if(j===NUM.ans)cls+=' bad'}
        return `<button class="${cls}" onclick="numPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v" style="direction:ltr;font-weight:700">${it.mode==='price'?numFmt(o)+' €':o}</span></button>`;
      }).join('')}
    </div>
    ${answered?`<div class="actions" style="margin-top:12px"><button class="btn" onclick="numNext()">${NUM.i+1>=n?'شوف النتيجة':'اللي بعده'}</button></div>`:''}
  </div>
  <p class="small center" style="margin-top:10px">${answered?(NUM.items[NUM.i].opts[NUM.ans]===it.v?'✓ صح':'✗ الصح: '+(it.mode==='price'?numFmt(it.v)+' €':it.v)):'اسمع الرقم واختار الصح'}</p>
  </div>`;
}

/* ---------- backup & restore (v4.7) ---------- */
let BK={msg:'',code:''};
function bkCounts(){
  return {lessons:totalDone(),words:savedCount(),xp:S.xp||0,streak:S.streak||0,
    qz:Object.keys(S.qz||{}).length,wr:Object.keys(S.wr||{}).length};
}
function bkPayload(){
  return JSON.stringify({app:'Weg',kind:'weg-backup',version:DATA.version,at:new Date().toISOString(),state:S});
}
function bkExport(){
  BK.code=bkPayload();
  BK.msg='الملف اتجهّز — لو التحميل مافتحش، انسخ الكود من تحت';
  try{
    const blob=new Blob([BK.code],{type:'application/json'});
    const a=document.createElement('a');
    a.href=URL.createObjectURL(blob);
    a.download='weg-backup-'+today()+'.json';
    document.body.appendChild(a);a.click();
    setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},1500);
  }catch(e){}
  render();
}
function bkCopy(){
  BK.code=bkPayload();
  if(navigator.clipboard&&navigator.clipboard.writeText){
    navigator.clipboard.writeText(BK.code).then(function(){
      BK.msg='الكود اتنسخ — احفظه في أي مكان';render();
    }).catch(function(){
      BK.msg='النسخ مامشيش — علّم على الكود وانسخه بإيدك';render();
    });
  }else{
    BK.msg='علّم على الكود وانسخه بإيدك';render();
  }
}
function bkParse(txt){
  try{
    const o=JSON.parse(txt);
    const st=o&&o.state?o.state:o;
    if(!st||typeof st!=='object')return null;
    if(!st.done&&!st.saved&&st.xp===undefined)return null;
    return st;
  }catch(e){return null}
}
function bkApply(txt){
  const st=bkParse(txt);
  if(!st){BK.msg='الكود مش مفهوم — تأكد إنك لصقت الملف كامل';render();return}
  S=Object.assign({},DEF,st);
  save();
  BK.msg='التقدّم اترجع — '+totalDone()+' درس و'+savedCount()+' كلمة';
  render();
}
function bkImportFile(inp){
  const f=inp.files&&inp.files[0];
  if(!f)return;
  const r=new FileReader();
  r.onload=function(){bkApply(String(r.result||''))};
  r.onerror=function(){BK.msg='مش قادر أقرا الملف';render()};
  r.readAsText(f);
}
function viewBackup(){
  const c=bkCounts();
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">نسخة احتياطية</h2>
    <p class="lsub">صدّر تقدّمك واسترجعه في أي وقت</p></div></div>
  <div class="card" style="margin-top:12px">
    <b style="font-size:14px">اللي هيتحفظ</b>
    <div class="rowline" style="margin-top:8px"><b>الدروس المكتملة</b><span>${c.lessons}</span></div>
    <div class="rowline"><b>كلمات محفوظة</b><span>${c.words}</span></div>
    <div class="rowline"><b>النقاط</b><span><bdi>${c.xp} XP</bdi></span></div>
    <div class="rowline"><b>السلسلة</b><span>${c.streak} يوم</span></div>
    <div class="rowline"><b>اختبارات خلصتها</b><span>${c.qz}</span></div>
    <div class="rowline"><b>تمارين كتابة</b><span>${c.wr}</span></div>
  </div>
  <button class="btn" style="margin-top:12px" onclick="bkExport()">${ic('download',16)} صدّر ملف النسخة</button>
  <button class="btn ghost" style="margin-top:8px" onclick="bkCopy()">${ic('pen',16)} انسخ الكود</button>
  ${BK.code?`<div class="card" style="margin-top:12px">
     <b style="font-size:13px">كود النسخة</b>
     <textarea class="qin" rows="4" readonly style="margin-top:8px;font-size:11px;direction:ltr;text-align:left">${esc(BK.code)}</textarea>
   </div>`:''}
  <div class="card" style="margin-top:14px">
    <b style="font-size:14px">استرجاع نسخة</b>
    <p class="small" style="margin-top:6px">اختار ملف النسخة، أو الصق الكود تحت.</p>
    <input id="bkfile" type="file" accept=".json,application/json,text/plain" onchange="bkImportFile(this)" style="display:none">
    <button class="btn ghost" style="margin-top:10px" onclick="document.getElementById('bkfile').click()">${ic('download',16)} اختار ملف النسخة</button>
    <textarea class="qin" id="bkin" rows="3" placeholder='{"app":"Weg", ...}'
      style="margin-top:10px;font-size:11px;direction:ltr;text-align:left"></textarea>
    <button class="btn gold" style="margin-top:10px" onclick="bkApply(document.getElementById('bkin').value)">${ic('refresh',16)} ارجع التقدّم ده</button>
  </div>
  ${BK.msg?`<p class="small center" style="margin-top:12px;color:var(--gold)">${esc(BK.msg)}</p>`:''}
  <p class="small center" style="margin-top:10px">النسخة فيها تقدّمك بس — مفيش أي بيانات شخصية.</p>
  </div>`;
}

/* ---------- ready-made phrases (v4.8) ---------- */
const RM=[
 {g:'التعريف بنفسك',items:[
  ['Ich heiße Mohamed und komme aus Ägypten.','اسمي محمد وجاي من مصر'],
  ['Ich bin achtundzwanzig Jahre alt.','عندي ثمانية وعشرين سنة'],
  ['Ich wohne seit drei Jahren in Kairo.','ساكن في القاهرة من تلات سنين'],
  ['Ich arbeite als Ingenieur.','بشتغل مهندس'],
  ['In meiner Freizeit lerne ich Deutsch.','في وقت فراغي بتعلم ألماني'],
  ['Ich lerne Deutsch, weil ich in Deutschland arbeiten möchte.','بتعلم ألماني عشان عايز أشتغل في ألمانيا'],
  ['Meine Muttersprache ist Arabisch.','لغتي الأم عربي'],
  ['Ich habe einen Kurs bis Niveau B1 gemacht.','خدت كورس لحد مستوى B1']]},
 {g:'إيميل رسمي',items:[
  ['Sehr geehrte Damen und Herren,','السيدات والسادة المحترمين'],
  ['Ich schreibe Ihnen wegen meiner Anmeldung.','بكتب لكم بخصوص تسجيلي'],
  ['Ich möchte mich um die Stelle bewerben.','عايز أتقدم للوظيفة'],
  ['Könnten Sie mir bitte weitere Informationen schicken?','ممكن تبعتولي معلومات أكتر لو سمحتوا؟'],
  ['Anbei finden Sie meine Unterlagen.','مرفق معاكم أوراقي'],
  ['Ich habe eine Frage zu meinem Termin.','عندي سؤال بخصوص ميعادي'],
  ['Vielen Dank im Voraus.','شكرًا مقدمًا'],
  ['Mit freundlichen Grüßen','مع أطيب التحيات']]},
 {g:'إبداء الرأي',items:[
  ['Meiner Meinung nach ist das eine gute Idee.','في رأيي دي فكرة كويسة'],
  ['Ich bin der Meinung, dass wir mehr üben müssen.','أنا شايف إننا محتاجين نتدرب أكتر'],
  ['Ich finde es wichtig, dass man jeden Tag lernt.','شايف إن المهم إن الواحد يتعلم كل يوم'],
  ['Da bin ich anderer Meinung.','أنا شايف غير كده'],
  ['Das sehe ich ähnlich.','أنا شايف نفس الحاجة تقريبًا'],
  ['Einerseits ist es teuer, andererseits sehr gut.','من ناحية غالي، ومن ناحية تانية كويس جدًا'],
  ['Ich stimme dir zu, aber es gibt ein Problem.','أنا موافق معاك، بس فيه مشكلة'],
  ['Ich bin mir nicht sicher, ob das stimmt.','مش متأكد إن الكلام ده صح']]},
 {g:'الطلب بأدب',items:[
  ['Könnten Sie mir bitte helfen?','ممكن تساعدني لو سمحت؟'],
  ['Würden Sie so freundlich sein und mir Bescheid geben?','ممكن تكون لطيف وتقوللي؟'],
  ['Ich hätte eine Bitte.','عندي طلب'],
  ['Dürfte ich Sie etwas fragen?','ممكن أسألك حاجة؟'],
  ['Es wäre nett, wenn Sie mir antworten könnten.','يبقى لطف لو رديت عليّ'],
  ['Könnten Sie das bitte wiederholen?','ممكن تعيد تاني لو سمحت؟'],
  ['Hätten Sie kurz Zeit für mich?','عندك دقيقة ليا؟'],
  ['Ich brauche Ihre Hilfe bei der Anmeldung.','محتاج مساعدتك في التسجيل']]},
 {g:'في الامتحان الشفهي',items:[
  ['Ich möchte gern über meine Arbeit sprechen.','عايز أتكلم عن شغلي'],
  ['Auf dem Bild sehe ich eine Familie im Park.','في الصورة بشوف عيلة في الحديقة'],
  ['Könnten Sie die Frage bitte wiederholen?','ممكن تعيد السؤال لو سمحت؟'],
  ['Was meinen Sie dazu?','إنت شايف إيه في الموضوع ده؟'],
  ['Ich möchte kurz zusammenfassen.','عايز ألخص بسرعة'],
  ['Ein Beispiel dafür ist meine erste Reise.','مثال على ده أول سفرة ليا'],
  ['Ich weiß es nicht genau, aber ich denke, das ist richtig.','مش متأكد بالظبط، بس أظن ده صح'],
  ['Vielen Dank für die Frage.','شكرًا على السؤال']]},
 {g:'الاعتذار والشكوى',items:[
  ['Entschuldigen Sie bitte die Verspätung.','معلش على التأخير'],
  ['Es tut mir leid, dass ich nicht kommen konnte.','آسف إني ماقدرتش أجي'],
  ['Das war mein Fehler.','ده كان غلطي'],
  ['Ich möchte mich beschweren, weil die Lieferung zu spät kam.','عايز أقدم شكوى لأن التوصيل اتأخر'],
  ['Leider hat etwas nicht geklappt.','للأسف حاجة مامشيتش صح'],
  ['Ich bitte um eine schnelle Antwort.','أرجو رد سريع'],
  ['Könnten Sie das Problem bitte lösen?','ممكن تحلوا المشكلة لو سمحتوا؟'],
  ['Ich hoffe auf Ihr Verständnis.','أتمنى إنكم تتفهموا']]}
];
let RMF={g:'الكل',q:''};
function rmList(){
  const q=RMF.q.trim().toLowerCase();
  const out=[];
  RM.forEach(function(grp){
    if(RMF.g!=='الكل'&&grp.g!==RMF.g)return;
    grp.items.forEach(function(it){
      const hit=!q||it[0].toLowerCase().indexOf(q)>=0||it[1].indexOf(RMF.q.trim())>=0;
      if(hit)out.push({g:grp.g,de:it[0],ar:it[1]});
    });
  });
  return out;
}
function rmSetG(g){RMF.g=g;window.scrollTo(0,0);render()}
function rmSetQ(v){RMF.q=v;const l=document.getElementById('rmlist');if(l)l.innerHTML=rmRows()}
function rmRows(){
  const list=rmList();
  if(!list.length)return '<p class="small center" style="margin:16px 0">مفيش عبارة بالكلمة دي — جرّب كلمة تانية</p>';
  return list.map(function(x){
    return `<div class="card tight" style="margin-top:10px">
      <div style="display:flex;align-items:flex-start;gap:10px">
        <button class="iconbtn" onclick="speak('${esc(x.de).replace(/'/g,'&#39;')}')">${ic('speaker',16)}</button>
        <div style="flex:1;min-width:0">
          <p class="rmde">${esc(x.de)}</p>
          <p class="rmar">${esc(x.ar)}</p>
          <span class="pill" style="margin-top:8px">${esc(x.g)}</span>
        </div>
      </div>
    </div>`;
  }).join('');
}
function viewPhrases(){
  const groups=['الكل'].concat(RM.map(function(g){return g.g}));
  const list=rmList();
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">عبارات جاهزة</h2>
    <p class="lsub">جمل تستخدمها في الكلام والكتابة والامتحان</p></div></div>
  <input class="qin" type="text" id="rmq" value="${esc(RMF.q)}" oninput="rmSetQ(this.value)"
    placeholder="دوّر على عبارة عربي أو ألماني ..." style="margin-top:12px">
  <div class="chips" style="margin-top:10px">
    ${groups.map(function(g){return `<button class="chip ${RMF.g===g?'sel':''}" onclick="rmSetG('${esc(g)}')">${esc(g)}</button>`}).join('')}
  </div>
  <p class="small" style="margin:10px 0 0">${list.length} عبارة</p>
  <div id="rmlist">${rmRows()}</div>
  </div>`;
}

/* ---------- irregular verbs table (v4.9) ---------- */
const IV=[
 ['sein','war','ist gewesen','كان'],
 ['haben','hatte','hat gehabt','عنده / يملك'],
 ['werden','wurde','ist geworden','يبقى / يصبح'],
 ['gehen','ging','ist gegangen','يروح / يمشي'],
 ['kommen','kam','ist gekommen','يجي'],
 ['fahren','fuhr','ist gefahren','يسوق / يسافر'],
 ['fliegen','flog','ist geflogen','يطير'],
 ['sehen','sah','hat gesehen','يشوف'],
 ['essen','aß','hat gegessen','ياكل'],
 ['trinken','trank','hat getrunken','يشرب'],
 ['sprechen','sprach','hat gesprochen','يتكلم'],
 ['nehmen','nahm','hat genommen','ياخد'],
 ['geben','gab','hat gegeben','يدّي'],
 ['finden','fand','hat gefunden','يلاقي'],
 ['bleiben','blieb','ist geblieben','يفضل'],
 ['schlafen','schlief','hat geschlafen','ينام'],
 ['lesen','las','hat gelesen','يقرا'],
 ['schreiben','schrieb','hat geschrieben','يكتب'],
 ['helfen','half','hat geholfen','يساعد'],
 ['treffen','traf','hat getroffen','يقابل'],
 ['tragen','trug','hat getragen','يلبس / يشيل'],
 ['wissen','wusste','hat gewusst','يعرف'],
 ['denken','dachte','hat gedacht','يفكر'],
 ['bringen','brachte','hat gebracht','يجيب'],
 ['verstehen','verstand','hat verstanden','يفهم'],
 ['beginnen','begann','hat begonnen','يبدأ'],
 ['gewinnen','gewann','hat gewonnen','يكسب'],
 ['verlieren','verlor','hat verloren','يخسر'],
 ['stehen','stand','hat gestanden','يقف'],
 ['sitzen','saß','hat gesessen','يقعد'],
 ['liegen','lag','hat gelegen','مستلقي / يقع'],
 ['laufen','lief','ist gelaufen','يجري'],
 ['rufen','rief','hat gerufen','ينادي'],
 ['schließen','schloss','hat geschlossen','يقفل'],
 ['steigen','stieg','ist gestiegen','يطلع'],
 ['fallen','fiel','ist gefallen','يقع'],
 ['lassen','ließ','hat gelassen','يسيب'],
 ['heißen','hieß','hat geheißen','اسمه'],
 ['tun','tat','hat getan','يعمل'],
 ['gefallen','gefiel','hat gefallen','يعجب'],
 ['empfehlen','empfahl','hat empfohlen','ينصح / يرشّح'],
 ['vergessen','vergaß','hat vergessen','ينسى'],
 ['waschen','wusch','hat gewaschen','يغسل'],
 ['ziehen','zog','hat gezogen','يسحب / ينتقل'],
 ['schneiden','schnitt','hat geschnitten','يقطع'],
 ['bitten','bat','hat gebeten','يطلب / يرجو'],
 ['brechen','brach','hat gebrochen','يكسر'],
 ['schwimmen','schwamm','ist geschwommen','يعوم'],
 ['singen','sang','hat gesungen','يغني'],
 ['halten','hielt','hat gehalten','يمسك / يوقف'],
 ['anfangen','fing an','hat angefangen','يبدأ'],
 ['aufstehen','stand auf','ist aufgestanden','يصبح من النوم'],
 ['einladen','lud ein','hat eingeladen','يعزم'],
 ['mitnehmen','nahm mit','hat mitgenommen','ياخد معاه'],
 ['können','konnte','hat gekonnt','يقدر'],
 ['müssen','musste','hat gemusst','لازم'],
 ['dürfen','durfte','hat gedurft','مسموح له'],
 ['sollen','sollte','hat gesollt','المفروض'],
 ['wollen','wollte','hat gewollt','عايز'],
 ['mögen','mochte','hat gemocht','يحب']
];
let IVQ='';
function ivList(){
  const q=IVQ.trim(), nq=norm(q);
  const list=q?IV.filter(function(v){
    return norm(v[0]).indexOf(nq)>=0||norm(v[1]).indexOf(nq)>=0||norm(v[2]).indexOf(nq)>=0||v[3].indexOf(q)>=0;
  }):IV;
  return list;
}
function ivSetQ(v){IVQ=v;const el=document.getElementById('ivlist');if(el)el.innerHTML=ivRows()}
function ivRows(){
  const list=ivList();
  if(!list.length)return '<p class="small center" style="margin:16px 0">مفيش فعل بالبحث ده — جرّب كلمة تانية</p>';
  return '<p class="small" style="margin:10px 0 0">'+list.length+' فعل</p>'+list.map(function(v){
    return `<div class="card tight" style="margin-top:10px">
      <div class="ivhead">
        <p class="ivin">${esc(v[0])}</p>
        <button class="iconbtn" onclick="speak('${esc(v[0])}')">${ic('speaker',16)}</button>
      </div>
      <div class="ivf"><span class="k">الماضي</span><b>${esc(v[1])}</b></div>
      <div class="ivf"><span class="k">التام</span><b>${esc(v[2])}</b></div>
      <p class="iv3">${esc(v[3])}</p>
    </div>`;
  }).join('');
}
function viewIrregular(){
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">الأفعال الشاذة</h2>
    <p class="lsub">${IV.length} فعل بأهم تلات صيغ</p></div></div>
  <input class="qin" type="text" id="ivq" value="${esc(IVQ)}" oninput="ivSetQ(this.value)"
    placeholder="دوّر على فعل عربي أو ألماني ..." style="margin-top:12px">
  <div id="ivlist">${ivRows()}</div>
  <div class="card tight" style="margin-top:14px">
    <b style="font-size:13px">ملاحظة سريعة</b>
    <p class="small" style="margin-top:6px">الأفعال اللي بتيجي مع ist بتاخد sein في التام (حركة أو تغيّر حالة)، والباقي بياخد hat.</p>
  </div>
  </div>`;
}

/* ---------- 30-day plan (v5.0) ---------- */
function planDays(){
  const a1=byLevel('A1').slice(0,10), a2=byLevel('A2').slice(0,10), b1=byLevel('B1').slice(0,10);
  return [].concat(a1,a2,b1).map(function(l,i){
    return {n:i+1,l:l,done:!!S.done[l.id]};
  });
}
function planNow(){
  const d=planDays();
  const i=d.findIndex(function(x){return !x.done});
  return i<0?null:d[i];
}
function planCount(){
  const d=planDays();
  return {done:d.filter(function(x){return x.done}).length,total:d.length};
}
function viewPlan(){
  const days=planDays(), c=planCount(), now=planNow(), p=pct(c.done,c.total);
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">خطة ٣٠ يوم</h2>
    <p class="lsub">من A1 لـ B1 — درس كل يوم</p></div></div>
  <div class="card" style="margin-top:12px">
    <div style="display:flex;align-items:center;justify-content:space-between">
      <b style="font-size:14px">${c.done} من ${c.total} يوم</b>
      <span class="pill gold">${p}%</span>
    </div>
    <div class="bar" style="margin-top:10px"><i style="width:${p}%"></i></div>
    <p class="small" style="margin-top:10px">${c.done===c.total?'خلصت الخطة كلها — راجع بقى كل يوم':'كل يوم فيه درس واحد. خلصه وعلّم عليه لوحده.'}</p>
    ${now?`<button class="btn" style="margin-top:12px" onclick="go('lesson','${now.l.id}')">${ic('book',16)} ابدأ يوم ${now.n}</button>`:''}
  </div>
  <div style="margin-top:14px">
    ${days.map(function(d){
      const isNow=now&&d.n===now.n;
      return `<div class="pday ${d.done?'done':''} ${isNow?'now':''}" onclick="go('lesson','${d.l.id}')">
        <div class="pnum">${d.done?ic('check',16):d.n}</div>
        <div class="pinfo">
          <b>${esc(d.l.de)}</b>
          <span>${lvlLabel(d.l.level)} · درس ${d.l.n}${isNow?' · دورك النهارده':''}</span>
        </div>
        <div class="pgo">›</div>
      </div>`;
    }).join('')}
  </div>
  <p class="small center" style="margin-top:14px">الخطة بتمشي بالترتيب — لو فوّت يوم، كمّل من اللي بعده.</p>
  </div>`;
}

/* ---------- appearance: dark / light / auto (v5.1) ---------- */
function tmode(){return (S.tmode==='auto'||S.tmode==='light'||S.tmode==='dark')?S.tmode:'dark'}
function effTheme(){
  const m=tmode();
  if(m!=='auto')return m;
  const h=new Date().getHours();
  return (h>=19||h<7)?'dark':'light';
}
function applyTheme(){document.documentElement.dataset.theme=effTheme()}
function setTmode(m){
  S.tmode=m;if(m!=='auto')S.theme=m;
  save();applyTheme();lastEff=effTheme();
  toast(m==='auto'?'المظهر بقى تلقائي حسب الوقت':m==='light'?'المظهر فاتح':'المظهر داكن');
  render();
}
function viewTheme(){
  const m=tmode(), eff=effTheme();
  const opts=[['dark','داكن','مريح للعين بالليل'],
              ['light','فاتح','أوضح في النور'],
              ['auto','تلقائي','داكن بعد ٧ بالليل وفاتح بالنهار']];
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">المظهر</h2>
    <p class="lsub">اختار شكل التطبيق</p></div></div>
  <div class="card" style="margin-top:12px">
    <div class="rowline"><b>المظهر الحالي</b><span>${eff==='dark'?'داكن':'فاتح'}</span></div>
    <div class="rowline"><b>الوضع</b><span>${m==='auto'?'تلقائي حسب الوقت':m==='dark'?'داكن دايمًا':'فاتح دايمًا'}</span></div>
  </div>
  <div style="margin-top:12px">
    ${opts.map(function(o){
      return `<button class="lesson ${m===o[0]?'on':''}" onclick="setTmode('${o[0]}')" style="margin-top:10px">
        <div class="num" style="font-size:16px">${ic(o[0]==='auto'?'sun':o[0]==='light'?'sun':'moon',20)}</div>
        <div class="t"><b>${o[1]}</b><span>${o[2]}</span></div>
        <div class="go">${m===o[0]?'✓':'›'}</div>
      </button>`;
    }).join('')}
  </div>
  <div class="card" style="margin-top:14px">
    <b style="font-size:14px">حجم الخط</b>
    <div class="chips" style="margin-top:10px">
      ${[['s','صغير'],['m','عادي'],['l','كبير']].map(function(o){return `<button class="chip ${(S.fs||'m')===o[0]?'sel':''}" onclick="setFs('${o[0]}')">${o[1]}</button>`}).join('')}
    </div>
    <p class="small" style="margin-top:8px">الكبير أوضح لو بتقرا الألماني على موبايل صغير.</p>
  </div>
  <p class="small center" style="margin-top:14px">زر الشمس/القمر فوق بيدوّر بين الداكن والفاتح على طول.</p>
  </div>`;
}

/* ---------- tap-to-translate (v5.2) ---------- */
let TP={text:'',words:[],sel:null};
let VIDX=null;
function vBare(k){return k.replace(/^(der|die|das|den|dem|des|ein|eine|einen|einem|einer|sich)\s+/,'')}
function vIndex(){
  if(VIDX)return VIDX;
  VIDX={};
  allVocab().forEach(function(v){
    const k=norm(v.de);
    if(!k)return;
    if(!VIDX[k])VIDX[k]=v;
    const b=vBare(k);
    if(b&&b!==k&&!VIDX[b])VIDX[b]=v;
  });
  return VIDX;
}
function tpClean(w){
  return String(w).replace(/[.,!?;:„“”"'’()\[\]…–—»«]/g,'');
}
function tpLookup(w){
  const idx=vIndex();
  const raw=tpClean(w);
  if(!raw)return null;
  const k=norm(raw);
  if(idx[k])return idx[k];
  const strip=vBare(k);
  if(strip!==k&&idx[strip])return idx[strip];
  if(k.length>=6){
    let best=null;
    for(const key in idx){
      if(key.length>=5&&k.length>key.length&&k.indexOf(key)>=0&&(!best||key.length>best.length))best=key;
    }
    if(best)return idx[best];
  }
  return null;
}
function tpNear(w){
  const idx=vIndex();
  const k=norm(tpClean(w));
  if(k.length<4)return null;
  let best=null;
  for(const key in idx){
    if(key.indexOf(k)===0&&key.length>k.length&&key.length<=k.length+3&&(!best||key.length<best.length))best=key;
  }
  return best?idx[best]:null;
}
function tpSet(v){TP.text=v}
function tpRun(){
  const parts=String(TP.text||'').trim().split(/\s+/).filter(Boolean);
  TP.words=parts.map(function(w){return {w:w,hit:tpLookup(w)}});
  TP.sel=null;
  window.scrollTo(0,0);render();
}
function tpPick(i){TP.sel=i;render()}
function tpClear(){TP={text:'',words:[],sel:null};render()}
function viewTap(){
  const known=TP.words.filter(function(x){return x.hit}).length;
  const sel=(TP.sel!==null&&TP.words[TP.sel])?TP.words[TP.sel]:null;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">ترجمة بالضغط</h2>
    <p class="lsub">الصق أي نص ألماني ودوس على أي كلمة</p></div></div>
  <textarea class="qin" id="tpin" rows="3" placeholder="Ich fahre morgen mit dem Zug zum Bahnhof."
    style="margin-top:12px;direction:ltr;text-align:left;font-size:14px"
    oninput="tpSet(this.value)">${esc(TP.text)}</textarea>
  <div class="actions" style="margin-top:10px">
    <button class="btn" onclick="tpRun()">${ic('search',16)} ترجم الكلمات</button>
    ${TP.words.length?`<button class="btn ghost" onclick="tpClear()">مسح</button>`:''}
  </div>
  ${TP.words.length?`<div class="card" style="margin-top:12px">
    <div class="rowline"><b>الكلمات</b><span>${known} من ${TP.words.length} في القاموس</span></div>
    <div style="margin-top:10px">
      ${TP.words.map(function(x,i){
        const cls='tpword'+(x.hit?' known':' unk')+(TP.sel===i?' sel':'');
        return `<button class="${cls}" onclick="tpPick(${i})">${esc(x.w)}</button>`;
      }).join('')}
    </div>
  </div>`:''}
  ${sel?`<div class="card" style="margin-top:12px">
    <div style="display:flex;align-items:center;gap:10px">
      <button class="iconbtn" onclick="speak('${esc(tpClean(sel.w)).replace(/'/g,'&#39;')}')">${ic('speaker',16)}</button>
      <div style="flex:1;min-width:0">
        <p class="tpsel">${esc(sel.w)}</p>
        ${sel.hit?`<p class="tpmean">${esc(sel.hit.ar)}</p>
        ${sel.hit.note?`<p class="small" style="margin-top:4px">${esc(sel.hit.note)}</p>`:''}
        <div class="rowline" style="margin-top:8px"><b>في القاموس</b><span>${esc(sel.hit.de)}</span></div>
        <div class="rowline"><b>المستوى</b><span>${sel.hit.level}</span></div>
        ${sel.hit.de!==tpClean(sel.w)?`<p class="small" style="margin-top:6px">الكلمة جاية من «${esc(sel.hit.de)}»</p>`:''}`
        :`<p class="tpmean">مش في قاموس التطبيق</p>
        ${tpNear(sel.w)?`<p class="small" style="margin-top:6px">أقرب كلمة في القاموس: «${esc(tpNear(sel.w).de)}» — ${esc(tpNear(sel.w).ar)}</p>`:`<p class="small" style="margin-top:6px">جرّب تدوّر عليها في القاموس، أو احفظها من درس قريب منها.</p>`}`}
      </div>
    </div>
  </div>`:''}
  ${TP.words.length?'':'<p class="small center" style="margin-top:14px">بيشتغل مع كل كلمة من الـ${allVocab().length} كلمة اللي في الكورس — من غير نت.</p>'}
  </div>`;
}

/* ---------- daily challenge (v5.3) ---------- */
function dcDay(){return today()}
function dcSeed(){const d=new Date();return d.getFullYear()*10000+(d.getMonth()+1)*100+d.getDate()}
function dcRng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return ((t^(t>>>14))>>>0)/4294967296}}
function dcSt(){
  if(!S.dc||typeof S.dc!=='object')S.dc={day:null,done:false,score:0,streak:0,lastDay:null};
  return S.dc;
}
function dcDoneToday(){const s=dcSt();return s.done&&s.day===dcDay()}
function dcStreak(){const s=dcSt();return s.streak||0}
function dcItems(){
  const rnd=dcRng(dcSeed());
  const pool=allVocab().filter(function(v){return v.de&&v.ar});
  const pick=[];
  const used={};
  let guard=0;
  while(pick.length<8&&guard++<400){
    const i=Math.floor(rnd()*pool.length);
    const v=pool[i];
    if(used[v.de])continue;
    used[v.de]=1;
    const same=pool.filter(function(x){return x.level===v.level&&x.ar!==v.ar});
    const opts=[v.ar];
    let g2=0;
    while(opts.length<4&&g2++<60){
      const o=same[Math.floor(rnd()*same.length)];
      if(o&&opts.indexOf(o.ar)<0)opts.push(o.ar);
    }
    if(opts.length<4)continue;
    for(let j=opts.length-1;j>0;j--){const k=Math.floor(rnd()*(j+1));const t=opts[j];opts[j]=opts[k];opts[k]=t}
    pick.push({de:v.de,ar:v.ar,level:v.level,opts:opts,ans:opts.indexOf(v.ar)});
  }
  return pick;
}
let DC={on:false,i:0,ans:null,score:0,items:[],done:false};
function dcStart(){
  DC={on:true,i:0,ans:null,score:0,items:dcItems(),done:false};
  if(route.v!=='daily'){go('daily');return}
  window.scrollTo(0,0);render();
}
function dcPick(j){
  if(DC.ans!==null)return;
  DC.ans=j;
  if(j===DC.items[DC.i].ans){DC.score++;S.xp+=2}
  save();render();
}
function dcNext(){
  if(DC.i+1>=DC.items.length){
    DC.done=true;DC.on=false;
    const s=dcSt(),t=dcDay();
    if(s.lastDay!==t){
      const y=new Date();y.setDate(y.getDate()-1);
      const yk=y.toISOString().slice(0,10);
      s.streak=(s.lastDay===yk?(s.streak||0)+1:1);
      s.lastDay=t;
    }
    s.day=t;s.done=true;s.score=Math.max(s.score||0,DC.score);
    if(DC.score>0){S.xp+=DC.score;logInc('daily',DC.score)}
    save();window.scrollTo(0,0);render();return;
  }
  DC.i++;DC.ans=null;window.scrollTo(0,0);render();
}
function viewDaily(){
  const s=dcSt(),n=8;
  if(DC.on){
    const it=DC.items[DC.i],answered=DC.ans!==null;
    return `<div class="wrap">
    <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
      <div><p class="lsub" style="margin:0">تحدي النهارده</p><b style="font-size:15px">${ic('target',15)} ${DC.score} نقطة</b></div>
      <span class="pill">${DC.i+1} من ${n}</span>
    </div>
    <div class="bar"><i style="width:${pct(DC.i,n)}%"></i></div>
    <div class="card" style="margin-top:12px">
      <span class="pill gold">${it.level}</span>
      <div class="center" style="margin-top:10px">
        <span style="font-size:24px;font-weight:800;direction:ltr;display:inline-block">${esc(it.de)}</span>
        <div style="margin-top:6px"><button class="iconbtn" onclick="speak('${esc(it.de).replace(/'/g,'&#39;')}')">${ic('speaker',18)}</button></div>
      </div>
      <div style="margin-top:12px">
        ${it.opts.map(function(o,j){
          let cls='qopt';
          if(answered){if(j===it.ans)cls+=' good';else if(j===DC.ans)cls+=' bad'}
          return `<button class="${cls}" onclick="dcPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v">${esc(o)}</span></button>`;
        }).join('')}
      </div>
      ${answered?`<div class="actions" style="margin-top:12px"><button class="btn" onclick="dcNext()">${DC.i+1>=n?'شوف النتيجة':'السؤال اللي بعده'}</button></div>`:''}
    </div>
    <p class="small center" style="margin-top:10px">${answered?(DC.ans===it.ans?'✓ صح':'✗ الصح: '+esc(it.ar)):'اختار المعنى الصح'}</p>
    </div>`;
  }
  if(DC.done){
    const p=pct(DC.score,n),s2=dcSt();
    const msg=DC.score>=7?'تحدي النهارده خلص بامتياز':DC.score>=5?'كويس — فاضل شوية':'محاولة كويسة، جرّب تاني بكرة';
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${DC.score>=7?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic('target',48)}</div>
      <h2 style="margin:10px 0 2px">${DC.score} من ${n}</h2>
      <p class="small">${msg}</p>
    </div>
    <div class="card">
      <div class="rowline"><b>النتيجة</b><span>${p}%</span></div>
      <div class="bar" style="margin:6px 0 10px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>سلسلة التحدي</b><span>${s2.streak||0} يوم</span></div>
      <div class="rowline"><b>نقاط المكسب</b><span><bdi>+${DC.score*2} XP</bdi></span></div>
    </div>
    <button class="btn ghost" style="margin-top:12px" onclick="go('home')">رجوع للرئيسية</button>
    <p class="small center" style="margin-top:12px">تحدي جديد بينزل كل يوم الساعة ١٢ بالليل.</p>
    </div>`;
  }
  const done=dcDoneToday();
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">تحدي يومي</h2>
    <p class="lsub">٨ أسئلة صغيرة كل يوم من كل المستويات</p></div></div>
  <div class="card" style="margin-top:12px">
    <div class="rowline"><b>سلسلة التحدي</b><span>${dcStreak()} يوم</span></div>
    <div class="rowline"><b>تحدي النهارده</b><span>${done?'خلصته ✓':'مستنيك'}</span></div>
    ${done?`<div class="rowline"><b>نتيجتك</b><span>${s.score} من ${n}</span></div>`:''}
    <p class="small" style="margin-top:10px">${done?'تعالى بكرة لتحدي جديد — السلسلة بتكبر كل يوم تخلص فيه.':'٨ أسئلة مختلطة، كل إجابة صح بنقطتين. التحدي بيتغيّر كل يوم لوحده.'}</p>
    <button class="btn ${done?'ghost':'gold'}" style="margin-top:12px" onclick="dcStart()">${ic('target',16)} ${done?'جرّب التحدي تاني':'ابدأ تحدي النهارده'}</button>
  </div>
  <div class="card tight" style="margin-top:12px">
    <b style="font-size:13px">ليه تحدي يومي؟</b>
    <p class="small" style="margin-top:6px">٨ أسئلة بتاخد دقيقة — بس بتخلّي المذاكرة عادة. السلسلة بتتشجعك ماتكسرش اليوم.</p>
  </div>
  </div>`;
}
/* ---------- Goethe A1 model exam (v5.5) ---------- */
const EXA_RAW=[
 {k:'hor',t:'الاستماع',d:'اسمع الجملة (دوس على السماعة) واختار الإجابة الصح',items:[
  {say:'Der Zug nach Berlin fährt um halb neun.',q:'القطر بيتحرك الساعة كام؟',o:['٨:٣٠','٩:٣٠','٨:١٥','٨:٤٥']},
  {say:'Ich heiße Anna und ich komme aus Österreich.',q:'آنا جاية من أي بلد؟',o:['النمسا','ألمانيا','سويسرا','إيطاليا']},
  {say:'Ein Kaffee kostet drei Euro fünfzig.',q:'سعر القهوة كام؟',o:['٣٫٥٠ يورو','٣٫١٥ يورو','١٣٫٥٠ يورو','٥٫٣٠ يورو']},
  {say:'Entschuldigung, wo ist der Bahnhof? Gehen Sie geradeaus, dann links.',q:'الراجل قال تروح إزاي؟',o:['على طول وبعدين شمال','يمين على طول','ترجع ورا','مش عارف']},
  {say:'Am Samstag habe ich frei, da gehe ich ins Kino.',q:'هيعمل إيه يوم السبت؟',o:['يروح السينما','يشتغل','يذاكر','يسافر']}]},
 {k:'les',t:'القراءة',d:'اقرا النص واختار الإجابة الصح',items:[
  {txt:'Hallo Tom, ich bin im Café. Kommst du auch? Gruß, Lisa',q:'ليزا فين؟',o:['في الكافيه','في البيت','في الشغل','في المحطة']},
  {txt:'Rauchen verboten',q:'معنى اللافتة؟',o:['ممنوع التدخين','مفتوح','ادفع هنا','مخرج']},
  {txt:'Der Supermarkt ist von Montag bis Samstag von 8 bis 20 Uhr geöffnet.',q:'السوبرماركت مقفول يوم؟',o:['الأحد','السبت','الاثنين','الجمعة']},
  {txt:'Ich möchte ein Zimmer für zwei Nächte.',q:'الشخص عايز إيه؟',o:['أوضة لليلتين','تذكرة قطر','أكل','تاكسي']},
  {txt:'Die Wohnung hat drei Zimmer, Küche und Bad. Miete: 600 Euro.',q:'الشقة فيها كام أوضة؟',o:['تلات','اتنين','أربعة','ستة']}]},
 {k:'sch',t:'الكتابة',d:'اختار الإجابة الصح لإكمال الجملة',items:[
  {txt:'Ich ___ Mohamed.',q:'كمّل الجملة',o:['heiße','heißen','heißt','heiß']},
  {txt:'Wir ___ aus Ägypten.',q:'كمّل الجملة',o:['kommen','kommt','komme','kommst']},
  {txt:'Das ist ___ Buch.',q:'كمّل الجملة',o:['ein','eine','einen','einer']},
  {txt:'___ du gern Kaffee?',q:'كمّل الجملة',o:['Trinkst','Trinke','Trinken','Trinkt']},
  {txt:'Ich wohne ___ Berlin.',q:'كمّل الجملة',o:['in','an','auf','zu']}]},
 {k:'spr',t:'الكلام',d:'اختار الرد المناسب على السؤال',items:[
  {say:'Wie heißen Sie?',q:'اختار الرد المناسب',o:['Ich heiße Mohamed.','Ich bin gut.','Ja, bitte.','Das ist teuer.']},
  {say:'Woher kommen Sie?',q:'اختار الرد المناسب',o:['Ich komme aus Ägypten.','Ich wohne gern.','Danke schön.','Um drei Uhr.']},
  {say:'Wie alt sind Sie?',q:'اختار الرد المناسب',o:['Ich bin achtundzwanzig Jahre alt.','Ich habe einen Bruder.','Ich komme aus Kairo.','Es ist heiß.']},
  {say:'Was möchten Sie trinken?',q:'اختار الرد المناسب',o:['Einen Tee, bitte.','Ich bin müde.','Am Montag.','Mit dem Bus.']},
  {say:'Wie spät ist es?',q:'اختار الرد المناسب',o:['Es ist drei Uhr.','Ich heiße Anna.','Zwei Euro.','Das ist mein Haus.']}]}
];
const EXA=(function(){
  let n=0;const flat=[];
  EXA_RAW.forEach(function(s,si){
    s.items.forEach(function(it,ii){
      const right=it.o[0];const o=it.o.slice();
      const pos=(n*3+1)%4;o.splice(0,1);o.splice(pos,0,right);
      flat.push({s:si,say:it.say||null,txt:it.txt||null,q:it.q,o:o,a:pos,sec:s});n++;
    });
  });
  return flat;
})();
const EXA_TIME=3600;
let EXM={phase:'intro',i:0,ans:[],left:EXA_TIME,pick:null};
let EXI=null;
function exaFmt(sec){const m=Math.floor(sec/60),s=sec%60;return String(m).padStart(2,'0')+':'+String(s).padStart(2,'0')}
function exaStart(){
  EXM={phase:'run',i:0,ans:[],left:EXA_TIME,pick:null};
  if(!EXI)EXI=setInterval(exaTick,1000);
  if(route.v!=='exama1'){go('exama1');return}
  window.scrollTo(0,0);render();
}
function exaTick(){
  if(route.v!=='exama1'||EXM.phase!=='run')return;
  EXM.left--;
  if(EXM.left<=0){EXM.left=0;exaFinish();return}
  const el=document.getElementById('exatimer');if(el)el.textContent=exaFmt(EXM.left);
}
function exaPick(j){EXM.pick=j;render()}
function exaNext(){
  if(EXM.pick===null)return;
  EXM.ans[EXM.i]=EXM.pick;EXM.pick=null;
  if(EXM.i+1>=EXA.length){exaFinish();return}
  EXM.i++;window.scrollTo(0,0);render();
}
function exaScore(){
  const secs=EXA_RAW.map(function(s){return {t:s.t,got:0,n:s.items.length}});
  const wrong=[];
  EXA.forEach(function(it,i){
    if(EXM.ans[i]===it.a)secs[it.s].got++;
    else wrong.push({it:it,mine:EXM.ans[i]});
  });
  const got=secs.reduce(function(a,s){return a+s.got},0);
  const pass=secs.every(function(s){return s.got/s.n>=0.6});
  return {secs:secs,got:got,total:EXA.length,pass:pass,wrong:wrong};
}
function exaFinish(){
  EXM.phase='done';
  const r=exaScore();
  if(!S.exa)S.exa={};
  if(S.exa.a1===undefined||r.got>S.exa.a1)S.exa.a1=r.got;
  S.xp+=r.got;S.lastStudy=today();save();
  window.scrollTo(0,0);render();
}
function exaBox(it){
  return (it.say?`<div class="center" style="margin:6px 0 10px"><button class="btn ghost" style="width:auto;padding:10px 22px" onclick="speak('${esc(it.say).replace(/'/g,'&#39;')}')">${ic('speaker',18)} اسمع</button></div>`:'')+
    (it.txt?`<p class="exatxt">${esc(it.txt)}</p>`:'');
}
function viewExamA1(){
  if(EXM.phase==='intro'){
    const best=S.exa&&S.exa.a1!==undefined?S.exa.a1:null;
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('exams')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">نموذج امتحان A1</h2>
      <p class="lsub">على شكل امتحان Goethe — ٤ أقسام</p></div></div>
    <div class="card" style="margin-top:12px">
      ${EXA_RAW.map(function(s){return `<div class="rowline"><b>${s.t}</b><span>${s.items.length} أسئلة</span></div>`}).join('')}
      <div class="rowline"><b>الوقت</b><span>٦٠ دقيقة</span></div>
      <div class="rowline"><b>النجاح</b><span>٦٠٪ في كل قسم</span></div>
      <div class="rowline"><b>أحسن نتيجة</b><span>${best===null?'—':best+' من '+EXA.length}</span></div>
    </div>
    <p class="small" style="margin-top:10px">ده نموذج تدريبي مبسّط، مش الامتحان الرسمي. العدّاد بيقف لما تخرج من الشاشة.</p>
    <button class="btn gold" style="margin-top:12px" onclick="exaStart()">${ic('cap',16)} ابدأ النموذج</button>
    </div>`;
  }
  if(EXM.phase==='done'){
    const r=exaScore(),p=pct(r.got,r.total);
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${r.pass?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(r.pass?'check':'target',48)}</div>
      <h2 style="margin:10px 0 2px">${r.got} من ${r.total}</h2>
      <p class="small">${r.pass?'نجحت في كل الأقسام':'محتاج تراجع الأقسام اللي تحت ٦٠٪'}</p>
    </div>
    <div class="card">
      ${r.secs.map(function(s){const ok=s.got/s.n>=0.6;return `<div class="rowline"><b>${s.t}</b><span style="color:${ok?'var(--ok)':'#ff9c9c'}">${s.got} من ${s.n} ${ok?'✓':'✗'}</span></div>`}).join('')}
      <div class="bar" style="margin:10px 0 4px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>الوقت المتبقي</b><span>${exaFmt(EXM.left)}</span></div>
    </div>
    ${r.wrong.length?`<p class="small" style="margin:14px 0 4px">${r.wrong.length} إجابة محتاجة مراجعة</p>`+r.wrong.map(function(w){return `<div class="card tight" style="margin-top:8px">
      <span class="pill">${w.it.sec.t}</span>
      ${w.it.say?`<p class="exatxt" style="margin-top:8px">${esc(w.it.say)}</p>`:''}${w.it.txt?`<p class="exatxt" style="margin-top:8px">${esc(w.it.txt)}</p>`:''}
      <p class="small" style="margin-top:6px">${esc(w.it.q)}</p>
      <div class="rowline" style="margin-top:6px"><b>الصح</b><span style="color:var(--ok)">${esc(w.it.o[w.it.a])}</span></div>
      <div class="rowline"><b>إجابتك</b><span style="color:#ffb3b3">${w.mine===undefined?'—':esc(w.it.o[w.mine])}</span></div>
    </div>`}).join(''):''}
    <button class="btn" style="margin-top:12px" onclick="exaStart()">${ic('refresh',16)} جرّب تاني</button>
    <button class="btn ghost" style="margin-top:8px" onclick="EXM.phase='intro';go('exams')">رجوع للامتحانات</button>
    </div>`;
  }
  const it=EXA[EXM.i],n=EXA.length;
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${it.sec.t} · سؤال ${EXM.i+1} من ${n}</p><b style="font-size:15px">نموذج A1</b></div>
    <span class="pill gold" style="font-size:14px;direction:ltr" id="exatimer">${exaFmt(EXM.left)}</span>
  </div>
  <div class="bar"><i style="width:${pct(EXM.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <p class="small">${it.sec.d}</p>
    ${exaBox(it)}
    <p style="font-size:15px;margin:8px 0 0;color:var(--ink)">${esc(it.q)}</p>
    <div style="margin-top:12px">
      ${it.o.map(function(o,j){return `<button class="qopt ${EXM.pick===j?'sel':''}" onclick="exaPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v">${esc(o)}</span></button>`}).join('')}
    </div>
    <div class="actions" style="margin-top:12px"><button class="btn" onclick="exaNext()" ${EXM.pick===null?'style="opacity:.45"':''}>${EXM.i+1>=n?'سلّم الامتحان':'السؤال اللي بعده'}</button></div>
  </div>
  </div>`;
}

/* ---------- Goethe A2 model exam (v5.6) ---------- */
const EXB_RAW=[
 {k:'hor',t:'الاستماع',d:'اسمع الجملة (دوس على السماعة) واختار الإجابة الصح',items:[
  {say:'Ich habe gestern lange gearbeitet und bin heute sehr müde.',q:'ليه هو تعبان النهارده؟',o:['اشتغل كتير امبارح','نام متأخر','سافر','مرض']},
  {say:'Der Termin beim Arzt ist am Dienstag um vierzehn Uhr.',q:'ميعاد الدكتور إمتى؟',o:['الثلاثاء ٢:٠٠ ضهرًا','الاثنين ٤:٠٠','الثلاثاء ٤:٠٠','الأربعاء ٢:٠٠']},
  {say:'Weil es regnet, bleiben wir heute zu Hause.',q:'ليه هيفضلوا في البيت؟',o:['عشان بتمطر','عشان تعبانين','عشان إجازة','عشان بعيد']},
  {say:'Entschuldigung, der Bus Nummer fünf ist leider ausgefallen.',q:'إيه المشكلة؟',o:['الأتوبيس ٥ مش جاي','الأتوبيس متأخر ساعة','الأتوبيس مزحوم','الأتوبيس غالي']},
  {say:'Ich möchte gern ein Zimmer mit Frühstück für drei Nächte buchen.',q:'عايز إيه؟',o:['أوضة بفطار لتلات ليالي','أوضة من غير أكل','تذكرة طيران','طاولة في مطعم']}]},
 {k:'les',t:'القراءة',d:'اقرا النص واختار الإجابة الصح',items:[
  {txt:'Liebe Maria, am Samstag mache ich eine Party. Ich hoffe, du kannst kommen. Beginn: 19 Uhr. Dein Paul',q:'بول بيعمل إيه السبت؟',o:['حفلة','امتحان','رحلة','اجتماع شغل']},
  {txt:'Wegen Bauarbeiten bleibt die Bibliothek bis Freitag geschlossen.',q:'المكتبة مقفولة ليه؟',o:['عشان أعمال بناء','عشان إجازة','عشان نضافة','عشان عطل كهربا']},
  {txt:'Wir suchen ab Montag einen Verkäufer. Arbeitszeit: 9 bis 15 Uhr.',q:'الإعلان عن إيه؟',o:['وظيفة بائع','شقة للإيجار','دورة لغة','عربية للبيع']},
  {txt:'Tom ist größer als Ben, aber Ben ist älter als Tom.',q:'مين الأكبر في السن؟',o:['بن','توم','الاتنين زي بعض','مش معروف']},
  {txt:'Ich fahre mit dem Zug nach München, denn Fliegen ist zu teuer.',q:'ليه مش بيسافر بالطيارة؟',o:['غالية','بعيدة','خطر','مفيش طيارة']}]},
 {k:'sch',t:'الكتابة',d:'اختار الإجابة الصح لإكمال الجملة',items:[
  {txt:'Gestern ___ ich ins Kino gegangen.',q:'كمّل الجملة',o:['bin','habe','war','wurde']},
  {txt:'Ich möchte ___ Wasser trinken.',q:'كمّل الجملة',o:['ein Glas','einen Glas','eine Glas','einem Glas']},
  {txt:'Er kann gut Deutsch ___.',q:'كمّل الجملة',o:['sprechen','spricht','sprach','gesprochen']},
  {txt:'Ich warte auf ___ Bus.',q:'كمّل الجملة',o:['den','der','dem','das']},
  {txt:'Ich bleibe zu Hause, ___ ich krank bin.',q:'كمّل الجملة',o:['weil','aber','oder','dass']}]},
 {k:'spr',t:'الكلام',d:'اختار الرد المناسب',items:[
  {say:'Was haben Sie am Wochenende gemacht?',q:'اختار الرد المناسب',o:['Ich habe Freunde besucht.','Ich bin Lehrer.','Ich wohne in Köln.','Es kostet zehn Euro.']},
  {say:'Könnten Sie mir bitte helfen?',q:'اختار الرد المناسب',o:['Ja, gern. Was brauchen Sie?','Nein, ich bin acht.','Gestern Abend.','Das ist ein Hund.']},
  {say:'Wie komme ich zum Bahnhof?',q:'اختار الرد المناسب',o:['Gehen Sie hier links.','Ich habe Hunger.','Um halb drei.','Mir geht es gut.']},
  {say:'Möchten Sie lieber Tee oder Kaffee?',q:'اختار الرد المناسب',o:['Lieber Tee, bitte.','Ja, ich komme.','Am Montag.','Ich bin müde.']},
  {say:'Wie war Ihr Urlaub?',q:'اختار الرد المناسب',o:['Er war sehr schön.','Er ist dreißig.','Ich habe ein Auto.','Heute um acht.']}]}
];
const EXB=(function(){
  let n=0;const flat=[];
  EXB_RAW.forEach(function(s,si){
    s.items.forEach(function(it,ii){
      const right=it.o[0];const o=it.o.slice();
      const pos=(n*3+1)%4;o.splice(0,1);o.splice(pos,0,right);
      flat.push({s:si,say:it.say||null,txt:it.txt||null,q:it.q,o:o,a:pos,sec:s});n++;
    });
  });
  return flat;
})();
const EXB_TIME=3600;
let EXN={phase:'intro',i:0,ans:[],left:EXB_TIME,pick:null};
let EXJ=null;
function exbFmt(sec){const m=Math.floor(sec/60),s=sec%60;return String(m).padStart(2,'0')+':'+String(s).padStart(2,'0')}
function exbStart(){
  EXN={phase:'run',i:0,ans:[],left:EXB_TIME,pick:null};
  if(!EXJ)EXJ=setInterval(exbTick,1000);
  if(route.v!=='exama2'){go('exama2');return}
  window.scrollTo(0,0);render();
}
function exbTick(){
  if(route.v!=='exama2'||EXN.phase!=='run')return;
  EXN.left--;
  if(EXN.left<=0){EXN.left=0;exbFinish();return}
  const el=document.getElementById('exbtimer');if(el)el.textContent=exbFmt(EXN.left);
}
function exbPick(j){EXN.pick=j;render()}
function exbNext(){
  if(EXN.pick===null)return;
  EXN.ans[EXN.i]=EXN.pick;EXN.pick=null;
  if(EXN.i+1>=EXB.length){exbFinish();return}
  EXN.i++;window.scrollTo(0,0);render();
}
function exbScore(){
  const secs=EXB_RAW.map(function(s){return {t:s.t,got:0,n:s.items.length}});
  const wrong=[];
  EXB.forEach(function(it,i){
    if(EXN.ans[i]===it.a)secs[it.s].got++;
    else wrong.push({it:it,mine:EXN.ans[i]});
  });
  const got=secs.reduce(function(a,s){return a+s.got},0);
  const pass=secs.every(function(s){return s.got/s.n>=0.6});
  return {secs:secs,got:got,total:EXB.length,pass:pass,wrong:wrong};
}
function exbFinish(){
  EXN.phase='done';
  const r=exbScore();
  if(!S.exa)S.exa={};
  if(S.exa.a2===undefined||r.got>S.exa.a2)S.exa.a2=r.got;
  S.xp+=r.got;S.lastStudy=today();save();
  window.scrollTo(0,0);render();
}
function exbBox(it){
  return (it.say?`<div class="center" style="margin:6px 0 10px"><button class="btn ghost" style="width:auto;padding:10px 22px" onclick="speak('${esc(it.say).replace(/'/g,'&#39;')}')">${ic('speaker',18)} اسمع</button></div>`:'')+
    (it.txt?`<p class="exatxt">${esc(it.txt)}</p>`:'');
}
function viewExamA2(){
  if(EXN.phase==='intro'){
    const best=S.exa&&S.exa.a2!==undefined?S.exa.a2:null;
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('exams')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">نموذج امتحان A2</h2>
      <p class="lsub">على شكل امتحان Goethe A2 — ٤ أقسام</p></div></div>
    <div class="card" style="margin-top:12px">
      ${EXB_RAW.map(function(s){return `<div class="rowline"><b>${s.t}</b><span>${s.items.length} أسئلة</span></div>`}).join('')}
      <div class="rowline"><b>الوقت</b><span>٦٠ دقيقة</span></div>
      <div class="rowline"><b>النجاح</b><span>٦٠٪ في كل قسم</span></div>
      <div class="rowline"><b>أحسن نتيجة</b><span>${best===null?'—':best+' من '+EXB.length}</span></div>
    </div>
    <p class="small" style="margin-top:10px">ده نموذج تدريبي مبسّط، مش الامتحان الرسمي. العدّاد بيقف لما تخرج من الشاشة.</p>
    <button class="btn gold" style="margin-top:12px" onclick="exbStart()">${ic('cap',16)} ابدأ النموذج</button>
    </div>`;
  }
  if(EXN.phase==='done'){
    const r=exbScore(),p=pct(r.got,r.total);
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${r.pass?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(r.pass?'check':'target',48)}</div>
      <h2 style="margin:10px 0 2px">${r.got} من ${r.total}</h2>
      <p class="small">${r.pass?'نجحت في كل الأقسام':'محتاج تراجع الأقسام اللي تحت ٦٠٪'}</p>
    </div>
    <div class="card">
      ${r.secs.map(function(s){const ok=s.got/s.n>=0.6;return `<div class="rowline"><b>${s.t}</b><span style="color:${ok?'var(--ok)':'#ff9c9c'}">${s.got} من ${s.n} ${ok?'✓':'✗'}</span></div>`}).join('')}
      <div class="bar" style="margin:10px 0 4px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>الوقت المتبقي</b><span>${exbFmt(EXN.left)}</span></div>
    </div>
    ${r.wrong.length?`<p class="small" style="margin:14px 0 4px">${r.wrong.length} إجابة محتاجة مراجعة</p>`+r.wrong.map(function(w){return `<div class="card tight" style="margin-top:8px">
      <span class="pill">${w.it.sec.t}</span>
      ${w.it.say?`<p class="exatxt" style="margin-top:8px">${esc(w.it.say)}</p>`:''}${w.it.txt?`<p class="exatxt" style="margin-top:8px">${esc(w.it.txt)}</p>`:''}
      <p class="small" style="margin-top:6px">${esc(w.it.q)}</p>
      <div class="rowline" style="margin-top:6px"><b>الصح</b><span style="color:var(--ok)">${esc(w.it.o[w.it.a])}</span></div>
      <div class="rowline"><b>إجابتك</b><span style="color:#ffb3b3">${w.mine===undefined?'—':esc(w.it.o[w.mine])}</span></div>
    </div>`}).join(''):''}
    <button class="btn" style="margin-top:12px" onclick="exbStart()">${ic('refresh',16)} جرّب تاني</button>
    <button class="btn ghost" style="margin-top:8px" onclick="EXN.phase='intro';go('exams')">رجوع للامتحانات</button>
    </div>`;
  }
  const it=EXB[EXN.i],n=EXB.length;
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${it.sec.t} · سؤال ${EXN.i+1} من ${n}</p><b style="font-size:15px">نموذج A2</b></div>
    <span class="pill gold" style="font-size:14px;direction:ltr" id="exbtimer">${exbFmt(EXN.left)}</span>
  </div>
  <div class="bar"><i style="width:${pct(EXN.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <p class="small">${it.sec.d}</p>
    ${exbBox(it)}
    <p style="font-size:15px;margin:8px 0 0;color:var(--ink)">${esc(it.q)}</p>
    <div style="margin-top:12px">
      ${it.o.map(function(o,j){return `<button class="qopt ${EXN.pick===j?'sel':''}" onclick="exbPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v">${esc(o)}</span></button>`}).join('')}
    </div>
    <div class="actions" style="margin-top:12px"><button class="btn" onclick="exbNext()" ${EXN.pick===null?'style="opacity:.45"':''}>${EXN.i+1>=n?'سلّم الامتحان':'السؤال اللي بعده'}</button></div>
  </div>
  </div>`;
}

/* ---------- Goethe B1 model exam (v5.7) ---------- */
const EXC_RAW=[
 {k:'hor',t:'الاستماع',d:'اسمع الجملة (دوس على السماعة) واختار الإجابة الصح',items:[
  {say:'Die Besprechung wurde auf Donnerstag verschoben, weil der Chef krank ist.',q:'ليه اتأجل الاجتماع؟',o:['المدير مريض','القاعة محجوزة','الموظفين في إجازة','الميعاد غلط']},
  {say:'Wenn das Wetter schön ist, machen wir am Sonntag einen Ausflug an den See.',q:'هيعملوا إيه لو الجو حلو؟',o:['رحلة للبحيرة','يفضلوا في البيت','يروحوا السينما','يشتغلوا']},
  {say:'Ich hätte gern einen Tisch für vier Personen, möglichst am Fenster.',q:'عايز إيه بالظبط؟',o:['ترابيزة لأربعة جنب الشباك','أوضة لأربعة','تذكرتين','ترابيزة برة']},
  {say:'Der Zug nach Hamburg hat zwanzig Minuten Verspätung.',q:'إيه الخبر؟',o:['القطر متأخر ٢٠ دقيقة','القطر اتلغى','القطر بدري','القطر مزحوم']},
  {say:'Ich interessiere mich sehr für Geschichte, deshalb lese ich viele Bücher darüber.',q:'ليه بيقرا كتب كتير؟',o:['بيحب التاريخ','عنده امتحان','بيشتغل في مكتبة','مفيش تلفزيون']}]},
 {k:'les',t:'القراءة',d:'اقرا النص واختار الإجابة الصح',items:[
  {txt:'Sehr geehrte Damen und Herren, ich möchte mich um die Stelle als Assistent bewerben. Ich habe zwei Jahre Erfahrung.',q:'الكاتب عايز إيه؟',o:['يتقدم لوظيفة','يلغي حجز','يشتكي','يسأل عن سعر']},
  {txt:'Obwohl es stark regnete, ist Lena zur Arbeit gelaufen.',q:'لينا راحت الشغل إزاي؟',o:['مشي','بالعربية','بالقطر','بالأتوبيس']},
  {txt:'Das Paket kann bis zu sieben Tage im Geschäft abgeholt werden.',q:'الطرد بيستنى قد إيه؟',o:['سبع أيام','يومين','شهر','أسبوعين']},
  {txt:'Die Miete beträgt 650 Euro, die Nebenkosten sind nicht inbegriffen.',q:'إيه اللي مش في الإيجار؟',o:['المصاريف الإضافية','الأثاث','الإنترنت','الكراج']},
  {txt:'Man sollte viel Wasser trinken, damit man gesund bleibt.',q:'ليه نشرب مية كتير؟',o:['عشان نفضل أصحاء','عشان نخس','عشان نتعب','عشان الطقس']}]},
 {k:'sch',t:'الكتابة',d:'اختار الإجابة الصح لإكمال الجملة',items:[
  {txt:'Ich frage mich, ___ er morgen kommt.',q:'كمّل الجملة',o:['ob','dass','wenn','weil']},
  {txt:'Das ist der Mann, ___ neben mir wohnt.',q:'كمّل الجملة',o:['der','den','dem','das']},
  {txt:'Wenn ich Zeit ___, würde ich mehr reisen.',q:'كمّل الجملة',o:['hätte','habe','hatte','haben']},
  {txt:'Das Buch wird von vielen Menschen ___.',q:'كمّل الجملة',o:['gelesen','lesen','las','liest']},
  {txt:'Er interessiert sich ___ Musik.',q:'كمّل الجملة',o:['für','an','auf','mit']}]},
 {k:'spr',t:'الكلام',d:'اختار الرد المناسب',items:[
  {say:'Was halten Sie von diesem Vorschlag?',q:'اختار الرد المناسب',o:['Ich finde ihn sehr gut.','Ich bin vierzig.','Am Montag.','Ich wohne hier.']},
  {say:'Würden Sie bitte das Fenster schließen?',q:'اختار الرد المناسب',o:['Ja, natürlich.','Nein, ich bin Arzt.','Es ist halb zehn.','Ich heiße Max.']},
  {say:'Warum sind Sie zu spät gekommen?',q:'اختار الرد المناسب',o:['Der Bus hatte Verspätung.','Ich mag Kaffee.','Nächste Woche.','Zwei Brüder.']},
  {say:'Was sind Ihre Pläne für die Zukunft?',q:'اختار الرد المناسب',o:['Ich möchte Ingenieur werden.','Ich war gestern da.','Es regnet.','Mit dem Zug.']},
  {say:'Könnten Sie das bitte wiederholen?',q:'اختار الرد المناسب',o:['Gern, ich sage es noch einmal.','Ich bin müde.','Das kostet zehn Euro.','Heute Abend.']}]}
];
const EXC=(function(){
  let n=0;const flat=[];
  EXC_RAW.forEach(function(s,si){
    s.items.forEach(function(it,ii){
      const right=it.o[0];const o=it.o.slice();
      const pos=(n*3+1)%4;o.splice(0,1);o.splice(pos,0,right);
      flat.push({s:si,say:it.say||null,txt:it.txt||null,q:it.q,o:o,a:pos,sec:s});n++;
    });
  });
  return flat;
})();
const EXC_TIME=3600;
let EXD={phase:'intro',i:0,ans:[],left:EXC_TIME,pick:null};
let EXK=null;
function excFmt(sec){const m=Math.floor(sec/60),s=sec%60;return String(m).padStart(2,'0')+':'+String(s).padStart(2,'0')}
function excStart(){
  EXD={phase:'run',i:0,ans:[],left:EXC_TIME,pick:null};
  if(!EXK)EXK=setInterval(excTick,1000);
  if(route.v!=='exama3'){go('exama3');return}
  window.scrollTo(0,0);render();
}
function excTick(){
  if(route.v!=='exama3'||EXD.phase!=='run')return;
  EXD.left--;
  if(EXD.left<=0){EXD.left=0;excFinish();return}
  const el=document.getElementById('exctimer');if(el)el.textContent=excFmt(EXD.left);
}
function excPick(j){EXD.pick=j;render()}
function excNext(){
  if(EXD.pick===null)return;
  EXD.ans[EXD.i]=EXD.pick;EXD.pick=null;
  if(EXD.i+1>=EXC.length){excFinish();return}
  EXD.i++;window.scrollTo(0,0);render();
}
function excScore(){
  const secs=EXC_RAW.map(function(s){return {t:s.t,got:0,n:s.items.length}});
  const wrong=[];
  EXC.forEach(function(it,i){
    if(EXD.ans[i]===it.a)secs[it.s].got++;
    else wrong.push({it:it,mine:EXD.ans[i]});
  });
  const got=secs.reduce(function(a,s){return a+s.got},0);
  const pass=secs.every(function(s){return s.got/s.n>=0.6});
  return {secs:secs,got:got,total:EXC.length,pass:pass,wrong:wrong};
}
function excFinish(){
  EXD.phase='done';
  const r=excScore();
  if(!S.exa)S.exa={};
  if(S.exa.a3===undefined||r.got>S.exa.a3)S.exa.a3=r.got;
  S.xp+=r.got;S.lastStudy=today();save();
  window.scrollTo(0,0);render();
}
function excBox(it){
  return (it.say?`<div class="center" style="margin:6px 0 10px"><button class="btn ghost" style="width:auto;padding:10px 22px" onclick="speak('${esc(it.say).replace(/'/g,'&#39;')}')">${ic('speaker',18)} اسمع</button></div>`:'')+
    (it.txt?`<p class="exatxt">${esc(it.txt)}</p>`:'');
}
function viewExamA3(){
  if(EXD.phase==='intro'){
    const best=S.exa&&S.exa.a3!==undefined?S.exa.a3:null;
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('exams')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">نموذج امتحان B1</h2>
      <p class="lsub">على شكل امتحان Goethe B1 — ٤ أقسام</p></div></div>
    <div class="card" style="margin-top:12px">
      ${EXC_RAW.map(function(s){return `<div class="rowline"><b>${s.t}</b><span>${s.items.length} أسئلة</span></div>`}).join('')}
      <div class="rowline"><b>الوقت</b><span>٦٠ دقيقة</span></div>
      <div class="rowline"><b>النجاح</b><span>٦٠٪ في كل قسم</span></div>
      <div class="rowline"><b>أحسن نتيجة</b><span>${best===null?'—':best+' من '+EXC.length}</span></div>
    </div>
    <p class="small" style="margin-top:10px">ده نموذج تدريبي مبسّط، مش الامتحان الرسمي. العدّاد بيقف لما تخرج من الشاشة.</p>
    <button class="btn gold" style="margin-top:12px" onclick="excStart()">${ic('cap',16)} ابدأ النموذج</button>
    </div>`;
  }
  if(EXD.phase==='done'){
    const r=excScore(),p=pct(r.got,r.total);
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${r.pass?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(r.pass?'check':'target',48)}</div>
      <h2 style="margin:10px 0 2px">${r.got} من ${r.total}</h2>
      <p class="small">${r.pass?'نجحت في كل الأقسام':'محتاج تراجع الأقسام اللي تحت ٦٠٪'}</p>
    </div>
    <div class="card">
      ${r.secs.map(function(s){const ok=s.got/s.n>=0.6;return `<div class="rowline"><b>${s.t}</b><span style="color:${ok?'var(--ok)':'#ff9c9c'}">${s.got} من ${s.n} ${ok?'✓':'✗'}</span></div>`}).join('')}
      <div class="bar" style="margin:10px 0 4px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>الوقت المتبقي</b><span>${excFmt(EXD.left)}</span></div>
    </div>
    ${r.wrong.length?`<p class="small" style="margin:14px 0 4px">${r.wrong.length} إجابة محتاجة مراجعة</p>`+r.wrong.map(function(w){return `<div class="card tight" style="margin-top:8px">
      <span class="pill">${w.it.sec.t}</span>
      ${w.it.say?`<p class="exatxt" style="margin-top:8px">${esc(w.it.say)}</p>`:''}${w.it.txt?`<p class="exatxt" style="margin-top:8px">${esc(w.it.txt)}</p>`:''}
      <p class="small" style="margin-top:6px">${esc(w.it.q)}</p>
      <div class="rowline" style="margin-top:6px"><b>الصح</b><span style="color:var(--ok)">${esc(w.it.o[w.it.a])}</span></div>
      <div class="rowline"><b>إجابتك</b><span style="color:#ffb3b3">${w.mine===undefined?'—':esc(w.it.o[w.mine])}</span></div>
    </div>`}).join(''):''}
    <button class="btn" style="margin-top:12px" onclick="excStart()">${ic('refresh',16)} جرّب تاني</button>
    <button class="btn ghost" style="margin-top:8px" onclick="EXD.phase='intro';go('exams')">رجوع للامتحانات</button>
    </div>`;
  }
  const it=EXC[EXD.i],n=EXC.length;
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${it.sec.t} · سؤال ${EXD.i+1} من ${n}</p><b style="font-size:15px">نموذج B1</b></div>
    <span class="pill gold" style="font-size:14px;direction:ltr" id="exctimer">${excFmt(EXD.left)}</span>
  </div>
  <div class="bar"><i style="width:${pct(EXD.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <p class="small">${it.sec.d}</p>
    ${excBox(it)}
    <p style="font-size:15px;margin:8px 0 0;color:var(--ink)">${esc(it.q)}</p>
    <div style="margin-top:12px">
      ${it.o.map(function(o,j){return `<button class="qopt ${EXD.pick===j?'sel':''}" onclick="excPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v">${esc(o)}</span></button>`}).join('')}
    </div>
    <div class="actions" style="margin-top:12px"><button class="btn" onclick="excNext()" ${EXD.pick===null?'style="opacity:.45"':''}>${EXD.i+1>=n?'سلّم الامتحان':'السؤال اللي بعده'}</button></div>
  </div>
  </div>`;
}

/* ---------- Goethe B2 model exam (v5.8) ---------- */
const EXE_RAW=[
 {k:'hor',t:'الاستماع',d:'اسمع الجملة (دوس على السماعة) واختار الإجابة الصح',items:[
  {say:'Angesichts der steigenden Preise überlegt die Firma, die Produktion ins Ausland zu verlagern.',q:'الشركة بتفكر في إيه؟',o:['تنقل الإنتاج برة','تقفل الشركة','تخفض الأسعار','تشغّل ناس أكتر']},
  {say:'Nachdem er sein Studium abgeschlossen hatte, zog er nach Berlin, um dort zu arbeiten.',q:'راح برلين ليه؟',o:['عشان يشتغل','عشان يذاكر','عشان يتجوز','عشان يسافر منها']},
  {say:'Die Umfrage zeigt, dass immer mehr Menschen im Homeoffice arbeiten möchten.',q:'الاستطلاع بيبيّن إيه؟',o:['ناس أكتر عايزة تشتغل من البيت','الناس بترفض الشغل من البيت','الشغل في المكتب أحسن','مفيش اهتمام']},
  {say:'Ich hätte nicht gedacht, dass die Prüfung so schwer sein würde.',q:'رأيه في الامتحان؟',o:['طلع أصعب من المتوقع','كان سهل','كان طويل','اتلغى']},
  {say:'Trotz der Verspätung haben wir den Anschlusszug noch erreicht.',q:'حصل إيه في الآخر؟',o:['لحقوا القطر التاني','فاتهم القطر','رجعوا البيت','استنوا ساعة']}]},
 {k:'les',t:'القراءة',d:'اقرا النص واختار الإجابة الصح',items:[
  {txt:'Die Stadt plant, im nächsten Jahr mehr Radwege zu bauen, um den Autoverkehr zu reduzieren.',q:'هدف الخطة؟',o:['تقليل مرور العربيات','زيادة السياحة','بناء مدارس','رفع الضرائب']},
  {txt:'Obwohl das Gehalt gut ist, kündigt Jonas, weil er zu wenig Freizeit hat.',q:'ليه جوناس هيستقيل؟',o:['وقت فراغه قليل','المرتب قليل','المدير وحش','الشغل بعيد']},
  {txt:'Laut der Studie schlafen Jugendliche heute durchschnittlich eine Stunde weniger als vor zwanzig Jahren.',q:'الدراسة بتقول إيه؟',o:['المراهقين بينامو أقل','المراهقين بينامو أكتر','النوم مش مهم','مفيش فرق']},
  {txt:'Das Konzert wurde wegen des schlechten Wetters in die Halle verlegt.',q:'حصل إيه للحفلة؟',o:['اتنقلت جوه القاعة','اتلغت','اتأجلت شهر','اتعملت برة']},
  {txt:'Wer sich weiterbilden möchte, kann bei uns Abendkurse besuchen.',q:'الإعلان لمين؟',o:['اللي عايز يتعلم أكتر','اللي بيدور على شغل','الأطفال','السياح']}]},
 {k:'sch',t:'الكتابة',d:'اختار الإجابة الصح لإكمال الجملة',items:[
  {txt:'Er tat so, ___ er alles verstanden hätte.',q:'كمّل الجملة',o:['als ob','weil','damit','obwohl']},
  {txt:'Die Entscheidung, ___ wir gestern getroffen haben, war richtig.',q:'كمّل الجملة',o:['die','der','den','dem']},
  {txt:'Wäre ich früher aufgestanden, ___ ich den Zug nicht verpasst.',q:'كمّل الجملة',o:['hätte','habe','hatte','würde']},
  {txt:'Das Problem muss so schnell wie möglich ___ werden.',q:'كمّل الجملة',o:['gelöst','lösen','löste','löst']},
  {txt:'Sie freut sich ___ den Besuch ihrer Eltern.',q:'كمّل الجملة',o:['auf','an','über den','mit']}]},
 {k:'spr',t:'الكلام',d:'اختار الرد المناسب',items:[
  {say:'Inwiefern stimmen Sie dieser Meinung zu?',q:'اختار الرد المناسب',o:['Ich stimme ihr teilweise zu.','Ich komme aus Bonn.','Um zehn Uhr.','Das Wetter ist schön.']},
  {say:'Was würden Sie an meiner Stelle tun?',q:'اختار الرد المناسب',o:['Ich würde zuerst mit dem Chef sprechen.','Ich habe einen Hund.','Gestern Abend.','Zwei Stück, bitte.']},
  {say:'Wie beurteilen Sie die aktuelle Situation?',q:'اختار الرد المناسب',o:['Ich halte sie für schwierig.','Ich esse gern Fisch.','Mit dem Bus.','Ich heiße Sara.']},
  {say:'Hätten Sie etwas dagegen, wenn ich das Fenster öffne?',q:'اختار الرد المناسب',o:['Nein, gar nicht.','Ja, ich bin Student.','Heute Mittag.','Es kostet viel.']},
  {say:'Worauf legen Sie bei einem Arbeitsplatz besonderen Wert?',q:'اختار الرد المناسب',o:['Auf ein gutes Team.','Auf den Zug.','Auf Montag.','Auf meinen Bruder.']}]}
];
const EXE=(function(){
  let n=0;const flat=[];
  EXE_RAW.forEach(function(s,si){
    s.items.forEach(function(it,ii){
      const right=it.o[0];const o=it.o.slice();
      const pos=(n*3+1)%4;o.splice(0,1);o.splice(pos,0,right);
      flat.push({s:si,say:it.say||null,txt:it.txt||null,q:it.q,o:o,a:pos,sec:s});n++;
    });
  });
  return flat;
})();
const EXE_TIME=3600;
let EXF={phase:'intro',i:0,ans:[],left:EXE_TIME,pick:null};
let EXG=null;
function exeFmt(sec){const m=Math.floor(sec/60),s=sec%60;return String(m).padStart(2,'0')+':'+String(s).padStart(2,'0')}
function exeStart(){
  EXF={phase:'run',i:0,ans:[],left:EXE_TIME,pick:null};
  if(!EXG)EXG=setInterval(exeTick,1000);
  if(route.v!=='exama4'){go('exama4');return}
  window.scrollTo(0,0);render();
}
function exeTick(){
  if(route.v!=='exama4'||EXF.phase!=='run')return;
  EXF.left--;
  if(EXF.left<=0){EXF.left=0;exeFinish();return}
  const el=document.getElementById('exetimer');if(el)el.textContent=exeFmt(EXF.left);
}
function exePick(j){EXF.pick=j;render()}
function exeNext(){
  if(EXF.pick===null)return;
  EXF.ans[EXF.i]=EXF.pick;EXF.pick=null;
  if(EXF.i+1>=EXE.length){exeFinish();return}
  EXF.i++;window.scrollTo(0,0);render();
}
function exeScore(){
  const secs=EXE_RAW.map(function(s){return {t:s.t,got:0,n:s.items.length}});
  const wrong=[];
  EXE.forEach(function(it,i){
    if(EXF.ans[i]===it.a)secs[it.s].got++;
    else wrong.push({it:it,mine:EXF.ans[i]});
  });
  const got=secs.reduce(function(a,s){return a+s.got},0);
  const pass=secs.every(function(s){return s.got/s.n>=0.6});
  return {secs:secs,got:got,total:EXE.length,pass:pass,wrong:wrong};
}
function exeFinish(){
  EXF.phase='done';
  const r=exeScore();
  if(!S.exa)S.exa={};
  if(S.exa.a4===undefined||r.got>S.exa.a4)S.exa.a4=r.got;
  S.xp+=r.got;S.lastStudy=today();save();
  window.scrollTo(0,0);render();
}
function exeBox(it){
  return (it.say?`<div class="center" style="margin:6px 0 10px"><button class="btn ghost" style="width:auto;padding:10px 22px" onclick="speak('${esc(it.say).replace(/'/g,'&#39;')}')">${ic('speaker',18)} اسمع</button></div>`:'')+
    (it.txt?`<p class="exatxt">${esc(it.txt)}</p>`:'');
}
function viewExamA4(){
  if(EXF.phase==='intro'){
    const best=S.exa&&S.exa.a4!==undefined?S.exa.a4:null;
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('exams')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">نموذج امتحان B2</h2>
      <p class="lsub">على شكل امتحان Goethe B2 — ٤ أقسام</p></div></div>
    <div class="card" style="margin-top:12px">
      ${EXE_RAW.map(function(s){return `<div class="rowline"><b>${s.t}</b><span>${s.items.length} أسئلة</span></div>`}).join('')}
      <div class="rowline"><b>الوقت</b><span>٦٠ دقيقة</span></div>
      <div class="rowline"><b>النجاح</b><span>٦٠٪ في كل قسم</span></div>
      <div class="rowline"><b>أحسن نتيجة</b><span>${best===null?'—':best+' من '+EXE.length}</span></div>
    </div>
    <p class="small" style="margin-top:10px">ده نموذج تدريبي مبسّط، مش الامتحان الرسمي. العدّاد بيقف لما تخرج من الشاشة.</p>
    <button class="btn gold" style="margin-top:12px" onclick="exeStart()">${ic('cap',16)} ابدأ النموذج</button>
    </div>`;
  }
  if(EXF.phase==='done'){
    const r=exeScore(),p=pct(r.got,r.total);
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${r.pass?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(r.pass?'check':'target',48)}</div>
      <h2 style="margin:10px 0 2px">${r.got} من ${r.total}</h2>
      <p class="small">${r.pass?'نجحت في كل الأقسام':'محتاج تراجع الأقسام اللي تحت ٦٠٪'}</p>
    </div>
    <div class="card">
      ${r.secs.map(function(s){const ok=s.got/s.n>=0.6;return `<div class="rowline"><b>${s.t}</b><span style="color:${ok?'var(--ok)':'#ff9c9c'}">${s.got} من ${s.n} ${ok?'✓':'✗'}</span></div>`}).join('')}
      <div class="bar" style="margin:10px 0 4px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>الوقت المتبقي</b><span>${exeFmt(EXF.left)}</span></div>
    </div>
    ${r.wrong.length?`<p class="small" style="margin:14px 0 4px">${r.wrong.length} إجابة محتاجة مراجعة</p>`+r.wrong.map(function(w){return `<div class="card tight" style="margin-top:8px">
      <span class="pill">${w.it.sec.t}</span>
      ${w.it.say?`<p class="exatxt" style="margin-top:8px">${esc(w.it.say)}</p>`:''}${w.it.txt?`<p class="exatxt" style="margin-top:8px">${esc(w.it.txt)}</p>`:''}
      <p class="small" style="margin-top:6px">${esc(w.it.q)}</p>
      <div class="rowline" style="margin-top:6px"><b>الصح</b><span style="color:var(--ok)">${esc(w.it.o[w.it.a])}</span></div>
      <div class="rowline"><b>إجابتك</b><span style="color:#ffb3b3">${w.mine===undefined?'—':esc(w.it.o[w.mine])}</span></div>
    </div>`}).join(''):''}
    <button class="btn" style="margin-top:12px" onclick="exeStart()">${ic('refresh',16)} جرّب تاني</button>
    <button class="btn ghost" style="margin-top:8px" onclick="EXF.phase='intro';go('exams')">رجوع للامتحانات</button>
    </div>`;
  }
  const it=EXE[EXF.i],n=EXE.length;
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${it.sec.t} · سؤال ${EXF.i+1} من ${n}</p><b style="font-size:15px">نموذج B2</b></div>
    <span class="pill gold" style="font-size:14px;direction:ltr" id="exetimer">${exeFmt(EXF.left)}</span>
  </div>
  <div class="bar"><i style="width:${pct(EXF.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <p class="small">${it.sec.d}</p>
    ${exeBox(it)}
    <p style="font-size:15px;margin:8px 0 0;color:var(--ink)">${esc(it.q)}</p>
    <div style="margin-top:12px">
      ${it.o.map(function(o,j){return `<button class="qopt ${EXF.pick===j?'sel':''}" onclick="exePick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v">${esc(o)}</span></button>`}).join('')}
    </div>
    <div class="actions" style="margin-top:12px"><button class="btn" onclick="exeNext()" ${EXF.pick===null?'style="opacity:.45"':''}>${EXF.i+1>=n?'سلّم الامتحان':'السؤال اللي بعده'}</button></div>
  </div>
  </div>`;
}

/* ---------- Goethe C1 model exam (v5.9) ---------- */
const EXH_RAW=[
 {k:'hor',t:'الاستماع',d:'اسمع الجملة (دوس على السماعة) واختار الإجابة الصح',items:[
  {say:'Die Regierung sah sich gezwungen, die Maßnahmen zu lockern, da der Widerstand in der Bevölkerung stetig wuchs.',q:'ليه خففت الحكومة الإجراءات؟',o:['المعارضة الشعبية زادت','الاقتصاد اتحسن','الانتخابات قربت','المحاكم رفضت']},
  {say:'Der Autor stellt die These auf, dass technischer Fortschritt nicht zwangsläufig zu mehr Lebensqualität führt.',q:'إيه رأي الكاتب؟',o:['التقدم التقني مش دايمًا بيحسّن الحياة','التقنية دايمًا أحسن','التقنية خطر','مفيش علاقة خالص']},
  {say:'Hätte man die Warnungen ernst genommen, wäre das Unglück vermeidbar gewesen.',q:'المقصود إيه؟',o:['التحذيرات اتجاهلت والحادث كان ممكن يتفادى','الحادث مكانش متوقع','التحذيرات اتنفذت','الحادث مش خطير']},
  {say:'Die Verhandlungen scheiterten letztlich an unterschiedlichen Auffassungen über die Finanzierung.',q:'ليه فشلت المفاوضات؟',o:['اختلاف على التمويل','وقت قليل','المكان','المترجمين']},
  {say:'Je mehr man sich mit dem Thema beschäftigt, desto komplexer erscheint es.',q:'الجملة بتقول إيه؟',o:['كل ما تتعمق الموضوع بيبان أعقد','الموضوع بسيط','الموضوع ممل','محدش مهتم']}]},
 {k:'les',t:'القراءة',d:'اقرا النص واختار الإجابة الصح',items:[
  {txt:'Die Befürworter des Gesetzes argumentieren, es schütze Verbraucher, während Kritiker eine übermäßige Bürokratie befürchten.',q:'إيه تخوف المنتقدين؟',o:['بيروقراطية زيادة','أسعار أعلى','بطالة','تلوث']},
  {txt:'Entgegen den Erwartungen der Experten blieb die Arbeitslosigkeit im vergangenen Quartal stabil.',q:'إيه اللي حصل للبطالة؟',o:['فضلت ثابتة','زادت','قلّت بشدة','اختفت']},
  {txt:'Der Roman gilt als Meilenstein der Nachkriegsliteratur, obwohl er zunächst kaum Beachtung fand.',q:'اتقبل الرواية إزاي في الأول؟',o:['محدش اهتم بيها','اتحبت جدًا','اتمنعت','اتباعت كتير']},
  {txt:'Sofern keine Einwände vorliegen, gilt der Vertrag als verlängert.',q:'امتى العقد يتجدد؟',o:['لو مفيش اعتراض','لو اتدفع مبلغ','كل سنة بالضرورة','لو وقّع الطرفين من جديد']},
  {txt:'Die Studie räumt ein, dass die Stichprobe nicht repräsentativ ist.',q:'الدراسة بتعترف بإيه؟',o:['العينة مش ممثلة','النتائج خاطئة','التمويل ناقص','الوقت ضيق']}]},
 {k:'sch',t:'الكتابة',d:'اختار الإجابة الصح لإكمال الجملة',items:[
  {txt:'Er behauptet, den Bericht nie ___ zu haben.',q:'كمّل الجملة',o:['gelesen','lesen','las','gelest']},
  {txt:'Die Frage, ___ sich viele Wissenschaftler beschäftigen, ist noch offen.',q:'كمّل الجملة',o:['mit der','der','den','mit dem']},
  {txt:'___ der hohen Kosten wurde das Projekt fortgesetzt.',q:'كمّل الجملة',o:['Trotz','Wegen','Während','Seit']},
  {txt:'Es wird erwartet, dass die Preise weiter ___.',q:'كمّل الجملة',o:['steigen','gestiegen','stiegen sind','steigt']},
  {txt:'Das Gutachten, ___ Ergebnisse überraschten, wurde veröffentlicht.',q:'كمّل الجملة',o:['dessen','deren','das','dem']}]},
 {k:'spr',t:'الكلام',d:'اختار الرد المناسب',items:[
  {say:'Wie ließe sich dieses Problem Ihrer Meinung nach nachhaltig lösen?',q:'اختار الرد المناسب',o:['Meiner Ansicht nach braucht es langfristige Investitionen.','Ich wohne seit drei Jahren hier.','Das war gestern.','Ich trinke Tee.']},
  {say:'Würden Sie sagen, dass die Vorteile die Nachteile überwiegen?',q:'اختار الرد المناسب',o:['Im Großen und Ganzen ja, allerdings gibt es Ausnahmen.','Ich habe zwei Katzen.','Am Bahnhof.','Es ist kalt.']},
  {say:'Könnten Sie Ihren Standpunkt noch etwas ausführen?',q:'اختار الرد المناسب',o:['Gern, ich möchte das anhand eines Beispiels erläutern.','Ich bin Student.','Nein, danke, ich habe Hunger.','Mit dem Auto.']},
  {say:'Inwieweit hat sich Ihre Einstellung dazu verändert?',q:'اختار الرد المناسب',o:['Ich sehe es inzwischen deutlich kritischer.','Ich komme aus Ägypten.','Um acht Uhr.','Das kostet viel.']},
  {say:'Was spricht Ihrer Ansicht nach gegen diesen Plan?',q:'اختار الرد المناسب',o:['Vor allem die hohen Kosten.','Mein Name ist Ali.','Nächste Woche.','Ich bin müde.']}]}
];
const EXH=(function(){
  let n=0;const flat=[];
  EXH_RAW.forEach(function(s,si){
    s.items.forEach(function(it,ii){
      const right=it.o[0];const o=it.o.slice();
      const pos=(n*3+1)%4;o.splice(0,1);o.splice(pos,0,right);
      flat.push({s:si,say:it.say||null,txt:it.txt||null,q:it.q,o:o,a:pos,sec:s});n++;
    });
  });
  return flat;
})();
const EXH_TIME=3600;
let EXQ={phase:'intro',i:0,ans:[],left:EXH_TIME,pick:null};
let EXL=null;
function exhFmt(sec){const m=Math.floor(sec/60),s=sec%60;return String(m).padStart(2,'0')+':'+String(s).padStart(2,'0')}
function exhStart(){
  EXQ={phase:'run',i:0,ans:[],left:EXH_TIME,pick:null};
  if(!EXL)EXL=setInterval(exhTick,1000);
  if(route.v!=='exama5'){go('exama5');return}
  window.scrollTo(0,0);render();
}
function exhTick(){
  if(route.v!=='exama5'||EXQ.phase!=='run')return;
  EXQ.left--;
  if(EXQ.left<=0){EXQ.left=0;exhFinish();return}
  const el=document.getElementById('exhtimer');if(el)el.textContent=exhFmt(EXQ.left);
}
function exhPick(j){EXQ.pick=j;render()}
function exhNext(){
  if(EXQ.pick===null)return;
  EXQ.ans[EXQ.i]=EXQ.pick;EXQ.pick=null;
  if(EXQ.i+1>=EXH.length){exhFinish();return}
  EXQ.i++;window.scrollTo(0,0);render();
}
function exhScore(){
  const secs=EXH_RAW.map(function(s){return {t:s.t,got:0,n:s.items.length}});
  const wrong=[];
  EXH.forEach(function(it,i){
    if(EXQ.ans[i]===it.a)secs[it.s].got++;
    else wrong.push({it:it,mine:EXQ.ans[i]});
  });
  const got=secs.reduce(function(a,s){return a+s.got},0);
  const pass=secs.every(function(s){return s.got/s.n>=0.6});
  return {secs:secs,got:got,total:EXH.length,pass:pass,wrong:wrong};
}
function exhFinish(){
  EXQ.phase='done';
  const r=exhScore();
  if(!S.exa)S.exa={};
  if(S.exa.a5===undefined||r.got>S.exa.a5)S.exa.a5=r.got;
  S.xp+=r.got;S.lastStudy=today();save();
  window.scrollTo(0,0);render();
}
function exhBox(it){
  return (it.say?`<div class="center" style="margin:6px 0 10px"><button class="btn ghost" style="width:auto;padding:10px 22px" onclick="speak('${esc(it.say).replace(/'/g,'&#39;')}')">${ic('speaker',18)} اسمع</button></div>`:'')+
    (it.txt?`<p class="exatxt">${esc(it.txt)}</p>`:'');
}
function viewExamA5(){
  if(EXQ.phase==='intro'){
    const best=S.exa&&S.exa.a5!==undefined?S.exa.a5:null;
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('exams')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">نموذج امتحان C1</h2>
      <p class="lsub">على شكل امتحان Goethe C1 — ٤ أقسام</p></div></div>
    <div class="card" style="margin-top:12px">
      ${EXH_RAW.map(function(s){return `<div class="rowline"><b>${s.t}</b><span>${s.items.length} أسئلة</span></div>`}).join('')}
      <div class="rowline"><b>الوقت</b><span>٦٠ دقيقة</span></div>
      <div class="rowline"><b>النجاح</b><span>٦٠٪ في كل قسم</span></div>
      <div class="rowline"><b>أحسن نتيجة</b><span>${best===null?'—':best+' من '+EXH.length}</span></div>
    </div>
    <p class="small" style="margin-top:10px">ده نموذج تدريبي مبسّط، مش الامتحان الرسمي. العدّاد بيقف لما تخرج من الشاشة.</p>
    <button class="btn gold" style="margin-top:12px" onclick="exhStart()">${ic('cap',16)} ابدأ النموذج</button>
    </div>`;
  }
  if(EXQ.phase==='done'){
    const r=exhScore(),p=pct(r.got,r.total);
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${r.pass?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(r.pass?'check':'target',48)}</div>
      <h2 style="margin:10px 0 2px">${r.got} من ${r.total}</h2>
      <p class="small">${r.pass?'نجحت في كل الأقسام':'محتاج تراجع الأقسام اللي تحت ٦٠٪'}</p>
    </div>
    <div class="card">
      ${r.secs.map(function(s){const ok=s.got/s.n>=0.6;return `<div class="rowline"><b>${s.t}</b><span style="color:${ok?'var(--ok)':'#ff9c9c'}">${s.got} من ${s.n} ${ok?'✓':'✗'}</span></div>`}).join('')}
      <div class="bar" style="margin:10px 0 4px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>الوقت المتبقي</b><span>${exhFmt(EXQ.left)}</span></div>
    </div>
    ${r.wrong.length?`<p class="small" style="margin:14px 0 4px">${r.wrong.length} إجابة محتاجة مراجعة</p>`+r.wrong.map(function(w){return `<div class="card tight" style="margin-top:8px">
      <span class="pill">${w.it.sec.t}</span>
      ${w.it.say?`<p class="exatxt" style="margin-top:8px">${esc(w.it.say)}</p>`:''}${w.it.txt?`<p class="exatxt" style="margin-top:8px">${esc(w.it.txt)}</p>`:''}
      <p class="small" style="margin-top:6px">${esc(w.it.q)}</p>
      <div class="rowline" style="margin-top:6px"><b>الصح</b><span style="color:var(--ok)">${esc(w.it.o[w.it.a])}</span></div>
      <div class="rowline"><b>إجابتك</b><span style="color:#ffb3b3">${w.mine===undefined?'—':esc(w.it.o[w.mine])}</span></div>
    </div>`}).join(''):''}
    <button class="btn" style="margin-top:12px" onclick="exhStart()">${ic('refresh',16)} جرّب تاني</button>
    <button class="btn ghost" style="margin-top:8px" onclick="EXQ.phase='intro';go('exams')">رجوع للامتحانات</button>
    </div>`;
  }
  const it=EXH[EXQ.i],n=EXH.length;
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${it.sec.t} · سؤال ${EXQ.i+1} من ${n}</p><b style="font-size:15px">نموذج C1</b></div>
    <span class="pill gold" style="font-size:14px;direction:ltr" id="exhtimer">${exhFmt(EXQ.left)}</span>
  </div>
  <div class="bar"><i style="width:${pct(EXQ.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <p class="small">${it.sec.d}</p>
    ${exhBox(it)}
    <p style="font-size:15px;margin:8px 0 0;color:var(--ink)">${esc(it.q)}</p>
    <div style="margin-top:12px">
      ${it.o.map(function(o,j){return `<button class="qopt ${EXQ.pick===j?'sel':''}" onclick="exhPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v">${esc(o)}</span></button>`}).join('')}
    </div>
    <div class="actions" style="margin-top:12px"><button class="btn" onclick="exhNext()" ${EXQ.pick===null?'style="opacity:.45"':''}>${EXQ.i+1>=n?'سلّم الامتحان':'السؤال اللي بعده'}</button></div>
  </div>
  </div>`;
}

/* ---------- Goethe C2 model exam (v6.0) ---------- */
const EXR_RAW=[
 {k:'hor',t:'الاستماع',d:'اسمع الجملة (دوس على السماعة) واختار الإجابة الصح',items:[
  {say:'Wenngleich die Studie methodische Schwächen aufweist, liefert sie dennoch aufschlussreiche Erkenntnisse.',q:'إيه تقييم الدراسة؟',o:['ضعيفة منهجيًا لكن مفيدة','ممتازة من كل ناحية','عديمة القيمة','لسه ما اتنشرتش']},
  {say:'Es bedarf keiner besonderen Gelehrsamkeit, um zu erkennen, dass die Argumentation lückenhaft ist.',q:'المتكلم شايف الحجة إزاي؟',o:['فيها ثغرات واضحة','محكمة','معقدة جدًا','جديدة']},
  {say:'Man wird dem Autor schwerlich vorwerfen können, er habe die Quellen vernachlässigt.',q:'المقصود إيه؟',o:['صعب نلوم الكاتب على إهمال المصادر','الكاتب أهمل المصادر','مفيش مصادر','المصادر قديمة']},
  {say:'Die Ergebnisse lassen sich allenfalls bedingt auf andere Länder übertragen.',q:'إمكانية تعميم النتائج؟',o:['محدودة','كاملة','مستحيلة تمامًا','مش معروفة']},
  {say:'Statt die Ursachen zu beheben, beschränkt man sich darauf, die Symptome zu bekämpfen.',q:'إيه المشكلة في النهج؟',o:['بيعالج الأعراض مش الأسباب','بيتجاهل الأعراض','بيكلف كتير','بياخد وقت طويل']}]},
 {k:'les',t:'القراءة',d:'اقرا النص واختار الإجابة الصح',items:[
  {txt:'Der Verfasser plädiert für eine differenzierte Betrachtung, ohne dabei die Komplexität des Sachverhalts zu verharmlosen.',q:'إيه موقف الكاتب؟',o:['نظرة متعمقة من غير تبسيط','رفض الموضوع كله','تأييد مطلق','تجاهل التعقيد']},
  {txt:'Die Reform stieß auf breite Ablehnung, wiewohl ihre Notwendigkeit weitgehend unbestritten war.',q:'إيه المفارقة؟',o:['الإصلاح ضروري ومع ذلك اترفض','الإصلاح اتقبل بسرعة','الإصلاح مش ضروري','محدش عرف عنه']},
  {txt:'Es liegt auf der Hand, dass kurzfristige Gewinne nicht auf Kosten der Nachhaltigkeit erzielt werden dürfen.',q:'الفكرة الأساسية؟',o:['الاستدامة قبل المكاسب السريعة','المكاسب السريعة أهم','الاستدامة غالية','مفيش حل']},
  {txt:'Die These wurde in der Fachwelt kontrovers diskutiert, zumal die Datengrundlage dürftig war.',q:'ليه الجدل؟',o:['البيانات ضعيفة','التمويل كبير','الكاتب مشهور','النشر متأخر']},
  {txt:'Ungeachtet aller Bedenken wurde das Vorhaben zügig umgesetzt.',q:'اتنفذ المشروع إزاي؟',o:['بسرعة رغم التحفظات','ببطء','اتلغى','اتأجل']}]},
 {k:'sch',t:'الكتابة',d:'اختار الإجابة الصح لإكمال الجملة',items:[
  {txt:'Hätte er rechtzeitig reagiert, ___ der Schaden geringer gewesen.',q:'كمّل الجملة',o:['wäre','hätte','würde','ist']},
  {txt:'Er verhielt sich, als ___ nichts geschehen.',q:'كمّل الجملة',o:['wäre','ist','sei gewesen','hat']},
  {txt:'Die Bedingungen, unter ___ das Abkommen zustande kam, sind umstritten.',q:'كمّل الجملة',o:['denen','die','welcher','dem']},
  {txt:'Seine Ausführungen ___ den Eindruck, als wolle er ablenken.',q:'كمّل الجملة',o:['erwecken','erregen','erheben','erziehen']},
  {txt:'Man kann ihm nicht ___, dass er sich nicht bemüht hätte.',q:'كمّل الجملة',o:['vorwerfen','vorlegen','vorführen','vorbereiten']}]},
 {k:'spr',t:'الكلام',d:'اختار الرد المناسب',items:[
  {say:'Wie beurteilen Sie die Tragweite dieser Entscheidung?',q:'اختار الرد المناسب',o:['Ich halte sie für folgenreicher, als man gemeinhin annimmt.','Ich habe sie gestern gesehen.','Sie wohnt in Wien.','Es regnet seit Tagen.']},
  {say:'Inwiefern ließe sich Ihr Argument empirisch untermauern?',q:'اختار الرد المناسب',o:['Durch längsschnittliche Daten, sofern verfügbar.','Mit dem Zug um acht.','Ich bin sehr müde.','Ja, bitte einen Kaffee.']},
  {say:'Räumen Sie ein, dass es Gegenargumente gibt?',q:'اختار الرد المناسب',o:['Durchaus, doch sie überzeugen mich nicht.','Nein, ich bin Lehrer.','Das kostet zehn Euro.','Am Wochenende.']},
  {say:'Was erwidern Sie auf diesen Einwand?',q:'اختار الرد المناسب',o:['Er trifft zu, greift aber zu kurz.','Ich heiße Karim.','Nächsten Monat.','Mit meiner Familie.']},
  {say:'Würden Sie Ihre Position noch einmal präzisieren?',q:'اختار الرد المناسب',o:['Gern: Mir geht es vor allem um die langfristigen Folgen.','Ich komme aus Kairo.','Das Buch liegt dort.','Heute ist Mittwoch.']}]}
];
const EXR=(function(){
  let n=0;const flat=[];
  EXR_RAW.forEach(function(s,si){
    s.items.forEach(function(it,ii){
      const right=it.o[0];const o=it.o.slice();
      const pos=(n*3+1)%4;o.splice(0,1);o.splice(pos,0,right);
      flat.push({s:si,say:it.say||null,txt:it.txt||null,q:it.q,o:o,a:pos,sec:s});n++;
    });
  });
  return flat;
})();
const EXR_TIME=3600;
let EXS={phase:'intro',i:0,ans:[],left:EXR_TIME,pick:null};
let EXT=null;
function exrFmt(sec){const m=Math.floor(sec/60),s=sec%60;return String(m).padStart(2,'0')+':'+String(s).padStart(2,'0')}
function exrStart(){
  EXS={phase:'run',i:0,ans:[],left:EXR_TIME,pick:null};
  if(!EXT)EXT=setInterval(exrTick,1000);
  if(route.v!=='exama6'){go('exama6');return}
  window.scrollTo(0,0);render();
}
function exrTick(){
  if(route.v!=='exama6'||EXS.phase!=='run')return;
  EXS.left--;
  if(EXS.left<=0){EXS.left=0;exrFinish();return}
  const el=document.getElementById('exrtimer');if(el)el.textContent=exrFmt(EXS.left);
}
function exrPick(j){EXS.pick=j;render()}
function exrNext(){
  if(EXS.pick===null)return;
  EXS.ans[EXS.i]=EXS.pick;EXS.pick=null;
  if(EXS.i+1>=EXR.length){exrFinish();return}
  EXS.i++;window.scrollTo(0,0);render();
}
function exrScore(){
  const secs=EXR_RAW.map(function(s){return {t:s.t,got:0,n:s.items.length}});
  const wrong=[];
  EXR.forEach(function(it,i){
    if(EXS.ans[i]===it.a)secs[it.s].got++;
    else wrong.push({it:it,mine:EXS.ans[i]});
  });
  const got=secs.reduce(function(a,s){return a+s.got},0);
  const pass=secs.every(function(s){return s.got/s.n>=0.6});
  return {secs:secs,got:got,total:EXR.length,pass:pass,wrong:wrong};
}
function exrFinish(){
  EXS.phase='done';
  const r=exrScore();
  if(!S.exa)S.exa={};
  if(S.exa.a6===undefined||r.got>S.exa.a6)S.exa.a6=r.got;
  S.xp+=r.got;S.lastStudy=today();save();
  window.scrollTo(0,0);render();
}
function exrBox(it){
  return (it.say?`<div class="center" style="margin:6px 0 10px"><button class="btn ghost" style="width:auto;padding:10px 22px" onclick="speak('${esc(it.say).replace(/'/g,'&#39;')}')">${ic('speaker',18)} اسمع</button></div>`:'')+
    (it.txt?`<p class="exatxt">${esc(it.txt)}</p>`:'');
}
function viewExamA6(){
  if(EXS.phase==='intro'){
    const best=S.exa&&S.exa.a6!==undefined?S.exa.a6:null;
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('exams')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">نموذج امتحان C2</h2>
      <p class="lsub">على شكل امتحان Goethe C2 — ٤ أقسام</p></div></div>
    <div class="card" style="margin-top:12px">
      ${EXR_RAW.map(function(s){return `<div class="rowline"><b>${s.t}</b><span>${s.items.length} أسئلة</span></div>`}).join('')}
      <div class="rowline"><b>الوقت</b><span>٦٠ دقيقة</span></div>
      <div class="rowline"><b>النجاح</b><span>٦٠٪ في كل قسم</span></div>
      <div class="rowline"><b>أحسن نتيجة</b><span>${best===null?'—':best+' من '+EXR.length}</span></div>
    </div>
    <p class="small" style="margin-top:10px">ده نموذج تدريبي مبسّط، مش الامتحان الرسمي. العدّاد بيقف لما تخرج من الشاشة.</p>
    <button class="btn gold" style="margin-top:12px" onclick="exrStart()">${ic('cap',16)} ابدأ النموذج</button>
    </div>`;
  }
  if(EXS.phase==='done'){
    const r=exrScore(),p=pct(r.got,r.total);
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${r.pass?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(r.pass?'check':'target',48)}</div>
      <h2 style="margin:10px 0 2px">${r.got} من ${r.total}</h2>
      <p class="small">${r.pass?'نجحت في كل الأقسام':'محتاج تراجع الأقسام اللي تحت ٦٠٪'}</p>
    </div>
    <div class="card">
      ${r.secs.map(function(s){const ok=s.got/s.n>=0.6;return `<div class="rowline"><b>${s.t}</b><span style="color:${ok?'var(--ok)':'#ff9c9c'}">${s.got} من ${s.n} ${ok?'✓':'✗'}</span></div>`}).join('')}
      <div class="bar" style="margin:10px 0 4px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>الوقت المتبقي</b><span>${exrFmt(EXS.left)}</span></div>
    </div>
    ${r.wrong.length?`<p class="small" style="margin:14px 0 4px">${r.wrong.length} إجابة محتاجة مراجعة</p>`+r.wrong.map(function(w){return `<div class="card tight" style="margin-top:8px">
      <span class="pill">${w.it.sec.t}</span>
      ${w.it.say?`<p class="exatxt" style="margin-top:8px">${esc(w.it.say)}</p>`:''}${w.it.txt?`<p class="exatxt" style="margin-top:8px">${esc(w.it.txt)}</p>`:''}
      <p class="small" style="margin-top:6px">${esc(w.it.q)}</p>
      <div class="rowline" style="margin-top:6px"><b>الصح</b><span style="color:var(--ok)">${esc(w.it.o[w.it.a])}</span></div>
      <div class="rowline"><b>إجابتك</b><span style="color:#ffb3b3">${w.mine===undefined?'—':esc(w.it.o[w.mine])}</span></div>
    </div>`}).join(''):''}
    <button class="btn" style="margin-top:12px" onclick="exrStart()">${ic('refresh',16)} جرّب تاني</button>
    <button class="btn ghost" style="margin-top:8px" onclick="EXS.phase='intro';go('exams')">رجوع للامتحانات</button>
    </div>`;
  }
  const it=EXR[EXS.i],n=EXR.length;
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${it.sec.t} · سؤال ${EXS.i+1} من ${n}</p><b style="font-size:15px">نموذج C2</b></div>
    <span class="pill gold" style="font-size:14px;direction:ltr" id="exrtimer">${exrFmt(EXS.left)}</span>
  </div>
  <div class="bar"><i style="width:${pct(EXS.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <p class="small">${it.sec.d}</p>
    ${exrBox(it)}
    <p style="font-size:15px;margin:8px 0 0;color:var(--ink)">${esc(it.q)}</p>
    <div style="margin-top:12px">
      ${it.o.map(function(o,j){return `<button class="qopt ${EXS.pick===j?'sel':''}" onclick="exrPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v">${esc(o)}</span></button>`}).join('')}
    </div>
    <div class="actions" style="margin-top:12px"><button class="btn" onclick="exrNext()" ${EXS.pick===null?'style="opacity:.45"':''}>${EXS.i+1>=n?'سلّم الامتحان':'السؤال اللي بعده'}</button></div>
  </div>
  </div>`;
}

/* ---------- Academic vocabulary (v6.1) ---------- */
const ACV_RAW=[
'der|Ansatz|منهج / مدخل|Der Autor wählt einen neuen Ansatz.',
'die|Annahme|افتراض|Diese Annahme ist nicht belegt.',
'die|Aussage|تصريح / عبارة|Die Aussage der Studie ist eindeutig.',
'die|Bedeutung|أهمية / معنى|Die Bedeutung dieses Themas wächst.',
'der|Beleg|دليل / مستند|Für diese These fehlt ein Beleg.',
'der|Beitrag|مساهمة|Sie leistet einen wichtigen Beitrag.',
'der|Bereich|مجال|In diesem Bereich gibt es viel Forschung.',
'die|Bewertung|تقييم|Die Bewertung erfolgt nach klaren Kriterien.',
'der|Einfluss|تأثير|Der Einfluss der Medien ist groß.',
'die|Entwicklung|تطوّر|Die Entwicklung verläuft sehr schnell.',
'das|Ergebnis|نتيجة|Das Ergebnis überrascht viele Forscher.',
'die|Erkenntnis|معرفة / استنتاج|Die Studie liefert neue Erkenntnisse.',
'der|Faktor|عامل|Zeit ist ein wichtiger Faktor.',
'die|Folge|عاقبة / نتيجة لاحقة|Die Folgen sind noch unklar.',
'die|Forschung|بحث علمي|Die Forschung wird vom Staat gefördert.',
'die|Frage|سؤال / قضية|Die Frage bleibt offen.',
'die|Funktion|وظيفة|Welche Funktion hat dieses Gesetz?',
'die|Gesellschaft|مجتمع|Die Gesellschaft verändert sich.',
'der|Grund|سبب|Es gibt mehrere Gründe dafür.',
'die|Grundlage|أساس|Die Daten sind die Grundlage der Analyse.',
'die|Hypothese|فرضية|Die Hypothese wurde bestätigt.',
'die|Information|معلومة|Wir brauchen mehr Informationen.',
'der|Inhalt|محتوى|Der Inhalt des Textes ist komplex.',
'die|Kritik|نقد|Die Kritik an der Methode ist berechtigt.',
'die|Lösung|حل|Eine einfache Lösung gibt es nicht.',
'die|Maßnahme|إجراء|Die Regierung beschließt neue Maßnahmen.',
'die|Methode|طريقة / منهجية|Die Methode ist weit verbreitet.',
'das|Merkmal|سمة / خاصية|Ein typisches Merkmal ist die Vielfalt.',
'das|Modell|نموذج|Das Modell erklärt das Verhalten.',
'der|Nachweis|إثبات|Ein Nachweis ist schwer zu erbringen.',
'der|Nutzen|فائدة|Der Nutzen ist größer als die Kosten.',
'das|Phänomen|ظاهرة|Das Phänomen ist weltweit bekannt.',
'das|Problem|مشكلة|Das Problem betrifft viele Menschen.',
'der|Prozess|عملية|Der Prozess dauert mehrere Monate.',
'die|Quelle|مصدر|Jede Quelle muss angegeben werden.',
'die|Rolle|دور|Die Rolle der Familie ist wichtig.',
'die|Studie|دراسة|Die Studie umfasst tausend Personen.',
'die|Theorie|نظرية|Die Theorie wurde widerlegt.',
'die|These|أطروحة / ادّعاء|Er stellt eine mutige These auf.',
'die|Ursache|سبب جذري|Die Ursache ist bis heute unbekannt.',
'die|Veränderung|تغيّر|Die Veränderung ist deutlich sichtbar.',
'der|Vergleich|مقارنة|Im Vergleich zu früher ist es besser.',
'der|Verlauf|مسار / سير|Im Verlauf der Studie änderte sich viel.',
'der|Vorteil|ميزة|Der größte Vorteil ist die Zeitersparnis.',
'der|Nachteil|عيب|Ein Nachteil sind die hohen Kosten.',
'die|Voraussetzung|شرط مسبق|Gute Kenntnisse sind eine Voraussetzung.',
'der|Zusammenhang|علاقة / سياق|Es besteht ein Zusammenhang zwischen beiden.',
'der|Zweck|غرض|Der Zweck der Übung ist klar.',
'das|Ziel|هدف|Unser Ziel ist eine bessere Qualität.',
'-|analysieren|يحلّل|Wir analysieren die Daten genau.',
'-|bestätigen|يؤكّد|Die Ergebnisse bestätigen die Annahme.',
'-|beweisen|يُثبت|Das lässt sich leicht beweisen.',
'-|darstellen|يعرض / يمثّل|Die Grafik stellt die Entwicklung dar.',
'-|entwickeln|يطوّر|Man entwickelt ein neues Verfahren.',
'-|erklären|يشرح|Die Forscherin erklärt den Zusammenhang.',
'-|untersuchen|يفحص / يبحث|Man untersucht die Ursachen.',
'-|vergleichen|يقارن|Wir vergleichen beide Ergebnisse.',
'-|verbessern|يحسّن|Man will die Methode verbessern.',
'-|zusammenfassen|يلخّص|Bitte fasse den Text kurz zusammen.',
'-|berücksichtigen|يأخذ في الاعتبار|Das muss man berücksichtigen.',
'-|beeinflussen|يؤثّر في|Das Wetter beeinflusst die Stimmung.',
'-|fördern|يدعم / يشجّع|Der Staat fördert die Forschung.',
'-|erheblich|ملحوظ / كبير|Der Unterschied ist erheblich.'
];
const ACV=ACV_RAW.map(function(r){const p=r.split('|');return {art:p[0]==='-'?'':p[0],de:p[1],ar:p[2],ex:p[3]}});
let ACVS={mode:'list',open:-1,qi:0,score:0,pick:null,q:[]};
function acvKnown(){if(!S.acv)S.acv={known:{},best:0};return S.acv}
function acvLabel(w){return (w.art?w.art+' ':'')+w.de}
function acvToggle(i){ACVS.open=ACVS.open===i?-1:i;render()}
function acvMark(i){const a=acvKnown();if(a.known[i])delete a.known[i];else{a.known[i]=1;S.xp+=1}save();render()}
function acvQuizStart(){
  const a=acvKnown();
  const ids=ACV.map(function(w,i){return i});
  const unk=ids.filter(function(i){return !a.known[i]});
  const pool=(unk.length>=10?unk:ids);
  const start=(a.round||0)*10%pool.length;
  const pick=[];for(let k=0;k<10;k++)pick.push(pool[(start+k)%pool.length]);
  a.round=(a.round||0)+1;save();
  ACVS.q=pick.map(function(i,n){
    const opts=[i];let s=(i*7+n*3+1)%ACV.length,g=0;
    while(opts.length<4&&g<200){s=(s+11)%ACV.length;g++;if(opts.indexOf(s)<0&&ACV[s].art===ACV[i].art)opts.push(s)}
    while(opts.length<4){s=(s+1)%ACV.length;if(opts.indexOf(s)<0)opts.push(s)}
    const pos=(n*3+i)%4;opts.splice(0,1);opts.splice(pos,0,i);
    return {w:i,o:opts,a:pos};
  });
  ACVS.mode='quiz';ACVS.qi=0;ACVS.score=0;ACVS.pick=null;
  if(route.v!=='acadvocab'){go('acadvocab');return}
  render();
}
function acvPick(j){if(ACVS.pick!==null)return;ACVS.pick=j;if(j===ACVS.q[ACVS.qi].a){ACVS.score++;S.xp+=2;save()}render()}
function acvNext(){
  if(ACVS.pick===null)return;
  if(ACVS.qi+1>=ACVS.q.length){ACVS.mode='res';const a=acvKnown();if(ACVS.score>(a.best||0))a.best=ACVS.score;save();render();return}
  ACVS.qi++;ACVS.pick=null;window.scrollTo(0,0);render();
}
function viewAcadVocab(){
  const a=acvKnown(),n=ACV.length,kc=Object.keys(a.known).length;
  if(ACVS.mode==='quiz'){
    const q=ACVS.q[ACVS.qi],w=ACV[q.w];
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="ACVS.mode='list';render()">›</button>
      <div><h2 class="ltitle" style="font-size:19px">اختبار المفردات</h2><p class="lsub">سؤال ${ACVS.qi+1} من ${q?ACVS.q.length:0}</p></div></div>
    <div class="bar" style="margin-top:10px"><i style="width:${pct(ACVS.qi,ACVS.q.length)}%"></i></div>
    <div class="card" style="margin-top:12px">
      <p class="small">إيه معنى الكلمة دي؟</p>
      <p class="exatxt" style="font-size:20px;text-align:center">${esc(acvLabel(w))}</p>
      <div style="margin-top:12px">
      ${q.o.map(function(oi,j){
        let cls='qopt';
        if(ACVS.pick!==null){if(j===q.a)cls+=' ok';else if(j===ACVS.pick)cls+=' bad'}
        return `<button class="${cls}" onclick="acvPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v">${esc(ACV[oi].ar)}</span></button>`}).join('')}
      </div>
      ${ACVS.pick!==null?`<p class="small" style="margin-top:10px;direction:ltr;text-align:left">${esc(w.ex)}</p>`:''}
      <div class="actions" style="margin-top:12px"><button class="btn" onclick="acvNext()" ${ACVS.pick===null?'style="opacity:.45"':''}>${ACVS.qi+1>=ACVS.q.length?'شوف النتيجة':'السؤال اللي بعده'}</button></div>
    </div></div>`;
  }
  if(ACVS.mode==='res'){
    return `<div class="wrap"><div class="center" style="padding:24px 0 8px">
      <div style="color:var(--gold);display:flex;justify-content:center">${ic('target',48)}</div>
      <h2 style="margin:10px 0 2px">${ACVS.score} من ${ACVS.q.length}</h2>
      <p class="small">أحسن نتيجة: ${a.best} من ${ACVS.q.length}</p></div>
      <button class="btn" onclick="acvQuizStart()">اختبار جديد</button>
      <button class="btn ghost" style="margin-top:8px" onclick="ACVS.mode='list';render()">رجوع للقائمة</button></div>`;
  }
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">مفردات أكاديمية</h2><p class="lsub">${n} كلمة للمستوى B2 وC1</p></div></div>
  <div class="card" style="margin-top:12px">
    <div class="rowline"><b>الكلمات اللي حفظتها</b><span>${kc} من ${n}</span></div>
    <div class="bar" style="margin:10px 0 4px"><i style="width:${pct(kc,n)}%"></i></div>
  </div>
  <button class="btn gold" style="margin-top:12px" onclick="acvQuizStart()">${ic('target',16)} ابدأ اختبار ١٠ أسئلة</button>
  <p class="small" style="margin:12px 0 4px">دوس على الكلمة تشوف المثال، وعلّم اللي حفظته</p>
  ${ACV.map(function(w,i){
    const open=ACVS.open===i,k=a.known[i];
    return `<div class="card tight" style="margin-top:8px;${k?'border-color:var(--ok)':''}">
      <div onclick="acvToggle(${i})" style="display:flex;justify-content:space-between;align-items:center;gap:10px;cursor:pointer">
        <b style="direction:ltr;font-size:16px">${esc(acvLabel(w))}</b><span class="small">${esc(w.ar)}</span></div>
      ${open?`<p class="exatxt" style="margin-top:8px">${esc(w.ex)}</p>
        <div style="display:flex;gap:8px;margin-top:8px"><button class="btn ghost" style="flex:1;padding:9px" onclick="speak('${esc(w.de).replace(/'/g,'&#39;')}',0.85)">${ic('speaker',16)} اسمع</button>
        <button class="btn ${k?'ghost':''}" style="flex:1;padding:9px" onclick="acvMark(${i})">${k?'شيل العلامة':'حفظتها'}</button></div>`:''}
    </div>`}).join('')}
  </div>`;
}

/* ---------- Picture flashcards (v6.2) ---------- */
const PIC_SVG={
haus:'<path d="M8 30 32 10l24 20"/><path d="M14 27v26h36V27"/><path d="M27 53V38h10v15"/>',
baum:'<circle cx="32" cy="24" r="16"/><path d="M32 40v16M26 56h12"/>',
sonne:'<circle cx="32" cy="32" r="10"/><path d="M32 6v8M32 50v8M6 32h8M50 32h8M13 13l6 6M45 45l6 6M13 51l6-6M45 19l6-6"/>',
mond:'<path d="M42 10a22 22 0 1 0 12 30A18 18 0 0 1 42 10z"/>',
stern:'<path d="M32 7l7 17 18 2-14 12 5 18-16-10-16 10 5-18L7 26l18-2z"/>',
auto:'<path d="M6 40v-8l8-3 8-10h20l8 10 8 3v8z"/><circle cx="19" cy="42" r="5"/><circle cx="46" cy="42" r="5"/>',
buch:'<path d="M32 14C26 10 16 10 8 12v38c8-2 18-2 24 2 6-4 16-4 24-2V12c-8-2-18-2-24 2z"/><path d="M32 14v38"/>',
herz:'<path d="M32 54C8 38 8 16 21 14c6-1 10 3 11 7 1-4 5-8 11-7 13 2 13 24-11 40z"/>',
blume:'<circle cx="32" cy="22" r="6"/><circle cx="32" cy="9" r="5"/><circle cx="32" cy="35" r="5"/><circle cx="19" cy="22" r="5"/><circle cx="45" cy="22" r="5"/><path d="M32 40v18M32 50c-6-6-12-4-14-2M32 48c6-6 12-4 14-2"/>',
apfel:'<path d="M32 22c-6-6-20-4-20 12 0 12 8 22 14 22 3 0 4-1 6-1s3 1 6 1c6 0 14-10 14-22 0-16-14-18-20-12z"/><path d="M32 22c0-6 2-10 6-13"/>',
uhr:'<circle cx="32" cy="32" r="23"/><path d="M32 17v16l10 6"/>',
schluessel:'<circle cx="19" cy="32" r="10"/><path d="M29 32h28M48 32v9M56 32v7"/>',
tasse:'<path d="M12 22h32v18c0 8-6 14-16 14s-16-6-16-14z"/><path d="M44 27h5c5 0 5 11 0 11h-5"/><path d="M22 10c-3 3 3 5 0 8M31 10c-3 3 3 5 0 8"/>',
fisch:'<path d="M6 32c10-16 28-16 38 0-10 16-28 16-38 0z"/><path d="M44 32l14-10v20z"/><circle cx="19" cy="29" r="2"/>',
berg:'<path d="M4 54 24 18l12 20 8-12 16 28z"/><path d="M19 28l5 5 5-5"/>',
wolke:'<path d="M18 46c-8 0-12-5-12-10 0-6 5-10 11-10 2-8 9-12 17-12 9 0 16 6 17 14 6 0 11 4 11 9 0 5-4 9-10 9z"/>',
fahrrad:'<circle cx="14" cy="42" r="10"/><circle cx="50" cy="42" r="10"/><path d="M14 42l12-20h18l6 20M26 22l10 20h-22M22 16h8M44 22l-3-6h6"/>',
tisch:'<path d="M8 20h48M14 20v34M50 20v34"/>',
stuhl:'<path d="M18 8v46M18 32h26v22M44 32v22M18 32V8"/>',
brot:'<path d="M8 36c0-12 10-20 24-20s24 8 24 20v14H8z"/><path d="M22 28l4 6M34 26l4 6M44 30l3 5"/>',
lampe:'<path d="M18 30 26 10h12l8 20z"/><path d="M32 30v22M22 54h20"/>',
telefon:'<rect x="18" y="6" width="28" height="52" rx="5"/><path d="M28 50h8"/>',
schiff:'<path d="M6 38h52l-8 14H14z"/><path d="M32 8v30M32 10l16 18H32M32 14 18 28h14"/>'
};
const PIC=[
['haus','das','Haus','بيت'],['baum','der','Baum','شجرة'],['sonne','die','Sonne','شمس'],['mond','der','Mond','قمر'],
['stern','der','Stern','نجمة'],['auto','das','Auto','عربية'],['buch','das','Buch','كتاب'],['herz','das','Herz','قلب'],
['blume','die','Blume','وردة'],['apfel','der','Apfel','تفاحة'],['uhr','die','Uhr','ساعة'],['schluessel','der','Schlüssel','مفتاح'],
['tasse','die','Tasse','فنجان'],['fisch','der','Fisch','سمكة'],['berg','der','Berg','جبل'],['wolke','die','Wolke','سحابة'],
['fahrrad','das','Fahrrad','عجلة'],['tisch','der','Tisch','ترابيزة'],['stuhl','der','Stuhl','كرسي'],['brot','das','Brot','عيش'],
['lampe','die','Lampe','لمبة'],['telefon','das','Telefon','تليفون'],['schiff','das','Schiff','مركب']
].map(function(r){return {k:r[0],art:r[1],de:r[2],ar:r[3]}});
let PICS={mode:'grid',open:-1,qi:0,score:0,pick:null,q:[]};
function picSvg(k,sz){return `<svg viewBox="0 0 64 64" width="${sz}" height="${sz}" fill="none" stroke="var(--gold)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">${PIC_SVG[k]}</svg>`}
function picOpen(i){PICS.open=PICS.open===i?-1:i;render()}
function picQuizStart(){
  const a=S.pic||(S.pic={best:0,round:0});
  const start=(a.round*8)%PIC.length;a.round++;save();
  PICS.q=[];
  for(let n=0;n<8;n++){
    const i=(start+n)%PIC.length;const opts=[i];let s=(i*5+n*7+3)%PIC.length;
    while(opts.length<4){s=(s+3)%PIC.length;if(opts.indexOf(s)<0)opts.push(s)}
    const pos=(n*3+i)%4;opts.splice(0,1);opts.splice(pos,0,i);
    PICS.q.push({w:i,o:opts,a:pos});
  }
  PICS.mode='quiz';PICS.qi=0;PICS.score=0;PICS.pick=null;render();
}
function picPick(j){if(PICS.pick!==null)return;PICS.pick=j;if(j===PICS.q[PICS.qi].a){PICS.score++;S.xp+=2;save()}render()}
function picNext(){
  if(PICS.pick===null)return;
  if(PICS.qi+1>=PICS.q.length){PICS.mode='res';const a=S.pic;if(PICS.score>a.best)a.best=PICS.score;save();render();return}
  PICS.qi++;PICS.pick=null;render();
}
function viewPicCards(){
  if(PICS.mode==='quiz'){
    const q=PICS.q[PICS.qi],w=PIC[q.w];
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="PICS.mode='grid';render()">›</button>
      <div><h2 class="ltitle" style="font-size:19px">إيه الكلمة؟</h2><p class="lsub">سؤال ${PICS.qi+1} من ${PICS.q.length}</p></div></div>
    <div class="bar" style="margin-top:10px"><i style="width:${pct(PICS.qi,PICS.q.length)}%"></i></div>
    <div class="card" style="margin-top:12px"><div style="display:flex;justify-content:center;padding:6px 0 12px">${picSvg(w.k,110)}</div>
      ${q.o.map(function(oi,j){let cls='qopt';if(PICS.pick!==null){if(j===q.a)cls+=' ok';else if(j===PICS.pick)cls+=' bad'}
        return `<button class="${cls}" onclick="picPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v" style="direction:ltr">${esc(PIC[oi].art+' '+PIC[oi].de)}</span></button>`}).join('')}
      <div class="actions" style="margin-top:12px"><button class="btn" onclick="picNext()" ${PICS.pick===null?'style="opacity:.45"':''}>${PICS.qi+1>=PICS.q.length?'شوف النتيجة':'السؤال اللي بعده'}</button></div>
    </div></div>`;
  }
  if(PICS.mode==='res'){
    const a=S.pic;
    return `<div class="wrap"><div class="center" style="padding:24px 0 8px"><div style="color:var(--gold);display:flex;justify-content:center">${ic('target',48)}</div>
      <h2 style="margin:10px 0 2px">${PICS.score} من ${PICS.q.length}</h2><p class="small">أحسن نتيجة: ${a.best} من ${PICS.q.length}</p></div>
      <button class="btn" onclick="picQuizStart()">اختبار جديد</button>
      <button class="btn ghost" style="margin-top:8px" onclick="PICS.mode='grid';render()">رجوع للبطاقات</button></div>`;
  }
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">بطاقات بالصور</h2><p class="lsub">${PIC.length} كلمة بالصورة والمقال</p></div></div>
  <button class="btn gold" style="margin-top:12px" onclick="picQuizStart()">${ic('target',16)} ابدأ اختبار ٨ أسئلة</button>
  <p class="small" style="margin:12px 0 6px">دوس على أي بطاقة تشوف الكلمة</p>
  <div style="display:grid;grid-template-columns:repeat(2,1fr);gap:10px;align-items:start">
  ${PIC.map(function(w,i){const o=PICS.open===i;
    return `<div class="card tight" onclick="picOpen(${i})" style="text-align:center;cursor:pointer;margin:0;padding:12px 8px">
      <div style="display:flex;justify-content:center">${picSvg(w.k,72)}</div>
      ${o?`<b style="direction:ltr;display:block;margin-top:6px;font-size:16px">${esc(w.art+' '+w.de)}</b><span class="small">${esc(w.ar)}</span>
        <div style="margin-top:6px"><button class="btn ghost" style="padding:6px 10px;width:auto" onclick="event.stopPropagation();speak('${esc(w.art+' '+w.de)}',0.85)">${ic('speaker',16)}</button></div>`
        :`<span class="small" style="display:block;margin-top:8px">؟</span>`}
    </div>`}).join('')}
  </div></div>`;
}

/* ---------- article trainer (v6.3) ---------- */
let AKS={mode:'home',qi:0,score:0,pick:null,q:[],lvl:'all'};
function akPool(){
  const seen={};const out=[];
  allVocab().forEach(function(v){
    const m=/^(der|die|das)\s+([^\s,\/(]+)/i.exec(String(v.de).trim());
    if(!m)return;const k=m[2].toLowerCase();if(seen[k])return;seen[k]=1;
    if(AKS.lvl!=='all'&&v.level!==AKS.lvl)return;
    out.push({art:m[1].toLowerCase(),de:m[2],ar:v.ar,level:v.level});
  });
  return out;
}
function akHint(w){
  const d=w.de.toLowerCase();
  if(/(ung|heit|keit|schaft|tion|tät|ik|ur)$/.test(d))return 'النهاية دي غالبًا مع die';
  if(/(chen|lein|ment|um)$/.test(d))return 'النهاية دي غالبًا مع das';
  if(/(ismus|ling|er)$/.test(d))return 'النهاية دي غالبًا مع der';
  return 'مفيش قاعدة واضحة، احفظ الكلمة مع المقال';
}
function akStart(l){
  if(l)AKS.lvl=l;
  const p=akPool();const a=S.ak||(S.ak={best:0,round:0,total:0,right:0});
  const n=Math.min(10,p.length);const step=7;let s=(a.round*13)%p.length;a.round++;save();
  AKS.q=[];const used={};
  for(let i=0;i<n;i++){while(used[s])s=(s+1)%p.length;used[s]=1;AKS.q.push(p[s]);s=(s+step)%p.length}
  AKS.mode='quiz';AKS.qi=0;AKS.score=0;AKS.pick=null;render();
}
function akPick(x){
  if(AKS.pick!==null)return;AKS.pick=x;const w=AKS.q[AKS.qi];const a=S.ak;a.total++;
  if(x===w.art){AKS.score++;a.right++;S.xp+=2}
  save();render();
}
function akNext(){
  if(AKS.pick===null)return;
  if(AKS.qi+1>=AKS.q.length){AKS.mode='res';const a=S.ak;if(AKS.score>a.best)a.best=AKS.score;save();render();return}
  AKS.qi++;AKS.pick=null;render();
}
function viewArtikel(){
  const ART=['der','die','das'];
  if(AKS.mode==='quiz'){
    const w=AKS.q[AKS.qi];
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="AKS.mode='home';render()">›</button>
      <div><h2 class="ltitle" style="font-size:19px">der · die · das</h2><p class="lsub">سؤال ${AKS.qi+1} من ${AKS.q.length}</p></div></div>
    <div class="bar" style="margin-top:10px"><i style="width:${pct(AKS.qi,AKS.q.length)}%"></i></div>
    <div class="card center" style="margin-top:12px">
      <p class="small">المقال الصح لكلمة:</p>
      <h2 style="direction:ltr;margin:6px 0 2px;font-size:30px">${esc(w.de)}</h2>
      <p class="small">${esc(w.ar)}</p>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:14px">
      ${ART.map(function(x){let cls='qopt';if(AKS.pick!==null){if(x===w.art)cls+=' ok';else if(x===AKS.pick)cls+=' bad'}
        return `<button class="${cls}" style="justify-content:center;direction:ltr" onclick="akPick('${x}')"><span class="v" style="font-weight:800;font-size:18px">${x}</span></button>`}).join('')}
      </div>
      ${AKS.pick!==null?`<p class="small" style="margin-top:12px">${AKS.pick===w.art?'صح!':'الصح: '+esc(w.art)+' '+esc(w.de)}</p><p class="small" style="color:var(--gold)">${akHint(w)}</p>`:''}
      <div class="actions" style="margin-top:12px"><button class="btn" onclick="akNext()" ${AKS.pick===null?'style="opacity:.45"':''}>${AKS.qi+1>=AKS.q.length?'شوف النتيجة':'السؤال اللي بعده'}</button></div>
    </div></div>`;
  }
  if(AKS.mode==='res'){
    const a=S.ak;
    return `<div class="wrap"><div class="center" style="padding:24px 0 8px"><div style="color:var(--gold);display:flex;justify-content:center">${ic('target',48)}</div>
      <h2 style="margin:10px 0 2px">${AKS.score} من ${AKS.q.length}</h2><p class="small">أحسن نتيجة: ${a.best} من ${AKS.q.length}</p></div>
      <button class="btn" onclick="akStart()">جولة جديدة</button>
      <button class="btn ghost" style="margin-top:8px" onclick="AKS.mode='home';render()">رجوع</button></div>`;
  }
  const a=S.ak||{best:0,total:0,right:0};
  const pr=a.total?Math.round(a.right*100/a.total):0;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">مدرّب المقالات</h2><p class="lsub">der · die · das من كلمات دروسك</p></div></div>
  <div class="card" style="margin-top:12px"><p class="small">المقال بيتحفظ مع الكلمة، فتدرّب عليه. اختر المستوى وابدأ جولة ١٠ أسئلة.</p>
    <p class="small" style="margin-top:6px">دقتك الكلية: ${pr}% (${a.right} من ${a.total})</p></div>
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:12px">
  ${['all','A1','A2','B1','B2','C1','C2'].map(function(l){return `<button class="btn ${AKS.lvl===l?'gold':'ghost'}" style="padding:10px 4px" onclick="AKS.lvl='${l}';render()">${l==='all'?'الكل':l}</button>`}).join('')}
  </div>
  <button class="btn gold" style="margin-top:14px" onclick="akStart()">${ic('target',16)} ابدأ جولة (${akPool().length} كلمة متاحة)</button>
  </div>`;
}

/* ---------- preposition trainer (v6.4) ---------- */
const PRP=[
['Ich warte ___ den Bus.',['auf','an','für','bei'],0,'warten auf + Akkusativ','بستنى الأتوبيس'],
['Er denkt oft ___ seine Familie.',['an','auf','von','über'],0,'denken an + Akkusativ','بيفكر في عيلته'],
['Wir sprechen ___ das Wetter.',['über','von','an','zu'],0,'sprechen über + Akkusativ','بنتكلم عن الطقس'],
['Sie interessiert sich ___ Musik.',['für','an','auf','mit'],0,'sich interessieren für','مهتمة بالموسيقى'],
['Ich freue mich ___ das Wochenende.',['auf','über','an','für'],0,'sich freuen auf (شيء جاي)','مبسوط بانتظار الويك إند'],
['Er hat Angst ___ dem Hund.',['vor','von','an','bei'],0,'Angst haben vor + Dativ','خايف من الكلب'],
['Ich komme ___ Ägypten.',['aus','von','nach','bei'],0,'aus + بلد المنشأ','جاي من مصر'],
['Wir fahren ___ Berlin.',['nach','in','zu','an'],0,'nach + مدينة بدون مقال','رايحين برلين'],
['Ich gehe ___ Arzt.',['zum','im','am','beim'],0,'zu + Dativ (zum = zu dem)','رايح للدكتور'],
['Er ist ___ der Arbeit.',['bei','in','an','zu'],0,'bei der Arbeit','في الشغل'],
['Das Buch liegt ___ dem Tisch.',['auf','in','über','an'],0,'auf + Dativ للسطح','الكتاب على الترابيزة'],
['Das Bild hängt ___ der Wand.',['an','auf','in','über'],0,'an + Dativ للحيط','الصورة معلقة على الحيط'],
['Ich fahre ___ dem Zug.',['mit','von','bei','nach'],0,'mit + Dativ للمواصلات','بسافر بالقطار'],
['Das Geschenk ist ___ dich.',['für','zu','an','bei'],0,'für + Akkusativ','الهدية ليك'],
['Wir arbeiten ___ Montag bis Freitag.',['von','ab','seit','auf'],0,'von ... bis','من الاثنين للجمعة'],
['Ich wohne ___ drei Jahren hier.',['seit','vor','für','ab'],0,'seit + Dativ (مدة مستمرة)','ساكن هنا من ٣ سنين'],
['Der Film beginnt ___ acht Uhr.',['um','in','an','bei'],0,'um + الساعة','الفيلم يبدأ الساعة ٨'],
['Wir treffen uns ___ Sonntag.',['am','im','um','zu'],0,'am + يوم','هنتقابل يوم الأحد'],
['Es regnet ___ Winter oft.',['im','am','um','zu'],0,'im + فصل/شهر','بتمطر كتير في الشتا'],
['Er träumt ___ einem Haus.',['von','an','für','auf'],0,'träumen von','بيحلم ببيت'],
['Ich bin ___ der Prüfung nervös.',['vor','bei','für','zu'],0,'vor der Prüfung','متوتر قبل الامتحان'],
['Sie ist verliebt ___ ihn.',['in','an','auf','für'],0,'verliebt in + Akkusativ','بتحبه'],
['Wir sind ___ dem Ergebnis zufrieden.',['mit','von','über','an'],0,'zufrieden mit','راضيين عن النتيجة'],
['Er ist stolz ___ seinen Sohn.',['auf','über','für','an'],0,'stolz auf + Akkusativ','فخور بابنه']
].map(function(r){return {s:r[0],o:r[1],a:r[2],r:r[3],ar:r[4]}});
let PRPS={mode:'home',qi:0,score:0,pick:null,q:[]};
function prpStart(){
  const a=S.prp||(S.prp={best:0,round:0});
  const n=8,start=(a.round*8)%PRP.length;a.round++;save();
  PRPS.q=[];
  for(let i=0;i<n;i++){
    const it=PRP[(start+i)%PRP.length];const pos=(i*3+start)%4;
    const wrong=it.o.slice(1);const opts=wrong.slice();opts.splice(pos,0,it.o[0]);
    PRPS.q.push({s:it.s,o:opts,a:pos,r:it.r,ar:it.ar});
  }
  PRPS.mode='quiz';PRPS.qi=0;PRPS.score=0;PRPS.pick=null;render();
}
function prpPick(j){if(PRPS.pick!==null)return;PRPS.pick=j;if(j===PRPS.q[PRPS.qi].a){PRPS.score++;S.xp+=2}save();render()}
function prpNext(){
  if(PRPS.pick===null)return;
  if(PRPS.qi+1>=PRPS.q.length){PRPS.mode='res';const a=S.prp;if(PRPS.score>a.best)a.best=PRPS.score;save();render();return}
  PRPS.qi++;PRPS.pick=null;render();
}
function viewPrep(){
  if(PRPS.mode==='quiz'){
    const q=PRPS.q[PRPS.qi];
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="PRPS.mode='home';render()">›</button>
      <div><h2 class="ltitle" style="font-size:19px">حروف الجر</h2><p class="lsub">سؤال ${PRPS.qi+1} من ${PRPS.q.length}</p></div></div>
    <div class="bar" style="margin-top:10px"><i style="width:${pct(PRPS.qi,PRPS.q.length)}%"></i></div>
    <div class="card" style="margin-top:12px"><h3 style="direction:ltr;text-align:center;margin:6px 0 14px;font-size:20px">${esc(q.s)}</h3>
      ${q.o.map(function(o,j){let cls='qopt';if(PRPS.pick!==null){if(j===q.a)cls+=' ok';else if(j===PRPS.pick)cls+=' bad'}
        return `<button class="${cls}" onclick="prpPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v" style="direction:ltr">${esc(o)}</span></button>`}).join('')}
      ${PRPS.pick!==null?`<p class="small" style="margin-top:10px">${esc(q.ar)}</p><p class="small" style="color:var(--gold);direction:ltr;text-align:center">${esc(q.r)}</p>`:''}
      <div class="actions" style="margin-top:12px"><button class="btn" onclick="prpNext()" ${PRPS.pick===null?'style="opacity:.45"':''}>${PRPS.qi+1>=PRPS.q.length?'شوف النتيجة':'السؤال اللي بعده'}</button></div>
    </div></div>`;
  }
  if(PRPS.mode==='res'){
    const a=S.prp;
    return `<div class="wrap"><div class="center" style="padding:24px 0 8px"><div style="color:var(--gold);display:flex;justify-content:center">${ic('target',48)}</div>
      <h2 style="margin:10px 0 2px">${PRPS.score} من ${PRPS.q.length}</h2><p class="small">أحسن نتيجة: ${a.best} من ${PRPS.q.length}</p></div>
      <button class="btn" onclick="prpStart()">جولة جديدة</button>
      <button class="btn ghost" style="margin-top:8px" onclick="PRPS.mode='home';render()">رجوع</button></div>`;
  }
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">مدرّب حروف الجر</h2><p class="lsub">${PRP.length} جملة مع القاعدة بالعربي</p></div></div>
  <div class="card" style="margin-top:12px"><p class="small">حروف الجر أصعب حاجة في الألماني. كل جملة بتوريك الحرف الصح والقاعدة وراه.</p></div>
  <button class="btn gold" style="margin-top:14px" onclick="prpStart()">${ic('target',16)} ابدأ جولة ٨ أسئلة</button></div>`;
}

/* ---------- daily reminder (v1.6) ---------- */
function remDef(){return {on:true,time:'19:00',lastNotified:null}}
function rem(){if(!S.rem)S.rem=remDef();if(!S.rem.time)S.rem.time='19:00';return S.rem}
function doneToday(){return S.lastStudy===today()}
function markStudy(){S.lastStudy=today();save()}
function fmtTime(hm){
  const p=String(hm||'19:00').split(':');
  let h=parseInt(p[0],10);const m=p[1]||'00';
  const sfx=h<12?'ص':'م';
  h=h%12;if(h===0)h=12;
  return h+':'+m+' '+sfx;
}
function notifState(){
  if(!('Notification' in window))return 'unsupported';
  return Notification.permission;
}
function askNotif(){
  if(!('Notification' in window)){toast('المتصفح ده مابيدعمش الإشعارات');return}
  Notification.requestPermission().then(function(p){
    toast(p==='granted'?'الإشعارات اتفعّلت':'الإشعارات مرفوضة من المتصفح');
    render();
  }).catch(function(){toast('مش قادر أطلب إذن الإشعارات')});
}
function setRemTime(v){rem().time=v||'19:00';save();toast('التذكير اتظبط على '+fmtTime(rem().time));render()}
function toggleRem(){const r=rem();r.on=!r.on;save();toast(r.on?'التذكير اليومي اتفعّل':'التذكير اليومي اتقفل');render()}
function checkReminder(){
  const r=rem();
  if(!r.on)return;
  const t=today();
  if(r.lastNotified===t)return;
  const now=new Date();
  const hm=String(now.getHours()).padStart(2,'0')+':'+String(now.getMinutes()).padStart(2,'0');
  if(hm<r.time)return;
  r.lastNotified=t;save();
  if(doneToday())return;
  toast('تذكير: لسه ماذاكرتش النهارده — 10 دقايق تكفي');
  if(notifState()==='granted'){
    try{new Notification('Weg · تذكير',{body:'لسه ماذاكرتش النهارده. درس واحد أو 5 كلمات مراجعة وخلاص.',icon:'icon-192.png',tag:'weg-daily'})}catch(e){}
  }
}
function viewReminder(){
  const r=rem(),st=notifState();
  const stTxt=st==='granted'?'مفعّلة':st==='denied'?'مرفوضة من المتصفح':st==='default'?'لسه مطلبتش إذن':'المتصفح مابيدعمهاش';
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
  <h2 class="ltitle" style="font-size:19px">تذكير يومي</h2></div>
  <p class="small">تذكير واحد في اليوم يخليك ماتكسرش السلسلة. التطبيق بيفكّرك أول ما تفتحه بعد الميعاد لو لسه ماذاكرتش.</p>
  <div class="card">
    <div class="rowline"><b>الحالة</b><span>${r.on?'مفتوح':'مقفول'}</span></div>
    <div class="rowline"><b>الميعاد</b><span>${fmtTime(r.time)}</span></div>
    <div class="rowline"><b>النهارده</b><span>${doneToday()?'ذاكرت ✓':'لسه ماذاكرتش'}</span></div>
    <div class="rowline"><b>إشعارات المتصفح</b><span>${stTxt}</span></div>
  </div>
  <div class="card tight" style="margin-top:12px">
    <b style="font-size:13.5px">وقت التذكير</b>
    <div style="display:flex;align-items:center;gap:10px;margin-top:8px">
      <input type="time" value="${esc(r.time)}" onchange="setRemTime(this.value)">
      <button class="btn ghost" style="flex:1" onclick="toggleRem()">${r.on?'اقفل التذكير':'فعّل التذكير'}</button>
    </div>
  </div>
  <div class="card tight" style="margin-top:12px">
    <b style="font-size:13.5px">إشعار من المتصفح</b>
    <p style="margin-top:6px">الإشعار بيظهر لما التطبيق مفتوح (أو مثبت وفي الخلفية على أندرويد). من غير سيرفر مفيش إشعار والتطبيق مقفول تمامًا — ده بيجي في نسخة لاحقة.</p>
    ${st==='granted'
      ?`<div class="flash" style="margin-top:10px">الإشعارات مفعّلة ✓</div>`
      :`<button class="btn gold" style="margin-top:10px" onclick="askNotif()">${ic('bell',16)} فعّل الإشعارات</button>`}
  </div>
  <p class="small center" style="margin-top:14px">${r.on?'هنفكّرك كل يوم الساعة '+fmtTime(r.time):'التذكير مقفول دلوقتي'}</p>
  </div>`;
}

/* ---------- weekly stats (v1.7) ---------- */
const WDAYS=['أحد','إثن','ثلا','أرب','خمي','جمع','سبت'];
function logInc(k,n){
  const t=today();
  if(!S.log)S.log={};
  const d=S.log[t]||{l:0,w:0,q:0,r:0};
  d[k]=(d[k]||0)+(n===undefined?1:n);
  S.log[t]=d;
  save();
}
function dayTotal(d){return d?(d.l||0)+(d.w||0)+(d.q||0)+(d.r||0)+(d.s||0):0}
function last7(){
  const out=[];
  for(let i=6;i>=0;i--){
    const dt=new Date();dt.setHours(12,0,0,0);dt.setDate(dt.getDate()-i);
    const key=dt.toISOString().slice(0,10);
    const rec=(S.log||{})[key]||{l:0,w:0,q:0,r:0};
    out.push({key:key,label:WDAYS[dt.getDay()],v:dayTotal(rec),rec:rec,isToday:i===0});
  }
  return out;
}
function weekTotals(){
  const days=last7(),tot={l:0,w:0,q:0,r:0,s:0};
  days.forEach(d=>{tot.l+=d.rec.l||0;tot.w+=d.rec.w||0;tot.q+=d.rec.q||0;tot.r+=d.rec.r||0;tot.s+=d.rec.s||0});
  return tot;
}
function viewStats(){
  const days=last7(),tot=weekTotals();
  const maxv=Math.max(1,...days.map(d=>d.v));
  const active=days.filter(d=>d.v>0).length;
  const best=days.slice().sort((a,b)=>b.v-a.v)[0];
  const totalAll=tot.l+tot.w+tot.q+tot.r+tot.s;
  const summary=totalAll===0
    ? 'لسه مفيش نشاط الأسبوع ده. ابدأ درس واحد النهارده والسجل هيتعبى لوحده.'
    : 'الأسبوع ده: '+tot.l+' درس · '+tot.w+' كلمة جديدة · '+tot.q+' إجابة اختبار · '+tot.r+' مراجعة'+(best.v>0?' — أفضل يوم '+best.label:'');
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
  <h2 class="ltitle" style="font-size:19px">إحصائيات الأسبوع</h2></div>
  <p class="small">كل نشاط بيتسجل لوحده: درس خلصته، كلمة حفظتها، سؤال اختبار، أو كلمة راجعتها.</p>
  <div class="card" style="margin-top:12px">
    <div style="display:flex;align-items:center;justify-content:space-between">
      <b style="font-size:14px">آخر 7 أيام</b>
      <span class="pill">${active} من 7 أيام نشاط</span>
    </div>
    <div style="display:flex;gap:6px;align-items:flex-end;height:120px;margin-top:14px">
      ${days.map(d=>{
        const h=d.v?Math.max(8,Math.round(d.v/maxv*100)):4;
        return `<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;height:100%;justify-content:flex-end">
          <span class="small" style="font-size:9.5px;${d.v?'color:var(--gold)':'opacity:.5'}">${d.v||''}</span>
          <div style="width:100%;border-radius:6px;height:${h}%;background:${d.v?'linear-gradient(180deg,var(--gold),var(--red))':'var(--card2)'}"></div>
          <span class="small" style="font-size:10px;${d.isToday?'color:var(--ink);font-weight:700':''}">${d.label}</span>
        </div>`}).join('')}
    </div>
  </div>
  <div class="stats" style="margin-top:12px">
    <div class="statbox"><b>${tot.l}</b><span>درس</span></div>
    <div class="statbox"><b>${tot.w}</b><span>كلمة جديدة</span></div>
    <div class="statbox"><b>${tot.r}</b><span>مراجعة</span></div>
  </div>
  <div class="stats" style="margin-top:10px">
    <div class="statbox"><b>${tot.q}</b><span>سؤال اختبار</span></div>
    <div class="statbox"><b>${reviewAcc()}%</b><span>دقة المراجعة</span></div>
    <div class="statbox"><b>${S.streak}</b><span>يوم متواصل</span></div>
  </div>
  <div class="card tight" style="margin-top:12px">
    <div class="rowline"><b>إجمالي النشاط</b><span>${totalAll} نقطة نشاط</span></div>
    <div class="rowline"><b>أفضل يوم</b><span>${best.v?best.label+' · '+best.v:'—'}</span></div>
    <div class="rowline"><b>تدريب نطق</b><span>${tot.s} كلمة</span></div>
    <div class="rowline"><b>كلمات محفوظة</b><span>${Object.keys(S.saved).length}</span></div>
    <div class="rowline"><b>دروس مكتملة</b><span>${totalDone()}/${LESSONS.length}</span></div>
  </div>
  <div class="flash" style="margin-top:12px">${esc(summary)}</div>
  </div>`;
}

/* ---------- interactive dialogue (v1.8) ---------- */
function dlgBuild(id){
  const l=lesson(id);
  if(!l||!l.dialog||!l.dialog.lines||l.dialog.lines.length<2)return [];
  const lines=l.dialog.lines;
  const R=qzRand(qzHash(id)+31);
  const sameLevel=[],anyLevel=[];
  LESSONS.forEach(function(o){
    if(o.id===id||!o.dialog||!o.dialog.lines)return;
    o.dialog.lines.forEach(function(x){
      anyLevel.push(x[1]);
      if(o.level===l.level)sameLevel.push(x[1]);
    });
  });
  const others=sameLevel.length>=6?sameLevel:anyLevel;
  const qs=[];
  for(let i=0;i<lines.length-1;i++){
    const prompt=lines[i],ans=lines[i+1];
    const opts=[ans[1]];let g=0;
    while(opts.length<3&&g++<300){
      const cand=others[Math.floor(R()*others.length)];
      if(cand&&cand!==ans[1]&&opts.indexOf(cand)<0)opts.push(cand);
    }
    qzShuffle(opts,R);
    qs.push({who:ans[0],say:prompt[1],sayAr:prompt[2],opts:opts,ans:opts.indexOf(ans[1]),right:ans[1],rightAr:ans[2]});
  }
  return qs;
}
let DLG={id:null,qs:[],i:0,pick:null,score:0,done:false};
function dlgStart(id){
  if(!S.dlg)S.dlg={};
  DLG={id:id,qs:dlgBuild(id),i:0,pick:null,score:0,done:false};
  if(route.v!=='dlg'||route.id!==id){go('dlg',id);return}
  window.scrollTo(0,0);render();
}
function dlgPick(j){
  if(DLG.pick!==null)return;
  DLG.pick=j;
  if(j===DLG.qs[DLG.i].ans)DLG.score++;
  render();
}
function dlgNext(){
  if(DLG.i+1>=DLG.qs.length){
    DLG.done=true;
    if(!S.dlg)S.dlg={};
    S.dlg[DLG.id]=Math.max(S.dlg[DLG.id]||0,DLG.score);
    S.xp+=DLG.score*3;
    S.lastStudy=today();
    logInc('q',DLG.qs.length);
    save();window.scrollTo(0,0);render();return;
  }
  DLG.i++;DLG.pick=null;window.scrollTo(0,0);render();
}
function dlgBest(id){return S.dlg&&S.dlg[id]!==undefined?S.dlg[id]:null}
function dlgSpeakNow(){const q=DLG.qs[DLG.i];if(q)speak(q.say)}
function dlgSpeakRight(){const q=DLG.qs[DLG.i];if(q)speak(q.right)}
function viewDlg(id){
  if(DLG.id!==id)DLG={id:id,qs:dlgBuild(id),i:0,pick:null,score:0,done:false};
  const l=lesson(id);
  if(!l||!DLG.qs.length)return `<div class="wrap"><p class="empty">الحوار التفاعلي مش متاح للدرس ده</p></div>`;
  const n=DLG.qs.length;
  if(DLG.done){
    const sc=DLG.score,p=pct(sc,n);
    const msg=sc===n?'حوار كامل من غير غلطة':sc>=n-1?'قريب جدًا من الكمال':sc>=Math.ceil(n/2)?'تمام، جرّبه تاني وتبقى أحسن':'اسمع الحوار تاني وجرّب';
    return `<div class="wrap">
    <div class="center" style="padding:22px 0 6px">
      <div style="color:${sc>=n-1?'var(--ok)':'var(--gold)'};display:flex;justify-content:center">${ic(sc>=n-1?'check':'speaker',48)}</div>
      <h2 style="margin:10px 0 2px">${sc} من ${n}</h2>
      <p class="small">${msg}</p>
    </div>
    <div class="card">
      <div class="rowline"><b>ردود صح</b><span>${sc} من ${n}</span></div>
      <div class="bar" style="margin:6px 0 10px"><i style="width:${p}%"></i></div>
      <div class="rowline"><b>أحسن نتيجة</b><span>${dlgBest(id)} من ${n}</span></div>
      <div class="rowline"><b>نقاط المكسب</b><span>+${sc*3} XP</span></div>
    </div>
    <button class="btn" style="margin-top:12px" onclick="dlgStart('${id}')">${ic('refresh',16)} أعد الحوار</button>
    <button class="btn ghost" style="margin-top:8px" onclick="go('lesson','${id}')">رجوع للدرس</button>
    </div>`;
  }
  const q=DLG.qs[DLG.i];
  const answered=DLG.pick!==null;
  const right=answered&&DLG.pick===q.ans;
  return `<div class="wrap">
  <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 0 8px;gap:8px">
    <div><p class="lsub" style="margin:0">${lvlLabel(l.level)} · درس ${l.n}</p><b style="font-size:15px">حوار تفاعلي</b></div>
    <span class="pill">${DLG.i+1} من ${n}</span>
  </div>
  <div class="bar"><i style="width:${pct(DLG.i,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <div class="small">${esc(q.who)} بيقول:</div>
    <div style="display:flex;align-items:center;gap:8px;margin-top:8px">
      <button class="speak" onclick="dlgSpeakNow()">${ic('speaker',16)}</button>
      <b style="font-size:16px;direction:ltr;text-align:right;flex:1">${esc(q.say)}</b>
    </div>
    <div class="small" style="margin-top:4px">${fmt(q.sayAr)}</div>
    <p style="margin:14px 0 0;color:var(--ink);font-size:14px">ردك إيه؟</p>
    <div style="margin-top:8px">
      ${q.opts.map(function(o,j){
        let cls='qopt';
        if(answered){if(j===q.ans)cls+=' good';else if(j===DLG.pick)cls+=' bad'}
        return `<button class="${cls}" onclick="dlgPick(${j})"><span class="k">${'ABC'[j]}</span><span class="v" style="direction:ltr;text-align:right">${esc(o)}</span></button>`;
      }).join('')}
    </div>
    ${answered?`<div class="card tight" style="margin-top:12px;background:var(--card2)">
      <div class="small">الرد الصح (${esc(q.who)})</div>
      <div style="display:flex;align-items:center;gap:8px;margin-top:6px">
        <button class="speak" onclick="dlgSpeakRight()">${ic('speaker',16)}</button>
        <b style="font-size:15px;direction:ltr;text-align:right;flex:1">${esc(q.right)}</b>
      </div>
      <div class="small" style="margin-top:4px">${fmt(q.rightAr)}</div>
    </div>
    <div class="actions" style="margin-top:12px">
      <button class="btn" onclick="dlgNext()">${DLG.i+1>=n?'شوف النتيجة':'كمّل الحوار'}</button>
    </div>`:''}
  </div>
  <p class="small center" style="margin-top:10px">${answered?(right?'✓ رد صح':'✗ مش الرد المناسب هنا'):'اختار الرد اللي يكمّل المحادثة'}</p>
  </div>`;
}

/* ---------- pronunciation practice (v1.9) ---------- */
let REC={id:null,i:0,words:[],rec:null,stream:null,chunks:[],url:null,err:null,count:0};
function speakStart(id){
  const l=lesson(id);
  if(!l)return;
  REC={id:id,i:0,words:l.vocab.slice(0,8),rec:null,stream:null,chunks:[],url:null,err:null,count:0};
  if(route.v!=='speak'||route.id!==id){go('speak',id);return}
  window.scrollTo(0,0);render();
}
function recSupported(){return !!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia&&window.MediaRecorder)}
function recStart(){
  if(!recSupported()){REC.err='المتصفح ده مابيدعمش التسجيل. جرّب من كروم أو من نسخة الأندرويد.';render();return}
  if(REC.rec){return}
  navigator.mediaDevices.getUserMedia({audio:true}).then(function(st){
    REC.stream=st;
    let mr;
    try{mr=new MediaRecorder(st)}catch(e){REC.err='مش قادر أبدأ التسجيل على الجهاز ده';render();return}
    REC.chunks=[];
    mr.ondataavailable=function(e){if(e.data&&e.data.size)REC.chunks.push(e.data)};
    mr.onstop=function(){
      const type=REC.chunks[0]?REC.chunks[0].type:'audio/webm';
      const blob=new Blob(REC.chunks,{type:type});
      if(REC.url)URL.revokeObjectURL(REC.url);
      REC.url=URL.createObjectURL(blob);
      REC.rec=null;
      REC.count++;
      S.lastStudy=today();
      logInc('s');
      save();
      render();
    };
    REC.rec=mr;REC.err=null;mr.start();render();
  }).catch(function(e){
    REC.err=(e&&e.name==='NotAllowedError')
      ?'الميكروفون مرفوض. اسمح للميكروفون من إعدادات المتصفح وبعدين جرّب تاني.'
      :'مش قادر أفتح الميكروفون على الجهاز ده.';
    render();
  });
}
function recStop(){
  if(REC.rec&&REC.rec.state!=='inactive'){try{REC.rec.stop()}catch(e){}}
  if(REC.stream){try{REC.stream.getTracks().forEach(function(t){t.stop()})}catch(e){}REC.stream=null}
}
function recPlayMine(){
  if(!REC.url){toast('لسه ماسجلتش');return}
  try{new Audio(REC.url).play()}catch(e){toast('مش قادر أشغّل التسجيل')}
}
function recNext(){
  if(REC.i+1>=REC.words.length){toast('خلصت كلمات الدرس — برافو');return}
  recStop();
  REC.i++;
  if(REC.url){URL.revokeObjectURL(REC.url);REC.url=null}
  window.scrollTo(0,0);render();
}
function recPrev(){
  if(REC.i===0)return;
  recStop();REC.i--;
  if(REC.url){URL.revokeObjectURL(REC.url);REC.url=null}
  window.scrollTo(0,0);render();
}
function viewSpeak(id){
  const l=lesson(id);
  if(!l)return `<div class="wrap"><p class="empty">الدرس مش موجود</p></div>`;
  if(REC.id!==id||!REC.words.length)speakStart(id);
  const w=REC.words[REC.i]||l.vocab[0];
  const n=REC.words.length;
  const recd=!!REC.url;
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('lesson','${l.id}')">›</button>
    <div><p class="lsub">${lvlLabel(l.level)} · درس ${l.n}</p><h2 class="ltitle" style="font-size:18px">تدريب النطق</h2></div></div>
  <p class="small">اسمع الكلمة بالنطق الأصلي، سجّل صوتك، وسمّع نفسك جنبه. المقارنة بأذنك — التطبيق مش بيقيّم نطقك آليًا، ومفيش أي حاجة بتترفع على النت.</p>
  <div class="bar" style="margin-top:10px"><i style="width:${pct(REC.i+1,n)}%"></i></div>
  <div class="card" style="margin-top:12px">
    <div class="small center">كلمة ${REC.i+1} من ${n}</div>
    <div class="big center" style="margin:14px 0 4px;direction:ltr">${esc(w[0])}</div>
    <div class="center" style="font-size:15px;font-weight:700">${esc(w[1])}</div>
    ${w[2]?`<div class="small center" style="margin-top:4px">${fmt(w[2])}</div>`:''}
    <div class="actions" style="margin-top:14px">
      <button class="btn ghost" onclick="speak('${esc(w[0])}')">${ic('speaker',16)} النطق الأصلي</button>
    </div>
    ${REC.err?`<div class="flash" style="margin-top:10px">${esc(REC.err)}</div>`:''}
    <div class="actions" style="margin-top:10px">
      ${REC.rec
        ?`<button class="btn" onclick="recStop()">■ وقف التسجيل</button>`
        :`<button class="btn gold" onclick="recStart()">● سجّل صوتك</button>`}
    </div>
    ${recd?`<div class="card tight" style="margin-top:12px;background:var(--card2)">
      <div class="rowline"><b>تسجيلك</b><button class="btn sm ghost" onclick="recPlayMine()">${ic('speaker',14)} اسمع نفسك</button></div>
      <div class="rowline"><b>النطق الأصلي</b><button class="btn sm ghost" onclick="speak('${esc(w[0])}')">${ic('speaker',14)} اسمع الأصلي</button></div>
      <p class="small" style="margin-top:8px">بص على الفرق: المد الطويل، التشديد، والأصوات اللي مش موجودة في العربي (ch, ü, ö, r).</p>
    </div>`:''}
  </div>
  <div class="actions">
    <button class="btn ghost" onclick="recPrev()">السابق</button>
    <button class="btn" onclick="recNext()">الكلمة اللي بعدها</button>
  </div>
  <p class="small center" style="margin-top:12px">سجلت ${REC.count} كلمة في الجلسة دي</p>
  </div>`;
}

/* ===== v6.5 — هوية المالك + مركز التقدّم ===== */
const MM_SVG='<svg viewBox="0 0 64 64" class="mm" aria-hidden="true"><rect x="1.6" y="1.6" width="60.8" height="60.8" rx="16" fill="#15161b" stroke="#c9a86a" stroke-width="2.6"/><path d="M13 45V21l9 13 9-13v24" fill="none" stroke="#f0d9a8" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M33 45V21l9 13 9-13v24" fill="none" stroke="#f0d9a8" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const OWNER_AR='محمد ماجد، مالك ومطوّر';
const OWNER_EN='ENG/ MOHAMED MAGED · OWNER &amp; DEVELOPER';
function mmMark(px){
  return '<span class="mmk" style="width:'+px+'px;height:'+px+'px">'+MM_SVG+'</span>';
}
function idStrip(){
  return '<div class="idstrip">'+mmMark(26)+'<div class="idtxt"><b>'+OWNER_AR+'</b><span>'+OWNER_EN+'</span></div></div>';
}

/* ---- خرائط مساعدة ---- */
function vocabLevelMap(){
  const m={};
  LESSONS.forEach(function(l){l.vocab.forEach(function(v){m[v[0]]=l.level})});
  return m;
}
function savedInLevel(lv){
  let n=0;
  Object.keys(S.saved).forEach(function(k){
    const l=lesson((S.saved[k]||{}).lesson||'');
    if(l&&l.level===lv)n++;
  });
  return n;
}
function savedLevelOf(k){
  const w=S.saved[k]||{};
  const l=w.lesson?lesson(w.lesson):null;
  return l?l.level:null;
}
function quizAvg(lv){
  const ls=byLevel(lv);
  let sum=0,n=0;
  ls.forEach(function(x){
    if(S.qz&&S.qz[x.id]!==undefined){sum+=S.qz[x.id];n++}
  });
  return n?{avg:Math.round(sum*10/n)/10,n:n}:null;
}
function levelDoneDate(lv){
  const ls=byLevel(lv);
  let last=null;
  for(const x of ls){
    const d=(S.doneAt||{})[x.id];
    if(!d)return null;
    if(!last||d>last)last=d;
  }
  return last;
}
function courseDoneDate(){
  let last=null;
  for(const l of LESSONS){
    const d=(S.doneAt||{})[l.id];
    if(!d)return null;
    if(!last||d>last)last=d;
  }
  return last;
}
function levelComplete(lv){
  const ls=byLevel(lv);
  return ls.length>0&&ls.every(function(x){return !!S.done[x.id]});
}
function courseComplete(){
  return LESSONS.every(function(x){return !!S.done[x.id]});
}

/* ---- مركز التقدّم ---- */
function viewProgress(){
  const done=totalDone(),all=LESSONS.length;
  const full=courseComplete();
  const rows=DATA.levels.map(function(l){
    const ls=byLevel(l.id),d=levelDone(l.id),p=pct(d,ls.length);
    const q=quizAvg(l.id);
    const sw=savedInLevel(l.id);
    const cd=levelDoneDate(l.id);
    return '<div class="card tight">'+
      '<div class="pgh"><span class="badge sm">'+l.n+'</span><div class="pgt"><b>'+esc(l.t)+'</b>'+
      '<span>'+d+' من '+ls.length+' درس · '+p+'%</span></div>'+
      (cd?'<span class="pill ok2">خلص</span>':'')+'</div>'+
      '<div class="bar big" style="margin-top:10px"><i style="width:'+p+'%"></i></div>'+
      (function(){
        const hw=hardInLevel(l.id,3);
        return hw.length?'<p class="small" style="margin-top:8px">أصعب كلماتك هنا: '+
          hw.map(function(x){return esc(x.de)+(x.w.lapses?' ('+x.w.lapses+')':'')}).join(' · ')+'</p>':'';
      })()+
      '<div class="pgstats">'+
        '<span>'+ic('cap',13)+' اختبارات: '+(q?q.avg+' من 5':'لسه')+'</span>'+
        '<span>'+ic('star',13)+' كلمات محفوظة: '+sw+'</span>'+
        '<span>'+ic('refresh',13)+' مراجعة: '+dueInLevel(l.id)+' مستنية</span>'+
        ((ls.length-d)>0?'<span>'+ic('chart',13)+' فاضل ~'+etaTxt((ls.length-d)*12)+'</span>':'')+
        (levelAcc(l.id)?'<span>'+ic('check',13)+' دقة: '+levelAcc(l.id)+'%</span>':'')+
      '</div>'+
      '<div class="pgactions">'+
        (levelComplete(l.id)
          ? '<button class="btn sm gold" onclick="go(\'cert\',\''+l.id+'\')">'+ic('cap',14)+' شهادة '+l.n+'</button>'
          : '<button class="btn sm ghost" onclick="go(\'level\',\''+l.id+'\')">كمّل المستوى ›</button>')+
      '</div></div>';
  }).join('');
  return '<div class="wrap">'+
  '<div class="lhead"><button class="back" onclick="go(\'home\')">›</button>'+
  '<div><h2 class="ltitle" style="font-size:19px">تقدّمي</h2><p class="lsub">كل رقم هنا من تقدّمك الحقيقي على الجهاز</p></div></div>'+
  '<div class="card center">'+
    '<div class="ring big">'+ring(pct(done,all))+'<b>'+pct(done,all)+'%</b></div>'+
    '<p style="margin-top:8px">'+done+' من '+all+' درس مكتمل</p>'+
    '<div class="stats" style="margin-top:12px">'+
      '<div class="statbox"><b>'+savedCount()+'</b><span>كلمة محفوظة</span></div>'+
      '<div class="statbox"><b>'+masteredCount()+'</b><span>كلمة متقنة</span></div>'+
      '<div class="statbox"><b>'+S.streak+'</b><span>يوم متواصل</span></div>'+
    '</div>'+
  '</div>'+
  (full
    ? '<button class="btn gold" style="margin:4px 0 10px" onclick="go(\'cert\')">'+ic('cap',17)+' شهادة إتمام الكورس جاهزة</button>'
    : '<div class="card tight"><div class="rowline"><b>شهادة الكورس</b><span>تتفتح عند إتمام '+all+' درس</span></div>'+
      '<p class="small" style="margin-top:6px">فاضل '+ (all-done) +' درس. شهادات المستويات بتتفتح لوحدها لما تخلّص كل دروس المستوى.</p></div>')+
  '<button class="btn ghost" style="margin:0 0 10px" onclick="exportProgress()">'+ic('download',16)+' نزّل ملخص تقدّمي في ملف</button>'+
  '<button class="btn ghost" style="margin:0 0 10px" onclick="exportWordsCsv()">'+ic('download',16)+' نزّل كلماتي كملف CSV</button>'+
  '<div class="sectitle"><h2>مستوى بمستوى</h2></div>'+rows+
  '<div class="card tight" style="margin-top:14px"><div class="rowline"><b>الامتحانات الرسمية</b><span>جوته A1 · A2 · B1</span></div>'+
  '<p class="small" style="margin-top:6px">امتحانات بنفس شكل معهد جوته: Lesen وHören وSchreiben وSprechen، بنفس عدد الأجزاء والوقت والدرجات.</p>'+
  '<button class="btn sm ghost" style="margin-top:10px" onclick="go(\'goethe\')">'+ic('cap',14)+' جرّب امتحان مستوى</button></div>'+
  '</div>';
}
function dueInLevel(lv){
  const t=today();
  return Object.keys(S.saved).filter(function(k){
    const w=normW(S.saved[k]);
    return (!w.due||w.due<=t)&&savedLevelOf(k)===lv;
  }).length;
}

/* ===== v6.5 — مراجعة أذكى + أوفلاين حقيقي ===== */
function hardList(){
  return Object.keys(S.saved).filter(function(k){
    const w=normW(S.saved[k]);
    return !w.m&&w.lapses>0;
  });
}
function startReviewHard(){
  const pool=hardList();
  if(!pool.length){toast('مفيش كلمات صعبة — كل حاجة ماشية تمام');return}
  RV={mode:'hard',queue:shuffleArr(pool),i:0,ok:0,no:0,flip:false,end:false};
  go('review');window.scrollTo(0,0);render();
}
function weekSchedule(){
  const out=[];
  for(let i=0;i<7;i++){
    const d=dayAdd(i);
    const c=Object.keys(S.saved).filter(function(k){return normW(S.saved[k]).due===d}).length;
    out.push({d:d,c:c,i:i});
  }
  return out;
}
function arDate(iso){
  const d=new Date(iso+'T12:00:00');
  const days=['الأحد','الاتنين','التلات','الأربعاء','الخميس','الجمعة','السبت'];
  const months=['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
  return days[d.getDay()]+' '+d.getDate()+' '+months[d.getMonth()];
}
function reviewExtra(){
  const hard=hardList(),wk=weekSchedule();
  const lv=DATA.levels.map(function(l){return {n:l.n,c:dueInLevel(l.id)}}).filter(function(x){return x.c>0});
  return '<div class="sectitle"><h2>الجدول الجاي</h2></div>'+
  '<div class="card tight"><div class="week">'+
    wk.map(function(x){return '<div class="wd'+(x.i===0?' now':'')+'"><b>'+(x.i===0?'النهارده':arDate(x.d).split(' ')[0])+'</b><span>'+(x.c||'—')+'</span></div>'}).join('')+
  '</div><p class="small" style="margin-top:8px">العدد ده هو عدد الكلمات المستحقة كل يوم حسب صناديق المراجعة.</p></div>'+
  (hard.length?'<button class="btn ghost" style="margin-top:10px" onclick="startReviewHard()">'+ic('flame',16)+' راجع الكلمات الصعبة · '+hard.length+'</button>':'')+
  (lv.length?'<div class="card tight" style="margin-top:12px"><b style="font-size:13px">المستحق حسب المستوى</b>'+
    lv.map(function(x){return '<div class="rowline"><b>'+x.n+'</b><span>'+x.c+' كلمة</span></div>'}).join('')+'</div>':'');
}

/* ---- أوفلاين ---- */
let OFFLINE_ST={checked:false,cached:false,size:0,keys:0};
function offlineCheck(){
  const done=function(cached){
    OFFLINE_ST.checked=true;OFFLINE_ST.cached=!!cached;
    if(navigator.storage&&navigator.storage.estimate){
      navigator.storage.estimate().then(function(e){OFFLINE_ST.size=e.usage||0;render()}).catch(function(){});
    }
    render();
  };
  if(!('caches' in window)){done(false);return}
  caches.keys().then(function(ks){
    OFFLINE_ST.keys=ks.length;
    return Promise.all(ks.map(function(k){return caches.open(k).then(function(c){return c.match('./index.html').then(function(m){return !!m})})}));
  }).then(function(r){done(r.some(Boolean))}).catch(function(){done(false)});
}
function offlineDownload(){
  if(!('serviceWorker' in navigator)){toast('المتصفح ده مش بيدعم الأوفلاين');return}
  toast('بننزّل الكورس للجهاز…');
  const files=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png'];
  caches.open('weg-offline').then(function(c){return c.addAll(files)}).then(function(){
    OFFLINE_ST.cached=true;OFFLINE_ST.checked=true;
    toast('تم التنزيل — التطبيق شغال بدون نت');
    offlineCheck();
  }).catch(function(){toast('التنزيل محتاج نت مرة واحدة بس');});
}
function fmtBytes(b){
  if(!b)return '—';
  if(b<1024*1024)return Math.round(b/1024)+' كيلوبايت';
  return (Math.round(b/(1024*1024)*10)/10)+' ميجا';
}
function viewOffline(){
  if(!OFFLINE_ST.checked)setTimeout(offlineCheck,50);
  const on=!OFF;
  return '<div class="wrap">'+
  '<div class="lhead"><button class="back" onclick="go(\'more\')">›</button>'+
  '<div><h2 class="ltitle" style="font-size:19px">بدون نت</h2><p class="lsub">الدروس كلها بتتحفظ على جهازك</p></div></div>'+
  '<div class="card">'+
    '<div class="rowline"><b>النت دلوقتي</b><span>'+(on?'متصل':'مقفول')+'</span></div>'+
    '<div class="rowline"><b>النسخة المحفوظة</b><span>'+(OFFLINE_ST.cached?'محفوظة على الجهاز':'لسه متنزّلتش')+'</span></div>'+
    '<div class="rowline"><b>مساحة مستخدمة</b><span>'+fmtBytes(OFFLINE_ST.size)+'</span></div>'+
    '<p class="small" style="margin-top:10px">لما تفتح التطبيق أول مرة والنت شغال، الكورس بيتحفظ على الجهاز. بعد كده كل الدروس والقواعد والامتحانات والمراجعة بتشتغل بدون نت، وتقدّمك محفوظ على جهازك.</p>'+
    '<button class="btn '+(OFFLINE_ST.cached?'ghost':'gold')+'" style="margin-top:12px" onclick="offlineDownload()">'+ic('download',16)+' '+(OFFLINE_ST.cached?'حدّث النسخة المحفوظة':'نزّل الكورس للجهاز')+'</button>'+
    '<button class="btn ghost sm" style="margin-top:8px" onclick="offlineCheck()">'+ic('refresh',14)+' افحص تاني</button>'+
  '</div>'+
  '<div class="card tight"><b style="font-size:13px">إيه اللي شغال بدون نت؟</b>'+
    '<div class="rowline"><b>الدروس والمفردات</b><span>شغالة</span></div>'+
    '<div class="rowline"><b>القواعد والحوارات</b><span>شغالة</span></div>'+
    '<div class="rowline"><b>المراجعة والاختبارات</b><span>شغالة</span></div>'+
    '<div class="rowline"><b>امتحانات جوته</b><span>شغالة</span></div>'+
    '<div class="rowline"><b>الصوت</b><span>من صوت الجهاز</span></div>'+
    '<p class="small" style="margin-top:8px">الصوت بيطلع من محرّك النطق اللي في جهازك، مش من الإنترنت. لو جهازك مفيهوش صوت ألماني، ثبّت حزمة الصوت من إعدادات الجهاز.</p></div>'+
  '</div>';
}

/* ===== v6.5 — شهادة الإتمام ===== */
function certTarget(id){
  if(!id)return {id:null,name:'الكورس الكامل A1–C2',sub:'Weg · فيج — كورس الألماني',ok:courseComplete(),date:courseDoneDate(),pct:100};
  const l=DATA.levels.find(function(x){return x.id===id});
  const ls=byLevel(id);
  return {id:id,name:'مستوى '+l.n+' — '+l.t,sub:'Weg · فيج — كورس الألماني',ok:levelComplete(id),date:levelDoneDate(id),pct:100,lessons:ls.length};
}
function setName(v){
  const n=String(v||'').trim().slice(0,48);
  if(!n){toast('اكتب اسمك الأول');return}
  S.name=n;save();render();
}
function viewCert(id){
  const t=certTarget(id);
  if(!t.ok){
    const l=id?DATA.levels.find(function(x){return x.id===id}):null;
    const ls=id?byLevel(id):LESSONS;
    const d=id?levelDone(id):totalDone();
    return '<div class="wrap">'+
    '<div class="lhead"><button class="back" onclick="go(\'progress\')">›</button>'+
    '<div><h2 class="ltitle" style="font-size:19px">الشهادة</h2><p class="lsub">'+(l?('مستوى '+l.n):'شهادة الكورس')+'</p></div></div>'+
    '<div class="card center"><div style="color:var(--muted);display:flex;justify-content:center">'+ic('cap',44)+'</div>'+
    '<h3 style="margin:10px 0 4px">لسه مقفولة</h3>'+
    '<p class="small">الشهادة بتتفتح لما تخلّص '+(id?('كل دروس مستوى '+l.n):'كل دروس الكورس')+' فعلاً.</p>'+
    '<div class="bar big" style="margin:14px 0 8px"><i style="width:'+pct(d,ls.length)+'%"></i></div>'+
    '<p class="small">'+d+' من '+ls.length+' درس · '+pct(d,ls.length)+'%</p></div>'+
    '<button class="btn" style="margin-top:12px" onclick="go(\''+(id?'level':'levels')+'\',\''+(id||'')+'\')">كمّل الدروس</button>'+
    '</div>';
  }
  if(!S.name){
    return '<div class="wrap">'+
    '<div class="lhead"><button class="back" onclick="go(\'progress\')">›</button>'+
    '<div><h2 class="ltitle" style="font-size:19px">اسمك على الشهادة</h2></div></div>'+
    '<div class="card"><p>اكتب اسمك زي ما تحب يظهر على الشهادة.</p>'+
    '<input class="inp" id="nm" maxlength="48" placeholder="الاسم بالكامل" style="margin-top:10px" value="">'+
    '<button class="btn gold" style="margin-top:12px" onclick="setName(document.getElementById(\'nm\').value)">'+ic('check',16)+' حفظ الاسم</button></div>'+
    '<p class="small center">الاسم بيتحفظ على جهازك بس.</p></div>';
  }
  return '<div class="wrap">'+
  '<div class="lhead"><button class="back" onclick="go(\'progress\')">›</button>'+
  '<div><h2 class="ltitle" style="font-size:19px">شهادة إتمام</h2><p class="lsub">'+esc(t.name)+'</p></div></div>'+
  '<div class="cert" id="certcard">'+
    '<div class="cert-in">'+
      '<div class="cert-mm">'+mmMark(46)+'</div>'+
      '<div class="cert-brand">Weg · فيج</div>'+
      '<div class="cert-t">شهادة إتمام</div>'+
      '<div class="cert-line"></div>'+
      '<div class="cert-lbl">تُمنح هذه الشهادة إلى</div>'+
      '<div class="cert-name">'+esc(S.name)+'</div>'+
      '<div class="cert-lbl">لإتمام</div>'+
      '<div class="cert-lvl">'+esc(t.name)+'</div>'+
      '<div class="cert-row"><span>نسبة الإنجاز</span><b>'+t.pct+'%</b></div>'+
      '<div class="cert-row"><span>تاريخ الإتمام</span><b>'+arDate(t.date||today())+'</b></div>'+
      '<div class="cert-foot">'+
        '<div class="cert-owner">'+mmMark(26)+'<div><b>'+OWNER_AR+'</b><span>'+OWNER_EN+'</span></div></div>'+
        '<div class="cert-note">شهادة إتمام من تطبيق Weg — منهج متوافق مع مستويات معهد جوته، وليست شهادة معهد جوته ولا معتمدة منه.</div>'+
      '</div>'+
    '</div>'+
  '</div>'+
  '<div class="certbtns">'+
    '<button class="btn gold" onclick="certSave(\'png\')">'+ic('download',16)+' حفظ كصورة</button>'+
    '<button class="btn ghost" onclick="certSave(\'pdf\')">'+ic('download',16)+' حفظ PDF</button>'+
    (navigator.share?'<button class="btn ghost" onclick="certSave(\'share\')">'+ic('star',16)+' مشاركة</button>':'')+
  '</div>'+
  '<button class="btn ghost sm" style="margin-top:8px" onclick="S.name=\'\';save();render()">تغيير الاسم</button>'+
  '</div>';
}

/* ---- رسم الشهادة على canvas ---- */
function certCanvas(){
  const t=certTarget(route.id||null);
  const W=1400,H=1980;
  const c=document.createElement('canvas');c.width=W;c.height=H;
  const x=c.getContext('2d');
  const F='"Noto Sans Arabic","Segoe UI",Tahoma,sans-serif';
  if(!x.roundRect){x.roundRect=function(a,b,w,h,r){this.beginPath();this.moveTo(a+r,b);this.arcTo(a+w,b,a+w,b+h,r);this.arcTo(a+w,b+h,a,b+h,r);this.arcTo(a,b+h,a,b,r);this.arcTo(a,b,a+w,b,r);this.closePath();return this}}
  x.fillStyle='#fbf7ef';x.fillRect(0,0,W,H);
  x.strokeStyle='#c9a86a';x.lineWidth=10;x.strokeRect(40,40,W-80,H-80);
  x.strokeStyle='#e0cba0';x.lineWidth=3;x.strokeRect(62,62,W-124,H-124);
  function mmAt(px,py,size){
    x.fillStyle='#15161b';
    x.beginPath();x.roundRect(px,py,size,size,size*0.26);x.fill();
    x.strokeStyle='#c9a86a';x.lineWidth=size*0.045;
    x.beginPath();x.roundRect(px+size*0.02,py+size*0.02,size*0.96,size*0.96,size*0.24);x.stroke();
    const u=size/64;
    x.strokeStyle='#f0d9a8';x.lineWidth=size*0.058;x.lineCap='round';x.lineJoin='round';
    [[13,33],[33,53]].forEach(function(p2){
      x.beginPath();
      x.moveTo(px+p2[0]*u,py+45*u);x.lineTo(px+p2[0]*u,py+21*u);
      x.lineTo(px+(p2[0]+9)*u,py+34*u);x.lineTo(px+(p2[0]+18)*u,py+21*u);
      x.lineTo(px+(p2[0]+18)*u,py+45*u);
      x.stroke();
    });
  }
  mmAt(W/2-66,110,132);
  x.strokeStyle='#b8322f';x.lineWidth=7;
  x.beginPath();x.moveTo(140,300);x.lineTo(W-140,300);x.stroke();
  x.textAlign='center';x.direction='rtl';
  x.fillStyle='#8a6d34';x.font='600 46px '+F;
  x.fillText('Weg · فيج',W/2,400);
  x.fillStyle='#15161b';x.font='800 104px '+F;
  x.fillText('شهادة إتمام',W/2,545);
  x.fillStyle='#b8322f';x.fillRect(W/2-90,595,180,6);
  x.fillStyle='#5c6472';x.font='500 42px '+F;
  x.fillText('تُمنح هذه الشهادة إلى',W/2,715);
  x.fillStyle='#15161b';x.font='800 92px '+F;
  x.fillText(S.name,W/2,845);
  x.fillStyle='#5c6472';x.font='500 42px '+F;
  x.fillText('لإتمام',W/2,935);
  x.fillStyle='#8a1f1d';x.font='700 58px '+F;
  x.fillText(t.name,W/2,1030);
  x.fillStyle='#15161b';x.font='600 46px '+F;
  x.fillText('نسبة الإنجاز: '+t.pct+'%',W/2,1150);
  x.fillText('تاريخ الإتمام: '+arDate(t.date||today()),W/2,1230);
  x.strokeStyle='#e0cba0';x.lineWidth=3;
  x.beginPath();x.moveTo(200,1330);x.lineTo(W-200,1330);x.stroke();
  const enTxt='ENG/ MOHAMED MAGED · OWNER & DEVELOPER';
  x.font='700 44px '+F;
  const nw=x.measureText(OWNER_AR).width;
  x.font='600 26px '+F;
  const ew=x.measureText(enTxt).width;
  const tw=Math.max(nw,ew),gap=26,msz=88;
  const totalW=msz+gap+tw;
  const left=(W-totalW)/2;
  const oy=1392;
  mmAt(left,oy,msz);
  const tx=left+msz+gap+tw;
  x.textAlign='right';x.direction='rtl';x.fillStyle='#15161b';x.font='700 44px '+F;
  x.fillText(OWNER_AR,tx,oy+40);
  x.direction='ltr';x.fillStyle='#8a6d34';x.font='600 26px '+F;
  x.fillText(enTxt,tx,oy+80);
  x.textAlign='center';x.direction='rtl';x.fillStyle='#7b8290';x.font='400 28px '+F;
  x.fillText('شهادة إتمام من تطبيق Weg — منهج متوافق مع مستويات معهد جوته،',W/2,1650);
  x.fillText('وليست شهادة معهد جوته ولا معتمدة منه.',W/2,1700);
  x.fillStyle='#a9b0bd';x.font='400 24px '+F;
  x.fillText('Weg · نسخة '+DATA.version,W/2,1800);
  return c;
}
function certSave(kind){
  const c=certCanvas();
  const fname='Weg-certificate'+(route.id?'-'+route.id:'')+'.'+(kind==='pdf'?'pdf':'png');
  if(kind==='share'&&navigator.share&&c.toBlob){
    c.toBlob(function(b){
      const f=new File([b],fname,{type:'image/png'});
      if(navigator.canShare&&navigator.canShare({files:[f]})){
        navigator.share({files:[f],title:'شهادة إتمام — Weg'}).catch(function(){});
      }else{
        navigator.share({title:'شهادة إتمام — Weg',text:'شهادة إتمام من تطبيق Weg'}).catch(function(){});
      }
    },'image/png');
    return;
  }
  if(kind==='pdf'){
    const jpg=c.toDataURL('image/jpeg',0.92);
    const b64=jpg.split(',')[1];
    const bytes=makeCertPdf(b64,c.width,c.height);
    saveBlob(new Blob([bytes],{type:'application/pdf'}),fname);
    return;
  }
  c.toBlob(function(b){saveBlob(b,fname)},'image/png');
}
function saveBlob(blob,fname){
  if(window.AndroidApp&&window.AndroidApp.save&&blob&&window.FileReader){
    const fr=new FileReader();
    fr.onload=function(){
      try{AndroidApp.save(fname,blob.type||'application/octet-stream',String(fr.result).split(',')[1]||'')}catch(e){}
    };
    fr.readAsDataURL(blob);
    toast('الشهادة اتحفظت في التنزيلات');
    return;
  }
  const url=URL.createObjectURL(blob);
  const a=document.createElement('a');
  a.href=url;a.download=fname;a.rel='noopener';
  document.body.appendChild(a);a.click();
  setTimeout(function(){document.body.removeChild(a);URL.revokeObjectURL(url)},4000);
  toast('الشهادة اتحفظت');
}
function b64bytes(b64){
  const bin=atob(b64),a=new Uint8Array(bin.length);
  for(let i=0;i<bin.length;i++)a[i]=bin.charCodeAt(i);
  return a;
}
function makeCertPdf(jpegB64,iw,ih){
  const img=b64bytes(jpegB64);
  const PW=595,PH=842;
  const s=Math.min((PW-56)/iw,(PH-56)/ih);
  const w=Math.round(iw*s),h=Math.round(ih*s);
  const px=Math.round((PW-w)/2),py=Math.round((PH-h)/2);
  const enc=new TextEncoder();
  const chunks=[];let len=0;
  function put(d){const b=typeof d==='string'?enc.encode(d):d;chunks.push(b);len+=b.length}
  const offs=[];
  put('%PDF-1.4\n');
  function obj(n,head,stream){
    offs[n]=len;
    put(n+' 0 obj\n'+head+'\n');
    if(stream){put('stream\n');put(stream);put('\nendstream\n')}
    put('endobj\n');
  }
  const content='q '+w+' 0 0 '+h+' '+px+' '+py+' cm /Im0 Do Q';
  obj(1,'<< /Type /Catalog /Pages 2 0 R >>');
  obj(2,'<< /Type /Pages /Kids [3 0 R] /Count 1 >>');
  obj(3,'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 '+PW+' '+PH+'] /Resources << /XObject << /Im0 5 0 R >> >> /Contents 4 0 R >>');
  obj(4,'<< /Length '+content.length+' >>',content);
  offs[5]=len;
  put('5 0 obj\n<< /Type /XObject /Subtype /Image /Width '+iw+' /Height '+ih+' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length '+img.length+' >>\nstream\n');
  put(img);
  put('\nendstream\nendobj\n');
  const xref=len;
  let t='xref\n0 6\n0000000000 65535 f \n';
  for(let i=1;i<=5;i++)t+=('0000000000'+offs[i]).slice(-10)+' 00000 n \n';
  put(t);
  put('trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n'+xref+'\n%%EOF\n');
  const out=new Uint8Array(len);
  let o=0;chunks.forEach(function(c){out.set(c,o);o+=c.length});
  return out;
}

/* ===== v6.5 — امتحانات جوته بنفس شكل الامتحان الرسمي ===== */
const GEX={id:null,phase:'intro',sec:0,i:0,ans:{},self:{},left:0,done:false};
let GXT=null;
function gxShuffle(id,k,n){
  let h=7;const s=id+':'+k;
  for(let i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))%99991;
  const a=[];for(let i=0;i<n;i++)a.push(i);
  let x=h||1;
  for(let i=n-1;i>0;i--){x=(x*9301+49297)%233280;const j=x%(i+1);const t=a[i];a[i]=a[j];a[j]=t}
  return a;
}
function gxBuild(id){
  const G=DATA.goethe[id];
  const out=[];
  G.sections.forEach(function(s,si){
    const items=[];
    s.parts.forEach(function(p,pi){
      p.items.forEach(function(it,ii){
        const k=si+'-'+pi+'-'+ii;
        if(it.o){
          const perm=gxShuffle(id,k,it.o.length);
          const opts=perm.map(function(j){return it.o[j]});
          items.push({sec:si,part:pi,txt:it.txt||p.txt||'',say:it.say||'',q:it.q||'',opts:opts,a:perm.indexOf(0),kind:s.k});
        }else{
          items.push({sec:si,part:pi,txt:'',say:'',q:it.task||it.q||'',task:it.task||'',model:it.model||'',crit:it.crit||[],kind:s.k});
        }
      });
    });
    out.push(items);
  });
  return out;
}
let GXD=null;
function gxStart(id){
  GXD=gxBuild(id);
  GEX.id=id;GEX.phase='run';GEX.sec=0;GEX.i=0;GEX.ans={};GEX.self={};GEX.done=false;
  GEX.left=DATA.goethe[id].sections[0].min*60;
  go('gexam',id);window.scrollTo(0,0);render();
  gxTimerStart();
}
function gxTimerStart(){
  if(GXT)clearInterval(GXT);
  GXT=setInterval(function(){
    if(!GEX||GEX.phase!=='run'||route.v!=='gexam')return;
    GEX.left--;
    const el=document.getElementById('gxtimer');
    if(el)el.textContent=gxFmt(GEX.left);
    if(GEX.left<=0){clearInterval(GXT);GXT=null;gxNextSec(true)}
  },1000);
}
function gxFmt(s){if(s<0)s=0;const m=Math.floor(s/60),x=s%60;return String(m).padStart(2,'0')+':'+String(x).padStart(2,'0')}
function gxPick(j){
  const it=GXD[GEX.sec][GEX.i];
  if(!GEX.ans[GEX.sec])GEX.ans[GEX.sec]={};
  GEX.ans[GEX.sec][GEX.i]=j;
  if(it&&it.opts&&j!==it.a)addMis('gx|'+(GEX.id||'')+'|'+GEX.sec+'|'+GEX.i,(it.q||it.t||it.p||'سؤال في قسم '+GEX.sec),it.opts[it.a],it.opts[j],'امتحان جوته '+(GEX.id||''));
  render();
}
function gxNextItem(){
  const arr=GXD[GEX.sec];
  if(GEX.i+1>=arr.length){gxNextSec(false);return}
  GEX.i++;window.scrollTo(0,0);render();
}
function gxPrevItem(){
  if(GEX.i>0){GEX.i--;window.scrollTo(0,0);render()}
}
function gxNextSec(byTime){
  if(GEX.sec+1>=GXD.length){gxFinish();return}
  GEX.sec++;GEX.i=0;
  GEX.left=DATA.goethe[GEX.id].sections[GEX.sec].min*60;
  window.scrollTo(0,0);render();
  if(byTime)toast('خلص وقت الجزء — نقلنا للجزء اللي بعده');
}
function gxSelf(sec,pi,j){
  if(!GEX.self[sec])GEX.self[sec]={};
  if(!GEX.self[sec][pi])GEX.self[sec][pi]={};
  GEX.self[sec][pi][j]=!GEX.self[sec][pi][j];
  render();
}
function gxScore(){
  const G=DATA.goethe[GEX.id];
  const secs=G.sections.map(function(s,si){
    const arr=GXD[si];
    let pts=0;
    if(s.k==='les'||s.k==='hor'){
      const per=s.pts/arr.length;
      arr.forEach(function(it,ix){
        const a=(GEX.ans[si]||{})[ix];
        if(a!==undefined&&a===it.a)pts+=per;
      });
    }else{
      const per=s.pts/arr.length;
      arr.forEach(function(it,ix){
        const m=(GEX.self[si]||{})[ix]||{};
        const c=it.crit.length?it.crit.filter(function(_,j){return !!m[j]}).length:0;
        pts+=it.crit.length?per*c/it.crit.length:0;
      });
    }
    return {k:s.k,t:s.t,pts:Math.round(pts),max:s.pts};
  });
  const total=secs.reduce(function(a,b){return a+b.pts},0);
  const written=secs.filter(function(x){return x.k!=='spr'}).reduce(function(a,b){return a+b.pts},0);
  const oral=secs.filter(function(x){return x.k==='spr'}).reduce(function(a,b){return a+b.pts},0);
  let pass;
  if(G.module_pass){
    pass=secs.every(function(x){return x.pts>=G.module_pass});
  }else{
    pass=total>=G.pass&&written>=G.written_min&&oral>=G.oral_min;
  }
  return {secs:secs,total:total,written:written,oral:oral,pass:pass};
}
function gxFinish(){
  if(GXT){clearInterval(GXT);GXT=null}
  const r=gxScore();
  GEX.done=true;GEX.phase='result';
  if(!S.gex)S.gex={};
  const G=DATA.goethe[GEX.id];
  const passed=r.secs.filter(function(s){return s.pts>=G.module_pass}).length;
  const label=G.module_pass?(passed+' من 4 موديولات'):(r.total+' من 100');
  const score=G.module_pass?passed:r.total;
  const prev=S.gex[GEX.id];
  if(!prev||score>prev.score)S.gex[GEX.id]={date:today(),score:score,total:r.total,pass:r.pass,label:label};
  if(!S.gexH)S.gexH=[];
  S.gexH.unshift({id:GEX.id,date:today(),score:score,total:r.total,pass:!!r.pass,label:label});
  if(S.gexH.length>60)S.gexH.length=60;
  S.lastStudy=today();save();
  window.scrollTo(0,0);render();
}
function viewGoethe(){
  const rows=['A1','A2','B1'].map(function(id){
    const G=DATA.goethe[id];
    const best=S.gex&&S.gex[id];
    const structure=G.sections.map(function(s){return s.t+' '+s.min+'د'}).join(' · ');
    return '<div class="card">'+
      '<div style="display:flex;justify-content:space-between;align-items:center;gap:8px">'+
        '<b style="font-size:15px">'+esc(G.name)+'</b><span class="pill gold">'+id+'</span></div>'+
      '<p style="margin-top:6px">'+structure+'</p>'+
      '<div class="small" style="margin-top:6px">'+(G.module_pass?'كل موديول من 100 والنجاح من 60':'المجموع 100 · النجاح من 60 (45 تحريري + 15 شفهي)')+'</div>'+
      (best?'<div class="rowline" style="margin-top:8px"><b>أحسن محاولة</b><span>'+esc(best.label||(best.total+' من 100'))+' · '+(best.pass?'ناجح':'مش ناجح')+'</span></div>':'')+
      '<button class="btn '+(best?'ghost':'gold')+'" style="margin-top:10px" onclick="GEX.phase=\'intro\';go(\'gexam\',\''+id+'\')">'+(best?'جرّبه تاني':'ابدأ الامتحان')+'</button>'+
      '</div>';
  }).join('');
  return '<div class="wrap">'+
  '<div class="lhead"><button class="back" onclick="go(\'more\')">›</button>'+
  '<div><h2 class="ltitle" style="font-size:19px">امتحانات جوته</h2><p class="lsub">بنفس أجزاء الامتحان الرسمي ووقته ودرجاته</p></div></div>'+
  '<div class="card tight"><p class="small">الامتحانات هنا نماذج تدريب من إعداد التطبيق، بنفس ترتيب أجزاء امتحان معهد جوته الرسمي: Lesen وHören وSchreiben وSprechen، وبنفس الوقت والدرجات وحد النجاح. مش امتحانات رسمية ومش معتمدة من معهد جوته.</p></div>'+
  rows+
  '<button class="btn ghost" style="margin-top:12px;width:100%" onclick="go(\'gexh\')">سجل كل محاولاتي</button>'+
  '<div class="card tight" style="margin-top:12px"><b style="font-size:13px">ليه النموذج ده مفيد؟</b><p class="small" style="margin-top:6px">لأنك بتتدرب على نفس شكل الوقت والضغط وتوزيع الدرجات، فبتعرف قبل الامتحان الحقيقي إيه الجزء اللي محتاج شغل.</p></div>'+
  '</div>';
}
function viewGExam(id){
  const G=DATA.goethe[id];
  if(!G)return '<div class="wrap"><p>الامتحان مش موجود</p></div>';
  if(GEX.id!==id||!GXD){GEX.id=id;GXD=gxBuild(id);GEX.phase='intro';GEX.sec=0;GEX.i=0;GEX.ans={};GEX.self={}}
  if(GEX.phase==='intro'){
    const tbl=G.sections.map(function(s){
      const n=s.parts.reduce(function(a,p){return a+p.items.length},0);
      return '<div class="rowline"><b>'+s.t+' · '+s.ar+'</b><span>'+s.min+' دقيقة · '+n+' مهمة · '+s.pts+' نقطة</span></div>';
    }).join('');
    return '<div class="wrap">'+
    '<div class="lhead"><button class="back" onclick="go(\'goethe\')">›</button>'+
    '<div><h2 class="ltitle" style="font-size:18px">'+esc(G.name)+'</h2><p class="lsub">نموذج تدريب بنفس شكل الامتحان</p></div></div>'+
    '<div class="card">'+tbl+
      '<div class="rowline" style="margin-top:8px"><b>النجاح</b><span>'+(G.module_pass?'كل موديول من 60':'60 من 100')+'</span></div></div>'+
    '<div class="card tight"><p class="small">Lesen وHören بيتصححوا تلقائيًا. Schreiben وSprechen تقييم ذاتي: بتقارن إجابتك بالنموذج وتعلّم اللي حققته. الوقت بيمشي لوحده زي الامتحان الحقيقي.</p></div>'+
    '<button class="btn gold" style="margin-top:8px" onclick="gxStart(\''+id+'\')">'+ic('cap',17)+' ابدأ الامتحان</button>'+
    '</div>';
  }
  if(GEX.phase==='result'){
    const r=gxScore();
    const passed=r.secs.filter(function(s){return s.pts>=G.module_pass}).length;
    const rows=r.secs.map(function(s){
      const ok=G.module_pass?(s.pts>=G.module_pass?' · ناجح':' · راسب'):'';
      return '<div class="rowline"><b>'+s.t+'</b><span>'+s.pts+' من '+s.max+ok+'</span></div>';
    }).join('');
    return '<div class="wrap">'+
    '<div class="center" style="padding:18px 0 4px">'+
      '<div style="color:'+(r.pass?'var(--ok)':'var(--gold)')+';display:flex;justify-content:center">'+ic(r.pass?'check':'target',48)+'</div>'+
      '<h2 style="margin:8px 0 2px">'+(G.module_pass?(passed+' من 4 موديولات'):(r.total+' من 100'))+'</h2>'+
      '<p class="small">'+(r.pass?'ناجح في النموذج — كمّل تدريب':'مش ناجح — شوف الأجزاء اللي محتاجة شغل')+'</p></div>'+
    '<div class="card">'+rows+
      (G.module_pass?'':'<div class="rowline" style="margin-top:8px"><b>تحريري</b><span>'+r.written+'</span></div>'+
      '<div class="rowline"><b>شفهي</b><span>'+r.oral+'</span></div>')+
      '<div class="rowline"><b>حد النجاح</b><span>'+(G.module_pass?'60 لكل موديول من 100':'60 إجمالي (45 تحريري + 15 شفهي)')+'</span></div></div>'+
    '<p class="small center" style="margin:10px 0">ده تقييم تدريبي من التطبيق، مش نتيجة رسمية من معهد جوته.</p>'+
    '<button class="btn" style="margin-top:4px" onclick="gxStart(\''+id+'\')">'+ic('refresh',16)+' أعد المحاولة</button>'+
    '<button class="btn ghost" style="margin-top:8px" onclick="go(\'goethe\')">رجوع للامتحانات</button>'+
    '</div>';
  }
  const s=G.sections[GEX.sec];
  const arr=GXD[GEX.sec];
  const it=arr[GEX.i];
  const head='<div class="wrap">'+
  '<div class="gxhead"><div><p class="lsub" style="margin:0">'+esc(G.name)+'</p>'+
    '<b style="font-size:15px">'+s.t+' · '+s.ar+'</b></div>'+
    '<span class="pill" id="gxtimer">'+gxFmt(GEX.left)+'</span></div>'+
  '<div class="bar"><i style="width:'+pct(GEX.i+1,arr.length)+'%"></i></div>'+
  '<p class="small" style="margin:6px 0 0">المهمة '+(GEX.i+1)+' من '+arr.length+' · '+s.pts+' نقطة للجزء ده</p>';
  if(it.opts){
    const chosen=(GEX.ans[GEX.sec]||{})[GEX.i];
    const body='<div class="card" style="margin-top:12px">'+
      (it.txt?'<div class="gxtxt">'+esc(it.txt).replace(/\n/g,'<br>')+'</div>':'')+
      (it.say?'<button class="btn gold sm" onclick="speak('+JSON.stringify(it.say).replace(/"/g,'&quot;')+')">'+ic('speaker',15)+' اسمع</button>':'')+
      '<p style="font-size:15px;margin:10px 0 0;color:var(--ink)">'+esc(it.q)+'</p>'+
      '<div style="margin-top:10px">'+it.opts.map(function(o,j){
        return '<button class="qopt'+(chosen===j?' sel':'')+'" onclick="gxPick('+j+')"><span class="k">'+'ABCD'[j]+'</span><span class="v">'+esc(o)+'</span></button>';
      }).join('')+'</div></div>';
    const nav='<div class="actions" style="margin-top:12px">'+
      (GEX.i>0?'<button class="btn ghost sm" onclick="gxPrevItem()">رجوع</button>':'')+
      '<button class="btn" onclick="gxNextItem()">'+(GEX.i+1>=arr.length?'خلّص الجزء':'التالي')+'</button></div>';
    return head+body+nav+'</div>';
  }
  const st=(GEX.self[GEX.sec]||{})[GEX.i]||{};
  const done=it.crit.filter(function(_,j){return !!st[j]}).length;
  return head+
  '<div class="card" style="margin-top:12px">'+
    '<span class="pill gold">تقييم ذاتي</span>'+
    '<p style="font-size:15px;margin:8px 0 0;color:var(--ink)">'+esc(it.q)+'</p>'+
    '<button class="btn ghost sm" style="margin-top:10px" onclick="this.nextElementSibling.style.display=this.nextElementSibling.style.display===\'block\'?\'none\':\'block\'">اعرض النموذج</button>'+
    '<div class="gxmodel" style="display:none">'+esc(it.model||'').replace(/\n/g,'<br>')+'</div>'+
    '<div style="margin-top:12px">'+it.crit.map(function(c,j){
      return '<button class="crit'+(st[j]?' on':'')+'" onclick="gxSelf('+GEX.sec+','+GEX.i+','+j+')"><i>'+(st[j]?'✓':'')+'</i><span>'+esc(c)+'</span></button>';
    }).join('')+'</div>'+
    '<p class="small" style="margin-top:8px">علّمت '+done+' من '+it.crit.length+'</p>'+
  '</div>'+
  '<div class="actions" style="margin-top:12px">'+
    (GEX.i>0?'<button class="btn ghost sm" onclick="gxPrevItem()">رجوع</button>':'')+
    '<button class="btn" onclick="gxNextItem()">'+(GEX.i+1>=arr.length?(GEX.sec+1>=GXD.length?'شوف النتيجة':'خلّص الجزء'):'التالي')+'</button></div></div>';
}

/* ===== v6.5 — اختبار آخر كل درس (خطوة إجبارية داخل الدرس) ===== */
let IQ={id:null,qs:[],i:0,ans:null,score:0,done:false};
function iqStart(id){
  IQ={id:id,qs:qzBuild(id),i:0,ans:null,score:0,done:false};
  render();
}
function iqPick(j){
  if(IQ.ans!==null)return;
  IQ.ans=j;
  const q=IQ.qs[IQ.i];
  if(j===q.ans)IQ.score++;
  else addMis('iq|'+q.q,q.q,q.opts[q.ans],q.opts[j],'اختبار درس'+(IQ.id?' '+IQ.id:''));
  render();
}
function iqNext(id){
  if(IQ.i+1>=IQ.qs.length){
    IQ.done=true;
    if(!S.qz)S.qz={};
    if(!S.qzTry)S.qzTry={};
    S.qzTry[id]=(S.qzTry[id]||0)+1;
    S.qz[id]=Math.max(S.qz[id]||0,IQ.score);
    S.xp+=IQ.score*3;
    save();
    window.scrollTo(0,0);render();return;
  }
  IQ.i++;IQ.ans=null;window.scrollTo(0,0);render();
}
function stepQuiz(l){
  if(IQ.id!==l.id||!IQ.qs.length)IQ={id:l.id,qs:qzBuild(l.id),i:0,ans:null,score:0,done:false};
  const n=IQ.qs.length;
  if(!n)return '<div class="card tight"><p class="small">الاختبار مش متاح للدرس ده.</p></div>'+
    '<div class="actions"><button class="btn" onclick="finishLesson(\''+l.id+'\')">خلّص الدرس ✓</button></div>';
  if(IQ.done){
    const sc=IQ.score,p=pct(sc,n);
    const msg=sc===n?'تمام — خلّصت الدرس بدرجة كاملة':sc>=n-1?'كويس جدًا، غلطة واحدة بس':sc>=Math.ceil(n/2)?'مقبول — بس راجع الدرس تاني':'الدرس محتاج مراجعة قبل ما تكمّل';
    return '<div class="card center">'+
      '<div style="color:'+(sc>=n-1?'var(--ok)':'var(--gold)')+';display:flex;justify-content:center">'+ic(sc>=n-1?'check':'target',44)+'</div>'+
      '<h3 style="margin:8px 0 2px">'+sc+' من '+n+'</h3>'+
      '<p class="small">'+msg+'</p>'+
      '<div class="bar" style="margin:12px 0 6px"><i style="width:'+p+'%"></i></div>'+
      '<p class="small">أحسن نتيجة في الدرس: '+(S.qz[l.id]||0)+' من '+n+'</p></div>'+
      '<div class="actions" style="margin-top:12px">'+
        '<button class="btn ghost" onclick="iqStart(\''+l.id+'\')">'+ic('refresh',15)+' أعد الاختبار</button>'+
        '<button class="btn gold" onclick="finishLesson(\''+l.id+'\')">خلّص الدرس ✓</button></div>';
  }
  const q=IQ.qs[IQ.i];
  const answered=IQ.ans!==null;
  const right=answered&&IQ.ans===q.ans;
  return '<div style="display:flex;align-items:center;justify-content:space-between;margin:6px 0 8px">'+
    '<b style="font-size:15px">اختبار الدرس</b><span class="pill">'+(IQ.i+1)+' من '+n+'</span></div>'+
    '<div class="bar"><i style="width:'+pct(IQ.i,n)+'%"></i></div>'+
    '<div class="card" style="margin-top:12px">'+
      '<span class="pill gold">'+q.tag+'</span>'+
      '<p style="font-size:15px;margin:8px 0 0;color:var(--ink)">'+esc(q.q)+'</p>'+
      (q.word?'<div class="center" style="margin:12px 0 2px"><span style="font-size:'+(q.ltr?26:22)+'px;font-weight:800;direction:'+(q.ltr?'ltr':'rtl')+'">'+esc(q.word)+'</span></div>':'')+
      '<div style="margin-top:12px">'+q.opts.map(function(o,j){
        let cls='qopt';
        if(answered){if(j===q.ans)cls+=' good';else if(j===IQ.ans)cls+=' bad'}
        return '<button class="'+cls+'" onclick="iqPick('+j+')"><span class="k">'+'ABCD'[j]+'</span><span class="v">'+esc(o)+'</span></button>';
      }).join('')+'</div>'+
      (answered?'<div class="actions" style="margin-top:12px"><button class="btn" onclick="iqNext(\''+l.id+'\')">'+(IQ.i+1>=n?'شوف النتيجة':'السؤال اللي بعده')+'</button></div>':'')+
    '</div>'+
    '<p class="small center">'+(answered?(right?'✓ إجابة صح':'✗ الإجابة الصح: '+esc(q.opts[q.ans])):'جاوب على '+n+' أسئلة من الدرس ده')+'</p>';
}


function saveAllLesson(id){
  const l=lesson(id);if(!l)return;
  let n=0;
  l.vocab.forEach(function(v){
    if(!S.saved[v[0]]){
      S.saved[v[0]]={ar:v[1],note:v[2]||'',lesson:id,box:1,due:today(),seen:0,ok:0,lapses:0,m:false};
      n++;
    }
  });
  if(n){S.xp+=n;save();toast('اتحفظت '+n+' كلمة في المراجعة ★');render()}
  else toast('كلمات الدرس كلها محفوظة بالفعل');
}

/* ---------- render ---------- */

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

function lessonSavedKeys(lid){
  const idx=vocabIndex();
  return Object.keys(S.saved||{}).filter(function(k){
    const v=idx[k];
    return v&&v.lesson===lid;
  });
}
function rvLesson(lid){
  const keys=lessonSavedKeys(lid);
  if(!keys.length){toast('مفيش كلمات محفوظة من الدرس ده — دوس ★ على الكلمة');return}
  startReviewList(keys,'lesson');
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
    <div class="rowline"><b>إجمالي كلمات عرفتها</b><span>${okAll}</span></div>
  </div>
  <div class="card tight" style="margin-top:12px">
    ${log.map(function(x){
      const p=x.n?Math.round(x.ok*100/x.n):0;
      return `<div class="rowline"><b>${esc(x.d)} · ${esc(x.t||'')}</b><span style="white-space:nowrap">${p}% · ${x.n} كلمة</span></div><p class="small" style="margin:0 0 8px">${esc(modeName(x.mode))}</p>`;
    }).join('')}
  </div>
  <button class="btn ghost" style="margin-top:12px" onclick="if(confirm('تمسح سجل الجلسات؟')){S.rvLog=[];save();render()}">امسح السجل</button>
  `:`<div class="card" style="margin-top:14px"><b>مفيش جلسات لسه</b>
    <p class="small" style="margin-top:6px">أول ما تخلّص مراجعة، هتظهر هنا بتاريخها ودقتها.</p>
    <button class="btn gold" style="margin-top:10px" onclick="go('review')">${ic('refresh',16)} ابدأ مراجعة</button></div>`}
  </div>`;
}

/* ---------- v7.6: تصدير كلماتي CSV ---------- */
let VOC_NORM=null;
function vocabNormMap(){
  if(!VOC_NORM){
    VOC_NORM={};
    allVocab().forEach(function(w){
      const k=norm(String(w.de).replace(/^(der|die|das)\s+/,''));
      if(VOC_NORM[k]===undefined)VOC_NORM[k]=w;
    });
  }
  return VOC_NORM;
}
function wordsCsvTxt(){
  const ks=Object.keys(S.saved||{});
  const idx=vocabIndex(),nm=vocabNormMap();
  const rows=[['الكلمة','المعنى','المستوى','الدرس','الصندوق','الاستحقاق','أخطاء','ملاحظة']];
  ks.forEach(function(k){
    const w=normW(S.saved[k]);
    const v=idx[k]||nm[norm(k)]||{};
    const ls=v.lesson?lesson(v.lesson):null;
    rows.push([k,w.ar||'',v.level||'',ls?ls.de:'',w.box,w.due||'',w.lapses,(S.wn&&S.wn[k])||'']);
  });
  const csv='\ufeff'+rows.map(function(r){
    return r.map(function(c){return '"'+String(c).replace(/"/g,'""')+'"'}).join(',');
  }).join('\r\n');
  return csv;
}
function exportWordsCsv(){
  const ks=Object.keys(S.saved||{});
  if(!ks.length){toast('مفيش كلمات محفوظة لسه');return}
  saveBlob(new Blob([wordsCsvTxt()],{type:'text/csv;charset=utf-8'}),'weg-words.csv');
  toast('اتصدّرت '+ks.length+' كلمة');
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
function dctReviewWrong(){
  const wrong=DCT.res.filter(function(x){return !x.good}).map(function(x){return x.de});
  const keys=wrong.filter(function(k){return !!S.saved[k]});
  const missing=wrong.length-keys.length;
  if(!keys.length){toast('الغلطات مش في المحفوظات — احفظ الكلمة بـ ★ الأول');return}
  DCT={on:false,list:[],i:0,val:'',ok:0,no:0,done:false,res:[]};
  startReviewList(keys,'dict');
  if(missing)toast('اتجاهلنا '+missing+' كلمة مش محفوظة');
}

/* ---------- v8.1: إملاء الجمل (بند 84) ---------- */
let SD={on:false,list:[],i:0,val:'',ok:0,no:0,done:false,res:[]};
function sdPool(){
  const out=[];
  LESSONS.forEach(function(l){
    ((l.dialog||{}).lines||[]).forEach(function(ln){
      const s=String(ln[1]||'').trim();
      const w=s.split(/\s+/).filter(Boolean);
      if(w.length>=4&&w.length<=12)out.push({de:s,ar:String(ln[2]||''),who:String(ln[0]||''),level:l.level,lid:l.id});
    });
  });
  return out;
}
function sdNorm(s){
  return norm(String(s||'').replace(/[.,!?;:„“”"'’()–—-]/g,' ').replace(/\s+/g,' ').trim());
}
function sdStart(){
  const pool=sdPool();
  if(pool.length<3){toast('محتاج جمل أكتر');return}
  const done=S.done||{};
  const mine=pool.filter(function(x){return done[x.lid]});
  const src=mine.length>=6?mine:pool;
  SD={on:true,list:shuffleArr(src.slice()).slice(0,6),i:0,val:'',ok:0,no:0,done:false,res:[]};
  if(route.v!=='sdict'){go('sdict');return}
  speak(SD.list[0].de);render();
}
function sdStop(){
  SD={on:false,list:[],i:0,val:'',ok:0,no:0,done:false,res:[]};
  if(route.v!=='sdict'){go('sdict');return}
  render();
}
function sdSet(v){SD.val=v}
function sdKey(e){if(e&&e.key==='Enter'&&!e.shiftKey){e.preventDefault();sdCheck()}}
function sdHear(){const x=SD.list[SD.i];if(x)speak(x.de)}
function sdCheck(){
  const x=SD.list[SD.i];
  if(!x||SD.done)return;
  const good=sdNorm(SD.val)===sdNorm(x.de);
  if(good){SD.ok++}else{SD.no++;addMis('sd|'+x.de,'اكتب الجملة اللي سمعتها',x.de,String(SD.val||''),'إملاء الجمل')}
  SD.res.push({de:x.de,ar:x.ar,got:String(SD.val||''),good:good});
  SD.val='';
  if(SD.i+1>=SD.list.length){SD.done=true;window.scrollTo(0,0);render();return}
  SD.i++;window.scrollTo(0,0);speak(SD.list[SD.i].de);render();
}
function viewSDict(){
  if(!SD.on&&!SD.done){
    const pool=sdPool();
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">إملاء الجمل</h2>
      <p class="lsub">تسمع جملة كاملة من الحوارات وتكتبها — 6 جمل</p></div></div>
    <div class="card" style="margin-top:14px">
      <b>إزاي بيشتغل</b>
      <p class="small" style="margin-top:6px">هتسمع جملة كاملة من حوارات الدروس، وتكتبها زي ما سمعتها. النقاط والفواصل مش مهمة.</p>
      <p class="small" style="margin-top:6px">${pool.length>=3?('عندك '+pool.length+' جملة جاهزة من الحوارات.'):'محتاج دروس أكتر الأول.'}</p>
      <button class="btn gold" style="margin-top:12px" onclick="sdStart()">${ic('pen',16)} ابدأ إملاء الجمل</button>
    </div>
    <p class="small center" style="margin-top:14px">الصوت من جهازك — بيشتغل من غير نت.</p>
    </div>`;
  }
  if(SD.done){
    const tot=SD.ok+SD.no, acc=tot?Math.round(SD.ok*100/tot):0;
    const wrong=SD.res.filter(function(x){return !x.good});
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">نتيجة إملاء الجمل</h2>
      <p class="lsub">${SD.ok} صح من ${tot} جملة</p></div></div>
    <div class="card center" style="margin-top:14px">
      <div class="ring big">${ring(acc)}<b>${acc}%</b></div>
      <p style="margin-top:8px">${SD.ok} صح · ${SD.no} غلط</p>
    </div>
    ${wrong.length?`<div class="sectitle"><h2>الجمل اللي ماجابتهاش زي ما هي</h2></div>
      ${wrong.map(function(x){return `<div class="card tight" style="margin-top:10px">
        <p style="direction:ltr;text-align:start;font-weight:700">${esc(x.de)}</p>
        <p class="small" style="margin-top:4px">${esc(x.ar)}</p>
        ${x.got?`<p class="small" style="margin-top:4px;color:var(--muted);direction:ltr;text-align:start">${esc(x.got)}</p>`:''}
        <button class="btn ghost" style="margin-top:8px" onclick="speak('${esc(x.de)}')">${ic('speaker',14)} اسمع</button>
      </div>`}).join('')}`:'<div class="flash" style="margin-top:12px">كل الجمل صح — إملاء ممتاز.</div>'}
    <button class="btn gold" style="margin-top:12px" onclick="sdStart()">${ic('refresh',16)} جرّب تاني</button>
    <button class="btn ghost" style="margin-top:8px" onclick="sdStop()">رجوع</button>
    </div>`;
  }
  const x=SD.list[SD.i];
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="sdStop()">›</button>
    <div><h2 class="ltitle" style="font-size:19px">إملاء الجمل</h2>
    <p class="lsub">${SD.i+1} من ${SD.list.length}${x.level?' · '+x.level:''}</p></div></div>
  <div class="bar" style="margin-top:10px"><i style="width:${pct(SD.i,SD.list.length)}%"></i></div>
  <div class="card center" style="margin-top:12px">
    <p class="small">اسمع الجملة واكتبها</p>
    <button class="btn gold" style="margin-top:10px" onclick="sdHear()">${ic('speaker',18)} اسمع</button>
    <textarea class="inp" id="sdin" rows="3" style="margin-top:12px;direction:ltr;text-align:start;font-size:15px;min-height:88px"
      placeholder="Type the sentence you heard" oninput="sdSet(this.value)" onkeydown="sdKey(event)" autocomplete="off" autocorrect="off" spellcheck="false">${esc(SD.val)}</textarea>
    <div class="actions" style="margin-top:10px">
      <button class="btn" onclick="sdCheck()">${ic('check',16)} حقّق</button>
    </div>
  </div>
  <p class="small center" style="margin-top:12px">${SD.ok} صح · ${SD.no} غلط لحد دلوقتي</p>
  </div>`;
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
    ${wrong.length?`<button class="btn" style="margin-top:12px" onclick="dctReviewWrong()">${ic('refresh',16)} راجع غلطات الإملاء (${wrong.length})</button>`:''}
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

/* ---------- v7.8: مدرّب الساعة بالألماني (بند ٧٧) ---------- */
const TCLK=[
 {h:3,H:15,m:0,de:'Es ist drei Uhr',ar:'الساعة تلاتة بالظبط'},
 {h:3,H:15,m:5,de:'fünf nach drei',ar:'تلاتة وخمس دقايق'},
 {h:3,H:15,m:10,de:'zehn nach drei',ar:'تلاتة وعشر دقايق'},
 {h:3,H:15,m:15,de:'Viertel nach drei',ar:'تلاتة وربع'},
 {h:3,H:15,m:20,de:'zwanzig nach drei',ar:'تلاتة وتلت'},
 {h:3,H:15,m:25,de:'fünf vor halb vier',ar:'خمسة قبل التلاتة والنص'},
 {h:3,H:15,m:30,de:'halb vier',ar:'تلاتة ونص — halb vier معناها نص للتلاتة مش نص لأربعة'},
 {h:3,H:15,m:35,de:'fünf nach halb vier',ar:'تلاتة ونص وخمس دقايق'},
 {h:3,H:15,m:40,de:'zwanzig vor vier',ar:'أربعة إلا تلت'},
 {h:3,H:15,m:45,de:'Viertel vor vier',ar:'أربعة إلا ربع'},
 {h:3,H:15,m:50,de:'zehn vor vier',ar:'أربعة إلا عشر دقايق'},
 {h:3,H:15,m:55,de:'fünf vor vier',ar:'أربعة إلا خمس دقايق'},
 {h:7,H:19,m:30,de:'halb acht',ar:'سبعة ونص'},
 {h:7,H:19,m:15,de:'Viertel nach sieben',ar:'سبعة وربع'},
 {h:9,H:21,m:15,de:'Viertel nach neun',ar:'تسعة وربع'},
 {h:11,H:23,m:45,de:'Viertel vor zwölf',ar:'إحداشر إلا ربع'},
 {h:6,H:18,m:20,de:'zwanzig nach sechs',ar:'ستة وتلت'},
 {h:1,H:13,m:40,de:'zwanzig vor zwei',ar:'واحد إلا تلت'},
 {h:5,H:17,m:50,de:'zehn vor sechs',ar:'خمسة إلا عشر دقايق'},
 {h:8,H:20,m:5,de:'fünf nach acht',ar:'تمانية وخمس دقايق'},
 {h:10,H:22,m:25,de:'fünf vor halb elf',ar:'خمسة قبل العشرة والنص'},
 {h:12,H:12,m:35,de:'fünf nach halb eins',ar:'اتناشر ونص وخمس دقايق'},
 {h:2,H:14,m:10,de:'zehn nach zwei',ar:'اتنين وعشر دقايق'},
 {h:4,H:16,m:55,de:'fünf vor fünf',ar:'أربعة إلا خمس دقايق'},
 {h:9,H:21,m:45,de:'Viertel vor zehn',ar:'تسعة إلا ربع'},
 {h:6,H:18,m:0,de:'sechs Uhr',ar:'ستة بالظبط'},
 {h:11,H:23,m:30,de:'halb zwölf',ar:'إحداشر ونص'},
 {h:1,H:13,m:15,de:'Viertel nach eins',ar:'واحد وربع'}
];
let CLK={mode:'home',qs:[],i:0,pick:null,score:0};
function clkFmt(n){return n<10?'0'+n:String(n)}
function clkBuild(){
  const pool=shuffleArr(TCLK.slice()).slice(0,8);
  return pool.map(function(it){
    const others=shuffleArr(TCLK.filter(function(x){return x.de!==it.de}).map(function(x){return x.de})).slice(0,3);
    const o=shuffleArr([it.de].concat(others));
    return {h:it.h,H:it.H,m:it.m,de:it.de,ar:it.ar,o:o,a:o.indexOf(it.de)};
  });
}
function clkStart(){
  CLK={mode:'quiz',qs:clkBuild(),i:0,pick:null,score:0};
  if(route.v!=='clock'){go('clock');return}
  window.scrollTo(0,0);render();
}
function clkPick(j){
  if(CLK.pick!==null)return;
  CLK.pick=j;
  const q=CLK.qs[CLK.i];
  if(j===q.a){CLK.score++;S.xp+=3}
  else addMis('clk|'+q.h+':'+q.m,'كام الساعة '+q.h+':'+clkFmt(q.m)+'؟',q.de,q.o[j],'مدرّب الساعة');
  save();render();
}
function clkNext(){
  if(CLK.i+1>=CLK.qs.length){
    S.clkBest=Math.max(S.clkBest||0,CLK.score);
    CLK.mode='res';save();window.scrollTo(0,0);render();return;
  }
  CLK.i++;CLK.pick=null;window.scrollTo(0,0);render();
}
function viewClock(){
  if(CLK.mode==='quiz'){
    const q=CLK.qs[CLK.i];
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="CLK.mode='home';render()">›</button>
      <div><h2 class="ltitle" style="font-size:19px">الساعة بالألماني</h2><p class="lsub">سؤال ${CLK.i+1} من ${CLK.qs.length}</p></div></div>
    <div class="bar" style="margin-top:10px"><i style="width:${pct(CLK.i,CLK.qs.length)}%"></i></div>
    <div class="card center" style="margin-top:12px">
      <p class="small">إزاي بنقول الساعة دي بالألماني؟</p>
      <b style="font-size:40px;direction:ltr;display:block;margin:8px 0 2px">${q.h}:${clkFmt(q.m)}</b>
      <p class="small" style="direction:ltr">${q.H}:${clkFmt(q.m)}</p>
    </div>
    <div style="margin-top:12px">
      ${q.o.map(function(o,j){let cls='qopt';if(CLK.pick!==null){if(j===q.a)cls+=' ok';else if(j===CLK.pick)cls+=' bad'}
        return `<button class="${cls}" onclick="clkPick(${j})"><span class="k">${'ABCD'[j]}</span><span class="v" style="direction:ltr">${esc(o)}</span></button>`}).join('')}
    </div>
    ${CLK.pick!==null?`<div class="card tight" style="margin-top:10px"><p class="small">${esc(q.ar)}</p></div>`:''}
    <div class="actions" style="margin-top:12px"><button class="btn" onclick="clkNext()" ${CLK.pick===null?'style="opacity:.45"':''}>${CLK.i+1>=CLK.qs.length?'شوف النتيجة':'السؤال اللي بعده'}</button></div>
    </div>`;
  }
  if(CLK.mode==='res'){
    const tot=CLK.qs.length,acc=tot?Math.round(CLK.score*100/tot):0;
    return `<div class="wrap">
    <div class="lhead"><button class="back" onclick="go('more')">›</button>
      <div><h2 class="ltitle" style="font-size:19px">نتيجة مدرّب الساعة</h2><p class="lsub">${CLK.score} من ${tot}</p></div></div>
    <div class="card center" style="margin-top:14px">
      <div class="ring big">${ring(acc)}<b>${acc}%</b></div>
      <p style="margin-top:8px">${CLK.score} صح · ${tot-CLK.score} غلط</p>
      <p class="small" style="margin-top:6px">أحسن نتيجة: ${S.clkBest||CLK.score} من ${tot}</p>
    </div>
    <button class="btn gold" style="margin-top:12px" onclick="clkStart()">${ic('refresh',16)} جولة جديدة</button>
    <button class="btn ghost" style="margin-top:8px" onclick="CLK.mode='home';render()">رجوع</button>
    </div>`;
  }
  return `<div class="wrap">
  <div class="lhead"><button class="back" onclick="go('more')">›</button>
    <div><h2 class="ltitle" style="font-size:19px">الساعة بالألماني</h2><p class="lsub">كام الساعة؟ اختار الجملة الصح</p></div></div>
  <div class="card" style="margin-top:12px">
    <b>القاعدة في سطرين</b>
    <p class="small" style="margin-top:6px">nach يعني بعد الساعة · vor يعني قبل الساعة · Viertel يعني ربع</p>
    <p class="small" style="margin-top:6px">halb vier معناها تلاتة ونص، مش أربعة ونص. الألماني بيعد للنصاية اللي جاية.</p>
  </div>
  <button class="btn gold" style="margin-top:14px" onclick="clkStart()">${ic('bell',16)} ابدأ ٨ أسئلة</button>
  <p class="small center" style="margin-top:12px">الأوقات كلها بعد الضهر — ٣:٠٠ يعني ١٥:٠٠.</p>
  </div>`;
}

function render(){
  if(route.v!=='game'&&GMI){clearInterval(GMI);GMI=null;if(GM.on)GM.on=false}
  if(route.v!=='gexam'&&GXT){clearInterval(GXT);GXT=null}
  if(route.v!=='rt'&&RT.int){clearInterval(RT.int);RT.int=null;RT.on=false}
  if(route.v!=='lquiz'&&LQT){clearInterval(LQT);LQT=null}
  if(route.v!=='listen'&&LN.on){LN.on=false;clearTimeout(LN.t);LN.t=null}
  applyTheme();
  const v=route.v;
  let html='';
  if(v==='home')html=viewHome();
  else if(v==='levels')html=viewLevels();
  else if(v==='level')html=viewLevel(route.id);
  else if(v==='lesson')html=viewLesson(route.id);
  else if(v==='review')html=viewReview();
  else if(v==='quiz')html=viewQuiz(route.id);
  else if(v==='grammar')html=viewGrammar();
  else if(v==='verbs')html=viewVerbs();
  else if(v==='dict')html=viewDict();
  else if(v==='placement')html=viewPlacement();
  else if(v==='exams')html=viewExams();
  else if(v==='tracks')html=viewTracks();
  else if(v==='more')html=viewMore();
  else if(v==='reminder')html=viewReminder();
  else if(v==='stats')html=viewStats();
  else if(v==='dlg')html=viewDlg(route.id);
  else if(v==='speak')html=viewSpeak(route.id);
  else if(v==='write')html=viewWrite(route.id);
  else if(v==='writelist')html=viewWriteList();
  else if(v==='game')html=viewGame();
  else if(v==='achv')html=viewAchv();
  else if(v==='goal')html=viewGoal();
  else if(v==='nums')html=viewNums();
  else if(v==='backup')html=viewBackup();
  else if(v==='phrases')html=viewPhrases();
  else if(v==='irregular')html=viewIrregular();
  else if(v==='plan')html=viewPlan();
  else if(v==='myplan')html=viewMyPlan();
  else if(v==='notes')html=viewNotes();
  else if(v==='calendar')html=viewCalendar();
  else if(v==='miscards')html=viewMisCards();
  else if(v==='theme')html=viewTheme();
  else if(v==='tap')html=viewTap();
  else if(v==='daily')html=viewDaily();
  else if(v==='acadvocab')html=viewAcadVocab();
  else if(v==='piccards')html=viewPicCards();
  else if(v==='artikel')html=viewArtikel();
  else if(v==='prep')html=viewPrep();
  else if(v==='exama1')html=viewExamA1();
  else if(v==='exama2')html=viewExamA2();
  else if(v==='exama3')html=viewExamA3();
  else if(v==='exama4')html=viewExamA4();
  else if(v==='exama5')html=viewExamA5();
  else if(v==='exama6')html=viewExamA6();
  else if(v==='sounds')html=viewSounds();
  else if(v==='tips')html=viewTips();
  else if(v==='roadmap')html=viewRoadmap();
  else if(v==='about')html=viewAbout();
  else if(v==='progress')html=viewProgress();
  else if(v==='listen')html=viewListen();
  else if(v==='dictation')html=viewDictation();
  else if(v==='sdict')html=viewSDict();
  else if(v==='sents')html=viewSents();
  else if(v==='sscards')html=viewSsCards();
  else if(v==='lquiz')html=viewLQuiz();
  else if(v==='vprep')html=viewVPrep();
  else if(v==='wctx')html=viewWCtx();
  else if(v==='lqlog')html=viewLqLog();
  else if(v==='clock')html=viewClock();
  else if(v==='rvlog')html=viewRvLog();
  else if(v==='cert')html=viewCert(route.id);
  else if(v==='goethe')html=viewGoethe();
  else if(v==='gexam')html=viewGExam(route.id);
  else if(v==='offline')html=viewOffline();
  else if(v==='jump')html=viewJump();
  else if(v==='mis')html=viewMis();
  else if(v==='wordsquiz')html=viewWordsQuiz();
  else if(v==='cards')html=viewCards();
  else if(v==='final')html=viewFinal();
  else if(v==='gexh')html=viewGexh();
  else if(v==='rt')html=viewRt();
  else if(v==='finaltest')html=viewFinalTest();
  else html=viewHome();
  $('#main').innerHTML=offlineBar()+html;
  $('#hdr').innerHTML=header();
  $('#nav').innerHTML=nav(v);
}
parseHash();render();
setTimeout(checkReminder,1200);
setInterval(checkReminder,60000);
setInterval(goalTick,30000);
let lastEff=effTheme();
setInterval(function(){
  const e=effTheme();
  if(e!==lastEff){lastEff=e;applyTheme();if(tmode()==='auto')render()}
},60000);
