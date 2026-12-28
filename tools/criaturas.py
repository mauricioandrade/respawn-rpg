"""Criaturas opcionais das regioes 1 a 4: Pedregulho Aposentado, Apostila Faminta, Fiscal de Prova, Borra do Tanque,
Calango Turbinado, Despachante do Alem e Ladrao de Lembrancas. 12 quadros por folha (ver tools/quadros.py), pe a 4 px da borda.
Uso: python3 tools/criaturas.py [pasta de saida]"""
import os,sys
from inimigos_castelo import *
R.update({
 'roc':hexs('1a1e1c 343c36 566056 7c8878 a8b29c dce0c8'),
 'mgo':hexs('142410 26481c 3f7028 62983a 94c258 d0ec90'),
 'cpa':hexs('20062c 4a1058 7c1e86 ac3cac d870cc ffb8ec'),
 'pag':hexs('4c3c30 8c7458 c4ac80 e8d8ac f8f0d4 ffffff'),
 'tin':hexs('08060e 14101e 241e34 3c3454 5c527c 9088b0'),
 'iri':hexs('062c2c 0c5450 148478 30b89c 78e4c0 d8fff0'),
 'tea':hexs('08242e 0e4450 146c74 2c989a 64c8c0 b8f0e4'),
 'bor':hexs('221a06 483a0c 7a6614 ac9424 d8c444 f8f094'),
 'goe':hexs('2a0408 5c0c14 981c20 cc3c34 f07858 ffc0a0'),
 'cal':hexs('1a1c08 383c10 62681c 929a30 c4cc58 f0f4a4'),
 'ver5':hexs('16081e 30143c 502460 74408a a06cb4 d4aee0'),
 'lim':hexs('142806 2c5410 54881c 88bc34 c0e468 f0ffb0'),
 'gol':hexs('0c1230 1c2858 344888 5878b8 90b0e0 d8e8ff'),
 'asa':hexs('20483c 3c7c64 6cb494 a4dcbc d0f8dc f4fff4'),
 'nev':hexs('0c0618 1c1030 34204e 543474 805aa4 b898d4'),
 'luz':hexs('0c2470 1450c0 2890f0 64c8ff b0ecff f4ffff'),
})
def tent(c,p,w0,w1,r,q=.3,vent=None):
    z=curva4(p) if len(p)==4 else p; z=[(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f) for a,b in zip(z,z[1:]) for f in(0,.34,.67)]+[z[-1]]; n=len(z)
    for k in range(n): f=k/max(1,n-1); w=w0+(w1-w0)*f; c.e(*z[k],w,w,r,q,4)
    if vent:
        for k in range(4,n-1,8): f=k/n; c.e(z[k][0],z[k][1]+(w0+(w1-w0)*f)*.45,1.7,1.4,vent,1,1)
    return z
def dentes(c,pts,h,r='bone',q=.8,w=2.6):
    for (x,y),a in pts: u=giro(x,y,a); c.f([u(0,-w),u(h,0),u(0,w)],r,q,2,False)

