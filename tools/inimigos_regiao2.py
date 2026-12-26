"""Inimigos da regiao 2 (Academia Abandonada) em 128x96 (pe em y=91), virados para a direita.
Folha de batalha 768x96: 2 quadros de guarda, 3 de ataque, 1 de dano.
Uso: python3 tools/inimigos_regiao2.py [pasta de saida]"""
import os, sys, math
from inimigos import *
R.update({
 'os': hexs('3a2a38 75605c b39c80 e0cfa4 f7edcc fffdf0'),
 'fx': hexs('3e3038 78644f ac9468 d8c28e f0e2b4 fff8dc'),
 'gh': hexs('1d2428 39454a 5c6e68 879a86 b2c0a2 dbe2c4'),
 'ama':hexs('5a2c12 a05a18 dc9220 f8c53a ffe884 fffbd6'),
 'esc':hexs('0d1430 18254c 27407a 3f62a8 6a90d0 a6c4ee'),
 'ros':hexs('5a2038 a0455c d8788a f4aab0 ffd8d4'),
 'ave':hexs('4a4a66 848aa6 bcc2d4 e4e8f0 fbfcff'),
 'mol':hexs('4a1410 8a2418 c4401f e8702f ffb05a'),
})
def pol(x,y,ang,d): a=math.radians(ang); return (x+math.cos(a)*d,y+math.sin(a)*d)
def barra(c,x,y,ang,de,ate,e1,e2,r,b=0):
    """retangulo inclinado ao longo de um eixo que passa por (x,y)"""
    n=ang+90; a,q=pol(x,y,ang,de),pol(x,y,ang,ate)
    return c.f([pol(*a,n,e1),pol(*q,n,e2),pol(*q,n,-e2),pol(*a,n,-e1)],r,b,3,False)
def osso(c,a,b,w=1.9,q=0,r='os'):
    c.limb(a,b,w,w*.85,r,q); c.e(*a,w+.9,w+.7,r,q+.2,3); c.e(*b,w+.9,w+.7,r,q+.2,3)
def perna(c,q1,pe,larg,r,q=0,joelho=3,bota='lea'):
    j=((q1[0]+pe[0])/2+joelho,(q1[1]+pe[1])/2)
    if r=='os': osso(c,q1,j,larg,q); osso(c,j,(pe[0],pe[1]-4),larg,q)
    else: c.limb(q1,j,larg,larg*.85,r,q); c.limb(j,(pe[0],pe[1]-3),larg*.85,larg*.7,r,q)
    if bota: c.f([(pe[0]-3.5,pe[1]),(pe[0]-3.5,pe[1]-5),(pe[0]+2,pe[1]-5.5),(pe[0]+7,pe[1]-2.5),(pe[0]+7,pe[1])],bota,q+.4,3)
def cranio(c,x,y,k,boca,dor=False,brilho=None):
    """caveira em 3/4 para a direita"""
    j=boca
    c.f([(x-4*k,y+7*k),(x+9*k,y+7*k),(x+9.5*k,y+11*k+j),(x+5*k,y+14*k+j),(x-2*k,y+12.5*k+j)],'os',-.4,3)
    if j>1: c.flat(c.poly([(x-1*k,y+8*k),(x+9*k,y+8*k),(x+8*k,y+9*k+j),(x,y+9*k+j)],False),'coal',0)
    m=c.f([(x-13*k,y-1*k),(x-10*k,y-10*k),(x,y-14*k),(x+9*k,y-11*k),(x+12.5*k,y-3*k),(x+11*k,y+4*k),(x+10*k,y+8.5*k),(x-1*k,y+9*k),(x-5*k,y+6.5*k),(x-11*k,y+6*k)],'os',.35,9)
    c.shift(c.poly([(x-12*k,y+1*k),(x-5*k,y+3*k),(x-3*k,y+8*k),(x-11*k,y+7*k)])&m,-1,m)
    for a,b in((x+.5*k,3.7),(x+8.2*k,3.0)):
        if dor: c.l([(a-2.6,y-2.6),(a+2.6,y+2.6)],1.5,'coal',0); c.l([(a+2.6,y-2.6),(a-2.6,y+2.6)],1.5,'coal',0)
        else:
            c.flat(c.ell(a,y,b*k,4.1*k),'coal',0)
            if brilho: c.flat(c.ell(a+.8*k,y+.4,1.5*k,1.7*k),brilho,3); c.px(a+1*k,y,brilho,4)
    c.flat(c.poly([(x+4.6*k,y+4.6*k),(x+6.8*k,y+4.6*k),(x+5.8*k,y+2.4*k)],False),'coal',0)
    for t in range(4): c.px(x+(1+t*2.4)*k,y+7.6*k,'os',1); c.px(x+(1+t*2.4)*k,y+8.4*k+(j if j<2 else 0),'os',1)
    return m

