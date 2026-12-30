import re,segno,os
# ===== ДАННЫЕ СЕРТИФИКАТА (меняются здесь) =====
AMOUNT = '5&nbsp;000'                     # номинал (ждём подтверждения суммы от Кирилла)
VALID  = '30.12.2027'                     # действует до
PROMO  = 'XXXXX-XXXXX-XXX'                # ПРОМОКОД: заменить на настоящий
QR_URL = 'https://jarpticabani.ru/maslovka'  # ссылка в QR: заменить на ссылку/код сертификата из системы Жар-Птицы
SITE   = 'jarpticabani.ru/maslovka'
NAMES  = 'Марина, Кирилл, Дарья, Диана, Ульяна'
# ===============================================
q=segno.make(QR_URL,error='m');q.save('assets/qr.svg',scale=1,border=0,dark='#17120e',light=None,xmldecl=False,svgns=True)
t=open('assets/qr.svg').read();m=re.search(r'width="(\d+)" height="(\d+)"',t)
t=t.replace('<svg ',f'<svg viewBox="0 0 {m.group(1)} {m.group(2)}" shape-rendering="crispEdges" ',1);t=re.sub(r' width="\d+" height="\d+"','',t,count=1);open('assets/qr.svg','w').write(t)
flakes=[(100,31,6,.65,15),(70,10,5,.55,30),(10,100,5,.5,12),(112,100,6,.55,-10),(200,50,6,.6,5),(196,140,6,.5,20),(60,138,5,.45,-15)]
fl=''.join(f'<img class="sf" src="assets/flake.webp" style="left:{x}mm;top:{y}mm;width:{w}mm;opacity:{o};transform:rotate({r}deg)" alt="">' for x,y,w,o,r in flakes)
T=open('template.html',encoding='utf8').read()
for k,v in (('{{AMOUNT}}',AMOUNT),('{{VALID}}',VALID),('{{PROMO}}',PROMO),('{{SITE}}',SITE),('{{NAMES}}',NAMES),('{{FLAKES}}',fl)):T=T.replace(k,v)
open('certificate-jarptica.html','w',encoding='utf8').write(T)
