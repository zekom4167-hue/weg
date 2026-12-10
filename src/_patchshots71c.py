# -*- coding: utf-8 -*-
import io

p = '/downloads/weg/src/_shots.py'
s = io.open(p, encoding='utf-8').read()
old = """    ('37-review-note', '#/review', dict(done_levels=['A1'], extra_saved=24), '',"""
new = """    ('38-review-note-scroll', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var k=Object.keys(S.saved)[0];wnSet(k,"كلمة مهمة — جت في امتحان A1");location.hash="#/review";parseHash();render();setTimeout(function(){var el=document.getElementById("main");var t=el.querySelectorAll(".sectitle");for(var i=0;i<t.length;i++){if(t[i].textContent.indexOf("قاموسي")>-1){window.scrollTo(0,t[i].offsetTop-20);break}}},250)},120)'),
    ('37-review-note', '#/review', dict(done_levels=['A1'], extra_saved=24), '',"""
assert s.count(old) == 1
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(s)

p = '/downloads/weg/src/vid.py'
v = io.open(p, encoding='utf-8').read()
v = v.replace("f'{SHOTS}/37-review-note.png'", "f'{SHOTS}/38-review-note-scroll.png'")
assert '38-review-note-scroll' in v
io.open(p, 'w', encoding='utf-8').write(v)
print('patched')
