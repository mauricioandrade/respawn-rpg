"""Inimigos da regiao 5 (Castelo do Rei Demonio) em 128x96 (pe em y=91), virados para a direita.
Folha de batalha 768x96: 2 quadros de guarda, 3 de ataque, 1 de dano.
Uso: python3 tools/inimigos_regiao5.py [pasta de saida]"""
import os, sys, math
from inimigos_regiao4 import *
R.update({
 'dem':hexs('3c0a18 74142a b02636 dc4a44 f57e5e ffbe92'),
 'cafe':hexs('160a0c 2c1414 4a241c 74402c a87048 dcae7c'),
 'ardo':hexs('1c2230 323c50 4e5c74 74849a a2b0be d4dcdc'),
 'pret':hexs('0a0a14 161826 262a3e 3e4460 626a8c 98a2c0'),
 'mag': hexs('2a0a4a 5a1c8c 9238cc cc6cf4 eeb0ff fff0ff'),
 'cara':hexs('101c24 1e3a40 30605a 4c8c74 80bc92 c4ecb8'),
 'brs': hexs('6a1408 c43410 f8781c ffc040 fff0a0 ffffff'),
})
def xis(c,x,y,k=2.3,r='coal',n=0): c.l([(x-k,y-k),(x+k,y+k)],1.4,r,n); c.l([(x+k,y-k),(x-k,y+k)],1.4,r,n)
def cracha(c,x,y,k=1.0,s=0,topo=None):
    if topo: c.l([topo[0],(x,y)],1.1,'cob',3); c.l([topo[1],(x,y)],1.1,'cob',3)
    c.f([(x-4*k+s,y),(x+4*k+s,y),(x+4*k+s,y+9*k),(x-4*k+s,y+9*k)],'lin',1,2,False); c.flat(c.ell(x-1*k+s,y+3.6*k,1.6*k,1.6*k),'dem',2); c.l([(x-2*k+s,y+7*k),(x+2.6*k+s,y+7*k)],1,'coal',2)
def chifre(c,x,y,d,k=1.0,r='bone',q=.6):
    c.f([(x-3*k,y+1),(x+3*k,y),(x+d*7*k,y-5*k),(x+d*8*k,y-13*k),(x+d*3*k,y-8*k)],r,q,3)

# ---------- estagiario do inferno: derruba cafe (oleo) e anima os outros ----------
def copo(c,x,y,a,cheio=1):
    n=a+90; e=lambda d,k:pol(*pol(x,y,a,d),n,k)
    c.f([e(-6,-3.4),e(7,-4.8),e(7,4.8),e(-6,3.4)],'lin',.6,3,False); c.f([e(-2.6,-4),e(3.4,-4.6),e(3.4,4.6),e(-2.6,4)],'cafe',1.2,2,False)
    c.f([e(7,-5.6),e(10,-5),e(10,5),e(7,5.6)],'coal',1 if cheio else .2,2,False)
