T=open('template.html',encoding='utf8').read()
for n in (1,2):
    open(f'certificate-{n}.html','w',encoding='utf8').write(T.replace('{{SERIAL}}',f'25122026-{n}'))