# ---------- regiao 1: Pedregulho Aposentado ----------
def pedregulho(i):
    P=[dict(x=90,y=0,l=5,h=(0,0),m=(58,30),a=-66,n=(-46,44),s=0,j=3,p=(26,-25)),dict(x=90,y=2.4,l=5,h=(0,1.6),m=(58,33),a=-65,n=(-46,46),s=3,j=5,p=(26,-25)),
       dict(x=80,y=7,l=-9,h=(-3,1),m=(-8,-46),a=-164,n=(-48,28),s=-6,j=12,p=(30,-30)),dict(x=96,y=12,l=22,h=(6,5),m=(56,20),a=16,n=(-54,26),s=12,j=20,p=(40,-39)),
       dict(x=94,y=11,l=17,h=(4,5),m=(52,30),a=28,n=(-50,36),s=8,j=10,p=(36,-36)),dict(x=78,y=1,l=-13,h=(-6,-3),m=(54,22),a=-68,n=(-48,14),s=-10,j=16,p=(18,-30)),
       dict(x=86,y=20,l=10,h=(4,8),m=(54,34),a=-52,n=(-42,40),s=2,j=12,p=(28,-27)),dict(x=86,y=0,l=0,h=(0,0),m=(38,34),a=0,n=(0,0),s=0,j=8,p=(18,-18))]
    P=pose(P,i); fim=queda(i); c=T(320,196,64,.98); x,y,l,s=P['x'],P['y'],P['l'],P['s']
    def pedra(p,k=0,mu=None):
        m=c.f(p,'roc',k,11,False)
        if mu: c.f(mu,'mgo',k+.3,5)
        return m
    def tronco(X,Y,a):
        u=giro(X,Y,a); m=c.f([u(-24,-6),u(30,-9),u(74,-13),u(80,0),u(74,14),u(28,9),u(-24,6)],'lea',.3,10); [c.l([u(a_,b),u(a_+22,b*1.3)],1.8,'lea',1,m) for a_,b in((-16,-2),(6,3),(30,-5),(46,5))]; c.e(*u(77,0),4,12,'pel',1,3,math.radians(a)); c.e(*u(78,0),2,6,'pel',.2,2,math.radians(a))
        c.l([u(44,-10),u(50,-26),u(60,-32)],5,'lea',2); [c.e(*u(d,e),8,6,'mgo',.6,5) for d,e in((58,-34),(50,-31),(66,-29))]; c.f([u(20,-10),u(40,-13),u(44,-6),u(30,-3),u(18,-5)],'mgo',.6,4)
    if fim==2:      # voltou a ser um monte de pedras, com o ninho em cima
        for a,b,r,k in((30,12,20,-.4),(134,11,19,-.4),(56,19,25,-.1),(108,18,25,0),(82,32,28,.3)): pedra([(a-r,G),(a-r*.9,G-b),(a-r*.3,G-b*1.6),(a+r*.5,G-b*1.5),(a+r,G-b*.7),(a+r*.9,G)],k,[(a-r*.7,G-b*1.2),(a-r*.2,G-b*1.65),(a+r*.5,G-b*1.5),(a+r*.2,G-b*1.15)])
        [c.l([(a-5,G-24),(a+5,G-21)],2.6,'coal',0) for a in(74,92)]; tronco(150,G-13,2); c.f([(66,G-50),(98,G-50),(92,G-42),(72,G-42)],'lea',.5,4); [c.e(a,G-52,4.4,5.4,'cam',.6,4) for a in(76,84,91)]; return c.out()
    q=(x,86+y); o=(x+l*.8,48+y); hx,hy=o[0]+12+P['h'][0]+l*.2,o[1]-31+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],min(G-14,o[1]+P['n'][1]))
    if i==2: tronco(*M,P['a'])
    def mao(p,k): 
        pedra([(p[0]-13,p[1]-9),(p[0]+4,p[1]-13),(p[0]+15,p[1]-4),(p[0]+12,p[1]+10),(p[0]-7,p[1]+13),(p[0]-15,p[1]+4)],k); [c.l([(p[0]-7+d,p[1]+3),(p[0]-7+d,p[1]+11)],2,'roc',0) for d in(0,6,12)]
    s1=(o[0]-34,o[1]-10); e=((s1[0]+N[0])/2-7,(s1[1]+N[1])/2); c.limb(s1,e,15,13,'roc',-.7); c.limb(e,N,14,17,'roc',-.4); c.f([(e[0]-12,e[1]-6),(e[0]+4,e[1]-12),(e[0]+8,e[1]+2),(e[0]-2,e[1]+12),(e[0]-11,e[1]+7)],'mgo',-.2,5); mao(N,-.3)
    def perna(d,k):
        a=q[0]+(12 if k<0 else -12); f=q[0]+d; c.limb((a,q[1]+2),((a+f)/2+4,(q[1]+G)/2),19,17,'roc',k); pedra([(f-17,G),(f-18,G-18),(f-9,G-27),(f+10,G-26),(f+21,G-11),(f+22,G)],k+.3,[(f-15,G-20),(f-6,G-28),(f+9,G-26),(f+2,G-18)]); [c.f([(f+z,G-8),(f+z+7,G-8),(f+z+8,G),(f+z-1,G)],'roc',k+.9,2,False) for z in(-2,7,15)]
    perna(P['p'][0],-1); perna(P['p'][1],0)
    m=pedra([(q[0]-24,q[1]+9),(q[0]-29,q[1]-12),(o[0]-46,o[1]+4),(o[0]-44,o[1]-20),(o[0]-26,o[1]-37),(o[0]+4,o[1]-38),(o[0]+31,o[1]-24),(o[0]+38,o[1]),(q[0]+28,q[1]-12),(q[0]+24,q[1]+9)],.2)
    for p in([(-40,2),(-24,8),(-16,22),(-20,34)],[(30,6),(20,16),(23,30)],[(-26,-34),(-22,-18),(-30,-6)],[(-16,22),(2,28),(20,17)]): c.l([(o[0]+a,o[1]+b) for a,b in p],2.4,'roc',0,m); c.l([(o[0]+a+1.6,o[1]+b+1.6) for a,b in p],1.2,'roc',5,m)
    # musgo, flores e cogumelos
    c.f([(o[0]-46,o[1]-12),(o[0]-32,o[1]-36),(o[0]-12,o[1]-42),(o[0]+9,o[1]-39),(o[0]+3,o[1]-29),(o[0]-7,o[1]-32),(o[0]-13,o[1]-19-s*.2),(o[0]-20,o[1]-28),(o[0]-28,o[1]-12),(o[0]-34,o[1]-20),(o[0]-41,o[1]-1)],'mgo',.6,7); c.f([(q[0]-26,q[1]-4),(q[0]+25,q[1]-5),(q[0]+22,q[1]+8),(q[0]+13-s*.2,q[1]+17),(q[0]+6,q[1]+8),(q[0]-4-s*.3,q[1]+21),(q[0]-11,q[1]+9),(q[0]-20-s*.3,q[1]+17)],'mgo',.1,6)
    for a,b,r in((-37,-22,'ama'),(-24,-37,'cpa'),(-6,-39,'ama')): [c.e(o[0]+a+math.cos(t)*2.6,o[1]+b+math.sin(t)*2.6,1.8,1.8,r,1,1) for t in(0,1.6,3.1,4.7)]; c.e(o[0]+a,o[1]+b,1.4,1.4,'cam',1,1)
    # cara afundada no peito: sobrancelha de laje, olhos verdes, boca de fenda
    u=giro(hx,hy,l*.3); j=P['j']; pedra([u(-19,-10),u(-13,-22),u(6,-25),u(21,-16),u(25,2),u(20,14+j*.5),u(4,20+j*.7),u(-13,15+j*.5),u(-20,3)],.7)
    c.flat(c.poly([u(-9,7),u(20,5),u(19,9+j*.6),u(5,12+j*.75),u(-8,10+j*.6)],False),'coal',0); dentes(c,[(u(-5+d*6,7-d*.3),90+l*.3) for d in range(5)],6+j*.12,'roc',1.6,2.8); j>8 and dentes(c,[(u(-1+d*7,11+j*.66),-90+l*.3) for d in range(3)],6,'roc',1.4,2.6)
    for a in(-3,13):
        c.flat(c.ell(*u(a,-3),6,4.6),'coal',0)
        if i==5: xis(c,*u(a,-3),3,'mgo',5)
        else: c.flat(c.ell(*u(a,-2.6),4,2.8),'mgo',3); c.flat(c.ell(*u(a+.6,-2.6),2,1.7),'mgo',5)
    pedra([u(-15,-11),u(-10,-17),u(6,-10),u(5,-5)],1.2); pedra([u(6,-9),u(22,-13),u(23,-6),u(7,-4)],1); c.f([u(-14,13+j*.4),u(-2,17+j*.6),u(14,15+j*.5),u(9,28+j*.5),u(3-s*.3,24+j*.5),u(-2-s*.4,37+j*.4),u(-8,24+j*.5)],'mgo',.4,5)
    # ninho no ombro
    z=(o[0]-28,o[1]-41); c.e(z[0],z[1]+2,14,6,'lea',.5,5); [c.l([(z[0]-13+k*5,z[1]+4),(z[0]-8+k*4,z[1]-2)],1.4,'lea',4 if k%2 else 1) for k in range(6)]; c.e(z[0]-1,z[1]-8-abs(s)*.3,6.4,6,'azu',.6,5); c.f([(z[0]+4,z[1]-10-abs(s)*.3),(z[0]+12,z[1]-7-abs(s)*.3),(z[0]+4,z[1]-5-abs(s)*.3)],'ama',.8,2,False); c.flat(c.ell(z[0]+1.6,z[1]-9.6-abs(s)*.3,1.3,1.3),'coal',0); c.f([(z[0]-6,z[1]-9),(z[0]-14,z[1]-13),(z[0]-6,z[1]-4)],'azu',.2,2,False)
    if i!=2: tronco(*M,P['a'])
    s2=(o[0]+36,o[1]-2) if i!=2 else (o[0]+34,o[1]-12); e=((s2[0]+M[0])/2+(5 if i!=2 else 30),(s2[1]+M[1])/2+(6 if i!=2 else -22)); c.limb(s2,e,17,14,'roc',.5); c.limb(e,M,14.6,14,'roc',.6); c.f([(s2[0]-14,s2[1]-10),(s2[0]+2,s2[1]-18),(s2[0]+16,s2[1]-8),(s2[0]+10,s2[1]-3),(s2[0]+4,s2[1]+7),(s2[0]-3,s2[1]-3)],'mgo',.8,5); mao(M,.8)
    return c.out()

