# -*- coding: utf-8 -*-
"""_perf.py <index.html> [<index2.html> ...] — قياس حقيقي (ms) لفتح القاموس والتنقّل السريع."""
import io, json, os, subprocess, sys

PROBE = r'''
<pre id="PERF"></pre>
<script>
(function(){
  var out={};
  out.init=Math.round(performance.now());
  var t=performance.now();
  location.hash='#/dict';parseHash();render();
  out.dict=Math.round((performance.now()-t)*10)/10;
  var dl=document.getElementById('dlist');
  out.dictNodes=dl?dl.querySelectorAll('*').length:0;
  t=performance.now(); dq='a'; renderDictList();
  out.dictTyping=Math.round((performance.now()-t)*10)/10;
  dq='';dl='all';dLimit=80;
  if(typeof viewJump==='function'){
    t=performance.now(); location.hash='#/jump';parseHash();render();
    out.jump=Math.round((performance.now()-t)*10)/10;
    t=performance.now(); jq='Haus'; renderJump();
    out.jumpQuery=Math.round((performance.now()-t)*10)/10;
    out.jumpRows=document.querySelectorAll('#jres .jrow').length;
  }
  t=performance.now(); location.hash='#/home';parseHash();render();
  out.home=Math.round((performance.now()-t)*10)/10;
  document.title='PERF '+JSON.stringify(out);
})();
</script>
'''

for src in sys.argv[1:]:
    html = io.open(src, encoding='utf-8').read()
    h = html.replace('</body>', PROBE + '</body>', 1)
    p = '/tmp/perf_probe.html'
    io.open(p, 'w', encoding='utf-8').write(h)
    r = subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox',
                        '--window-size=540,1250', '--dump-dom',
                        'file://' + p], capture_output=True, text=True, timeout=120)
    dom = r.stdout
    title = ''
    for line in dom.splitlines():
        if '<title>' in line:
            title = line.strip()
    print(os.path.basename(src), os.path.getsize(src), 'B ->', title[:400])
