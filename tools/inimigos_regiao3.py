"""Inimigos da regiao 3 (Deserto de Oleo Negro) em 128x96 (pe em y=91), virados para a direita.
Folha de batalha 768x96: 2 quadros de guarda, 3 de ataque, 1 de dano.
Uso: python3 tools/inimigos_regiao3.py [pasta de saida]"""
import os, sys, math
from inimigos_regiao2 import *
R.update({
 'bet':hexs('08080f 14141f 25253a 3d3f5e 6d7096 c4c8ea'),
 'gra':hexs('2a120e 5a2a1c 8f4a2c c0703e e2a066 f8d6a4'),
 'boi':hexs('24120e 4a2618 74402a 9f6242 c88e64 ecc198'),
 'bra':hexs('3a0a10 7a1418 b8281c e4522a ff8a44 ffc68a'),
 'fer':hexs('2a1410 5c2c1c 94502c c47c44 e4ac70 f8dcae'),
 'lat':hexs('14283a 1f4a64 2f7690 56a4b4 94d0d2 d4f4ee'),
 'cor':hexs('3a1a22 6e3038 a85450 d8887a f2bca4 ffe8d4'),
 'faro':hexs('6a4a18 c08c2c f8d050 fff09a fffbe0 ffffff'),
})
def pingo(c,x,y,h,w=2.0,r='bet'):
    """fio de oleo que escorre e termina em gota"""
    c.l([(x,y),(x,y+h)],w,r,1); c.e(x,y+h,w*.9,w*1.2,r,.6,2); c.px(x-.5,y+h-1,r,5)
def poca(c,x,w,y=90,r='bet'):
    m=c.f([(x-w,y),(x-w*.6,y-3),(x+w*.1,y-3.8),(x+w*.7,y-2.6),(x+w,y),(x+w*.6,y+1.8),(x-w*.6,y+1.8)],r,.1,3); c.l([(x-w*.5,y-1.6),(x-w*.1,y-2)],1,r,5,m); return m
def pneu(c,x,y,k,a=0):
    m=c.e(x,y,k,k,'coal',.6,5); c.flat(c.ell(x,y,k*.56,k*.56),'coal',0); c.e(x,y,k*.5,k*.5,'st',.2,4); c.e(x,y,k*.18,k*.18,'st',-1.4,2)
    for t in range(12):
        p=pol(x,y,a+t*30,k*.86); c.l([p,pol(x,y,a+t*30+7,k*1.02)],1.4,'coal',0,m)
    for t in range(5): c.px(*pol(x,y,a+t*72,k*.34),'st',0)
def pata(c,a,j,p,r='bet',q=0,w=2.2):
    c.limb(a,j,w,w*.8,r,q); c.limb(j,p,w*.8,w*.45,r,q); c.px(p[0]+1,p[1],r,4)

