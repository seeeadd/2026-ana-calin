# Day N transcript PDF for the VIP replay pages, from the Wistia captions (Sean, Dec 9).
# python3 tools/transcripts/build.py <wistia-id> <day> "<title>" "<date>"  ->  assets/vip/day<N>-transcript.pdf
import json, sys, html, urllib.request, subprocess, os, tempfile
TMP = tempfile.mkdtemp()
mid, day, title, date = sys.argv[1:5]
cap = json.load(urllib.request.urlopen('https://fast.wistia.com/embed/captions/%s.json' % mid))
lines = cap['captions'][0]['hash']['lines']
paras, cur, t0 = [], [], None
for l in lines:
    if t0 is None: t0 = l['start']
    cur.append(' '.join(l['text']))
    txt = ' '.join(cur)
    if (l['start'] - t0 > 75 and txt.rstrip().endswith(('.', '?', '!'))) or len(txt) > 1400:
        paras.append((t0, txt)); cur, t0 = [], None
if cur: paras.append((t0, ' '.join(cur)))
ts = lambda s: '%d:%02d:%02d' % (s // 3600, s % 3600 // 60, s % 60)
root = os.path.abspath('.')
body = ''.join('<p><span class="t">%s</span>%s</p>' % (ts(int(t)), html.escape(x)) for t, x in paras)
doc = '''<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:IS;src:url(file://%(r)s/assets/fonts/g/instrument-serif-normal-c008db.woff2)}
@font-face{font-family:IS;font-style:italic;src:url(file://%(r)s/assets/fonts/g/instrument-serif-italic-26082c.woff2)}
@font-face{font-family:MR;src:url(file://%(r)s/assets/fonts/g/manrope-normal-b222d8.woff2);font-weight:200 800}
@page{size:Letter;margin:20mm 20mm 18mm}
body{font:400 10.5pt/1.6 MR;color:#1A1412}
.k{font:800 8pt/1 MR;letter-spacing:.14em;text-transform:uppercase;color:#1B63A9;margin:0}
h1{font:400 34pt/1.02 IS;margin:8px 0 4px}h1 em{color:#1B63A9}
.m{font:600 10pt/1.4 MR;color:#5E504A;margin:0 0 22px;padding-bottom:14px;border-bottom:2px solid #FFD400}
p{margin:0 0 11px}.t{display:inline-block;width:50px;font:700 8pt/1 MR;color:#8A7B72;font-variant-numeric:tabular-nums}
.n{font:600 8.5pt/1.4 MR;color:#8A7B72;margin-top:20px}
</style><p class="k">The Exit Plan · VIP</p><h1>Day %(d)s · <em>%(ti)s</em></h1><p class="m">Ana Calin · %(da)s · full session transcript</p>%(b)s
<p class="n">Transcribed automatically from the recording, so a few words may be off. For VIPs, please don't share.</p>''' % dict(r=root, d=day, ti=html.escape(title), da=html.escape(date), b=body)
os.makedirs('assets/vip', exist_ok=True)
open(os.path.join(TMP, 't.html'), 'w').write(doc)
subprocess.run(['node', '-e', '''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.argv[1]+'');await p.waitForTimeout(500);await p.pdf({path:'assets/vip/day%s-transcript.pdf',format:'Letter',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="width:100%%;text-align:center;font:8px sans-serif;color:#999">Page <span class=pageNumber></span> of <span class=totalPages></span></div>',margin:{top:'20mm',bottom:'18mm',left:'20mm',right:'20mm'}});await b.close()})()''' % day, os.path.join(TMP, 't.html')], check=True)
print(len(paras), 'paragraphs')