def estagiario(i):
    P=[dict(x=52,y=0,l=0,m=(17,5),a=-90,n=(-13,2),p=(6,-6),j=1),dict(x=52,y=1,l=0,m=(17,6),a=-90,n=(-13,3),p=(6,-6),j=1),
       dict(x=46,y=2,l=-4,m=(19,-15),a=-75,n=(-14,1),p=(8,-8),j=2),dict(x=62,y=2,l=7,m=(20,-1),a=10,n=(-15,-2),p=(14,-13),j=5),
       dict(x=60,y=3,l=6,m=(18,8),a=48,n=(-14,2),p=(12,-11),j=4),dict(x=46,y=0,l=-7,m=(15,-6),a=-50,n=(-15,-6),p=(3,-9),j=4)][i]
    c=S(W,H); x,y,l=P['x'],P['y'],P['l']; q=(x,75+y); o=(x+l*.5,61+y); hx,hy=x+2+l,44+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1]); b=(o[0]+P['n'][0],o[1]+P['n'][1]); s=(0,1,-3,6,4,-6)[i]
    # rabo e asinhas
    r=curva4([(q[0]-6,q[1]+1),(q[0]-17,q[1]+5),(q[0]-22-s,q[1]-3),(q[0]-18-s,q[1]-10)]); c.l(r,2,'dem',2); t=r[-1]; c.f([(t[0]-4,t[1]+1),(t[0],t[1]-7),(t[0]+4,t[1]+1)],'dem',.6,2,False)
    c.f([(o[0]-6,o[1]-2),(o[0]-14,o[1]-15-s*.4),(o[0]-26,o[1]-17-s),(o[0]-22,o[1]-8),(o[0]-24,o[1]-1),(o[0]-15,o[1]-1),(o[0]-12,o[1]+5)],'dem',-.8,4)
    # braco de tras com pilha de papel
    c.limb((o[0]-7,o[1]-1),b,3.2,2.8,'lin',-.8)
    for k in range(5): c.f([(b[0]-10+k%2*1.4,b[1]-1-k*2.7),(b[0]+7+k%2*1.4,b[1]-1-k*2.7),(b[0]+7+k%2*1.4,b[1]+1.6-k*2.7),(b[0]-10+k%2*1.4,b[1]+1.6-k*2.7)],'pap',.7-(k%2)*.7,2,False)
    c.e(b[0],b[1]+3,3,2.6,'dem',.6,3)
    # pernas curtas de calca social, casco
    for d,k in((P['p'][0],-.8),(P['p'][1],.2)): c.limb((q[0]+(3 if k<0 else -3),q[1]+1),(q[0]+d,87),4,3.4,'pret',k+.5); c.f([(q[0]+d-4,91),(q[0]+d-3.4,86),(q[0]+d+3,86),(q[0]+d+7,91)],'bone',.1+k*.5,3)
    # camisa grande demais, para fora da calca
    m=c.f([(o[0]-9,o[1]-6),(o[0]+9,o[1]-6),(o[0]+10,o[1]+6),(q[0]+10,q[1]+3),(q[0]+3,q[1]+2),(q[0]-2,q[1]+5),(q[0]-11,q[1]+3),(o[0]-11,o[1]+4)],'lin',.2,8); c.l([(o[0]+3,o[1]),(q[0]+2,q[1]+1)],1,'lin',1,m)
    c.f([(o[0]+1,o[1]-5),(o[0]+5,o[1]-5),(o[0]+7-s*.3,o[1]+8),(o[0]+3-s*.3,o[1]+11),(o[0]+.6-s*.2,o[1]+7)],'cob',.4,2)
    cracha(c,o[0]-4-s*.4,o[1]+3,.85,0,((o[0]-7,o[1]-6),(o[0]+2,o[1]-6)))
    # cabecao
    c.f([(hx-9,hy-1),(hx-21,hy-8-s*.3),(hx-18,hy+2),(hx-9,hy+6)],'dem',-.2,3); c.l([(hx-17,hy-4),(hx-10,hy+1)],1.2,'dem',1)
    chifre(c,hx+8,hy-12,1,.8); 
    c.f([(hx-14,hy-1),(hx-11,hy-11),(hx-1,hy-15.5),(hx+10,hy-12),(hx+15,hy-3),(hx+14,hy+6),(hx+7,hy+12.5),(hx-4,hy+12),(hx-12,hy+7)],'dem',.45,11)
    chifre(c,hx-6,hy-12,-1,.8)
    c.f([(hx-4,hy-13),(hx-1,hy-20),(hx+2,hy-15),(hx+6,hy-19),(hx+7,hy-12),(hx+1,hy-10)],'pret',1,3)
    for a,k in((hx+1,4.6),(hx+10,4)):   # olheiras
        c.flat(c.ell(a,hy+1.4,k,k),'dem',1)
        if i==5: xis(c,a,hy)
        else: c.flat(c.ell(a,hy-.4,k-1,k-.8),'lin',4); c.flat(c.ell(a+.8,hy+.2,1.2,1.4),'coal',0); c.l([(a-k+1,hy-3.2),(a+k-1,hy-3)],1.4,'dem',1 if i<2 else 2)
    j=P['j']; c.flat(c.ell(hx+6,hy+8,3.6,.8+j*.5),'coal',0)
    if j>1: c.l([(hx+3.6,hy+7.4),(hx+8.4,hy+7.4)],1.3,'lin',4)
    else: c.px(hx+3,hy+8.4,'lin',4)
    c.e(hx+15,hy-9,1.6,2.4,'azul',1,2)   # suor
    # braco do cafe
    copo(c,*mao,P['a'],i not in(3,4)); 
    if i==3: c.f([(mao[0]+10,mao[1]),(mao[0]+18,mao[1]-7),(mao[0]+30,mao[1]-6),(mao[0]+36,mao[1]+2),(mao[0]+27,mao[1]+1),(mao[0]+30,mao[1]+8),(mao[0]+19,mao[1]+5)],'cafe',.6,4); c.e(mao[0]+38,mao[1]+8,2,2.4,'cafe',1,2)
    if i==4: poca(c,mao[0]+17,15,90,'cafe'); c.l([(mao[0]+7,mao[1]+9),(mao[0]+10,88)],2.4,'cafe',2)
    if i<2:
        for k in(0,4): c.l([(mao[0]-2+k,mao[1]-13),(mao[0]-3.4+k+i,mao[1]-16),(mao[0]-1+k-i,mao[1]-19)],1.1,'lin',3)
    c.limb((o[0]+7,o[1]-1),((o[0]+7+mao[0])/2,(o[1]+mao[1])/2+3),3.8,3.4,'lin',.4); c.limb(((o[0]+7+mao[0])/2,(o[1]+mao[1])/2+3),mao,3,2.6,'dem',.4); c.e(*mao,3.4,3.2,'dem',.9,3)
    return c.out()

# ---------- minotauro da seguranca: escudo e investida ----------
def escudo(c,x,y,k=1.0,s=0):
    u=lambda a,b:(x+a*k+s*b*.02,y+b*k)
    c.f([u(-12,-22),u(-9,-26),u(9,-26),u(12,-22),u(12,20),u(8,25),u(-8,25),u(-12,20)],'pret',.7,3,False)
    c.f([u(-10,-22),u(-8,-24),u(8,-24),u(10,-22),u(10,-10),u(-10,-10)],'azul',.2,4,False); c.l([u(-6,-13),u(1,-22)],1.6,'azul',5); c.l([u(-2,-12),u(3,-18)],1.1,'azul',5)
    c.f([u(-10,-3),u(10,-3),u(10,7),u(-10,7)],'ama',.6,2,False)
    for t in range(3): c.f([u(-8+t*6.5,-3),u(-5+t*6.5,-3),u(-8.4+t*6.5,7),u(-11.4+t*6.5 if t else -10,7)],'coal',-.5,1,False)
    for a in(-9,9): 
        for b in(-8,11,21): c.px(*u(a,b),'st',5)
