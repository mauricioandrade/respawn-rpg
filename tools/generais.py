"""Os nove generais demonio (regiao 5) em 128x96 (pe em y=91), virados para a direita.
Folha de batalha 768x96: 2 quadros de guarda, 3 de ataque, 1 de dano.
Uso: python3 tools/generais.py [pasta de saida]"""
import os, sys, math
from multiprocessing import Pool
from inimigos_regiao5 import *
R.update({
 'marinho':hexs('0c1230 18225a 263a8c 3c5ab8 6a88dc a8c0f4'),
 'terno':hexs('0e0e18 1e2030 32364c 4c526e 707898 a4aec8'),
 'gris':hexs('34363e 585c66 80868e a8aeb2 ccd0ce ecece4'),
 'bron':hexs('4a1c1c 84382a b85c3c dc8658 f4b484 ffdcb4'),
 'claro':hexs('5e2f35 a0584a d48c6c f0b492 fcd6b4 ffeed8'),
 'velho':hexs('5a3438 945a50 c48a72 e4b496 f6d6ba fff0dc'),
 'cosmo':hexs('0a0a2c 161a58 24389c 3a6cd0 6cb0f0 c4ecff'),
 'tora':hexs('2a140c 50281a 7e4628 aa6a3a d09858 f0cc90'),
 'plast':hexs('3a3c46 686c74 989c9e c2c4be e2e0d2 f8f6ea'),
 'verm':hexs('4a0c18 8c1a24 c83030 f05c40 ff9870'),
 'capa':hexs('2c0818 5c0e24 96182e cc3038 f0644c'),
 'noite':hexs('140a20 2a1438 44225a 663a82 9060b0 c49ce0'),
})
BASE=[dict(x=50,y=0,l=0,m=(18,9),a=-60,n=(-14,13),p=(8,-9),j=0),dict(x=50,y=1,l=0,m=(18,10),a=-58,n=(-14,14),p=(8,-9),j=0),
      dict(x=45,y=2,l=-4,m=(-14,-9),a=-125,n=(-14,8),p=(10,-10),j=2),dict(x=60,y=3,l=8,m=(24,-2),a=-5,n=(-15,6),p=(16,-16),j=5),
      dict(x=58,y=5,l=7,m=(20,11),a=35,n=(-14,9),p=(15,-15),j=3),dict(x=43,y=2,l=-8,m=(16,3),a=-80,n=(-15,4),p=(5,-12),j=4)]
class G:
    """medidas de um quadro: quadril q, peito o, cabeca h, maos m e n"""
    def __init__(s,i,larg=1.0,mud={}):
        P=dict(BASE[i]); P.update(mud.get(i,{})); s.i,s.P=i,P; s.c=S(W,H); x,y,l=P['x'],P['y'],P['l']; s.q=(x,66+y); s.o=(x+l*.5,46+y); s.h=(x+3+l,27+y); s.k=larg
        s.m=(s.o[0]+P['m'][0],s.o[1]+P['m'][1]); s.n=(s.o[0]+P['n'][0],s.o[1]+P['n'][1]); s.s=(0,1,-3,6,4,-6)[i]; s.a=P['a']; s.j=P['j']; s.dor=i==5; s.bravo=i in(2,3,4); s.atras=i==2
def pernas(g,r,bota='coal',w=5):
    c,q,P=g.c,g.q,g.P
    for d,k in((P['p'][0],-.9),(P['p'][1],.1)): perna(c,(q[0]+(4 if k<0 else -4),q[1]+1),(q[0]+d,91),w,r,k+.4,3,bota)
def braco(g,om,mao,r,w=5,pele='claro',q=.5,dob=5,punho=None):
    c=g.c; cot=((om[0]+mao[0])/2,(om[1]+mao[1])/2+dob); c.limb(om,cot,w,w*.85,r,q); c.limb(cot,mao,w*.85,w*.7,r,q+.1)
    if punho: p=lerp(cot,mao,.86); c.e(*p,w*.8,w*.8,punho,.6,2)
    c.e(*mao,w*.76,w*.72,pele,.8,3)
def paleto(g,r,cam='lin',grav='cob',risca=False,q=.5):
    c,o,b,k=g.c,g.o,g.q,g.k; s=g.s
    m=c.f([(o[0]-15*k,o[1]-7),(o[0]-2,o[1]-11),(o[0]+13*k,o[1]-7),(o[0]+14*k,o[1]+5),(b[0]+12*k,b[1]+7),(b[0]+4,b[1]+6),(b[0]+1,b[1]+4),(b[0]-13*k-s*.4,b[1]+9),(o[0]-15*k,o[1]+6)],r,q,11)
    if risca:
        for a in range(-12,14,4): c.l([(o[0]+a*k,o[1]-7),(b[0]+a*k*.95-s*.2,b[1]+7)],1,r,4 if a%8 else 3,m)
    c.f([(o[0]-5,o[1]-10),(o[0]+10,o[1]-10),(o[0]+9,o[1]+3),(o[0]+4,o[1]+15),(o[0]-2,o[1]+3)],cam,.6,2,False)
    c.f([(o[0]+1.4,o[1]-9),(o[0]+6,o[1]-9),(o[0]+7-s*.1,o[1]+7),(o[0]+4-s*.15,o[1]+12),(o[0]+1-s*.1,o[1]+7)],grav,1.2,2,False)
    c.f([(o[0]-5,o[1]-11),(o[0]-10,o[1]-6),(o[0]-7,o[1]-1),(o[0]+3,o[1]+15),(o[0]-2,o[1]+3)],r,q+1.2,2,False); c.f([(o[0]+9,o[1]-11),(o[0]+13,o[1]-5),(o[0]+10,o[1]-1),(o[0]+5,o[1]+14)],r,q+.5,2,False)
    c.px(o[0]+4,b[1]+1,'au',3); c.l([(o[0]+4,o[1]+13),(b[0]+3,b[1]+5)],1,r,0,m)
def gravata(g,r,pinta):
    c,o=g.c,g.o; s=g.s*.12; m=c.f([(o[0]+1,o[1]-9),(o[0]+7.4,o[1]-9),(o[0]+6,o[1]-5),(o[0]+8.6-s,o[1]+7),(o[0]+4.6-s,o[1]+13),(o[0]+.6-s,o[1]+7),(o[0]+2.4,o[1]-5)],r,.9,2)
    for a,d in((4,-2),(3,3),(6,3),(4.4,8)): c.px(o[0]+a-s,o[1]+d,pinta,4)
def rosto(g,sk,k=1.0,olho='brs',sobr='pret',orelha=True):
    c,(x,y)=g.c,g.h
    c.limb((x-1,y+9),(g.o[0]+2,g.o[1]-8),4.6*k,4.8*k,sk,-.8)
    m=c.f([(x-11*k,y-3),(x-7*k,y-12),(x+3*k,y-13.4),(x+10.6*k,y-8),(x+11.6*k,y+1),(x+10*k,y+8),(x+4*k,y+12.4),(x-3*k,y+11),(x-9*k,y+5)],sk,.45,10)
    if orelha: c.f([(x-7*k,y-2),(x-10*k,y-5),(x-13*k,y-3),(x-12*k,y+3),(x-8*k,y+5)],sk,.1,3); c.l([(x-10.4*k,y-1),(x-9.6*k,y+2)],1,sk,1)
    c.f([(x+9.6*k,y-1),(x+14*k,y+3.6),(x+9.6*k,y+4.4)],sk,.9,3)
    for a,w in((x+2*k,3),(x+8.4*k,2.6)):
        if g.dor: xis(c,a,y-1,2.2)
        else: c.flat(c.ell(a,y-1,w,2.7),olho,4 if olho=='lin' else 3); c.flat(c.ell(a+.7,y-.7,1.1,1.6),'coal',0)
        if not g.dor and sobr:
            z=1.8 if g.bravo else .7; e=a<x+5*k; c.l([(a-3.2,y-4.8-(z if e else -z*.6)),(a+3.2,y-4.8+(z*.6 if e else -z))],1.7,sobr,1)
    return m
def boca(g,k=1.0,sorriso=0,r='coal'):
    c,(x,y)=g.c,g.h; j=g.j
    if j<1: c.l([(x+2,y+6.4-sorriso*.8),(x+6,y+7.2),(x+10,y+6-sorriso)],1.3,r,0)
    else: c.flat(c.ell(x+6,y+7,3.8,.9+j*.42),r,0); c.l([(x+3.4,y+6.4),(x+8.6,y+6.4)],1.2,'lin',4)
