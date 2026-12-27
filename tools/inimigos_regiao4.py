"""Inimigos da regiao 4 (Torre dos Espiritos) em 128x96 (pe em y=91), virados para a direita.
Folha de batalha 768x96: 2 quadros de guarda, 3 de ataque, 1 de dano.
Uso: python3 tools/inimigos_regiao4.py [pasta de saida]"""
import os, sys, math
from inimigos_regiao3 import *
R.update({
 'cera':hexs('5a4a5e 9a8494 cdb9b4 ebdcc8 fbf3de ffffff'),
 'alma':hexs('1a2c58 2f5590 4f8cc4 86c4e2 c2ecf2 f4ffff'),
 'lat2':hexs('3a2016 6e4420 a8742c d8a848 f4d884 fff6cc'),
 'azul':hexs('1c2a9a 2f62e0 48a8ff 8ce0ff d8faff ffffff'),
 'lapd':hexs('23262f 40454f 626a74 8a939a b6bebf dfe5e0'),
 'toga':hexs('1e1030 3a1c54 5e2e7e 8848a4 b472c6 dcaae4'),
 'pelo':hexs('2a1a1e 503038 7c4c48 a87258 cc9c78 ecc8a4'),
 'cinz':hexs('24222e 454456 6c6c80 969aa6 c0c6c8 e8ece4'),
 'capuz':hexs('0c0a14 1a1626 2c263e 443c5a 625a7c'),
 'pap':hexs('5c5a72 9c9aac d0ccc8 efe8d6 fffbea ffffff'),
 'mus':hexs('16301f 28503a 3f7a4c 6aa65c'),
})
def olhos(c,x,y,dor,r='azul',n=4,d=7,k=1.0):
    for a in(x,x+d):
        if dor: c.l([(a-2.2,y-2.2),(a+2.2,y+2.2)],1.3,'coal',0); c.l([(a+2.2,y-2.2),(a-2.2,y+2.2)],1.3,'coal',0)
        else: c.flat(c.ell(a,y,2.5*k,3.2*k),'coal',0); c.flat(c.ell(a+.6,y+.2,1.2*k,1.6*k),r,n)
def fogo(c,x,y,k,s=0,r='azul'):
    for a,l in((1,1),(.68,3),(.36,5)):
        c.flat(c.poly([(x-5*k*a,y),(x-6*k*a+s*.2,y-6*k*a),(x-2.5*k*a+s*.5,y-10*k*a),(x-1*k*a+s,y-18*k*a),(x+2.5*k*a+s*.5,y-10*k*a),(x+4*k*a+s*.7,y-13*k*a),(x+5.6*k*a+s*.2,y-5*k*a),(x+4*k*a,y)]),r,l)
def elos(c,p,w=2.2,r='st'):
    """corrente: argolas alternadas ao longo de um caminho"""
    p=curva4(p) if len(p)==4 else p; d=0; u=p[0]; k=0
    for q in p[1:]:
        d+=math.dist(u,q); u=q
        if d>=w*1.7:
            d=0; k+=1; c.e(*q,w if k%2 else w*.6,w*.75,r,.8,2)
            if k%2: c.px(q[0],q[1],'coal',0)

