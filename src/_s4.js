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
  const prev=S.gex[GEX.id];
  if(!prev||r.total>prev.total)S.gex[GEX.id]={date:today(),total:r.total,pass:r.pass};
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
      (best?'<div class="rowline" style="margin-top:8px"><b>أحسن محاولة</b><span>'+best.total+' من 100 · '+(best.pass?'ناجح':'مش ناجح')+'</span></div>':'')+
      '<button class="btn '+(best?'ghost':'gold')+'" style="margin-top:10px" onclick="GEX.phase=\'intro\';go(\'gexam\',\''+id+'\')">'+(best?'جرّبه تاني':'ابدأ الامتحان')+'</button>'+
      '</div>';
  }).join('');
  return '<div class="wrap">'+
  '<div class="lhead"><button class="back" onclick="go(\'more\')">›</button>'+
  '<div><h2 class="ltitle" style="font-size:19px">امتحانات جوته</h2><p class="lsub">بنفس أجزاء الامتحان الرسمي ووقته ودرجاته</p></div></div>'+
  '<div class="card tight"><p class="small">الامتحانات هنا نماذج تدريب من إعداد التطبيق، بنفس ترتيب أجزاء امتحان معهد جوته الرسمي: Lesen وHören وSchreiben وSprechen، وبنفس الوقت والدرجات وحد النجاح. مش امتحانات رسمية ومش معتمدة من معهد جوته.</p></div>'+
  rows+
  '<div class="card tight"><b style="font-size:13px">ليه النموذج ده مفيد؟</b><p class="small" style="margin-top:6px">لأنك بتتدرب على نفس شكل الوقت والضغط وتوزيع الدرجات، فبتعرف قبل الامتحان الحقيقي إيه الجزء اللي محتاج شغل.</p></div>'+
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
    const rows=r.secs.map(function(s){
      return '<div class="rowline"><b>'+s.t+'</b><span>'+s.pts+' من '+s.max+'</span></div>';
    }).join('');
    return '<div class="wrap">'+
    '<div class="center" style="padding:18px 0 4px">'+
      '<div style="color:'+(r.pass?'var(--ok)':'var(--gold)')+';display:flex;justify-content:center">'+ic(r.pass?'check':'target',48)+'</div>'+
      '<h2 style="margin:8px 0 2px">'+r.total+' من 100</h2>'+
      '<p class="small">'+(r.pass?'ناجح في النموذج — كمّل تدريب':'مش ناجح — شوف الأجزاء اللي محتاجة شغل')+'</p></div>'+
    '<div class="card">'+rows+
      '<div class="rowline" style="margin-top:8px"><b>تحريري</b><span>'+r.written+'</span></div>'+
      '<div class="rowline"><b>شفهي</b><span>'+r.oral+'</span></div>'+
      '<div class="rowline"><b>حد النجاح</b><span>'+(G.module_pass?'60 لكل موديول':'60 إجمالي (45 تحريري + 15 شفهي)')+'</span></div></div>'+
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