def cassetete(c,x,y,a): barra(c,x,y,a,-7,27,2.3,2.5,'pret',.7); barra(c,x,y,a,4,7,2.5,2.5,'ama',.4); n=a+90; barra(c,*pol(x,y,a,5),n,-9,0,1.9,1.9,'pret',.5)
def minotauro(i):
    P=[dict(x=50,y=0,l=0,m=(-17,9),a=-118,e=(22,13),p=(11,-12),j=0),dict(x=50,y=1,l=0,m=(-17,10),a=-116,e=(22,14),p=(11,-12),j=0),
       dict(x=45,y=2,l=-4,m=(-14,-11),a=-135,e=(23,11),p=(13,-13),j=2),dict(x=58,y=4,l=9,m=(22,-6),a=-12,e=(-10,15),p=(19,-18),j=4),
       dict(x=57,y=6,l=8,m=(20,11),a=36,e=(-11,16),p=(18,-17),j=2),dict(x=43,y=2,l=-8,m=(-15,4),a=-110,e=(17,9),p=(7,-15),j=3)][i]
    c=S(W,H); x,y,l=P['x'],P['y'],P['l']; q=(x,66+y); o=(x+l*.5,46+y); hx,hy=x+8+l,29+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1]); es=(o[0]+P['e'][0],o[1]+P['e'][1]); s=(0,1,-3,6,4,-6)[i]; tras=i in(3,4)
    r=curva4([(q[0]-10,q[1]+3),(q[0]-21,q[1]+3),(q[0]-24-s,q[1]+11),(q[0]-28-s,q[1]+6)]); c.l(r,2,'ardo',2); c.e(r[-1][0],r[-1][1],3,4,'pret',.6,3)
    if tras: escudo(c,es[0]-5,es[1]-3,.85); c.limb((o[0]-10,o[1]),(es[0]-3,es[1]-3),6,5,'pret',-.3)
    for d,k in((P['p'][0],-.9),(P['p'][1],.1)):
        u=(q[0]+(6 if k<0 else -6),q[1]+3); j=((u[0]+q[0]+d)/2+4,(u[1]+88)/2); c.limb(u,j,7.4,5.8,'pret',k+.5); c.limb(j,(q[0]+d,86),5.4,4.4,'pret',k+.5); c.f([(q[0]+d-6,91),(q[0]+d-5,83),(q[0]+d+5,83),(q[0]+d+10,91)],'coal',.9+k*.5,3); c.l([(q[0]+d+4,87),(q[0]+d+5,91)],1,'coal',0)
    # tronco: farda preta e colete
    m=c.f([(o[0]-19,o[1]-7),(o[0]-6,o[1]-14),(o[0]+12,o[1]-12),(o[0]+19,o[1]-3),(o[0]+15,o[1]+11),(q[0]+12,q[1]+4),(q[0]-12,q[1]+4),(o[0]-18,o[1]+9)],'pret',.6,14)
    c.f([(o[0]-12,o[1]-9),(o[0]+14,o[1]-9),(o[0]+13,o[1]+13),(o[0]-11,o[1]+13)],'ardo',-.7,5); c.l([(o[0]+1,o[1]-9),(o[0]+1,o[1]+13)],1.2,'ardo',0)
    c.f([(o[0]-9,o[1]-4),(o[0]+12,o[1]-4),(o[0]+12,o[1]+1),(o[0]-9,o[1]+1)],'ama',.8,2,False)
    for k in range(7): c.l([(o[0]-7+k*2.8,o[1]-3),(o[0]-7+k*2.8,o[1]-(-.4 if k%2 else 0))],1,'coal',0)
    for a in(-8,4): c.f([(o[0]+a,o[1]+5),(o[0]+a+7,o[1]+5),(o[0]+a+7,o[1]+11),(o[0]+a,o[1]+11)],'ardo',-.2,2,False)
    c.l([(q[0]-13,q[1]),(q[0]+13,q[1])],4,'coal',1); c.f([(q[0]-1,q[1]-3),(q[0]+6,q[1]-3),(q[0]+6,q[1]+3),(q[0]-1,q[1]+3)],'au',.5,2,False)
    c.f([(o[0]-14,o[1]-12),(o[0]-9,o[1]-12),(o[0]-9,o[1]-4),(o[0]-14,o[1]-4)],'coal',.8,2,False); c.l([(o[0]-13,o[1]-12),(o[0]-13,o[1]-20)],1.2,'coal',1); c.px(o[0]-11,o[1]-9,'crm',4)
    # cabeca de touro cinza com oculos escuros
    c.f([(hx-8,hy-3),(hx-19,hy-2),(hx-20,hy+4),(hx-9,hy+4)],'ardo',-.4,3); c.l([(hx-17,hy+1),(hx-10,hy+1)],1.2,'ros',2)
    c.f([(hx+6,hy-8),(hx+12,hy-8),(hx+20,hy-11),(hx+22,hy-22),(hx+15,hy-15),(hx+8,hy-13)],'bone',.2,3)
    c.f([(hx-13,hy-5),(hx-5,hy-13),(hx+6,hy-11),(hx+12,hy-1),(hx+18,hy+6),(hx+15,hy+13),(hx+4,hy+14),(hx-10,hy+10)],'ardo',.4,11)
    c.f([(hx+6,hy+4),(hx+14,hy+3),(hx+20,hy+8),(hx+16,hy+14.5),(hx+6,hy+14),(hx+3,hy+9)],'cera',-.6,5); c.flat(c.ell(hx+15.4,hy+7,1.4,1.2),'coal',0); c.flat(c.ell(hx+10.6,hy+7,1.2,1.2),'coal',0); c.l([(hx+11,hy+9),(hx+13,hy+12),(hx+15.6,hy+9)],1.4,'au',4)
    j=P['j']; c.flat(c.ell(hx+10,hy+12.6,4,.8+j*.4),'coal',0)
    c.f([(hx-9,hy-7),(hx-15,hy-9),(hx-22,hy-14),(hx-21,hy-25),(hx-14,hy-17),(hx-4,hy-13)],'bone',.8,4)
    c.f([(hx-8,hy-9),(hx-6,hy-17),(hx+3,hy-18),(hx+9,hy-13),(hx+12,hy-8),(hx+2,hy-8.6)],'pret',1,4); c.l([(hx-7,hy-9),(hx+16,hy-7.4)],2.2,'pret',1); c.e(hx+4,hy-13,2.6,2.6,'au',.7,2)   # quepe
    if i==5: xis(c,hx+2,hy-2); xis(c,hx+10,hy-1.6,2)
    else: c.flat(c.poly([(hx-4,hy-5),(hx+14,hy-4),(hx+13,hy+1),(hx+8,hy+1.4),(hx+6,hy-1.6),(hx+4,hy+1.4),(hx-2,hy+1)],False),'coal',0); c.l([(hx-1,hy-3),(hx+1,hy-1)],1,'coal',5); c.l([(hx+9,hy-3),(hx+11,hy-1)],1,'coal',5); c.l([(hx-10,hy-4),(hx-4,hy-4)],1.2,'coal',0)
    if not tras: c.limb((o[0]+13,o[1]-1),(es[0]-3,es[1]-2),6.4,5,'pret',.3); escudo(c,*es,1,s)
    # braco do cassetete
    om=(o[0]-13,o[1]-5) if not tras else (o[0]+8,o[1]-4); cassetete(c,*mao,P['a']); cot=((om[0]+mao[0])/2-(4 if not tras else 0),(om[1]+mao[1])/2+(2 if not tras else 5)); c.limb(om,cot,7.6,6.4,'pret',.7); c.limb(cot,mao,5.8,4.8,'ardo',.3); c.e(*mao,4.8,4.4,'ardo',.8,3)
    c.l([(om[0]-5,om[1]+4),(om[0]+5,om[1]+5)],1.8,'ama',3)
    return c.out()