# ---------- vela penada: bebe magia ----------
def vela(i):
    P=[dict(x=52,y=0,l=0,f=1.0,s=-2,m=(16,15),n=(-16,13),j=1),dict(x=52,y=1,l=0,f=1.12,s=2,m=(16,16),n=(-16,14),j=1),
       dict(x=47,y=2,l=-6,f=1.5,s=7,m=(18,3),n=(-19,1),j=5),dict(x=62,y=1,l=9,f=.7,s=-6,m=(14,17),n=(-19,2),j=6),
       dict(x=60,y=2,l=6,f=.85,s=-3,m=(17,15),n=(-17,9),j=3),dict(x=46,y=1,l=-9,f=.35,s=5,m=(20,2),n=(-17,-1),j=4)][i]
    c=S(W,H); x,y,l=P['x'],P['y'],P['l']; b=(x,77+y); t=(x+l,42+y); mid=(x+l*.5,59+y)
    # castical de latao
    c.f([(x-24,84),(x-14,81),(x+14,81),(x+24,84),(x+17,90),(x-17,90)],'lat2',.2,5); c.f([(x-25,83),(x,80),(x+25,83),(x+20,86),(x,87.5),(x-20,86)],'lat2',1.0,3)
    for k in range(10): z=pol(x-29,83,k*36,5); c.e(*z,1.7,1.7,'lat2',.7,2)
    c.f([(x-12,91),(x-9,88),(x+9,88),(x+12,91)],'lat2',-.4,2)
    # poca de cera
    c.f([(x-19,84),(x-12,79),(x+13,79),(x+20,83),(x+14,86),(x+9,84.5),(x+3,87),(x-6,85),(x-11,87)],'cera',-.2,4)
    # bracinho de tras
    n=(mid[0]+P['n'][0],mid[1]+P['n'][1]); c.limb((mid[0]-10,mid[1]+6),n,2.8,2.4,'cera',-.9); c.e(*n,3.2,3,'cera',-.4,3)
    # corpo de cera derretida
    m=c.f([(t[0]-12,t[1]+1),(t[0]-5,t[1]-3),(t[0]+6,t[1]-2),(t[0]+12,t[1]+2),(mid[0]+13,mid[1]),(b[0]+15,b[1]+5),(b[0],b[1]+8),(b[0]-15,b[1]+5),(mid[0]-13,mid[1])],'cera',.35,11)
    c.flat(c.ell(t[0],t[1]+.5,9,2.8,l*.02)&m,'cera',2); c.flat(c.ell(t[0],t[1]+.8,5.5,1.6)&m,'azul',3)
    for a,h,w in((-11,13,2.7),(-6,7,2.2),(4,6,2.2),(10.5,17,2.8)):
        p=(t[0]+a,t[1]+1); q=(t[0]+a*1.04-l*h/45,t[1]+h); c.limb(p,q,w,w*.85,'cera',.8); c.e(q[0],q[1]+1,w*1.15,w*1.3,'cera',.9,3)
    c.l([(mid[0]-9,mid[1]+8),(b[0]-9,b[1]-3)],1.1,'cera',2,m); c.l([(mid[0]+9,mid[1]+11),(b[0]+10,b[1]-1)],1.1,'cera',2,m)
    # pavio e fogo azul
    c.l([(t[0],t[1]+1),(t[0]+P['s']*.15,t[1]-5)],1.6,'coal',0); fogo(c,t[0]+P['s']*.15,t[1]-3,P['f'],P['s'])
    # cara
    hx,hy=t[0]+2,t[1]+14; j=P['j']; olhos(c,hx,hy,i==5,'azul',4,8,1.15)
    if i!=5: c.l([(hx-4,hy-5.6),(hx+1.6,hy-4.4+(1.4 if i in(2,3,4) else -.8))],1.4,'cera',1); c.l([(hx+6.4,hy-4.4+(1.4 if i in(2,3,4) else -.8)),(hx+12,hy-5.6)],1.4,'cera',1)
    c.flat(c.ell(hx+4,hy+7+j*.3,2+j*.45,1.2+j*.6),'coal',0)
    if j>3: c.flat(c.ell(hx+4,hy+8+j*.5,1.2+j*.2,j*.3),'azul',2)
    c.e(hx-5,hy+4,1.8,1.3,'ros',1.2,2)
    # bracinho da frente
    q=(mid[0]+P['m'][0],mid[1]+P['m'][1]); c.limb((mid[0]+10,mid[1]+7),q,3,2.5,'cera',.6); c.e(*q,3.4,3.2,'cera',1,3)
    if i==3:   # sopro que puxa a magia
        for k in range(5): a=k*7; c.e(hx+16+a*.95,hy+8+math.sin(k*1.7)*3.2,2.6-k*.3,2.2-k*.25,'azul',1.2-k*.1,2)
    if i==2: 
        for k in range(4): z=pol(hx+4,hy+8,-50+k*33,17+k%2*4); c.e(*z,1.6,1.6,'azul',1.4,2)
    return c.out()

# ---------- alma na fila: perde a paciencia ----------
NUM={'4':('101','101','111','001','001'),'8':('111','101','111','101','111'),'2':('111','001','111','100','111'),'7':('111','001','010','010','010')}
def senha(c,x,y,a=0):
    barra(c,x,y,a,-11,11,7,7,'pap',.9); n=a+90
    for k in(-9,-5.4,-1.8,1.8,5.4,9): c.e(*pol(*pol(x,y,a,k),n,-7),.9,.9,'pap',-1.8,1)
    c.l([pol(*pol(x,y,a,-8),n,-4),pol(*pol(x,y,a,8),n,-4)],1.1,'crm',2)
    for k,d in enumerate('4827'):
        for j,row in enumerate(NUM[d]):
            for u,v in enumerate(row):
                if v=='1': c.px(*pol(*pol(x,y,a,-7.3+k*4+u),n,-1.3+j),'coal',0)
