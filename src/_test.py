# -*- coding: utf-8 -*-
import io, json, os, subprocess, sys
sys.path.insert(0, '/downloads/weg/src')

html = io.open('/downloads/weg/src/index.html', encoding='utf-8').read()
anchor = '<script>\nconst DATA = '
assert html.count(anchor) == 1
st = {'done': {'a1-1': True, 'a1-2': True}, 'saved': {'Hallo': {'ar': 'أهلاً', 'note': '', 'lesson': 'a1-1', 'box': 2, 'due': '2026-12-09', 'seen': 2, 'ok': 1, 'lapses': 1, 'm': False}},
      'xp': 100, 'streak': 2, 'lastDay': '2026-12-09', 'theme': 'dark', 'tmode': 'dark', 'ex': {}, 'rate': 0.92,
      'qz': {}, 'qzTry': {}, 'doneAt': {'a1-1': '2026-12-08'}, 'gex': {}, 'name': 'محمد ماجد'}
inj = '<script>try{localStorage.setItem("weg_state_v1",%s)}catch(e){}</script>\n' % json.dumps(json.dumps(st, ensure_ascii=False))
harness = r'''
<pre id="RESULT" style="position:fixed;z-index:9999;background:#000;color:#0f0;font-size:9px;top:0;left:0;width:100%;max-height:100%;overflow:auto"></pre>
<script>
var LOG=[];
window.onerror=function(m,s,l){LOG.push('JSERR '+m+' @'+l)};
function T(n,f){try{f();LOG.push('OK '+n)}catch(e){LOG.push('FAIL '+n+' :: '+(e&&e.message))}}
setTimeout(function(){
  var routes=['home','levels','level/A1','lesson/a1-1/0','lesson/a1-1/1','lesson/a1-1/2','lesson/a1-1/3','lesson/a1-1/4','lesson/a1-1/5','review','quiz/a1-1','grammar','verbs','dict','placement','exams','tracks','more','reminder','stats','game','achv','goal','nums','backup','phrases','irregular','plan','theme','tap','daily','acadvocab','piccards','artikel','prep','exama1','sounds','tips','roadmap','about','progress','cert','cert/A1','cert/A2','goethe','gexam/A1','gexam/A2','gexam/B1','offline','jump','mis','cards','wordsquiz','final','finaltest','gexh','rt','writelist','dlg/a1-1','speak/a1-1','write/a1-1','myplan','notes','calendar','miscards','listen','rvlog','dictation','lesson/a1-1/9'];
  routes.forEach(function(r){
    T('route '+r,function(){
      location.hash='#/'+r;parseHash();render();
      var h=document.getElementById('main').innerHTML;
      if(!h||h.length<40)throw new Error('empty view');
      if(h.indexOf('undefined')>-1)throw new Error('has undefined');
    });
  });
  T('inline quiz flow',function(){
    location.hash='#/lesson/a1-1/5';parseHash();render();
    iqStart('a1-1');
    for(var k=0;k<12&&!IQ.done;k++){
      var q=IQ.qs[IQ.i];
      iqPick(q.ans);iqNext('a1-1');
    }
    if(!IQ.done)throw new Error('quiz not done');
    if(IQ.score!==IQ.qs.length)throw new Error('score '+IQ.score+'/'+IQ.qs.length);
  });
  ['A1','A2','B1'].forEach(function(id){
    T('exam run '+id,function(){
      GEX.phase='intro';gxStart(id);
      var guard=0;
      while(GEX.phase==='run'&&guard++<400){
        var it=GXD[GEX.sec][GEX.i];
        if(it.opts){gxPick(it.a)}else{for(var j=0;j<it.crit.length;j++)gxSelf(GEX.sec,GEX.i,j)}
        gxNextItem();
      }
      if(GEX.phase!=='result')throw new Error('phase '+GEX.phase);
      var r=gxScore();
      LOG.push('  '+id+' total='+r.total+' pass='+r.pass+' secs='+r.secs.map(function(s){return s.pts}).join(','));
      if(r.total!==(id==='B1'?400:100))throw new Error('total '+r.total);
      if(!r.pass)throw new Error('perfect run not pass');
    });
  });
  T('finish lesson after quiz',function(){
    location.hash='#/lesson/a1-3/5';parseHash();render();
    iqStart('a1-3');
    var g=0;
    while(!IQ.done&&g++<12){var q=IQ.qs[IQ.i];iqPick(q.ans);iqNext('a1-3')}
    if(!IQ.done)throw new Error('quiz stuck');
    finishLesson('a1-3');
    if(!S.done['a1-3'])throw new Error('lesson not marked');
    if(!S.doneAt['a1-3'])throw new Error('no doneAt');
    LOG.push('  qz best '+S.qz['a1-3']+' tries '+(S.qzTry['a1-3']||0));
  });
  T('cert gate',function(){
    location.hash='#/cert/A2';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('لسه مقفولة')<0)throw new Error('gate missing');
  });
  T('cert canvas+pdf',function(){
    location.hash='#/cert/A1';parseHash();render();
    var c=certCanvas();
    var jpg=c.toDataURL('image/jpeg',0.9).split(',')[1];
    var b=makeCertPdf(jpg,c.width,c.height);
    var head='';for(var i=0;i<5;i++)head+=String.fromCharCode(b[i]);
    if(head!=='%PDF-')throw new Error('bad header '+head);
    LOG.push('  PDF bytes '+b.length);
    window.__PDFB64=btoa(Array.prototype.map.call(b,function(x){return String.fromCharCode(x)}).join(''));
  });
  T('quick jump',function(){
    location.hash='#/jump';parseHash();render();
    if(!document.getElementById('jqi'))throw new Error('no jump input');
    jq='Haus';renderJump();
    var n=document.querySelectorAll('#jres .jrow').length;
    if(!n)throw new Error('no results for Haus');
    LOG.push('  jump Haus rows '+n);
    jq='جوته';renderJump();
    if(!document.querySelectorAll('#jres .jrow').length)throw new Error('no arabic results');
    jq='zzqqxx';renderJump();
    if(document.querySelectorAll('#jres .jrow').length)throw new Error('expected empty state');
    if(document.getElementById('jres').innerHTML.indexOf('مفيش نتيجة')<0)throw new Error('no empty msg');
    jq='';
  });
  T('dict cap',function(){
    location.hash='#/dict';parseHash();render();
    var n=document.querySelectorAll('#dlist .vocab').length;
    if(n<20||n>200)throw new Error('dict rows '+n);
    dq='a';renderDictList();
    var m=document.querySelectorAll('#dlist .vocab').length;
    if(m>200)throw new Error('dict not capped '+m);
    LOG.push('  dict rows '+n+' filtered '+m);
    dq='';dl='all';dLimit=80;
  });
  T('mistake bank',function(){
    location.hash='#/lesson/a1-1/5';parseHash();render();
    iqStart('a1-1');
    var q=IQ.qs[IQ.i];
    iqPick((q.ans+1)%q.opts.length);
    if(!Object.keys(S.mis||{}).length)throw new Error('no mistake recorded');
    location.hash='#/mis';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('أخطائي')<0||h.indexOf('عدد الأخطاء')<0)throw new Error('mis view incomplete');
    LOG.push('  mistakes '+Object.keys(S.mis).length);
  });
  T('step resume',function(){
    location.hash='#/lesson/a1-2/0';parseHash();render();
    L.step=0;nextStep();nextStep();
    if(S.step['a1-2']!==2)throw new Error('step not saved '+S.step['a1-2']);
    L={step:0,id:null};
    location.hash='#/lesson/a1-2';parseHash();render();
    if(L.step!==2)throw new Error('resume failed '+L.step);
  });
  T('level search',function(){
    location.hash='#/level/A1';parseHash();render();
    var first=(document.querySelector('#lvlist .lesson .t b')||{}).textContent||'';
    lvq=first.slice(0,4);renderLvList('A1');
    var n=document.querySelectorAll('#lvlist .lesson').length;
    if(n<1)throw new Error('no filtered lessons for '+lvq);
    LOG.push('  level search rows '+n);
    lvq='';renderLvList('A1');
    if(!document.querySelectorAll('#lvlist .lesson').length)throw new Error('empty list after reset');
  });
  T('dict saved filter',function(){
    location.hash='#/dict';parseHash();render();
    dl='saved';renderDictList();
    var n=document.querySelectorAll('#dlist .vocab').length;
    if(n<1)throw new Error('no saved rows');
    dl='all';renderDictList();
  });
  T('font size',function(){
    setFs('l');
    if(document.documentElement.getAttribute('data-fs')!=='l')throw new Error('fs not applied');
    setFs('m');
    if(document.documentElement.getAttribute('data-fs')!=='m')throw new Error('fs reset failed');
  });
  T('words quiz',function(){
    ['Haus','Baum','Wasser','Buch','Tisch'].forEach(function(w,i){
      S.saved[w]={ar:'معنى'+(i+1),note:'',lesson:'a1-1',box:1,due:'2026-12-01',seen:1,ok:1,lapses:0,m:false};
    });
    save();
    location.hash='#/wordsquiz';parseHash();render();
    wqStart();
    if(!WQ.qs.length)throw new Error('no questions built');
    var g=0;
    while(!WQ.done&&g++<20){var q=WQ.qs[WQ.i];wqPick(q.ans);wqNext()}
    if(WQ.score!==WQ.qs.length)throw new Error('score '+WQ.score+'/'+WQ.qs.length);
    LOG.push('  words quiz '+WQ.score+'/'+WQ.qs.length);
  });
  T('cards + csv',function(){
    location.hash='#/cards';parseHash();render();
    cdStart();
    if(!CD.list.length)throw new Error('no due cards');
    if(typeof CD.list[0].de!=='string')throw new Error('card has no word');
    cdFlip();
    if(!CD.flip)throw new Error('flip failed');
    location.hash='#/cards';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('بطاقات')<0)throw new Error('cards view missing');
    try{exportWordsCsv();LOG.push('  csv export ran')}catch(e){LOG.push('  csv export threw (headless ok): '+e.message)}
  });
  T('final review',function(){
    location.hash='#/final';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('المراجعة النهائية')<0||h.indexOf('اختبار نهائي')<0)throw new Error('final view incomplete');
    fqStart();
    if(FQ.qs.length<5)throw new Error('too few questions '+FQ.qs.length);
    var g=0;
    while(!FQ.done&&g++<30){var q=FQ.qs[FQ.i];fqPick(q.ans);fqNext()}
    if(FQ.score!==FQ.qs.length)throw new Error('score '+FQ.score+'/'+FQ.qs.length);
    LOG.push('  final quiz '+FQ.score+'/'+FQ.qs.length);
  });
  T('exam history',function(){
    location.hash='#/gexh';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('سجل الامتحانات')<0)throw new Error('gexh view missing');
    if(!(S.gexH||[]).length)throw new Error('no history recorded');
    LOG.push('  gexH '+S.gexH.length);
  });
  T('content search',function(){
    var h=contentHits('Mutter',norm('Mutter'),8);
    if(!h.length)throw new Error('no content hits');
    if(!h[0].id)throw new Error('hit without lesson');
    location.hash='#/jump';parseHash();render();
    jq='Mutter';renderJump();
    if(document.getElementById('jres').innerHTML.indexOf('جوه الدروس')<0)throw new Error('no content group in jump');
    jq='';
  });
  T('keyboard shortcuts',function(){
    location.hash='#/lesson/a1-1/5';parseHash();render();
    iqStart('a1-1');
    if(IQ.ans!==null)throw new Error('already answered');
    document.dispatchEvent(new KeyboardEvent('keydown',{key:'1',bubbles:true}));
    if(IQ.ans===null)throw new Error('key 1 did not answer');
    LOG.push('  key1 -> option '+IQ.ans);
  });
  T('60s review',function(){
    ['Haus','Baum','Wasser','Buch','Tisch'].forEach(function(w,i){
      S.saved[w]={ar:'معنى'+(i+1),note:'',lesson:'a1-1',box:1,due:'2026-12-01',seen:1,ok:1,lapses:0,m:false};
    });
    save();
    location.hash='#/rt';parseHash();render();
    rtStart();
    if(!RT.on)throw new Error('timer not started');
    if(!RT.list.length)throw new Error('no cards');
    rtMark(true);
    LOG.push('  rt right '+RT.right+' wrong '+RT.wrong);
    rtEnd();
    if(RT.on)throw new Error('timer not stopped');
    location.hash='#/rt';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('٦٠ ثانية')<0)throw new Error('result view missing');
  });
  T('lesson note',function(){
    location.hash='#/lesson/a1-1/0';parseHash();render();
    toggleNote();
    setNote('a1-1','ملاحظة تجريبية');
    if(S.notes['a1-1']!=='ملاحظة تجريبية')throw new Error('note not saved');
    location.hash='#/lesson/a1-1/0';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('ملاحظتي على الدرس')<0||h.indexOf('ملاحظة تجريبية')<0)throw new Error('note not shown');
    LN_ON=false;
  });
  T('word note',function(){
    var WD=allVocab()[0].de;
    location.hash='#/dict';parseHash();render();
    wnSet(WD,'ملاحظة على كلمة البيت');
    if(wnGet(WD)!=='ملاحظة على كلمة البيت')throw new Error('note not saved');
    if(wnCount()<1)throw new Error('wnCount 0');
    dq=WD;dl='all';location.hash='#/dict';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('ملاحظة على كلمة البيت')<0)throw new Error('note not shown in dict');
    wnOpen(WD);
    if(WN_OPEN!==WD)throw new Error('editor not open');
    if(document.getElementById('main').innerHTML.indexOf('wnote')<0)throw new Error('editor missing');
    dl='wnotes';renderDictList();
    if(document.getElementById('dlist').innerHTML.indexOf(WD)<0)throw new Error('wnotes filter missing');
    dl='all';dq='ملاحظة على';renderDictList();
    if(document.getElementById('dlist').innerHTML.indexOf(WD)<0)throw new Error('note search failed');
    dq='';dl='all';wnOpen(WD);
    if(WN_OPEN!=='')throw new Error('editor not closed');
    wnSet(WD,'');
    if(wnGet(WD)!=='')throw new Error('note not cleared');
  });
  T('mistake search',function(){
    S.mis={};save();
    addMis('k1','إيه الأداة الصح: ___ Mutter?','Die','Der','اختبار درس a1-1');
    addMis('k2','إيه معنى Haus?','البيت','الشجرة','اختبار كلماتي');
    addMis('k3','Guten ___ (في الصبح)','Morgen','Nacht','امتحان جوته A1');
    location.hash='#/mis';parseHash();render();
    if(misFiltered().length!==3)throw new Error('filter all '+misFiltered().length);
    misSetF('lesson');if(misFiltered().length!==1)throw new Error('lesson filter');
    misSetF('exam');if(misFiltered().length!==1)throw new Error('exam filter');
    misSetF('other');if(misFiltered().length!==1)throw new Error('other filter');
    misSetF('all');
    misSetQ('Mutter');if(misFiltered().length!==1)throw new Error('q search');
    misSetQ('البيت');if(misFiltered().length!==1)throw new Error('arabic search');
    misSetQ('جوته');if(misFiltered().length!==1)throw new Error('where search');
    if(document.getElementById('mislist').innerHTML.indexOf('مفيش غلطة')>-1)throw new Error('list empty');
    misSetQ('zzzz');
    if(misFiltered().length!==0)throw new Error('no-match');
    if(document.getElementById('mislist').innerHTML.indexOf('مفيش غلطة')<0)throw new Error('empty state missing');
    misSetQ('');
    location.hash='#/mis';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('mislist')<0)throw new Error('search box missing');
  });
  T('my plan',function(){
    location.hash='#/myplan';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('خطتي النهارده')<0)throw new Error('title missing');
    if(h.indexOf('undefined')>-1)throw new Error('undefined in view');
    var steps=myPlanSteps();
    if(steps.length!==5)throw new Error('steps '+steps.length);
    steps.forEach(function(s){if(!s.t||!s.s)throw new Error('step text missing')});
    var dn=myPlanDone();
    if(dn<0||dn>5)throw new Error('done count '+dn);
    S.saved={'Haus':{ar:'البيت',note:'',lesson:'a1-1',box:1,due:'2026-12-09',seen:1,ok:0,lapses:1,m:false}};save();
    if(myPlanSteps()[0].done)throw new Error('review step open expected with due words');
    if(myPlanSteps()[1].done)throw new Error('hard step open expected with a lapsed word');
    S.saved={};S.qz={'a1-1':2,'a1-2':3};S.done={'a1-1':true,'a1-2':true};save();
    var w=myWeakLevel();
    if(!w)throw new Error('weak level missing');
    LOG.push('  weak '+w.lv+' acc='+w.acc+' n='+w.n+' mis='+w.miss);
    location.hash='#/myplan';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('أضعف مستوى')<0)throw new Error('weak card missing');
  });
  T('notes export',function(){
    S.wn={};S.notes={};save();
    location.hash='#/notes';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('لسه مفيش ملاحظات')<0)throw new Error('empty notes state missing');
    var w0=allVocab()[0].de, l0=LESSONS[0].id;
    wnSet(w0,'ملاحظة كلمة للتصدير');
    setNote(l0,'ملاحظة درس للتصدير');
    if(notesWordList().length!==1)throw new Error('word list '+notesWordList().length);
    if(notesLessonList().length!==1)throw new Error('lesson list '+notesLessonList().length);
    var txt=notesTxt();
    if(txt.indexOf('ملاحظة كلمة للتصدير')<0)throw new Error('word note missing in txt');
    if(txt.indexOf('ملاحظة درس للتصدير')<0)throw new Error('lesson note missing in txt');
    if(txt.indexOf('Weg')<0)throw new Error('header missing');
    location.hash='#/notes';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('ملاحظة كلمة للتصدير')<0)throw new Error('notes view missing word note');
    if(h.indexOf('ملاحظة درس للتصدير')<0)throw new Error('notes view missing lesson note');
    exportNotes();
    LOG.push('  notes txt '+txt.length+' chars');
  });
  T('dictionary sort',function(){
    S.saved={'Aaa':{ar:'أ',box:1,seen:4,ok:1,lapses:3,due:'2026-12-01',m:false},
             'Bbb':{ar:'ب',box:5,seen:4,ok:4,lapses:0,due:'2026-12-20',m:false},
             'Ccc':{ar:'ج',box:2,seen:2,ok:1,lapses:1,due:'2026-12-02',m:false}};save();
    rvSort('recent');
    if(rvDictKeys().length!==3)throw new Error('len recent');
    rvSort('hard');
    var b=rvDictKeys();
    if(b[0]!=='Aaa')throw new Error('hardest first got '+b[0]);
    if(b[2]!=='Bbb')throw new Error('easiest last got '+b[2]);
    LOG.push('  hard order '+b.join(','));
    rvDel('Bbb');
    if(S.saved['Bbb'])throw new Error('key delete failed');
    if(!S.saved['Aaa'])throw new Error('wrong word deleted');
    rvSort('recent');
  });
  T('exams csv',function(){
    S.gexH=[{id:'A1',date:'2026-12-09',score:78,total:78,pass:true,label:'78 من 100'}];save();
    location.hash='#/gexh';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('CSV')<0)throw new Error('csv button missing');
    exportExamsCsv();
    LOG.push('  exams csv ran');
  });
  T('review card note',function(){
    S.wn={};S.saved={'Haus':{ar:'البيت',box:1,seen:1,ok:0,lapses:1,m:false,due:'2026-12-09'}};
    wnSet('Haus','ملاحظة الكارت');save();
    RV={mode:'due',queue:['Haus'],i:0,ok:0,no:0,flip:true,end:false};
    location.hash='#/review';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('ملاحظة الكارت')<0)throw new Error('note not in card');
    RV={mode:null,queue:[],i:0,ok:0,no:0,flip:false,end:false};
  });
  T('calendar',function(){
    function k(n){var d=new Date();d.setHours(12,0,0,0);d.setDate(d.getDate()-n);return d.toISOString().slice(0,10)}
    S.log={};
    S.log[k(0)]={l:2,w:1,q:0,r:1};
    S.log[k(2)]={l:1};
    S.log[k(10)]={q:3};S.log[k(11)]={q:1};S.log[k(12)]={l:1};S.log[k(13)]={r:2};
    save();
    if(calDays(30).length!==30)throw new Error('window '+calDays(30).length);
    if(calActive(30)!==6)throw new Error('active '+calActive(30));
    if(calStreakNow()!==1)throw new Error('streak now '+calStreakNow());
    if(calLongest(30)!==4)throw new Error('longest '+calLongest(30));
    location.hash='#/calendar';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('تقويم الالتزام')<0)throw new Error('title');
    if(h.indexOf('undefined')>-1)throw new Error('undefined');
    LOG.push('  cal active='+calActive(30)+' longest='+calLongest(30)+' now='+calStreakNow());
  });
  T('mistake cards',function(){
    S.mis={};
    addMis('a','سؤال رقم واحد','إجابة صح','إجابة غلط','اختبار درس a1-1');
    addMis('b','سؤال رقم اتنين','تاني صح','تاني غلط','امتحان جوته A1');
    if(misKeyed().length!==2)throw new Error('keyed '+misKeyed().length);
    mcStart();
    if(route.v!=='miscards')throw new Error('route '+route.v);
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('بطاقة 1 من 2')<0)throw new Error('counter missing');
    if(h.indexOf('إجابة صح')>-1)throw new Error('answer visible before flip');
    mcFlip();
    if(document.getElementById('main').innerHTML.indexOf('إجابة صح')<0)throw new Error('answer hidden after flip');
    mcDrop();
    if(Object.keys(S.mis).length!==1)throw new Error('drop failed');
    LOG.push('  cards left '+Object.keys(S.mis).length);
    S.mis={};save();
  });
  T('progress export',function(){
    S.log={};S.saved={'Haus':{ar:'البيت',box:2,seen:3,ok:2,lapses:2,due:'2026-12-09',m:false}};
    S.gex={A1:{date:'2026-12-09',score:78,total:78,pass:true,label:'78 من 100'}};save();
    var t=progressTxt();
    if(t.indexOf('ملخص تقدّمي')<0)throw new Error('header');
    if(t.indexOf('دروس مكتملة')<0)throw new Error('lessons line');
    if(t.indexOf('Haus')<0)throw new Error('hardest word missing');
    if(t.indexOf('A1: 78 من 100')<0)throw new Error('exam line');
    if(t.indexOf('undefined')>-1)throw new Error('undefined in text');
    exportProgress();
    LOG.push('  progress txt '+t.length+' chars');
  });
  T('notes in search',function(){
    S.notes={};S.wn={};
    var l0=LESSONS[3].id;
    setNote(l0,'كلمة_مميزة في ملاحظتي');
    var hits=contentHits('كلمة_مميزة',norm('كلمة_مميزة'),8);
    if(!hits.length)throw new Error('lesson note not found');
    if(hits[0].t.indexOf('ملاحظة درس')<0)throw new Error('wrong hit '+hits[0].t);
    if(hits[0].id!==l0)throw new Error('wrong lesson id '+hits[0].id);
    var w0=allVocab()[1].de;
    wnSet(w0,'عبارة_فريدة في ملاحظة الكلمة');
    var h2=contentHits('عبارة_فريدة',norm('عبارة_فريدة'),8);
    if(!h2.length)throw new Error('word note not found');
    if(h2[0].t.indexOf('ملاحظة على')<0)throw new Error('wrong word hit '+h2[0].t);
    LOG.push('  note hits '+hits.length+' / '+h2.length);
    S.notes={};S.wn={};save();
  });
  T('tomorrow due',function(){
    var tm=dayAdd(1);
    S.saved={'Haus':{ar:'البيت',box:2,seen:2,ok:1,lapses:0,due:tm,m:false},
             'Tisch':{ar:'ترابيزة',box:2,seen:2,ok:2,lapses:0,due:tm,m:false}};save();
    if(dueTomorrowList().length!==2)throw new Error('due tomorrow '+dueTomorrowList().length);
    location.hash='#/review';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('بكرة')<0)throw new Error('tomorrow card missing');
    startReviewList(dueTomorrowList(),'early');
    if(RV.mode!=='early')throw new Error('mode '+RV.mode);
    if(RV.queue.length!==2)throw new Error('queue '+RV.queue.length);
    if(document.getElementById('main').innerHTML.indexOf('مراجعة بدري')<0)throw new Error('early label missing');
    endReview();
    LOG.push('  early queue '+RV.queue.length);
  });
  T('words per level',function(){
    location.hash='#/levels';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    var wc=byLevel('A1').reduce(function(a,x){return a+x.vocab.length},0);
    if(h.indexOf(wc+' كلمة')<0)throw new Error('A1 word count missing');
    if(h.indexOf('محفوظة')<0)throw new Error('saved count missing');
    LOG.push('  A1 words '+wc);
  });
  T('home tomorrow shortcut',function(){
    var tm=dayAdd(1);
    S.saved={'Haus':{ar:'البيت',box:2,seen:2,ok:1,lapses:0,due:tm,m:false,lesson:'a1-1'}};save();
    location.hash='#/home';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('بكرة عندك 1 كلمة')<0)throw new Error('home shortcut missing');
    S.saved={};save();
    location.hash='#/home';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('بكرة عندك')>-1)throw new Error('shortcut shown with empty list');
  });
  T('review card context',function(){
    var v=allVocab()[0];
    S.saved={};S.saved[v.de]={ar:v.ar,box:2,seen:2,ok:1,lapses:0,due:'2026-12-09',m:false,lesson:v.lesson};save();
    RV={mode:'due',queue:[v.de],i:0,ok:0,no:0,flip:false,end:false};
    location.hash='#/review';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    var l1=lesson(v.lesson);
    if(h.indexOf(l1.de)<0)throw new Error('lesson name missing in card');
    if(h.indexOf(l1.level)<0)throw new Error('level missing in card');
    LOG.push('  card ctx '+v.de+' / '+l1.level);
    endReview();
  });
  T('hardest per level',function(){
    S.saved={'Haus':{ar:'البيت',box:1,seen:3,ok:1,lapses:4,due:'2026-12-09',m:false,lesson:'a1-1'},
             'Tisch':{ar:'ترابيزة',box:2,seen:2,ok:1,lapses:2,due:'2026-12-09',m:false,lesson:'a1-2'},
             'Buch':{ar:'كتاب',box:5,seen:4,ok:4,lapses:0,due:'2026-12-20',m:false,lesson:'a1-3'}};save();
    var hw=hardInLevel('A1',3);
    if(hw.length!==2)throw new Error('hard list '+hw.length);
    if(hw[0].de!=='Haus')throw new Error('order '+hw[0].de);
    location.hash='#/progress';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('أصعب كلماتك هنا')<0)throw new Error('progress line missing');
    LOG.push('  hard in A1 '+hw.map(function(x){return x.de}).join(','));
  });
  T('listen mode',function(){
    S.saved={'Haus':{ar:'البيت',box:2,seen:2,ok:1,lapses:0,due:'2026-12-09',m:false,lesson:'a1-1'},
             'Tisch':{ar:'ترابيزة',box:1,seen:1,ok:0,lapses:1,due:'2026-12-09',m:false,lesson:'a1-2'}};save();
    location.hash='#/listen';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('وضع الاستماع')<0)throw new Error('listen screen missing');
    LN.list=[];LN.i=0;LN.on=true;LN.list=lnQueue();
    if(LN.list.length!==2)throw new Error('queue '+LN.list.length);
    lnStep(1);
    if(LN.i!==1)throw new Error('step '+LN.i);
    lnStep(-1);
    if(LN.i!==0)throw new Error('back '+LN.i);
    LN.on=false;
    LOG.push('  listen queue '+LN.list.join(','));
  });
  T('review log',function(){
    S.saved={'Haus':{ar:'البيت',box:2,seen:2,ok:1,lapses:0,due:'2026-12-09',m:false,lesson:'a1-1'}};
    S.rvLog=[];save();
    startReviewList(['Haus'],'all');
    rvGrade(true);
    if(!RV.end)throw new Error('session not ended');
    if(!S.rvLog||S.rvLog.length!==1)throw new Error('log '+(S.rvLog||[]).length);
    if(S.rvLog[0].n!==1||S.rvLog[0].ok!==1)throw new Error('log row bad');
    location.hash='#/rvlog';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('سجل جلسات المراجعة')<0)throw new Error('rvlog screen missing');
    if(h.indexOf('100%')<0)throw new Error('accuracy missing');
    LOG.push('  rvlog rows '+S.rvLog.length);
  });
  T('lesson review',function(){
    var v0=allVocab()[0];
    S.saved={};S.saved[v0.de]={ar:v0.ar,box:2,seen:2,ok:1,lapses:0,due:'2026-12-09',m:false,lesson:v0.lesson};save();
    var ks=lessonSavedKeys(v0.lesson);
    if(ks.length!==1||ks[0]!==v0.de)throw new Error('lesson keys '+ks.length);
    rvLesson(v0.lesson);
    if(!RV.mode||RV.mode!=='lesson')throw new Error('mode '+RV.mode);
    if(RV.queue.length!==1)throw new Error('queue '+RV.queue.length);
    location.hash='#/review';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('كلمات الدرس')<0)throw new Error('title missing');
    LOG.push('  lesson review '+v0.lesson+' / '+RV.queue.length);
    endReview();
  });
  T('dictation',function(){
    S.saved={'Haus':{ar:'البيت',box:2,seen:2,ok:1,lapses:0,due:'2026-12-09',m:false,lesson:'a1-1'},
             'Tisch':{ar:'ترابيزة',box:1,seen:1,ok:0,lapses:1,due:'2026-12-09',m:false,lesson:'a1-2'},
             'Buch':{ar:'كتاب',box:3,seen:3,ok:3,lapses:0,due:'2026-12-09',m:false,lesson:'a1-3'},
             'Stuhl':{ar:'كرسي',box:2,seen:2,ok:2,lapses:0,due:'2026-12-09',m:false,lesson:'a1-1'}};save();
    location.hash='#/dictation';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('إملاء بالسماع')<0)throw new Error('intro missing');
    dctStart();
    if(!DCT.on||DCT.list.length!==4)throw new Error('start '+(DCT.list||[]).length);
    var k=DCT.list[0];
    dctSet('غلط خالص');dctCheck();
    if(DCT.no!==1)throw new Error('wrong not counted');
    for(var q=0;q<8&&!DCT.done;q++){dctSet(DCT.list[DCT.i]);dctCheck();}
    if(DCT.ok!==3)throw new Error('right not counted '+DCT.ok);
    if(!DCT.done)throw new Error('not done');
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('نتيجة الإملاء')<0)throw new Error('result missing');
    if(dctBare('der Tisch')!==norm('Tisch'))throw new Error('bare strip');
    LOG.push('  dictation ok='+DCT.ok+' no='+DCT.no);
    dctStop();
  });
  T('level accuracy',function(){
    var idx=vocabIndex(),ks=Object.keys(idx);
    var a=null,b=null;
    for(var i=0;i<ks.length;i++){
      if(!a&&idx[ks[i]].level==='A1')a=idx[ks[i]];
      if(!b&&idx[ks[i]].level==='A2')b=idx[ks[i]];
      if(a&&b)break;
    }
    S.saved={};
    S.saved[a.de]={ar:a.ar,box:3,seen:4,ok:3,lapses:1,due:'2026-12-09',m:false,lesson:a.lesson};
    S.saved[b.de]={ar:b.ar,box:3,seen:2,ok:0,lapses:2,due:'2026-12-09',m:false,lesson:b.lesson};
    save();
    if(levelAcc('A1')!==75)throw new Error('A1 '+levelAcc('A1'));
    if(levelAcc('A2')!==0)throw new Error('A2 '+levelAcc('A2'));
    location.hash='#/progress';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('دقة: 75%')<0)throw new Error('progress acc missing');
    LOG.push('  level acc A1='+levelAcc('A1')+' A2='+levelAcc('A2'));
  });
  T('words csv',function(){
    var v0=allVocab()[0];
    S.saved={};S.saved[v0.de]={ar:v0.ar,box:3,seen:4,ok:3,lapses:1,due:'2026-12-12',m:false,lesson:v0.lesson};
    S.wn={};S.wn[v0.de]='بيت العيلة';save();
    var t=wordsCsvTxt();
    if(t.indexOf('"'+v0.de+'"')<0)throw new Error('word row missing');
    if(t.indexOf(v0.ar)<0)throw new Error('meaning missing');
    if(t.indexOf('بيت العيلة')<0)throw new Error('note missing');
    if(t.indexOf('"'+v0.level+'"')<0)throw new Error('level missing');
    var lines=t.split('\r\n');
    if(lines.length!==2)throw new Error('rows '+lines.length);
    LOG.push('  csv '+lines.length+' rows, '+t.length+' chars');
  });
  T('clock trainer',function(){
    if(TCLK.length<24)throw new Error('pool '+TCLK.length);
    var qs=clkBuild();
    if(qs.length!==8)throw new Error('qs '+qs.length);
    qs.forEach(function(q){
      if(q.o.length!==4)throw new Error('opts '+q.o.length);
      if(q.o[q.a]!==q.de)throw new Error('answer index');
      if(q.o.filter(function(x){return x===q.de}).length!==1)throw new Error('dup answer');
    });
    location.hash='#/clock';parseHash();render();
    var h0=document.getElementById('main').innerHTML;
    if(h0.indexOf('\u0627\u0644\u0633\u0627\u0639\u0629 \u0628\u0627\u0644\u0623\u0644\u0645\u0627\u0646\u064a')<0)throw new Error('clock home missing');
    clkStart();
    if(CLK.mode!=='quiz')throw new Error('mode '+CLK.mode);
    clkPick(CLK.qs[0].a);
    if(CLK.score!==1)throw new Error('score '+CLK.score);
    for(var i=0;i<8;i++){if(CLK.pick===null){clkPick(CLK.qs[CLK.i].a)}clkNext()}
    if(CLK.mode!=='res')throw new Error('res mode '+CLK.mode);
    if((S.clkBest||0)<8)throw new Error('best '+S.clkBest);
    LOG.push('  clock 8/8 best='+S.clkBest);
  });
  T('notes search',function(){
    var v0=allVocab()[0], v1=allVocab()[1];
    S.wn={};S.wn[v0.de]='\u0645\u0644\u0627\u062d\u0637\u0629 \u0639\u0646 \u0627\u0644\u0628\u064a\u062a';S.wn[v1.de]='\u062d\u0627\u062c\u0629 \u062a\u0627\u0646\u064a\u0629';save();
    NTS={q:''};
    if(notesWordFiltered().length!==2)throw new Error('all '+notesWordFiltered().length);
    NTS={q:'\u0627\u0644\u0628\u064a\u062a'};
    if(notesWordFiltered().length!==1)throw new Error('filter '+notesWordFiltered().length);
    if(notesWordFiltered()[0].de!==v0.de)throw new Error('wrong hit');
    location.hash='#/notes';parseHash();render();
    var html=document.getElementById('main').innerHTML;
    if(html.indexOf('ntq')<0)throw new Error('search input missing');
    ntSetQ('');
    if(document.getElementById('ntlist').innerHTML.indexOf('\u062d\u0627\u062c\u0629 \u062a\u0627\u0646\u064a\u0629')<0)throw new Error('reset rows');
    NTS={q:''};
    LOG.push('  notes filter ok');
  });
  T('dictation review wrong',function(){
    var a=allVocab()[0],b=allVocab()[1];
    S.saved={};
    S.saved[a.de]={ar:a.ar,box:2,seen:2,ok:1,lapses:1,due:'2026-12-10',m:false,lesson:a.lesson};
    S.saved[b.de]={ar:b.ar,box:2,seen:2,ok:1,lapses:1,due:'2026-12-10',m:false,lesson:b.lesson};
    save();
    DCT={on:true,list:[a.de,b.de],i:2,val:'',ok:0,no:2,done:true,res:[{de:a.de,got:'x',good:false},{de:b.de,got:'y',good:false}]};
    location.hash='#/dictation';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('\u0631\u0627\u062c\u0639 \u063a\u0644\u0637\u0627\u062a \u0627\u0644\u0625\u0645\u0644\u0627\u0621')<0)throw new Error('review btn missing');
    dctReviewWrong();
    if(RV.mode!=='dict')throw new Error('mode '+RV.mode);
    if(RV.queue.length!==2)throw new Error('queue '+RV.queue.length);
    location.hash='#/review';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('\u063a\u0644\u0637\u0627\u062a \u0627\u0644\u0625\u0645\u0644\u0627\u0621')<0)throw new Error('label missing');
    endReview();
    LOG.push('  dict review queue=2');
  });
  T('sentence dictation',function(){
    var pool=sdPool();
    if(pool.length<20)throw new Error('pool '+pool.length);
    pool.slice(0,200).forEach(function(x){
      var w=x.de.split(/\s+/).filter(Boolean);
      if(w.length<4||w.length>12)throw new Error('bad length '+x.de);
    });
    if(sdNorm('Hallo, ich heiße Omar!')!==sdNorm('hallo ich heisse omar'))throw new Error('norm: '+sdNorm('Hallo, ich heiße Omar!'));
    location.hash='#/sdict';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('\u0625\u0645\u0644\u0627\u0621 \u0627\u0644\u062c\u0645\u0644')<0)throw new Error('home missing');
    sdStart();
    if(!SD.on||SD.list.length!==6)throw new Error('start '+SD.list.length);
    SD.val=SD.list[0].de;
    sdCheck();
    if(SD.ok!==1)throw new Error('ok '+SD.ok);
    SD.val='xx yy zz';
    sdCheck();
    if(SD.no!==1)throw new Error('no '+SD.no);
    for(var i=0;i<6&&!SD.done;i++){SD.val=SD.list[SD.i].de;sdCheck()}
    if(!SD.done)throw new Error('not done');
    if(document.getElementById('main').innerHTML.indexOf('\u0646\u062a\u064a\u062c\u0629 \u0625\u0645\u0644\u0627\u0621 \u0627\u0644\u062c\u0645\u0644')<0)throw new Error('result missing');
    sdStop();
    LOG.push('  sdict pool='+pool.length+' ok='+SD.ok);
  });
  T('mastered review',function(){
    var a=allVocab()[0],b2=allVocab()[1];
    S.saved={};
    S.saved[a.de]={ar:a.ar,box:6,seen:9,ok:9,lapses:0,due:'2027-01-01',m:true,lesson:a.lesson};
    S.saved[b2.de]={ar:b2.ar,box:3,seen:4,ok:3,lapses:1,due:'2026-12-12',m:false,lesson:b2.lesson};
    save();
    if(masteredCount()!==1)throw new Error('count '+masteredCount());
    if(masteredList().length!==1||masteredList()[0]!==a.de)throw new Error('list');
    location.hash='#/review';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('\u0631\u0627\u062c\u0639 \u0627\u0644\u0645\u062a\u0642\u0646\u0629')<0)throw new Error('button missing');
    rvMastered();
    if(RV.mode!=='mastered')throw new Error('mode '+RV.mode);
    if(RV.queue.length!==1||RV.queue[0]!==a.de)throw new Error('queue '+RV.queue.length);
    if(document.getElementById('main').innerHTML.indexOf('\u0643\u0644\u0645\u0627\u062a \u0645\u062a\u0642\u0646ة')<0)throw new Error('label missing');
    endReview();
    LOG.push('  mastered review ok');
  });
  T('context sentence',function(){
    var idx=ctxIndex();
    var keys=Object.keys(idx);
    if(keys.length<200)throw new Error('ctx index '+keys.length);
    var v=allVocab().filter(function(x){return ctxFor(x.de)});
    if(v.length<20)throw new Error('ctx hits '+v.length);
    var sample=v[0];
    var c=ctxFor(sample.de);
    if(!c||!c.de||!c.ar)throw new Error('ctx shape');
    if(ctxFor('zzz')!==null)throw new Error('ctx miss should be null');
    LOG.push('  ctx index '+keys.length+' words, hits '+v.length);
  });
  T('saved sentences',function(){
    S.ssent={};save();
    var l=LESSONS[0];
    var line=l.dialog.lines[0][1];
    location.hash='#/lesson/'+l.id+'/2';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('ssToggleAt')<0)throw new Error('star missing on dialogue');
    ssToggleAt(l.id,0);
    if(!ssHas(line))throw new Error('not saved');
    if(ssCount()!==1)throw new Error('count '+ssCount());
    if(ssList()[0].de!==line)throw new Error('list mismatch');
    location.hash='#/sents';parseHash();render();
    var h2=document.getElementById('main').innerHTML;
    if(h2.indexOf('\u062c\u0645\u0644 \u0645\u062d\u0641\u0648\u0638\u0629')<0)throw new Error('screen missing');
    if(h2.indexOf('ssPlayAll')<0)throw new Error('play all missing');
    ssToggleAt(l.id,0);
    if(ssCount()!==0)throw new Error('toggle off failed');
    LOG.push('  saved sentences ok');
  });
  T('saved sentence cards',function(){
    S.ssent={};save();
    var l=LESSONS[0];
    ssToggleAt(l.id,0);ssToggleAt(l.id,1);
    if(ssCount()!==2)throw new Error('count '+ssCount());
    location.hash='#/sents';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('ssCardsStart')<0)throw new Error('cards button missing');
    ssCardsStart();
    if(route.v!=='sscards')throw new Error('route '+route.v);
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('ssCardsFlip')<0)throw new Error('flip missing');
    if(h.indexOf('\u0627\u0644\u062a\u0631\u062c\u0645\u0629 \u0645\u062e\u0628\u064aة')<0)throw new Error('hidden hint missing');
    ssCardsFlip();
    var h2=document.getElementById('main').innerHTML;
    if(h2.indexOf('ssCardsFlip')>=0)throw new Error('flip still shown after flip');
    ssCardsNext();
    if(SSC.i!==1)throw new Error('next i '+SSC.i);
    ssCardsNext();
    if(route.v!=='sents')throw new Error('should return to sents, got '+route.v);
    S.ssent={};save();
    LOG.push('  ss cards ok');
  });
  T('level eta',function(){
    if(etaTxt(45)!=='45\u062f')throw new Error('eta mins '+etaTxt(45));
    if(etaTxt(120)!=='2\u0633')throw new Error('eta hours '+etaTxt(120));
    location.hash='#/progress';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('\u0641\u0627\u0636\u0644 ~')<0)throw new Error('eta line missing');
    LOG.push('  eta ok');
  });
  T('sentence of day',function(){
    S.ssent={};save();
    var x=sentOfDay();
    if(!x||!x.de)throw new Error('no sentence');
    if(sentOfDay().de!==x.de)throw new Error('not stable in same day');
    location.hash='#/home';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('\u062c\u0645\u0644\u0629 \u0627\u0644\u064a\u0648\u0645')<0)throw new Error('sotd card missing on home');
    if(h.indexOf('ssAdd')<0)throw new Error('save button missing');
    ssAdd(x.de,x.ar,x.lid,x.who);
    if(!ssHas(x.de))throw new Error('ssAdd failed');
    ssAdd(x.de,x.ar,x.lid,x.who);
    if(ssHas(x.de))throw new Error('ssAdd toggle off failed');
    LOG.push('  sentence of day ok');
  });
  T('sentences filter and export',function(){
    S.ssent={};save();
    var l=LESSONS[0];
    ssToggleAt(l.id,0);ssToggleAt(l.id,1);
    var l2=LESSONS.filter(function(x){return x.level!==l.level})[0];
    if(!l2)throw new Error('no other level lesson');
    ssToggleAt(l2.id,0);
    location.hash='#/sents';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('exportSentsCsv')<0)throw new Error('export button missing');
    if(h.indexOf('ssq')<0)throw new Error('search box missing');
    var csv=sentsCsvTxt();
    if(csv.indexOf(l.dialog.lines[0][1])<0)throw new Error('csv missing sentence');
    if(csv.split('\r\n').length!==4)throw new Error('csv rows '+csv.split('\r\n').length);
    SSF={q:'',lv:l2.level};
    var f=ssFiltered();
    if(!f.length)throw new Error('level filter empty');
    if(f.some(function(x){return ssLevelOf(x)!==l2.level}))throw new Error('filter leaked other level');
    SSF={q:l.dialog.lines[0][1].split(' ')[0],lv:'all'};
    if(!ssFiltered().length)throw new Error('text search empty');
    SSF={q:'zzzzz',lv:'all'};
    if(ssFiltered().length)throw new Error('search should be empty');
    SSF={q:'',lv:'all'};
    ssSetLv('all');
    if(document.getElementById('main').innerHTML.indexOf('sscnt')<0)throw new Error('count line missing');
    S.ssent={};save();
    LOG.push('  sentences filter ok');
  });
  T('listening quiz',function(){
    LQ={on:false,list:[],i:0,pick:-1,ok:0,no:0,done:false};
    lqStart();
    if(route.v!=='lquiz')throw new Error('route '+route.v);
    if(LQ.list.length!==8)throw new Error('items '+LQ.list.length);
    var it=LQ.list[0];
    if(it.opts.length!==4)throw new Error('opts '+it.opts.length);
    if(it.opts[it.ans]!==it.ar)throw new Error('answer mismatch');
    lqPick(it.ans);
    if(LQ.ok!==1)throw new Error('ok '+LQ.ok);
    if(document.getElementById('main').innerHTML.indexOf('lqNext')<0)throw new Error('next missing');
    lqNext();
    if(LQ.i!==1)throw new Error('i '+LQ.i);
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('lqPick')<0)throw new Error('options missing');
    LOG.push('  listening quiz ok');
  });
  T('verb prepositions',function(){
    if(VPREP.length<20)throw new Error('pool '+VPREP.length);
    location.hash='#/vprep';parseHash();render();
    var h0=document.getElementById('main').innerHTML;
    if(h0.indexOf('vpStart')<0)throw new Error('start button missing');
    vpStart();
    if(!VP.on||VP.list.length!==10)throw new Error('quiz list '+VP.list.length);
    var it=VP.list[0];
    if(it.opts.length!==4)throw new Error('opts '+it.opts.length);
    if(it.opts[it.ans]!==it.x.p)throw new Error('answer mismatch');
    vpPick(it.ans);
    if(VP.ok!==1)throw new Error('ok '+VP.ok);
    VP.on=false;render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('warten')<0)throw new Error('list missing');
    LOG.push('  verb prepositions ok');
  });
  T('words in sentences',function(){
    S.saved={};save();
    var idx=ctxIndex();
    var w=Object.keys(idx)[0];
    if(!w)throw new Error('no ctx words');
    S.saved[w]={ar:'x',note:'',lesson:idx[w].lid,box:1,due:today(),seen:0,ok:0,lapses:0,m:0};
    save();
    if(wctxRows().length!==1)throw new Error('rows '+wctxRows().length);
    location.hash='#/wctx';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf(w)<0)throw new Error('word missing');
    if(h.indexOf('\u0627\u0633\u0645\u0639')<0&&h.indexOf('speak')<0)throw new Error('hear missing');
    S.saved={};save();
    LOG.push('  words in sentences ok');
  });
  T('sentence note',function(){
    S.ssent={};save();
    var l=LESSONS[0];
    ssToggleAt(l.id,0);
    var de=String(l.dialog.lines[0][1]).trim();
    ssNote(de,'\u0645\u0644\u0627\u062d\u0638\u0629 \u062a\u062c\u0631\u0628\u0629');
    if(ssMap()[de].note!=='\u0645\u0644\u0627\u062d\u0638\u0629 \u062a\u062c\u0631\u0628\u0629')throw new Error('note not saved');
    if(ssList()[0].note!=='\u0645\u0644\u0627\u062d\u0638\u0629 \u062a\u062c\u0631\u0628\u0629')throw new Error('list note missing');
    if(sentsCsvTxt().indexOf('\u0645\u0644\u0627\u062d\u0638\u0629 \u062a\u062c\u0631\u0628\u0629')<0)throw new Error('note not in csv');
    location.hash='#/sscards';parseHash();ssCardsStart();
    if(document.getElementById('main').innerHTML.indexOf('ssnote')<0)throw new Error('note input missing');
    S.ssent={};save();
    LOG.push('  sentence note ok');
  });
  T('listening session log',function(){
    S.lqlog=[];save();
    LQ={on:true,list:[{de:'a b c',ar:'x',opts:['x','y','z','w'],ans:0,lid:LESSONS[0].id}],i:0,pick:-1,ok:0,no:0,done:false,wrong:[]};
    lqPick(2);
    if(LQ.wrong.length!==1)throw new Error('wrong not tracked');
    lqNext();
    if(!LQ.done)throw new Error('not done');
    if((S.lqlog||[]).length!==1)throw new Error('log not pushed');
    if(S.lqlog[0].n!==1||S.lqlog[0].ok!==0)throw new Error('log values '+JSON.stringify(S.lqlog[0]));
    location.hash='#/lqlog';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('\u0633\u062c\u0644 \u062c\u0644\u0633\u0627\u062a \u0627\u0644\u0627\u0633\u062a\u0645\u0627\u0639')<0)throw new Error('log screen missing');
    if(h.indexOf('0%')<0)throw new Error('percent missing');
    S.lqlog=[];save();
    LOG.push('  listening session log ok');
  });
  T('save wrong sentences',function(){
    S.ssent={};S.lqlog=[];save();
    var it={de:'Ich warte auf den Bus.',ar:'\u0628\u0633\u062a\u0646\u0649 \u0627\u0644\u0623\u062a\u0648\u0628\u064a\u0633',lid:LESSONS[0].id};
    LQ={on:true,list:[it],i:0,pick:-1,ok:0,no:0,done:true,wrong:[it]};
    lqSaveWrong();
    if(!ssHas(it.de))throw new Error('not saved');
    if(ssList()[0].note!=='\u0645\u0646 \u0627\u062e\u062a\u0628\u0627\u0631 \u0627\u0644\u0627\u0633\u062a\u0645\u0627\u0639')throw new Error('note '+ssList()[0].note);
    lqSaveWrong();
    if(ssCount()!==1)throw new Error('duplicate save '+ssCount());
    S.ssent={};save();
    LOG.push('  save wrong sentences ok');
  });
  T('60 second challenge',function(){
    S.lq60={best:0,plays:0};save();
    lq60Start();
    if(LQ.t60!==60)throw new Error('timer '+LQ.t60);
    if(LQ.list.length<8||LQ.list.length>20)throw new Error('items '+LQ.list.length);
    if(!LQT)throw new Error('no interval');
    LQ.ok=7;LQ.no=2;
    lq60Stop();
    LQ.done=true;lq60Finish();
    if(S.lq60.best!==7)throw new Error('best '+S.lq60.best);
    if(S.lq60.plays!==1)throw new Error('plays '+S.lq60.plays);
    location.hash='#/lqlog';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('\u062a\u062d\u062f\u064a \u0666\u0660')<0)throw new Error('best line missing');
    S.lq60={best:0,plays:0};save();
    LOG.push('  60 second challenge ok');
  });
  T('listening log csv',function(){
    S.lqlog=[{d:'2026-12-11',ok:8,n:8},{d:'2026-12-10',ok:4,n:8}];save();
    var csv=lqLogCsvTxt();
    var rows=csv.split('\r\n');
    if(rows.length!==3)throw new Error('rows '+rows.length);
    if(csv.indexOf('100%')<0)throw new Error('percent missing');
    if(csv.indexOf('50%')<0)throw new Error('second percent missing');
    location.hash='#/lqlog';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('exportLqLog')<0)throw new Error('export button missing');
    S.lqlog=[];save();
    LOG.push('  listening log csv ok');
  });
  T('new lessons a2-16 b1-16',function(){
    var a=LESSONS.filter(function(l){return l.id==='a2-16'})[0];
    var b=LESSONS.filter(function(l){return l.id==='b1-16'})[0];
    if(!a||!b)throw new Error('lesson missing');
    if(a.level!=='A2'||b.level!=='B1')throw new Error('level wrong');
    if(a.vocab.length!==10||b.vocab.length!==10)throw new Error('vocab count');
    if(a.dialog.lines.length!==6||b.dialog.lines.length!==6)throw new Error('dialog count');
    if(a.ex.length!==5||b.ex.length!==5)throw new Error('ex count');
    location.hash='#/lesson/a2-16/0';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('\u0627\u0644\u0645\u0646\u0627\u0633\u0628\u0627\u062a')<0)throw new Error('a2 title missing');
    if(h.indexOf('die Einladung')<0)throw new Error('a2 vocab missing');
    LOG.push('  new lessons a2-16 b1-16 ok');
  });
  T('bigger verb tables',function(){
    if(DATA.verbs.length<40)throw new Error('verbs '+DATA.verbs.length);
    var v=DATA.verbs.filter(function(x){return x.inf==='verstehen'})[0];
    if(!v)throw new Error('verstehen missing');
    if(v.praes[0]!=='verstehe'||v.perf!=='hat verstanden')throw new Error('verstehen forms');
    var sep=DATA.verbs.filter(function(x){return x.inf==='einladen'})[0];
    if(!sep||sep.praes[0]!=='lade ein')throw new Error('einladen forms');
    if(VPREP.length<40)throw new Error('vprep '+VPREP.length);
    var g=VPREP.filter(function(x){return x.v==='gratulieren'})[0];
    if(!g||g.p!=='zu'||g.c!=='Dat')throw new Error('gratulieren entry');
    location.hash='#/vprep';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf(String(VPREP.length))<0)throw new Error('count not shown');
    LOG.push('  bigger verb tables ok');
  });
  T('new lessons a2-17 b1-17',function(){
    var a=LESSONS.filter(function(l){return l.id==='a2-17'})[0];
    var b=LESSONS.filter(function(l){return l.id==='b1-17'})[0];
    if(!a||!b)throw new Error('lesson missing');
    if(a.level!=='A2'||b.level!=='B1')throw new Error('level wrong');
    if(a.vocab.length!==10||b.vocab.length!==10)throw new Error('vocab count');
    if(a.dialog.lines.length!==6||b.dialog.lines.length!==6)throw new Error('dialog count');
    if(a.ex.length!==5||b.ex.length!==5)throw new Error('ex count');
    location.hash='#/lesson/a2-17/0';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('\u0645\u0643\u062a\u0628 \u0627\u0644\u0628\u0631\u064a\u062f')<0)throw new Error('a2 title missing');
    if(h.indexOf('das Paket')<0)throw new Error('a2 vocab missing');
    location.hash='#/lesson/b1-17/1';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('Nomen-Verb')<0)throw new Error('b1 grammar missing');
    LOG.push('  new lessons a2-17 b1-17 ok');
  });
  T('a1 exam reading extra items',function(){
    var sec=DATA.goethe['A1'].sections.filter(function(x){return x.k==='les'})[0];
    if(!sec)throw new Error('lesen missing');
    var t1=sec.parts[0];
    if(t1.items.length!==7)throw new Error('items '+t1.items.length);
    if(t1.d.indexOf('7')<0)throw new Error('part label not updated');
    var ph=t1.items.filter(function(i){return i.txt.indexOf('Apotheke')>=0})[0];
    if(!ph)throw new Error('new item missing');
    if(ph.o.length!==3)throw new Error('options');
    LOG.push('  a1 exam reading extra items ok');
  });
  T('new lessons a2-18 b1-18',function(){
    var a=LESSONS.filter(function(l){return l.id==='a2-18'})[0];
    var b=LESSONS.filter(function(l){return l.id==='b1-18'})[0];
    if(!a||!b)throw new Error('lesson missing');
    if(a.level!=='A2'||b.level!=='B1')throw new Error('level wrong');
    if(a.vocab.length!==10||b.vocab.length!==10)throw new Error('vocab count');
    if(a.dialog.lines.length!==6||b.dialog.lines.length!==6)throw new Error('dialog count');
    if(a.ex.length!==5||b.ex.length!==5)throw new Error('ex count');
    location.hash='#/lesson/a2-18/0';parseHash();render();
    var h=document.getElementById('main').innerHTML;
    if(h.indexOf('\u0627\u0644\u062c\u0648 \u0648\u0627\u0644\u0641\u0635\u0648\u0644')<0)throw new Error('a2 title missing');
    if(h.indexOf('das Wetter')<0)throw new Error('a2 vocab missing');
    location.hash='#/lesson/b1-18/1';parseHash();render();
    if(document.getElementById('main').innerHTML.indexOf('TeKaMoLo')<0)throw new Error('b1 grammar missing');
    LOG.push('  new lessons a2-18 b1-18 ok');
  });
  T('a2 exam reading extra items',function(){
    var sec=DATA.goethe['A2'].sections.filter(function(x){return x.k==='les'})[0];
    if(!sec)throw new Error('lesen missing');
    var t1=sec.parts[0];
    if(t1.items.length!==7)throw new Error('items '+t1.items.length);
    if(t1.d.indexOf('7')<0)throw new Error('part label not updated');
    var pk=t1.items.filter(function(i){return i.txt.indexOf('beschädigt')>=0})[0];
    if(!pk)throw new Error('new item missing');
    if(pk.o.length!==3)throw new Error('options');
    LOG.push('  a2 exam reading extra items ok');
  });
  T('offline state',function(){
    if(!OFFLINE_ST.checked){LOG.push('  offline check pending (file://)')}
  });
  document.getElementById('RESULT').textContent=LOG.join('\n');
  document.title='DONE';
},400);
</script>
</body>'''
h = html.replace(anchor, inj + anchor, 1).replace('</body>', harness, 1)
p = '/tmp/test.html'
io.open(p, 'w', encoding='utf-8').write(h)
r = subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox', '--virtual-time-budget=9000',
                    '--window-size=540,1250', '--dump-dom', 'file://' + p], capture_output=True, text=True, timeout=120)
dom = r.stdout
i = dom.find('id="RESULT"')
block = dom[i:i + 4000]
print(block[:9000])