# ---------- escola: Apostila Faminta ----------
def apostila(i):
    P=[dict(x=84,y=0,a=-4,j=17,s=0,t=0),dict(x=84,y=-4,a=-3,j=21,s=5,t=0),dict(x=72,y=-14,a=-24,j=34,s=-8,t=0),dict(x=98,y=-8,a=-12,j=40,s=14,t=1),dict(x=94,y=0,a=-2,j=22,s=8,t=.4),dict(x=72,y=-4,a=-22,j=38,s=-12,t=0),dict(x=80,y=16,a=8,j=16,s=3,t=0),dict(x=80,y=0,a=0,j=0,s=0,t=0)]
    P=pose(P,i); fim=queda(i); c=T(264,180,46,1.0); x,y,s,j=P['x'],62+P['y'],P['s'],P['j']
    if fim==2:
        for k in range(5): c.f([(32-k,G-3-k*4),(130+k*2%5,G-3-k*4),(130,G+1-k*4),(32,G+1-k*4)],'pag',.6-(k%2)*.6,2,False)
        m=c.f([(26,G-20),(82,G-28),(140,G-19),(138,G-13),(82,G-21),(28,G-13)],'cpa',.5,6,False); [xis(c,a,G-22,3,'iri',4) for a in(66,98)]; c.f([(84,G-20),(94,G-18),(108,G-4),(104,G),(90,G-6)],'goe',.5,4); dentes(c,[((44+k*12,G-14),90) for k in range(8)],7); fumaca(c,82,G-36,3,3,'tin'); return c.out()
    u=giro(x,y,P['a']); v=giro(*u(-32,8),P['a']+j*.75)
    # tentaculos de tinta que saem da lombada
    for k,(a,h) in enumerate(((-150,46),(-128,58),(-106,62),(-84,58),(-62,50))): g=math.radians(a+P['a']-s*.8); b=u(-24+k*11,-34); sgn=1 if k%2 else -1; tent(c,[b,(b[0]+math.cos(g)*h*.5+sgn*8,b[1]+math.sin(g)*h*.4),(b[0]+math.cos(g)*h*.8-sgn*10-s*.4,b[1]+math.sin(g)*h*.7),(b[0]+math.cos(g)*h*.8+sgn*5-s,b[1]+math.sin(g)*h*.85)],6,1.4,'tin',.4 if k%2 else 0)
    # patas de folha dobrada
    for k,(a,d) in enumerate(((-26,-42),(-8,-14),(14,20),(28,50))):
        b=v(a+22,30); w=(x+d+(s*.5 if k%2 else -s*.4),G-(0 if k%2 else 3)); jn=((b[0]+w[0])/2+(d*.32),(b[1]+w[1])/2-9); c.f([(b[0]-8,b[1]),(b[0]+8,b[1]),(jn[0]+6,jn[1]),(jn[0]-6,jn[1]+3)],'pag',-.6 if k%2==0 else .2,3,False); c.f([(jn[0]-7,jn[1]-3),(jn[0]+7,jn[1]-1),(w[0]+4,w[1]),(w[0]-2,w[1])],'pag',-.4 if k%2==0 else .5,3,False)
    # capa de baixo, miolo e garganta
    c.f([v(-8,16),v(76,20),v(80,27),v(74,34),v(-6,32),v(-13,24)],'cpa',-.1,7,False); m=c.f([v(-4,2),v(70,8),v(72,21),v(-4,19)],'pag',.1,4,False); [c.l([v(-2,5+k*4),v(70,10+k*3.4)],1.2,'pag',1,m) for k in range(4)]
    c.flat(c.poly([u(-32,2),u(38,-2),u(44,8),v(70,8),v(0,4)],False),'goe',1); c.flat(c.poly([u(-26,4),u(22,2),v(46,7),v(4,4)],False),'goe',0)
    # lingua: marcador de pagina
    L=22+j*.75; g=P['a']+j*.35+6; t=giro(*v(8,3),g); z=[t(0,0),t(L*.4,-9),t(L*.8,2),t(L+18*P['t'],14+s*.3)]; r=curva4(z); [c.e(*p,8.4-k*.1,4.6,'goe',.9,4,math.radians(g)) for k,p in enumerate(r)]; e=r[-1]; c.f([(e[0]-4,e[1]-7),(e[0]+17,e[1]-2),(e[0]+8,e[1]+3),(e[0]+15,e[1]+11),(e[0]-5,e[1]+7)],'goe',1.1,4,False); c.l(r[2:],1.6,'ama',3)
    # capa de cima: couro com lombada, cantoneiras e cara
    m=c.f([u(-34,-6),u(40,-10),u(43,4),u(-32,8)],'pag',.4,4,False); [c.l([u(-33,-3+k*4),u(42,-7+k*4)],1.2,'pag',1,m) for k in range(3)]
    f=c.f([u(-44,0),u(-46,-24),u(-36,-42),u(-8,-48),u(26,-44),u(46,-28),u(52,-8),u(42,-5),u(-6,-1),u(-34,6)],'cpa',.5,15)
    c.l([u(-34,-40),u(-30,-20),u(-32,3)],3,'cpa',1,f); c.l([u(-30,-41),u(-26,-20),u(-28,2)],1.5,'cob2',4,f); c.f([u(38,-34),u(47,-27),u(53,-8),u(41,-7),u(43,-20)],'cob2',.6,4)
    for p in([(-20,-44),(-14,-33),(-22,-22)],[(2,-46),(4,-36),(-4,-28)],[(22,-43),(17,-34),(24,-27)]): c.l([u(*q) for q in p],2.4,'cpa',1,f); c.l([u(a+2,b) for a,b in p],1.3,'cpa',5,f)
    for a,k in((-8,7.6),(22,6.6)):
        c.flat(c.poly([u(a-k*1.3,-21 if a<9 else -14),u(a+k*1.3,-13 if a<9 else -21),u(a+k*.8,-8),u(a-k*.8,-8)],False),'coal',0)
        if i==5: xis(c,*u(a,-13),3.4,'iri',5)
        else: c.flat(c.ell(*u(a+.6,-12.6),k*.66,3.6),'iri',3); c.flat(c.ell(*u(a+1.6,-12.6),k*.3,2.6),'iri',5)
        c.f([u(a-k*1.5,-24 if a<9 else -15),u(a+k*1.5,-14 if a<9 else -25),u(a+k*1.4,-19 if a<9 else -30),u(a-k*1.4,-29 if a<9 else -20)],'cpa',1.3,3,False)
    # presas
    dentes(c,[(u(-22+k*9.4,5-k*.9),90+P['a']+(k-3)*3) for k in range(7)],13); dentes(c,[(v(16+k*9.6,7+k*.3),-90+P['a']+j*.75) for k in range(6)],11,'bone',.5)
    c.f([u(34,-8),u(46,-9),u(56,10),u(47,20),u(50,8),u(40,3)],'bone',.8,4)
    c.f([u(-34,0),u(-24,1),u(-22,14),u(-30,24),u(-29,12)],'bone',.4,4)
    # folhas arrancadas
    for k,(a,b) in enumerate(((-66,-22),(-60,12),(-74,-52))): w=giro(x+a-s*(1+k*.3),y+b+s*(k-1)*.6,k*40-20+s*2); n=c.f([w(-8,-10),w(8,-10),w(8,10),w(-8,10)],'pag',.6,3,False); [c.l([w(-5,d),w(5,d)],1.1,'pag',1,n) for d in(-6,-2,2)]; c.l([w(-4,6),w(3,6)],1.6,'san',3,n)
    return c.out()

