"""Generais demonio em tamanho de chefe: Tarkrysio, Seu Completa, Rito Jogos, Tonho Strala, Vraunelas e Tokinho. 12 quadros de 256x176 (ver tools/quadros.py), pe a 4 px da borda.
Saem daqui tambem os efeitos do tigre (6 quadros de 120x76), da garra de raiz (4 de 76x64) e da carteira de trabalho (8 de 40x40).
Uso: python3 tools/generais_grandes.py [pasta de saida] [nome...]"""
import os,sys
from condenado_e_olho import *
from inimigos_torre import unhas
WG,HG,GG,KG=256,176,150,.88      # KG: escala do desenho, para os chifres caberem embaixo da caixa de texto
R.update({
 'azm':hexs('06070f 0d1224 182240 283660 445684 7488b0'),
 'cad':hexs('14141a 30303a 565660 80807e aaa89c d2ccb8'),
 'gri':hexs('16181e 383c46 62666e 8e9296 babcba e4e4dc'),
 'tig':hexs('1a0806 4a180a 8a3410 c45a1c ec8c38 ffc878'),
 'mal':hexs('1c0608 4a0e12 80181c b02a26 d8523c f49070'),
 'our':hexs('2a1608 5e3a10 9c6c1e d0a038 f0d068 fff4b4'),
 'pcr':hexs('1e0e14 48222a 764038 a4644c cc8e68 ecbc92'),
 'mus':hexs('0a1412 14281f 24443a 3a6452 5c8a6e 94b894'),
 'oeo':hexs('040406 0c0c12 181822 2c2c3c 50506a 9a9ac0'),
 'ceu':hexs('04040e 0a0c26 141a48 24307c 4454b8 8c9cf0'),
 'neb':hexs('14062a 2e0e56 541a8c 8a34c4 c46cf0 f4b8ff'),
 'vaz':hexs('000004 020208 06060e 0c0c18 181828 303048'),
 'plb':hexs('1a0a08 4a1a10 8c3a1c cc6e2c f0a850 ffe0a0'),
})
def Gr(ox=16): c=S(WG,HG); c.g=(ox*KG,HG-5-GG*KG,KG); return c
def braco(c,s,p,dob,w,r,k):
    """ombro, cotovelo dobrado para o lado de dob, pulso"""
    dx,dy=p[0]-s[0],p[1]-s[1]; L=math.hypot(dx,dy) or 1; e=((s[0]+p[0])/2-dy/L*dob,(s[1]+p[1])/2+dx/L*dob)
    c.limb(s,e,w,w*.82,r,k); c.limb(e,p,w*.84,w*.6,r,k+.2); return e
def chifrao(c,p,r,q=.2,n=5):
    """chifre: lista de (x,y,largura) da raiz a ponta, com aneis"""
    e=[];d=[]
    for k,(x,y,w) in enumerate(p):
        a,b=p[max(0,k-1)],p[min(len(p)-1,k+1)]; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/L,(b[0]-a[0])/L; e.append((x+nx*w,y+ny*w)); d.append((x-nx*w,y-ny*w))
    m=c.f(e+d[::-1],r,q,n); [c.l([e[k],d[k]],1.2,r,1,m) for k in range(1,len(p)-1)]
def moedas(c,p,n):
    for k in range(n): c.e(p[0]+k*4.4-(k%2),p[1]+(k%3)*2.6,3.2,2.6,'our',.6,2); c.px(p[0]+k*4.4,p[1]+(k%3)*2.6,'our',5)

# ---------- Dodo: Tarkrysio, o carrasco que corta ----------
def cara_de_tigre(c,x,y,a0,j,dor=False):
    u=giro(x,y,a0); v=giro(*u(4,7),a0+j)
    for a in(-10,6): c.f([u(a-5,-10),u(a-3,-22),u(a+5,-12)],'tig',0,3)
    c.f([v(-6,-2),v(18,-1),v(17,7),v(6,11),v(-5,8)],'tig',-.6,4); c.flat(c.poly([u(0,5),u(22,3),v(17,0),v(2,2)],False),'sgu',1)
    m=c.f([u(-14,-4),u(-9,-14),u(5,-16),u(14,-9),u(25,-4),u(25,4),u(14,8),u(-2,10),u(-13,6)],'tig',.4,10)
    for a,b in((-5,-12),(1,-14),(-10,-4)): c.l([u(a,b),u(a+2,b+7)],2,'coal',1,m)
    for d in(12,17,22): dente(c,u(d,4),u(d-.6,12 if d!=17 else 9),1.8,.8,'bone'); 
    for d in(8,15): dente(c,v(d,0),v(d,-7),1.6,.6,'bone')
    c.e(*u(24,-3),3,2.4,'coal',.8,2)
    if not dor: brasa(c,*u(9,-5),5,2.6,'amb',18+a0)
def salto(i):
    """o tigre no ar, de boca aberta, com as patas da frente armadas"""
    c=S(120,76); e=(0,.4,.8,1,.7,.3)[i]; y=42-(0,3,6,7,4,0)[i]
    c.l(curva4([(30,y+2),(14,y+6),(6,y-8-e*4),(14,y-18-e*3)]),4.4,'tig',1)
    def perna(a,b,p,k): c.limb(a,b,6.4,4.8,'tig',k); c.limb(b,p,4.8,3.6,'tig',k); [dente(c,(p[0]+d*.4,p[1]+d*.5),(p[0]+d*.4+6,p[1]+d*.6+3),1.5,.8,'bone') for d in(-4,0,4)]
    perna((34,y+4),(24,y+14),(12-e*4,y+18+e*3),-.8); perna((68,y+4),(80,y+15),(92+e*6,y+13-e*3),-.8)
    m=c.f([(26,y-2),(36,y-11),(58,y-12),(78,y-9),(82,y+4),(70,y+12),(46,y+9),(30,y+10)],'tig',.2,11)
    for a in(36,46,56,66): c.l([(a,y-12),(a-3,y-2),(a+1,y+7)],2.2,'coal',1,m)
    perna((36,y+4),(30,y+17),(17-e*4,y+25+e*2),.3); perna((72,y+5),(85,y+20),(98+e*6,y+20-e*4),.3)
    cara_de_tigre(c,86,y-9,-6+e*4,14+e*22); return c.out()
def tigre(c,x,y,s,j,i):
    """fera de brasa agachada atras do dono"""
    c.l(curva4([(x-20,y+22),(x-40,y+18),(x-40,y-14-s*.4),(x-27,y-22-s*.6)]),5,'tig',1)
    m=c.f([(x-26,GG),(x-30,y+16),(x-20,y-4),(x+2,y-12),(x+22,y),(x+24,GG)],'tig',-.6,12)
    for a in(-18,-9,0,9): c.l([(x+a,y-6),(x+a-5,y+8),(x+a-2,y+18)],2.4,'coal',1,m)
    for a in(-14,10): c.limb((x+a,y+12),(x+a+4,GG-4),8,6,'tig',-.2); pata(c,x+a+5,GG,'tig',.1,.8)
    cara_de_tigre(c,x+15,y-5,s*.5,j,i==5)
def marreta(c,x,y,a,luz=0):
    u=giro(x,y,a); c.l([u(-26,0),u(44,0)],5,'mdr',2); [c.l([u(d,-2.6),u(d+3,2.6)],1.6,'fer',3) for d in(-20,-14,-8,-2)]; dente(c,u(-24,0),u(-36,0),3,.6,'fer')
    m=c.f([u(38,-25),u(62,-25),u(64,0),u(62,25),u(38,25),u(36,0)],'mal',.1,8,False)
    for z in(-1,1):
        c.f([u(35,z*24),u(65,z*24),u(67,z*33),u(33,z*33)],'our',-.4,4,False); [dente(c,u(d,z*32),u(d,z*42),3.4,.4,'fer') for d in(39,50,61)]
    c.l([u(44,-19),u(47,-6),u(42,3),u(48,18)],1.8,'mal',0,m); c.l([u(57,-15),u(54,2)],1.6,'mal',0,m); c.f([u(33,-6),u(67,-6),u(67,6),u(33,6)],'fer',.1,4,False); c.e(*u(50,0),4.4,4.4,'our',.4,3)