# ---------- caveira de plantao: magia que se interrompe ----------
def caveira(i):
    P=[dict(x=50,y=0,l=0,m=(17,2),n=(-16,8),j=0,g=1.0),dict(x=50,y=-2,l=0,m=(17,3),n=(-16,9),j=0,g=1.15),
       dict(x=46,y=-3,l=-4,m=(21,-11),n=(-16,-12),j=2,g=1.8),dict(x=58,y=0,l=7,m=(23,-2),n=(-15,2),j=5,g=1.3),
       dict(x=56,y=2,l=5,m=(20,5),n=(-15,8),j=3,g=.6),dict(x=43,y=1,l=-8,m=(15,8),n=(-17,-2),j=4,g=0)][i]
    c=S(W,H); x,y,l=P['x'],P['y'],P['l']; o=(x+l*.5,50+y); hx,hy=x+2+l,31+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1]); b=(o[0]+P['n'][0],o[1]+P['n'][1]); s=(0,2,-3,8,5,-7)[i]
    # chama das costas da cabeca
    for a,k in((-9,1.0),(-1,1.35),(7,.95)): fogo(c,hx+a,hy-7,k*(1.15 if i in(1,2) else .95),-3-s*.6,'mag')
    # braco de tras: relogio de ponto
    osso(c,(o[0]-8,o[1]),b,2,-1); c.e(b[0]-3,b[1]-4,8,8,'st',.2,3); c.flat(c.ell(b[0]-3,b[1]-4,6,6),'lin',4); c.l([(b[0]-3,b[1]-4),(b[0]-3,b[1]-8.4)],1.2,'coal',0); c.l([(b[0]-3,b[1]-4),(b[0]-3+(2.8 if i%2 else -2.8),b[1]-2.6)],1.2,'crm',2)
    for t in range(4): c.px(*pol(b[0]-3,b[1]-4,t*90,5),'coal',1)
    # jaleco comprido que termina em farrapo e fumaca
    m=c.f([(o[0]-12,o[1]-6),(o[0]+11,o[1]-6),(o[0]+13,o[1]+8),(o[0]+14-s*.3,o[1]+22),(o[0]+15-s*.8,o[1]+36),(o[0]+7-s*.8,o[1]+29),(o[0]+3-s,o[1]+38),(o[0]-3-s,o[1]+30),(o[0]-10-s*1.2,o[1]+37),(o[0]-11-s*.7,o[1]+22),(o[0]-14,o[1]+8)],'pap',.1,12)
    for a in(-8,9): c.l([(o[0]+a,o[1]+8),(o[0]+a*1.1-s*.6,o[1]+28)],1.1,'pap',1,m)
    # peito aberto com costelas
    c.f([(o[0]-4,o[1]-6),(o[0]+9,o[1]-6),(o[0]+7,o[1]+12),(o[0]+3,o[1]+17),(o[0]-2,o[1]+11)],'coal',-.6,4)
    for k in range(4): c.l([(o[0]-3+k*.5,o[1]-2+k*3.6),(o[0]+3,o[1]+k*3.6),(o[0]+8-k*.8,o[1]-2.4+k*3.6)],1.8,'os',4-(k>1))
    c.e(o[0]+3,o[1]+4,2.4+P['g']*.6,2.6+P['g']*.6,'mag',1.4,2)
    c.f([(o[0]-12,o[1]-7),(o[0]-3,o[1]-6),(o[0]+2,o[1]+18),(o[0]-5,o[1]+9)],'pap',.7,3); c.f([(o[0]+12,o[1]-7),(o[0]+8,o[1]-6),(o[0]+3,o[1]+18),(o[0]+10,o[1]+8)],'pap',.3,3)
    c.f([(o[0]-12,o[1]+11),(o[0]-5,o[1]+11),(o[0]-5,o[1]+18),(o[0]-12,o[1]+18)],'pap',-.3,2,False)
    for a,r_ in((-10,'cob'),(-8,'crm'),(-6.4,'coal')): c.l([(o[0]+a,o[1]+8.4),(o[0]+a,o[1]+12)],1.2,r_,2)
    # caveira com fone de atendimento e chifrinhos
    c.f([(hx+5,hy-10),(hx+10,hy-9),(hx+18,hy-15),(hx+17,hy-21),(hx+11,hy-16)],'bone',-.1,3)
    cranio(c,hx,hy,1.0,P['j'],i==5,'mag')
    c.f([(hx-10,hy-7),(hx-5,hy-11),(hx-12,hy-17),(hx-13,hy-24),(hx-18,hy-14)],'bone',.6,3)
    c.l([(hx-9,hy-2),(hx-9,hy-10),(hx-3,hy-14.6),(hx+3,hy-14.4)],2,'coal',2); c.e(hx-9,hy,4,4.8,'coal',1.4,3); c.e(hx-9,hy,2,2.6,'mag',.8,2); c.l([(hx-8,hy+4),(hx-3,hy+10),(hx+4,hy+12+P['j']*.5)],1.4,'coal',2); c.e(hx+5,hy+12+P['j']*.5,2,1.6,'coal',1.6,2)
    # braco da frente e magia
    cot=((o[0]+9+mao[0])/2-1,(o[1]+mao[1])/2+6); c.limb((o[0]+9,o[1]-2),cot,4.8,4.8,'pap',.6); osso(c,cot,mao,1.9)
    for t in(-40,-5,30): c.l([mao,pol(*mao,t+(-60 if i==2 else 0),5)],1.5,'os',4)
    g=P['g']; z=(mao[0]+(6 if i!=2 else 2),mao[1]-(6 if i!=3 else 0)-(5 if i==2 else 0))
    if g:
        c.flat(c.ell(*z,4.2*g,4.2*g),'mag',1); c.flat(c.ell(*z,3.2*g,3.2*g),'mag',3); c.flat(c.ell(z[0]-.6,z[1]-.6,1.7*g,1.7*g),'mag',5)
        for t in range(5): c.px(*pol(*z,t*72+i*25,6*g),'mag',4)
    if i==3:
        for k in range(5): c.e(z[0]+9+k*4.6,z[1]+math.sin(k*1.9)*3,3.4-k*.4,3-k*.35,'mag',1-k*.1,2)
    return c.out()

