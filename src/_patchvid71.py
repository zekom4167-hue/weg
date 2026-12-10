# -*- coding: utf-8 -*-
import io
p = '/downloads/weg/src/vid.py'
s = io.open(p, encoding='utf-8').read()

old_intro = """    ar(img, 1020, 'النسخة سبعة', 76, GOLD2)
    ar(img, 1150, 'مراجعة أسرع وملاحظات وبحث أذكى', 42, MUT, reg=True)"""
new_intro = """    ar(img, 1020, 'النسخة سبعة وواحد', 76, GOLD2)
    ar(img, 1150, 'خطة يومية على مقاسك وملاحظة لكل كلمة', 42, MUT, reg=True)"""
assert s.count(old_intro) == 1
s = s.replace(old_intro, new_intro)

old_segs = """SEGS = [
    ('card', None, 3.0),
    ('shot', f'{SHOTS}/30-rt.png', 5.0),
    ('shot', f'{SHOTS}/31-lesson-note.png', 4.5),
    ('shot', f'{SHOTS}/29-jump-content.png', 4.5),
    ('shot', f'{SHOTS}/28-gexh.png', 4.0),
    ('outro', None, 4.0),
]
CAPS = {
    f'{SHOTS}/30-rt.png': 'دقيقة واحدة وتراجع كل المستحق',
    f'{SHOTS}/31-lesson-note.png': 'اكتب ملاحظتك على الدرس',
    f'{SHOTS}/29-jump-content.png': 'بحث جوه المفردات والقواعد والحوارات',
    f'{SHOTS}/28-gexh.png': 'سجل كل امتحان بتاريخه ودرجته',
}"""
new_segs = """SEGS = [
    ('card', None, 3.0),
    ('shot', f'{SHOTS}/33-myplan.png', 5.0),
    ('shot', f'{SHOTS}/35-wordnote.png', 4.5),
    ('shot', f'{SHOTS}/36-mis-search.png', 4.5),
    ('shot', f'{SHOTS}/37-review-note.png', 4.0),
    ('outro', None, 4.0),
]
CAPS = {
    f'{SHOTS}/33-myplan.png': 'خطتك النهارده جاهزة خطوة خطوة',
    f'{SHOTS}/35-wordnote.png': 'ملاحظتك على أي كلمة تفضل معاها',
    f'{SHOTS}/36-mis-search.png': 'دور في غلطاتك وافلترها بسرعة',
    f'{SHOTS}/37-review-note.png': 'ملاحظاتك ظاهرة جوه المراجعة',
}"""
assert s.count(old_segs) == 1
s = s.replace(old_segs, new_segs)
io.open(p, 'w', encoding='utf-8').write(s)
print('vid.py patched')
