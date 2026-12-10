# -*- coding: utf-8 -*-
import io
p = '/downloads/weg/src/_shots.py'
s = io.open(p, encoding='utf-8').read()
old = """    ('42-calendar', '#/calendar', dict(done_levels=['A1'], extra_saved=24), '',"""
new = """    ('46-jump-notes', '#/jump', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){setNote("a1-2","الفرق بين der و den في الجملة");location.hash="#/jump";parseHash();jq="الفرق بين";render()},60)'),
    ('47-review-tomorrow', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var t=dayAdd(1);var ks=Object.keys(S.saved);for(var i=0;i<ks.length;i++){S.saved[ks[i]].due=t}S.saved[ks[0]].due=dayAdd(9);save();location.hash="#/review";parseHash();render()},60)'),
    ('48-levels-words', '#/levels', dict(done_levels=['A1'], extra_saved=24), ''),
    ('42-calendar', '#/calendar', dict(done_levels=['A1'], extra_saved=24), '',"""
assert s.count(old) == 1
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(s)
print('shots 7.4 patched')