# ---------- cobrador de metas: o grafico so sobe ----------
def grafico(c,x,y,a,k=1.0):
    """seta de grafico em zigue-zague usada como lanca"""
    n=a+90; e=lambda d,h:pol(*pol(x,y,a,d*k),n,h*k)
    p=[e(-16,2),e(-6,-3),e(2,4),e(12,-5),e(19,2),e(30,-3)]
    c.l(p,5,'crm',0); c.l(p,3.4,'crm',3); c.l([(u-.4,v-.7) for u,v in p],1,'crm',4)
    c.f([e(28,-9),e(42,-2),e(29,6),e(31,-2)],'crm',.8,3,False)
def cobrador(i):
    P=[dict(x=50,y=0,l=0,m=(18,9),a=-62,n=(-12,9),p=(8,-9),j=1),dict(x=50,y=1,l=0,m=(18,10),a=-60,n=(-12,10),p=(8,-9),j=1),
       dict(x=45,y=1,l=-5,m=(18,-4),a=-48,n=(-15,6),p=(11,-10),j=3),dict(x=60,y=4,l=9,m=(21,0),a=-4,n=(-16,2),p=(18,-17),j=5),
       dict(x=58,y=5,l=7,m=(19,9),a=20,n=(-15,6),p=(16,-15),j=3),dict(x=43,y=1,l=-8,m=(15,4),a=-80,n=(-15,1),p=(4,-12),j=4)][i]
    c=S(W,H); x,y,l=P['x'],P['y'],P['l']; q=(x,64+y); o=(x+l*.5,46+y); hx,hy=x+3+l,27+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1]); b=(o[0]+P['n'][0],o[1]+P['n'][1]); s=(0,1,-3,6,4,-6)[i]
    # pernas compridas e finas
    for d,k in((P['p'][0],-1),(P['p'][1],0)): perna(c,(q[0]+(4 if k else -4),q[1]),(q[0]+d,91),4.6,'pret',k+.5,3,'coal')
    # braco de tras com prancheta
    c.limb((o[0]-9,o[1]-3),b,4.4,3.6,'pret',-.3); c.f([(b[0]-11,b[1]-12),(b[0]+4,b[1]-14),(b[0]+7,b[1]+7),(b[0]-8,b[1]+9)],'pelo',.4,3,False); c.f([(b[0]-9,b[1]-9),(b[0]+3,b[1]-11),(b[0]+5,b[1]+4),(b[0]-7,b[1]+6)],'pap',.7,2,False)
    c.l([(b[0]-7,b[1]+3),(b[0]-4,b[1]),(b[0]-1,b[1]+1),(b[0]+2,b[1]-7)],1.3,'crm',2); c.f([(b[0]-5,b[1]-15),(b[0],b[1]-15.6),(b[0]+.4,b[1]-11.6),(b[0]-4.6,b[1]-11)],'st',.8,2,False); c.e(b[0]-1,b[1]+7,3,2.8,'dem',.4,3)
    # paleto curto, colete, corrente do relogio
    m=c.f([(o[0]-14,o[1]-7),(o[0],o[1]-10),(o[0]+13,o[1]-7),(o[0]+12,o[1]+6),(q[0]+9,q[1]+3),(q[0]+3,q[1]+2),(q[0]-8,q[1]+4),(q[0]-15-s*.6,q[1]+16),(q[0]-18-s,q[1]+9),(o[0]-13,o[1]+7)],'pret',.9,11)
    c.f([(o[0]-3,o[1]-9),(o[0]+9,o[1]-9),(o[0]+8,o[1]+9),(q[0]+4,q[1]),(q[0]-1,q[1]),(o[0]-1,o[1]+7)],'ama',-.3,4); c.f([(o[0],o[1]-10),(o[0]+7,o[1]-10),(o[0]+4,o[1]-2)],'lin',.6,2,False); c.f([(o[0]+2.4,o[1]-8),(o[0]+5.6,o[1]-8),(o[0]+6,o[1]),(o[0]+4,o[1]+4),(o[0]+2,o[1])],'crm',.6,2)
    for k in range(3): c.px(o[0]+3,o[1]+7+k*3,'coal',0)
    c.f([(o[0]-4,o[1]-10),(o[0]-9,o[1]-6),(o[0]-2,o[1]+8)],'pret',1.6,2,False); c.f([(o[0]+9,o[1]-10),(o[0]+12,o[1]-6),(o[0]+7,o[1]+8)],'pret',1.2,2,False)
    # cabeca: demonio magro, cabelo lambido, bigodinho
    c.limb((hx-2,hy+10),(o[0]+1,o[1]-8),4,4,'dem',-.8)
    c.f([(hx-9,hy-1),(hx-20,hy-5),(hx-10,hy+5)],'dem',-.2,3)
    c.f([(hx+3,hy-10),(hx+9,hy-10),(hx+13,hy-17),(hx+10,hy-26),(hx+7,hy-17)],'pret',1.2,3)
    c.f([(hx-11,hy-4),(hx-6,hy-13),(hx+4,hy-13.6),(hx+11,hy-8),(hx+12,hy+1),(hx+10,hy+9),(hx+5,hy+16),(hx,hy+13),(hx-8,hy+7)],'dem',.45,10)
    c.f([(hx-12,hy),(hx-12,hy-9),(hx-5,hy-16),(hx+5,hy-15.6),(hx+11,hy-9),(hx+2,hy-10.6),(hx-6,hy-7),(hx-9,hy+2)],'pret',1.1,4); c.l([(hx-8,hy-11),(hx+1,hy-14)],1.2,'pret',5)
    c.f([(hx-8,hy-9),(hx-2,hy-12),(hx-6,hy-18),(hx-5,hy-28),(hx-11,hy-19)],'pret',1.8,3)
    c.f([(hx+11,hy-2),(hx+17,hy+4),(hx+10,hy+5)],'dem',.9,3)
    for a,k in((hx+2,3),(hx+8.6,2.6)):
        if i==5: xis(c,a,hy-1.4)
        else: c.flat(c.ell(a,hy-1,k,2.6),'brs',3); c.flat(c.ell(a+.7,hy-.8,.9,1.6),'coal',0); c.l([(a-3,hy-(5 if a<hx+5 else 3.4)),(a+3,hy-(3.4 if a<hx+5 else 5))],1.5,'pret',0)
    c.l([(hx+3,hy+5.6),(hx+8,hy+5),(hx+12,hy+6)],1.6,'pret',1); j=P['j']; c.flat(c.ell(hx+6,hy+8.4+j*.2,3.6,.9+j*.45),'coal',0); c.l([(hx+3.6,hy+8),(hx+8.6,hy+8)],1.1,'lin',4)
    # lanca de grafico
    grafico(c,*mao,P['a'],1.0 if i!=3 else 1.08)
    cot=((o[0]-2+mao[0])/2,(o[1]+mao[1])/2+6 if i!=2 else (o[1]+mao[1])/2); om=(o[0]+9,o[1]-4); c.limb(om,cot,4.8,4,'pret',1); c.limb(cot,mao,4,3.4,'pret',1.1); c.e(*mao,3.6,3.4,'dem',1,3)
    return c.out()

