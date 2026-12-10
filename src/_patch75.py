# -*- coding: utf-8 -*-
"""Weg 7.5 patch: tomorrow shortcut on home (69), word context in review card (70), hardest words per level (71)."""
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

BLOCK = r'''/* ---------- v7.5: فهرس الكلمات · أصعب كلمات كل مستوى ---------- */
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

function dictRows(){'''
rep('function dictRows(){', BLOCK)

# ---- 69: home shortcut for tomorrow's words
rep("""  ${dueCount()?`<button class="btn gold" style="margin-bottom:10px;width:100%" onclick="go('rt')">${ic('zap',16)} مراجعة ٦٠ ثانية · ${dueCount()} كلمة مستنية</button>`:''}""",
    """  ${dueCount()?`<button class="btn gold" style="margin-bottom:10px;width:100%" onclick="go('rt')">${ic('zap',16)} مراجعة ٦٠ ثانية · ${dueCount()} كلمة مستنية</button>`:''}
  ${(function(){const tm=dueTomorrowList();return tm.length?`<button class="btn ghost" style="margin-bottom:10px;width:100%" onclick="startReviewList(dueTomorrowList(),'early')">${ic('refresh',16)} بكرة عندك ${tm.length} كلمة — راجعهم بدري</button>`:''})()}""")

# ---- 70: level + lesson inside the review card
rep("""    <div class="small center">${boxDots(w)} صندوق ${w.box} · ${box.t}</div>""",
    """    <div class="small center">${boxDots(w)} صندوق ${w.box} · ${box.t}</div>
    ${(function(){
      const vw=vocabIndex()[k];
      if(!vw)return '';
      const ls=lesson(vw.lesson);
      return `<div class="small center" style="margin-top:4px">${vw.level}${ls?' · '+esc(ls.de):''}</div>`;
    })()}""")

# ---- 71: hardest words per level in the progress screen
rep("""      '<div class="pgstats">'+""",
    """      (function(){
        const hw=hardInLevel(l.id,3);
        return hw.length?'<p class="small" style="margin-top:8px">أصعب كلماتك هنا: '+
          hw.map(function(x){return esc(x.de)+(x.w.lapses?' ('+x.w.lapses+')':'')}).join(' · ')+'</p>':'';
      })()+
      '<div class="pgstats">'+""")

write(JS, js)
print('app.js', n0, '->', len(js))

# build.py
b = read(BUILD)
i = b.index(' ["68","كلمات كل مستوى"')
j = b.index('\n', i)
add = '''
 ["69","المستحق بكرة من الرئيسية","زرار في الرئيسية بيقول كام كلمة مستحقة بكرة وتراجعهم بدري"],
 ["70","سياق الكلمة في المراجعة","المستوى والدرس بيظهروا جوه كارت المراجعة"],
 ["71","أصعب كلماتك في كل مستوى","صفحة تقدّمي بتوريك أصعب ٣ كلمات في كل مستوى"]'''
b = b[:j] + add + b[j:]
b = b.replace('66,67,68,', '66,67,68,69,70,71,')
b = b.replace('"version": "7.4"', '"version": "7.5"')
assert '"version": "7.5"' in b and '69,70,71' in b
write(BUILD, b)
print('build.py ok')

s = read(SW).replace('v7.4', 'v7.5')
assert 'weg-v7.5' in s and 'v7.4' not in s
write(SW, s)
print('sw.js ok')