def alma(i):
    P=[dict(x=48,y=0,l=0,m=(20,3),a=0,s=0,j=0),dict(x=48,y=-2,l=0,m=(20,4),a=0,s=2,j=0),
       dict(x=43,y=0,l=-6,m=(23,-20),a=-24,s=-4,j=3),dict(x=62,y=2,l=10,m=(24,0),a=14,s=8,j=6),
       dict(x=59,y=4,l=7,m=(19,14),a=34,s=5,j=3),dict(x=42,y=-1,l=-9,m=(18,-3),a=-24,s=-7,j=4)][i]
    c=S(W,H); x,y,l,s=P['x'],P['y'],P['l'],P['s']; hx,hy=x+l,36+y; o=(x+l*.6,57+y); mao=(o[0]+P['m'][0],o[1]+P['m'][1])
    # braco de tras com pasta de documentos
    p=(o[0]-16-(3 if i==3 else 0),o[1]+9); c.limb((o[0]-10,o[1]-2),p,4,3.2,'alma',-1)
    c.f([(p[0]-9,p[1]-1),(p[0]+8,p[1]-3),(p[0]+9,p[1]+11),(p[0]-8,p[1]+13)],'pelo',.7,3,False); c.f([(p[0]-7,p[1]-4),(p[0]+5,p[1]-6),(p[0]+6,p[1]-1),(p[0]-6,p[1]+1)],'pap',.6,2,False); c.l([(p[0]-7,p[1]+5),(p[0]+8,p[1]+3)],1.2,'pelo',1); c.e(p[0]+.5,p[1]+4,1.6,1.6,'au',.8,2)
    # corpo de lencol que termina em cauda
    m=c.f([(hx-14,hy-2),(hx-9,hy-14),(hx+2,hy-17),(hx+12,hy-10),(hx+15,hy+2),(o[0]+15,o[1]),(o[0]+15-s*.3,o[1]+13),(o[0]+11-s*.6,o[1]+24),(o[0]+6-s*.7,o[1]+18),(o[0]+1-s,o[1]+31),(o[0]-4-s*.8,o[1]+20),(o[0]-10-s,o[1]+28),(o[0]-13-s*.5,o[1]+15),(o[0]-15,o[1])],'alma',.55,15)
    c.shift(c.poly([(o[0]-25,o[1]+17),(o[0]+25,o[1]+13),(o[0]+25,o[1]+40),(o[0]-25,o[1]+40)])&m,-1,m)
    for a in(-7,0,7): c.l([(o[0]+a,o[1]+7),(o[0]+a*1.1-s*.4,o[1]+19)],1.1,'alma',2,m)
    # camisa social cansada: gola, gravata frouxa, cracha
    c.f([(o[0]-10,o[1]-7),(o[0]+3,o[1]-5),(o[0]-4,o[1]+2)],'pap',.6,3,False); c.f([(o[0]+4,o[1]-5),(o[0]+14,o[1]-8),(o[0]+11,o[1]+1)],'pap',.5,3,False)
    c.e(o[0]+3.4,o[1]-2,2.8,2.4,'crm',.8,2); c.f([(o[0]+1.6,o[1]),(o[0]+5.4,o[1]),(o[0]+8-s*.3,o[1]+13),(o[0]+4-s*.3,o[1]+17),(o[0]+.6-s*.3,o[1]+12)],'crm',.5,3); c.l([(o[0]+2.6,o[1]+5),(o[0]+6,o[1]+7)],1.2,'ama',3); c.l([(o[0]+2.6,o[1]+10),(o[0]+6.6,o[1]+12)],1.2,'ama',3)
    # cara de quem espera desde 1987
    ira=i in(2,3,4)
    for a in(hx+1,hx+10):
        if i==5: c.l([(a-2.6,hy-3),(a+2.6,hy+2)],1.5,'coal',0); c.l([(a+2.6,hy-3),(a-2.6,hy+2)],1.5,'coal',0)
        else:
            c.flat(c.ell(a,hy-.5,3.6,4),'coal',0); c.flat(c.ell(a+.6,hy+.6,1.7,1.7),'faro' if ira else 'azul',3)
            if not ira: c.flat(c.poly([(a-4.4,hy-5),(a+4.4,hy-5),(a+4.2,hy-1.2),(a-4.2,hy-1.2)],False),'alma',3); c.l([(a-3.6,hy-.9),(a+3.6,hy-.9)],1,'alma',0)
            c.l([(a-3,hy+5),(a+2.6,hy+5.4)],1,'alma',2)
    if ira: c.l([(hx-4,hy-7.4),(hx+4,hy-3.6)],1.8,'alma',0); c.l([(hx+7,hy-3.8),(hx+14.4,hy-7)],1.8,'alma',0)
    j=P['j']; c.flat(c.ell(hx+6,hy+9+j*.3,3+j*.35,.9+j*.7),'coal',0)
    c.l([(hx-6,hy-16.5),(hx-3,hy-21),(hx+1,hy-17)],1.3,'alma',1); c.l([(hx+1,hy-17),(hx+5,hy-21)],1.3,'alma',1)
    if ira:   # vapor de raiva
        for d in(-1,1): c.e(hx+3+d*15,hy-13,3,2.4,'cera',1.4,2); c.e(hx+3+d*19,hy-17,2.2,1.8,'cera',1.6,2)
    if i!=2: senha(c,mao[0]+9,mao[1]-3,P['a'])
    else: senha(c,mao[0]+4,mao[1]-5,P['a'])
    cot=((o[0]+7+mao[0])/2,(o[1]+mao[1])/2+(5 if i!=2 else 3)); c.limb((o[0]+8,o[1]),cot,4,3.4,'alma',.6); c.limb(cot,mao,3.4,3,'alma',.8); c.e(*mao,3.7,3.4,'alma',1.2,3)
    return c.out()