def chifrinhos(g,r='bone',k=.72,y=-11): c=g.c; x,h=g.h; chifre(c,x+8,h+y,1,k,r,.2); chifre(c,x-6,h+y-1,-1,k,r,.7)
def cabelo(g,pts,r,q=.6,b=4): c,(x,y)=g.c,g.h; return c.f([(x+a,y+d) for a,d in pts],r,q,b)
def moeda(c,x,y,k=2.6): c.e(x,y,k,k,'au',.8,2); c.px(x,y,'au',1)

# ---------- Dodo: Tarkrysio, marreta de brinquedo ----------
def tarkrysio(i):
    g=G(i,1.08,{5:dict(m=(18,9),a=-42)}); c=g.c
    # tigrinho espiando atras
    x,y=g.q[0]-25-(2 if i==3 else 0),79+(g.P['y']>0)
    c.f([(x-9,91),(x-8,y+3),(x+6,y+3),(x+8,91)],'mol',.8,4); r=curva4([(x-7,88),(x-13,86),(x-13,78),(x-9,75)]); c.l(r,2.2,'mol',3)
    for d in(-6,5): c.e(x+d,y-7,2.6,3,'mol',.8,2)
    c.e(x,y-1,8,7,'mol',1,6); c.e(x+3,y+2,4,3,'lin',.6,2); c.px(x+4,y+1,'coal',0)
    for a in(-1,5): c.px(x+a,y-2,'coal',0); c.px(x+a,y-3,'coal',0)
    for a in(-5,-1,3): c.l([(x+a,y-8),(x+a+.6,y-5)],1.2,'coal',0)
    for d in(6,10): c.l([(x-7,y+d-1),(x-3,y+d)],1.2,'coal',0)
    pernas(g,'marinho'); braco(g,(g.o[0]-12,g.o[1]-2),g.n,'marinho',5,'claro',-.4,2,'lin');
    for k in range(3): moeda(c,g.n[0]-2+k*2.6,g.n[1]+5-k%2*2,2.2)
    paleto(g,'marinho','lin','cob',q=-.5); gravata(g,'cob','esc')
    rosto(g,'claro',1.04,'lin','gris'); boca(g,sorriso=-1.6); hx,hy=g.h
    for d in(-9.4,-7.6): c.l([(hx+3,hy+d),(hx+8,hy+d+.3)],1,'claro',2)
    chifrinhos(g,'dem'); cabelo(g,[(-12,1),(-13,-8),(-8,-15),(1,-17),(9,-14),(11,-8),(6,-11),(0,-11.5),(-5,-9),(-8,-3),(-9,2)],'gris',.7)
    # marreta vermelha e amarela
    X=g.m; barra(c,*X,g.a,-9,21,1.9,1.9,'ama',.6); t=pol(*X,g.a,24); n=g.a+90
    c.f([pol(*pol(*t,g.a,-6),n,-9),pol(*pol(*t,g.a,6),n,-9),pol(*pol(*t,g.a,6),n,9),pol(*pol(*t,g.a,-6),n,9)],'verm',.7,4,False)
    for z in(-11,11): c.f([pol(*pol(*t,g.a,-7.4),n,z-2),pol(*pol(*t,g.a,7.4),n,z-2),pol(*pol(*t,g.a,7.4),n,z+2),pol(*pol(*t,g.a,-7.4),n,z+2)],'ama',.8,2,False)
    if i==4:
        for k in range(4): moeda(c,t[0]-2+k*6,t[1]-13-k%2*5)
    braco(g,(g.o[0]+(10 if not g.atras else -11),g.o[1]-3),X,'marinho',5.4,'claro',.8,5 if not g.atras else 1,'lin'); return c.out()

# ---------- Binga: Seu Completa, o cliente chato ----------
def completa(i):
    g=G(i,1.12,{2:dict(m=(27,-9),a=-70),0:dict(m=(17,5),a=-75),1:dict(m=(17,6),a=-72)}); c=g.c; q,o=g.q,g.o
    # pernas de bermuda, chinelo e meia
    for d,k in((g.P['p'][0],-.9),(g.P['p'][1],.1)):
        u=(q[0]+(5 if k<0 else -5),q[1]+4); c.limb(u,(q[0]+d,86),3.4,3,'claro',k); c.limb((q[0]+d,81),(q[0]+d,87),3.3,3.3,'lin',k+.4); c.f([(q[0]+d-4,91),(q[0]+d-4,88.6),(q[0]+d+8,88.4),(q[0]+d+8,91)],'cob',k+.8,2,False); c.limb(u,lerp(u,(q[0]+d,86),.55),6,6,'pelo',k+.6)
    # braco de tras com galao
    b=g.n; c.f([(b[0]-10,b[1]+2),(b[0]+5,b[1]+2),(b[0]+7,b[1]+6),(b[0]+7,b[1]+18),(b[0]-10,b[1]+18)],'verm',.6,4,False); c.l([(b[0]-6,b[1]+7),(b[0]+3,b[1]+15)],1.6,'verm',1); c.l([(b[0]+3,b[1]+7),(b[0]-6,b[1]+15)],1.6,'verm',1); c.l([(b[0]-6,b[1]+2),(b[0]-5,b[1]-2),(b[0]+3,b[1]-2),(b[0]+4,b[1]+2)],2,'verm',3); braco(g,(o[0]-12,o[1]-1),b,'claro',4.4,'claro',-.5,2)
    # camisa polo com barriga
    m=c.f([(o[0]-16,o[1]-6),(o[0]-2,o[1]-10),(o[0]+13,o[1]-7),(o[0]+18,o[1]+6),(q[0]+19,q[1]-3),(q[0]+13,q[1]+6),(q[0]-12,q[1]+6),(o[0]-17,o[1]+8)],'tq',.2,13)
    for k in range(4): c.l([(o[0]-17,o[1]+1+k*6),(o[0]+3,o[1]+3+k*6),(o[0]+20,o[1]+k*6)],2,'ama',3,m)
    c.f([(o[0]-2,o[1]-10),(o[0]+9,o[1]-10),(o[0]+5,o[1]+1)],'claro',.2,2,False); c.f([(o[0]-4,o[1]-10),(o[0]-7,o[1]-4),(o[0]+2,o[1]-2)],'lin',.6,2,False); c.f([(o[0]+10,o[1]-10),(o[0]+12,o[1]-4),(o[0]+6,o[1]-2)],'lin',.4,2,False)
    c.f([(q[0]+3,q[1]+3),(q[0]+13,q[1]+1),(q[0]+12,q[1]+5),(q[0]+3,q[1]+7)],'claro',.4,2)
    c.e(q[0]-11,q[1]+7,3,3,'au',.6,2)
    rosto(g,'claro',1.1,'lin','hrD'); hx,hy=g.h; chifrinhos(g,'dem')
    c.f([(hx+1,hy+4.4),(hx+7,hy+3),(hx+14,hy+4.6),(hx+12,hy+7.4),(hx+7,hy+6),(hx+2,hy+7.4)],'hrD',.9,2); g.h=(hx,hy+2); boca(g); g.h=(hx,hy)
    # bone virado com oculos em cima
    c.f([(hx-13,hy-4),(hx-13,hy-12),(hx-5,hy-18),(hx+5,hy-17),(hx+11,hy-10),(hx+2,hy-9),(hx-7,hy-6)],'verm',.7,6); c.f([(hx+4,hy-11),(hx+13,hy-11),(hx+21,hy-7),(hx+13,hy-7),(hx+4,hy-8)],'verm',1.2,2); c.e(hx-2,hy-12.6,3.6,3,'lin',.6,2); c.px(hx-2,hy-13,'verm',2)
    # nota de vinte
    X=g.m; braco(g,(o[0]+11,o[1]-2),X,'tq',5,'claro',.6,5); p=pol(*X,g.a,6)
    barra(c,*p,g.a+90,-9,9,4.6,4.6,'ama',.9); c.e(*p,2.6,2.6,'mol',1,2);
    for z in(-6,6): c.px(*pol(*p,g.a+90,z),'mol',2)
    if i==3:
        for k in range(3): c.l([(hx+17+k*4,hy+3-k*2),(hx+17+k*4,hy+10+k*2)],1.4,'lin',4)
    return c.out()

