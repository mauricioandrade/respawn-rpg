"""Chefe da regiao 2, a Diretora Espectral: enorme, flutuando, virada para a direita.
248x188 por quadro, 12 quadros (ver tools/quadros.py), chao a 4 px da borda de baixo. Na derrota sobra o vestido vazio.
Uso: python3 tools/diretora.py [pasta de saida]"""
import os,sys
from inimigos_escola import *
R.update({
 'esp':hexs('12243e 28507a 4c8cb4 84c8dc c4f0f0 ffffff'),
 'vio':hexs('100a24 22163e 3c265e 5c3e86 8662b0 b898dc'),
 'cab':hexs('22223c 4a5070 7e84a6 b4bacc e2e6ee ffffff'),
 'cul':hexs('4a200e 88481a c07c28 e8b04a fcdc84 fff6c4'),
 'liv':hexs('200812 4c101c 8a1c26 c43630 ec6a48 ffb07c'),
})
WD,HD,GD=248,188,179
def regua_magna(c,x,y,a,ate=82):
    u=giro(x,y,a); c.f([u(-22,-6.4),u(ate-6,-6.4),u(ate,-1),u(ate,6.4),u(-22,6.4)],'cul',.35,7,False); c.l([u(-20,-4.2),u(ate-7,-4.2)],1.4,'cul',5)
    for k,d in enumerate(range(8,ate-3,5)): c.l([u(d,6),u(d,0 if k%4==0 else 2.8)],1.3,'coal',1)
    for d in(-19,ate-9): c.f([u(d-1,-7),u(d+4,-7),u(d+4,7),u(d-1,7)],'lat2',.4,3,False)
    c.l([u(34,-6),u(37,-2),u(35,0)],1.3,'cul',0); c.l([u(58,-6),u(56,-3)],1.3,'cul',0)
def chama(c,x,y,h,w,s):
    for f,n in((1,2),(.7,3),(.4,5)): c.flat(c.poly([(x-w*f,y),(x-w*.9*f+s*.2,y-h*.35*f),(x-w*.2*f+s*.5,y-h*.6*f),(x+s,y-h*f),(x+w*.7*f+s*.5,y-h*.5*f),(x+w*f,y-h*.2*f),(x+w*.8*f,y)]),'esp',n)
def garras(c,p,a,q=.5,k=1.0,fecha=False):
    u=giro(*p,a,k); c.e(*p,5.6*k,5*k,'esp',q,4)
    for n,d in enumerate((-5,-1.7,1.7,5)):
        if fecha: c.l([u(-4,d),u(5,d)],2.7,'esp',4); c.l([u(5,d),u(7,d+1)],1.6,'cab',5)
        else: c.l([u(3,d*.7),u(10,d*1.5),u(17,d*1.35)],2.8,'esp',4); c.f([u(15,d*1.45-1.4),u(23,d*1.1),u(15,d*1.45+1.4)],'liv',.8,1,False)
def prova(c,x,y,a,k=1.0,n=0):
    u=giro(x,y,a,k); m=c.f([u(-7,-9),u(6,-9),u(8,8),u(-6,10)],'pap',.4,4,False); [c.l([u(-4,d),u(3,d)],1.1,'cab',2,m) for d in(1,4)]
    if n%2: c.l([u(-3,-5),u(3,-1)],1.6,'liv',3,m); c.l([u(3,-5),u(-3,-1)],1.6,'liv',3,m)
    else: c.l([u(-3,-6),u(-3,-1),u(3,-1),u(3,-6),u(-3,-6)],1.6,'liv',3,m)
def livro(c,x,y,a,r):
    u=giro(x,y,a); chama(c,*u(0,-4),25,9,-4+r*.4)
    c.f([u(-20,-6),u(0,0),u(20,-6),u(21,5),u(0,11),u(-21,5)],'liv',.2,5,False); m=c.f([u(-18,-9),u(-7,-8),u(0,-2),u(7,-8),u(18,-9),u(18,1),u(0,7),u(-18,1)],'pap',.4,5); c.l([u(0,-2),u(0,7)],1.3,'pap',1,m)
    for d in(-5,-2,1): c.l([u(-14,d),u(-4,d+2.4)],1,'cab',1,m); c.l([u(4,d+2.4),u(14,d)],1,'liv',3,m)