# ---------- guarda da cripta: escudo de lapide ----------
def lapide(c,x,y,a,k=1.0):
    n=math.radians(a); u=lambda d,e:(x+(d*math.cos(n)-e*math.sin(n))*k,y+(d*math.sin(n)+e*math.cos(n))*k)
    t=[u(12*math.cos(math.radians(g)),-9+12*math.sin(math.radians(g))) for g in range(180,361,20)]
    c.f([(a_+2.6,b_-.4) for a_,b_ in [u(-12,22)]+t+[u(12,22)]],'lapd',-1.2,3,False)
    m=c.f([u(-12,22)]+t+[u(12,22)],'lapd',.4,5,False)
    q=c.poly([u(-9,19)]+[u(9*math.cos(math.radians(g)),-9+9*math.sin(math.radians(g))) for g in range(180,361,20)]+[u(9,19)],False)&m; c.shift(q,-1,m)
    # R.I.P.
    L={'R':('110','101','110','101','101'),'I':('1','1','1','1','1'),'P':('110','101','110','100','100')}; dx=-7
    for ch in 'RIP':
        for j,row in enumerate(L[ch]):
            for v,z in enumerate(row):
                if z=='1':
                    for e in(0,.9): c.px(*u(dx+v*1.3,-10+j*1.5+e*.6),'lapd',0)
        dx+=len(L[ch][0])*1.3+1.6
    for j in(2,6,10): c.l([u(-6,j),u(6 if j!=10 else 2,j)],1,'lapd',0,m)
    c.l([u(12,-3),u(6,3),u(9,8),u(5,14)],1.1,'lapd',0,m)
    for d,e,r_ in((-11,20,4),(-7,22,3.4),(9,21,3.6),(-12,14,2.4)): c.e(*u(d,e),r_,2.4,'mus',.8,2)
def maca(c,x,y,a):
    barra(c,x,y,a,-8,20,1.8,1.7,'lea',.6); p=pol(x,y,a,25)
    for t in range(8): g=a+t*45; c.f([pol(*pol(*p,g,5),g+90,2),pol(*p,g,10),pol(*pol(*p,g,5),g-90,2)],'st',.6,2,False)
    c.e(*p,6.4,6.4,'st',.4,6)
def guarda(i):
    P=[dict(x=48,y=0,l=0,m=(-13,9),a=-112,e=(17,9),r=0,p=(8,-9),j=0),dict(x=48,y=1,l=0,m=(-13,10),a=-110,e=(17,10),r=0,p=(8,-9),j=0),
       dict(x=44,y=3,l=-4,m=(-9,-10),a=-128,e=(21,7),r=-4,p=(12,-11),j=1),dict(x=60,y=3,l=8,m=(19,-7),a=-18,e=(-8,13),r=-14,p=(17,-17),j=4),
       dict(x=58,y=5,l=7,m=(20,10),a=38,e=(-8,14),r=-16,p=(15,-15),j=1),dict(x=43,y=2,l=-7,m=(-13,5),a=-108,e=(15,4),r=14,p=(5,-13),j=3)][i]
    c=S(W,H); x,y,l=P['x'],P['y'],P['l']; q=(x,69+y); o=(x+l*.5,49+y); hx,hy=x+3+l,30+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1]); es=(o[0]+P['e'][0],o[1]+P['e'][1])
    s=(0,1,-3,7,4,-6)[i]
    # capa rasgada
    c.f([(o[0]-9,o[1]-6),(o[0]+2,o[1]-6),(q[0]-2,q[1]+8),(q[0]-8-s,q[1]+18),(q[0]-11-s*.8,q[1]+11),(q[0]-17-s*1.2,q[1]+17),(q[0]-18-s,q[1]+8),(q[0]-24-s*1.3,q[1]+9),(o[0]-17-s*.5,o[1]+6)],'crm',-.2,6)
    if i in(3,4): c.limb((o[0]-7,o[1]),es,2.4,2.2,'os',-1); lapide(c,es[0]-7,es[1],P['r'],.85)
    perna(c,(q[0]+4,q[1]+1),(q[0]+P['p'][0],91),2.3,'os',-1.1,3,'st'); perna(c,(q[0]-4,q[1]+1),(q[0]+P['p'][1],91),2.4,'os',0,3,'st')
    for d,k in((P['p'][0],-.8),(P['p'][1],.1)): j=((q[0]+(4 if k<0 else -4)+q[0]+d)/2+3,(q[1]+92)/2); c.f([(j[0]-4,j[1]-4),(j[0]+4,j[1]-4),(j[0]+5,j[1]+2),(j[0],j[1]+5),(j[0]-4,j[1]+2)],'st',k,3)
    # costelas e coluna
    c.l([o,q],3.6,'os',1)
    for k in range(4): c.l([(o[0]-8+k*.7,o[1]+2+k*4),(o[0]+1,o[1]+4.6+k*4),(o[0]+9-k*.8,o[1]+1.4+k*4)],2,'os',4-(k>1))
    c.f([(q[0]-9,q[1]-3),(q[0]+9,q[1]-3),(q[0]+11,q[1]+5),(q[0]+4,q[1]+3),(q[0]+1,q[1]+9),(q[0]-4,q[1]+3),(q[0]-11,q[1]+6)],'st',-.2,4); c.l([(q[0]-9,q[1]-2),(q[0]+9,q[1]-2)],2.4,'lea',3); c.e(q[0]+1,q[1]-2,2.6,2.4,'au',.8,2)
    if i in(3,4): pass
    cranio(c,hx,hy,.98,P['j'],i==5,'azul')
    # elmo aberto com crista
    c.f([(hx-11,hy-13),(hx-20-s*.6,hy-19),(hx-24-s,hy-11),(hx-20-s,hy-4),(hx-14,hy-7)],'crm',.5,4)
    m=c.f([(hx-14,hy+4),(hx-15,hy-8),(hx-8,hy-17),(hx+3,hy-18.5),(hx+11,hy-13),(hx+13,hy-5),(hx+3,hy-7),(hx-5,hy-5),(hx-8,hy+5)],'st',.4,8); c.f([(hx+3,hy-9),(hx+7,hy-9),(hx+7.4,hy+1.6),(hx+4.6,hy+1.6)],'st',.7,2,False); c.l([(hx-13,hy-6),(hx+3,hy-9),(hx+12,hy-7)],1.4,'au',3)
    for a,b in((-9,-8),(7,-12)): c.px(hx+a,hy+b,'au',4)
    if i not in(3,4): c.limb((o[0]+7,o[1]+1),es,2.4,2.2,'os',-.6); lapide(c,es[0]+5,es[1]+1,P['r'])
    # braco da maca
    maca(c,*mao,P['a']); cot=((o[0]-9+mao[0])/2-3,(o[1]+mao[1])/2+4); osso(c,(o[0]-9,o[1]),cot,2.3); osso(c,cot,mao,2.2); c.e(*mao,3.8,3.5,'st',.7,3)
    for a,k in((-11,.5),)+(((9,-.3),) if i in(3,4) else ()):   # ombreiras redondas
        z=c.e(o[0]+a,o[1]-2,8,7,'st',k,7); c.l([(o[0]+a-7,o[1]+2),(o[0]+a+7,o[1]+2)],1.3,'st',1,z)
        for t in(-4,0,4): c.f([(o[0]+a+t-1.6,o[1]-7),(o[0]+a+t+1.6,o[1]-7),(o[0]+a+t,o[1]-13)],'st',.9,2,False)
    return c.out()

