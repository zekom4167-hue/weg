# -*- coding: utf-8 -*-
"""Weg 7.4 patch: notes in quick jump (66), tomorrow's due words (67), words per level (68)."""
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

# ---------------------------------------------------------------- 66. notes in search
rep("""function contentHits(q,nq,limit){
  const out=[];""",
    """function contentHits(q,nq,limit){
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
  }""")
rep("""    if(out.length>=limit*3)break;
  }
  return out.slice(0,limit);
}""",
    """    if(out.length>=limit*3)break;
  }
  return pre.concat(out).slice(0,limit);
}""")

# ---------------------------------------------------------------- 67. tomorrow's due
rep("""function viewSession(){""",
    """function dueTomorrowList(){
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
function viewSession(){""")

rep("""    <b style="font-size:15px">${RV.mode==='all'?'تدريب حر':'مراجعة النهارده'}</b>""",
    """    <b style="font-size:15px">${RV.mode==='all'?'تدريب حر':RV.mode==='early'?'مراجعة بدري':'مراجعة النهارده'}</b>""")

rep("""  ${reviewExtra()}""",
    """  ${(function(){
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
  ${reviewExtra()}""")

# ---------------------------------------------------------------- 68. words per level
rep("""    const ls=byLevel(l.id),d=levelDone(l.id);
    return `<div class="lvl ${d===ls.length?'done':''}" onclick="go('level','${l.id}')">
      <div class="badge">${l.n}</div>
      <div class="info"><b>${esc(l.t)}</b><span>${esc(l.d)}</span>
      <div class="bar"><i style="width:${pct(d,ls.length)}%"></i></div></div>""",
    """    const ls=byLevel(l.id),d=levelDone(l.id);
    const wc=ls.reduce(function(a,x){return a+x.vocab.length},0);
    const sv=savedInLevel(l.id);
    return `<div class="lvl ${d===ls.length?'done':''}" onclick="go('level','${l.id}')">
      <div class="badge">${l.n}</div>
      <div class="info"><b>${esc(l.t)}</b><span>${esc(l.d)}</span>
      <span style="font-size:11px">${wc} كلمة · ${sv} محفوظة · ${ls.length} درس</span>
      <div class="bar"><i style="width:${pct(d,ls.length)}%"></i></div></div>""")

# ---------------------------------------------------------------- notes screen: delete a note
rep("""function viewNotes(){""",
    """function wnDel(de){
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
function viewNotes(){""")

rep("""          <p style="margin-top:6px;color:var(--gold);font-size:13px;unicode-bidi:plaintext;text-align:right">✎ ${esc(w.note)}</p>
        </div>
      </div></div>`}).join('')}`:''}""",
    """          <p style="margin-top:6px;color:var(--gold);font-size:13px;unicode-bidi:plaintext;text-align:right">✎ ${esc(w.note)}</p>
        </div>
        <button class="star" title="شيل الملاحظة" onclick="wnDel('${esc(w.de)}')">×</button>
      </div></div>`}).join('')}`:''}""")

rep("""      <button class="btn ghost" style="margin-top:8px" onclick="go('lesson','${l.id}')">افتح الدرس</button>
    </div>`}).join('')}`:''}""",
    """      <div class="actions" style="margin-top:8px">
        <button class="btn ghost" onclick="go('lesson','${l.id}')">افتح الدرس</button>
        <button class="btn ghost" onclick="noteDel('${l.id}')">شيل الملاحظة</button>
      </div>
    </div>`}).join('')}`:''}""")

write(JS, js)
print('app.js', n0, '->', len(js))

# build.py
b = read(BUILD)
i = b.index(' ["65","ملخص تقدّمي في ملف"')
j = b.index('\n', i)
add = '''
 ["66","ملاحظاتك في البحث","ابحث بكلام من ملاحظتك والدرس يطلعلك"],
 ["67","المستحق بكرة","شوف كلمات بكرة وراجعهم بدري لو حبيت"],
 ["68","كلمات كل مستوى","عدد كلمات كل مستوى والمحفوظ منهم في شاشة المستويات"]'''
b = b[:j] + add + b[j:]
b = b.replace('60,61,62,63,64,65,', '60,61,62,63,64,65,66,67,68,')
b = b.replace('"version": "7.3"', '"version": "7.4"')
assert '"version": "7.4"' in b and '66,67,68' in b
write(BUILD, b)
print('build.py ok')

s = read(SW).replace('v7.3', 'v7.4')
assert 'weg-v7.4' in s and 'v7.3' not in s
write(SW, s)
print('sw.js ok')
