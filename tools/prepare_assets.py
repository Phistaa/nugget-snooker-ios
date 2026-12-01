"""Build the iPhone/iPad home-screen web app in pwa/ from the standalone web app.
Usage: python3 tools/prepare_assets.py <path to standalone/index.html>
pwa/fonts, fonts.css, icons and manifest are kept; index.html and sw.js are regenerated."""
import sys,re,os,hashlib
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd=lambda *p:open(os.path.join(root,*p),encoding='utf-8').read()
pwa=os.path.join(root,'pwa')
src=open(sys.argv[1],encoding='utf-8').read()
src=re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*','',src)
src,k=re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^"]*">','<link rel="stylesheet" href="fonts.css">',src)
assert k==1,'font link not found'
assert src.count('</head>')==1
head=('<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n'
      '<link rel="icon" href="icon-192.png">\n'
      '<style>\n'+rd('tools','tablet.css')+'</style>\n<script>'+rd('tools','tablet.js')+'</script>\n'
      '<script>if("serviceWorker" in navigator)addEventListener("load",function(){navigator.serviceWorker.register("sw.js")});</script>\n')
web=src.replace('</head>',head+'</head>',1)
open(os.path.join(pwa,'index.html'),'w',encoding='utf-8').write(web)
fonts=sorted(os.listdir(os.path.join(pwa,'fonts')))
files=['./','index.html','fonts.css','manifest.webmanifest','apple-touch-icon.png','icon-192.png','icon-512.png']+['fonts/'+f for f in fonts]
ver=hashlib.sha1(web.encode()).hexdigest()[:10]
sw=rd('tools','sw.template.js').replace('__VERSION__',ver).replace('__FILES__',repr(files).replace("'",'"'))
open(os.path.join(pwa,'sw.js'),'w',encoding='utf-8').write(sw)
print('wrote pwa/index.html and pwa/sw.js (cache version',ver+')')