# ---------- escola: Fiscal de Prova ----------
def fiscal(i):
    P=[dict(x=84,y=0,a=0,o=(5,3),s=0,b=0,k=1.0,g=0),dict(x=84,y=-4,a=1,o=(5,4),s=5,b=0,k=1.06,g=0),dict(x=76,y=-9,a=-12,o=(2,-4),s=-8,b=0,k=.62,g=.6),dict(x=92,y=2,a=11,o=(12,1),s=13,b=0,k=1.3,g=1),dict(x=88,y=3,a=8,o=(9,3),s=8,b=0,k=1.1,g=.3),dict(x=74,y=-4,a=-16,o=(-4,0),s=-12,b=1,k=.5,g=0),dict(x=82,y=20,a=6,o=(3,5),s=2,b=1,k=.8,g=0),dict(x=82,y=0,a=0,o=(0,0),s=0,b=1,k=1,g=0)]
    P=pose(P,i); fim=queda(i); c=T(296,184,54,1.0); x,y,s=P['x'],56+P['y'],P['s']
    if fim==2:
        c.f([(38,G),(46,G-24),(66,G-38),(94,G-38),(114,G-22),(122,G)],'tea',.4,17); c.f([(50,G-14),(80,G-20),(110,G-13),(104,G-7),(80,G-10),(56,G-7)],'tea',1.1,4); c.l([(52,G-9),(80,G-12),(108,G-9)],2.4,'coal',0); c.f([(120,G-4),(150,G-12),(176,G-3),(150,G)],'pag',.6,3,False); c.f([(60,G-44),(94,G-54),(116,G-42),(82,G-32)],'tin',.8,3,False); c.l([(88,G-43),(110,G-38),(112,G-26)],2,'cob2',4); return c.out()
    u=giro(x,y,P['a'])
    # barba de fios verdes que ele arrasta
    for k in range(9): a=-34+k*7; b=u(a,24); tent(c,[b,(b[0]-6-s*.4,b[1]+12),(b[0]+5-s*.9,b[1]+22),(b[0]-9-s*1.5,min(G-1,b[1]+30+(k%3)*7))],4.4,1.2,'mgo',-.4 if k%2 else .2)
    # letras do gabarito girando
    LET={'A':('0110','1001','1111','1001','1001'),'B':('1110','1001','1110','1001','1110'),'C':('0111','1000','1000','1000','0111'),'D':('1110','1001','1001','1001','1110'),'E':('1111','1000','1110','1000','1111')}
    for k,n in enumerate('ABCDE'):
        g=math.radians((-196,-166,-14,14,-38)[k]+s*.8); X,Y=x+math.cos(g)*70,y+6+math.sin(g)*62; tr=3.2 
        for d in(0,1):
            for a,r_ in enumerate(LET[n]):
                for b,z in enumerate(r_):
                    if z=='1': p,q=X+(b-2)*tr-d*1.4+1.4,Y+(a-2.5)*tr-d*1.4+1.4; c.flat(c.poly([(p,q),(p+tr,q),(p+tr,q+tr),(p,q+tr)],False),'san' if d else 'coal',(4 if k%2 else 3) if d else 0)
    m=c.f([u(-42,4),u(-40,-20),u(-24,-39),u(2,-45),u(28,-37),u(43,-16),u(43,8),u(32,28),u(8,38),u(-18,35),u(-36,22)],'tea',.4,25)
    for p in([(-34,-14),(-26,-26),(-16,-23),(-20,-14)],[(-38,6),(-30,12),(-32,21)],[(20,-34),(30,-26),(27,-18)]): c.l([u(*q) for q in p],2.6,'tea',1,m); c.l([u(a+1.6,b+1.6) for a,b in p],1.2,'tea',5,m)
    # olho gigante
    c.flat(c.ell(*u(12,3),29,24,math.radians(P['a'])),'tea',0); c.e(*u(12,3),26,21,'cam',.9,16)
    for g in(150,172,195,215,130): p=giro(*u(12,3),g+P['a']); c.l([p(25,0),p(18,2),p(13,-1)],1.4,'san',3)
    X,Y=u(12+P['o'][0],3+P['o'][1])
    if i==5: xis(c,X,Y,9,'san',2)
    else:
        c.flat(c.ell(X,Y,14.4,14.4),'mgo',0); c.flat(c.ell(X,Y,12.8,12.8),'mgo',3); [c.l([giro(X,Y,g)(6,0),giro(X,Y,g)(12,0)],1.5,'mgo',5 if g%60 else 1) for g in range(0,360,30)]; c.flat(c.ell(X,Y,7*P['k'],7.6*P['k']),'coal',0); c.flat(c.ell(X-4,Y-5,3,2.6),'cam',5)
        if P['g']>.2: w=12*P['g']; c.f([(X+5,Y-4),(X+82,Y-w-4),(X+90,Y),(X+82,Y+w+4),(X+5,Y+4)],'mgo',1.6,4,False); c.f([(X+4,Y-2),(X+82,Y-w*.45),(X+86,Y),(X+82,Y+w*.45),(X+4,Y+2)],'cam',2,2,False)
    # palpebras severas
    c.f([u(-18,-3),u(-11,-19),u(8,-26),u(30,-19),u(41,1),u(31,-6+P['g']*-5),u(12,-11-P['g']*5),u(-6,-6-P['g']*4)],'tea',.9,7); c.l([u(-18,-3),u(-6,-6-P['g']*4),u(12,-11-P['g']*5),u(31,-6-P['g']*5),u(41,1)],2.6,'tea',0); c.f([u(-14,12),u(-2,22),u(13,25),u(29,21),u(39,10),u(33,25),u(12,33),u(-8,28)],'tea',.4,5)
    c.f([u(-14,-22),u(6,-35),u(30,-30),u(40,-17),u(27,-23),u(7,-27)],'tin',.7,4)
    # barrete de formatura
    c.f([u(-26,-34),u(20,-41),u(22,-50),u(-26,-46)],'tin',.2,6); c.f([u(-46,-49),u(-6,-66),u(42,-55),u(2,-38)],'tin',.9,5,False); c.e(*u(-2,-52),3,2.4,'cob2',.8,2); q=u(-36,-46); c.l(curva4([u(-2,-52),u(-20,-50),q,(q[0]-s*.6,q[1]+17)]),2.2,'cob2',4); c.f([(q[0]-3-s*.6,q[1]+15),(q[0]+3-s*.6,q[1]+15),(q[0]+5-s,q[1]+29),(q[0]-5-s,q[1]+29)],'cob2',.6,3,False)
    # caderno de prova flutuando na frente
    w=giro(x+34+s*.3,min(G-20,y+52),P['a']*.6-4); c.f([w(-35,-6),w(0,2),w(35,-9),w(38,10),w(0,20),w(-37,12)],'azu',-.2,5,False)
    for d in(-1,1):
        n=c.f([w(0,-1),w(d*16,-9),w(d*33,-9 if d>0 else -6),w(d*35,7),w(d*17,8),w(0,16)],'pag',.7 if d>0 else .4,4,False)
        for r_ in range(3):
            for k in range(4): z=w(d*(8+k*7),-2+r_*5.4-(abs(k-1.5)*.4)); c.flat(c.ell(*z,2,1.7),'san' if (k+r_)%4==1 else 'pag',3 if (k+r_)%4==1 else 1)
    return c.out()

# ---------- deserto: Borra do Tanque ----------
def boca(c,x,y,a,r,ab,q=.3):
    u=giro(x,y,a); c.f([u(-r-4,0),u(-r*.5,-ab-4),u(r*.5,-ab-4),u(r+4,0),u(r*.5,ab+4),u(-r*.5,ab+4)],'bor',1,5); c.flat(c.poly([u(-r,0),u(-r*.5,-ab),u(r*.5,-ab),u(r,0),u(r*.5,ab),u(-r*.5,ab)]),'goe',1); c.flat(c.ell(*u(0,ab*.2),r*.6,ab*.6,math.radians(a)),'coal',0)
    n=max(3,int(r/4)); t=lambda f:1-abs(f)**2.2*.55
    for k in range(n): f=(k+.5)/n*2-1; dentes(c,[(u(f*r*.86,-ab*t(f)),a+90)],ab*.72+2,'bone',.9,r*.8/n); dentes(c,[(u(f*r*.86,ab*t(f)),a-90)],ab*.66+2,'bone',.5,r*.8/n)