# ---------- Daniel: Rito Jogos, gigante cosmico ----------
def rito(i):
    g=G(i,1.1,{0:dict(m=(23,9),n=(-23,11),y=-2),1:dict(m=(23,7),n=(-23,13),y=-3),2:dict(m=(17,-17),n=(-23,-13),y=-3),3:dict(m=(27,-1),n=(-21,4),y=-1),4:dict(m=(23,9),n=(-22,8),y=0),5:dict(y=-1,m=(18,2),n=(-21,2))}); c=g.c; q,o,s=g.q,g.o,g.s
    # nuvem de estrelas no lugar das pernas
    m=c.f([(q[0]-12,q[1]-3),(q[0]+12,q[1]-3),(q[0]+15,q[1]+9),(q[0]+25,q[1]+15),(q[0]+18,q[1]+22),(q[0]+4,q[1]+20),(q[0]-7,q[1]+24),(q[0]-21-s,q[1]+20),(q[0]-27-s,q[1]+13),(q[0]-15,q[1]+9)],'cosmo',.5,9)
    for a,b,w in((-16,16,6),(-2,19,7),(14,16,5),(4,9,6)): c.e(q[0]+a-s*.5,q[1]+b,w,w*.6,'azul',.9,3)
    for a,b in((-9,5),(6,3),(12,11),(-4,13),(-20,18),(20,17),(1,17)): c.px(q[0]+a,q[1]+b,'lin',4)
    def planeta(p,k,r,anel=False):
        if anel: c.l([(p[0]-k*1.9,p[1]+k*.5),(p[0],p[1]-k*.2),(p[0]+k*1.9,p[1]-k*.5)],1.6,'ama',2)
        z=c.e(*p,k,k,r,.4,k*.9); c.l([(p[0]-k,p[1]+.4),(p[0]+k,p[1]-1)],1.3,r,1,z)
        if anel: c.l([(p[0]-k*1.9,p[1]+k*.5),(p[0],p[1]+k*.55),(p[0]+k*1.9,p[1]-k*.5)],1.6,'ama',4)
    braco(g,(o[0]-13,o[1]-3),g.n,'cosmo',5.8,'azul',-.1,4); planeta((max(8,g.n[0]-1),g.n[1]-11),6,'mag',True)
    # casaco de ceu com gola alta
    m=c.f([(o[0]-18,o[1]-8),(o[0]-3,o[1]-12),(o[0]+15,o[1]-9),(o[0]+18,o[1]+1),(q[0]+13,q[1]+2),(q[0]-13,q[1]+3),(o[0]-17,o[1]+6)],'cosmo',.7,14)
    c.f([(o[0]-3,o[1]-10),(o[0]+9,o[1]-10),(q[0]+4,q[1]+2),(q[0]-1,q[1]+2)],'cosmo',-1.6,3,False)
    for a,b in((-12,-2),(-9,7),(11,3),(8,13),(-13,13),(-5,16),(13,-4),(1,0),(3,9)): c.px(o[0]+a,o[1]+b,'lin',4)
    c.px(o[0]-9,o[1]+6,'azul',4); c.px(o[0]-9,o[1]+8,'azul',4)
    c.f([(o[0]-3,o[1]-8),(o[0]-13,o[1]-9),(o[0]-14,o[1]-20),(o[0]-7,o[1]-14)],'cosmo',1.4,3,False);
    rosto(g,'cosmo',1.02,'azul',None); hx,hy=g.h
    if not g.dor:
        for a in(hx+2,hx+8.4): c.flat(c.ell(a,hy-1,3.2,2),'lin',4); c.px(a-3,hy-2,'azul',4)
        c.l([(hx-2,hy-4.6),(hx+4,hy-3)],1.4,'cosmo',0); c.l([(hx+7,hy-3),(hx+12,hy-4.6)],1.4,'cosmo',0)
    j=g.j; c.flat(c.poly([(hx+1,hy+4.6),(hx+11,hy+4),(hx+9,hy+7.6+j*.6),(hx+4,hy+8+j*.6)],False),'lin',4); c.l([(hx+2,hy+6.2),(hx+10,hy+5.8)],1,'cosmo',1)
    c.f([(o[0]+10,o[1]-7),(o[0]+17,o[1]-11),(o[0]+17,o[1]-19),(o[0]+11,o[1]-12)],'cosmo',1.2,3,False)
    cabelo(g,[(-12,2),(-15,-7),(-11,-10),(-12,-17),(-5,-15),(-1,-21),(3,-16),(10,-18),(9,-12),(12,-8),(5,-9),(-3,-9),(-8,-3)],'noite',.6,5)
    for a,b in((-9,-10),(-2,-14),(6,-13)): c.px(hx+a,hy+b,'lin',4)
    X=g.m; braco(g,(o[0]+13,o[1]-3),X,'cosmo',6,'azul',.7,5)
    if i==3:
        for k in range(4): c.e(X[0]+5+k*4,X[1]-1,5-k*.8,4-k*.7,'azul',1-k*.1,3)
        planeta((min(118,X[0]+23),X[1]-2),7,'mol')
    else: planeta((X[0]+3,X[1]-13),7 if i!=2 else 9,'mol')
    return c.out()

# ---------- Gustavo: Tonho Strala, o agiota ----------
def tonho(i):
    g=G(i,1.0,{0:dict(m=(19,9),a=2),1:dict(m=(19,10),a=4),2:dict(m=(-13,-8),a=-150),5:dict(m=(17,8),a=40)}); c=g.c; o,q=g.o,g.q
    pernas(g,'marinho');
    # mala de dinheiro atras
    b=g.n; c.f([(b[0]-13,b[1]+3),(b[0]+7,b[1]+3),(b[0]+8,b[1]+17),(b[0]-13,b[1]+17)],'pelo',.4,4,False); c.l([(b[0]-13,b[1]+9),(b[0]+8,b[1]+9)],1.2,'pelo',0); c.f([(b[0]-10,b[1]+5),(b[0]-3,b[1]+2),(b[0]+1,b[1]+4),(b[0]-6,b[1]+7)],'slm',.8,2,False); c.px(b[0]-3,b[1]+9,'au',4); c.px(b[0]-2,b[1]+9,'au',4)
    braco(g,(o[0]-11,o[1]-2),b,'marinho',4.8,'claro',-.5,2,'lin')
    paleto(g,'marinho','lin','cob',True,-.3); gravata(g,'verm','ama')
    c.l([(o[0]-9,o[1]+2),(o[0]-5,o[1]+1)],1.4,'verm',3)
    rosto(g,'claro',1.0,'lin','hrD'); boca(g,sorriso=1); hx,hy=g.h; chifrinhos(g,'dem',.62)
    # cavanhaque desenhado
    c.l([(hx+2,hy+4.8),(hx+6.6,hy+3.8),(hx+11,hy+4.6)],1.6,'hrD',1); c.f([(hx+3,hy+9.4+g.j*.3),(hx+9,hy+9+g.j*.3),(hx+8,hy+13.6),(hx+5.4,hy+15),(hx+3,hy+13)],'hrD',.7,2); c.px(hx+1,hy+7,'hrD',1); c.l([(hx-8,hy+5),(hx-2,hy+10.6)],1.2,'hrD',2)
    # oculos escuros de aro
    if not g.dor:
        for a,w in((hx+1.8,4),(hx+9,3.4)): c.f([(a-w,hy-4),(a+w,hy-4),(a+w-.4,hy+1),(a-w+1,hy+1.6)],'au',.9,2,False); c.f([(a-w+1,hy-3),(a+w-1,hy-3),(a+w-1.4,hy+.4),(a-w+2,hy+.8)],'lea',.4,2,False); c.px(a-1,hy-2,'au',4)
        c.l([(hx-10,hy-3),(hx-2,hy-3)],1,'au',3)
    cabelo(g,[(-12,2),(-14,-6),(-11,-14),(-6,-18),(-2,-16),(3,-21),(6,-17),(12,-17),(12,-10),(7,-11),(1,-9),(-5,-10),(-8,-4),(-9,2)],'hrD',.9,5)
    # caderneta de cobranca e taco
    X=g.m; barra(c,*X,g.a-62,-10,26,1.8,3.4,'tora',.7); e=pol(*X,g.a-62,20); c.l([pol(*e,g.a+28,-3),pol(*e,g.a+28,3)],1.2,'tora',1)
    braco(g,(o[0]+(9 if not g.atras else -10),o[1]-3),X,'marinho',5,'claro',.4,5 if not g.atras else 1,'lin');
    for t in(-1,1.5): c.px(X[0]+t,X[1]+1,'au',4)
    if i==3:
        for k in range(3): c.f([(X[0]+13+k*5,X[1]-15+k*9),(X[0]+20+k*5,X[1]-17+k*9),(X[0]+21+k*5,X[1]-12+k*9),(X[0]+14+k*5,X[1]-10+k*9)],'pap',.8,1,False); c.l([(X[0]+15+k*5,X[1]-13+k*9),(X[0]+19+k*5,X[1]-14+k*9)],1,'crm',2)
    return c.out()

