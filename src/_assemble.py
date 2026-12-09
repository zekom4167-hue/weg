# -*- coding: utf-8 -*-
import io, sys, os
os.chdir('/downloads/weg/src')
p='app.js'
t=io.open(p,encoding='utf-8').read()

def rep(old,new,cnt=1):
    global t
    n=t.count(old)
    if n!=cnt:
        print('FAIL count',n,'for:',old[:90]);sys.exit(1)
    t=t.replace(old,new)

# 1) state defaults
rep("const DEF={done:{},saved:{},xp:0,streak:0,lastDay:null,theme:'dark',tmode:'dark',ex:{},rate:0.92,qz:{}};",
    "const DEF={done:{},saved:{},xp:0,streak:0,lastDay:null,theme:'dark',tmode:'dark',ex:{},rate:0.92,qz:{},qzTry:{},doneAt:{},gex:{},name:''};")

# 2) header MM chip
rep('<div class="stat">${ic(\'flame\',15)} ${S.streak}</div>',
    '<span class="hdmm" title="محمد ماجد، مالك ومطوّر">${mmMark(26)}</span>\n    <div class="stat">${ic(\'flame\',15)} ${S.streak}</div>')

# 3) home: progress card + identity strip
rep('  <div class="sectitle"><h2>كلمة اليوم</h2>',
    '''  <div class="card tight" onclick="go('progress')" style="display:flex;align-items:center;gap:12px">
    <div style="color:var(--gold)">${ic('chart',22)}</div>
    <div style="flex:1">
      <b style="font-size:14px">تقدّمي لكل مستوى</b>
      <p>شريط لكل مستوى + شهادات الإتمام</p>
    </div>
    <div style="color:var(--muted)">›</div>
  </div>

  <div class="sectitle"><h2>كلمة اليوم</h2>''')
rep('<p class="small center" style="margin:18px 0 8px">نسخة ${DATA.version}',
    '${idStrip()}\n  <p class="small center" style="margin:18px 0 8px">نسخة ${DATA.version}')

# 4) level page progress bar
rep('''  <div class="card tight"><p>${esc(l.d)}</p></div>
  ${ls.map((x,i)=>{const ok=S.done[x.id];return `<button class="lesson ${ok?'ok':''}" onclick="go('lesson','${x.id}')">''',
    '''  <div class="card tight"><p>${esc(l.d)}</p></div>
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
  ${ls.map((x,i)=>{const ok=S.done[x.id];return `<button class="lesson ${ok?'ok':''}" onclick="go('lesson','${x.id}')">''')

# 5) lesson: six steps
rep("  const steps=['مفردات','قواعد','حوار','استماع','تمارين'];",
    "  const steps=['مفردات','قواعد','حوار','استماع','تمارين','اختبار'];")
rep("if(route.step!==null&&route.step!==undefined&&!isNaN(route.step))L.step=Math.max(0,Math.min(4,route.step));",
    "if(route.step!==null&&route.step!==undefined&&!isNaN(route.step))L.step=Math.max(0,Math.min(5,route.step));")
rep("""  else if(L.step===3)body=stepListen(l);
  else body=stepEx(l);""",
    """  else if(L.step===3)body=stepListen(l);
  else if(L.step===4)body=stepEx(l);
  else body=stepQuiz(l);""")
rep("function nextStep(){L.step=Math.min(4,L.step+1);window.scrollTo(0,0);render()}",
    "function nextStep(){L.step=Math.min(5,L.step+1);window.scrollTo(0,0);render()}")
rep("""    <button class="btn" onclick="finishLesson('${l.id}')">خلّص الدرس ✓</button>
  </div>`;""",
    """    <button class="btn" onclick="nextStep()">التالي: الاختبار ›</button>
  </div>`;""")

# 6) record completion date
rep("  const first=!S.done[id];\n  S.done[id]=true;",
    "  const first=!S.done[id];\n  S.done[id]=true;\n  if(!S.doneAt)S.doneAt={};\n  if(!S.doneAt[id])S.doneAt[id]=today();")