# ---------- repetente: aluno que nunca passou de ano ----------
def lapis(c,x,y,a,de=-17,ate=25):
    m=barra(c,x,y,a,de,ate,2.9,2.9,'ama',.4); n=a+90
    c.l([pol(*pol(x,y,a,de),n,1),pol(*pol(x,y,a,ate),n,1)],1,'ama',2)
    barra(c,x,y,a,de-4,de,2.9,2.9,'st',1); barra(c,x,y,a,de-8.5,de-4,2.8,3,'ros',1)
    p=pol(x,y,a,ate); t=pol(x,y,a,ate+9)
    c.f([pol(*p,n,2.9),t,pol(*p,n,-2.9)],'fx',1,2,False); c.f([pol(*pol(x,y,a,ate+5.6),n,1.3),t,pol(*pol(x,y,a,ate+5.6),n,-1.3)],'coal',0,2,False)
def repetente(i):
    P=[dict(x=50,y=0,l=0,m=(13,7),a=-62,p=(6,-7),j=0),dict(x=50,y=1,l=0,m=(13,8),a=-60,p=(6,-7),j=0),
       dict(x=43,y=5,l=-3,m=(-5,8),a=-8,p=(9,-9),j=1),dict(x=66,y=4,l=7,m=(22,6),a=2,p=(18,-19),j=3),
       dict(x=62,y=5,l=5,m=(17,12),a=14,p=(13,-13),j=1),dict(x=43,y=1,l=-7,m=(18,4),a=-72,p=(4,-10),j=3)][i]
    c=S(W,H); x,y=P['x'],P['y']; l=P['l']; q=(x,69+y); o=(x+l*.55,50+y); hx,hy=x+3+l,31+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1])
    # braco de tras
    b=(o[0]+4,o[1]+13); osso(c,(o[0]-2,o[1]+1),b,1.7,-1.4); 
    perna(c,(q[0]+3,q[1]+1),(q[0]+P['p'][0],91),1.9,'os',-1.2,3,'mol')
    # mochila
    c.f([(o[0]-19,o[1]-3),(o[0]-7,o[1]-6),(o[0]-4,o[1]+17),(o[0]-18,o[1]+19),(o[0]-21,o[1]+8)],'mol',.2,6)
    c.f([(o[0]-19,o[1]+8),(o[0]-9,o[1]+7),(o[0]-9,o[1]+15),(o[0]-18,o[1]+16)],'mol',.8,3); c.px(o[0]-13,o[1]+9,'au',4)
    c.f([(o[0]-17,o[1]-4),(o[0]-15,o[1]-13),(o[0]-9,o[1]-14),(o[0]-9,o[1]-4)],'lin',.6,2,False); c.l([(o[0]-14,o[1]-11),(o[0]-11,o[1]-11)],1,'crm',2)   # prova
    # coluna, costelas, colete
    c.l([o,q],3.2,'os',1); 
    for k in range(3): c.l([(o[0]-6+k*.6,o[1]+4+k*4),(o[0]+1,o[1]+6+k*4),(o[0]+7-k*.7,o[1]+3.4+k*4)],1.9,'os',4-(k>1))
    c.f([(o[0]-9,o[1]-3),(o[0]-2,o[1]-3),(o[0]-3,q[1]-1),(q[0]-8,q[1]+1)],'esc',.4,4); c.f([(o[0]+4,o[1]-3),(o[0]+9,o[1]-2),(q[0]+7,q[1]),(q[0]+4,q[1])],'esc',.1,3)
    c.f([(o[0]-6,o[1]-4),(o[0]+7,o[1]-4),(o[0]+2,o[1]+1)],'lin',.4,2,False)
    c.f([(o[0],o[1]-1),(o[0]+3,o[1]-1),(o[0]+5,o[1]+10),(o[0]+2,o[1]+14),(o[0]-1,o[1]+10)],'crm',.7,2)
    # bermuda e perna da frente
    perna(c,(q[0]-3,q[1]+2),(q[0]+P['p'][1],91),1.9,'os',0,3,'mol')
    c.f([(q[0]-9,q[1]-2),(q[0]+8,q[1]-2),(q[0]+10,q[1]+9),(q[0]+2,q[1]+9),(q[0],q[1]+4),(q[0]-3,q[1]+10),(q[0]-11,q[1]+9)],'esc',-.1,5)
    m=cranio(c,hx,hy,1.0,P['j'],i==5)
    # boné escolar amarelo
    c.f([(hx-13,hy-6),(hx-11,hy-15),(hx-1,hy-19),(hx+9,hy-15),(hx+11.5,hy-7),(hx,hy-8)],'ama',.4,7); c.f([(hx+4,hy-8.5),(hx+12,hy-9),(hx+20,hy-6),(hx+19,hy-3.5),(hx+10,hy-5)],'ama',-.6,3)
    c.e(hx+3,hy-13,2.4,2.2,'crm',.6,2)
    lapis(c,*mao,P['a'])
    cot=((o[0]+mao[0])/2-2,(o[1]+mao[1])/2+5); osso(c,(o[0]-4,o[1]+1),cot,1.9); osso(c,cot,mao,1.8); c.e(*mao,3.3,3,'os',.6,3)
    return c.out()