# ---------- Serginho: Vraunelas, o perito ----------
def vraunelas(i):
    g=G(i,.94,{0:dict(m=(23,-3),l=1),1:dict(m=(23,-2),l=1),2:dict(m=(25,-9)),3:dict(m=(24,-4)),4:dict(m=(21,6))}); c=g.c; o,q=g.o,g.q
    pernas(g,'terno',w=4.4)
    b=g.n; braco(g,(o[0]-10,o[1]-2),b,'ave',4.4,'velho',-.6,2)
    c.f([(b[0]-10,b[1]-6),(b[0]+4,b[1]-8),(b[0]+7,b[1]+9),(b[0]-7,b[1]+11)],'pelo',.4,3,False); c.f([(b[0]-8,b[1]-3),(b[0]+3,b[1]-5),(b[0]+5,b[1]+6),(b[0]-5,b[1]+8)],'pap',.7,2,False); c.l([(b[0]-5,b[1]+1),(b[0]+2,b[1]+4)],2,'crm',3); c.l([(b[0]-3,b[1]-2),(b[0]+1,b[1]-2.6)],1,'coal',2)
    # camisa listrada
    k=.95; m=c.f([(o[0]-13,o[1]-6),(o[0]-2,o[1]-10),(o[0]+12,o[1]-6),(o[0]+12,o[1]+6),(q[0]+10,q[1]+3),(q[0]-10,q[1]+3),(o[0]-13,o[1]+7)],'ave',.2,11)
    for a in range(-11,13,3): c.l([(o[0]+a,o[1]-8),(q[0]+a*.85,q[1]+3)],1,'noite',4,m)
    c.l([(o[0]+4,o[1]-6),(q[0]+3,q[1]+2)],1.2,'ave',1,m);
    for d in(0,6,12): c.px(o[0]+5,o[1]+d,'lin',1)
    c.f([(o[0]-3,o[1]-11),(o[0]-6,o[1]-5),(o[0]+3,o[1]-4)],'ave',1.2,2,False); c.f([(o[0]+8,o[1]-11),(o[0]+11,o[1]-5),(o[0]+4,o[1]-4)],'ave',.9,2,False)
    c.l([(q[0]-10,q[1]+2),(q[0]+10,q[1]+2)],2.6,'lea',2); c.px(q[0]+3,q[1]+2,'au',4)
    # estetoscopio
    c.l(curva4([(o[0]-5,o[1]-7),(o[0]-4,o[1]+4),(o[0]+2,o[1]+9),(o[0]+7,o[1]+5),(o[0]+9,o[1]-6)]),1.6,'coal',2); c.e(o[0]+2,o[1]+12,2.6,2.6,'st',.9,2)
    rosto(g,'velho',1.02,'lin','gris'); boca(g,sorriso=-1); hx,hy=g.h; chifrinhos(g,'dem',.62,-10)
    c.flat(c.poly([(hx-3,hy-11),(hx+3,hy-11.6),(hx+1,hy-9),(hx-3,hy-8.4)]),'velho',5)
    for d in(-7.6,-6): c.l([(hx+2,hy+d),(hx+8,hy+d)],1,'velho',2)
    c.l([(hx,hy+3),(hx+1.6,hy+6)],1,'velho',1); c.l([(hx,hy+1.6),(hx+3.6,hy+2)],1,'velho',2)
    cabelo(g,[(-8,6),(-13,4),(-14,-4),(-11,-9),(-8,-7),(-9,-2),(-7,1)],'gris',1,3)
    X=g.m; braco(g,(o[0]+9,o[1]-2),X,'ave',4.8,'velho',.6,7 if i in(0,1,2) else 4)
    if i!=5:
        a=-85 if i<3 else (-8 if i==3 else 25); c.limb(X,pol(*X,a,8),1.5,1.3,'velho',1)
    if i in(3,4):   # carteira de trabalho
        z=(X[0]+(20 if i==3 else 17),X[1]+(-1 if i==3 else 10)); barra(c,*z,-18 if i==3 else 30,-7,7,9,9,'cob',.5); barra(c,*z,-18 if i==3 else 30,-1,3,4,4,'au',.8)
    return c.out()

# ---------- Rael: Tokinho, o boneco de toras ----------
def tora(c,a,b,w,q=0):
    d=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); n=d+90; m=c.f([pol(*a,n,w),pol(*b,n,w*.94),pol(*b,n,-w*.94),pol(*a,n,-w)],'tora',q,w*1.1,False)
    c.l([pol(*lerp(a,b,.15),n,w*.3),pol(*lerp(a,b,.8),n,w*.4)],1,'tora',1,m); c.l([pol(*lerp(a,b,.3),n,-w*.4),pol(*lerp(a,b,.9),n,-w*.25)],1,'tora',1,m); return m
def tokinho(i):
    g=G(i,1.0,{0:dict(m=(20,-3),n=(-17,-2),p=(14,-16)),1:dict(m=(20,-2),n=(-17,-1),p=(14,-16)),2:dict(m=(-13,-7),n=(-17,2),p=(15,-16)),3:dict(m=(29,-3),n=(-17,-1),p=(20,-20)),4:dict(m=(23,10),n=(-17,-3),p=(19,-19)),5:dict(m=(17,-9),n=(-17,-6),p=(9,-16))}); c=g.c; o,q,s=g.o,g.q,g.s
    def punho(p,k,de):
        e=(p[0]-2,p[1]+3); elos(c,[e,(e[0]-3-s*.4,e[1]+8),(e[0]-1-s*.8,e[1]+15),(e[0]-5-s,e[1]+21)],2,'st'); z=c.e(*p,k,k,'st',.2,k);
        for a,b in((-2,1),(2,-3),(3,2),(-3,-3)): c.px(p[0]+a,p[1]+b,'tq',2)
    n=g.n; tora(c,(o[0]-9,o[1]-3),((o[0]-9+n[0])/2-5,(o[1]+n[1])/2+7),4,-.8); tora(c,((o[0]-9+n[0])/2-5,(o[1]+n[1])/2+7),n,3.8,-.6); punho(n,6.4,0)
    for d,k in((g.P['p'][0],-.9),(g.P['p'][1],0)):
        u=(q[0]+(6 if k else -6),q[1]+3); j=((u[0]+q[0]+d)/2+(4 if d>0 else -1),(u[1]+84)/2); c.e(*j,4,4,'tora',k-.8,3); tora(c,u,(lerp(u,j,.86)),5.6,k+.2); tora(c,lerp(j,(q[0]+d,85),.16),(q[0]+d,85),4.8,k+.2)
        c.f([(q[0]+d-6,91),(q[0]+d-5,86),(q[0]+d+1,83.4),(q[0]+d+8,86),(q[0]+d+10,91)],'tora',k+.6,4); c.l([(q[0]+d+3,86),(q[0]+d+5,91)],1,'tora',1)
    # tronco
    t=(o[0]+1,o[1]-9); m=c.f([(t[0]-12,t[1]),(t[0]+12,t[1]),(q[0]+12,q[1]+4),(q[0],q[1]+7),(q[0]-12,q[1]+4)],'tora',.3,12,False); c.flat(c.ell(t[0],t[1],12,3),'tora',4); c.flat(c.ell(t[0],t[1],8,1.8),'tora',3)
    for a,b,h in((-7,5,18),(-2,3,22),(3,6,14),(8,4,20)): c.l([(o[0]+a,o[1]+b-6),(o[0]+a+1,o[1]+b+h*.4-6),(q[0]+a-.6,o[1]+b+h-8)],1,'tora',1,m)
    c.e(o[0]+4,o[1]+8,4,5,'tora',-.8,3); c.e(o[0]+4,o[1]+8,2,2.6,'tora',.5,2)
    elos(c,[(o[0]-12,o[1]+3),(o[0]-2,o[1]+13),(o[0]+6,o[1]+15),(q[0]+12,q[1]-6)],2.3)
    # cabeca: toco com broto
    hx,hy=g.h; a=math.radians(-8+g.P['l']); f=lambda *p:[(hx+x*math.cos(a)-y*math.sin(a),hy+x*math.sin(a)+y*math.cos(a)) for x,y in p]
    m=c.f(f((-10,-11),(11,-11),(11,10),(1,12),(-10,10)),'tora',.5,10,False); z=f((.5,-11))[0]; c.flat(c.ell(*z,10.6,3.4,a),'tora',5); c.flat(c.ell(*z,6.6,2,a),'tora',3); c.flat(c.ell(*z,2.6,.9,a),'tora',5)
    for x in(-7,0,7): c.l(f((x,-7),(x+1,8)),1,'tora',2,m)
    for x in(1,8.4):
        p=f((x,-2))[0]
        if g.dor: xis(c,*p,2.4)
        else: c.flat(c.ell(*p,3.6,3.2),'verm',2); c.flat(c.ell(*p,2.5,2.2),'brs',2); c.flat(c.ell(*p,1.2,1.1),'brs',5)
    if not g.dor and g.bravo: c.l(f((-3,-7),(4,-4)),1.6,'tora',0); c.l(f((6,-4),(12,-6.6)),1.6,'tora',0)
    p=f((5.6,5))[0]; c.e(p[0],p[1],3.2+g.j*.2,2.6+g.j*.4,'tora',.9,2); c.flat(c.ell(p[0]+.6,p[1],1.5+g.j*.2,1.2+g.j*.4),'coal',0)
    w=(z[0]-s*.5,z[1]-9); c.l([z,w],1.6,'slm',2); c.f([w,(w[0]-7,w[1]-1),(w[0]-9,w[1]-6),(w[0]-2,w[1]-4)],'slm',1,2); c.f([w,(w[0]+4,w[1]-6),(w[0]+10,w[1]-6),(w[0]+6,w[1]-.6)],'slm',1.4,2)
    X=g.m; om=(o[0]+(11 if not g.atras else -9),o[1]-3); cot=((om[0]+X[0])/2+(2 if i<2 else 0),(om[1]+X[1])/2+(8 if i in(0,1,5) else 2)); tora(c,om,cot,4.6,.4); tora(c,cot,X,4.2,.6); punho(X,7.4,1)
    if i==3:
        for k in range(4): b=(X[0]+9+k*4,X[1]-8+k*5); c.f([(b[0]-3,b[1]-1.6),(b[0]+7,b[1]),(b[0]-3,b[1]+1.6)],'tora',1.2,1,False)
    return c.out()