# 7) save the lesson id with each saved word
rep("function toggleSave(de,ar,note){","function toggleSave(de,ar,note,lid){")
rep("else{S.saved[de]={ar,note,box:1,due:today(),seen:0,ok:0,lapses:0,m:false};logInc('w');toast('اتحفظت في المراجعة ★')}",
    "else{S.saved[de]={ar,note,lesson:lid||'',box:1,due:today(),seen:0,ok:0,lapses:0,m:false};logInc('w');toast('اتحفظت في المراجعة ★')}")
rep("""    <button class="star ${S.saved[v[0]]?'on':''}" onclick="toggleSave('${esc(v[0])}','${esc(v[1])}','${esc(v[2]||'')}')">★</button>
  </div>`).join('')}
  <div class="actions">""",
    """    <button class="star ${S.saved[v[0]]?'on':''}" onclick="toggleSave('${esc(v[0])}','${esc(v[1])}','${esc(v[2]||'')}','${l.id}')">★</button>
  </div>`).join('')}
  <button class="btn ghost" style="margin-top:10px;width:100%" onclick="saveAllLesson('${l.id}')">${ic('star',16)} احفظ كل كلمات الدرس في المراجعة</button>
  <div class="actions">""")

# 8) review extras
rep("""      <button class="star on" onclick="rvDel(${i})">★</button></div>`}).join('')}`:''}
  </div>`;
}""",
    """      <button class="star on" onclick="rvDel(${i})">★</button></div>`}).join('')}`:''}
  ${reviewExtra()}
  </div>`;
}""")

# 9) more menu rows
rep("  const rows=[[ic('search',20),'القاموس','ابحث في كل المفردات','dict'],",
    """  const rows=[[ic('chart',20),'تقدّمي لكل مستوى','شريط تقدم كل مستوى + الشهادات','progress'],
    [ic('cap',20),'امتحانات جوته','A1 · A2 · B1 بنفس شكل الامتحان الرسمي','goethe'],
    [ic('cap',20),'شهادة الإتمام','بتتفتح لما تخلّص المستوى أو الكورس','cert'],
    [ic('download',20),'بدون نت','نزّل الكورس كله على جهازك','offline'],
    [ic('search',20),'القاموس','ابحث في كل المفردات','dict'],""")

# 10) about identity card
rep("""    <b style="display:block;font-size:13.5px;letter-spacing:1.8px;color:#e8cf9a;margin-top:10px">ENG/ MOHAMED MAGED</b>
    <p class="small" style="margin:6px 0 0">محمد ماجد · مالك ومصمم Weg</p>""",
    """    <b style="display:block;font-size:15px;color:#f4e6c8;margin-top:10px">محمد ماجد، مالك ومطوّر</b>
    <p class="small" style="margin:5px 0 0;letter-spacing:1.4px;color:#c9a86a;font-size:10.5px">ENG/ MOHAMED MAGED · OWNER &amp; DEVELOPER</p>""")

# 11) routes
rep("  else if(v==='about')html=viewAbout();",
    """  else if(v==='about')html=viewAbout();
  else if(v==='progress')html=viewProgress();
  else if(v==='cert')html=viewCert(route.id);
  else if(v==='goethe')html=viewGoethe();
  else if(v==='gexam')html=viewGExam(route.id);
  else if(v==='offline')html=viewOffline();""")

# 12) stop exam timer when leaving
rep("  if(route.v!=='game'&&GMI){clearInterval(GMI);GMI=null;if(GM.on)GM.on=false}",
    "  if(route.v!=='game'&&GMI){clearInterval(GMI);GMI=null;if(GM.on)GM.on=false}\n  if(route.v!=='gexam'&&GXT){clearInterval(GXT);GXT=null}")

# 13) insert the new modules before the render dispatcher
snippets=''
for f in ['_s1.js','_s2.js','_s3.js','_s4.js','_s5.js']:
    snippets+=io.open(f,encoding='utf-8').read()+'\n'
extra = """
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
"""
rep("/* ---------- render ---------- */", snippets+extra+"\n/* ---------- render ---------- */")
io.open(p,'w',encoding='utf-8').write(t)
print('app.js OK', len(t))