def tarkrysio(i):
    P=[dict(x=112,y=0,l=9,h=(0,0),m=(47,38),a=-44,n=(-30,38),p=(22,-24),r=0,j=5),dict(x=112,y=2,l=9,h=(0,1.6),m=(47,41),a=-43,n=(-30,41),p=(22,-24),r=4,j=8),
       dict(x=100,y=5,l=-8,h=(-3,0),m=(2,-34),a=-138,n=(-26,30),p=(26,-26),r=-8,j=16),dict(x=120,y=11,l=30,h=(7,5),m=(36,34),a=26,n=(-44,14),p=(38,-36),r=14,j=26),
       dict(x=118,y=10,l=25,h=(5,5),m=(36,38),a=32,n=(-40,24),p=(34,-33),r=8,j=12),dict(x=100,y=0,l=-13,h=(-7,-3),m=(50,26),a=-40,n=(-32,12),p=(15,-28),r=-12,j=22),
       dict(x=106,y=24,l=12,h=(5,12),m=(46,38),a=-34,n=(-28,40),p=(24,-26),r=2,j=16),dict(x=104,y=0,l=0,h=(0,2),m=(26,34),a=-80,n=(-24,30),p=(12,-12),r=0,j=18)]
    P=pose(P,i); fim=queda(i); c=Gr(); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,96+y); o=(x+l*.8,54+y); hx,hy=o[0]+9+P['h'][0]+l*.25,o[1]-39+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    if fim==2: c.af=tomba(x,GG,-87,58,-20)
    else: tigre(c,43,112+(P['y']>0)*1,r*.8,P['j']*(1.2 if i==3 else .5),i)
    if i==2: marreta(c,*M,P['a'])
    # casaca comprida em farrapos
    c.f([(o[0]-24,o[1]-10),(o[0]+14,o[1]-12),(q[0]+18,q[1]),(q[0]+14-r*.5,q[1]+36),(q[0]+4-r*.6,q[1]+22),(q[0]-6-r,q[1]+45),(q[0]-14-r,q[1]+26),(q[0]-27-r*1.5,q[1]+43),(q[0]-29-r,q[1]+14),(o[0]-28,o[1]+14)],'azm',-1,12)
    s=(o[0]-21,o[1]-6); braco(c,s,N,9,9,'azm',-.8); unhas(c,N,84+r,'cad',-.4,1.15)
    if fim!=2: moedas(c,(N[0]-7,N[1]+12),4)
    for d,k in((P['p'][0],-1),(P['p'][1],0)):
        a_=(q[0]+(8 if k<0 else -8),q[1]+2); jo=(q[0]+d*.75+9,q[1]+(GG-q[1])*.46); t=(q[0]+d,GG-9); c.limb(a_,jo,11.5,8,'azm',k); c.limb(jo,t,8,5.4,'azm',k); c.f([(t[0]-9,GG-20),(t[0]+8,GG-21),(t[0]+6,GG-10),(t[0]+2,GG-14),(t[0]-3,GG-8),(t[0]-7,GG-13)],'azm',k+.2,3); pata(c,t[0],GG,'cad',k*.6,1.15)
    # tronco: paleto, camisa manchada, gravata de forca
    m=c.f([(o[0]-29,o[1]-10),(o[0]-14,o[1]-22),(o[0]+14,o[1]-21),(o[0]+27,o[1]-9),(o[0]+23,o[1]+12),(q[0]+16,q[1]-4),(q[0]+17,q[1]+9),(q[0]-17,q[1]+10),(q[0]-16,q[1]-4),(o[0]-26,o[1]+14)],'azm',.2,16)
    v=c.f([(o[0]-1,o[1]-20),(o[0]+17,o[1]-19),(o[0]+18,o[1]),(q[0]+10,q[1]+2),(q[0]+3,q[1]-2)],'gri',-.2,6); c.flat(c.poly([(o[0]+8,o[1]+12),(o[0]+18,o[1]+4),(q[0]+12,q[1]+4),(q[0]+5,q[1])])&v,'sgu',1)
    c.f([(o[0]-3,o[1]-22),(o[0]+2,o[1]-19),(q[0]+5,q[1]-3),(q[0]-3,q[1]-2),(o[0]-13,o[1]-2),(o[0]-7,o[1]-6),(o[0]-14,o[1]-11)],'azm',1,4); c.l([(o[0]+2,o[1]-19),(q[0]+5,q[1]-3)],1.3,'azm',0)
    c.f([(o[0]+5,o[1]-17),(o[0]+12,o[1]-17),(o[0]+11,o[1]-11),(o[0]+15-r*.3,o[1]+13),(o[0]+9-r*.5,o[1]+22),(o[0]+4-r*.4,o[1]+13),(o[0]+7,o[1]-11)],'sgu',.1,4)
    for k in range(7): t=k/6; c.e(q[0]-16+t*32,q[1]+1+6*math.sin(t*3.1),3.6,3.4,'our',.3,2); c.px(q[0]-16+t*32,q[1]+1+6*math.sin(t*3.1),'our',5)
    c.f([(q[0]-12,q[1]+8),(q[0]+3,q[1]+8),(q[0]+5-r*.3,q[1]+24),(q[0]-4-r*.4,q[1]+20),(q[0]-10-r*.4,q[1]+30)],'azm',.4,5)
    # cabeca: rosto cavado, cabelo grisalho para tras, chifres de carneiro
    c.limb((o[0]+3,o[1]-16),(hx-3,hy+9),9.4,8,'cad',-.7); u=giro(hx,hy,l*.5); w=giro(*u(1,9),l*.5+P['j'])
    c.f([(o[0]-6,o[1]-20),(o[0]+3,o[1]-29),(o[0]+8,o[1]-18),(o[0]+1,o[1]-12)],'gri',.2,3)
    chifrao(c,[(*u(4,-13),5),(*u(4,-25),5),(*u(12,-34),3.8),(*u(24,-33),2.4),(*u(30,-25),.4)],'cad',-.8)
    c.flat(c.poly([u(0,9),u(19,7),w(17,3),w(2,4)],False),'sgu',0); c.f([w(-8,-3),w(2,4),w(18,1),w(19,7),w(11,14),w(-3,11)],'cad',0,6); [dente(c,w(d,3),w(d,-4.6),1.6,.7,'osc') for d in(6,11,16)]
    m=c.f([u(-14,-4),u(-11,-15),u(0,-20),u(12,-17),u(18,-8),u(17,-3),u(25,3),u(20,7),u(17,10),u(5,9),u(-3,11),u(-12,8)],'cad',.6,11); [dente(c,u(d,8),u(d+.6,15 if d in(8,17) else 12),1.7,.9,'osc') for d in(4,8,13,17)]
    c.flat(c.poly([u(-2,3),u(6,5),u(4,9),u(-4,8)])&m,'cad',1); [c.l([u(3,-14+k*3),u(14,-13+k*3)],1.1,'cad',1,m) for k in(0,1)]; c.l([u(12,5),u(18,8)],1.3,'cad',1,m)
    for a,b,k in((4,-3,4.4),(14,-3,3.4)):
        c.flat(c.ell(*u(a,b),k*1.4,k*1.05),'coal',0)
        if i==5: xis(c,*u(a,b),3,'mal',4)
        else: d=1 if a<8 else -1; c.flat(c.poly([u(a-k,b-d*2),u(a+k,b+d*2),u(a+1,b+3)],False),'fire',2); c.flat(c.ell(*u(a+d,b+.6),1.7,1.3),'fire',4)
    c.f([u(-3,-9),u(8,-5),u(9,-2),u(-4,-5)],'gri',.2,2,False); c.f([u(9,-5),u(19,-9),u(18,-5),u(10,-2)],'gri',.2,2,False)
    c.f([u(13,-17),u(4,-25),u(-9,-23),u(-19,-13),u(-24,1-r*.2),u(-31,8-r*.4),u(-18,10),u(-13,3),u(-10,-7),u(0,-13)],'gri',.5,6); [c.l([u(6-k*5,-20+k*2),u(-8-k*4,-13+k*6)],1.2,'gri',1) for k in range(3)]
    chifrao(c,[(*u(-6,-14),6.4),(*u(-13,-25),6.2),(*u(-27,-28),5.2),(*u(-36,-19),4),(*u(-34,-8),2.4),(*u(-27,-5),.4)],'cad',.2)
    # ombreira com pontas e braco da marreta
    if i!=2 and fim!=2: marreta(c,*M,P['a'])
    s=(o[0]+23,o[1]+1) if i!=2 else (o[0]+20,o[1]-8); braco(c,s,M,10 if i!=2 else -12,10.4,'azm',.5); c.f([(s[0]-13,s[1]-7),(s[0]-2,s[1]-14),(s[0]+11,s[1]-8),(s[0]+13,s[1]+4),(s[0]+4,s[1]+1),(s[0]-9,s[1]+5)],'fer',.4,6); [dente(c,(s[0]+a,s[1]-7+b),(s[0]+a+d,s[1]-14+b*1.4),2.8,.5,'fer') for a,b,d in((-1,-3,4),(7,0,8),(11,6,10))]
    if fim==2: marreta(c,M[0]+10,M[1]+22,-90)
    unhas(c,M,P['a']+30,'cad',.6,1.2); return c.out()

# ---------- Binga: Seu Completa, a barriga que nunca enche ----------
def bicao(c,x,y,a,ab=0):
    """bico de bomba usado como gancho"""
    u=giro(x,y,a); c.f([u(-10,-6),u(16,-8),u(20,-3),u(20,5),u(-10,5)],'mal',.3,5); c.f([u(-6,5),u(12,5),u(9,17),u(-4,15)],'fer',-.2,3); c.flat(c.poly([u(-2,7),u(7,7),u(5,13),u(-1,12)],False),'coal',0)
    c.l([u(18,0),u(36,-2),u(48,8)],6.4,'fer',2); c.l([u(18,-2),u(36,-4)],1.6,'fer',5); dente(c,u(45,4),u(58,20),4,.7,'fer'); [dente(c,u(d,-5),u(d+2,-13),2.4,.4,'fer') for d in(24,31)]