# ---------- Mauricio: Bolsolauro ----------
def bolsolauro(i):
    g=G(i,1.04,{0:dict(m=(16,4)),1:dict(m=(16,5)),2:dict(m=(17,-11)),3:dict(m=(24,-3)),4:dict(m=(21,7))}); c=g.c; o,q=g.o,g.q; pernas(g,'terno')
    b=g.n; braco(g,(o[0]-12,o[1]-2),b,'terno',5,'claro',-.4,2,'lin')
    # caixa de chocolates, da rachadinha
    c.f([(b[0]-10,b[1]+1),(b[0]+6,b[1]-1),(b[0]+8,b[1]+9),(b[0]-9,b[1]+11)],'lea',.6,3,False); c.l([(b[0]-10,b[1]+6),(b[0]+7,b[1]+4)],1.6,'au',3); c.l([(b[0]-2,b[1]),(b[0],b[1]+10)],1.6,'au',3)
    paleto(g,'terno','lin','ave',q=.1); c.e(o[0]-7,o[1]-1,1.8,1.8,'au',1,2)
    rosto(g,'claro',1.02,'lin','hrD'); boca(g,sorriso=1.4); hx,hy=g.h; chifrinhos(g,'dem')
    cabelo(g,[(-12,2),(-13,-7),(-9,-15),(0,-17.6),(9,-14.6),(11.6,-8),(8,-10.6),(2,-10),(-3,-12),(-7,-8),(-9,2)],'hrD',.9,5); c.l([(hx-6,hy-13),(hx+4,hy-15)],1.2,'hrD',4)
    # corneta de megafone
    X=g.m; a={0:-25,1:-23,2:-50,3:-6,4:18,5:-60}[i]; n=a+90; e=lambda d,k:pol(*pol(*X,a,d),n,k)
    c.f([e(-5,-2.4),e(4,-3),e(17,-9),e(17,9),e(4,3),e(-5,2.4)],'lin',.3,5,False); c.f([e(4,-3.2),e(7,-4.4),e(7,4.4),e(4,3.2)],'verm',.6,2,False); c.f([e(16,-10),e(19,-10),e(19,10),e(16,10)],'verm',.9,2,False)
    braco(g,(o[0]+11,o[1]-3),X,'terno',5.2,'claro',.5,6,'lin')
    if i in(3,4):
        for k in range(3): c.l([e(23+k*5,-5-k*2),e(25+k*5,0),e(23+k*5,5+k*2)],1.8,'ama',4)
    return c.out()

# ---------- Anderson: Hepson, mecha de impressoras ----------
def impr(c,x,y,w,h,q=.3,luz=True):
    c.f([(x-w,y-h),(x+w,y-h),(x+w,y+h),(x-w,y+h)],'plast',q,4,False); c.l([(x-w+1,y+h*.35),(x+w-1,y+h*.35)],1.6,'plast',0); c.l([(x-w,y-h+2.4),(x+w,y-h+2.4)],1,'plast',5)
    if luz: c.px(x+w-2.4,y-h*.3,'slm',4); c.px(x+w-4.6,y-h*.3,'verm',3)
def hepson(i):
    g=G(i,1.1,{0:dict(m=(23,11),n=(-22,12),p=(12,-13)),1:dict(m=(23,12),n=(-22,13),p=(12,-13)),2:dict(m=(29,-4),n=(-22,3),p=(14,-14)),3:dict(m=(27,-1),n=(-23,5),p=(18,-18)),4:dict(m=(23,8),n=(-22,8),p=(17,-17)),5:dict(m=(18,4),n=(-21,2),p=(9,-15))}); c=g.c; o,q,s=g.o,g.q,g.s
    # cabos
    c.l(curva4([(o[0]-12,o[1]-6),(o[0]-27,o[1]-9),(o[0]-25-s,o[1]+8),(g.n[0],g.n[1])]),2,'coal',2);
    n=g.n; c.limb((o[0]-14,o[1]-3),lerp((o[0]-14,o[1]-3),n,.6),4,3.6,'st',-.8); impr(c,n[0]-1,n[1]+1,7.4,8,-.3);
    for k,r in enumerate(('cob','crm','ama')): c.f([(n[0]-7+k*4.4,n[1]+9),(n[0]-4+k*4.4,n[1]+9),(n[0]-5.4+k*4.4,n[1]+15)],r,.8,1,False)
    for d,k in((g.P['p'][0],-.9),(g.P['p'][1],0)):
        u=(q[0]+(7 if k else -7),q[1]+3); j=((u[0]+q[0]+d)/2+3,(u[1]+80)/2); c.limb(u,j,4,4,'st',k); c.limb(j,(q[0]+d,81),3.4,3.4,'st',k); c.e(*j,4.8,4.8,'coal',k+1,3); impr(c,q[0]+d+2,86,8.4,5,k+.2,k==0)
    # folhas presas nas costas
    for t in range(3): c.f([(o[0]-14-t*2,o[1]-10-t*3),(o[0]-21-t*3,o[1]-15-t*3),(o[0]-24-t*2,o[1]-4-t),(o[0]-16,o[1])],'pap',.5-t*.3,2,False)
    # tronco: multifuncional grande com bandeja
    x,y=(o[0]+q[0])/2,o[1]+8; c.f([(o[0]-17,o[1]-9),(o[0]+17,o[1]-9),(q[0]+15,q[1]+5),(q[0]-15,q[1]+5)],'plast',.4,6,False)
    c.f([(o[0]-17,o[1]-13),(o[0]+17,o[1]-13),(o[0]+18,o[1]-7),(o[0]-18,o[1]-7)],'terno',.9,3,False); c.f([(x-11,y-7),(x+11,y-7),(x+11,y+3),(x-11,y+3)],'coal',-.4,2,False)
    c.f([(x-8,y-1),(x+9,y-1),(x+11,y+11+s*.3),(x-7,y+12+s*.3)],'pap',.8,2,False)
    for k in(2,5,8): c.l([(x-5,y+k),(x+(7 if k!=8 else 1),y+k)],1,'crm' if k==2 else 'coal',2)
    for k,r in enumerate(('cob','crm','ama')): c.e(o[0]-12+k*4,o[1]-4.6,1.4,1.2,r,1,2)
    c.px(o[0]+13,o[1]-5,'slm',4); c.px(o[0]+11,o[1]-5,'slm',4)
    # cabeca: impressora com visor
    hx,hy=g.h[0]+1,g.h[1]+1; c.limb((hx-1,hy+7),(o[0]+1,o[1]-10),3.4,4,'st',-.7)
    c.f([(hx-9,hy-10),(hx-7,hy-21),(hx+7,hy-22),(hx+8,hy-10)],'pap',.6,2,False); c.l([(hx-4,hy-17),(hx+4,hy-17.6)],1,'coal',2); c.l([(hx-4,hy-14),(hx+2,hy-14.4)],1,'coal',2)
    c.f([(hx-14,hy-10),(hx+12,hy-10),(hx+15,hy-4),(hx+14,hy+9),(hx-13,hy+9)],'plast',.6,6,False); c.f([(hx-14,hy-10),(hx+12,hy-10),(hx+14,hy-6),(hx-14,hy-6)],'terno',1,2,False)
    c.f([(hx-5,hy-4),(hx+13,hy-4),(hx+13,hy+3),(hx-5,hy+3)],'coal',-.6,1,False)
    r='brs' if g.bravo else 'tq'
    for a in(hx+.4,hx+8.6):
        if g.dor: xis(c,a,hy-.4,1.9,'verm',3)
        else: c.flat(c.poly([(a-2.6,hy-(2.4 if a<hx+5 or not g.bravo else 1)),(a+2.6,hy-(2.4 if a>hx+5 or not g.bravo else 1)),(a+2.4,hy+1.6),(a-2.4,hy+1.6)],False),r,3)
    c.l([(hx-3,hy+6),(hx+12,hy+6)],2.2+g.j*.4,'coal',0)
    if g.j>1: c.f([(hx+1,hy+6),(hx+11,hy+6),(hx+13,hy+11+g.j),(hx+3,hy+12+g.j)],'pap',.9,2,False); c.l([(hx+4,hy+9),(hx+10,hy+9)],1,'verm',2)
    c.l([(hx-10,hy-10),(hx-13,hy-17)],1.4,'coal',2); c.e(hx-13,hy-18,2,2,'verm',1.2,2)
    # braco da frente: canhao de folhas
    X=g.m; om=(o[0]+15,o[1]-3); cot=((om[0]+X[0])/2-1,(om[1]+X[1])/2+4); c.e(*om,6.4,6.4,'terno',1,4); c.limb(om,cot,4.2,3.8,'st',.4); c.e(*cot,4,4,'coal',1.2,3); impr(c,X[0],X[1],8.6,7.4,.5)
    c.f([(X[0]+7,X[1]-4),(X[0]+12,X[1]-5),(X[0]+12,X[1]+5),(X[0]+7,X[1]+4)],'coal',.4,2,False)
    if i in(3,4):
        for k in range(4 if i==3 else 3):
            z=(X[0]+18+k*4.4,X[1]+(-9+k*7 if i==3 else 2+k*7)); barra(c,*z,-20+k*23,-4.4,4.4,3.2,3.2,'pap',.9); c.l([pol(*z,-20+k*23,-2.4),pol(*z,-20+k*23,2.4)],1,'coal',2)
    return c.out()