# ---------- escrivao de chifre: magia que carimba ----------
def carimbo(c,x,y,a,de=-24,ate=22,luz=0):
    barra(c,x,y,a,de,ate,2,2,'lea',.7); c.e(*pol(x,y,a,de),3,3,'au',.6,3); n=a+90
    e=lambda d,k:pol(*pol(x,y,a,d),n,k)
    c.f([e(ate-3,2.6),e(ate+2,5),e(ate+6,5.4),e(ate+10,3.4),e(ate+10,-3.4),e(ate+6,-5.4),e(ate+2,-5),e(ate-3,-2.6)],'pelo',.4,5)
    c.f([e(ate+9,9),e(ate+15,10),e(ate+15,-10),e(ate+9,-9)],'pelo',.7,3,False); c.f([e(ate+15,9.4),e(ate+18,9.4),e(ate+18,-9.4),e(ate+15,-9.4)],'mol',1.4,2,False)
    if luz: 
        for t in range(7): c.l([e(ate+20+luz*(.3+t%2*.5),-12+t*4),e(ate+23+luz*(1+t%2),-14+t*4.7)],1.6,'mol',4)
def escrivao(i):
    P=[dict(x=48,y=0,l=0,m=(23,6),a=90,p=(8,-8),b=0,t=0),dict(x=48,y=1,l=0,m=(23,7),a=90,p=(8,-8),b=0,t=0),
       dict(x=45,y=1,l=-3,m=(25,-3),a=-80,p=(9,-9),b=2,t=3),dict(x=58,y=3,l=7,m=(18,3),a=24,p=(14,-14),b=4,t=0),
       dict(x=57,y=5,l=7,m=(15,10),a=46,p=(13,-13),b=1,t=5),dict(x=42,y=2,l=-7,m=(24,2),a=70,p=(5,-11),b=3,t=0)][i]
    c=S(W,H); x,y,l=P['x'],P['y'],P['l']; q=(x,66+y); o=(x+l*.5,47+y); hx,hy=x+5+l,30+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1]); s=(0,1,-3,6,4,-6)[i]
    # rabo, cascos
    r=curva4([(q[0]-9,q[1]+8),(q[0]-20,q[1]+8),(q[0]-24-s,q[1]+14),(q[0]-27-s,q[1]+8)]); c.l(r,2,'pelo',2); c.f([(r[-1][0]-3,r[-1][1]+2),(r[-1][0]-3,r[-1][1]-6),(r[-1][0]+3,r[-1][1]-2)],'crm',.5,2)
    for d in P['p']: c.f([(q[0]+d-5,91),(q[0]+d-4,84),(q[0]+d+4,84),(q[0]+d+7,91)],'coal',1,3); c.l([(q[0]+d+3,87),(q[0]+d+4,91)],1,'coal',0)
    # rolos de papel nas costas
    for k,(a,b) in enumerate(((-17,-16),(-11,-20),(-21,-9))): c.limb((o[0]-8,o[1]+8),(o[0]+a,o[1]+b),3.4,3.4,'pap',.2-k*.3); c.e(o[0]+a,o[1]+b,3.6,3,'pap',1,2); c.flat(c.ell(o[0]+a,o[1]+b,1.4,1.1),'pap',0)
    # braco de tras com livro de registro
    b2=(o[0]+(12 if i not in(3,4) else 3),o[1]+(12 if i not in(2,) else 9)); 
    if i in(3,4): c.limb((o[0]-4,o[1]+2),(o[0]-14,o[1]+12),5,4.2,'toga',-1)
    # tunica comprida
    m=c.f([(o[0]-15,o[1]-6),(o[0],o[1]-10),(o[0]+13,o[1]-6),(o[0]+13,o[1]+8),(q[0]+13,q[1]+6),(q[0]+15-s*.4,q[1]+20),(q[0]+5-s*.4,q[1]+22),(q[0]-5-s*.6,q[1]+20.5),(q[0]-17-s*.8,q[1]+20),(q[0]-13,q[1]+4),(o[0]-15,o[1]+7)],'toga',.3,12)
    for a in(-7,0,7): c.l([(q[0]+a,q[1]+3),(q[0]+a*1.35-s*.4,q[1]+19)],1.2,'toga',1,m)
    c.l([(q[0]-17-s*.8,q[1]+18),(q[0]-5-s*.6,q[1]+19),(q[0]+15-s*.4,q[1]+18)],2.4,'au',3,m)
    c.f([(o[0]-3,o[1]-9),(o[0]+9,o[1]-9),(q[0]+7,q[1]+20),(q[0]-1,q[1]+20)],'mol',.1,4,False); c.l([(o[0]-3,o[1]-8),(q[0]-1,q[1]+20)],1.2,'au',3); c.l([(o[0]+9,o[1]-8),(q[0]+7,q[1]+20)],1.2,'au',3)
    c.l([(q[0]-14,q[1]+1),(q[0]+13,q[1]+1)],3,'lea',3); c.e(q[0]+4,q[1]+1,3,2.8,'au',.9,3)
    # tinteiro pendurado
    c.f([(q[0]-10,q[1]+4),(q[0]-4,q[1]+4),(q[0]-3,q[1]+11),(q[0]-11,q[1]+11)],'esc',.9,3); c.l([(q[0]-9,q[1]+3.6),(q[0]-5,q[1]+3.6)],2,'au',4)
    # cabeca
    c.f([(hx-6,hy-6),(hx-16,hy-7),(hx-19,hy-2),(hx-9,hy)],'pelo',-.3,3); c.l([(hx-16,hy-3),(hx-9,hy-2.6)],1.2,'ros',2)
    c.f([(hx-10,hy-6),(hx-2,hy-12),(hx+6,hy-9),(hx+13,hy+1),(hx+17,hy+7),(hx+13,hy+12),(hx+3,hy+12),(hx-8,hy+7)],'pelo',.5,10)
    c.f([(hx+7,hy+3),(hx+14,hy+2),(hx+19,hy+7),(hx+15,hy+13),(hx+6,hy+12.5),(hx+4,hy+8)],'cera',.1,5); c.px(hx+14,hy+6,'coal',0); c.px(hx+15,hy+6,'coal',0); c.px(hx+10,hy+6,'coal',0)
    j=P['b']; c.l([(hx+6,hy+10.6),(hx+14,hy+10.8)],1.2+j*.6,'crm',0)
    # cavanhaque trancado
    c.f([(hx+2,hy+11),(hx+10,hy+12),(hx+8,hy+18),(hx+5,hy+24+s*.2),(hx+3,hy+18)],'crm',.6,3); c.l([(hx+3,hy+18),(hx+8,hy+18)],1.6,'au',4)
    # topete e chifres
    for d,k in((7,-.8),(-7,.2)):
        z=-1 if d<0 else 1; c.f([(hx+d-3,hy-10),(hx+d+3,hy-11),(hx+d+z*9,hy-14),(hx+d+z*11,hy-23),(hx+d+z*5,hy-17),(hx+d,hy-14)],'bone',.7+k,3); c.l([(hx+d-2.6,hy-11.4),(hx+d+2.6,hy-12.4)],1.8,'au',3)
    c.f([(hx-6,hy-7),(hx-8,hy-15),(hx-2,hy-13),(hx+1,hy-19),(hx+3,hy-13),(hx+8,hy-13),(hx+6,hy-6),(hx+1,hy-8)],'crm',.7,4)
    # oculos de meia-lua
    for a,r_ in((hx+1,4),(hx+9.4,3.4)):
        if i==5: c.l([(a-2.4,hy-3.4),(a+2.2,hy+.6)],1.4,'coal',0); c.l([(a+2.2,hy-3.4),(a-2.4,hy+.6)],1.4,'coal',0)
        else: c.flat(c.ell(a,hy-1,r_,3.4),'au',2); c.flat(c.ell(a,hy-1,r_-1.1,2.3),'azul' if i not in(2,3) else 'mol',4); c.px(a+.6,hy-.6,'coal',0); c.px(a+.6,hy-1.6,'coal',0)
    c.l([(hx-3,hy-6),(hx+4,hy-4.4)],1.6,'pelo',0)
    # braco da frente
    carimbo(c,*mao,P['a'],*{0:(-30,20),1:(-30,18),2:(-34,8),3:(-20,18),4:(-20,20),5:(-28,18)}[i],P['t'])
    cot=((o[0]-9+mao[0])/2-2,(o[1]+mao[1])/2+7); c.limb((o[0]-9,o[1]),cot,6,5.4,'toga',.5); c.f([(cot[0]-6,cot[1]-3),(cot[0]+3,cot[1]-6),(mao[0]+1,mao[1]-5),(mao[0]+1,mao[1]+6),(cot[0]+2,cot[1]+9)],'toga',.6,5); c.l([(mao[0]+.6,mao[1]-5),(mao[0]+.6,mao[1]+6)],2,'au',3); c.e(mao[0]+1.4,mao[1],4,3.8,'pelo',.8,3)
    return c.out()