def borra(i):
    P=[dict(x=86,y=0,w=1.0,j=14,s=0,m=(56,4),a=10,t=0),dict(x=86,y=0,w=1.04,j=18,s=5,m=(56,1),a=6,t=0),dict(x=76,y=0,w=.9,j=24,s=-9,m=(44,-34),a=-52,t=0),dict(x=98,y=0,w=1.08,j=33,s=15,m=(56,2),a=6,t=1),dict(x=94,y=0,w=1.1,j=20,s=9,m=(56,12),a=20,t=.3),dict(x=76,y=0,w=.92,j=28,s=-12,m=(48,-16),a=-30,t=0),dict(x=86,y=0,w=1.24,j=10,s=2,m=(64,22),a=40,t=0),dict(x=86,y=0,w=1.5,j=0,s=0,m=(0,0),a=0,t=0)]
    P=pose(P,i); fim=queda(i); c=T(316,180,60,1.0); x,s=P['x'],P['s']; h=P['w']; W_=h; H_=1/h
    if fim==2:
        c.f([(6,G),(24,G-9),(48,G-12),(78,G-19),(104,G-14),(134,G-10),(160,G)],'bor',.3,10); c.f([(-6,G),(10,G-4),(160,G-4),(176,G)],'pix',.6,3); [(c.flat(c.ell(a,b,4.4,3.4),'cam',4),xis(c,a,b,2.4,'san',2)) for a,b in((52,G-8),(84,G-13),(112,G-8))]; dentes(c,[((64+k*6,G-6),-80+k*7) for k in range(6)],8); [c.e(a,G-9-k*3,5-k,4.4-k,'bor',.8,3) for k,a in enumerate((30,40,132))]; return c.out()
    u=lambda a,b:(x+a*W_+s*(-b/100)*.6,G+b*H_)
    # poca de oleo e bomba caida meio engolida
    c.f([(x-78*W_,G),(x-60*W_,G-5),(x+60*W_,G-5),(x+80*W_,G)],'pix',.7,4)
    b=giro(*u(-40,-80),-24-s*.4); c.f([b(-15,-34),b(15,-34),b(15,34),b(-15,34)],'san',.2,7,False); c.f([b(-10,-28),b(10,-28),b(10,-12),b(-10,-12)],'cam',.6,3,False); c.l([b(-6,-20),b(6,-20)],3,'coal',1); c.f([b(-17,-40),b(17,-40),b(17,-33),b(-17,-33)],'cam',.3,3,False); c.l([b(-15,-6),b(15,-6)],3,'ama',3)
    # mangueira com bico vira braco
    M=u(P['m'][0],-62+P['m'][1]); z=curva4([b(12,-22),(x+6-s*.5,G-150*H_),(x+58,G-136*H_),giro(*M,P['a'])(-14,0)]); c.l(z,9.4,'tin',1); c.l(z,6.4,'tin',2); c.l([(a-1,b_-1.6) for a,b_ in z],1.8,'tin',5)
    # corpo de bolhas
    m=c.f([u(-66,0),u(-68,-22),u(-52,-38),u(-56,-62),u(-36,-84),u(-14,-90),u(6,-104),u(30,-98),u(40,-78),u(56,-62),u(54,-40),u(68,-22),u(64,0)],'bor',.1,24)
    for a,b_,r,k in((-50,-18,17,-.4),(-38,-56,17,.1),(-10,-78,19,.5),(20,-88,16,.7),(38,-54,17,.2),(50,-17,16,-.1),(-20,-28,16,.1)): c.e(*u(a,b_),r*W_,r*H_,'bor',k,11)
    for a,b_ in((-60,-8),(-30,-12),(24,-8),(58,-7)): c.limb(u(a,b_),(u(a,0)[0],G-2),6,8,'bor',-.2)
    # tres bocas: a grande ataca, as outras reclamam
    boca(c,*u(20,-46),-12+s*.5,26,P['j']*.62); boca(c,*u(-34,-52),24,13,4+P['j']*.2); boca(c,*u(-20,-15),-6,16,3+P['j']*.16)
    # olhos de todo tamanho
    for k,(a,b_,r) in enumerate(((0,-88,8.5),(23,-95,7),(-22,-76,5),(43,-68,5),(-52,-30,5.4),(12,-14,4.4),(46,-20,5.6))):
        p=u(a,b_); c.flat(c.ell(*p,r+1.8,r+1.4),'bor',0); c.e(*p,r,r*.94,'cam',.8,r*.8)
        if i==5: xis(c,*p,r*.5,'san',2)
        else: c.flat(c.ell(p[0]+r*.32,p[1]+r*.1,r*.52,r*.52),'san',3); c.flat(c.ell(p[0]+r*.4,p[1]+r*.1,r*.22,r*.4),'coal',0); r>6 and c.l([(p[0]-r-1,p[1]-r*1.1),(p[0]+r+1,p[1]-r*.5)],3,'bor',1)
    # garras de osso e pingos
    for a,b_,g in((-66,-20,160),(-62,-30,186),(66,-12,14),(64,-24,-14)): dentes(c,[(u(a,b_),g)],20,'bone',.6,5)
    for a,b_ in((-44,-34),(34,-30),(2,-28)): pingo(c,*u(a,b_),12+abs(s)*.4,3,'bor')
    n=giro(*M,P['a']); c.f([n(-18,-6),n(4,-7),n(6,8),n(-6,9),n(-9,20),n(-16,19),n(-18,6)],'plt',.5,5,False); c.f([n(3,-5),n(20,-3.6),n(34,4),n(32,8),n(18,3),n(4,4)],'plt',.9,3); c.l([n(-14,-3),n(2,-4)],2.6,'san',4)
    if P['t']>.8: k=n(33,6); c.f([(k[0]-3,k[1]-4),(k[0]+16,k[1]-9),(k[0]+36,k[1]-2),(k[0]+46,k[1]+13),(k[0]+33,k[1]+8),(k[0]+35,k[1]+22),(k[0]+22,k[1]+10),(k[0]+12,k[1]+15),(k[0]-3,k[1]+5)],'pix',.9,7); c.e(k[0]+46,k[1]+26,3.4,4,'pix',1.2,3)
    elif P['t']>.2: k=n(33,6); c.l([k,(k[0]+3,G-3)],4,'pix',2); c.f([(k[0]-18,G),(k[0]-6,G-5),(k[0]+14,G-5),(k[0]+24,G)],'pix',.8,3)
    else: k=n(33,7); c.e(k[0],k[1]+4+abs(s)*.5,2.4,3.4,'pix',1.2,2)
    return c.out()