# ---------- Pedro: Cariri, o fitness ----------
def cariri(i):
    g=G(i,1.2,{0:dict(m=(20,-6),n=(-21,10),p=(11,-12)),1:dict(m=(20,-7),n=(-21,11),p=(11,-12)),2:dict(m=(20,-13),n=(-21,-11),p=(13,-13)),3:dict(m=(28,-2),n=(-20,6),p=(19,-18)),4:dict(m=(23,9),n=(-20,8),p=(18,-17)),5:dict(m=(18,3),n=(-20,4),p=(8,-15))}); c=g.c; o,q,s=g.o,g.q,g.s; sk='bron'
    for d,k in((g.P['p'][0],-.9),(g.P['p'][1],.1)):
        u=(q[0]+(6 if k<0 else -6),q[1]+3); j=((u[0]+q[0]+d)/2+4,(u[1]+86)/2); c.limb(j,(q[0]+d,84),5.2,3.4,sk,k+.3); c.f([(q[0]+d-4,91),(q[0]+d-4,85),(q[0]+d+3,84.6),(q[0]+d+9,88),(q[0]+d+9,91)],'lin',k*.6+.6,3); c.l([(q[0]+d-3,90.4),(q[0]+d+9,90.4)],1.2,'tq',3); c.limb(u,lerp(u,j,.95),7.6,7,'pap',k*.8+.1)
    c.f([(q[0]-13,q[1]-1),(q[0]+12,q[1]-1),(q[0]+13,q[1]+8),(q[0],q[1]+6),(q[0]-14,q[1]+8)],'pap',.3,5)
    # braco de tras
    def bico(om,mao,q_,tat=False):
        cot=((om[0]+mao[0])/2+(-3 if om[0]<o[0] else 2),(om[1]+mao[1])/2+6); c.limb(om,cot,7.4,6,sk,q_); m=c.e(*lerp(om,cot,.5),7.6,6.6,sk,q_+.3,6); a=c.limb(cot,mao,6,4,sk,q_)
        if tat:
            for t in range(6): z=lerp(cot,mao,t/6); c.l([(z[0]-4,z[1]-2),(z[0],z[1]+1),(z[0]+4,z[1]-2)],1.2,'marinho',2 if t%2 else 1,a)
            for t in range(3): z=lerp(om,cot,.3+t*.2); c.l([(z[0]-5,z[1]),(z[0]+2,z[1]+2)],1.2,'marinho',2,m)
        c.e(*mao,4.6,4.4,sk,q_+.4,3); return cot
    bico((o[0]-15,o[1]-4),g.n,-.3,True)
    # peitoral em V
    m=c.f([(o[0]-20,o[1]-8),(o[0]-5,o[1]-13),(o[0]+12,o[1]-11),(o[0]+20,o[1]-4),(o[0]+17,o[1]+6),(q[0]+10,q[1]+1),(q[0]-10,q[1]+1),(o[0]-17,o[1]+7)],sk,.3,14)
    c.e(o[0]-5,o[1]-1,9,6.4,sk,.6,5); c.e(o[0]+10,o[1]-1,7.4,6,sk,.6,5); c.l([(o[0]+3,o[1]-7),(o[0]+3,q[1])],1.2,sk,1,m)
    for k in range(3): c.l([(o[0]-4,o[1]+8+k*4),(o[0]+10-k,o[1]+8+k*4)],1.1,sk,1,m)
    c.px(o[0]-8,o[1]+2,sk,1); c.px(o[0]+12,o[1]+2,sk,1); c.l([(o[0]-6,o[1]-9),(o[0]+3,o[1]-3),(o[0]+9,o[1]-9)],1.1,'coal',1); c.e(o[0]+3,o[1]-2,1.6,1.6,'au',1,2)
    c.l([(q[0]-13,q[1]),(q[0]+12,q[1])],2,'lin',3); c.l([(q[0]+2,q[1]),(q[0],q[1]+6)],1,'coal',1); c.l([(q[0]+3,q[1]),(q[0]+5,q[1]+5)],1,'coal',1)
    rosto(g,sk,1.0,'lin','hrD'); hx,hy=g.h; chifrinhos(g,'dem',.66)
    z=c.f([(hx-9,hy+1),(hx-5,hy+5),(hx+2,hy+4),(hx+7,hy+3),(hx+11.4,hy+4),(hx+10,hy+10),(hx+4,hy+13.6),(hx-4,hy+12),(hx-9,hy+6)],'hrD',.6,4); j=g.j; c.flat(c.ell(hx+6,hy+6.8,3.8,1.5+j*.35),'lin',4); c.l([(hx+3,hy+7),(hx+9,hy+7)],1,'hrD',1)
    if not g.dor:
        for a,w in((hx+1.6,4.2),(hx+9,3.6)): c.f([(a-w,hy-4),(a+w,hy-4),(a+w-.6,hy),(a,hy+2.4),(a-w+.6,hy)],'coal',.4,2); c.l([(a-w+1.4,hy-2.6),(a-1,hy-2.6)],1,'mol',3)
        c.l([(hx-10,hy-3),(hx+13,hy-3.8)],1.1,'au',3)
    cabelo(g,[(-11,0),(-12,-8),(-8,-15),(0,-18.6),(8,-17),(11,-10),(5,-11),(-2,-10),(-7,-7),(-9,0)],'hrD',.9,5)
    X=g.m; cot=bico((o[0]+16,o[1]-4),X,.5); p=lerp(cot,X,.78); c.l([(p[0]-4,p[1]-1),(p[0]+4,p[1]+1)],2.6,'coal',2)
    if i in(3,4):
        for k in range(5): z=(X[0]+8+k*4.6,X[1]+(k*k*.5 if i==4 else math.sin(k*2)*2)); c.f([(z[0]-3,z[1]),(z[0],z[1]-5+k*.4),(z[0]+4,z[1]),(z[0],z[1]+5-k*.4)],'azul',1.2,2,False)
    if i==2:
        for t in range(6): c.l([pol(X[0]+1,X[1]-2,t*60,7),pol(X[0]+1,X[1]-2,t*60,10.6)],1.5,'azul',4)
    return c.out()

