# -*- coding: utf-8 -*-
import io, json, os, sys, subprocess, collections
sys.path.insert(0, '/downloads/weg/src')
import data_a1, data_a1x, data_a2, data_a2x, data_b1, data_b1x, data_b2, data_b2x, data_c1, data_c1x, data_c2, data_c2x
L = data_a1.L + data_a1x.L + data_a2.L + data_a2x.L + data_b1.L + data_b1x.L + data_b2.L + data_b2x.L + data_c1.L + data_c1x.L + data_c2.L + data_c2x.L
by = collections.defaultdict(list)
for l in L:
    by[l['level']].append(l)
print({k: len(v) for k, v in by.items()})
html = io.open('/downloads/weg/src/index.html', encoding='utf-8').read()
anchor = '<script>\nconst DATA = '
assert html.count(anchor) == 1
out = '/tmp/shots'
os.makedirs(out, exist_ok=True)


def seed(done_levels=(), extra_saved=0, name='', qz=0):
    done = {}; doneAt = {}
    for lv in done_levels:
        for l in by[lv]:
            done[l['id']] = True
            doneAt[l['id']] = '2026-12-%02d' % (3 + len(doneAt) % 5)
    saved = {}; n = 0
    for l in L:
        for v in l['vocab']:
            if n >= extra_saved:
                break
            saved[v[0]] = {'ar': v[1], 'note': v[2], 'lesson': l['id'], 'box': (n % 6) + 1,
                           'due': ('2026-12-09' if n % 3 else '2026-12-%02d' % (10 + n % 5)),
                           'seen': 3, 'ok': 2, 'lapses': (1 if n % 7 == 0 else 0), 'm': (n % 9 == 0)}
            n += 1
        if n >= extra_saved:
            break
    st = {'done': done, 'saved': saved, 'xp': 1240, 'streak': 6, 'lastDay': '2026-12-09',
          'theme': 'dark', 'tmode': 'dark', 'ex': {}, 'rate': 0.92, 'qz': {}, 'qzTry': {},
          'doneAt': doneAt, 'gex': {}, 'name': name}
    if qz:
        i = 0
        for l in L:
            if i >= qz:
                break
            st['qz'][l['id']] = [5, 4, 5, 3][i % 4]
            i += 1
    return st