# ---------- inspetor de osso ----------
def sino(c,x,y,a):
    barra(c,x,y,a,-8,18,1.9,1.9,'lea',.5); n=a+90; e=lambda d,k:pol(*pol(x,y,a,d),n,k)
    c.f([e(17,3.5),e(23,6),e(31,8),e(35,11.5),e(37,11.5),e(37,-11.5),e(35,-11.5),e(31,-8),e(23,-6),e(17,-3.5)],'au',.2,8)
    c.l([e(32.5,9.5),e(32.5,-9.5)],1.5,'au',1); c.e(*pol(x,y,a,39),3.2,3.2,'au',-.6,3)
def inspetor(i):
    P=[dict(x=46,y=0,l=0,m=(20,16),a=-50,p=(9,-9),j=0),dict(x=46,y=1,l=0,m=(20,17),a=-48,p=(9,-9),j=0),
       dict(x=46,y=1,l=-4,m=(-8,-3),a=-122,p=(12,-10),j=2),dict(x=59,y=4,l=6,m=(21,3),a=-8,p=(17,-15),j=4),
       dict(x=60,y=6,l=6,m=(16,16),a=42,p=(16,-14),j=1),dict(x=44,y=2,l=-7,m=(11,16),a=-40,p=(5,-12),j=3)][i]
    c=S(W,H); x,y=P['x'],P['y']; l=P['l']; q=(x,66+y); o=(x+l*.5,44+y); hx,hy=x+4+l,26+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1])
    perna(c,(q[0]+4,q[1]+4),(q[0]+P['p'][0],91),4.4,'esc',-1.3,2,'coal')
    c.limb((o[0]+7,o[1]+3),(o[0]+13,o[1]+15),4,3.4,'esc',-1.3); c.e(o[0]+14,o[1]+17,3,3,'os',-.8,3)
    perna(c,(q[0]-4,q[1]+4),(q[0]+P['p'][1],91),4.6,'esc',-.3,2,'coal')
    # casaco rasgado
    m=c.f([(o[0]-13,o[1]-3),(o[0]+10,o[1]-4),(o[0]+12,o[1]+10),(q[0]+11,q[1]+4),(q[0]+13,q[1]+12),(q[0]+7,q[1]+9),(q[0]+4,q[1]+14),(q[0]-1,q[1]+9),(q[0]-6,q[1]+15),(q[0]-9,q[1]+9),(q[0]-15,q[1]+13),(q[0]-12,q[1]-3)],'esc',.2,10)
    v=c.poly([(o[0]-2,o[1]-3),(o[0]+9,o[1]-3),(q[0]+5,q[1]-4)],False)&m; c.flat(v,'coal',0)
    for k in range(3): c.l([(o[0]+.5+k*1.2,o[1]+2+k*4),(o[0]+7.5-k*.6,o[1]+1+k*4)],1.7,'os',3)
    c.f([(q[0]-13,q[1]-4),(q[0]+11,q[1]-4),(q[0]+11,q[1]),(q[0]-13,q[1])],'lea',.4,2,False); c.f([(q[0]+3,q[1]-5),(q[0]+8,q[1]-5),(q[0]+8,q[1]+1),(q[0]+3,q[1]+1)],'au',.6,2,False)
    c.e(q[0]-7,q[1]+4,3.6,3.6,'au',0,2); c.erase(c.ell(q[0]-7,q[1]+4,1.7,1.7)); c.flat(c.ell(q[0]-7,q[1]+4,1.7,1.7),'esc',0)   # argola de chaves
    for d in(-3,0,3): c.l([(q[0]-7+d*.6,q[1]+7),(q[0]-7+d,q[1]+13)],1.5,'st',5 if d else 4)
    c.l([(hx-4,hy+12),(o[0]+3,o[1]+8)],1,'crm',3); c.e(o[0]+3,o[1]+9,2.6,2,'st',1,2)   # apito
    cranio(c,hx,hy,1.0,P['j'],i==5,'mol')
    # quepe
    c.f([(hx-14,hy-8),(hx-16,hy-17),(hx-3,hy-21),(hx+11,hy-18),(hx+12,hy-9),(hx,hy-10)],'esc',.5,7); c.f([(hx-13,hy-10),(hx+12,hy-11),(hx+12,hy-7),(hx-13,hy-6)],'coal',.6,2,False)
    c.f([(hx+4,hy-7.5),(hx+13,hy-8),(hx+20,hy-4),(hx+11,hy-4)],'coal',1.2,3); c.e(hx+5,hy-13.5,3,3,'au',.8,3)
    if i==2: sino(c,*mao,P['a'])
    cot=((o[0]+mao[0])/2-3,(o[1]+mao[1])/2+(5 if i!=2 else 1)); c.limb((o[0]-8,o[1]+2),cot,4.6,4,'esc',.2); c.limb(cot,mao,3.9,3.4,'esc',.4)
    if i!=2: sino(c,*mao,P['a'])
    c.e(*mao,3.8,3.5,'os',.5,3)
    # ombreiras feitas de porta de armario
    for a,b,k in((o[0]+10,o[1]-1,-.5),(o[0]-11,o[1]-1,.5)):
        z=c.f([(a-8,b+5),(a-8,b-3),(a-3,b-8),(a+4,b-8),(a+8,b-3),(a+8,b+5),(a,b+7)],'st',k,6)
        for t in(-3,0,3): c.l([(a-3.5,b+t-1),(a+3.5,b+t-1)],1,'st',1,z)
    return c.out()