def alma(c,x,y,k,m):
    """rosto de aluno preso na saia"""
    e=c.ell(x,y,5*k,6.4*k)&m; c.flat(e,'vio',4); c.flat(c.ell(x-.6,y-.8,3.8*k,5*k)&m,'esp',2); [c.flat(c.ell(x+d*k,y-1.6*k,1.3*k,1.6*k)&m,'vio',0) for d in(-2,2)]; c.flat(c.ell(x,y+2.8*k,1.4*k,2*k)&m,'vio',0)
def monte(c):
    """o vestido vazio no chao, com os oculos em cima"""
    x,y=112,GD
    for d,h,s in((-38,40,-6),(12,66,6),(42,34,-4)): chama(c,x+d,y-14,h,8,s)
    regua_magna(c,x+34,y-9,-7,70)
    m=c.f([(x-62,y),(x-54,y-10),(x-38,y-17),(x-24,y-38),(x-4,y-46),(x+15,y-36),(x+29,y-18),(x+44,y-12),(x+58,y)],'vio',.2,14)
    for a in((-40,-20,-52),(-20,-8,-26),(0,2,6),(14,22,38)): c.l([(x+a[0]*.6,y-24),(x+a[1],y-12),(x+a[2],y-1)],1.8,'vio',1,m)
    alma(c,x-26,y-10,.9,m); alma(c,x+16,y-13,.8,m)
    y-=12
    c.e(x-20,y-36,12,10,'cab',.2,8); c.l([(x-29,y-38),(x-20,y-43),(x-11,y-38)],1.4,'cab',1); c.l([(x-34,y-46),(x-8,y-29)],3,'lap',3)
    for d in(-2,12): c.flat(c.ell(x+d,y-34,7,5.4),'coal',0); c.flat(c.ell(x+d,y-34,4.6,3.4),'cab',3); c.l([(x+d-2,y-36),(x+d+1,y-37)],1.3,'cab',5)
    c.f([(x-6,y-38),(x-14,y-43),(x-3,y-40)],'coal',1,2,False); c.f([(x+16,y-38),(x+25,y-43),(x+13,y-40)],'coal',1,2,False)
    y+=12
    prova(c,x-48,y-10,70,1,0); prova(c,x+50,y-5,-80,.9,1); return c.out()