def completa(i):
    P=[dict(x=106,y=0,l=4,h=(0,0),m=(56,16),a=-28,n=(-46,38),p=(30,-30),r=0,b=8),dict(x=106,y=2,l=4,h=(0,2),m=(56,19),a=-26,n=(-46,41),p=(30,-30),r=4,b=13),
       dict(x=96,y=5,l=-7,h=(-3,1),m=(52,-28),a=-84,n=(-44,30),p=(32,-32),r=-8,b=22),dict(x=118,y=9,l=15,h=(6,4),m=(64,8),a=14,n=(-50,14),p=(38,-42),r=14,b=34),
       dict(x=114,y=8,l=11,h=(4,4),m=(60,20),a=22,n=(-48,26),p=(36,-38),r=8,b=18),dict(x=94,y=1,l=-11,h=(-6,-2),m=(48,2),a=-50,n=(-46,16),p=(24,-36),r=-12,b=26),
       dict(x=100,y=18,l=6,h=(4,10),m=(48,30),a=0,n=(-42,42),p=(34,-32),r=2,b=16),dict(x=100,y=0,l=0,h=(0,0),m=(40,30),a=0,n=(-40,30),p=(28,-28),r=0,b=10)]
    P=pose(P,i); fim=queda(i); c=Gr(); x,y,l,r,b=P['x'],P['y'],P['l'],P['r'],P['b']; q=(x,94+y); o=(x+l*.8,52+y); hx,hy=o[0]+10+P['h'][0]+l*.3,o[1]-28+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    if fim==2:      # esvaziou: pele murcha numa poca de oleo, com o bone em cima
        c.f([(12,GG),(32,GG-6),(150,GG-7),(196,GG-3),(206,GG)],'oeo',.4,4); m=c.f([(34,GG-2),(38,GG-18),(62,GG-34),(94,GG-30),(122,GG-37),(148,GG-20),(162,GG-3)],'pcr',.1,10); [c.l([(a,GG-27),(a+7,GG-14),(a+2,GG-4)],1.6,'pcr',0,m) for a in(60,84,108,130)]
        for k in range(9): dente(c,(62+k*8,GG-9+(k%2)*2),(63+k*8,GG-20+(k%2)*3),2.6,.5,'osc')
        c.f([(104,GG-32),(107,GG-49),(122,GG-54),(136,GG-46),(139,GG-36)],'mal',.4,7); c.f([(134,GG-42),(157,GG-37),(158,GG-32),(136,GG-34)],'mal',.9,3); bicao(c,176,GG-13,8); return c.out()
    # mangueira que sai do ombro, passa por tras e alimenta a barriga
    tent(c,[(o[0]-22,o[1]-8),(o[0]-64,o[1]-34-r*.5),(o[0]-74,q[1]+10),(q[0]-34,q[1]+16)],5,5,'oeo',.5)
    s=(o[0]-30,o[1]+2); e=braco(c,s,N,9,12,'pcr',-1); g=giro(N[0]-2,N[1]+4,r*.6)
    c.f([g(-16,2),g(12,2),g(17,9),g(17,38),g(-16,38)],'mal',-.2,6,False); c.l([g(-9,12),g(10,32)],3,'mal',0); c.l([g(10,12),g(-9,32)],3,'mal',0); c.f([g(-14,30),g(17,24),g(17,38),g(-16,38)],'oeo',.2,4,False); [c.l([g(a,37),g(a+1,37+h+r*.3)],2.6,'oeo',2) for a,h in((-9,9),(3,14),(12,7))]; unhas(c,N,88,'pcr',-.4,1.25)
    for d,k in((P['p'][0],-.9),(P['p'][1],.1)):
        a_=(q[0]+(14 if k<0 else -14),q[1]+18); jo=(q[0]+d+5,q[1]+(GG-q[1])*.62); t=(q[0]+d,GG-9); c.limb(a_,jo,16,12,'pcr',k); c.limb(jo,t,11,8.4,'pcr',k); c.f([(a_[0]-17,a_[1]-6),(a_[0]+16,a_[1]-6),(jo[0]+13,jo[1]-1),(jo[0]+6,jo[1]+5),(jo[0],jo[1]-1),(jo[0]-6,jo[1]+7),(jo[0]-13,jo[1])],'cou',k*.7-.3,7); pata(c,t[0]-1,GG,'pcr',k*.6,1.5)
    # corpo: barriga aberta numa boca
    B=(q[0]+3,q[1]-8); m=c.f([(o[0]-36,o[1]-2),(o[0]-20,o[1]-17),(o[0]+18,o[1]-17),(o[0]+36,o[1]-3),(B[0]+46,B[1]-6),(B[0]+47,B[1]+18),(B[0]+31,B[1]+36),(B[0]-28,B[1]+37),(B[0]-46,B[1]+18),(B[0]-45,B[1]-8)],'pcr',.15,22)
    for p in(((-39,-3),(-33,8),(-37,20)),((40,-9),(36,4),(41,16)),((-22,33),(-26,24),(-36,22))): c.l([(B[0]+a_,B[1]+b_) for a_,b_ in p],1.7,'sgu',2,m)
    # trapos da camisa listrada
    t=c.f([(o[0]-38,o[1]),(o[0]-20,o[1]-18),(o[0]+18,o[1]-18),(o[0]+38,o[1]),(B[0]+44,B[1]-12),(B[0]+34,B[1]-17),(B[0]+30,B[1]-9),(B[0]+17,B[1]-24),(B[0]+2,B[1]-17),(B[0]-10,B[1]-25),(B[0]-22,B[1]-12),(B[0]-30,B[1]-18),(B[0]-38,B[1]-4),(B[0]-44,B[1]-10)],'mus',-.1,12); [c.l([(o[0]-40,o[1]-7+k*8),(o[0],o[1]-4+k*8),(o[0]+42,o[1]-7+k*8)],2.6,'our',2,t) for k in range(4)]
    u=giro(B[0]+2,B[1]+8,l*.3); g_=b*.55
    c.f([u(-36,-4),u(-20,-15-g_*.5),u(4,-18-g_*.6),u(26,-14-g_*.5),u(38,-3),u(27,15+g_*.5),u(4,20+g_*.6),u(-22,15+g_*.5)],'sgu',.3,6); a1=[u(-31,-3),u(-17,-10-g_*.45),u(4,-12-g_*.55),u(23,-9-g_*.45),u(33,-2)]; b1=[u(23,9+g_*.45),u(4,13+g_*.55),u(-18,9+g_*.45)]
    f=c.flat(c.poly(a1+b1),'oeo',0); c.flat(c.ell(*u(2,7+g_*.4),21,7+g_*.2)&f,'amb',1); c.flat(c.ell(*u(3,10+g_*.4),13,4)&f,'amb',2); [c.e(*u(a_,5-r*.2+(k%2)*4),2,2,'amb',.6,1) for k,a_ in enumerate((-10,2,12))]
    for k in range(8): z=-26+k*7.6; h=1-(z/40)**2; dente(c,u(z,-5-(5+g_*.5)*h),u(z+1,-5-(5+g_*.5)*h+11+(k%2)*5),3.2,.5,'osc')
    for k in range(7): z=-22+k*7.8; h=1-(z/40)**2; dente(c,u(z,4+(8+g_*.52)*h),u(z,4+(8+g_*.52)*h-10-(k%2)*4),3,.2,'osc')
    [c.l([u(a_,15+g_*.5),u(a_-1,25+g_*.5+h+r*.3)],2.8,'oeo',2) for a_,h in((-13,7),(5,13),(17,5))]
    # cabeca afundada nos ombros, bone, bigode
    v=giro(hx,hy,l*.5); w=giro(*v(0,8),l*.5+b*.5); c.f([(hx-22,hy+20),(hx-13,hy+3),(hx+12,hy+3),(hx+22,hy+20)],'pcr',-.5,7)
    c.flat(c.poly([v(0,8),v(18,7),w(16,3),w(1,4)],False),'sgu',0); c.f([w(-8,-3),w(2,4),w(17,1),w(19,7),w(9,14),w(-6,11)],'pcr',.1,6); [dente(c,w(d,3),w(d,-4),1.7,.6,'osc') for d in(6,11,16)]
    m=c.f([v(-15,-5),v(-10,-15),v(10,-15),v(17,-7),v(24,0),v(23,6),v(16,8),v(0,9),v(-13,8)],'pcr',.6,10)
    for a_,k in((4,4.4),(14,3.4)):
        c.flat(c.ell(*v(a_,-3),k*1.4,k),'coal',0)
        if i==5: xis(c,*v(a_,-3),3,'amb',3)
        else: d=1 if a_<8 else -1; c.flat(c.poly([v(a_-k,-3-d*2),v(a_+k,-3+d*2),v(a_+1,0)],False),'amb',2); c.flat(c.ell(*v(a_+d,-2.4),1.7,1.3),'amb',4)
    c.f([v(3,4),v(12,2),v(22,4),v(27,12+r*.2),v(19,8),v(12,9),v(5,8),v(-3,15+r*.2),v(-1,7)],'pelo',.2,4)
    for z in((4,-13),( -8,-12)): sg=1 if z[0]>0 else -1; chifrao(c,[(*v(*z),5),(*v(z[0]+sg*5,z[1]-14),4.4),(*v(z[0]+sg*13,z[1]-24),3),(*v(z[0]+sg*12,z[1]-36),.4)],'osc',-.2 if sg>0 else .3)
    c.f([v(-18,-4),v(-18,-13),v(-9,-22),v(6,-21),v(15,-12),v(14,-8),v(-4,-7)],'mal',.3,8); c.f([v(6,-13),v(20,-12),v(33,-5),v(32,-2),v(18,-6),v(5,-7)],'mal',.8,3); c.l([v(-15,-9),v(4,-10),v(14,-9)],1.8,'mal',0); c.f([v(-12,-19),v(-6,-14),v(-10,-10)],'coal',.3,2,False)
    # braco da frente com o bico
    s=(o[0]+35,o[1]+9) if i!=2 else (o[0]+34,o[1]+3); tent(c,[(M[0]-8,M[1]+2),(M[0]-22,M[1]+34),(o[0]+18,q[1]+34),(q[0]+34,q[1]+6)],4,4,'oeo',.7); bicao(c,*M,P['a'])
    braco(c,s,M,9 if i!=2 else -9,13,'pcr',.4); c.f([(s[0]-14,s[1]-9),(s[0]+1,s[1]-15),(s[0]+14,s[1]-6),(s[0]+16,s[1]+7),(s[0]+9,s[1]+4),(s[0]+4,s[1]+12),(s[0]-3,s[1]+5),(s[0]-11,s[1]+9)],'mus',.5,7); unhas(c,M,P['a']+20,'pcr',.6,1.3)
    if i==3: z=giro(*M,P['a'])(58,20); [c.e(z[0]+a_,z[1]+b_,w_,w_,'oeo',.8,2) for a_,b_,w_ in((4,2,4),(12,8,3),(9,16,2.4),(20,14,2))]
    return c.out()

# ---------- Daniel: Rito Jogos, o vazio que sorri ----------
def planeta(c,p,k,r,s=0,anel=None):
    if anel: c.l(curva4([(p[0]-k*2,p[1]+k*.7),(p[0]-k,p[1]-k*.5),(p[0]+k,p[1]-k),(p[0]+k*2,p[1]-k*.7)]),2.4,anel,2)
    m=c.e(*p,k,k,r,.2,k*.9); c.l([(p[0]-k*.7,p[1]-k*.5),(p[0]-k*.1,p[1]-k*.1),(p[0]-k*.3,p[1]+k*.4),(p[0]+k*.3,p[1]+k*.8)],1.8,'fire',2,m); c.l([(p[0]-k*.1,p[1]-k*.1),(p[0]+k*.6,p[1]-k*.3)],1.4,'fire',3,m)
    if anel: c.l(curva4([(p[0]-k*2,p[1]+k*.7),(p[0]-k,p[1]+k),(p[0]+k,p[1]+k*.4),(p[0]+k*2,p[1]-k*.7)]),2.8,anel,4)
def estrelas(c,m,x0,y0,x1,y1,n,sem):
    g=np.random.RandomState(sem)
    for k in range(n):
        x,y=x0+g.rand()*(x1-x0),y0+g.rand()*(y1-y0); z=1.3 if k%4==0 else .7; c.flat(c.ell(x,y,z,z)&m,'gel' if k%3 else 'neb',4)