# ---------- mumia da enfermaria ----------
def tira(c,p,w=3.0,q=0):
    c.l(p,w+1.4,'fx',1); c.l(p,w,'fx',4+q); 
def enfermaria(i):
    P=[dict(x=52,y=0,l=0,m=(17,2),n=(15,9),p=(7,-7),j=0),dict(x=52,y=1,l=0,m=(17,4),n=(15,11),p=(7,-7),j=0),
       dict(x=47,y=3,l=-4,m=(-14,-7),n=(12,8),p=(9,-9),j=0),dict(x=58,y=3,l=6,m=(20,-1),n=(8,13),p=(14,-13),j=2),
       dict(x=57,y=4,l=5,m=(18,7),n=(9,12),p=(12,-11),j=1),dict(x=45,y=2,l=-7,m=(12,-9),n=(15,-3),p=(4,-10),j=3)][i]
    c=S(W,H); x,y=P['x'],P['y']; l=P['l']; q=(x,68+y); o=(x+l*.5,48+y); hx,hy=x+3+l,30+y; f=lambda k:(o[0]+P[k][0],o[1]+P[k][1]); mao,mao2=f('m'),f('n')
    s=(0,2,-5,9,4,-9)[i]
    for k,(a,b,t) in enumerate(((-10,-9,1.0),(-9,12,.8))):   # pontas soltas atras
        X,Y=o[0]+a,o[1]+b; tira(c,curva4([(X,Y),(X-7*t,Y+5-s*.3),(X-13*t-s*.3,Y+2-s*.6),(X-18*t-s*.4,Y+9-s*.5),(X-23*t-s*.5,Y+13-s*.4)]),2.6,-1)
    def faixas(m,x0,x1,ys,q=0):
        for k,Y in enumerate(ys): c.l([(x0,Y+(3 if k%2 else 0)),((x0+x1)/2,Y+2.6),(x1,Y+(0 if k%2 else 3))],1.3,'fx',1+q,m)
    c.limb((o[0]+6,o[1]+3),mao2,4.2,3.3,'fx',-1.1); c.e(*mao2,3.6,3.4,'fx',-.8,3)
    perna(c,(q[0]+4,q[1]),(q[0]+P['p'][0],91),4.8,'fx',-1.1,2,'fx')
    perna(c,(q[0]-4,q[1]),(q[0]+P['p'][1],91),5,'fx',0,2,'fx')
    m=c.f([(o[0]-11,o[1]-2),(o[0]+9,o[1]-3),(o[0]+11,o[1]+8),(q[0]+9,q[1]+5),(q[0],q[1]+8),(q[0]-10,q[1]+5),(o[0]-12,o[1]+9)],'fx',.2,9)
    faixas(m,o[0]-13,o[0]+12,[o[1]+k*5 for k in range(6)]); 
    for a in(-6,8): faixas(c.a,q[0]+P['p'][0 if a>0 else 1]*.6-5,q[0]+P['p'][0 if a>0 else 1]*.6+6,[q[1]+8,q[1]+13,q[1]+18])
    # jaleco curto de enfermagem
    v=c.f([(o[0]-10,o[1]+1),(o[0]+2,o[1]+3),(o[0]+4,q[1]+2),(o[0]+9,q[1]+9),(q[0]-13,q[1]+9),(o[0]-12,o[1]+10)],'ave',.2,6); c.l([(o[0]+2,o[1]+3),(o[0]+4,q[1]+8)],1,'ave',1)
    c.f([(q[0]-9,q[1]-2),(q[0]-2,q[1]-2),(q[0]-2,q[1]+5),(q[0]-9,q[1]+5)],'ave',-.8,2,False); c.l([(q[0]-5.5,q[1]-.5),(q[0]-5.5,q[1]+4)],1.6,'crm',3); c.l([(q[0]-7.6,q[1]+1.7),(q[0]-3.3,q[1]+1.7)],1.6,'crm',3)
    # cabeca enfaixada
    h=c.f([(hx-13,hy),(hx-11,hy-10),(hx-1,hy-14),(hx+9,hy-11),(hx+13,hy-2),(hx+11,hy+8),(hx+3,hy+13),(hx-7,hy+11)],'fx',.35,10)
    faixas(h,hx-14,hx+14,[hy-10,hy+2,hy+7]); 
    fe=c.poly([(hx-1,hy-3),(hx+5,hy-6.5),(hx+12.5,hy-5),(hx+11.5,hy+1),(hx+6,hy+.5),(hx+2,hy+2.5)],False)&h; c.flat(fe,'coal',0)
    if i==5: c.l([(hx+4,hy-4.6),(hx+8.4,hy-2.2),(hx+4,hy)],1.5,'slm',5)
    else: c.flat(c.ell(hx+6.6,hy-2.2,2.9,2.8),'slm',4); c.flat(c.ell(hx+6.2,hy-2.8,1.4,1.3),'slm',5); c.flat(c.ell(hx+7.6,hy-2,1.1,1.4),'coal',0)
    c.l([(hx-12,hy-9),(hx-2,hy-3.5),(hx+3,hy+4),(hx+4,hy+12)],3.4,'fx',1,h); c.l([(hx-12,hy-9),(hx-2,hy-3.5),(hx+3,hy+4),(hx+4,hy+12)],2.0,'fx',5,h)   # faixa na diagonal
    if P['j']: c.flat(c.ell(hx+6,hy+7,3.4,1.2+P['j']*.7),'coal',0)
    c.l([(hx+5,hy+7),(hx+15,hy+10)],2,'ave',4); c.l([(hx+10,hy+8.5),(hx+15,hy+10)],1.2,'crm',3); c.e(hx+16,hy+10.2,1.6,1.5,'crm',1,2)   # termometro
    # touca
    c.f([(hx-11,hy-9),(hx-12,hy-19),(hx-1,hy-22),(hx+9,hy-19),(hx+9,hy-10),(hx-1,hy-13)],'ave',.6,5); c.l([(hx-1,hy-20),(hx-1,hy-14)],2.2,'crm',3); c.l([(hx-4,hy-17),(hx+2,hy-17)],2.2,'crm',3)
    # braco da frente e o chicote de gaze
    cot=((o[0]-7+mao[0])/2,(o[1]+mao[1])/2+4)
    c.limb((o[0]-7,o[1]+3),cot,4.7,4,'fx',.3); c.limb(cot,mao,4,3.4,'fx',.4)
    for t in(.35,.7): c.l([lerp(cot,mao,t),(lerp(cot,mao,t)[0]+1,lerp(cot,mao,t)[1]+5)],1,'fx',1,c.a)
    M=mao; g={0:[(2,3),(5,10),(1,17),(5,24)],1:[(2,3),(6,10),(3,17),(8,23)],2:[(-7,-6),(-16,-3),(-24,-10),(-27,-19)],3:[(12,-7),(24,-1),(34,-5),(41,-1)],4:[(10,6),(20,3),(29,11),(37,17)],5:[(4,-6),(10,-4),(12,3),(17,5)]}[i]
    tira(c,[M]+curva4([M]+[(M[0]+a,M[1]+b) for a,b in g]),3.2)
    c.e(*mao,4,3.7,'fx',.7,3)
    return c.out()