# ---------- besouro de betume ----------
def besouro(i):
    P=[dict(x=54,y=0,a=0,h=(0,0),o=0),dict(x=54,y=1,a=0,h=(0,1),o=0),dict(x=46,y=4,a=-7,h=(-3,2),o=0),
       dict(x=68,y=-9,a=-14,h=(3,-1),o=1),dict(x=70,y=4,a=9,h=(3,3),o=0),dict(x=46,y=-2,a=-16,h=(-3,-3),o=0)][i]
    c=S(W,H); x,y=P['x'],70+P['y']; an=math.radians(P['a']); g=91-(7 if i==3 else 0)
    rt=lambda a,b:(x+a*math.cos(an)-b*math.sin(an),y+a*math.sin(an)+b*math.cos(an)); f=lambda *p:[rt(*q) for q in p]
    s=(0,0,3,-6,4,5)[i]
    for a,b in((-15,-24),(-1,-3),(13,19)): pata(c,rt(a,8),(rt(a,8)[0]+(b-a)*.6,y+13),(x+b+s+3,g),'bet',-.6)
    if P['o']:   # asas abertas no salto
        c.f(f((-2,-18),(-16,-40),(-34,-46),(-38,-36),(-22,-18)),'fan2',-.2,3); c.f(f((-6,-14),(-30,-34),(-48,-30),(-48,-18),(-24,-8)),'fan2',.6,3)
    # barriga e placas
    c.f(f((-24,4),(-20,12),(0,15),(18,12),(23,3)),'fer',-.4,5)
    for a in(-14,-5,4,13): c.l(f((a,8),(a+1.5,14)),1,'fer',0)
    # casco de piche: lombo alto como capo de carro
    m=c.f(f((-29,6),(-30,-4),(-23,-17),(-8,-24),(8,-23),(19,-14),(22,2),(14,6),(-10,8)),'bet',.35,11)
    c.l(f((-28,1),(-8,3),(20,1)),1.4,'bet',1,m); c.l(f((-3,-24),(-4,-10),(-2,4)),1.3,'bet',0,m)
    c.flat(c.poly(f((-20,-14),(-11,-20),(-8,-19),(-17,-11)))&m,'bet',5); c.flat(c.ell(*rt(6,-18),3,1.6,an)&m,'bet',5)
    # faixa de perigo na borda
    for k in range(9): 
        a=-27+k*5.4; c.flat(c.poly(f((a,3),(a+2.8,3),(a+4.6,7.5),(a+1.8,7.5)),False)&m,'ama',4 if k%1==0 else 3)
    for a,h in((-22,7),(-12,5),(8,8)): pingo(c,*rt(a,6),h+(i%2),1.8)
    # cabeca com farois e para-choque
    hx,hy=rt(27,1); hx+=P['h'][0]; hy+=P['h'][1]
    c.f([(hx-8,hy-8),(hx+3,hy-9),(hx+10,hy-3),(hx+9,hy+7),(hx-3,hy+9),(hx-9,hy+5)],'bet',.6,6)
    for a,b,k in((hx+1,hy-5,3.2),(hx+8,hy-4,2.6)):
        c.e(a,b,k+1.2,k+1.2,'st',.4,2)
        if i==5: c.l([(a-2,b-2),(a+2,b+2)],1.2,'coal',0); c.l([(a+2,b-2),(a-2,b+2)],1.2,'coal',0)
        else: c.flat(c.ell(a,b,k,k),'faro',3); c.flat(c.ell(a-.6,b-.8,k*.5,k*.5),'faro',5)
    c.f([(hx-3,hy+4),(hx+12,hy+3),(hx+14,hy+6),(hx+11,hy+8.5),(hx-3,hy+8)],'st',.6,3)
    for d in(-1,1): c.l([(hx-2+d*2,hy-9),(hx+3+d*4,hy-17),(hx+9+d*5,hy-19+s*.4)],1.3,'bet',3)
    return c.out()

