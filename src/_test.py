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
  var routes=['home','levels','level/A1','lesson/a1-1/0','lesson/a1-1/1','lesson/a1-1/2','lesson/a1-1/3','lesson/a1-1/4','lesson/a1-1/5','review','quiz/a1-1','grammar','verbs','dict','placement','exams','tracks','more','reminder','stats','game','achv','goal','nums','backup','phrases','irregular','plan','theme','tap','daily','acadvocab','piccards','artikel','prep','exama1','sounds','tips','roadmap','about','progress','cert','cert/A1','cert/A2','goethe','gexam/A1','gexam/A2','gexam/B1','offline','jump','mis','cards','wordsquiz','final','finaltest','gexh','rt','writelist','dlg/a1-1','speak/a1-1','write/a1-1','lesson/a1-1/9'];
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
print(block[:3500])