def curva4(p):
    o=[]
    for k in range(len(p)-1):
        a,b,d,e=p[max(0,k-1)],p[k],p[k+1],p[min(len(p)-1,k+2)]
        for t in np.linspace(0,1,8): o.append(tuple(.5*(2*b[j]+(d[j]-a[j])*t+(2*a[j]-5*b[j]+4*d[j]-e[j])*t*t+(3*b[j]-a[j]-3*d[j]+e[j])*t**3) for j in(0,1)))
    return o

# ---------- carnical da cantina ----------
def concha(c,x,y,a):
    barra(c,x,y,a,-9,20,1.5,1.4,'st',1); p=pol(x,y,a,24); c.e(*p,6.4,5.2,'st',.4,5,math.radians(a)); c.flat(c.ell(p[0],p[1]-1.4,4.4,2.6,math.radians(a)),'slm',3); c.px(p[0]-1,p[1]-2,'slm',5)
def cantina(i):
    P=[dict(x=50,y=0,l=0,m=(20,22),n=(14,23),a=-58,p=(8,-9),j=2),dict(x=50,y=1,l=1,m=(20,23),n=(14,24),a=-56,p=(8,-9),j=3),
       dict(x=44,y=6,l=-3,m=(17,17),n=(-6,2),a=-125,p=(10,-10),j=1),dict(x=66,y=-6,l=6,m=(23,1),n=(18,-14),a=-60,p=(-4,-20),j=8),
       dict(x=64,y=5,l=7,m=(21,19),n=(19,17),a=30,p=(12,-14),j=5),dict(x=43,y=1,l=-8,m=(15,6),n=(12,0),a=-95,p=(6,-9),j=5)][i]
    c=S(W,H); x,y=P['x'],P['y']; l=P['l']; g=91-(7 if i==3 else 0); q=(x-3,69+y); o=(x+5+l*.5,49+y); hx,hy=x+15+l,39+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1]); m2=(o[0]+P['n'][0],o[1]+P['n'][1])
    def braco(a,b,q0):
        d=((a[0]+b[0])/2-6,(a[1]+b[1])/2+2); c.limb(a,d,3.6,2.9,'gh',q0); c.limb(d,b,2.9,2.4,'gh',q0)
        c.e(*b,3.6,3.2,'gh',q0+.3,3)
    def garra(b,q0):
        for k in(-2.4,0,2.4): c.l([(b[0]+1+k*.4,b[1]+k),(b[0]+6,b[1]+k*1.5+2)],1.5,'bone',3+q0)
    # braco de tras com a concha
    if i!=2: concha(c,*m2,P['a'])
    else: concha(c,*m2,P['a'])
    braco((o[0]+3,o[1]+2),m2,-1.1)
    perna(c,(q[0]+4,q[1]+2),(q[0]+P['p'][0],g),4,'gh',-1.1,4,None); perna(c,(q[0]-3,q[1]+2),(q[0]+P['p'][1],g),4.2,'gh',0,4,None)
    for d,k in((P['p'][0],-1.1),(P['p'][1],0)):
        c.f([(q[0]+d-3,g),(q[0]+d-3,g-4),(q[0]+d+4,g-4.5),(q[0]+d+9,g-1.5),(q[0]+d+9,g)],'gh',k+.4,3)
        for t in(4,7): c.px(q[0]+d+t,g-1,'bone',3)
    # tronco curvado, calca rasgada
    m=c.f([(q[0]-10,q[1]+3),(q[0]-11,q[1]-8),(o[0]-13,o[1]-3),(o[0]-3,o[1]-8),(o[0]+8,o[1]-3),(o[0]+7,o[1]+8),(q[0]+10,q[1]+3)],'gh',.1,9)
    for k in range(4): a=lerp((q[0]-10,q[1]-3),(o[0]-9,o[1]-5),k/3); c.e(a[0]+1,a[1],2.2,1.8,'gh',1.2,2)     # espinha
    c.f([(q[0]-11,q[1]),(q[0]+9,q[1]),(q[0]+11,q[1]+9),(q[0]+6,q[1]+7),(q[0]+3,q[1]+11),(q[0],q[1]+6),(q[0]-4,q[1]+12),(q[0]-7,q[1]+8),(q[0]-12,q[1]+11)],'bo',-.2,5)
    # avental manchado
    v=c.f([(o[0]-2,o[1]-4),(o[0]+8,o[1]-4),(o[0]+9,o[1]+6),(q[0]+13,q[1]+3),(q[0]+14,q[1]+15),(q[0]+9,q[1]+13),(q[0]+5,q[1]+17),(q[0]+1,q[1]+13),(q[0]-1,q[1]+2)],'ave',0,6)
    for a,b,r1,r2 in((q[0]+8,q[1]+4,3.6,2.8),(q[0]+4,q[1]+10,2.2,2.6),(o[0]+4,o[1]+7,2.4,1.8)): c.flat(c.ell(a,b,r1,r2)&v,'mol',1)
    c.l([(o[0]-10,q[1]-3),(q[0]+12,q[1]-1)],1.3,'ave',1)
    # cabeca: queixo caido, lingua
    j=P['j']
    c.f([(hx-6,hy+4),(hx+9,hy+5),(hx+10,hy+8+j),(hx+4,hy+11+j),(hx-4,hy+9+j*.7)],'gh',-.3,4)
    if j: 
        c.flat(c.poly([(hx-1,hy+5),(hx+10,hy+5),(hx+8.5,hy+7+j),(hx+1,hy+7+j)],False),'crm',0)
        if i!=3: c.f([(hx+2,hy+5+j),(hx+7,hy+5+j),(hx+9,hy+12+j),(hx+6,hy+14+j),(hx+3,hy+11+j)],'ros',.2,2)
        for t in range(3): c.px(hx+1+t*3,hy+6+j,'bone',4)
    h=c.f([(hx-12,hy-1),(hx-9,hy-10),(hx,hy-13),(hx+9,hy-9),(hx+13,hy-1),(hx+12,hy+5),(hx+2,hy+7),(hx-8,hy+6)],'gh',.45,9)
    for t in range(4): c.px(hx+1+t*2.8,hy+6.5,'bone',4); c.px(hx+1+t*2.8,hy+7.3,'bone',3 if t%2 else 4)
    c.f([(hx-9,hy-2),(hx-14,hy-4),(hx-13,hy+2),(hx-8,hy+3)],'gh',.3,3)                        # orelha
    for a,b in((hx+1.5,3.4),(hx+8.8,2.8)):
        if i==5: c.l([(a-2.2,hy-3.5),(a+2,hy-1.5),(a-2.2,hy+.5)],1.3,'coal',0)
        else: c.flat(c.ell(a,hy-1.5,b,3.2),'coal',0); c.flat(c.ell(a+.4,hy-1.5,1.9,2),'ama',4); c.px(a+1,hy-1.5,'crm',1)
    c.px(hx+6,hy+2.4,'coal',0); c.px(hx+7,hy+2.4,'coal',0)
    # touca de cozinha
    c.f([(hx-11,hy-6),(hx-16,hy-15),(hx-10,hy-22),(hx-1,hy-21),(hx+6,hy-23),(hx+11,hy-16),(hx+9,hy-8),(hx,hy-10)],'ave',.4,7); c.l([(hx-11,hy-7),(hx-1,hy-10.5),(hx+9.5,hy-8)],2.6,'ave',2); c.flat(c.ell(hx+4,hy-17,2.4,1.8)&c.a,'mol',1)
    braco((o[0]-4,o[1]+2),mao,.2); garra(mao,1); 
    return c.out()

INIMIGOS={'repetente':repetente,'inspetor_de_osso':inspetor,'mumia_da_enfermaria':enfermaria,'carnical_da_cantina':cantina}
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True)
    for nome,f in INIMIGOS.items():
        b=Image.new('RGBA',(W*6,H)); [b.paste(f(i),(i*W,0)) for i in range(6)]; b.save(f'{saida}/{nome}.png')
