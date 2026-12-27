#!/usr/bin/env python3
"""python3 bauen.py rezept.json ausgabeordner [--bild foto]"""
import argparse,base64,html,io,json,pathlib,re
a=argparse.ArgumentParser();a.add_argument('json');a.add_argument('out');a.add_argument('--bild')
a=a.parse_args()
r=json.loads(pathlib.Path(a.json).read_text(encoding='utf-8'))
e=lambda t:html.escape(str(t),quote=True)
slug=r['slug']
if not re.fullmatch(r'[a-z0-9-]+',slug): raise SystemExit('slug: nur a-z, 0-9, -')
out=pathlib.Path(a.out);out.mkdir(parents=True,exist_ok=True)

bild=''
if a.bild:
    from PIL import Image,ImageOps
    im=ImageOps.exif_transpose(Image.open(a.bild)).convert('RGB')
    w,h=im.size
    cw,ch=(w,w*3//4) if w*3//4<=h else (h*4//3,h)
    im=im.crop(((w-cw)//2,(h-ch)//2,(w-cw)//2+cw,(h-ch)//2+ch))
    im.resize((600,450),Image.LANCZOS).save(out/f'{slug}.jpg',quality=82)
    im.thumbnail((1200,900));b=io.BytesIO();im.save(b,'JPEG',quality=80)
    bild=f'<img class="hero" src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" alt="{e(r["titel"])}">'

z='<details class="all">\n<summary>Alle Zutaten auf einen Blick</summary>\n'
for g in r['zutaten']:
    z+=f'<h3>{e(g["gruppe"])}</h3>\n<ul>\n'+''.join(f'<li><span class="amt">{e(m or "–")}</span><span>{e(n)}</span></li>\n' for m,n in g['liste'])+'</ul>\n'
if r.get('zutatenhinweis'): z+=f'<p class="note">{e(r["zutatenhinweis"])}</p>\n'
z+='</details>'

steps=[]
for s in r['schritte']:
    d={'phase':e(s['phase']),'title':e(s['titel']),'zut':[[e(m),e(n)] for m,n in s.get('zutaten',[])],'text':e(s['text'])}
    if s.get('hinweis'): d['note']=e(s['hinweis'])
    steps.append(d)

q=''
if r.get('quelle'):
    n=e(r['quelle']['name']);u=r['quelle'].get('url','')
    if u.startswith('https://'): n=f'<a href="{e(u)}" style="color:inherit">{n}</a>'
    q=f'<p class="note">Quelle: {n}</p>'

werte={'TITEL':e(r['titel']),'UEBERSCHRIFT':e(r.get('ueberschrift',r['titel'])),'KATEGORIE':e(r['kategorie']),'META':e(r['meta']),
 'SUCHTEXT':e(r['suchtext']),'BILD':bild,'FORMAT':'4/3','ZUTATEN':z,'ANZAHL':str(len(steps)),'KEY':slug+'-v1','QUELLE':q,
 'SCHRITTE':json.dumps(steps,ensure_ascii=False,indent=0).replace('</','<\\/')}
t=(pathlib.Path(__file__).parent.parent/'assets/vorlage.html').read_text(encoding='utf-8')
t=re.sub(r'\{\{(\w+)\}\}',lambda m:werte[m[1]],t)
(out/f'{slug}.html').write_text(t,encoding='utf-8')

karte=(f'<li data-cat="{e(r["kategorie"])}"><a href="{slug}.html">'+(f'<img src="{slug}.jpg" alt="" width="600" height="450">' if bild else '')+
 f'<span class="cat">{e(r["kategorie"])}</span><span class="t">{e(r.get("ueberschrift",r["titel"]))}</span><span class="m">{e(r.get("kurz",r["meta"]))}</span></a></li>')
(out/f'{slug}.karte.html').write_text(karte+'\n',encoding='utf-8')
# Fassung fürs Artifact: ohne Zurück-Link und Dokumentgerüst
art=re.sub(r'<a class="back".*?</a>\n','',t)
art=re.sub(r'(?m)^(<!doctype html>|</?html[^>]*>|</?head>|</?body>)\n?','',art)
(out/f'{slug}.artifact.html').write_text(art,encoding='utf-8')
print(out/f'{slug}.html')
