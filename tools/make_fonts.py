# -*- coding: utf-8 -*-
import re,urllib.request,urllib.parse
s=open('index.html',encoding='utf-8').read()
chars=set(s)|set(''.join(chr(c) for c in range(32,127)))|set('０１２３４５６７８９〜～ー・、。「」（）！？％')
chars={c for c in chars if c.isprintable() and c!='\n'}
txt=''.join(sorted(chars))
print(len(txt))
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
faces=[]
for w in (500,700,800):
    url='https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@%d&display=swap&text=%s'%(w,urllib.parse.quote(txt))
    css=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA})).read().decode()
    src=re.findall(r'url\((https://[^)]+)\)',css); assert len(src)==1,css[:300]
    data=urllib.request.urlopen(urllib.request.Request(src[0],headers={'User-Agent':UA})).read()
    open('fonts/mplusr-%d.woff2'%w,'wb').write(data); print(w,len(data))
    faces.append('@font-face{font-family:"M PLUS Rounded 1c";font-style:normal;font-weight:%d;font-display:swap;src:url(fonts/mplusr-%d.woff2) format("woff2")}'%(w,w))
open('/tmp/faces.css','w').write('\n  '.join(faces))