def rito(i):
    P=[dict(x=112,y=-3,l=5,h=(0,0),m=(50,18),n=(-44,20),r=0,j=0,f=0),dict(x=112,y=-7,l=5,h=(0,-1),m=(50,16),n=(-44,23),r=4,j=1,f=0),
       dict(x=102,y=-9,l=-7,h=(-3,-1),m=(43,-42),n=(-44,-30),r=-8,j=4,f=.4),dict(x=122,y=0,l=22,h=(8,4),m=(62,16),n=(-54,2),r=14,j=9,f=1),
       dict(x=118,y=-2,l=15,h=(5,3),m=(56,24),n=(-50,14),r=8,j=3,f=.3),dict(x=100,y=-4,l=-12,h=(-7,-3),m=(42,4),n=(-44,4),r=-12,j=6,f=0),
       dict(x=106,y=16,l=8,h=(4,8),m=(42,30),n=(-38,34),r=2,j=3,f=0),dict(x=104,y=20,l=4,h=(2,6),m=(40,30),n=(-38,30),r=0,j=3,f=0)]
    P=pose(P,i); fim=queda(i); c=Gr(); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,98+y); o=(x+l*.8,56+y); hx,hy=o[0]+7+P['h'][0]+l*.2,o[1]-35+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    if fim==2:      # colapsou: casaco vazio no chao e um buraco negro se fechando
        m=c.f([(20,GG),(34,GG-12),(66,GG-20),(92,GG-14),(122,GG-22),(156,GG-12),(184,GG-8),(196,GG)],'ceu',.3,9); estrelas(c,m,20,GG-22,196,GG,34,4); [c.f([(a,GG-15),(a+5,GG-34-b),(a+11,GG-15)],'neb',.1,4) for a,b in((60,0),(70,8),(81,3))]
        c.f([(76,GG-46),(100,GG-55),(130,GG-54),(150,GG-46),(130,GG-39),(100,GG-38)],'neb',.6,4); c.flat(c.ell(113,GG-47,13,11),'vaz',0); c.l([(82,GG-45),(113,GG-41),(145,GG-46)],2,'gel',3); planeta(c,(210,GG-9),9,'plb'); return c.out()
    # manto: cauda de nebulosa em tentaculos
    for k,(a,b,cx) in enumerate(((-52,46,-30),(-26,52,-12),(4,50,4),(30,46,16),(52,40,26))): tent(c,[(q[0]+a*.3,q[1]-2),(q[0]+cx-r*.4,q[1]+18),(q[0]+a*.7-r,q[1]+40),(q[0]+a-r*1.2,min(GG-3,q[1]+b))],14,2,'neb' if k%2 else 'ceu',-.7+k*.15)
    m=c.f([(q[0]-22,q[1]-10),(q[0]+20,q[1]-10),(q[0]+30,q[1]+12),(q[0]+42-r*.6,q[1]+34),(q[0]+24-r*.6,q[1]+28),(q[0]+14-r,q[1]+46),(q[0]+1-r*.8,q[1]+30),(q[0]-14-r,q[1]+48),(q[0]-24-r,q[1]+30),(q[0]-46-r*1.2,q[1]+38),(q[0]-33,q[1]+12)],'ceu',.1,13); estrelas(c,m,q[0]-46,q[1]-10,q[0]+42,q[1]+46,30,2)
    # planetas em orbita, os de tras
    planeta(c,(max(4,o[0]-62-r*.3),o[1]-26+r*.8),9,'gel',0,'our'); planeta(c,(o[0]-34,o[1]-58-r*.4),5.5,'mal')
    s=(o[0]-24,o[1]-4); braco(c,s,N,10,10,'ceu',-.7); unhas(c,N,(78 if i!=2 else -80)+r,'neb',-.1,1.45)
    # casaco de ceu, gola em lamina
    c.f([(o[0]-8,o[1]-13),(o[0]-28,o[1]-16),(o[0]-38,o[1]-46),(o[0]-21,o[1]-32),(o[0]-12,o[1]-26)],'ceu',.7,5)
    m=c.f([(o[0]-33,o[1]-6),(o[0]-18,o[1]-20),(o[0]+16,o[1]-20),(o[0]+31,o[1]-6),(o[0]+24,o[1]+16),(q[0]+20,q[1]+3),(q[0]-22,q[1]+3),(o[0]-28,o[1]+16)],'ceu',.4,17); estrelas(c,m,o[0]-32,o[1]-20,o[0]+30,q[1]+2,30,7)
    c.l([(o[0]-27,o[1]-2),(o[0]-17,o[1]+13),(o[0]-20,o[1]+28)],1.2,'gel',2,m); c.l([(o[0]-17,o[1]+13),(o[0]-9,o[1]+2)],1.2,'gel',2,m)
    # peito aberto: buraco negro com disco de luz
    z=(o[0]+6,o[1]+13); f=P['f']; k=1+f*.18; c.f([(o[0]-5,o[1]-18),(o[0]+17,o[1]-18),(z[0]+18,z[1]-2),(q[0]+9,q[1]),(q[0]-3,q[1]),(z[0]-15,z[1]-1)],'vaz',.2,5)
    g=giro(*z,-16+r); c.l([g(-26*k,2),g(-12,-7),g(12,-7),g(26*k,2)],2.6,'neb',3); c.flat(c.ell(*z,12*k,12*k),'plb',3); c.flat(c.ell(*z,10*k,10*k),'plb',5 if f>.6 else 4); c.flat(c.ell(*z,8.4*k,8.4*k),'vaz',0); c.f([g(-29*k,0),g(-10,5),g(10,5),g(29*k,0),g(10,10),g(-10,10)],'neb',1,3,False); c.l([g(-20,4),g(0,8),g(20,4)],1.4,'neb',5)
    # cabeca: capuz de vazio, olhos e riso rasgado
    c.limb((o[0]+3,o[1]-16),(hx-3,hy+9),9,9,'vaz',.4); u=giro(hx,hy,l*.5)
    for a,b,e,h,k in((-17,-2,-34,-14,-.6),(-14,-11,-27,-30,0),(-5,-17,-10,-39,.3),(6,-17,12,-36,.1),(14,-11,27,-25,-.3)): c.f([u(a-5,b+3),u(e,h-r*.15),u(a+6,b)],'neb',k,5); c.l([u(a,b),u((a+e)/2,(b+h)/2)],1.2,'neb',4)
    m=c.f([u(-18,-2),u(-13,-15),u(0,-21),u(13,-16),u(20,-4),u(19,8),u(10,18),u(-2,17),u(-14,10)],'ceu',-.4,11); estrelas(c,m,hx-18,hy-20,hx+4,hy+16,9,5); c.flat(c.poly([u(-7,-9),u(3,-14),u(14,-11),u(18,-2),u(17,8),u(9,15),u(0,13),u(-7,5)]),'vaz',0)
    for a,b,k in((1,-3,6),(12,-3,4.8)):
        if i==5: xis(c,*u(a,b),3.6,'gel',4)
        else: d=1 if a<8 else -1; c.flat(c.poly([u(a-k,b-d*3),u(a+k*.8,b+d*2),u(a+1,b+3.4),u(a-k*.6,b+2)],False),'gel',2); c.flat(c.poly([u(a-k*.6,b-d*1.5),u(a+k*.5,b+d*1.2),u(a,b+2.2)],False),'gel',4)
    j=P['j']; c.flat(c.poly([u(-6,3),u(1,6),u(9,6),u(17,1),u(14,8+j*.7),u(8,12+j),u(1,11+j*.9),u(-4,7+j*.4)],False),'gel',3)
    for k in range(6): a=-3+k*3.2; c.l([u(a,5),u(a+1.6,8+j*.5),u(a+.4,12+j)],1.2,'vaz',0)
    c.l([u(-4,6.6+j*.3),u(5,9+j*.5),u(14,5.6+j*.3)],1.1,'vaz',0)
    c.f([(o[0]+15,o[1]-12),(o[0]+30,o[1]-12),(o[0]+47,o[1]-34),(o[0]+33,o[1]-27),(o[0]+23,o[1]-19)],'ceu',1,5)
    # mao da frente esmagando um planeta
    s=(o[0]+27,o[1]-3) if i!=2 else (o[0]+22,o[1]-10); A=-20 if i!=2 else -78; A=6 if i==3 else A; v=giro(*M,A); pl=v(19,-1)
    if i==3:      # o planeta estoura na mao
        for f_,n_ in((1,1),(.74,2),(.5,4),(.28,5)):
            z_=v(26,0); c.flat(c.poly([(z_[0]+math.cos(t*math.pi/9)*f_*(42 if t%2==0 else 19)*(1.15 if math.cos(t*math.pi/9)>.5 else .72),z_[1]+math.sin(t*math.pi/9)*f_*(34 if t%2==0 else 17)) for t in range(18)],False),'fire',n_)
        for a_,b_,w_ in((44,-30,5),(58,-12,4),(50,22,6),(26,36,4),(66,6,3),(14,-34,3)): planeta(c,v(a_,b_),w_,'plb')
    else: planeta(c,pl,11 if i!=2 else 14,'plb')
    e=braco(c,s,M,11 if i!=2 else -11,11.6,'ceu',.5); [c.px(s[0]+(e[0]-s[0])*t+d,s[1]+(e[1]-s[1])*t,'gel',4) for t,d in((.2,-3),(.5,2),(.8,-2))]; unhas(c,M,A,'neb',.7,1.5); return c.out()

R.update({
 'ton':hexs('08060a 15121c 262230 3c3648 5c5468 9088a0'),
 'cbl':hexs('040304 0a0708 140e10 241819 3c2826 5e4238'),
 'vin':hexs('1a0408 3e0a14 6a1420 9c2430 cc4844 f08c74'),
 'cin':hexs('241c20 54464a 8a7672 b8a294 dcc8b0 f6ecd6'),
 'jal':hexs('16181a 3a3e40 687070 9aa4a0 c8d0c4 f0f2e4'),
 'velh':hexs('20181a 4a3a38 7a655c a89482 d0bea4 f0e6cc'),
 'cas':hexs('0c0806 20140e 3c2618 5c3e26 80603c ac8c5c'),
 'cer':hexs('2a1408 5a3014 8c5426 b87e42 dcaa68 f8dca0'),
 'vrd':hexs('0a2010 1a4a1e 348030 62b848 a4e470 e4ffb0'),
})
def riscas(c,m,ps,r,n=3):
    for p in ps: c.l(p,1.1,r,n,m)
