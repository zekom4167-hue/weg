# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, re

W,H=1080,1920
FPS=25
OUT='vid/frames'
os.makedirs(OUT,exist_ok=True)
import sys
A=int(sys.argv[1]) if len(sys.argv)>1 else 0
B=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
if A==0 and (len(sys.argv)>3 and sys.argv[3]=='clean'):
    for f in os.listdir(OUT): os.remove(os.path.join(OUT,f))

AR='/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf'
AR_REG='/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf'
LAT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
LAT_REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

def fnt(p,s):
    try: return ImageFont.truetype(p,s)
    except Exception: return ImageFont.truetype(AR,s)

AR_RE=re.compile(r'[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]')

def runs(text):
    out=[]
    for ch in text:
        k='ar' if AR_RE.match(ch) else 'lat'
        if out and out[-1][0]==k: out[-1][1]+=ch
        else: out.append([k,ch])
    return out

def measure(d,text,size):
    fa=fnt(AR,size); fl=fnt(LAT,size)
    w=0
    for k,t in runs(text):
        w+=d.textlength(t,font=fa if k=='ar' else fl)
    return w

def text_center(img,y,text,size,fill,alpha_img=True):
    d=ImageDraw.Draw(img)
    fa=fnt(AR,size); fl=fnt(LAT,size)
    total=measure(d,text,size)
    x=(W+total)/2
    base=y+int(size*0.92)
    for k,t in runs(text):
        f=fa if k=='ar' else fl
        w=d.textlength(t,font=f)
        x-=w
        d.text((x,base),t,font=f,fill=fill,anchor='ls')
    return total

def text_block(img,y,lines):
    for text,size,fill in lines:
        text_center(img,y,text,size,fill)
        y+=int(size*1.85)

# ---------- background ----------
bg=Image.new('RGB',(W,H),(11,12,15))
d=ImageDraw.Draw(bg)
for yy in range(H):
    t=yy/H
    d.line([(0,yy),(W,yy)],fill=(int(11+8*t),int(12+9*t),int(15+11*t)))
glow=Image.new('RGB',(W,H),(0,0,0))
gd=ImageDraw.Draw(glow)
gd.ellipse([-380,1500,520,2200],fill=(90,20,20))
gd.ellipse([700,-420,1500,420],fill=(70,52,6))
glow=glow.filter(ImageFilter.GaussianBlur(160))
bg=Image.blend(bg,Image.blend(bg,glow,0.5),0.5)
gd2=ImageDraw.Draw(bg)
for x in range(0,W,60): gd2.line([(x,0),(x,H)],fill=(17,19,23))
for yy in range(0,H,60): gd2.line([(0,yy),(W,yy)],fill=(17,19,23))

def rounded(img,rad=40,border=(48,52,62)):
    mask=Image.new('L',img.size,0)
    ImageDraw.Draw(mask).rounded_rectangle([0,0,img.size[0]-1,img.size[1]-1],rad,fill=255)
    b=Image.new('RGB',img.size,border); b.paste(img.convert('RGB'),(0,0),mask)
    m2=Image.new('L',img.size,0)
    ImageDraw.Draw(m2).rounded_rectangle([0,0,img.size[0]-1,img.size[1]-1],rad,fill=255)
    b.putalpha(m2); return b

def shadow(size,rad=40):
    s=Image.new('RGBA',size,(0,0,0,0))
    ImageDraw.Draw(s).rounded_rectangle([0,0,size[0]-1,size[1]-1],rad,fill=(0,0,0,190))
    return s.filter(ImageFilter.GaussianBlur(26))

PW=800; PH=int(PW*960/540); PY=398

def phone(base,shot,scale=1.0):
    pw=int(PW*scale); ph=int(PH*scale)
    s=shot.resize((pw,ph),Image.LANCZOS)
    p=rounded(s,40)
    sh=shadow((pw,ph),40)
    x=(W-pw)//2; y=PY-(ph-PH)//2
    base.paste(sh,(x+8,y+16),sh)
    base.paste(p,(x,y),p)

def wide(base,shot,scale=1.0):
    tw=int(880*scale); th=int(tw*shot.size[1]/shot.size[0])
    s=shot.resize((tw,th),Image.LANCZOS)
    p=rounded(s,26)
    sh=shadow((tw,th),26)
    x=(W-tw)//2; y=700
    base.paste(sh,(x+10,y+18),sh)
    base.paste(p,(x,y),p)