shots = [
    ('01-splash', '', dict(done_levels=['A1'], extra_saved=24), '?splash=1'),
    ('02-home', '#/home', dict(done_levels=['A1'], extra_saved=24), ''),
    ('03-progress', '#/progress', dict(done_levels=['A1'], extra_saved=24, qz=30), ''),
    ('04-review', '#/review', dict(done_levels=['A1'], extra_saved=24), ''),
    ('05-lesson-quiz', '#/lesson/a1-2/5', dict(done_levels=['A1'], extra_saved=24), ''),
    ('06-cert', '#/cert/A1', dict(done_levels=['A1'], extra_saved=24, name='محمد ماجد', qz=30), ''),
    ('07-goethe', '#/goethe', dict(done_levels=['A1'], extra_saved=24), ''),
    ('08-gexam', '#/gexam/A1', dict(done_levels=['A1'], extra_saved=24), ''),
    ('09-offline', '#/offline', dict(done_levels=['A1'], extra_saved=24), ''),
    ('10-about', '#/about', dict(done_levels=['A1'], extra_saved=24), ''),
    ('11-more', '#/more', dict(done_levels=['A1'], extra_saved=24), ''),
    ('12-level', '#/level/A1', dict(done_levels=['A1'], extra_saved=24, qz=30), ''),
    ('13-gexam-run', '#/gexam/A1', dict(done_levels=['A1'], extra_saved=24), '', 'setTimeout(function(){gxStart("A1")},60)'),
    ('14-gexam-result', '#/gexam/A1', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){GEX.phase="intro";gxStart("A1");var g=0;while(GEX.phase==="run"&&g++<400){var it=GXD[GEX.sec][GEX.i];if(it.opts){gxPick(it.a)}else{for(var j=0;j<it.crit.length;j++)gxSelf(GEX.sec,GEX.i,j)}gxNextItem()}window.scrollTo(0,0);render()},60)'),
    ('30-rt', '#/rt', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){rtStart();RT.left=47},60)'),
    ('31-lesson-note', '#/lesson/a1-1/0', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){toggleNote();setNote("a1-1","راجع حروف الجر مع الأفعال قبل الاختبار")},60)'),
    ('32-light-review', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){setTmode("light")},60)'),
    ('28-gexh', '#/gexh', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){S.gexH=[{id:"A1",date:"2026-12-09",score:78,total:78,pass:true,label:"78 من 100"},{id:"A1",date:"2026-12-06",score:52,total:52,pass:false,label:"52 من 100"},{id:"A2",date:"2026-12-07",score:2,total:0,pass:false,label:"2 من 4 موديولات"}];S.gex={A1:{date:"2026-12-09",score:78,total:78,pass:true,label:"78 من 100"},A2:{date:"2026-12-07",score:2,total:0,pass:false,label:"2 من 4 موديولات"}};save();location.hash="#/gexh";parseHash();render()},60)'),
    ('29-jump-content', '#/jump', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){location.hash="#/jump";parseHash();jq="Mutter";render()},60)'),
    ('25-final', '#/final', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){addMis("a","إيه الأداة الصح: ___ Mutter?","Die","Der","اختبار درس a1-1");location.hash="#/final";parseHash();render()},60)'),
    ('26-finaltest', '#/finaltest', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){fqStart()},60)'),
    ('27-light', '#/home', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){setTmode("light")},60)'),
    ('19-mis', '#/mis', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){addMis("a","إيه الأداة الصح: ___ Mutter?","Die","Der","اختبار درس a1-1");addMis("b","إيه معنى Haus?","البيت","الشجرة","اختبار كلماتي");addMis("c","Guten ___ (في الصبح)","Morgen","Nacht","امتحان جوته A1");location.hash="#/mis";parseHash();render()},60)'),
    ('20-cards', '#/cards', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){cdStart();cdFlip();render()},60)'),
    ('21-wordsquiz', '#/wordsquiz', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){wqStart()},60)'),
    ('22-level-search', '#/level/A1', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){lvq="Haus";renderLvList("A1")},60)'),
    ('23-theme-fs', '#/theme', dict(done_levels=['A1'], extra_saved=24), ''),
    ('24-vocab-x3', '#/lesson/a1-1/0', dict(done_levels=['A1'], extra_saved=24), ''),
    ('16-jump', '#/jump', dict(done_levels=['A1'], extra_saved=24), ''),
    ('17-jump-query', '#/jump', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){location.hash="#/jump";parseHash();jq="Haus";render()},60)'),
    ('18-dict', '#/dict', dict(done_levels=['A1'], extra_saved=24), ''),
    ('15-lesson-quiz-answered', '#/lesson/a1-2/5', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){iqPick(0)},60)'),
    ('49-home-tomorrow', '#/home', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var t=dayAdd(1);var ks=Object.keys(S.saved);for(var i=0;i<ks.length;i++){S.saved[ks[i]].due=t}save();location.hash="#/home";parseHash();render()},60)'),
    ('50-review-card-ctx', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){startReview("all")},60)'),
    ('51-progress-hard', '#/progress', dict(done_levels=['A1'], extra_saved=24, qz=30), '',
     'setTimeout(function(){var ks=Object.keys(S.saved);for(var i=0;i<6;i++){S.saved[ks[i]].lapses=3+i%3;S.saved[ks[i]].box=1}save();location.hash="#/progress";parseHash();render()},60)'),
    ('46-jump-notes', '#/jump', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){setNote("a1-2","الفرق بين der و den في الجملة");location.hash="#/jump";parseHash();jq="الفرق بين";render()},60)'),
    ('47-review-tomorrow', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var t=dayAdd(1);var ks=Object.keys(S.saved);for(var i=0;i<ks.length;i++){S.saved[ks[i]].due=t}S.saved[ks[0]].due=dayAdd(9);save();location.hash="#/review";parseHash();render()},60)'),
    ('48-levels-words', '#/levels', dict(done_levels=['A1'], extra_saved=24), ''),
    ('42-calendar', '#/calendar', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){S.log={};for(var i=0;i<30;i++){var d=new Date();d.setHours(12,0,0,0);d.setDate(d.getDate()-i);var k=d.toISOString().slice(0,10);if(i%7===3||i===4)continue;S.log[k]={l:(i%3),w:(i%2),q:(i%4),r:(i%2)};}save();location.hash="#/calendar";parseHash();render()},60)'),
    ('43-calendar-empty', '#/calendar', dict(done_levels=[], extra_saved=0), '', ''),
    ('44-miscards', '#/miscards', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){addMis("c1","إيه الأداة الصح: ___ Mutter?","Die","Der","اختبار درس a1-1");addMis("c2","إيه معنى Haus?","البيت","الشجرة","اختبار كلماتي");addMis("c3","Guten ___ (في الصبح)","Morgen","Nacht","امتحان جوته A1");mcStart();mcFlip()},60)'),
    ('45-progress-export', '#/progress', dict(done_levels=['A1'], extra_saved=24, qz=30), ''),
    ('39-notes', '#/notes', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var w=allVocab();wnSet(w[0].de,"فاكرها من درس المطار");wnSet(w[1].de,"بتتقال في المقابلة كتير");setNote("a1-1","راجع حروف الجر قبل الاختبار");location.hash="#/notes";parseHash();render()},60)'),
    ('40-notes-empty', '#/notes', dict(done_levels=[], extra_saved=0), '', ''),
    ('41-review-hard', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){rvSort("hard")},60)'),
    ('33-myplan', '#/myplan', dict(done_levels=['A1'], extra_saved=24, qz=30), '',
     'setTimeout(function(){addMis("m1","إيه الأداة الصح: ___ Mutter?","Die","Der","اختبار درس a1-1");addMis("m2","Guten ___","Morgen","Nacht","امتحان جوته A1");var k=Object.keys(S.done)[0];S.doneAt[k]="2026-12-10";save();location.hash="#/myplan";parseHash();render()},60)'),
    ('34-myplan-light', '#/myplan', dict(done_levels=['A1'], extra_saved=24, qz=30), '',
     'setTimeout(function(){setTmode("light")},60)'),
    ('35-wordnote', '#/dict', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var w=allVocab()[2].de;wnSet(w,"فاكرها من درس المطار — نفس وزن Haus");wnOpen(w);dq=w;render()},60)'),
    ('38-review-note-scroll', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var k=Object.keys(S.saved)[0];wnSet(k,"كلمة مهمة — جت في امتحان A1");location.hash="#/review";parseHash();render();setTimeout(function(){var vs=document.querySelectorAll(".vocab");for(var i=0;i<vs.length;i++){if(vs[i].textContent.indexOf("كلمة مهمة")>-1){window.scrollTo(0,vs[i].getBoundingClientRect().top+window.scrollY-260);break}}},250)},120)'),
    ('37-review-note', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var k=Object.keys(S.saved)[0];wnSet(k,"كلمة مهمة — جت في امتحان A1");location.hash="#/review";parseHash();render()},60)'),
    ('57-dictation', '#/dictation', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){dctStart();dctSet("Guten");render()},80)'),
    ('58-dictation-result', '#/dictation', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){dctStart();for(var i=0;i<10&&!DCT.done;i++){if(i===2){dctSet("falsch")}else{dctSet(DCT.list[DCT.i])}dctCheck()}render()},80)'),
    ('59-progress-acc', '#/progress', dict(done_levels=['A1'], extra_saved=24, qz=30), ''),
    ('52-listen', '#/listen', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){LN.list=lnQueue();LN.i=2;LN.on=true;render()},60)'),
    ('53-rvlog', '#/rvlog', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){S.rvLog=[{d:"2026-12-10",t:"08:12",n:12,ok:10,no:2,mode:"due"},{d:"2026-12-09",t:"21:40",n:18,ok:15,no:3,mode:"all"},{d:"2026-12-09",t:"09:05",n:9,ok:7,no:2,mode:"hard"},{d:"2026-12-08",t:"22:18",n:20,ok:18,no:2,mode:"due"}];save();location.hash="#/rvlog";parseHash();render()},60)'),
    ('55-lesson-review', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){rvLesson("a1-1")},60)'),
    ('54-progress-csv', '#/progress', dict(done_levels=['A1'], extra_saved=24, qz=30), '',
     'setTimeout(function(){var b=document.querySelector("[onclick=\'exportWordsCsv()\']");if(b){window.scrollTo(0,b.getBoundingClientRect().top+window.scrollY-520)}},350)'),
    ('36-mis-search', '#/mis', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){addMis("m1","إيه الأداة الصح: ___ Mutter?","Die","Der","اختبار درس a1-1");addMis("m2","Guten ___","Morgen","Nacht","امتحان جوته A1");addMis("m3","إيه معنى Haus?","البيت","الشجرة","اختبار كلماتي");MISQ="Morgen";location.hash="#/mis";parseHash();render()},120)'),
    ('60-clock', '#/clock', dict(done_levels=['A1'], extra_saved=24), ''),
    ('61-clock-quiz', '#/clock', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){clkStart();clkPick(CLK.qs[0].a)},140)'),
    ('62-notes-search', '#/notes', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var v=allVocab();S.wn={};S.wn[v[0].de]="\u062f\u0647 \u0628\u064a\u062a \u0627\u0644\u0639\u064a\u0644\u0629";S.wn[v[1].de]="\u0643\u0644\u0645\u0629 \u0633\u0647\u0644\u0629";save();NTS={q:"\u0628\u064a\u062a"};location.hash="#/notes";parseHash();render()},140)'),
    ('63-dict-review', '#/dictation', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){dctStart();for(var i=0;i<10&&!DCT.done;i++){if(i===2){dctSet("falsch")}else{dctSet(DCT.list[DCT.i])}dctCheck()}render()},80)'),
    ('64-sdict', '#/sdict', dict(done_levels=['A1'], extra_saved=24), ''),
    ('65-sdict-q', '#/sdict', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){sdStart();SD.val="Ich heisse Omar und komme aus Kairo";render()},160)'),
    ('66-review-mastered', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var ks=Object.keys(S.saved);ks.slice(0,5).forEach(function(k){var w=S.saved[k];w.box=6;w.m=true;w.due="2027-01-05";S.saved[k]=w});save();location.hash="#/review";parseHash();render()},160)'),
    ('67-sents', '#/sents', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var l=LESSONS[0];[0,1,2].forEach(function(i){ssToggleAt(l.id,i)});location.hash="#/sents";parseHash();render()},160)'),
    ('68-review-ctx', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var v=allVocab().filter(function(x){return ctxFor(x.de)})[0];startReviewList([v.de],"all");RV.flip=true;render()},160)'),
    ('69-dialog-star', '#/lesson/a1-1/2', dict(done_levels=['A1'], extra_saved=24), ''),
    ('80-lq60', '#/lquiz', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){lq60Start();LQ.t60=37;LQ.ok=4;render()},160)'),
    ('81-lqlog-csv', '#/lqlog', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){S.lqlog=[{d:"2026-12-11",ok:8,n:8},{d:"2026-12-11",ok:11,n:14},{d:"2026-12-10",ok:6,n:8},{d:"2026-12-09",ok:5,n:8}];S.lq60={best:11,plays:3};save();location.hash="#/lqlog";parseHash();render()},160)'),
    ('82-lesson-a2-16', '#/lesson/a2-16/0', dict(done_levels=['A1'], extra_saved=24), ''),
    ('83-lesson-b1-16-grammar', '#/lesson/b1-16/1', dict(done_levels=['A1'], extra_saved=24), ''),
    ('84-verbs', '#/verbs', dict(done_levels=['A1'], extra_saved=24), ''),
    ('85-vprep', '#/vprep', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){vpStart()},160)'),
    ('86-lesson-a2-17', '#/lesson/a2-17/0', dict(done_levels=['A1'], extra_saved=24), ''),
    ('87-lesson-b1-17-grammar', '#/lesson/b1-17/1', dict(done_levels=['A1'], extra_saved=24), ''),
    ('88-gexam-a1-lesen', '#/gexam/A1', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){gxStart("A1")},160)'),
    ('89-lesson-a2-18', '#/lesson/a2-18/0', dict(done_levels=['A1'], extra_saved=24), ''),
    ('90-lesson-b1-18-grammar', '#/lesson/b1-18/1', dict(done_levels=['A1'], extra_saved=24), ''),
    ('91-gexam-a2-lesen', '#/gexam/A2', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){gxStart("A2")},160)'),
    ('78-lqlog', '#/lqlog', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){S.lqlog=[{d:"2026-12-11",ok:8,n:8},{d:"2026-12-10",ok:6,n:8},{d:"2026-12-09",ok:5,n:8},{d:"2026-12-08",ok:7,n:8}];save();location.hash="#/lqlog";parseHash();render()},160)'),
    ('79-lqresult', '#/lquiz', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){lqStart();LQ.ok=6;LQ.no=2;LQ.wrong=[LQ.list[0],LQ.list[1]];LQ.done=true;lqLogPush();render()},160)'),
    ('76-wctx', '#/wctx', dict(done_levels=['A1'], extra_saved=40), '', ''),
    ('77-ssnote', '#/sscards', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var l=LESSONS[0];ssToggleAt(l.id,0);ssToggleAt(l.id,1);var k=Object.keys(ssMap())[0];ssMap()[k].note="الفعل هنا في التاني والمفعول بعده";save();location.hash="#/sscards";parseHash();ssCardsStart()},160)'),
    ('74-lquiz', '#/lquiz', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){lqStart()},160)'),
    ('75-vprep', '#/vprep', dict(done_levels=['A1'], extra_saved=24), '', ''),
    ('72-home-sotd', '#/home', dict(done_levels=['A1'], extra_saved=24), '', ''),
    ('73-sents-filter', '#/sents', dict(done_levels=['A1', 'A2'], extra_saved=24), '',
     'setTimeout(function(){var l=LESSONS[0];[0,1,2,3].forEach(function(i){ssToggleAt(l.id,i)});var l2=LESSONS[50];[0,1].forEach(function(i){ssToggleAt(l2.id,i)});location.hash="#/sents";parseHash();render()},160)'),
    ('70-sscards', '#/sscards', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var l=LESSONS[0];[0,1,2].forEach(function(i){ssToggleAt(l.id,i)});ssCardsStart();ssCardsFlip()},160)'),
    ('71-progress-eta', '#/progress', dict(done_levels=['A1'], extra_saved=24, qz=30), ''),
]
_ONLY = os.environ.get('ONLY', '')
for spec in [x for x in shots if not _ONLY or x[0].startswith(_ONLY)]:
    name, hashq, seedkw, query = spec[0], spec[1], spec[2], spec[3]
    extra = spec[4] if len(spec) > 4 else ''
    st = seed(**seedkw)
    inj = '<script>try{localStorage.setItem("weg_state_v1",%s)}catch(e){}</script>\n' % json.dumps(json.dumps(st, ensure_ascii=False))
    h = html.replace(anchor, inj + anchor, 1)
    if extra:
        h = h.replace('</body>', '<script>'+extra+'</script></body>', 1)
    p = os.path.join(out, name + '.html')
    io.open(p, 'w', encoding='utf-8').write(h)
    url = 'file://' + p + query + hashq
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox', '--hide-scrollbars',
                    '--force-device-scale-factor=1', '--window-size=540,1250',
                    '--virtual-time-budget=4000', '--screenshot=' + os.path.join(out, name + '.png'), url],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
    print(name, os.path.getsize(os.path.join(out, name + '.png')))