# ---------- minhoca de graxa ----------
def corpo_anel(c,pts,w0,w1,r,passo=1,q=0):
    """tubo de aneis: cada gomo cobre o anterior"""
    p=curva4(pts); n=len(p)
    for k in range(0,n,passo):
        t=k/(n-1); w=w0+(w1-w0)*t; c.e(*p[k],w,w*.96,r,q+(.35 if (k//passo)%2 else -.25),max(3,w*.7))
    return p
def minhoca(i):
    P=[dict(p=[(40,88),(37,68),(47,52),(63,46)],b=2,o=0),dict(p=[(40,88),(36,69),(46,54),(62,49)],b=3,o=0),
       dict(p=[(38,88),(34,70),(31,53),(43,42)],b=5,o=0),dict(p=[(42,88),(48,70),(64,60),(84,58)],b=9,o=1),
       dict(p=[(42,88),(47,72),(62,66),(80,69)],b=4,o=2),dict(p=[(39,88),(31,72),(33,54),(46,44)],b=6,o=0)][i]
    c=S(W,H); poca(c,41,27,89)
    # ponta do rabo saindo da poca
    corpo_anel(c,[(20,90),(15,82),(17,75),(12,70+(i%2)*2)],6,2.4,'gra',3,-.6)
    p=corpo_anel(c,P['p'],14,11.5,'gra',4); (hx,hy),(qx,qy)=p[-1],p[-6]
    a=math.atan2(hy-qy,hx-qx); u=lambda d,e:(hx+math.cos(a)*d-math.sin(a)*e,hy+math.sin(a)*d+math.cos(a)*e)
    # graxa por cima do lombo
    for k in(5,12,18): 
        if k<len(p)-3: q=p[k]; m=c.f([(q[0]-13,q[1]-5),(q[0]-6,q[1]-12),(q[0]+3,q[1]-11),(q[0]+2,q[1]-5),(q[0]-3,q[1]+1),(q[0]-6,q[1]-4),(q[0]-10,q[1]+4)],'bet',.3,4)
    # cabeca e boca redonda cheia de dente
    b=P['b']; c.f([u(-9,-12),u(2,-13),u(9,-8),u(11,1),u(8,10),u(-2,12),u(-9,9)],'gra',.5,9)
    if i!=5: 
        c.flat(c.ell(*u(6,2),3.4+b*.35,3+b*.62,a),'crm',0); c.e(*u(6.5,3+b*.2),1.6+b*.15,1.2+b*.25,'ros',0,2)
        for t in range(8):
            z=math.radians(t*45); e=(3.4+b*.35,3+b*.62); k=u(6+math.cos(z)*e[0],2+math.sin(z)*e[1]); l=u(6+math.cos(z)*e[0]*.45,2+math.sin(z)*e[1]*.5); c.l([k,l],1.5,'bone',4)
    else: c.l([u(4,6),u(7,3),u(10,6)],1.6,'crm',0)
    ey=[u(0,-9),u(7,-7)]
    for e in ey:
        if i==5: c.l([(e[0]-2,e[1]-2),(e[0]+2,e[1]+2)],1.2,'coal',0); c.l([(e[0]+2,e[1]-2),(e[0]-2,e[1]+2)],1.2,'coal',0)
        else: c.e(*e,2.9,2.9,'lin',1,2); c.flat(c.ell(e[0]+.9,e[1]+.4,1.3,1.5),'coal',0)
    # funil virado na cabeca, de chapeu
    c.f([u(-13,-11),u(-1,-14),u(-3,-21),u(-8,-20)],'st',.6,4); c.f([u(-7,-20),u(-3.4,-21),u(-4,-29),u(-6.5,-28.6)],'st',.9,2,False)
    for d,h in((2,5),(7,8)): pingo(c,*u(d,11),h,1.7)
    if P['o']:   # cuspe de graxa
        s=(0,12,27)[P['o']]
        for a2,b2,k in((0,0,4.6),(8,-3,3.2),(13,3,2.2),(-6,4,2.4)): z=u(14+s*.35+a2,2+b2); c.e(*z,k,k*.9,'bet',.8,3); c.px(z[0]-1,z[1]-1,'bet',5)
    return c.out()

# ---------- boi de carga ----------
def barril(c,x,y,a,k=1.0):
    n=a+90; e=lambda d,l:pol(*pol(x,y,a,d*k),n,l*k)
    m=c.f([e(-15,-9),e(-8,-11),e(8,-11),e(15,-9),e(15,9),e(8,11),e(-8,11),e(-15,9)],'crm',.2,9)
    for d in(-9,0,9): c.l([e(d,-11),e(d,11)],1.8,'crm',1,m)
    c.f([e(-5,-6),e(5,-6),e(5,6),e(-5,6)],'ama',.6,3,False); g=e(0,0); c.f([(g[0],g[1]-4*k),(g[0]+2.8*k,g[1]+1*k),(g[0],g[1]+3.4*k),(g[0]-2.8*k,g[1]+1*k)],'coal',0,2); return e
def boi(i):
    P=[dict(x=48,y=0,l=0,b=(-6,-17,-18),p=(9,-10),h=0),dict(x=48,y=1,l=0,b=(-6,-16,-17),p=(9,-10),h=1),
       dict(x=43,y=3,l=-5,b=(-9,-29,-35),p=(12,-11),h=2),dict(x=58,y=2,l=7,b=(17,-27,20),p=(17,-15),h=0),
       dict(x=60,y=7,l=9,b=(33,12,68),p=(16,-15),h=4),dict(x=42,y=2,l=-8,b=(-12,-14,-40),p=(5,-13),h=-2)][i]
    c=S(W,H); x,y=P['x'],P['y']; l=P['l']; q=(x,68+y); o=(x+3+l*.6,45+y); hx,hy=x+19+l,37+y+P['h']
    bx,by,ba=o[0]+P['b'][0],o[1]+P['b'][1],P['b'][2]
    # rabo e pernas com casco
    c.l(curva4([(q[0]-9,q[1]),(q[0]-18,q[1]+4),(q[0]-20,q[1]+13),(q[0]-24,q[1]+16)]),1.6,'boi',2); c.e(q[0]-24,q[1]+17,2.6,3,'coal',.6,2)
    for d,k in((P['p'][0],-1.1),(P['p'][1],0)):
        s=(q[0]+(4 if k else -4),q[1]+3); j=((s[0]+q[0]+d)/2+3,(s[1]+88)/2); c.limb(s,j,6,4.4,'jean',k); c.limb(j,(q[0]+d,87),4.2,3.4,'boi',k)
        c.f([(q[0]+d-4,91),(q[0]+d-3.5,86),(q[0]+d+4,86),(q[0]+d+7,91)],'coal',k*.4+1,3)
    # braco de tras
    if i!=5: m2=(bx-6,by+4) if i in(2,3) else (bx+6,by+8); m2=m2 if i!=4 else (bx-10,by-8); c.limb((o[0]+7,o[1]),((o[0]+m2[0])/2+7,(o[1]+m2[1])/2),5.4,4.4,'boi',-1.1); c.limb(((o[0]+m2[0])/2+7,(o[1]+m2[1])/2),m2,4.4,3.8,'boi',-1.1)
    # tronco largo, colete refletivo
    m=c.f([(q[0]-10,q[1]+4),(q[0]-13,q[1]-8),(o[0]-18,o[1]-1),(o[0]-13,o[1]-10),(o[0]+2,o[1]-12),(o[0]+14,o[1]-6),(o[0]+14,o[1]+7),(q[0]+10,q[1]+4)],'boi',.2,12)
    c.shift(c.ell(o[0]+4,o[1]+13,7,8)&m,1,m)
    v=c.f([(o[0]-17,o[1]-4),(o[0]-9,o[1]-11),(o[0]-2,o[1]-10),(o[0]-1,q[1]+1),(q[0]-11,q[1]+2),(q[0]-13,q[1]-8)],'mol',.6,8)
    v|=c.f([(o[0]+9,o[1]-9),(o[0]+15,o[1]-5),(o[0]+14,o[1]+8),(q[0]+10,q[1]+1),(q[0]+7,q[1]+1)],'mol',.2,4)
    c.l([(o[0]-18,o[1]+9),(o[0]-1,o[1]+11)],3.2,'ama',5,v); c.l([(o[0]+7,o[1]+10),(o[0]+16,o[1]+7)],3.2,'ama',5,v)
    c.f([(q[0]-11,q[1]),(q[0]+10,q[1]),(q[0]+12,q[1]+9),(q[0]+1,q[1]+7),(q[0]-13,q[1]+9)],'jean',.1,5); c.l([(q[0]-11,q[1]+1),(q[0]+10,q[1]+1)],2.4,'lea',3)
    if i in(0,1,2,5): barril(c,bx,by,ba,.98)
    # cabeca de boi: focinho, argola, chifres, capacete
    for a,b in((-1,1),):
        c.f([(hx-6,hy-7),(hx-14,hy-9),(hx-17,hy-5),(hx-9,hy-2)],'boi',-.4,3)
    c.f([(hx-9,hy-6),(hx-2,hy-11),(hx+6,hy-8),(hx+13,hy+1),(hx+16,hy+7),(hx+12,hy+12),(hx+3,hy+11),(hx-7,hy+6)],'boi',.5,9)
    c.f([(hx+7,hy+3),(hx+14,hy+2),(hx+18,hy+7),(hx+14,hy+13),(hx+6,hy+12),(hx+4,hy+8)],'gra',1.5,5); c.px(hx+13,hy+6,'coal',0); c.px(hx+14,hy+6,'coal',0); c.px(hx+9,hy+6,'coal',0)
    c.l([(hx+6,hy+10.5),(hx+13,hy+11)] if i!=4 else [(hx+6,hy+10),(hx+13,hy+10)],1.2 if i!=4 else 2.6,'crm',0)
    for t in range(9): z=pol(hx+13.5,hy+11,20+t*20,3.4); c.px(*z,'au',4)
    if i==5: c.l([(hx-1,hy-4),(hx+4,hy-1),(hx-1,hy+1)],1.4,'coal',0)
    else: c.flat(c.poly([(hx-1,hy-4),(hx+7,hy-2),(hx+6,hy+2),(hx,hy+1)],False),'lin',4); c.flat(c.ell(hx+4,hy-.4,1.5,1.8),'crm',2); c.l([(hx-2,hy-5),(hx+8,hy-2.4)],1.6,'boi',0)
    ca=c.f([(hx-12,hy-5),(hx-10,hy-14),(hx-2,hy-18),(hx+6,hy-15),(hx+9,hy-6),(hx-2,hy-8)],'ama',.4,7); c.f([(hx-13,hy-6),(hx-2,hy-9.5),(hx+13,hy-7),(hx+12,hy-4.6),(hx-2,hy-6.5),(hx-12,hy-3.6)],'ama',-.5,3); c.l([(hx-2,hy-18),(hx-1,hy-9)],1.5,'ama',5,ca)
    for d,k in((-7,0),(6,-.7)):
        c.f([(hx+d-2.4,hy-11),(hx+d+2.4,hy-12),(hx+d+(7 if d>0 else -3),hy-18),(hx+d+(9 if d>0 else -1),hy-26),(hx+d+(3 if d>0 else -8),hy-20)],'bone',.6+k,3)
    # braco da frente segura o barril
    if i in(3,4): barril(c,bx,by,ba,.98)
    mao={0:(bx-2,by+10),1:(bx-2,by+10),2:(bx+8,by+9),3:(bx-9,by+8),4:(bx-6,by-9),5:(o[0]+12,o[1]-3)}[i]
    cot=((o[0]-11+mao[0])/2-(7 if i<3 else 1),(o[1]+mao[1])/2+(9 if i<3 else 6)); c.limb((o[0]-11,o[1]),cot,6.6,5.2,'boi',.3); c.limb(cot,mao,5,4.2,'boi',.4); c.e(*mao,4.6,4.2,'lea',1.2,3)
    return c.out()

# ---------- diabrete da brasa ----------
def chama(c,x,y,k,s=0):
    for a,r,l in((1,'fire',1),(.68,'fire',2.4),(.36,'fire',4)):
        c.f([(x-5*k*a,y),(x-6*k*a+s*.2,y-6*k*a),(x-2.5*k*a+s*.5,y-10*k*a),(x-1*k*a+s,y-17*k*a),(x+2.5*k*a+s*.5,y-10*k*a),(x+4*k*a+s*.7,y-13*k*a),(x+5.6*k*a+s*.2,y-5*k*a),(x+4*k*a,y)],r,l-2,2)
def fosforo(c,x,y,a,aceso,s=0):
    barra(c,x,y,a,-12,27,1.8,1.7,'fx',.7); p=pol(x,y,a,30)
    if aceso: chama(c,p[0],p[1]+5,aceso,s)
    c.e(*p,4.2,3.6,'crm',.7,3,math.radians(a))
def diabrete(i):
    P=[dict(x=52,y=0,l=0,m=(14,7),a=-68,p=(6,-7),f=.8,j=1,s=-3),dict(x=52,y=-2,l=0,m=(14,8),a=-66,p=(6,-7),f=.95,j=1,s=2),
       dict(x=45,y=3,l=-4,m=(-7,-4),a=-128,p=(9,-9),f=1.0,j=2,s=4),dict(x=66,y=-8,l=6,m=(17,-1),a=-14,p=(-5,-17),f=1.4,j=4,s=-9),
       dict(x=64,y=4,l=6,m=(17,8),a=30,p=(13,-13),f=1.25,j=3,s=-6),dict(x=45,y=0,l=-7,m=(12,-3),a=-95,p=(4,-10),f=.35,j=3,s=6)][i]
    c=S(W,H); x,y=P['x'],P['y']; l=P['l']; g=91-(9 if i==3 else 0); q=(x,72+y); o=(x+l*.5,58+y); hx,hy=x+3+l,43+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1])
    # rabo de ponta e asinhas
    t=curva4([(q[0]-5,q[1]+3),(q[0]-15,q[1]+7),(q[0]-23,q[1]),(q[0]-21,q[1]-12+P['s'])]); c.l(t,2,'bra',2); e=t[-1]; c.f([(e[0]-4.5,e[1]+1),(e[0]+.5,e[1]-8),(e[0]+5,e[1]+1),(e[0],e[1]-1)],'bra',.6,2)
    d=(0,3,-3,-9,2,5)[i]; c.f([(o[0]-5,o[1]),(o[0]-17,o[1]-13+d),(o[0]-26,o[1]-9+d),(o[0]-22,o[1]-4+d),(o[0]-23,o[1]+2+d*.6),(o[0]-16,o[1]+1),(o[0]-15,o[1]+6),(o[0]-7,o[1]+6)],'crm',-.3,4)
    # bracos/pernas
    c.limb((o[0]+5,o[1]+1),(o[0]+12,o[1]+7),2.9,2.4,'bra',-1); c.limb((o[0]+12,o[1]+7),(mao[0]+(2 if i!=2 else 18),mao[1]+(5 if i!=2 else 9)),2.4,2.1,'bra',-1)
    for dd,k in((P['p'][0],-1.1),(P['p'][1],0)):
        s=(q[0]+(2.5 if k else -3),q[1]+2); j=((s[0]+q[0]+dd)/2+3,(s[1]+g)/2); c.limb(s,j,3.7,2.8,'bra',k); c.limb(j,(q[0]+dd,g-3),2.7,2,'bra',k); c.f([(q[0]+dd-3,g),(q[0]+dd-2.5,g-4),(q[0]+dd+3,g-4),(q[0]+dd+6.5,g)],'coal',k*.4+1,2)
    m=c.f([(o[0]-7,o[1]-3),(o[0]+6,o[1]-3),(o[0]+7,o[1]+6),(q[0]+6,q[1]+4),(q[0]-7,q[1]+4),(o[0]-8,o[1]+6)],'bra',.2,7); c.shift(c.ell(o[0]+2.5,q[1]-3,4,5.5)&m,2,m)
    # macacao de frentista rasgado
    c.f([(q[0]-8,q[1]-2),(q[0]+7,q[1]-2),(q[0]+8,q[1]+6),(q[0]+3,q[1]+4),(q[0],q[1]+7),(q[0]-4,q[1]+4),(q[0]-9,q[1]+7)],'esc',.3,4); c.l([(o[0]-5,o[1]-3),(q[0]-4,q[1]-1)],2.2,'esc',3); c.px(q[0]-4,q[1]-2,'au',4)
    # cabeca grande, chifres, cabelo de fogo
    chama(c,hx-2,hy-8,1.05+(.12 if i==1 else 0),P['s'])
    h=c.f([(hx-13,hy-1),(hx-10,hy-10),(hx,hy-13),(hx+10,hy-9),(hx+13,hy),(hx+10,hy+8),(hx+2,hy+12),(hx-8,hy+8)],'bra',.45,10)
    c.f([(hx-10,hy-2),(hx-20,hy-8),(hx-17,hy+2),(hx-9,hy+4)],'bra',.1,3)
    for a in(-7,7): c.f([(hx+a-2.5,hy-9),(hx+a+2.5,hy-10),(hx+a+(4 if a>0 else -3),hy-18)],'bone',.4,2)
    for a,b in((hx+1,3.2),(hx+9,2.7)):
        if i==5: c.l([(a-2.4,hy-3),(a+2,hy-.8),(a-2.4,hy+1.4)],1.3,'coal',0)
        else: c.flat(c.ell(a,hy-1.4,b,3.4),'faro',3); c.flat(c.ell(a+.8,hy-1,1.1,2),'coal',0); c.l([(a-3.4,hy-5.6+(1.6 if a<hx+5 else 2)),(a+3,hy-4.4+(1 if a<hx+5 else -1.4))],1.4,'bra',0)
    j=P['j']; b=c.poly([(hx-3,hy+4),(hx+11,hy+3),(hx+8,hy+6+j),(hx+1,hy+6.5+j)],False); c.flat(b,'crm',0)
    for t in range(5): c.px(hx-1+t*2.6,hy+4.6,'bone',4); c.px(hx-1+t*2.6,hy+5.4,'bone',4) if t%2 else None
    fosforo(c,*mao,P['a'],P['f'],P['s'])
    cot=((o[0]-5+mao[0])/2-2,(o[1]+mao[1])/2+4); c.limb((o[0]-5,o[1]+1),cot,3.2,2.7,'bra',.2); c.limb(cot,mao,2.7,2.3,'bra',.4); c.e(*mao,3.2,3,'bra',.9,3)
    return c.out()

# ---------- escaravelho blindado ----------
def blindado(i):
    P=[dict(x=51,y=0,a=0,m=1,p=(0,0)),dict(x=51,y=1,a=0,m=2,p=(0,0)),dict(x=48,y=3,a=5,m=7,p=(-3,0)),
       dict(x=55,y=-1,a=-11,m=10,p=(5,-3)),dict(x=57,y=3,a=5,m=-1,p=(6,0)),dict(x=48,y=0,a=-8,m=6,p=(-2,0))][i]
    c=S(W,H); x,y=P['x'],62+P['y']; an=math.radians(P['a']); rt=lambda a,b:(x+a*math.cos(an)-b*math.sin(an),y+a*math.sin(an)+b*math.cos(an)); f=lambda *p:[rt(*q) for q in p]
    s=P['p'][0]
    for a,b in((-17,-31),(-3,-7),(12,19)): pata(c,rt(a,12),(rt(a,12)[0]+(b-a)*.7-2,y+15),(x+b+4+s*.6,91),'fer',-1.2,3.2)
    c.f(f((-30,8),(-24,19),(0,23),(20,19),(26,8)),'fer',-.6,6)
    for a in(-18,-8,2,12): c.l(f((a,13),(a+2,21)),1.2,'fer',0)
    # casco de tambor cortado e placas parafusadas
    m=c.f(f((-36,11),(-38,-3),(-30,-22),(-12,-33),(8,-32),(22,-21),(27,-2),(22,10),(-6,14)),'lat',.2,15)
    for k,(a,b) in enumerate(((-24,-24),(-8,-31),(8,-29))): c.l(f((a-9,12),(a-6,-6),(a,b)),2,'lat',1,m); c.l(f((a-7,12),(a-4,-6),(a+2,b)),1,'lat',4,m)
    pl=c.f(f((-32,-2),(-17,-6),(-15,9),(-34,9)),'fer',.5,5,False); pl|=c.f(f((-3,-24),(12,-22),(11,-9),(-4,-10)),'fer',.8,5,False); pl|=c.f(f((8,-4),(24,-6),(22,9),(7,10)),'fer',.2,5,False)
    for a,b in((-29,1),(-19,-2),(-18,6),(-31,6),(-1,-21),(9,-19),(8,-12),(-1,-13),(11,-1),(20,-2),(19,6),(10,7)): c.e(*rt(a,b),1.3,1.3,'st',1,1)
    g=rt(-18,-15); c.f([(g[0],g[1]-6),(g[0]+5,g[1]+4),(g[0]-5,g[1]+4)],'ama',.8,3,False); c.l([(g[0],g[1]-2),(g[0],g[1]+1)],1.4,'coal',0); c.px(g[0],g[1]+3,'coal',0)
    for a,h in((-26,6),(-10,9),(5,5)): pingo(c,*rt(a,13),h,2)
    # escapamento no lombo
    e=rt(-31,-16); c.limb(e,(e[0]-7,e[1]-9),3,2.6,'st',-.4); c.e(e[0]-7,e[1]-10,3.2,2,'coal',0,2,.6)
    for k in range(3 if i in(2,3,4) else 1): c.e(e[0]-7+k*1.5,e[1]-14-k*5,3+k*.6,2.6+k*.6,'st',1.2-k*.5,3)
    # cabeca com viseira de solda e tenazes
    hx,hy=rt(31,3); c.f([(hx-10,hy-11),(hx+3,hy-12),(hx+11,hy-3),(hx+10,hy+9),(hx-3,hy+12),(hx-11,hy+7)],'lat',.5,8)
    c.f([(hx-3,hy-7),(hx+11,hy-5),(hx+12,hy+1),(hx-3,hy)],'coal',.5,3,False)
    if i==5: c.l([(hx,hy-5),(hx+4,hy-1)],1.3,'crm',4); c.l([(hx+4,hy-5),(hx,hy-1)],1.3,'crm',4)
    else: c.l([(hx,hy-3.6),(hx+9,hy-2.4)],2.2,'fire',2); c.l([(hx+2,hy-3.4),(hx+7,hy-2.8)],1,'fire',4)
    k=P['m']
    for z,q in((-1,-.9),(1,.5)):   # nascem na cabeca e abrem girando
        g=math.radians(z*(6+k*2.6)+4); T=lambda d,e:(hx+5+d*math.cos(g)-e*z*math.sin(g),hy+5+z*2+d*math.sin(g)+e*z*math.cos(g))
        c.f([T(-3,-3),T(9,3.5),T(20,2.5),T(28,-5),T(19,-2.2),T(9,-2.6),T(-3,-3.5)],'st',q,4)
    for d in(-1,1): c.l([(hx-2+d*2,hy-12),(hx+4+d*4,hy-20),(hx+12+d*4,hy-20-k*.3)],1.4,'fer',3)
    return c.out()

# ---------- verme da refinaria (chefe) ----------
def verme(i):
    P=[dict(p=[(40,92),(27,72),(33,45),(52,30),(72,34)],b=5,s=0),dict(p=[(40,92),(26,73),(32,47),(51,32),(71,37)],b=6,s=1),
       dict(p=[(41,92),(30,76),(29,55),(39,38),(57,35)],b=10,s=-2),dict(p=[(42,92),(33,72),(46,50),(68,46),(88,53)],b=15,s=4),
       dict(p=[(42,92),(34,75),(47,60),(68,60),(86,68)],b=8,s=3),dict(p=[(41,92),(29,76),(29,53),(41,36),(58,32)],b=9,s=-4)][i]
    c=S(W,H); poca(c,48,46,90)
    corpo_anel(c,[(92,92),(97,80),(107,77),(113,84+(i%2)*2),(117,92)],8,5,'cor',4,-.8)   # volta do corpo saindo mais longe
    c.erase(c.poly([(80,92.6),(128,92.6),(128,96),(80,96)],False)); poca(c,104,18,90)
    p=corpo_anel(c,P['p'],22,18,'cor',4); n=len(p)
    # aneis de cano presos no corpo
    for k in(7,17,25):
        if k<n-6:
            q,r2=p[k],p[k+1]; a=math.atan2(r2[1]-q[1],r2[0]-q[0])+math.pi/2; w=20.5-k*.1; A=(q[0]+math.cos(a)*w,q[1]+math.sin(a)*w); B=(q[0]-math.cos(a)*w,q[1]-math.sin(a)*w); M=(q[0]-math.sin(a)*-5,q[1]+math.cos(a)*-5)
            c.limb(A,M,2.9,2.9,'st',-.7); c.limb(M,B,2.9,2.9,'st',-.7)
            for z in(A,M,B): barra(c,*z,math.degrees(a),-1.8,1.8,4.4,4.4,'fer',.2)
    # registro de valvula no lombo
    v=p[14]; vx,vy=max(10,v[0]-19),v[1]-3; c.limb(v,(vx,vy),2.4,2.2,'st',0)
    for t in range(4): c.l([(vx,vy),pol(vx,vy,45+t*90+P['s']*9,7.5)],2,'crm',2)
    for t in range(16): c.e(*pol(vx,vy,t*22.5,7.8),1.5,1.5,'crm',.6,1)
    c.e(vx,vy,2.2,2.2,'st',1,2)
    for k,h in((9,9),(20,12)): 
        if k<n: pingo(c,p[k][0]+8,p[k][1]+15,h+P['s']*.5,2.4)
    # cabeca: boca redonda com tres voltas de dente
    (hx,hy),(qx,qy)=p[-1],p[-7]; a=math.atan2(hy-qy,hx-qx)*.75; u=lambda d,e:(hx+math.cos(a)*d-math.sin(a)*e,hy+math.sin(a)*d+math.cos(a)*e)
    c.f([u(-14,-20),u(3,-21),u(13,-14),u(17,0),u(13,14),u(2,20),u(-14,17)],'cor',.6,14)
    for d in(-10,-4): c.l([u(d,-20),u(d+4,-8),u(d+4,8),u(d,18)],1.4,'cor',1,c.a)
    b=P['b']; ex,ey=5+b*.32,7.5+b*.55; mx=8
    c.e(*u(mx,1),ex+2.2,ey+2.2,'mol',.8,3,a); c.flat(c.ell(*u(mx,1),ex,ey,a),'crm',0)
    for k,(z,r3) in enumerate(((1,'bone'),(.62,'bone'))):
        for t in range(12 if k==0 else 8):
            g=math.radians(t*(30 if k==0 else 45)+k*15); A=u(mx+math.cos(g)*ex*z,1+math.sin(g)*ey*z); B=u(mx+math.cos(g)*ex*(z-.36),1+math.sin(g)*ey*(z-.36)); c.l([A,B],2 if k==0 else 1.5,r3,4 if k==0 else 3)
    c.flat(c.ell(*u(mx+.5,1.5),ex*.28,ey*.26,a),'fire',2 if i!=3 else 4)
    if i==3:   # jato de oleo
        for k in range(6): z=u(20+k*4.2,2+k*k*.35); c.e(*z,5-k*.3,4.4-k*.3,'bet',.7,3); c.px(z[0]-1,z[1]-2,'bet',5)
    # olhinhos e chifre de cano
    for d,e in((-3,-16),(5,-14.5)):
        z=u(d,e)
        if i==5: c.l([(z[0]-2.5,z[1]-2.5),(z[0]+2.5,z[1]+2.5)],1.4,'coal',0); c.l([(z[0]+2.5,z[1]-2.5),(z[0]-2.5,z[1]+2.5)],1.4,'coal',0)
        else: c.e(*z,3.4,3.2,'coal',.4,2); c.flat(c.ell(z[0]+.4,z[1],1.9,1.9),'ama',4); c.px(z[0]+1,z[1],'coal',0)
    t=u(-10,-19); c.limb(t,(t[0]-3,t[1]-7),3,3,'st',.2); c.e(t[0]-3,t[1]-8,3.7,2.2,'st',.8,2); 
    if i in(2,3,4): chama(c,t[0]-3,t[1]-8,.55,-P['s'])
    return c.out()

R['fan2']=hexs('3a4a6a 6a84a8 9cb8cc c4dce0 e4f4f0')
INIMIGOS={'besouro_de_betume':besouro,'minhoca_de_graxa':minhoca,'boi_de_carga':boi,'diabrete_da_brasa':diabrete,'escaravelho_blindado':blindado,'verme_da_refinaria':verme}
# o fogo do chao amolece o casco: mesma pose, piche em brasa
INIMIGOS['besouro_quente']=com({'bet':hexs('2a0a10 5e1a18 a8381c e2662a ffa24a ffe6a0')},besouro)
INIMIGOS['escaravelho_quente']=com({'lat':hexs('3a1018 7a2420 b8462a e4743a ffab5c ffe2a4')},blindado)
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True)
    for nome,f in INIMIGOS.items():
        b=Image.new('RGBA',(W*6,H)); [b.paste(f(i),(i*W,0)) for i in range(6)]; b.save(f'{saida}/{nome}.png')