# ---------- deserto: Calango Turbinado ----------
def calango(i):
    P=[dict(x=80,y=0,a=-6,h=(0,0),j=8,s=0,f=.6,p=(18,-14)),dict(x=80,y=2.6,a=-5,h=(0,2),j=11,s=4,f=.8,p=(18,-14)),dict(x=66,y=10,a=6,h=(-10,-6),j=16,s=-9,f=1.2,p=(26,-18)),dict(x=100,y=2,a=-2,h=(8,7),j=36,s=16,f=1.9,p=(38,-42)),
       dict(x=94,y=6,a=3,h=(5,8),j=16,s=9,f=.9,p=(32,-30)),dict(x=68,y=-1,a=-20,h=(-8,-5),j=28,s=-13,f=.3,p=(6,-24)),dict(x=78,y=20,a=6,h=(2,12),j=14,s=2,f=.1,p=(26,-24)),dict(x=80,y=0,a=0,h=(0,0),j=16,s=0,f=0,p=(14,-12))]
    P=pose(P,i); fim=queda(i); c=T(330,172,96,1.0); x,y,s=P['x'],68+P['y'],P['s']
    if fim==2: c.af=vira(76,0)
    u=giro(x,y,P['a'])
    # cauda chicote
    z=tent(c,[u(-26,4),u(-62,2-s*.2),u(-84-s*.3,34),u(-112-s*.4,8-s*.4)],15,2.4,'cal',.1); n=len(z)
    for k in range(8,n-1,11): c.f([(z[k][0]-3,z[k][1]+2),(z[k][0]+4,z[k][1]-2),(z[k][0]-11+k*.1,z[k][1]-19+k*.2)],'san',.5,2,False)
    def perna(d,k):
        a=u(-13 if k>=0 else -5,8); jo=(x+d*.6+17,(a[1]+G)/2-4); t=(x+d-9,G-20); f=(x+d+2,G-5); c.limb(a,jo,18,10,'cal',k); c.limb(jo,t,9,6,'cal',k); c.limb(t,f,6,6,'cal',k); c.f([(f[0]-9,G),(f[0]-7,G-8),(f[0]+8,G-9),(f[0]+20,G-3),(f[0]+20,G)],'cal',k+.2,4); [c.f([(f[0]+g,G-5),(f[0]+g+11,G),(f[0]+g-1,G)],'bone',k*.4+.5,2,False) for g in(5,12,18)]; c.f([(f[0]-2,G-9),(f[0]+5,G-25),(f[0]+12,G-11)],'bone',k*.4+.7,3)
        c.l([(t[0]-5,t[1]-2),(t[0]+6,t[1]+1)],5,'san',2); c.l([(t[0]-5,t[1]-4),(t[0]+6,t[1]-1)],1.4,'san',4)
    perna(P['p'][0],-.9)
    # escapamentos cromados
    for k,(a,b) in enumerate(((-22,-20),(-10,-25))):
        p=curva4([u(a+18,b+14),u(a+8,b-4),u(a-6,b-8),u(a-26,b-17)]); [c.e(*q,6,6,'plt',.6 if j%4 else 0,5) for j,q in enumerate(p)]; e=p[-1]; w=giro(*e,P['a']+205); c.f([w(-4,-7),w(7,-9),w(7,9),w(-4,7)],'plt',.9,4,False); c.flat(c.ell(*w(8,0),3,7.4,math.radians(P['a']+205)),'coal',0)
        if P['f']>.25:
            L=26*P['f']; [c.f([w(7,-6*g),w(7+L*g*.6,-7*g),w(7+L*g*1.3,(2 if k else -2)),w(7+L*g*.6,7*g),w(7,6*g)],r_,1.4,3) for g,r_ in((1,'lav'),(.6,'ama'),(.34,'cam'))]
        elif fim<2: fumaca(c,*w(14,0),3,-4,'plt')
    m=c.f([u(-38,4),u(-36,-14),u(-16,-26),u(12,-24),u(34,-20),u(42,-4),u(32,12),u(8,18),u(-20,21),u(-34,15)],'cal',.4,20); c.f([u(-24,17),u(6,8),u(32,3),u(34,10),u(10,17),u(-14,22)],'pag',.1,6)
    [c.l([u(a,-20+abs(a)*.12),u(a-6,-6),u(a-2,4)],4.4,'cal',1,m) for a in(-24,-10,4,18)]; c.l([u(-32,-3),u(-4,-9),u(30,-7)],4,'san',3,m); c.l([u(-32,1),u(-4,-5),u(30,-3)],1.6,'cam',4,m)
    v=u(0,-1); c.e(*v,9,8.4,'cam',.9,3); [c.l([giro(*v,P['a'])(a,-4),giro(*v,P['a'])(a+(0 if k!=1 else 0),4)],2,'coal',0) for k,a in enumerate((-2.6,2.6))]
    for k in range(6): a=-26+k*11; c.f([u(a-5,-21+abs(a)*.08),u(a+6,-22+abs(a)*.08),u(a-9-s*.15,-37+abs(a)*.1)],'san',.7,3,False)
    perna(P['p'][1],.1)
    # bracinho com garras
    b=u(29,6); e=(b[0]+7,b[1]+13); g=(b[0]+20,b[1]+(12 if i!=3 else 2)); c.limb(b,e,6,4.6,'cal',.4); c.limb(e,g,4.6,3.8,'cal',.5); dentes(c,[(g,a) for a in(-20,12,44)],11,'bone',.7,2.4)
    # pescoco e cabeca de predador com oculos de corrida
    hx,hy=u(66,-37); hx+=P['h'][0]; hy+=P['h'][1]; c.limb(u(28,-9),(hx-15,hy+3),19,14,'cal',.4); w=giro(hx,hy,P['a']*.5+4); r=giro(*w(-6,6),P['a']*.5+4+P['j'])
    for k in range(4): q=w(-15-k*7,-13+k*7); c.f([(q[0]-4,q[1]+3),(q[0]+5,q[1]-3),(q[0]-13-s*.2,q[1]-13)],'san',.7,3,False)
    c.flat(c.poly([w(-6,4),w(39,8),r(38,3),r(2,3)],False),'goe',1); c.f([r(-10,-3),r(3,3),r(22,3),r(39,0),r(41,5),r(27,12),r(3,12),r(-9,7)],'cal',0,6); dentes(c,[(r(9+k*6,4),-86+P['j']+P['a']*.5) for k in range(5)],8,'bone',.6,2.4); P['j']>14 and c.f([r(4,2),r(18,-4),r(33,-3-s*.2),r(30,2),r(16,3)],'goe',1.1,3)
    c.f([w(-20,-3),w(-13,-16),w(3,-18),w(15,-11),w(32,-7),w(43,0),w(41,8),w(22,9),w(2,9),w(-15,10)],'cal',.8,13); dentes(c,[(w(6+k*6,8),94+P['a']*.5) for k in range(6)],9,'bone',.9,2.6); c.flat(c.ell(*w(39,-.6),1.8,1.5),'coal',0); [c.l([w(a,-9),w(a-5,2)],2.6,'cal',1) for a in(-11,-17)]
    c.l([w(-19,-7),w(0,-9)],4.4,'san',2); c.e(*w(5,-6),9.6,8,'plt',.8,4,math.radians(P['a']*.5)); c.flat(c.ell(*w(5.6,-6),7,5.6),'coal',0)
    if i==5: xis(c,*w(5.6,-6),3.2,'ama',4)
    else: c.flat(c.ell(*w(6,-5.6),5.6,4.4),'lav',3); c.flat(c.ell(*w(7.4,-5.6),1.6,3.8),'coal',0); c.l([w(2,-9),w(5,-10)],1.6,'cam',5)
    c.f([w(-3,-15),w(9,-15),w(17,-7),w(11,-10),w(2,-13)],'cal',1.2,3)
    return c.out()

