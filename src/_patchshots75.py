# -*- coding: utf-8 -*-
import io
p = '/downloads/weg/src/_shots.py'
s = io.open(p, encoding='utf-8').read()
old = """    ('46-jump-notes', '#/jump', dict(done_levels=['A1'], extra_saved=24), '',"""
new = """    ('49-home-tomorrow', '#/home', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var t=dayAdd(1);var ks=Object.keys(S.saved);for(var i=0;i<ks.length;i++){S.saved[ks[i]].due=t}save();location.hash="#/home";parseHash();render()},60)'),
    ('50-review-card-ctx', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){startReview("all")},60)'),
    ('51-progress-hard', '#/progress', dict(done_levels=['A1'], extra_saved=24, qz=30), '',
     'setTimeout(function(){var ks=Object.keys(S.saved);for(var i=0;i<6;i++){S.saved[ks[i]].lapses=3+i%3;S.saved[ks[i]].box=1}save();location.hash="#/progress";parseHash();render()},60)'),
    ('46-jump-notes', '#/jump', dict(done_levels=['A1'], extra_saved=24), '',"""
assert s.count(old) == 1
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(s)
print('shots 7.5 patched')
