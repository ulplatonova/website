import base64
def uri(p):return 'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode()
t=open('template.html',encoding='utf8').read()
t=t.replace('{{FLAKE}}',uri('assets/flake.webp')).replace('{{GARLAND}}',uri('assets/garland-tile.webp')).replace('{{HAT}}',uri('assets/hat.webp'))
open('newyear-cleanhub.html','w',encoding='utf8').write(t);print(len(t.encode()),'bytes')
