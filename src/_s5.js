/* ===== v6.5 — اختبار آخر كل درس (خطوة إجبارية داخل الدرس) ===== */
let IQ={id:null,qs:[],i:0,ans:null,score:0,done:false};
function iqStart(id){
  IQ={id:id,qs:qzBuild(id),i:0,ans:null,score:0,done:false};
  render();
}
function iqPick(j){
  if(IQ.ans!==null)return;
  IQ.ans=j;
  if(j===IQ.qs[IQ.i].ans)IQ.score++;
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
