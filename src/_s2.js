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
  const days=['الأحد','الاتنين','التلات','الأربع','الخميس','الجمعة','السبت'];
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