def diretora(i):
    P=[dict(x=98,y=0,l=0,h=(0,0),j=5,m=(37,34),a=-58,n=(-38,18),r=0,v=0),dict(x=98,y=-4,l=0,h=(0,-1),j=8,m=(37,36),a=-56,n=(-38,15),r=5,v=6),
       dict(x=96,y=-5,l=-9,h=(2,-1),j=20,m=(-23,-29),a=-136,n=(36,18),r=-9,v=-8),dict(x=104,y=2,l=20,h=(5,3),j=30,m=(42,14),a=20,n=(-42,-10),r=17,v=16),
       dict(x=102,y=2,l=15,h=(4,3),j=14,m=(38,26),a=26,n=(-40,4),r=10,v=8),dict(x=94,y=-3,l=-15,h=(-8,-4),j=30,m=(30,22),a=-76,n=(-38,-22),r=-15,v=-14),
       dict(x=98,y=20,l=6,h=(4,12),j=24,m=(32,30),a=-40,n=(-32,26),r=4,v=0),dict(x=98,y=26,l=6,h=(4,12),j=24,m=(32,30),a=-40,n=(-32,26),r=4,v=0)]
    P=pose(P,i); fim=queda(i); c=S(WD,HD); c.g=(24,25.5,.88)
    if fim==2: return monte(c)
    x,y,l,r,w=P['x'],P['y'],P['l'],P['r'],P['v']; q=(x,102+y); o=(x+l*.7,70+y); hx,hy=o[0]+9+P['h'][0]+l*.3,o[1]-29+P['h'][1]
    M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1]); B=min(GD-3,166+y)
    # provas zeradas em volta
    for k,(a_,b_) in enumerate(((-58,-30),(-44,-56),(30,-58),(-66,34))): prova(c,x+a_+w*.3*(1 if k%2 else -1),o[1]+b_+w*.5*(1 if k%2 else -1),(-24,14,20,-40)[k]+w,.95,k)
    # manto de tras, em farrapos
    c.f([(o[0]-22,o[1]-8),(o[0]+16,o[1]-10),(q[0]+20,q[1]+14),(q[0]+34-r,q[1]+42),(q[0]+20-r,q[1]+36),(q[0]+10-r*1.4,B-2),(q[0]-4-r,q[1]+44),(q[0]-20-r*1.6,B-1),(q[0]-26-r,q[1]+46),(q[0]-46-r*1.8,B-10),(q[0]-36-r,q[1]+28),(q[0]-54-r*1.5,q[1]+30),(q[0]-30-r*.5,q[1]+4)],'vio',-1.1,14)
    if i==2: regua_magna(c,*M,P['a'])
    # braco de tras
    s=(o[0]-16,o[1]-5); e=((s[0]+N[0])/2-3,(s[1]+N[1])/2+(11 if N[1]>s[1] else 8)); c.limb(s,e,8.5,6.5,'vio',-.9); c.limb(e,N,6,4,'vio',-.7); c.f([(e[0]-4,e[1]-2),(N[0]+3,N[1]-3),(N[0]+2,N[1]+5),(e[0]-4,e[1]+15+r*.3),(e[0]-7,e[1]+7)],'vio',-.8,4)
    # saia comprida que se desfaz antes do chao
    m=c.f([(q[0]-13,q[1]-6),(q[0]+12,q[1]-6),(q[0]+20-r*.2,q[1]+12),(q[0]+28-r*.6,q[1]+34),(q[0]+31-r*1.1,q[1]+52),(q[0]+21-r,q[1]+46),(q[0]+16-r*1.3,B-1),(q[0]+8-r,q[1]+50),(q[0]-1-r*1.5,B+3),(q[0]-9-r,q[1]+51),(q[0]-19-r*1.6,B),(q[0]-22-r,q[1]+44),(q[0]-36-r*1.5,q[1]+54),(q[0]-28-r*.7,q[1]+32),(q[0]-20-r*.2,q[1]+12)],'vio',.15,17)
    for a_,b_ in((-9,-24),(-4,-9),(2,5),(8,20)): c.l([(q[0]+a_,q[1]),(q[0]+(a_+b_)/2-r*.3,q[1]+22),(q[0]+b_-r,q[1]+46)],1.7,'vio',1,m); c.l([(q[0]+a_+2,q[1]+2),(q[0]+(a_+b_)/2+2-r*.3,q[1]+22),(q[0]+b_+2-r,q[1]+42)],1.1,'vio',4,m)
    alma(c,q[0]-14-r*.4,q[1]+27,1.05,m); alma(c,q[0]+12-r*.5,q[1]+33,1.1,m); alma(c,q[0]-1-r*.3,q[1]+16+w*.1,.8,m)
    m2=c.poly([(q[0]-70,q[1]+44),(q[0]+60,q[1]+41),(q[0]+60,GD+4),(q[0]-70,GD+4)])&m; c.sh([(q[0]-70,q[1]+44),(q[0]+60,q[1]+41),(q[0]+60,GD+4),(q[0]-70,GD+4)],1,m)
    for a_,h in((-19,B),(0,B+2),(16,B-1)): c.l([(q[0]+a_-r,h-14),(q[0]+a_-r*1.4,h-6),(q[0]+a_-r*1.5,h-2)],1.8,'esp',2,m)
    # corpete apertado, camafeu, chaves
    m=c.f([(o[0]-21,o[1]-8),(o[0]-8,o[1]-14),(o[0]+10,o[1]-14),(o[0]+20,o[1]-7),(o[0]+17,o[1]+8),(q[0]+11,q[1]-9),(q[0]+13,q[1]-1),(q[0]-13,q[1]-1),(q[0]-11,q[1]-9),(o[0]-18,o[1]+8)],'vio',.5,13)
    c.f([(o[0]-3,o[1]-14),(o[0]+13,o[1]-14),(o[0]+7,o[1]+16)],'cab',.3,5,False); c.l([(o[0]-5,o[1]-13),(o[0]+6,o[1]+18),(o[0]+15,o[1]-12)],2.4,'vio',5)
    for k in range(4): c.e((o[0]+6)*(1-k*.2)+(q[0]+2)*k*.2,o[1]+15+k*5,1.7,1.7,'lat2',.8,2)
    for k in range(3): c.l([(o[0]-15+k*2,o[1]+2+k*7),(o[0]-7+k*2,o[1]+4+k*7)],1.3,'vio',1,m)
    c.l([(q[0]-13,q[1]-4),(q[0]+13,q[1]-4)],4.4,'coal',2); u=giro(q[0]-10,q[1]-2,r); c.flat(c.ell(*u(0,5),5,5),'lat2',3); c.flat(c.ell(*u(0,5),2.8,2.8),'vio',0); [c.l([u(d,9),u(d*2,20)],2,'lat2',4) for d in(-2.6,0,2.6)]
    def braco():
        if i!=2: regua_magna(c,*M,P['a'])
        s=(o[0]+16,o[1]-4) if i!=2 else (o[0]+3,o[1]-8); e=((s[0]+M[0])/2+(3 if i!=2 else 8),(s[1]+M[1])/2+(9 if i!=2 else 2)); c.limb(s,e,9,7,'vio',.4)
        c.f([(e[0]-6,e[1]-5),(M[0]-1,M[1]-5),(M[0]-2,M[1]+5),((e[0]+M[0])/2-r*.4,(e[1]+M[1])/2+19),(e[0]-3-r*.3,e[1]+17),(e[0]-7,e[1]+6)],'vio',.5,6); c.e(s[0],s[1]-2,10,8,'vio',.9,7); c.l([(s[0]-9,s[1]+1),(s[0],s[1]+5),(s[0]+9,s[1]+1)],1.6,'lat2',3)
        garras(c,M,P['a']+90,.6,1.05,True)
    if i==2: braco()
    # gola alta de renda, em pontas
    c.f([(o[0]-16,o[1]-9),(hx-26,hy+1),(hx-19,hy+6),(hx-21,hy-9),(hx-13,hy+2),(hx-4,hy+20),(hx+14,hy+14),(hx+23,hy+1),(hx+21,hy+11),(o[0]+19,o[1]-9),(o[0]+4,o[1]-5)],'vio',.9,8); c.l([(o[0]-13,o[1]-9),(hx-22,hy+4)],1.6,'lat2',3); c.l([(o[0]+16,o[1]-9),(hx+20,hy+8)],1.6,'lat2',3)
    c.limb((o[0]+4,o[1]-8),(hx-1,hy+10),4.6,4.4,'esp',-.7); c.e(o[0]+5,o[1]-8,4.6,4.2,'lat2',.5,3); c.e(o[0]+5,o[1]-8,2.6,2.4,'liv',1,2)
    # cabeca
    u=giro(hx,hy,l*.35); j=P['j']; v=giro(*u(-3,10),l*.35+j*.8)
    c.e(*u(-16,-21),14,12.5,'cab',-.1,10); [c.l([u(-29+k*3,-22+k*5),u(-17+k*3,-31+k*5),u(-4+k,-22+k*4)],1.5,'cab',1) for k in range(3)]     # coque
    for a_,b_,k in(((-36,-37),(0,-12),'lap'),((-9,-42),(-20,-8),'lap'),((-38,-15),(-4,-27),'liv')):      # lapis e caneta espetados
        d=giro(*u(*a_),math.degrees(math.atan2(u(*b_)[1]-u(*a_)[1],u(*b_)[0]-u(*a_)[0]))); c.l([d(0,0),d(17,0)],3.6,k,3); c.l([d(0,-1),d(17,-1)],1.2,k,5); c.l([d(-3,0),d(1,0)],3.6,'ros',3); c.l([d(1,0),d(3,0)],3.8,'st',4)
    c.f([u(1,11),v(3,2),v(18,1),u(14,8)],'coal',-1,2,False); c.flat(c.poly([u(0,8),u(15,7),v(17,2),v(3,4)],False),'coal',0)
    c.f([v(-7,-3),v(2,3),v(10,4),v(17,0),v(18,5),v(10,16),v(3,11),v(-7,6)],'esp',-.1,6); [c.f([v(d-1.5,3.6),v(d+1.5,3.6),v(d,-1.6)],'cab',1.2,1,False) for d in(5,9,13)]
    f=c.f([u(-14,-9),u(2,-16),u(14,-9),u(16,-1),u(25,6),u(20,9.4),u(15,8.4),u(15,11),u(4,12),u(-5,12),u(-12,6)],'esp',.6,12)
    [c.f([u(d-1.6,10.6),u(d+1.6,10.4),u(d+.3,15.4+k%2*2)],'cab',1.4,1,False) for k,d in enumerate((2,6,10,13.6))]
    c.l([u(-6,3),u(-3,9),u(-5,13)],1.5,'esp',1,f); c.l([u(-10,2),u(-6,7)],1.2,'esp',1,f); c.px(*u(22,7.6),'esp',0)
    c.f([u(-18,7),u(-20,-8),u(-13,-21),u(2,-25),u(14,-19),u(17,-10),u(7,-15),u(-4,-12),u(-10,-2),u(-11,8)],'cab',.5,10); [c.l([u(-17+k*5,-1-k*6),u(-13+k*6,-13-k*2),u(-3+k*6,-21+k)],1.3,'cab',1) for k in range(3)]; c.l([u(-13,-14),u(-2,-20),u(8,-18)],1.4,'cab',5)
    # oculos de gatinho acesos
    for a_,z in((2,6.6),(14,5)):
        k=1 if a_<8 else -1; c.flat(c.poly([u(a_-z*1.1,-5),u(a_-z*.8*(1.6 if k>0 else 1),-9.6 if k>0 else -7),u(a_,-7.6),u(a_+z*(1.7 if k<0 else .9),-10.4 if k<0 else -6.6),u(a_+z,-1),u(a_,3.4),u(a_-z*.9,1)]),'coal',0)
        if i==5: xis(c,*u(a_,-2.4),3,'esp',5)
        else: c.flat(c.ell(*u(a_,-2.4),z*.7,3.6),'lap',3); c.flat(c.ell(*u(a_+.6,-2.2),z*.42,2.3),'lap',5); c.l([u(a_-z*.7,-6.2),u(a_+z*.7,-4.6 if k>0 else -7)],1.6,'coal',0)
    c.l([u(-4,-4),u(-13,-7)],2,'coal',0); c.l(curva4([u(-12,-6),u(-15,6),(o[0]-9,o[1]-6),(o[0]-2,o[1]+2)]),1.4,'lat2',4)
    # livro de chamada flutuando na mao de tras
    garras(c,N,-160 if i!=2 else 20,-.1,.95)
    if i not in(2,): livro(c,N[0]-8,N[1]-18+w*.3,-6+w*.6,r)
    if i!=2: braco()
    return c.out()
def quadro(k): return diretora(tempos(1.0)[k])
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); b=Image.new('RGBA',(WD*12,HD))
    with ProcessPoolExecutor(6) as e: [b.paste(q,(k*WD,0)) for k,q in enumerate(e.map(quadro,range(12)))]
    b.save(f'{saida}/diretora_espectral.png')