# ---------- torre: Despachante do Alem ----------
def despachante(i):
    P=[dict(x=86,y=0,l=4,h=(0,0),m=(42,16),n=(-40,14),s=0,j=6,r=0,t=0),dict(x=86,y=-4,l=4,h=(0,-1),m=(42,18),n=(-40,12),s=5,j=9,r=6,t=0),dict(x=76,y=-10,l=-10,h=(-3,-2),m=(18,-40),n=(-44,-8),s=-9,j=16,r=-8,t=0),dict(x=94,y=5,l=22,h=(6,5),m=(48,4),n=(-48,-14),s=15,j=30,r=10,t=1),
       dict(x=92,y=6,l=17,h=(4,4),m=(44,18),n=(-46,2),s=9,j=14,r=4,t=0),dict(x=76,y=-3,l=-15,h=(-7,-3),m=(38,-14),n=(-42,-22),s=-13,j=26,r=-12,t=0),dict(x=84,y=22,l=8,h=(4,9),m=(40,22),n=(-34,24),s=2,j=16,r=0,t=0),dict(x=84,y=0,l=0,h=(0,0),m=(0,0),n=(0,0),s=0,j=10,r=0,t=0)]
    P=pose(P,i); fim=queda(i); c=T(296,188,62,1.0); x,y,l,s=P['x'],P['y'],P['l'],P['s']
    def pasta(X,Y,a):
        u=giro(X,Y,a); c.l(curva4([u(-7,-2),u(-7,-10),u(7,-10),u(7,-2)]),3,'lea',1); m=c.f([u(-24,0),u(24,0),u(25,30),u(-25,30)],'lea',.6,7,False); c.l([u(-24,11),u(24,11)],2,'lea',1,m); c.f([u(-5,7),u(5,7),u(5,16),u(-5,16)],'cob2',.8,2,False); [c.f([u(d,1),u(d+3,-9-k*3),u(d+12,-7-k*3),u(d+11,1)],'pag',.7,2,False) for k,d in enumerate((-19,8))]
    if fim==2:
        z=tent(c,[(22,G-8),(48,G-22),(76,G-2),(112,G-12)],8,14,'ver5',.3); [c.l([(p[0]-3,p[1]-11),(p[0]+2,p[1]+9)],2,'ver5',1) for p in z[9::11]]; [c.f([(112,G-12),(112+math.cos(math.radians(a))*34,G-12+math.sin(math.radians(a))*34),(112+math.cos(math.radians(a+20))*30,G-12+math.sin(math.radians(a+20))*30)],'gol',k*.3-.3,3,False) for k,a in enumerate((-160,-135,-110,-85,-60))]; c.f([(100,G),(102,G-20),(114,G-27),(127,G-20),(130,G-6),(124,G)],'lim',.6,10); [xis(c,a,G-14,2.8,'coal',0) for a in(113,122)]; pasta(158,G-30,0); return c.out()
    q=(x,88+y); o=(x+l*.8,52+y); hx,hy=o[0]+8+P['h'][0]+l*.2,o[1]-24+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    # asas de mosca
    for a,L,k in((-158,58,-.4),(-128,64,.1),(-22,50,-.4),(-50,58,0)):
        w=giro(o[0]+(-10 if a<-90 else 8),o[1]-10,a+P['r']*(1 if a<-90 else -1)); m=c.f([w(0,-3),w(L*.4,-10),w(L*.85,-13),w(L,-3),w(L*.8,8),w(L*.35,7),w(0,3)],'asa',k+.4,7); [c.l([w(4,0),w(L*.5,d*.6),w(L*.9,d)],1.4,'asa',1,m) for d in(-8,0,5)]
    # corpo de verme enrolado
    z=curva4([(o[0]-2,o[1]+12),(q[0]+20-s*.3,q[1]+4),(q[0]+16-s*.6,G+8),(q[0]-22-s,G-14)])+curva4([(q[0]-22-s,G-14),(q[0]-44-s*1.3,G-24),(q[0]-58-s*1.5,G-4),(q[0]-66-s*1.8,G-32)]); n=len(z)
    for k in range(n-1,-1,-1): f=k/n; w=21*(1-f)**.7+3; X,Y=z[k][0],min(z[k][1],G-w*.8); c.e(X,Y,w,w*.84,'ver5',.4 if k%3 else -.3,8); k%6==3 and k<n*.8 and c.f([(X+w*.6,Y-4),(X+w*1.5,Y+3),(X+w*.6,Y+6)],'lim',.2,2,False); k%4==1 and [c.e(X+d*w*.4,Y,1.8,1.8,'cpa',.8,1) for d in(-1,.6)]
    e=z[-1]; c.f([(e[0]-6,e[1]+5),(e[0]-7,e[1]-15),(e[0]+7,e[1]+1)],'lim',.6,3)
    s1=(o[0]-14,o[1]-6); e=((s1[0]+N[0])/2-3,(s1[1]+N[1])/2+10); c.limb(s1,e,7,5.4,'lim',-.8); c.limb(e,N,5.4,4.4,'lim',-.7); unhas(c,N,130 if N[1]>o[1] else 210,'lim',-.3,1.15)
    # gola em leque com varetas
    for k in range(9):
        a=-204+k*28.5; w=giro(o[0]+2,o[1]-15,a+l*.5-s*.4); L=40+6*math.sin(k/8*3.14); c.f([w(4,-4),w(L*.7,-13),w(L,-9),w(L-6,0),w(L,9),w(L*.7,13),w(4,4)],'gol',-.5+(k%2)*.4,5); c.l([w(4,0),w(L+7,0)],3.2,'ver5',4); dentes(c,[(w(L+4,0),a+l*.5-s*.4)],8,'ver5',1,2)
    # paleto de despachante sobre o verme
    m=c.f([(o[0]-22,o[1]-10),(o[0]-8,o[1]-16),(o[0]+12,o[1]-15),(o[0]+23,o[1]-7),(o[0]+18,o[1]+14),(o[0]+16-s*.2,o[1]+34),(o[0]+7,o[1]+22),(o[0]-4-s*.2,o[1]+25),(o[0]-16-s*.4,o[1]+36),(o[0]-20,o[1]+14)],'tin',.8,14); c.f([(o[0]-3,o[1]-14),(o[0]+12,o[1]-14),(o[0]+6,o[1]+13)],'cam',.5,4,False); c.f([(o[0]+2,o[1]-12),(o[0]+8,o[1]-12),(o[0]+10-s*.2,o[1]+4),(o[0]+6-s*.3,o[1]+12),(o[0]+2,o[1]+4)],'cpa',.8,3)
    c.f([(o[0]-5,o[1]-15),(o[0]-13,o[1]-8),(o[0]+3,o[1]+16)],'tin',1.6,3,False); c.f([(o[0]+13,o[1]-15),(o[0]+19,o[1]-7),(o[0]+8,o[1]+16)],'tin',1.3,3,False); [c.l([(o[0]-17+k*3,o[1]+1),(o[0]-17+k*3,o[1]-8-k%2*2)],2,('azu','san','ama')[k],3) for k in range(3)]
    # caveira verde de queixo comprido
    u=giro(hx,hy,l*.4); w=giro(*u(0,7),l*.4+P['j']); c.flat(c.poly([u(-2,6),u(17,6),w(14,3),w(0,4)],False),'coal',0); c.f([w(-7,-3),w(2,3),w(15,2),w(17,9),w(11,22),w(3,18),w(-5,9)],'lim',0,6); dentes(c,[(w(4+k*4,3),-86+P['j']) for k in range(3)],5,'bone',.6,1.8)
    f=c.f([u(-15,0),u(-14,-14),u(-4,-22),u(8,-21),u(17,-11),u(17,0),u(20,6),u(12,9),u(-3,8),u(-12,7)],'lim',.8,12); dentes(c,[(u(2+k*4.4,8),92+l*.4) for k in range(4)],6,'bone',.9,1.9); [c.l([u(a,b),u(a+4,b+5)],1.6,'lim',1,f) for a,b in((-9,-17),(-11,-6),(2,-20))]
    for a,k in((1,5.4),(12,4.6)):
        c.flat(c.ell(*u(a,-5),k,k*1.1),'coal',0)
        if i==5: xis(c,*u(a,-5),2.8,'cpa',5)
        else: c.flat(c.ell(*u(a+.6,-4.6),2.2,2.4),'cpa',4); c.flat(c.ell(*u(a+1,-4.8),1,1.1),'cpa',5)
    c.l([u(-6,-9),u(1,-11),u(7,-8)],1.8,'cob2',4); c.l([u(8,-9),u(13,-10),u(18,-6)],1.8,'cob2',4); c.flat(c.poly([u(16,1),u(18,3),u(15,4)],False),'coal',0)
    # braco da pasta
    s2=(o[0]+18,o[1]-5); e=((s2[0]+M[0])/2,(s2[1]+M[1])/2+(10 if i!=2 else 4)); 
    if i==2: pasta(M[0]-6,M[1]+2,200)
    elif P['t']>.5: pasta(M[0]+4,M[1]+2,-68)
    else: pasta(M[0]+2,M[1]+4,-s*.8)
    c.limb(s2,e,8,6,'lim',.3); c.limb(e,M,6,5,'lim',.5); c.f([(s2[0]-8,s2[1]-8),(s2[0]+7,s2[1]-7),(e[0]+5,e[1]-4),(e[0]-3,e[1]+8),(s2[0]-6,s2[1]+8)],'tin',1,6); unhas(c,M,70 if P['t']<.5 else 10,'lim',.9,1.1)
    if P['t']>.8: [c.f([(M[0]+a,M[1]+b),(M[0]+a+13,M[1]+b-4),(M[0]+a+16,M[1]+b+9),(M[0]+a+3,M[1]+b+13)],'pag',.8,3,False) for a,b in((34,-30),(46,-8),(36,14))]
    return c.out()

# ---------- torre: Ladrao de Lembrancas ----------
def foto_(c,x,y,a,k=0):
    u=giro(x,y,a); c.f([u(-12,-13),u(12,-13),u(12,15),u(-12,15)],'cam',.7,3,False); m=c.flat(c.poly([u(-9,-10),u(9,-10),u(9,7),u(-9,7)],False),('azu','ama','mgo')[k%3],3)
    if k%3==0: c.flat(c.ell(*u(0,-2),4,4),'pel',4); c.flat(c.poly([u(-6,7),u(-4,2),u(4,2),u(6,7)],False),'san',3)
    elif k%3==1: c.flat(c.poly([u(-6,7),u(-6,-1),u(0,-7),u(6,-1),u(6,7)],False),'san',2); c.flat(c.poly([u(-2,7),u(-2,2),u(2,2),u(2,7)],False),'coal',1)
    else: c.flat(c.ell(*u(-3,-1),4,4),'san',4); c.flat(c.ell(*u(3,-1),4,4),'san',4); c.flat(c.poly([u(-7,0),u(7,0),u(0,7)],False),'san',4)