# ---------- carcereiro das almas (elite) ----------
def gaiola(c,x,y,n=3,s=0):
    c.f([(x-9,y-8),(x,y-14),(x+9,y-8)],'st',.2,4,False); c.e(x,y-14,2.4,2.4,'st',.8,2)
    c.flat(c.poly([(x-9,y-8),(x+9,y-8),(x+9,y+11),(x-9,y+11)],False),'azul',0)
    for k,(a,b,z) in enumerate(((-3,5,4.6),(4,-1,3.8),(-3,-4,3.2))[:n]): c.flat(c.ell(x+a+s*.3,y+b,z,z*1.05),'azul',2); c.flat(c.ell(x+a+s*.3,y+b,z*.65,z*.7),'azul',4); c.px(x+a-1,y+b-.6,'coal',0); c.px(x+a+1.6,y+b-.6,'coal',0)
    for a in(-9,-4.5,0,4.5,9): c.l([(x+a,y-8),(x+a,y+11)],1.5,'st',2 if a else 3)
    c.f([(x-11,y+10),(x+11,y+10),(x+10,y+14),(x-10,y+14)],'st',.4,2,False); c.l([(x-10,y-8),(x+10,y-8)],2.2,'st',4)
def cutelo(c,x,y,a):
    barra(c,x,y,a,-9,12,2.4,2.2,'lea',.4); n=a+90; e=lambda d,k:pol(*pol(x,y,a,d),n,k)
    m=c.f([e(11,-5),e(37,-7),e(39,3),e(34,12),e(24,14),e(11,11)],'st',.5,6,False); c.l([e(35,11),e(24,13),e(12,10)],2.2,'st',5,m); c.flat(c.ell(*e(33,-2),2,2),'coal',0)
    for d,k in((17,3),(24,6)): c.l([e(d,k),e(d+4,k+3)],1,'st',1,m)
    c.e(*pol(x,y,a,-10),3,3,'st',.6,3)