def olho(c,u,a,b,k,i,r,d):
    c.flat(c.ell(*u(a,b),k*1.4,k*1.05),'coal',0)
    if i==5: xis(c,*u(a,b),3,r,4)
    else: c.flat(c.poly([u(a-k,b-d*2),u(a+k,b+d*2),u(a+1,b+3)],False),r,2); c.flat(c.ell(*u(a+d,b+.6),1.7,1.3),r,4)

# ---------- Gustavo: Tonho Strala, o cobrador de quatro bracos ----------
def porrete(c,x,y,a):
    u=giro(x,y,a); m=c.f([u(-20,-3.4),u(14,-4.4),u(44,-9),u(66,-10),u(72,-5),u(72,5),u(66,10),u(44,9),u(14,4.4),u(-20,3.4)],'mdr',.3,8,False)
    c.f([u(-24,-5),u(-18,-5),u(-18,5),u(-24,5)],'our',.2,3); [c.l([u(d,-4),u(d+4,4)],2,'vin',2,m) for d in(-14,-8,-2,4)]
    for d in(36,50,62):
        for z in(-1,1): dente(c,u(d,z*7),u(d+5,z*20),2.4,.5,'fer')
    dente(c,u(70,0),u(83,1),2.8,.6,'fer'); [c.l([u(d,-9),u(d+2,9)],2.2,'fer',2,m) for d in(43,57)]
def tonho(i):
    P=[dict(x=108,y=0,l=8,h=(0,0),m=(44,34),a=-48,n=(-44,34),b1=(-52,-16),b2=(52,-24),p=(20,-24),r=0,j=3),dict(x=108,y=2,l=8,h=(0,1.6),m=(44,37),a=-46,n=(-44,37),b1=(-54,-13),b2=(54,-21),p=(20,-24),r=4,j=5),
       dict(x=98,y=4,l=-7,h=(-3,0),m=(26,-30),a=-128,n=(-40,26),b1=(-58,-34),b2=(50,-6),p=(24,-26),r=-8,j=12),dict(x=118,y=10,l=26,h=(6,4),m=(40,30),a=18,n=(-48,16),b1=(-52,-30),b2=(58,-14),p=(38,-36),r=14,j=20),
       dict(x=115,y=9,l=20,h=(4,4),m=(40,36),a=24,n=(-46,24),b1=(-52,-22),b2=(56,-16),p=(33,-33),r=8,j=8),dict(x=96,y=1,l=-13,h=(-7,-2),m=(40,20),a=-46,n=(-42,14),b1=(-46,-30),b2=(46,-34),p=(15,-28),r=-12,j=16),
       dict(x=102,y=22,l=10,h=(5,11),m=(42,36),a=-30,n=(-38,38),b1=(-44,6),b2=(46,2),p=(24,-26),r=2,j=10),dict(x=100,y=0,l=0,h=(0,2),m=(30,34),a=-86,n=(-28,34),b1=(-34,10),b2=(34,8),p=(12,-12),r=0,j=12)]
    P=pose(P,i); fim=queda(i); c=Gr(); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,96+y); o=(x+l*.8,54+y); hx,hy=o[0]+8+P['h'][0]+l*.25,o[1]-37+P['h'][1]; pt=lambda k:(o[0]+P[k][0],o[1]+P[k][1]); M,N,B1,B2=pt('m'),pt('n'),pt('b1'),pt('b2')
    if fim==2: c.af=tomba(x,GG,-87,56,-20)
    # capa de cobranca atras: promissorias presas em correntes
    c.f([(o[0]-22,o[1]-10),(o[0]+14,o[1]-12),(q[0]+18,q[1]),(q[0]+10-r*.5,q[1]+38),(q[0]+2-r*.6,q[1]+24),(q[0]-8-r,q[1]+46),(q[0]-15-r,q[1]+28),(q[0]-28-r*1.4,q[1]+44),(q[0]-28-r,q[1]+12),(o[0]-26,o[1]+14)],'vin',-1,12)
    # os dois bracos de tras, abertos para o abraco
    for s,p,d,a,k in(((o[0]-17,o[1]-12),B1,22,-116,-.7),((o[0]+12,o[1]-14),B2,-18,-46,-.5)): braco(c,s,p,14 if d<0 else -14,7.4,'ton',k); unhas(c,p,a+r*.6,'cin',k+.3,1.35)
    # braco de baixo, com o saco de dinheiro acorrentado
    s=(o[0]-20,o[1]-3); braco(c,s,N,9,8.6,'ton',-.7); z=(N[0]-4,N[1]+26); elos(c,(N[0],N[1]+4),(z[0],z[1]-12),1,3)
    if fim!=2:
        m=c.f([(z[0]-6,z[1]-14),(z[0]+6,z[1]-14),(z[0]+16,z[1]+4),(z[0]+14,z[1]+17),(z[0]-14,z[1]+17),(z[0]-17,z[1]+4)],'cas',.5,9); c.l([(z[0]-7,z[1]-9),(z[0]+7,z[1]-9)],2.6,'our',3); c.e(z[0],z[1]+4,6,6,'our',.3,3); c.l([(z[0],z[1]),(z[0],z[1]+8)],1.6,'our',0); moedas(c,(z[0]-5,z[1]-16),3)
    unhas(c,N,88,'cin',-.3,1.15)
    for d,k in((P['p'][0],-1),(P['p'][1],0)):
        a_=(q[0]+(8 if k<0 else -8),q[1]+2); jo=(q[0]+d*.75+8,q[1]+(GG-q[1])*.46); t=(q[0]+d,GG-8); m1=c.limb(a_,jo,10.5,7.6,'ton',k); m2=c.limb(jo,t,7.6,5.6,'ton',k); c.f([(t[0]-8,GG),(t[0]-8,GG-9),(t[0]+3,GG-11),(t[0]+13,GG-5),(t[0]+20,GG)],'vaz' if 'vaz' in R else 'coal',k*.4+.9,5); c.l([(t[0]+6,GG-7),(t[0]+15,GG-3)],1.3,'our',3)
    # paleto risca de giz
    m=c.f([(o[0]-28,o[1]-9),(o[0]-14,o[1]-21),(o[0]+14,o[1]-20),(o[0]+27,o[1]-8),(o[0]+21,o[1]+14),(q[0]+16,q[1]+1),(q[0]+18,q[1]+17),(q[0]+4,q[1]+10),(q[0]-18,q[1]+18),(q[0]-15,q[1]),(o[0]-24,o[1]+14)],'ton',.4,16)
    riscas(c,m,[[(o[0]+a,o[1]-22),(q[0]+a*.72,q[1]),(q[0]+a*.8,q[1]+20)] for a in range(-27,30,6)],'jal',2)
    c.f([(o[0]-2,o[1]-20),(o[0]+16,o[1]-19),(o[0]+17,o[1]-2),(q[0]+8,q[1]-3),(q[0]+3,q[1]-5)],'jal',-.2,5)
    for a,k in(((-3,-22,2,-19,5,-4,-13,-1,-7,-6,-14,-11),1.2),((17,-20,13,-18,8,-4,25,-3,20,-8,25,-13),.8)): c.f([(o[0]+a[0],o[1]+a[1]),(o[0]+a[2],o[1]+a[3]),(q[0]+a[4],q[1]+a[5]),(o[0]+a[6],o[1]+a[7]),(o[0]+a[8],o[1]+a[9]),(o[0]+a[10],o[1]+a[11])],'ton',k,4)
    t=c.f([(o[0]+5,o[1]-17),(o[0]+12,o[1]-17),(o[0]+11,o[1]-10),(o[0]+15-r*.2,o[1]+16),(o[0]+9-r*.4,o[1]+25),(o[0]+3-r*.3,o[1]+15),(o[0]+6,o[1]-10)],'vin',.8,4); [c.e(o[0]+9-r*.2+d,o[1]+e,1.8,1.6,'our',.4,1) for d,e in((0,-4),(-1,5),(2,12),(-2,18))]
    c.l([(o[0]-20,o[1]+2),(o[0]-11,o[1])],2.4,'vin',4)
    # cabeca: magra, cavanhaque em ponta, lentes escuras acesas por dentro
    c.limb((o[0]+3,o[1]-15),(hx-3,hy+9),8,7,'cin',-.7); u=giro(hx,hy,l*.5); w=giro(*u(0,8),l*.5+P['j'])
    chifrao(c,[(*u(6,-14),4.6),(*u(12,-25),4.2),(*u(24,-31),2.8),(*u(35,-28),.4)],'vin',-.6)
    c.flat(c.poly([u(0,8),u(18,6),w(16,3),w(2,4)],False),'sgu',0); m=c.f([w(-7,-3),w(2,3),w(16,1),w(18,5),w(13,11),w(12,27),w(6,15),w(-4,10)],'cin',.1,6); c.f([w(3,7),w(16,5),w(15,11),w(12,30),w(7,15)],'cbl',.8,4)
    m=c.f([u(-13,-4),u(-11,-15),u(0,-20),u(12,-17),u(17,-8),u(17,-3),u(26,4),u(19,6),u(17,9),u(4,8),u(-3,10),u(-11,8)],'cin',.6,10)
    for k in range(6): f=2+k*2.7; c.f([u(f,6.4),u(f+2.3,6.2),u(f+1.6,11),u(f+.6,11)],'our',.6,1,False)
    c.f([u(3,4.6),u(11,2.6),u(22,4.8),u(20,7),u(11,5.4),u(2,8)],'cbl',.8,2); c.l([u(-6,0),u(1,7)],1.3,'cin',1,m)
    c.f([u(2,-15),u(12,-18),u(17,-23),u(3,-28),u(-3,-24),u(-9,-29),u(-13,-21),u(-22,-20),u(-19,-9),u(-23,0),u(-14,6),u(-11,-3),u(-8,-10)],'cbl',1.0,5); [c.l([u(-2-k*5,-24+k*3),u(-7-k*3,-13+k*4)],1.3,'cbl',4) for k in range(3)]
    if i==5: [olho(c,u,a,b,k,i,'fire',1) for a,b,k in((4,-4,4.4),(14,-4,3.4))]; c.l([u(-2,3),u(6,1),u(8,4)],1.6,'our',3)
    else:
        for a,k in((3,6),(14.4,4.6)): c.f([u(a-k,-8.6),u(a+k,-8),u(a+k-.8,0),u(a-k+1.6,1)],'our',.5,2,False); z=c.f([u(a-k+1.4,-7.2),u(a+k-1.2,-6.8),u(a+k-2,-1.2),u(a-k+2.6,-.6)],'coal',.2,2,False); c.flat(c.ell(*u(a+.6,-3.6),2,1.7)&z,'fire',2); c.flat(c.ell(*u(a+.6,-3.6),1,.8)&z,'fire',4)
        c.l([u(-11,-6),u(-2,-7)],1.6,'our',2); c.f([u(-3,-13),u(8,-9),u(8,-7),u(-3,-10)],'cbl',.4,1,False); c.f([u(9,-9),u(19,-13),u(18,-9),u(10,-7)],'cbl',.4,1,False)
    chifrao(c,[(*u(-8,-15),5.4),(*u(-13,-27),5),(*u(-25,-35),3.8),(*u(-39,-33),2),(*u(-46,-24),.4)],'vin',.4)
    s=(o[0]+24,o[1]+1)
    if fim==2: porrete(c,M[0]+6,M[1]+4,-90)
    elif i!=2: porrete(c,*M,P['a'])
    else: porrete(c,*M,P['a'])
    m=braco(c,s,M,10 if i!=2 else -12,10,'ton',.6); c.f([(s[0]-11,s[1]-6),(s[0],s[1]-12),(s[0]+11,s[1]-6),(s[0]+12,s[1]+4),(s[0],s[1]+7),(s[0]-9,s[1]+3)],'ton',.9,7); unhas(c,M,P['a']+24,'cin',.6,1.15); [c.e(M[0]+a,M[1]+b,2.4,2,'our',.7,1) for a,b in((-1,-4),(3,-1),(3,3))]
    if i!=2: c.f([w(4,8),w(10,10),w(17,6),w(18,12),w(15,21),w(13,31),w(8,20),w(3,13)],'cbl',.3,4)
    return c.out()

