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
      '<div class="pgstats">'+
        '<span>'+ic('cap',13)+' اختبارات: '+(q?q.avg+' من 5':'لسه')+'</span>'+
        '<span>'+ic('star',13)+' كلمات محفوظة: '+sw+'</span>'+
        '<span>'+ic('refresh',13)+' مراجعة: '+dueInLevel(l.id)+' مستنية</span>'+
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