# ---------- Rei Demonio ----------
def rei(i,fase=2):
    g=G(i,1.25,{0:dict(x=54,m=(21,10),n=(-20,10),p=(13,-14),a=-82),1:dict(x=54,m=(21,11),n=(-20,11),p=(13,-14),a=-80),2:dict(x=48,m=(25,-3),n=(-22,2),p=(14,-15),a=-82),3:dict(x=59,m=(24,0),n=(-22,6),p=(20,-19),a=-8),4:dict(x=58,m=(21,9),n=(-21,8),p=(19,-18),a=24),5:dict(x=48,m=(18,5),n=(-20,2),p=(9,-17),a=-70)}); c=g.c; g.h=(g.h[0]+3,g.h[1]+4); g.o=(g.o[0],g.o[1]+2); g.m=(g.m[0],g.m[1]+2); o,q,s=g.o,g.q,g.s
    # capa enorme
    if fase<3:
     m=c.f([(o[0]-14,o[1]-13),(o[0]+8,o[1]-12),(q[0]+8,q[1]+10),(q[0]+3-s,91),(q[0]-9-s,86),(q[0]-17-s,92),(q[0]-26-s*1.2,87),(q[0]-37-s*1.3,91),(q[0]-33-s,q[1]-2),(o[0]-27,o[1]+2)],'capa',.2,12)
     for a in(-10,-19,-27): c.l([(o[0]+a*.7,o[1]-3),(q[0]+a-s*.8,q[1]+20)],1.4,'capa',1,m)
    # mangueira da bomba que sai das costas
    X=g.m; c.l(curva4([(o[0]-10,o[1]-2),(o[0]-24,o[1]+14),(q[0]-13,q[1]+19),(q[0]+12,q[1]+20),(X[0]-3,X[1]+16),pol(*X,g.a,-9)]),3,'coal',1); c.l(curva4([(o[0]-10,o[1]-3),(o[0]-24,o[1]+13),(q[0]-13,q[1]+18),(q[0]+12,q[1]+19),(X[0]-3,X[1]+15),pol(*X,g.a,-9)]),1,'coal',4)
    # pernas com placas
    for d,k in((g.P['p'][0],-.9),(g.P['p'][1],0)):
        u=(q[0]+(6 if k else -6),q[1]+3); j=((u[0]+q[0]+d)/2+4,(u[1]+84)/2); c.limb(u,j,7,5.8,('terno','noite','cob')[fase-1],k+(.3 if fase<3 else -.5)); c.limb(j,(q[0]+d,84),5.6,4.8,('terno','pret','cob')[fase-1],k+(.8 if fase==2 else 0)); fase==2 and c.f([(j[0]-4,j[1]-5),(j[0]+5,j[1]-5),(j[0]+6,j[1]+2),(j[0],j[1]+5),(j[0]-5,j[1]+1)],'au',k*.6+.3,3); c.f([(q[0]+d-6,91),(q[0]+d-5,84),(q[0]+d+4,83),(q[0]+d+12,89),(q[0]+d+12,91)],'pret',k*.6+1,3)
    # macacao de frentista gasto por baixo da armadura
    n=g.n; c.limb((o[0]-15,o[1]-4),((o[0]-15+n[0])/2-3,(o[1]+n[1])/2+3),7,6,'cob' if fase>1 else 'terno',-.7); c.limb(((o[0]-15+n[0])/2-3,(o[1]+n[1])/2+3),n,5.8,5,('terno','pret','dem')[fase-1],.4 if fase>1 else -.4)
    for t in(40,75,110,150): c.limb(n,pol(*n,t,8),1.8,.9,'bone',.4)
    c.e(*n,5,4.8,'dem',.1,3)
    m=c.f([(o[0]-19,o[1]-9),(o[0]-4,o[1]-13),(o[0]+14,o[1]-11),(o[0]+19,o[1]-2),(o[0]+15,o[1]+9),(q[0]+13,q[1]+5),(q[0]-13,q[1]+5),(o[0]-17,o[1]+8)],'cob',-.4,14)
    c.l([(o[0]+3,o[1]-10),(q[0]+2,q[1]+4)],1.4,'cob',0,m); c.l([(o[0]-18,o[1]+9),(o[0]+17,o[1]+9)],2.6,'ama',2,m)
    c.f([(o[0]+7,o[1]-3),(o[0]+15,o[1]-4),(o[0]+15,o[1]+3),(o[0]+7,o[1]+4)],'lin',.2,2,False); c.l([(o[0]+9,o[1]+.4),(o[0]+13,o[1])],1.2,'crm',2)
    if fase==2:
     # meia couraca rachada
     z=c.f([(o[0]-18,o[1]-10),(o[0]-2,o[1]-13),(o[0]+3,o[1]-8),(o[0],o[1]-1),(o[0]+4,o[1]+4),(o[0]-2,o[1]+13),(o[0]-15,o[1]+11)],'pret',1,7); c.l([(o[0]-17,o[1]-8),(o[0]-2,o[1]-11)],1.5,'au',3,z); c.l([(o[0]-6,o[1]-9),(o[0]-9,o[1]),(o[0]-5,o[1]+5)],1.1,'brs',2,z)
    if fase==1:
     P=paleto(g,'terno','lin','capa',True,.2); c.f([(o[0]+9,o[1]+2),(o[0]+17,o[1]+1),(o[0]+17,o[1]+9),(o[0]+9,o[1]+10)],'lin',.8,1,False); c.l([(o[0]+11,o[1]+4),(o[0]+15,o[1]+4)],1.4,'cob',2); c.l([(o[0]+11,o[1]+7),(o[0]+15,o[1]+7)],1,'coal',1)
    if fase<3:
     c.f([(q[0]-14,q[1]),(q[0]+13,q[1]),(q[0]+14,q[1]+6),(q[0]-14,q[1]+7)],'au',.1,3,False); c.e(q[0]+3,q[1]+3,4.6,4.4,'dem',.8,3); c.px(q[0]+1.6,q[1]+2.4,'brs',4); c.px(q[0]+4.6,q[1]+2.4,'brs',4)
     c.f([(q[0]-2,q[1]+7),(q[0]+8,q[1]+7),(q[0]+7-s*.4,q[1]+18),(q[0]+2-s*.4,q[1]+15)],'capa',.6,3)
    else:
     c.l([(q[0]-13,q[1]+2),(q[0]+13,q[1]+2)],3,'hrD',2); c.e(q[0]+3,q[1]+2,2.4,2.2,'st',.8,2); c.f([(q[0]-14,q[1]+4),(q[0]-7,q[1]+4),(q[0]-8,q[1]+15),(q[0]-13,q[1]+13)],'verm',.5,3)
    # gola de pele
    for t in range(8 if fase<3 else 0): c.e(o[0]-16+t*4.4,o[1]-10+(abs(t-3.5)-3)*.8,4,3.6,'pap',.3-(t%2)*.5,3)
    # cabeca
    x,y=g.h
    c.f([(x+6,y-9),(x+12,y-8),(x+22,y-10),(x+27,y-20),(x+24,y-25),(x+17,y-16)] if fase<3 else [(x+6,y-9),(x+12,y-8),(x+18,y-9),(x+20,y-14),(x+17,y-12),(x+16,y-15)],'pret',1.4,3)
    c.f([(x-9,y-1),(x-22,y-6-s*.3),(x-11,y+6)],'dem',-.2,3)
    c.f([(x-13,y-3),(x-8,y-13),(x+3,y-14),(x+12,y-8),(x+13,y+1),(x+11,y+9),(x+5,y+14),(x-3,y+12),(x-10,y+6)],'dem',.4,11)
    c.f([(x+10.6,y-1),(x+16,y+4),(x+10.6,y+5)],'dem',.9,3)
    for a,w in((x+2.6,3.4),(x+9.4,2.8)):
        if g.dor: xis(c,a,y-1,2.4)
        else: c.flat(c.ell(a,y-1,w,2.8),'coal',0); c.flat(c.ell(a+.3,y-.8,w-.9,1.8),'brs',3 if i<2 else 4); c.px(a+.8,y-1,'brs',5)
    c.l([(x-2,y-7),(x+6,y-3.6)],2.2,'pret',0); c.l([(x+7,y-3.6),(x+14,y-6.4)],2.2,'pret',0)
    j=g.j;
    c.f([(x-8,y+5),(x-2,y+7),(x+5,y+9.4),(x+12,y+7),(x+11,y+13),(x+7,y+20),(x+4,y+17),(x+1,y+21),(x-3,y+15)],'pret',1.2,5); c.flat(c.ell(x+6.6,y+8,4.4,1+j*.45),'coal',0)
    for a in(3.4,10): c.f([(x+a-1.2,y+8.6),(x+a+1.2,y+8.6),(x+a,y+4.6)],'bone',1.2,1,False)
    c.f([(x-6,y-9),(x-12,y-9),(x-21,y-13),(x-25,y-22),(x-21,y-28),(x-16,y-18),(x-5,y-14)],'pret',1.9,4)
    # coroa torta de ouro
    x0,y0=x,y; x,y=(x-3,y+3) if fase==3 else (x,y); tr=lambda P:[(x+(p-x)*.94-(d-y)*-.34,y-2+(d-y)*.94+(p-x)*-.34) for p,d in P] if fase==3 else P
    c.f(tr([(x-9,y-8),(x-11,y-19),(x-6,y-14),(x-2,y-22),(x+2,y-15),(x+8,y-21),(x+9,y-14),(x+14,y-16),(x+12,y-7),(x+2,y-10)]),'au',.7,4,False); [c.px(*tr([(x+u,y+v)])[0],k,w) for u,v,k,w in((2,-12,'crm',4),(3,-12,'crm',3),(2,-11,'crm',2),(-5,-12,'azul',4),(9,-11,'azul',4))]; x,y=x0,y0
    # cetro: bico de bomba de gasolina com lamina de fogo
    a=g.a; n=a+90; e=lambda d,k:pol(*pol(*X,a,d),n,k)
    barra(c,*X,a,-12,14,2.6,2.6,'coal',1); c.f([e(-6,3),e(-5,8),e(6,8),e(7,3)],'coal',.6,1,False); c.flat(c.poly([e(-3.6,3.4),e(-3.2,6.2),e(4,6.2),e(4.6,3.4)],False)&~c.ell(*X,0.1),'coal',4)
    c.f([e(11,-4.6),e(20,-4.6),e(20,4),e(11,4.6)],'verm',.7,3,False); c.f([e(19,-2.4),e(29,-2),e(33,2),e(31,4),e(27,1.6),e(19,2)],'st',.8,3,False)
    t=e(33,3);
    if i in(0,1,5): fogo(c,t[0],t[1]+1,.42,1,'brs')
    if i==2: fogo(c,t[0],t[1]+5,.85,-3,'brs')
    if i in(3,4):
        for k in range(5): w=4+k*1.5; z=pol(*t,a+(4 if i==3 else -3)*k,2+k*4.2); c.flat(c.ell(min(122,z[0]),z[1],w*.62,w*.62),'brs',1)
        for k in range(5): z=pol(*t,a+(4 if i==3 else -3)*k,1+k*3.8); c.flat(c.ell(min(121,z[0]),z[1],2+k*.6,2+k*.6),'brs',3)
        c.flat(c.ell(*pol(*t,a,3),1.8,1.8),'brs',5)
    om=(o[0]+16,o[1]-4); cot=((om[0]+X[0])/2,(om[1]+X[1])/2+5); c.limb(om,cot,7,6,'cob' if fase>1 else 'terno',.2); c.limb(cot,X,6,5,('terno','pret','dem')[fase-1],(.4,1.2,.4)[fase-1]); c.e(*X,5,4.8,'dem',.8,3)
    for k in(-2,1): c.f([(X[0]+k+2,X[1]-3+k),(X[0]+k+6,X[1]-1+k),(X[0]+k+2,X[1]+k)],'bone',.8,1,False)
    if fase!=2: return c.out()
    z=c.e(o[0]-16,o[1]-7,9.4,7.4,'pret',1.4,7)
    for t in(-6,0,6): c.f([(o[0]-16+t-2,o[1]-12),(o[0]-16+t+2,o[1]-12),(o[0]-17+t*1.3,o[1]-20+abs(t)*.4)],'bone',.6,2,False)
    c.l([(o[0]-24,o[1]-3),(o[0]-8,o[1]-3)],1.4,'au',3,z)
    return c.out()

