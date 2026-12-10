# -*- coding: utf-8 -*-
import io
p = '/downloads/weg/src/_shots.py'
s = io.open(p, encoding='utf-8').read()
old = """    ('39-notes', '#/notes', dict(done_levels=['A1'], extra_saved=24), '',"""
new = """    ('42-calendar', '#/calendar', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){S.log={};for(var i=0;i<30;i++){var d=new Date();d.setHours(12,0,0,0);d.setDate(d.getDate()-i);var k=d.toISOString().slice(0,10);if(i%7===3||i===4)continue;S.log[k]={l:(i%3),w:(i%2),q:(i%4),r:(i%2)};}save();location.hash="#/calendar";parseHash();render()},60)'),
    ('43-calendar-empty', '#/calendar', dict(done_levels=[], extra_saved=0), '', ''),
    ('44-miscards', '#/miscards', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){addMis("c1","إيه الأداة الصح: ___ Mutter?","Die","Der","اختبار درس a1-1");addMis("c2","إيه معنى Haus?","البيت","الشجرة","اختبار كلماتي");addMis("c3","Guten ___ (في الصبح)","Morgen","Nacht","امتحان جوته A1");mcStart();mcFlip()},60)'),
    ('45-progress-export', '#/progress', dict(done_levels=['A1'], extra_saved=24, qz=30), ''),
    ('39-notes', '#/notes', dict(done_levels=['A1'], extra_saved=24), '',"""
assert s.count(old) == 1
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(s)
print('shots 7.3 patched')
