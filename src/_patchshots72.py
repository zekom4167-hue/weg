# -*- coding: utf-8 -*-
import io
p = '/downloads/weg/src/_shots.py'
s = io.open(p, encoding='utf-8').read()
old = """    ('33-myplan', '#/myplan', dict(done_levels=['A1'], extra_saved=24, qz=30), '',"""
new = """    ('39-notes', '#/notes', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var w=allVocab();wnSet(w[0].de,"فاكرها من درس المطار");wnSet(w[1].de,"بتتقال في المقابلة كتير");setNote("a1-1","راجع حروف الجر قبل الاختبار");location.hash="#/notes";parseHash();render()},60)'),
    ('40-notes-empty', '#/notes', dict(done_levels=[], extra_saved=0), '', ''),
    ('41-review-hard', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){rvSort("hard")},60)'),
    ('33-myplan', '#/myplan', dict(done_levels=['A1'], extra_saved=24, qz=30), '',"""
assert s.count(old) == 1
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(s)
print('shots 7.2 patched')