# ---------- Serginho: Vraunelas, o abutre da pericia ----------
def muleta(c,a,b,k):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); g=giro(*b,math.degrees(math.atan2(dy,dx)))
    c.l([a,b],3.6,'cer',2+k); c.l([g(-L*.5,-3),g(-3,-6)],2.4,'cer',2+k); c.l([g(-L*.5,3),g(-3,6)],2.4,'cer',1+k); c.l([g(-L*.3,-4.6),g(-L*.3,4.6)],2.6,'cer',3+k); c.l([g(0,-9),g(0,9)],5,'velh',2+k); c.l([g(-1,-8),g(-1,8)],1.2,'sgu',2)
def folha_(c,x,y,a,k=1.0,q=.4):
    u=giro(x,y,a,k); m=c.f([u(-9,-12),u(9,-11),u(10,6),u(5,12),u(-9,12)],'velh',q+.6,3,False); [c.l([u(-6,d),u(5 if d<4 else 0,d)],1.1,'velh',1,m) for d in(-7,-3,1)]; c.l([u(-6,8),u(6,-3)],2.4,'sgu',3,m)
def vraunelas(i):
    P=[dict(x=104,y=0,l=16,h=(0,0),m=(76,6),a=-80,n=(-20,42),p=(22,-22),r=0,j=4),dict(x=104,y=2,l=16,h=(1,2),m=(76,9),a=-78,n=(-20,45),p=(22,-22),r=4,j=7),
       dict(x=94,y=4,l=4,h=(-6,-3),m=(66,-24),a=-100,n=(-26,30),p=(24,-26),r=-8,j=16),dict(x=112,y=8,l=32,h=(10,4),m=(56,4),a=8,n=(-34,20),p=(36,-36),r=14,j=30),
       dict(x=109,y=7,l=27,h=(6,4),m=(50,14),a=18,n=(-30,28),p=(31,-31),r=8,j=12),dict(x=92,y=1,l=-4,h=(-12,-6),m=(60,2),a=-70,n=(-30,18),p=(15,-28),r=-12,j=24),
       dict(x=98,y=20,l=18,h=(4,14),m=(38,28),a=20,n=(-20,38),p=(24,-26),r=2,j=16),dict(x=96,y=0,l=6,h=(0,4),m=(34,26),a=-60,n=(-20,30),p=(12,-12),r=0,j=16)]
    P=pose(P,i); fim=queda(i); c=Gr(); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,96+y); o=(x+l*.8,54+y); hx,hy=o[0]+28+P['h'][0]+l*.2,o[1]-26+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    if fim==2: c.af=tomba(x,GG,-86,56,-16)
    # muletas de quem ele negou, cravadas nas costas
    for (a,b,k) in ((-46,-58,-1),(-62,-34,0),(-20,-66,-1),(-66,-8,-1)): muleta(c,(o[0]-12,o[1]-2),(o[0]+a-r*.25,o[1]+b),k)
    c.f([(o[0]-26,o[1]-8),(o[0]+10,o[1]-12),(q[0]+16,q[1]),(q[0]+14-r*.6,q[1]+36),(q[0]+4-r*.8,q[1]+25),(q[0]-5-r,q[1]+46),(q[0]-14-r,q[1]+30),(q[0]-28-r*1.5,q[1]+47),(q[0]-31-r,q[1]+12),(o[0]-32,o[1]+14)],'jal',-1.1,12)
    for d,k in((P['p'][0],-1),(P['p'][1],0)):
        a_=(q[0]+(7 if k<0 else -7),q[1]+2); jo=(q[0]+d*.75+9,q[1]+(GG-q[1])*.46); t=(q[0]+d,GG-9); c.limb(a_,jo,8.6,6,'oeo',k+.6); c.limb(jo,t,6,4,'oeo',k+.6); c.f([(t[0]-7,GG-21),(t[0]+6,GG-22),(t[0]+5,GG-12),(t[0]+1,GG-15),(t[0]-4,GG-9)],'oeo',k+.6,3)
        for z in(-9,-1,8): c.l([(t[0],GG-8),(t[0]+z+3,GG-5),(t[0]+z+7,GG-2)],3.2,'velh',2 if k<0 else 3); dente(c,(t[0]+z+6,GG-3),(t[0]+z+14,GG-.4),2,.5,'grf')
    # braco de tras: prontuario grosso, encadernado em couro
    s=(o[0]-22,o[1]+2); braco(c,s,N,9,7.6,'jal',-.8); g=giro(N[0]-6,N[1]+10,14+r*.5)
    if fim!=2:
        c.f([g(-17,-14),g(15,-14),g(15,16),g(-17,16)],'vin',-.2,4,False); [c.l([g(-15,d),g(17,d)],1.6,'velh',3 if d%4 else 4) for d in(-9,-5,-1,3,7,11)]; c.f([g(-19,-17),g(17,-17),g(18,-11),g(-19,-11)],'vin',.6,3,False); c.f([g(-19,12),g(18,12),g(17,19),g(-19,19)],'vin',.2,3,False); c.l([g(-2,-17),g(-2,19)],3,'fer',2); folha_(c,*g(-15,24),28+r,.7)
    unhas(c,N,70,'velh',-.3,1.2)
    # corcunda, jaleco sujo e camisa listrada
    m=c.f([(o[0]-33,o[1]+2),(o[0]-28,o[1]-17),(o[0]-8,o[1]-28),(o[0]+14,o[1]-22),(o[0]+26,o[1]-7),(o[0]+20,o[1]+14),(q[0]+16,q[1]-1),(q[0]+20,q[1]+22),(q[0]+8,q[1]+16),(q[0]+2,q[1]+24),(q[0]-8,q[1]+16),(q[0]-19,q[1]+26),(q[0]-17,q[1]),(o[0]-28,o[1]+16)],'jal',.1,17)
    v=c.f([(o[0]+2,o[1]-20),(o[0]+19,o[1]-15),(o[0]+18,o[1]+3),(q[0]+10,q[1]),(q[0]+3,q[1]+2)],'velh',.2,6); riscas(c,v,[[(o[0]+a,o[1]-22),(q[0]+a*.6,q[1]+3)] for a in(3,7,11,15,19)],'neb',1); c.l([(q[0]+2,q[1]-1),(q[0]+12,q[1]-2)],3,'coal',2)
    c.f([(o[0]-1,o[1]-24),(o[0]+4,o[1]-18),(q[0]+4,q[1]),(q[0]-4,q[1]),(o[0]-9,o[1]-4),(o[0]-4,o[1]-9),(o[0]-11,o[1]-14)],'jal',.9,4)
    for a,b,k in((-19,8,5),(-13,17,3.4),(-22,20,2.6),(-8,30,2)): c.flat(c.ell(o[0]+a,o[1]+b,k,k*1.3)&m,'sgu',1); c.l([(o[0]+a,o[1]+b),(o[0]+a-1,o[1]+b+k*3)],1.4,'sgu',1,m)
    # estetoscopio como corrente de osso
    e=curva4([(o[0]-2,o[1]-21),(o[0]-2,o[1]+2),(o[0]+10,o[1]+14),(o[0]+15,o[1]-14)]); c.l(e,2.4,'coal',2); c.l([(o[0]+7,o[1]+3),(o[0]+8,o[1]+15+r*.2)],2.4,'coal',2); c.e(o[0]+8,o[1]+19+r*.2,5,5,'fer',.6,3); c.flat(c.ell(o[0]+8,o[1]+19+r*.2,2,2),'sgu',3)
    # pescoco de abutre com gola de penas
    c.limb((o[0]+8,o[1]-16),(hx-10,hy+12),8,6.4,'velh',-.5); c.limb((hx-10,hy+12),(hx-4,hy+4),6.4,6,'velh',-.3); [c.l([(o[0]+10+k*3,o[1]-15-k*2),(o[0]+17+k*3,o[1]-10-k*2)],1.2,'velh',1) for k in range(3)]
    for k in range(7): a=o[0]-22+k*6.4; b=o[1]-20-4*math.sin(k/6*3.1); c.f([(a-5,b+4),(a-6+k*.6,b-9-(k%2)*3),(a+5,b+2)],'jal',.8-k*.1,3); 
    u=giro(hx,hy,l*.35); w=giro(*u(-2,7),l*.35+P['j'])
    c.flat(c.poly([u(-2,6),u(22,8),w(20,3),w(0,4)],False),'sgu',0); c.f([w(-8,-4),w(0,3),w(20,2),w(23,6),w(12,11),w(-4,9)],'velh',0,5); [dente(c,w(d,3),w(d,-4),1.5,.6,'osc') for d in(5,10,15)]
    m=c.f([u(-17,-4),u(-15,-16),u(-4,-24),u(8,-22),u(15,-13),u(15,-6),u(26,-3),u(33,6),u(31,15),u(25,7),u(16,7),u(2,8),u(-6,10),u(-15,6)],'velh',.7,11)
    [dente(c,u(d,6.6),u(d,13 if d%2 else 11),1.5,.8,'osc') for d in(3,8,13,18)]; [c.l([u(-2,-18+k*3),u(10,-17+k*3)],1.1,'velh',2,m) for k in range(3)]; c.l([u(20,1),u(25,2)],1.6,'velh',1,m); c.l([u(-3,0),u(1,7)],1.4,'velh',1,m); [c.flat(c.ell(*u(a,b),1.6,1.2)&m,'velh',2) for a,b in((-9,-15),(-5,-19),(-11,-9))]
    olho(c,u,3,-5,4.6,i,'amb',1); olho(c,u,13,-5,3.4,i,'amb',-1); c.f([u(-3,-11),u(7,-7),u(8,-4.6),u(-4,-8)],'jal',.8,2,False); c.f([u(9,-7),u(18,-12),u(17,-8),u(10,-5)],'jal',.8,2,False)
    c.f([u(-13,-8),u(-21,-12),u(-25,-3-r*.1),u(-30,6-r*.3),u(-20,5),u(-21,12),u(-12,8),u(-10,0)],'jal',1,4)
    chifrao(c,[(*u(-8,-19),4.4),(*u(-12,-30),3.8),(*u(-9,-41),2.6),(*u(-2,-49),.4)],'grf',.6); chifrao(c,[(*u(6,-21),3.6),(*u(9,-31),3),(*u(16,-39),2),(*u(24,-43),.4)],'grf',.2)
    # dedo erguido, comprido como uma lanca de osso
    s=(o[0]+20,o[1]-2); braco(c,s,M,11 if i!=2 else -10,9,'jal',.5); c.f([(M[0]-7,M[1]+4),(M[0]+6,M[1]+7),(M[0]+4,M[1]+15+r*.2),(M[0]-1,M[1]+11),(M[0]-7,M[1]+17+r*.2)],'jal',.8,4); g=giro(*M,P['a']); c.e(*M,7,6.6,'velh',.5,4)
    for d in(-1,2.6,6): c.l([g(3,d),g(8,d+.6),g(4,d+2)],3,'velh',3); c.l([g(9,d+.4),g(5,d+2.4)],1.4,'grf',2)
    c.limb(g(3,-4),g(17,-5),3.2,2.8,'velh',.9); c.limb(g(17,-5),g(29,-4),2.8,2.2,'velh',.9); c.e(*g(17,-5),3.4,3.2,'velh',1,2); dente(c,g(28,-4),g(43,-2),2.6,.6,'grf')
    if i==3: [folha_(c,*g(48+k*8,-16+k*13+(k%2)*5),-20+k*24,.85-k*.05) for k in range(3)]; c.l([g(40,-2),g(60,-2)],2,'amb',4)
    return c.out()