def carcereiro(i):
    P=[dict(x=52,y=0,l=0,m=(17,13),a=-70,g=(-25,20),s=0,p=(13,-13)),dict(x=52,y=1,l=0,m=(17,14),a=-68,g=(-25,21),s=1,p=(13,-13)),
       dict(x=49,y=2,l=-4,m=(0,-16),a=-140,g=(-25,17),s=-3,p=(15,-14)),dict(x=59,y=4,l=9,m=(26,-1),a=-6,g=(-31,11),s=6,p=(20,-19)),
       dict(x=58,y=7,l=9,m=(21,14),a=32,g=(-28,14),s=4,p=(19,-18)),dict(x=47,y=2,l=-8,m=(13,9),a=-52,g=(-22,13),s=-7,p=(9,-17))][i]
    c=S(W,H); x,y,l,s=P['x'],P['y'],P['l'],P['s']; q=(x,65+y); o=(x+l*.5,44+y); hx,hy=x+7+l,25+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1]); g=(max(14,o[0]+P['g'][0]),min(77,o[1]+P['g'][1]+(4 if i!=3 else 0)))
    # manto atras
    c.f([(o[0]-18,o[1]-8),(o[0]+2,o[1]-10),(q[0]-2,q[1]+15),(q[0]-13-s,q[1]+22),(q[0]-17-s*.8,q[1]+15),(q[0]-24-s,q[1]+18),(o[0]-24,o[1]+8)],'capuz',.1,7)
    # braco de tras segura a gaiola
    om=(o[0]-15,o[1]-1); t=(g[0]+1,g[1]-18); 
    # pernas grossas
    for d,k in((P['p'][0],-1),(P['p'][1],0)):
        u=(q[0]+(6 if k else -6),q[1]+6); j=((u[0]+q[0]+d)/2+3,(u[1]+90)/2); c.limb(u,j,7.6,6,'capuz',k+.4); c.limb(j,(q[0]+d,86),6,4.8,'capuz',k+.4); c.f([(q[0]+d-6,91),(q[0]+d-5.5,83),(q[0]+d+4,82),(q[0]+d+11,87),(q[0]+d+11,91)],'st',k*.6+.2,4); c.l([(q[0]+d-5,86),(q[0]+d+9,87.4)],1.2,'st',1)
    # tronco nu e cinza, com correntes
    m=c.f([(o[0]-19,o[1]-8),(o[0]-4,o[1]-13),(o[0]+14,o[1]-10),(o[0]+18,o[1]),(o[0]+15,o[1]+11),(q[0]+12,q[1]+4),(q[0]-12,q[1]+4),(o[0]-17,o[1]+10)],'cinz',.2,15)
    c.shift(c.ell(o[0]+6,o[1]+3,8,6)&m,1,m); c.l([(o[0]-2,o[1]+4),(o[0]+3,o[1]+7),(o[0]+12,o[1]+6)],1.3,'cinz',1,m)
    for k in range(2): c.l([(o[0]+1,o[1]+12+k*4.6),(o[0]+11,o[1]+11.6+k*4.6)],1.2,'cinz',1,m)
    c.l([(o[0]-10,o[1]+3),(o[0]-3,o[1]+11)],1.2,'ros',1,m); c.l([(o[0]-9,o[1]+8),(o[0]-5,o[1]+5)],1,'ros',1,m)
    elos(c,[(o[0]-15,o[1]-7),(o[0]-3,o[1]+8),(o[0]+4,o[1]+12),(q[0]+13,q[1]-1)],2.5)
    # cinto, tanga de couro, molho de chaves
    c.f([(q[0]-14,q[1]),(q[0]+14,q[1]),(q[0]+15,q[1]+12),(q[0]+8,q[1]+10),(q[0]+4,q[1]+18),(q[0]-3,q[1]+11),(q[0]-9,q[1]+17),(q[0]-15,q[1]+10)],'pelo',-.3,5); c.l([(q[0]-14,q[1]+1),(q[0]+14,q[1]+1)],4.4,'lea',2); c.f([(q[0]-1,q[1]-3),(q[0]+8,q[1]-3),(q[0]+8,q[1]+5),(q[0]-1,q[1]+5)],'au',.4,3,False); c.px(q[0]+3,q[1]+1,'coal',0); c.px(q[0]+4,q[1]+1,'coal',0)
    c.e(q[0]+12,q[1]+6,3.4,3.4,'au',.4,2); c.flat(c.ell(q[0]+12,q[1]+6,1.5,1.5),'coal',1)
    for d in(-3,1,5): c.l([(q[0]+12+d*.5,q[1]+9),(q[0]+12+d,q[1]+16)],1.8,'au',3 if d!=1 else 5); c.px(q[0]+13+d,q[1]+15,'au',4)
    # capuz pontudo com so os olhos
    c.f([(hx-13,hy+14),(hx-15,hy+3),(hx-13,hy-7),(hx-8,hy-15),(hx-12-s*.8,hy-23),(hx+1,hy-18),(hx+9,hy-10),(hx+13,hy+1),(hx+11,hy+11),(hx+4,hy+18),(hx-4,hy+17)],'capuz',.9,11)
    f=c.f([(hx-3,hy-6),(hx+7,hy-7),(hx+12,hy),(hx+11,hy+9),(hx+4,hy+12),(hx-3,hy+7)],'coal',-1,3)
    for a in(hx+2.4,hx+9):
        if i==5: c.l([(a-2,hy-1),(a+2,hy+3)],1.4,'azul',4); c.l([(a+2,hy-1),(a-2,hy+3)],1.4,'azul',4)
        else: c.flat(c.poly([(a-2.8,hy-1.8+(0 if a<hx+5 else 1.6)),(a+2.4,hy-.2-(0 if a<hx+5 else 1.6)),(a+2,hy+2.2),(a-2,hy+2.2)],False),'azul',4 if i not in(2,3) else 5)
    for k in range(4): c.l([(hx-1+k*3.4,hy+6),(hx-1+k*3.4,hy+10)],1.2,'st',3)
    c.l([(hx-13,hy+5),(hx-5,hy+8)],1.2,'capuz',0)
    # gaiola de almas
    elos(c,[(t[0]+1,t[1]-3),(t[0],t[1]+1),(g[0],g[1]-14)],2); gaiola(c,*g,3 if i!=5 else 2,s)
    cot=((om[0]+t[0])/2-4,(om[1]+t[1])/2+3); c.limb(om,cot,7,5.6,'cinz',-.2); c.limb(cot,(t[0]+1,t[1]-2),5.4,4.4,'cinz',.1); c.e(t[0]+1,t[1]-2,4.6,4.2,'lea',1.2,3)
    # braco do cutelo
    cutelo(c,*mao,P['a']); om=(o[0]+(11 if i in(3,4) else 9),o[1]-3); cot=((om[0]+mao[0])/2+(3 if i<2 else 0),(om[1]+mao[1])/2+(6 if i!=2 else 0)); c.limb(om,cot,7.4,6,'cinz',.4); c.limb(cot,mao,5.8,4.8,'cinz',.6); c.limb(((cot[0]+mao[0]*2)/3,(cot[1]+mao[1]*2)/3),mao,5.6,5.2,'st',.2); c.e(*mao,5,4.6,'lea',1.4,3)
    for a,k in((-17,.2),(13,.6)):   # ombreiras com cravo
        z=c.e(o[0]+a,o[1]-6,8.4,7,'st',k,7); c.f([(o[0]+a-3,o[1]-11),(o[0]+a+3,o[1]-11),(o[0]+a+(1 if a>0 else -2),o[1]-20)],'bone',.8,3,False); c.l([(o[0]+a-7,o[1]-3),(o[0]+a+7,o[1]-3)],1.2,'st',1,z)
    return c.out()

INIMIGOS={'alma_na_fila':alma,'vela_penada':vela,'guarda_da_cripta':guarda,'escrivao_de_chifre':escrivao,'carcereiro_das_almas':carcereiro}
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True)
    for nome,f in INIMIGOS.items():
        b=Image.new('RGBA',(W*6,H)); [b.paste(f(i),(i*W,0)) for i in range(6)]; b.save(f'{saida}/{nome}.png')
