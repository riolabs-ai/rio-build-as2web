import re,sys,hashlib
def norm(t):
    t=re.sub(r'\.\./[0-9]{2}-[a-z0-9.\-]+/','',t)
    t=re.sub(r'(href|src)="(images|css|js|assets)/','\\1="',t)
    t=t.replace('tailwind-3.4.17.js','').replace('https://cdn.tailwindcss.com/3.4.17','')
    t=re.sub(r'<link[^>]*(fonts.googleapis|inter.css)[^>]*>','',t)
    t=re.sub(r'\s+',' ',t)
    return t
if False and __name__=='__main__':
    for f in sys.argv[1:]:
        print(hashlib.md5(norm(open(f,errors='ignore').read()).encode()).hexdigest()[:10], len(norm(open(f,errors='ignore').read())), f)