def ladrao(i):
    P=[dict(x=86,y=0,a=0,s=0,e=0,k=1.0,j=6),dict(x=86,y=-5,a=2,s=6,e=0,k=1.05,j=9),dict(x=74,y=-9,a=-14,s=-10,e=-.6,k=.9,j=14),dict(x=96,y=2,a=12,s=16,e=1,k=1.08,j=26),dict(x=92,y=3,a=9,s=10,e=.5,k=1.0,j=14),dict(x=74,y=-3,a=-17,s=-14,e=-.4,k=.9,j=22),dict(x=84,y=24,a=6,s=3,e=0,k=.96,j=8),dict(x=84,y=0,a=0,s=0,e=0,k=1,j=4)]
    P=pose(P,i); fim=queda(i); c=T(318,188,64,1.0); x,y,s,e_=P['x'],56+P['y'],P['s'],P['e']
    if fim==2:
        [tent(c,p,6,2,'luz',.1) for p in([(60,G-8),(34,G-22),(20,G-2),(4,G-5)],[(110,G-8),(136,G-20),(150,G-2),(166,G-4)])]; c.f([(44,G),(48,G-22),(66,G-36),(98,G-37),(118,G-22),(122,G)],'nev',.4,15); [c.l(curva4([(56+k*14,G-8),(52+k*15,G-22),(66+k*12,G-22),(62+k*13,G-32)]),2.4,'nev',1) for k in range(4)]; [xis(c,a,G-16,4,'luz',4) for a in(78,102)]; [foto_(c,a,G-15,b,k) for k,(a,b) in enumerate(((20,-14),(140,10),(160,-6)))]; return c.out()
    u=giro(x,y,P['a'],P['k'])
    # tentaculos de luz: os de tras seguram lembrancas
    T1=[((-20,18),(-66,30),(-40,-40),(-66,-46),0),((-26,4),(-54,-6),(-76,28),(-72,40),1),((10,-26),(34,-70),(62,-64),(58,-38),2)]
    for a,b,d,e,k in T1: z=tent(c,[u(*a),u(b[0]-s*.3,b[1]),u(d[0]-s*.7,d[1]),u(e[0]-s*.9,e[1]+s*.3)],7,3,'luz',-.3,'cam'); foto_(c,z[-1][0],z[-1][1],-12+k*13-s,k)
    for k,(a,d) in enumerate(((-26,-40),(-12,-14),(6,8),(20,30))): b=u(a,28); sg=1 if k%2 else -1; tent(c,[b,(b[0]+sg*14,b[1]+16),(b[0]+d*.3-sg*14-s*.8,b[1]+30),(b[0]+d*.5-s*1.4,min(G-3,b[1]+44+k%2*6))],7.4,2,'luz',.1 if k%2 else -.4,'cam')
    # nucleo luminoso visto por baixo do cerebro escuro
    c.e(*u(2,10),36*P['k'],28*P['k'],'luz',.3,20)
    for a,b,t in((-34,-22,-150),(-20,-38,-122),(0,-44,-92),(20,-38,-62),(34,-24,-32)): w=giro(*u(a*.8,b*.8),t+P['a']-s*.7); c.f([w(-2,-8),w(14,-7),w(24+abs(s)*.3,2),w(12,4),w(-2,8)],'nev',.2,5)
    m=c.f([u(-40,8),u(-42,-14),u(-30,-33),u(-8,-42),u(18,-38),u(36,-22),u(41,-2),u(36,12),u(28,4),u(22,16),u(10,7),u(0,18),u(-10,8),u(-20,20),u(-28,8),u(-36,17)],'nev',.5,20)
    for p in([(-32,-20),(-20,-30),(-16,-18),(-26,-8)],[(-10,-38),(-2,-26),(-12,-16),(-4,-4)],[(12,-36),(8,-24),(22,-20),(16,-8)],[(28,-26),(26,-14),(35,-8)],[(-36,-4),(-28,2),(-20,-2)]): c.l(curva4([u(*q) for q in p]) if len(p)==4 else [u(*q) for q in p],2.8,'nev',0,m); q=[u(a+2,b+1.6) for a,b in p]; c.l(curva4(q) if len(p)==4 else q,1.4,'nev',5,m)
    # rosto: tres olhos de luz e boca que suga
    for a,b,r in((6,-8,7),(25,-9,6),(16,-23,4.6)):
        c.flat(c.ell(*u(a,b),r+2,r+1),'nev',0)
        if i==5: xis(c,*u(a,b),r*.55,'luz',5)
        else: c.flat(c.ell(*u(a,b),r,r*.8),'luz',2); c.flat(c.ell(*u(a+.8,b),r*.62,r*.52),'luz',4); c.flat(c.ell(*u(a+1.6,b),1.5,r*.5),'coal',0); r>5 and c.l([u(a-r-2,b-(8 if a<15 else 3)),u(a+r+2,b-(3 if a<15 else 8))],3.4,'nev',1)
    j=P['j']; g=u(18,9+j*.3); c.flat(c.ell(*g,11+j*.12,4+j*.45,math.radians(P['a'])),'luz',5); c.flat(c.ell(*g,9.4+j*.12,2.6+j*.42,math.radians(P['a'])),'coal',0); dentes(c,[((g[0]+math.cos(math.radians(t))*(9.6+j*.12),g[1]+math.sin(math.radians(t))*(3+j*.42)),t+180) for t in range(20,380,40)],5+j*.1,'bone',.8,2)
    # tentaculos da frente: um agarra
    L=48+e_*30; z=tent(c,[u(6,32),u(26,66),u(L+4,48-e_*18),u(L+18,14-e_*6+s*.2)],8.4,3.6,'luz',.6,'cam'); p=z[-1]; c.f([(p[0]-5,p[1]-6),(p[0]+10,p[1]-14),(p[0]+17,p[1]-2),(p[0]+10,p[1]+9),(p[0]-4,p[1]+6)],'luz',.9,6); c.e(p[0]+8,p[1]-2,3.6,4.6,'cam',.8,3)
    z=tent(c,[u(-24,18),u(-38,40),u(-12-s*.3,46),u(-14-s*.6,24)],7.6,3,'luz',.4,'cam')
    if e_>.8: [c.e(p[0]+24+k*8,p[1]-5+math.sin(k*2)*6,4.4-k*.7,4-k*.6,'luz',1.4,3) for k in range(4)]
    return c.out()

NOVOS={'pedregulho_aposentado':pedregulho,'apostila_faminta':apostila,'fiscal_de_prova':fiscal,'borra_do_tanque':borra,'calango_turbinado':calango,'despachante_do_alem':despachante,'ladrao_de_lembrancas':ladrao}
TEMPOS={n:tempos(1.5,(0,0,2,.2)) for n in NOVOS}
for n in('apostila_faminta','fiscal_de_prova','despachante_do_alem','ladrao_de_lembrancas'): TEMPOS[n]=tempos(1.2)
def um(t):
    n,k=t; q=TEMPOS[n][k]; r=NOVOS[n](q); return corta_chao(r,r.height-4) if queda(q) else r
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); tarefas=[(n,k) for n in NOVOS for k in range(12)]
    with ProcessPoolExecutor(6) as e: prontos=dict(zip(tarefas,e.map(um,tarefas)))
    for n in NOVOS:
        w,h=prontos[n,0].size; b=Image.new('RGBA',(w*12,h)); [b.paste(prontos[n,k],(k*w,0)) for k in range(12)]; b.save(f'{saida}/{n}.png')