SHOTS={k:Image.open(f'vid/{k}.png').convert('RGB') for k in ['home','install','reminder','stats','vocab','listen','dict','review','rvsession','quiz','quizans','quizres','dlg','speak','gram','ex','tracklist','medtracks','govtracks','studytracks','trvtracks','daytracks','instracks','kidtracks','jobtracks','examtracks','fittracks','restracks','cartracks','hobtracks','advtracks','lawtracks','write','game','achv','goal','nums','backup','phrases','irregular','plan','theme','tap','daily','tablet','exa_q','exb_q','exc_q','exe_q','exh_q','exr_q','acv_q','pic_q','art_q','prep_q']}
SCENES=[
 ('title',None,'',''),
 ('home','home','كورس ألماني كامل بالعربي','من الصفر للاحتراف'),
 ('tracklist','prep_q','حروف الجر','الجملة والقاعدة مع بعض'),
 ('install','install','ثبّته على شاشتك','ويفتح ويشتغل بدون نت'),
 ('reminder','reminder','تذكير يومي بميعادك','ماتكسرش السلسلة'),
 ('stats','stats','إحصائيات أسبوعك','نشاطك يوم بيوم'),
 ('vocab','vocab','مفردات بنطق ألماني','دوس على أي كلمة تسمعها'),
 ('listen','listen','استماع مطوّل بسرعات','اسمع الحوار كامل وجاوب'),
 ('dict','dict','قاموس بحث فوري','ابحث بالعربي أو الألماني'),
 ('review','review','مراجعة متباعدة ذكية','٦ صناديق ومواعيد مظبوطة'),
 ('rvsession','rvsession','عرفتها؟ تطلع صندوق','تنساها؟ ترجع تاني النهارده'),
 ('gram','gram','قواعد مشروحة بالعربي','بجداول وأمثلة لكل درس'),
 ('ex','ex','تمارين وتصحيح فوري','تشوف غلطك في نفس اللحظة'),
 ('quiz','quiz','اختبار قصير بعد كل درس','٥ أسئلة من الدرس نفسه'),
 ('quizans','quizans','تصحيح فوري لكل إجابة','تعرف غلطك في نفس اللحظة'),
 ('quizres','quizres','نتيجتك وأحسن نتيجة محفوظة','ونقاط XP على كل إجابة'),
 ('dlg','dlg','حوار تفاعلي: اختار ردك','وكمّل المحادثة لآخرها'),
 ('speak','speak','تدريب النطق: سجّل وقارن','تسمع نفسك جنب النطق الأصلي'),
 ('end',None,'',''),
]
DURS=[1.6,2.0,1.8,1.8,1.8,1.8,1.8,1.8,1.8,2.0,1.8,2.0,1.6,1.6,2.0,2.0,1.6,1.8,2.2]
XF=0.45

def render_scene(i,t):
    kind,key,cap,sub=SCENES[i]
    dur=DURS[i]
    img=bg.copy()
    d=ImageDraw.Draw(img)
    if kind=='title':
        s=210; x=(W-s)//2; y=520
        d.rounded_rectangle([x,y,x+s,y+s],46,fill=(224,62,62))
        fl=fnt(LAT,104)
        w=d.textlength('W',font=fl)
        d.text(((W-w)/2,y+40),'W',font=fl,fill=(255,255,255))
        text_block(img,780,[
            ('Weg',96,(255,255,255)),
            ('فيج',72,(242,183,5)),
            ('طريقك للألماني',44,(190,196,208)),
        ])
        text_block(img,1250,[
            ('كورس ألماني كامل بالعربي',44,(235,238,244)),
            ('٢٥٠ درس',34,(150,157,170)),
            ('من الصفر للاحتراف',34,(150,157,170)),
        ])
        text_center(img,1520,'A1  -  C2',46,(242,183,5))
    elif kind=='end':
        s=150; x=(W-s)//2; y=680
        d.rounded_rectangle([x,y,x+s,y+s],36,fill=(224,62,62))
        fl=fnt(LAT,78)
        w=d.textlength('W',font=fl)
        d.text(((W-w)/2,y+28),'W',font=fl,fill=(255,255,255))
        text_block(img,900,[
            ('Weg',64,(255,255,255)),
            ('فيج',56,(242,183,5)),
            ('٢٥٠ درس · ٢٥٠٠ كلمة',38,(205,210,220)),
            ('من الصفر للاحتراف',38,(205,210,220)),
            ('مجاني بالكامل · نسخة ٦٫٤',34,(150,157,170)),
        ])
    else:
        p=0.0 if dur<=0 else min(1.0,t/dur)
        if kind=='wide': wide(img,SHOTS[key],1.0+0.02*p)
        else: phone(img,SHOTS[key],1.0+0.04*p)
        text_center(img,120,cap,50 if len(cap)<30 else 44,(255,255,255))
        text_center(img,196,sub,32,(196,178,120))
        text_center(img,1838,'Weg',30,(120,126,138))
    return img

total=sum(DURS); n=int(total*FPS)
starts=[]; acc=0
for dd in DURS: starts.append(acc); acc+=dd
for fi in range(A,min(B,n)):
    t=fi/FPS
    idx=max(i for i,st in enumerate(starts) if t>=st)
    cur=render_scene(idx,t-starts[idx])
    if idx>0 and t-starts[idx]<XF:
        prev=render_scene(idx-1,t-starts[idx-1])
        cur=Image.blend(prev,cur,(t-starts[idx])/XF)
    cur.save(f'{OUT}/f{fi:04d}.png')
print('frames',n,'dur',total)