def expedito(i):
    """o frentista, sem chifre e sem coroa; 0 e 1 parado, 2 olhando o relogio"""
    g=G(0,1.0,{0:dict(y=i%2,m=((14,14),(14,14),(12,3))[i],n=(-14,14))}); g.dor=False; g.bravo=False; g.i=i; c=g.c; o,q=g.o,g.q
    pernas(g,'cob','coal'); braco(g,(o[0]-12,o[1]-2),g.n,'cob',5,'bron',-.4,3)
    m=c.f([(o[0]-15,o[1]-7),(o[0]-2,o[1]-11),(o[0]+13,o[1]-7),(o[0]+14,o[1]+5),(q[0]+12,q[1]+5),(q[0]-13,q[1]+5),(o[0]-15,o[1]+6)],'cob',.3,11)
    c.f([(o[0]-4,o[1]-10),(o[0]+9,o[1]-10),(o[0]+4,o[1]-2)],'lin',.6,2,False); c.l([(o[0]+4,o[1]-2),(q[0]+3,q[1]+4)],1.2,'cob',0,m); c.l([(o[0]-15,o[1]+9),(o[0]+14,o[1]+9)],2.4,'ama',2,m)
    c.f([(o[0]+7,o[1]),(o[0]+13,o[1]),(o[0]+13,o[1]+6),(o[0]+7,o[1]+6)],'lin',.8,1,False); c.l([(o[0]+8.6,o[1]+3),(o[0]+11.6,o[1]+3)],1,'crm',2)
    c.l([(q[0]-12,q[1]+4),(q[0]+12,q[1]+4)],2.6,'hrD',2); c.f([(q[0]-13,q[1]+5),(q[0]-7,q[1]+5),(q[0]-8,q[1]+15),(q[0]-12,q[1]+13)],'verm',.5,3)
    hx,hy=g.h; cabelo(g,[(-11,6),(-13,-4),(-9,-10),(-5,-6),(-7,4)],'gris',.4); rosto(g,'bron',1.0,'lin','gris');
    c.f([(hx,hy+4.4),(hx+6,hy+2.8),(hx+13,hy+4.4),(hx+12,hy+7),(hx+6,hy+6),(hx+1,hy+7.4)],'gris',1,2); c.l([(hx+3,hy+8.6),(hx+6,hy+9.4),(hx+9,hy+8.2)],1.2,'coal',0)
    c.f([(hx-12,hy-5),(hx-12,hy-12),(hx-5,hy-17),(hx+5,hy-16),(hx+11,hy-10),(hx+11,hy-6),(hx,hy-5)],'verm',.7,6); c.f([(hx+5,hy-9),(hx+13,hy-9),(hx+20,hy-5.4),(hx+12,hy-4.6),(hx+4,hy-5)],'verm',1.3,2); c.f([(hx+1,hy-14),(hx+7,hy-13),(hx+7,hy-9),(hx+1,hy-9)],'lin',.8,1,False)
    X=g.m; braco(g,(o[0]+11,o[1]-3),X,'cob',5,'bron',.6,5 if i<2 else 9)
    if i==2: c.e(X[0]-3,X[1]+4,2.8,2.6,'au',1,2)
    return c.out()

GENERAIS={'tarkrysio':tarkrysio,'seu_completa':completa,'rito_jogos':rito,'tonho_strala':tonho,'vraunelas':vraunelas,'tokinho':tokinho,'bolsolauro':bolsolauro,'hepson':hepson,'cariri':cariri}
# O Expedito, depois da luta, tem so tres quadros e mora com os personagens do mapa.
GENERAIS['expedito']=expedito
# O Rei daqui so serve aos retratos; a folha de batalha sai de rei_demonio.py.
BUSTOS={'rei_demonio':lambda i:rei(i,1),'rei_demonio_3':lambda i:rei(i,3)}
def quadros(nome): return 3 if nome=='expedito' else 6
def quadro(p): return (GENERAIS|BUSTOS)[p[0]](p[1])
def retrato(im,x,y):
    """busto do quadro parado, ampliado duas vezes; a ponta do cetro fica de fora"""
    b=im.crop((x,y,x+48,y+48)); b.paste((0,0,0,0),(45,24,48,48)); return b.resize((96,96),0)
RETRATOS={'rei_demonio':('rei_demonio',30,0),'rei_cansado':('rei_demonio_3',30,0),'expedito':('expedito',30,5)}
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); nomes=sys.argv[2:] or list(GENERAIS)
    with Pool(min(6,os.cpu_count() or 1)) as p: prontos=iter(p.map(quadro,[(n,i) for n in nomes for i in range(quadros(n))],2))
    for nome in nomes:
        q=quadros(nome); b=Image.new('RGBA',(W*q,H)); [b.paste(next(prontos),(i*W,0)) for i in range(q)]
        b.save(f'{saida}/../npcs/{nome}.png' if nome=='expedito' and len(sys.argv)<2 else f'{saida}/{nome}.png')
    if len(sys.argv)<2:
        for nome,(folha,x,y) in RETRATOS.items(): retrato(quadro((folha,0)),x,y).save(f'{saida}/../retratos/{nome}.png')