# ---------- Rael: Tokinho, a floresta que levantou ----------
def tora_(c,a,b,w0,w1,q,anel=False):
    """tora com casca rachada; anel mostra o corte serrado na ponta a"""
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1; g=giro(*a,math.degrees(math.atan2(dy,dx)))
    e=[g(L*t,-(w0+(w1-w0)*t)+(1.4 if k%2 else -1)) for k,t in enumerate((0,.2,.4,.6,.8,1))]; d=[g(L*t,(w0+(w1-w0)*t)+(1.2 if k%2 else -1)) for k,t in enumerate((1,.8,.6,.4,.2,0))]
    m=c.f(e+d,'cas',q,min(w0,w1)*1.1,False)
    for z,t0,t1 in((-.55,.08,.6),(-.1,.3,.95),(.4,.05,.5),(.65,.45,.9),(-.4,.7,1)): c.l([g(L*t0,w0*z),g(L*(t0+t1)/2,w0*z+1.6),g(L*t1,w0*z)],1.3,'cas',0,m)
    c.l([g(L*.15,-w0*.75),g(L*.7,-w0*.78)],1.2,'cas',5,m)
    if anel: c.f([g(-2.6,-w0),g(2,-w0*.8),g(3,0),g(2,w0*.8),g(-2.6,w0),g(-4,0)],'cer',.6,4); c.l([g(-1.4,-w0*.5),g(0,0),g(-1.4,w0*.5)],1.2,'cer',1)
    return m
def punho_de_ferro(c,p,k,q):
    m=c.e(*p,k,k,'fer',q,k*.9); [c.l([(p[0]+a,p[1]+b),(p[0]+a+3,p[1]+b+2)],2,'plb',2,m) for a,b in((-k*.4,k*.2),(k*.2,-k*.5),(0,k*.5))]
    for a in range(0,360,45): u=giro(*p,a+20); dente(c,u(k*.8,0),u(k*1.42,0),2.8,q+.3,'fer')
def galho(c,p,w,q,folha=None):
    for a,b,k in zip(p,p[1:],range(9)): c.limb(a,b,w*(1-k*.25),w*(.75-k*.22),'cas',q)
