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
      '<div class="cert-row"><span>تاريخ الإتمام</span><b>'+arDate(t.date)+'</b></div>'+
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
  x.fillStyle='#fbf7ef';x.fillRect(0,0,W,H);
  x.strokeStyle='#c9a86a';x.lineWidth=10;x.strokeRect(40,40,W-80,H-80);
  x.strokeStyle='#e0cba0';x.lineWidth=3;x.strokeRect(62,62,W-124,H-124);
  x.strokeStyle='#b8322f';x.lineWidth=8;
  x.beginPath();x.moveTo(40,240);x.lineTo(W-40,240);x.stroke();
  /* MM mark */
  const mx=W/2-70,my=120,ms=140;
  x.fillStyle='#15161b';
  x.beginPath();x.roundRect(mx,my,ms,ms,36);x.fill();
  x.strokeStyle='#c9a86a';x.lineWidth=6;
  x.beginPath();x.roundRect(mx+3,my+3,ms-6,ms-6,33);x.stroke();
  const u=ms/64;
  x.strokeStyle='#f0d9a8';x.lineWidth=8;x.lineCap='round';x.lineJoin='round';
  [[13,33],[33,53]].forEach(function(p){
    x.beginPath();
    x.moveTo(mx+p[0]*u,my+45*u);x.lineTo(mx+p[0]*u,my+21*u);
    x.lineTo(mx+(p[0]+9)*u,my+34*u);x.lineTo(mx+(p[0]+18)*u,my+21*u);
    x.lineTo(mx+(p[0]+18)*u,my+45*u);
    x.stroke();
  });
  x.textAlign='center';x.direction='rtl';
  x.fillStyle='#8a6d34';x.font='600 46px '+F;
  x.fillText('Weg · فيج',W/2,360);
  x.fillStyle='#15161b';x.font='800 104px '+F;
  x.fillText('شهادة إتمام',W/2,510);
  x.fillStyle='#b8322f';x.fillRect(W/2-90,560,180,6);
  x.fillStyle='#5c6472';x.font='500 42px '+F;
  x.fillText('تُمنح هذه الشهادة إلى',W/2,680);
  x.fillStyle='#15161b';x.font='800 92px '+F;
  x.fillText(S.name,W/2,810);
  x.fillStyle='#5c6472';x.font='500 42px '+F;
  x.fillText('لإتمام',W/2,900);
  x.fillStyle='#8a1f1d';x.font='700 60px '+F;
  x.fillText(t.name,W/2,1000);
  x.fillStyle='#15161b';x.font='600 46px '+F;
  x.fillText('نسبة الإنجاز: '+t.pct+'%',W/2,1120);
  x.fillText('تاريخ الإتمام: '+arDate(t.date),W/2,1200);
  x.strokeStyle='#e0cba0';x.lineWidth=3;
  x.beginPath();x.moveTo(200,1300);x.lineTo(W-200,1300);x.stroke();
  /* owner */
  const omx=W/2-40-190;
  x.fillStyle='#15161b';
  x.beginPath();x.roundRect(W/2-330,1360,86,86,22);x.fill();
  x.strokeStyle='#c9a86a';x.lineWidth=4;
  x.beginPath();x.roundRect(W/2-328,1362,82,82,20);x.stroke();
  const u2=86/64;
  x.strokeStyle='#f0d9a8';x.lineWidth=5;
  [[13,33],[33,53]].forEach(function(p){
    x.beginPath();
    x.moveTo(W/2-330+p[0]*u2,1360+45*u2);x.lineTo(W/2-330+p[0]*u2,1360+21*u2);
    x.lineTo(W/2-330+(p[0]+9)*u2,1360+34*u2);x.lineTo(W/2-330+(p[0]+18)*u2,1360+21*u2);
    x.lineTo(W/2-330+(p[0]+18)*u2,1360+45*u2);
    x.stroke();
  });
  x.textAlign='right';x.fillStyle='#15161b';x.font='700 44px '+F;
  x.fillText(OWNER_AR.replace('&amp;','&'),W/2-220,1400);
  x.textAlign='right';x.direction='ltr';x.fillStyle='#8a6d34';x.font='600 26px '+F;
  x.fillText('ENG/ MOHAMED MAGED · OWNER & DEVELOPER',W/2-220,1442);
  x.textAlign='center';x.direction='rtl';x.fillStyle='#7b8290';x.font='400 28px '+F;
  const note='شهادة إتمام من تطبيق Weg — منهج متوافق مع مستويات معهد جوته،';
  const note2='وليست شهادة معهد جوته ولا معتمدة منه.';
  x.fillText(note,W/2,1600);
  x.fillText(note2,W/2,1650);
  x.fillStyle='#a9b0bd';x.font='400 24px '+F;
  x.fillText('Weg · نسخة '+DATA.version,W/2,1760);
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
