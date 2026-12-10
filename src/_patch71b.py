# -*- coding: utf-8 -*-
import io

# --- CSS: bidi-safe note text, taller textarea
p = '/downloads/weg/src/app.css'
s = io.open(p, encoding='utf-8').read()
old = "textarea.wnote{min-height:64px;resize:vertical;line-height:1.75;font-family:inherit;font-size:14px;direction:rtl}"
new = "textarea.wnote{min-height:78px;resize:vertical;line-height:1.8;font-family:inherit;font-size:14px;direction:rtl;unicode-bidi:plaintext;text-align:right}"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = ".vocab .w em.wnline{color:var(--gold);opacity:.92;margin-top:3px;white-space:pre-wrap;word-break:break-word}"
new2 = ".vocab .w em.wnline{color:var(--gold);opacity:.92;margin-top:3px;white-space:pre-wrap;word-break:break-word;unicode-bidi:plaintext;text-align:right}"
assert s.count(old2) == 1
s = s.replace(old2, new2)
io.open(p, 'w', encoding='utf-8').write(s)
print('css ok')

# --- shots: honest mis-search state + review-dictionary note shot
p = '/downloads/weg/src/_shots.py'
t = io.open(p, encoding='utf-8').read()
old = '''location.hash="#/mis";parseHash();render();misSetQ("Morgen")},120)\'),'''
new = '''MISQ="Morgen";location.hash="#/mis";parseHash();render()},120)\'),'''
assert t.count(old) == 1, t.count(old)
t = t.replace(old, new)
old3 = """    ('36-mis-search', '#/mis', dict(done_levels=['A1'], extra_saved=24), '',"""
new3 = """    ('37-review-note', '#/review', dict(done_levels=['A1'], extra_saved=24), '',
     'setTimeout(function(){var k=Object.keys(S.saved)[0];wnSet(k,"كلمة مهمة — جت في امتحان A1");location.hash="#/review";parseHash();render()},60)'),
    ('36-mis-search', '#/mis', dict(done_levels=['A1'], extra_saved=24), '',"""
assert t.count(old3) == 1
t = t.replace(old3, new3)
io.open(p, 'w', encoding='utf-8').write(t)
print('shots ok')