def tokinho(i):
    P=[dict(x=108,y=0,l=6,h=(0,0),m=(48,18),n=(-46,22),p=(34,-34),r=0,j=4),dict(x=108,y=2.4,l=6,h=(0,2),m=(48,21),n=(-46,25),p=(34,-34),r=4,j=7),
       dict(x=98,y=5,l=-8,h=(-3,0),m=(30,-48),n=(-44,-30),p=(36,-36),r=-8,j=14),dict(x=120,y=11,l=24,h=(7,4),m=(66,30),n=(-50,0),p=(44,-46),r=14,j=24),
       dict(x=117,y=10,l=18,h=(5,4),m=(60,36),n=(-48,14),p=(40,-42),r=8,j=10),dict(x=96,y=1,l=-13,h=(-7,-3),m=(44,-2),n=(-44,2),p=(28,-40),r=-12,j=18),
       dict(x=102,y=20,l=8,h=(4,8),m=(50,38),n=(-44,40),p=(36,-36),r=2,j=10),dict(x=100,y=0,l=0,h=(0,0),m=(40,30),n=(-40,30),p=(30,-30),r=0,j=6)]
    P=pose(P,i); fim=queda(i); c=Gr(); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,94+y); o=(x+l*.8,50+y); hx,hy=o[0]+10+P['h'][0]+l*.3,o[1]-34+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    if fim==2:      # desmontou: uma pilha de toras, e o broto continua vivo em cima
        for a,b,w,k in(((34,GG-10),(94,GG-9),10,-.4),((120,GG-9),(182,GG-10),9.6,-.2),((74,GG-10),(130,GG-11),10.4,.1),((60,GG-28),(118,GG-26),10,.2),((112,GG-27),(158,GG-29),9,.4)): tora_(c,a,b,w,w,k,True)
        punho_de_ferro(c,(196,GG-14),12,.3); punho_de_ferro(c,(22,GG-12),10,-.2); elos(c,(46,GG-2),(110,GG-4),3,10); m=tora_(c,(92,GG-42),(120,GG-45),13,12,.6,True); [c.l([(a,GG-49),(a+6,GG-43)],2.2,'cas',0) for a in(100,110)]
        z=(108,GG-57); c.l([z,(107,GG-70)],2.4,'vrd',2); c.f([(107,GG-69),(96,GG-72),(93,GG-80),(104,GG-77)],'vrd',.8,3); c.f([(107,GG-69),(112,GG-79),(122,GG-80),(117,GG-71)],'vrd',1.2,3); return c.out()
    # galhos mortos saindo das costas
    for p in(((-18,-14),(-42,-28),(-58,-44),(-58,-60)),((-42,-28),(-62,-30),(-74,-42)),((-24,-4),(-52,-10),(-68,-24)),((14,-18),(34,-40),(38,-60)),((34,-40),(50,-46),(58,-58))): galho(c,[(o[0]+a-r*.012*abs(b),o[1]+b) for a,b in p],5,-.8)
    s=(o[0]-28,o[1]-6); e=((s[0]+N[0])/2-9,(s[1]+N[1])/2+6); tora_(c,s,e,10,9,-1); tora_(c,e,N,9,8,-.9); elos(c,(N[0]-4,N[1]+8),(N[0]-8-r,N[1]+42),-1,7); punho_de_ferro(c,N,13,-.3)
    for d,k in((P['p'][1],-.9),(P['p'][0],.1)):
        a_=(q[0]+(12 if d>0 else -12),q[1]+6); jo=(q[0]+d*.9+(5 if d>0 else 2),q[1]+(GG-q[1])*.5); t=(q[0]+d,GG-8); tora_(c,a_,jo,13,11,k); c.e(*jo,9,8.6,'cas',k-.3,5); tora_(c,jo,t,11,12,k)
        for z in(-20,-9,3,15,25): c.f([(t[0]+z*.3-5,GG-12),(t[0]+z*.3+5,GG-12),(t[0]+z*.8+4,GG-5),(t[0]+z*1.1,GG),(t[0]+z*.7-5,GG-1)],'cas',k+.4,4)
    # tronco: tora enorme rachada, brasa por dentro
    m=c.f([(o[0]-32,o[1]-10),(o[0]-24,o[1]-22),(o[0]-8,o[1]-19),(o[0]+4,o[1]-25),(o[0]+18,o[1]-19),(o[0]+31,o[1]-21),(o[0]+34,o[1]-6),(o[0]+29,o[1]+12),(q[0]+25,q[1]+2),(q[0]+21,q[1]+14),(q[0]+6,q[1]+10),(q[0]-8,q[1]+15),(q[0]-23,q[1]+10),(q[0]-24,q[1]-2),(o[0]-30,o[1]+12)],'cas',.2,18)
    for a,t in((-24,2),(-17,0),(-10,3),(22,1),(28,3)): c.l([(o[0]+a,o[1]-18),(o[0]+a+t,o[1]),(q[0]+a*.8,q[1]-6),(q[0]+a*.8+t,q[1]+12)],1.6,'cas',0,m); c.l([(o[0]+a+2,o[1]-14),(o[0]+a+t+2,o[1]+2)],1.1,'cas',4,m)
    f=[(o[0]+6,o[1]-16),(o[0]+13,o[1]-4),(o[0]+9,o[1]+5),(o[0]+18,o[1]+14),(q[0]+11,q[1]-6),(q[0]+8,q[1]+7),(q[0]+3,q[1]-8),(o[0]+3,o[1]+12),(o[0]+1,o[1]+2)]; c.flat(c.poly(f,False)&m,'coal',0); z=((sum(a for a,_ in f)/9),(sum(b for _,b in f)/9))
    for k,n in((.72,1),(.48,2),(.24,4)): c.flat(c.poly([(z[0]+(a-z[0])*k,z[1]+(b-z[1])*k*1.1) for a,b in f],False)&m,'fire',n)
    # machado de lenhador esquecido no peito e correntes de arrasto
    v=giro(o[0]-14,o[1]+12,-148); c.l([v(0,0),v(36,0)],3.6,'cer',2); c.f([v(-6,-9),v(5,-6),v(5,6),v(-6,11),v(-9,0)],'fer',.6,3); c.l([v(-7,-7),v(-8,0),v(-6,9)],1.4,'sgu',2)
    elos(c,(o[0]-30,o[1]+4),(q[0]+24,q[1]-2),12,13); elos(c,(q[0]-23,q[1]+4),(q[0]+22,q[1]+6),6,9)
    # cabeca: toco com boca de lascas, galhada e um unico broto
    tora_(c,(o[0]+2,o[1]-14),(hx-2,hy+12),10,9,-.6); u=giro(hx,hy,l*.5)
    for p,k in((((-12,-18),(-25,-27),(-39,-30),(-49,-41)),.1),(((-25,-27),(-27,-38),(-35,-46)),0),(((12,-18),(24,-27),(37,-29),(46,-40)),-.2),(((24,-27),(26,-37),(33,-45)),-.3)): galho(c,[u(*t) for t in p],4.8,k)
    m=c.f([u(-18,-20),u(-12,-24),u(-6,-20),u(1,-25),u(8,-20),u(16,-23),u(19,-10),u(17,2),u(20,12),u(9,18),u(0,16),u(-11,18),u(-18,10),u(-16,-4)],'cas',.6,12); [c.l([u(a,-19),u(a+1,-10),u(a-1,2)],1.4,'cas',1,m) for a in(-13,-8,1,8)]; c.f([u(-14,-20),u(-3,-23),u(9,-22),u(15,-19),u(5,-16),u(-7,-16)],'cer',.4,4)
    j=P['j']*.35; b=[u(-9,5),u(-2,8),u(5,5),u(12,8),u(20,4),u(18,10+j*.7),u(12,13+j),u(5,11+j),u(-1,14+j),u(-8,10+j*.6)]; c.flat(c.poly(b,False),'coal',0); c.flat(c.poly([u(-4,9),u(6,8.4),u(15,8.6),u(12,11+j*.8),u(2,11.4+j*.8)],False),'fire',2); c.flat(c.ell(*u(6,10+j*.5),5,1.6+j*.2),'fire',4)
    for a,h in((-6,5),(0,7),(6,5),(12,7),(17,5)): dente(c,u(a,5.4),u(a+.6,5+h),2.2,.7,'cer')
    for a,h in((-3,5),(4,6),(10,5),(15,5)): dente(c,u(a,14+j*.9),u(a,13-h+j*.9),2.2,.2,'cer')
    for a,k,d in((0,6,1),(13,4.8,-1)):
        c.flat(c.ell(*u(a,-5),k*1.3,k*.95),'coal',0)
        if i==5: xis(c,*u(a,-5),3.6,'fire',4)
        else: c.flat(c.poly([u(a-k,-5-d*3),u(a+k,-5+d*3),u(a+1,-1),u(a-k*.6,-2)],False),'fire',2); c.flat(c.ell(*u(a+d*.6,-3.6),2.4,1.8),'fire',4); c.l([u(a,-9),u(a-1,-14-r*.1)],1.4,'fire',2)
    c.f([u(-8,-13),u(6,-8),u(6,-5),u(-8,-9)],'cas',1.2,3,False); c.f([u(7,-8),u(20,-14),u(19,-9),u(8,-5)],'cas',1,3,False)
    z=u(1,-22); w=(z[0]-r*.4,z[1]-13); c.l([z,w],2.4,'vrd',2); c.f([w,(w[0]-9,w[1]-2),(w[0]-13,w[1]-9),(w[0]-3,w[1]-7)],'vrd',.8,3); c.f([w,(w[0]+4,w[1]-9),(w[0]+13,w[1]-10),(w[0]+9,w[1]-2)],'vrd',1.2,3)
    s=(o[0]+30,o[1]-4); e=((s[0]+M[0])/2+(3 if i!=2 else 12),(s[1]+M[1])/2+(9 if i!=2 else 4)); tora_(c,s,e,12,10.5,.4); tora_(c,e,M,10.5,9,.6); [dente(c,(s[0]+a,s[1]-8),(s[0]+a*1.9,s[1]-22),3.6,.5,'cas') for a in(-6,2,9)]
    elos(c,(M[0]-6,M[1]+10),(M[0]-14-r,M[1]+44 if i!=3 else M[1]+36),-2,7); punho_de_ferro(c,M,17,.4)
    if i==3: [c.f([(M[0]+22+a,M[1]+b-2.4),(M[0]+38+a,M[1]+b*1.3),(M[0]+22+a,M[1]+b+2.4)],'cer',.9,2,False) for a,b in((-2,-18),(4,-6),(4,8),(-4,20))]
    return c.out()

# ---------- efeitos ----------
def garra(i):
    """a mao de raiz do Mil Maos da Mata: chega aberta, fecha e recua"""
    c=S(76,64); dx=(-10,-3,5,1)[i]; f=(0,.5,1,.4)[i]; x,y=30+dx,33
    c.l(curva4([(x-34,y+9),(x-24,y-4),(x-14,y+6),(x-4,y)]),7.5,'cas',2); c.l(curva4([(x-36,y-5),(x-26,y+7),(x-14,y-5),(x-4,y+2)]),4.6,'cas',1)
    for a,k in((-46,-.6),(-20,.1),(4,.4),(28,.2)):
        u=giro(x+3,y,a*(1-f*.35)); c.limb(u(4,0),u(17,-2),4.6,3.6,'cas',k); v=giro(*u(17,-2),a*(1-f*.35)+18+f*46); c.limb(v(0,0),v(10,0),3.6,2.4,'cas',k+.2); dente(c,v(8,0),v(20,2),2.4,.7,'cer')
    u=giro(x-1,y+5,70-f*20); c.limb(u(0,0),u(12,2),4.4,3,'cas',.5); dente(c,u(11,2),u(21,-1),2.4,.7,'cer')
    m=c.f([(x-10,y-9),(x+2,y-13),(x+11,y-7),(x+12,y+5),(x+4,y+12),(x-8,y+9)],'cas',.5,8); [c.l([(x-7+k*5,y-9),(x-5+k*5,y),(x-8+k*5,y+8)],1.2,'cas',0,m) for k in range(4)]; c.flat(c.poly([(x-2,y-6),(x+4,y-1),(x+1,y+6),(x-3,y+1)],False),'fire',2); c.flat(c.ell(x,y,1.6,2.4),'fire',4); return c.out()
def carteira(i):
    """a carteira de trabalho girando, gasta e manchada"""
    c=S(40,40); u=giro(20,20,i*45-20); m=c.f([u(-9,-12),u(9,-12),u(9,12),u(-9,12)],'azm',.3,4,False); c.l([u(8,-11),u(8,11)],2.2,'velh',3); c.l([u(-7,-12),u(-7,12)],2,'azm',1,m)
    c.e(*u(0,-3),4,4,'our',-.2,2); c.l([u(-4,5),u(5,5)],1.4,'our',2); c.l([u(-6,9),u(6,-8)],2.6,'sgu',3,m); c.f([u(9,12),u(3,12),u(9,5)],'sgu',-.6,2,False); return c.out()
EFEITOS={'tigre':(salto,6),'mao_de_tora':(garra,4),'carteira':(carteira,8)}

GENERAIS={'tarkrysio':tarkrysio,'seu_completa':completa,'rito_jogos':rito,'tonho_strala':tonho,'vraunelas':vraunelas,'tokinho':tokinho}
TG={'tarkrysio':tempos(1.5,(0,0,2,.2)),'seu_completa':tempos(1.6,(0,0,2,.2)),'rito_jogos':tempos(3.4,(0,0,2,.2))}
for n in ('tonho_strala','vraunelas','tokinho'): TG[n]=tempos(1.6,(0,0,2,.2))
def quadro_g(t):
    n,k=t; q=TG[n][k]; r=GENERAIS[n](q); return corta_chao(r,HG-4) if queda(q) else r
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    sai=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos'); ns=sys.argv[2:] or list(GENERAIS); os.makedirs(sai,exist_ok=True); ts=[(n,k) for n in ns for k in range(12)]
    with ProcessPoolExecutor(8) as ex: qs=dict(zip(ts,ex.map(quadro_g,ts)))
    for n in ns:
        fo=Image.new('RGBA',(WG*12,HG)); [fo.paste(qs[n,k],(k*WG,0)) for k in range(12)]; fo.save(f'{sai}/{n}.png')
    for n,(f,k) in EFEITOS.items():
        q=[f(z) for z in range(k)]; w,h=q[0].size; fo=Image.new('RGBA',(w*k,h)); [fo.paste(z,(j*w,0)) for j,z in enumerate(q)]; fo.save(f'{sai}/../efeitos/{n}.png' if len(sys.argv)<2 else f'{sai}/{n}.png')