# ---------- gerente de garras (elite): couraca e tranca ----------
def garra(c,x,y,a,k=1.0,q=.6):
    c.e(x,y,6*k,5.4*k,'cara',q,4)
    for t,w in((-24,30),(-4,35),(16,31)):
        b=pol(x,y,a+t*.9,4*k); m=pol(*b,a+t*.6-4,w*.55*k); p=pol(*b,a+t*.3+7,w*k); n=a+90
        c.f([pol(*b,n,2.6*k),pol(*m,n,3*k),p,pol(*m,n,-1.4*k),pol(*b,n,-2.6*k)],'st',q+.1,3,False); c.l([b,m],1,'st',6)
def gerente(i):
    P=[dict(x=52,y=0,l=0,m=(20,9),a=-28,n=(-19,13),b=122,p=(12,-13),j=0),dict(x=52,y=1,l=0,m=(20,10),a=-25,n=(-19,14),b=120,p=(12,-13),j=0),
       dict(x=48,y=2,l=-5,m=(17,-10),a=-72,n=(-21,5),b=150,p=(14,-14),j=3),dict(x=60,y=4,l=9,m=(23,0),a=8,n=(-20,5),b=165,p=(20,-19),j=6),
       dict(x=58,y=6,l=8,m=(18,13),a=40,n=(-20,8),b=150,p=(19,-18),j=3),dict(x=46,y=2,l=-8,m=(18,-3),a=-60,n=(-20,1),b=170,p=(8,-16),j=4)][i]
    c=S(W,H); x,y,l=P['x'],P['y'],P['l']; q=(x,65+y); o=(x+l*.5,44+y); hx,hy=x+8+l,31+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1]); b=(max(17,o[0]+P['n'][0]),o[1]+P['n'][1]); s=(0,1,-3,6,4,-6)[i]
    # cauda blindada
    p=curva4([(q[0]-8,q[1]+6),(q[0]-22,q[1]+14),(q[0]-32-s*.6,q[1]+11),(q[0]-36-s,q[1]+1)]); n=len(p)
    for k in range(0,n,4): c.e(max(5,p[k][0]),p[k][1],6-4*k/n,5.6-3.6*k/n,'cara',.4 if k%8 else -.3,4)
    # garra de tras
    garra(c,*b,P['b'],.72,-.2); c.limb((o[0]-14,o[1]-3),((o[0]-14+b[0])/2-3,(o[1]+b[1])/2),6.4,5.4,'pret',-.2); c.limb(((o[0]-14+b[0])/2-3,(o[1]+b[1])/2),b,5.2,4.4,'cara',-.3)
    # pernas de bicho
    for d,k in((P['p'][0],-1),(P['p'][1],0)):
        u=(q[0]+(6 if k else -6),q[1]+3); j=((u[0]+q[0]+d)/2+6,(u[1]+84)/2); t=(q[0]+d-2,82); c.limb(u,j,7.6,5.6,'pret',k*.7+.5); c.limb(j,t,5,3.8,'cara',k+.3); c.limb(t,(q[0]+d+1,88),3.8,4,'cara',k+.3)
        for g in(-3,2,7): c.f([(q[0]+d+g-1,86),(q[0]+d+g+3,87),(q[0]+d+g+5.4,91),(q[0]+d+g-1,91)],'bone',k*.5+.4,2,False)
    # casco nas costas
    m=c.f([(o[0]-13,o[1]-16),(o[0]-24,o[1]-8),(o[0]-26,o[1]+7),(q[0]-18,q[1]+6),(q[0]-6,q[1]+2),(o[0]-4,o[1]-10)],'cara',.2,9)
    for k in range(4): c.f([(o[0]-17-k*2.2+(k>2)*2,o[1]-14+k*7),(o[0]-29-k*.8+(k>2)*3,o[1]-17+k*7.4),(o[0]-22-k*1.2+(k>2)*2,o[1]-7+k*7)],'bone',.4,3,False)
    # blazer esticado sobre a couraca do peito
    m=c.f([(o[0]-17,o[1]-8),(o[0]-3,o[1]-14),(o[0]+13,o[1]-11),(o[0]+19,o[1]-2),(o[0]+15,o[1]+10),(q[0]+13,q[1]+5),(q[0]-13,q[1]+7),(o[0]-17,o[1]+8)],'pret',.9,13)
    z=c.f([(o[0]-3,o[1]-12),(o[0]+12,o[1]-11),(o[0]+13,o[1]+7),(q[0]+8,q[1]+1),(q[0]+1,q[1]+1),(o[0]-2,o[1]+8)],'cara',.7,7)
    for k in range(4): c.l([(o[0]-3,o[1]+k*5),(o[0]+5,o[1]+2.4+k*5),(o[0]+13,o[1]+k*5)],1.2,'cara',1,z)
    c.f([(o[0]+3,o[1]-10),(o[0]+8,o[1]-10),(o[0]+9-s*.2,o[1]+5),(o[0]+6-s*.3,o[1]+13),(o[0]+2.4-s*.2,o[1]+5)],'crm',.7,3); c.l([(o[0]+3,o[1]-1),(o[0]+8.4,o[1]+2)],1.3,'ama',3); c.l([(o[0]+3,o[1]+4),(o[0]+8,o[1]+7)],1.3,'ama',3)
    c.f([(o[0]-4,o[1]-13),(o[0]-11,o[1]-7),(o[0]-3,o[1]+12)],'pret',1.8,3,False); c.f([(o[0]+13,o[1]-12),(o[0]+17,o[1]-5),(o[0]+12,o[1]+10)],'pret',1.4,3,False)
    c.l([(q[0]-13,q[1]+3),(q[0]+13,q[1]+2)],3,'coal',1); c.e(q[0]+5,q[1]+2.4,3,2.6,'au',.7,2)
    cracha(c,o[0]-8,o[1]+5,.8)
    # cabeca: louva-a-deus com chifre e oculos de grau
    c.limb((hx-5,hy+8),(o[0]+2,o[1]-9),6,6.4,'cara',-.7)
    c.f([(hx+4,hy-9),(hx+10,hy-8),(hx+22,hy-14),(hx+25,hy-24),(hx+15,hy-17)],'bone',0,3)
    c.f([(hx-14,hy-3),(hx-9,hy-13),(hx+3,hy-14),(hx+12,hy-7),(hx+18,hy+3),(hx+15,hy+11),(hx+5,hy+14),(hx-7,hy+10)],'cara',.6,11)
    c.f([(hx-9,hy-8),(hx-3,hy-12),(hx-7,hy-18),(hx-3,hy-27),(hx-14,hy-22),(hx-15,hy-12)],'bone',.7,4)
    c.f([(hx-2,hy-14),(hx+1,hy-21),(hx+6,hy-13)],'cara',1.2,3,False)
    j=P['j']; c.flat(c.poly([(hx+1,hy+7),(hx+16,hy+5),(hx+14,hy+9+j*.7),(hx+4,hy+10+j*.8)],False),'coal',0)
    for t in range(5): c.f([(hx+2+t*3,hy+6.8-t*.3),(hx+4.4+t*3,hy+6.6-t*.3),(hx+3.2+t*3,hy+9.6)],'os',1,1,False)
    for a,k in((hx+1,4.4),(hx+11,3.8)):
        if i==5: xis(c,a,hy-2,2.6)
        else: c.flat(c.ell(a,hy-2,k,3.8),'au',3); c.flat(c.ell(a,hy-2,k-1.1,2.8),'brs',3 if i not in(2,3) else 4); c.l([(a,hy-4.4),(a+.4,hy+.4)],1.5,'coal',0); c.l([(a-k,hy-(7.6 if a<hx+6 else 5.6)),(a+k,hy-(5.4 if a<hx+6 else 7.4))],2,'cara',0)
    c.l([(hx-10,hy-3),(hx-3,hy-2.4)],1.2,'au',2)
    # garra da frente
    garra(c,*mao,P['a'],1.0,.7); om=(o[0]+(13 if i!=2 else -9),o[1]-4); cot=((om[0]+mao[0])/2+(-1),(om[1]+mao[1])/2+(6 if i!=2 else 0)); c.limb(om,cot,7.4,6.4,'pret',1.1); c.limb(cot,mao,6,5,'cara',.7); c.e(*mao,5.4,5,'cara',.9,4)
    c.l([(cot[0]-4,cot[1]-3),(cot[0]+3,cot[1]+5)],2,'lin',3)
    z=c.e(o[0]-14,o[1]-8,8,6.6,'pret',1.4,7)
    return c.out()

INIMIGOS={'estagiario_do_inferno':estagiario,'minotauro_da_seguranca':minotauro,'caveira_de_plantao':caveira,'cobrador_de_metas':cobrador,'gerente_de_garras':gerente}
# o fogo do chao pega no paleto: mesma pose, escama em brasa
INIMIGOS['gerente_quente']=com({'cara':hexs('3a1018 7a2420 b8462a e4743a ffab5c ffe2a4')},gerente)
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True)
    for nome,f in INIMIGOS.items():
        b=Image.new('RGBA',(W*6,H)); [b.paste(f(i),(i*W,0)) for i in range(6)]; b.save(f'{saida}/{nome}.png')
