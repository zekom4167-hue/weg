# -*- coding: utf-8 -*-
import io
p = '/downloads/weg/src/_shots.py'
s = io.open(p, encoding='utf-8').read()
old = """    ('15-lesson-quiz-answered', '#/lesson/a1-2/5', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){iqPick(0)},60)'),
]"""
new = """    ('15-lesson-quiz-answered', '#/lesson/a1-2/5', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){iqPick(0)},60)'),
    ('33-myplan', '#/myplan', dict(done_levels=['A1'], extra_saved=24, qz=30), '',
     'setTimeout(function(){addMis("m1","إيه الأداة الصح: ___ Mutter?","Die","Der","اختبار درس a1-1");addMis("m2","Guten ___","Morgen","Nacht","امتحان جوته A1");var k=Object.keys(S.done)[0];S.doneAt[k]="2026-12-10";save();location.hash="#/myplan";parseHash();render()},60)'),
    ('34-myplan-light', '#/myplan', dict(done_levels=['A1'], extra_saved=24, qz=30), '',
     'setTimeout(function(){setTmode("light")},60)'),
    ('35-wordnote', '#/dict', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var w=allVocab()[2].de;wnSet(w,"فاكرها من درس المطار — نفس وزن Haus");wnOpen(w);dq=w;render()},60)'),
    ('36-mis-search', '#/mis', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){addMis("m1","إيه الأداة الصح: ___ Mutter?","Die","Der","اختبار درس a1-1");addMis("m2","Guten ___","Morgen","Nacht","امتحان جوته A1");addMis("m3","إيه معنى Haus?","البيت","الشجرة","اختبار كلماتي");location.hash="#/mis";parseHash();render();misSetQ("Morgen")},120)'),
]"""
assert s.count(old) == 1
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(s)
print('shots patched')
