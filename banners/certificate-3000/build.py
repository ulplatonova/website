T=open('template.html',encoding='utf8').read()
open('certificate-3000.html','w',encoding='utf8').write(T.replace('{{SERIAL}}','29122026'))
