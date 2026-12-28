"""Inimigos da regiao 4 (Torre dos Espiritos): quatro comuns e o Carcereiro das Almas.
12 quadros por folha (ver tools/quadros.py), pe a 4 px da borda de baixo; cada um tem o seu tamanho de quadro.
Uso: python3 tools/inimigos_torre.py [pasta de saida]"""
import os,sys
from inimigos_regiao4 import lapide,NUM
from inimigos_deserto import *
R.update({
 'lma':hexs('0e1a3c 1f3f74 3b74ac 6cb0d4 b0e4ee f0ffff'),
 'cer':hexs('32283c 6e5c72 ac9498 dcc8b4 f6ead0 ffffff'),
 'azu':hexs('141c70 2850d0 3c98ff 80dcff d4faff ffffff'),
 'plt':hexs('0e1420 26324a 4a5c7c 7c92b0 b4c6d8 ecf6ff'),
 'san':hexs('1c0610 4a0e1e 82182a b82c34 e05444 ff9c78'),
 'rob':hexs('140a26 2c1446 4c2470 743c9c a266c4 d6a8e8'),
 'pel':hexs('1a0e12 3e2222 683c36 94604a c08c68 ecc49c'),
 'cza':hexs('16161e 34343f 585a68 868a96 b4bab8 e4e8dc'),
 'cpz':hexs('06060c 10101a 1e1c2c 34304a 544e70 8880a4'),
 'pdr':hexs('14181e 2e343c 505a60 7c878a acb6b2 dfe5dc'),
 'cob2':hexs('2a140c 5c3018 965a28 cc9040 f0c870 fff4c0'),
})
def senhona(c,x,y,a,k=1.0,n='4827'):
    """senha de papel do tamanho de um cartaz"""
    u=giro(x,y,a,k); m=c.f([u(-24,-14),u(24,-14),u(24,14),u(-24,14)],'pap',.7,4,False)
    for d in range(-22,24,6): c.flat(c.ell(*u(d,-14),1.8*k,1.8*k),'pap',1)
    c.l([u(-20,-9),u(20,-9)],2*k,'san',3)
    for j,d in enumerate(n):
        for b,row in enumerate(NUM[d]):
            for v,z in enumerate(row):
                if z=='1': q=(-20+j*10.6+v*3,-5+b*3.2); c.flat(c.poly([u(q[0],q[1]),u(q[0]+3.2,q[1]),u(q[0]+3.2,q[1]+3.4),u(q[0],q[1]+3.4)],False),'coal',0)
def tira_senhas(c,p,w=9,q=0):
    m,t=tubo(c,p,w*.5,w*.45,'pap',q,3)
    for a in t[3::6]: c.l([(a[0]+a[2]*w*.4,a[1]+a[3]*w*.4),(a[0]-a[2]*w*.4,a[1]-a[3]*w*.4)],1.1,'pap',1,m)
    for a in t[6::6]: c.l([(a[0]-1.6,a[1]-1.2),(a[0]+1.6,a[1]-.4)],1.2,'san',2 if q<0 else 3,m)
def unhas(c,p,a,r,q=.4,k=1.0):
    u=giro(*p,a,k); c.e(*p,5*k,4.6*k,r,q,3)
    for d in(-4.6,-1.5,1.6,4.8): c.l([u(2,d*.7),u(9,d*1.5),u(15,d*1.4)],2.6*k,r,4 if q>0 else 2); c.f([u(13,d*1.5-1.3),u(22,d*1.1),u(13,d*1.5+1.3)],'coal',1.6,1,False)

# ---------- alma na fila: esperou tanto que perdeu o rosto ----------
def alma(i):
    P=[dict(x=66,y=0,l=5,h=(0,0),j=8,m=(28,24),a=-8,n=(-24,24),s=0),dict(x=66,y=-3,l=5,h=(0,-1),j=11,m=(28,26),a=-6,n=(-24,22),s=4),
       dict(x=60,y=-3,l=-8,h=(-3,-2),j=20,m=(34,-34),a=-28,n=(-22,8),s=-7),dict(x=78,y=4,l=20,h=(5,3),j=36,m=(36,8),a=18,n=(-28,-4),s=13),
       dict(x=76,y=4,l=15,h=(4,3),j=20,m=(32,20),a=26,n=(-26,10),s=8),dict(x=58,y=-1,l=-14,h=(-7,-3),j=30,m=(28,16),a=-24,n=(-26,-10),s=-12),
       dict(x=64,y=17,l=7,h=(4,9),j=24,m=(24,24),a=8,n=(-18,26),s=2),dict(x=64,y=17,l=7,h=(4,9),j=24,m=(24,24),a=8,n=(-18,26),s=2)]
    P=pose(P,i); fim=queda(i); c=T(204,160,20)
    if fim==2:      # sobra o lencol, a gravata e a senha, que nunca foi chamada
        x,y=66,G; m=c.f([(x-46,y),(x-36,y-10),(x-20,y-13),(x-8,y-25),(x+8,y-23),(x+18,y-12),(x+36,y-9),(x+48,y)],'lma',.4,12); [c.l([(x+a*.5,y-18),(x+a,y-3)],1.6,'lma',1,m) for a in(-26,-10,8,26)]
        for d in(-4,8): c.flat(c.ell(x+d,y-15,3.6,5.4),'lma',0)
        c.f([(x-18,y-10),(x-12,y-13),(x+4,y-5),(x+8,y-1),(x-1,y)],'san',.4,3); senhona(c,x+30,y-22,-14,.8); fogo(c,x-28,y-10,26,5,-5,'lma'); fogo(c,x+4,y-22,34,5,6,'lma'); return c.out()
    x,y,l,s=P['x'],P['y'],P['l'],P['s']; o=(x+l*.8,58+y); hx,hy=o[0]+8+P['h'][0],o[1]-38+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1]); q=(x,92+y); B=G-3
    # fila de senhas que da a volta nela, parte de tras
    tira_senhas(c,[(q[0]+18,q[1]-12),(q[0]+4,q[1]-20),(q[0]-24,q[1]-10),(q[0]-36-s*.5,q[1]+6)],9,-1)
    e=((o[0]-14+N[0])/2-8,(o[1]-4+N[1])/2+3); c.limb((o[0]-13,o[1]-5),e,6,4.4,'lma',-1); c.limb(e,N,4.6,3.6,'lma',-.9); unhas(c,N,80,'lma',-.7,.95)
    m=c.f([(o[0]-19,o[1]-10),(o[0]-6,o[1]-17),(o[0]+10,o[1]-16),(o[0]+19,o[1]-8),(o[0]+15,o[1]+10),(q[0]+15,q[1]-10),(q[0]+21-s*.6,q[1]+14),(q[0]+13-s,q[1]+9),(q[0]+9-s*1.4,B),(q[0]+1-s,q[1]+14),(q[0]-5-s*1.6,B+2),(q[0]-11-s,q[1]+13),(q[0]-21-s*1.7,B-3),(q[0]-20-s,q[1]+4),(q[0]-32-s*1.6,q[1]+15),(q[0]-19-s*.4,q[1]-8),(o[0]-17,o[1]+10)],'lma',.45,17)
    for a,b in((-9,-20),(-2,-7),(6,8)): c.l([(q[0]+a,q[1]-22),(q[0]+(a+b)/2-s*.4,q[1]-4),(q[0]+b-s*1.2,q[1]+18)],1.6,'lma',2,m)
    # outros rostos que ainda esperam la dentro
    for a,b,k in((-9,-8,1.1),(8,-2,1.0),(-2,8,.85)):
        X,Y=q[0]+a-s*.4,q[1]+b; c.flat(c.ell(X,Y,5.4*k,7*k)&m,'lma',5); [c.flat(c.ell(X+d*k,Y-1.8*k,1.4*k,1.9*k)&m,'lma',0) for d in(-2.2,2.2)]; c.flat(c.ell(X,Y+3.2*k,1.6*k,2.4*k)&m,'lma',0)
    # camisa social velha e gravata
    c.f([(o[0]-19,o[1]-10),(o[0]-7,o[1]-17),(o[0]-2,o[1]-4),(o[0]-5,o[1]+13),(o[0]-9,o[1]+7),(o[0]-13,o[1]+15),(o[0]-17,o[1]+5),(o[0]-21,o[1]+8)],'pap',.2,8); c.f([(o[0]+10,o[1]-16),(o[0]+19,o[1]-9),(o[0]+18,o[1]+8),(o[0]+14,o[1]+3),(o[0]+11,o[1]+10),(o[0]+7,o[1]-3)],'pap',0,6)
    c.f([(o[0]-1,o[1]-13),(o[0]+7,o[1]-13),(o[0]+5,o[1]-7),(o[0]+11-s*.4,o[1]+9),(o[0]+5-s*.7,o[1]+20),(o[0]-1-s*.5,o[1]+10),(o[0]+1,o[1]-7)],'san',.6,4); [c.l([(o[0]+d-s*.2,o[1]+z),(o[0]+d+6-s*.2,o[1]+z+3)],1.7,'ama',3) for d,z in((0,-1),(0,6))]
    # cabeca comprida, olhos fundos, queixo no peito
    c.limb((o[0]+3,o[1]-12),(hx-1,hy+8),7,7,'lma',-.3); u=giro(hx,hy,l*.4); j=P['j']; v=giro(*u(-1,10),l*.4+4)
    c.f([v(-9,-4),v(10,-4),v(14,2),v(12,8+j*.42),v(5,13+j*.5),v(-4,11+j*.45),v(-10,4)],'lma',.2,8); c.flat(c.ell(*v(4,1+j*.22),6.4,2.6+j*.27,math.radians(l*.4)),'coal',0)
    for d in(-1,3,7): c.f([v(d-1.5,-2),v(d+1.5,-2),v(d,4)],'pap',.8,1,False)
    f=c.f([u(-15,2),u(-15,-12),u(-7,-23),u(5,-24),u(14,-15),u(17,-3),u(15,7),u(4,10),u(-9,9)],'lma',.75,13)
    [c.l([u(a,-21),u(a-3,-31),u(a-12-s*.5,-34-k*2)],1.6,'lma',2+k%2) for k,a in enumerate((-6,-2,3))]
    for a,z in((-1,5),(10,4.2)):
        c.flat(c.ell(*u(a,-4),z,z*1.35),'coal',0); c.l([u(a-z*.6,2.4),u(a-1,9)],1.4,'lma',2,f)
        if i==5: xis(c,*u(a,-4),2.8,'lma',4)
        else: c.flat(c.ell(*u(a+.7,-3.4),2.1,2.1),'azu',3); c.flat(c.ell(*u(a+.9,-3.4),1.1,1.1),'azu',5); c.l([u(a-z,-10+(0 if a<5 else 2.4)),u(a+z,-7.4-(0 if a<5 else 2.6))],2,'lma',1)
    # senhas enroladas na frente e a senha gigante
    tira_senhas(c,[(q[0]-26-s*.3,q[1]-14),(q[0]-8,q[1]-4),(q[0]+14,q[1]-8),(q[0]+27,q[1]-22)],9.4,.4)
    s2=(o[0]+14,o[1]-6) if i!=2 else (o[0]+8,o[1]-10); e=((s2[0]+M[0])/2+(2 if i!=2 else 12),(s2[1]+M[1])/2+(8 if i!=2 else 2)); c.limb(s2,e,6.4,5,'lma',.4); c.limb(e,M,5,4,'lma',.6)
    z=giro(*M,P['a'])(12,-6); senhona(c,*z,P['a'],.95); unhas(c,M,P['a']+20,'lma',.8,.9)
    return c.out()

# ---------- vela penada: castical vivo ----------
def velinha(c,x,y,h,w,f,s,q=0):
    m=c.f([(x-w,y),(x-w*.9,y-h),(x+w*.9,y-h),(x+w,y)],'cer',q,w); c.flat(c.ell(x,y-h,w*.8,w*.36),'cer',2)
    for a,l in((-w*.8,h*.5),(w*.3,h*.35),(w*.85,h*.62)): c.limb((x+a,y-h),(x+a,y-h+l),w*.26,w*.24,'cer',q+.4)
    c.l([(x,y-h),(x+s*.1,y-h-3)],1.8,'coal',0); f>.05 and fogo(c,x+s*.1,y-h-1,24*f,6*f+1,s,'azu')
def vela(i):
    P=[dict(x=66,y=0,l=0,f=1.0,s=-3,m=(27,8),n=(-27,6),j=5),dict(x=66,y=2,l=0,f=1.14,s=3,m=(27,10),n=(-27,8),j=8),
       dict(x=62,y=1,l=-9,f=1.5,s=9,m=(24,-22),n=(-28,-20),j=10),dict(x=76,y=2,l=14,f=.8,s=-12,m=(33,2),n=(-30,-6),j=26),
       dict(x=74,y=3,l=10,f=.9,s=-7,m=(30,9),n=(-29,2),j=14),dict(x=60,y=1,l=-13,f=.4,s=9,m=(27,-10),n=(-26,-12),j=19),
       dict(x=66,y=18,l=5,f=.3,s=2,m=(29,8),n=(-29,8),j=12),dict(x=66,y=18,l=5,f=.3,s=2,m=(29,8),n=(-29,8),j=12)]
    P=pose(P,i); fim=queda(i); c=T(192,152,20); x,y,l,s=P['x'],P['y'],P['l'],P['s']
    if fim==2: x=66
    def base():
        for d,k in((-26,-1),(26,-.4),(0,.4)): c.f([(x+d*.6-6,G-13),(x+d*.6+6,G-13),(x+d+7,G-5),(x+d+9,G),(x+d-8,G),(x+d-5,G-6)],'cob2',k,4); [c.f([(x+d+z-1.6,G-3),(x+d+z+1.6,G-3),(x+d+z+1,G+.6)],'bone',.6,1,False) for z in(-5,0,5)]
        c.f([(x-37,G-21),(x-20,G-24),(x+20,G-24),(x+37,G-21),(x+25,G-10),(x-25,G-10)],'cob2',.2,7); m=c.f([(x-39,G-22),(x,G-27),(x+39,G-22),(x+30,G-17),(x,G-15),(x-30,G-17)],'cob2',.9,4); [c.e(x+d,G-13.4,2.2,2.2,'azu',.4,2) for d in(-16,-5,6,17)]
        for a in range(14): z=(x-46+math.cos(a*.449)*8,G-19+math.sin(a*.449)*8); c.e(*z,2.4,2.4,'cob2',.7,2)
    if fim==2:
        base(); c.f([(x-34,G-22),(x-22,G-31),(x-6,G-38),(x+9,G-35),(x+24,G-29),(x+36,G-21),(x+30,G-13),(x+22,G-17),(x+16,G-5),(x+8,G-16),(x-6,G-14),(x-14,G-2),(x-20,G-16),(x-29,G-12)],'cer',.3,9)
        for d in(-7,7): c.flat(c.ell(x+d,G-28,4.4,3),'coal',0); xis(c,x+d,G-28,2,'azu',2)
        c.flat(c.ell(x+1,G-21,5,2),'coal',0); c.l([(x+2,G-36),(x+5,G-42)],1.8,'coal',0); fumaca(c,x+5,G-46,4,3,'plt'); return c.out()
    b=(x,G-20); t=(x+l,45+y); o=(x+l*.6,66+y); hx,hy=t[0]+3,t[1]+19; j=P['j']
    base()
    # bracos de latao do castical com velas menores
    for d,k in((-1,-.7),(1,-.4)):
        z=(o[0]+d*29+l*.3,o[1]-4); c.l(curva4([(b[0]+d*7,b[1]-6),(b[0]+d*31,b[1]-8),(z[0],z[1]+16),(z[0],z[1])]),4.4,'cob2',2 if d<0 else 3); c.f([(z[0]-9,z[1]-2),(z[0]+9,z[1]-2),(z[0]+5,z[1]+5),(z[0]-5,z[1]+5)],'cob2',k+.7,3); velinha(c,z[0],z[1]-1,17,6,P['f']*.85,s*.7,k)
    N=(o[0]+P['n'][0],o[1]+P['n'][1]); e=((o[0]-12+N[0])/2-3,(o[1]+N[1])/2+10); c.limb((o[0]-11,o[1]+4),e,6,4.6,'cer',-.9); c.limb(e,N,4.8,3.8,'cer',-.8); unhas(c,N,-120,'cer',-.6,.9); pingo(c,e[0],e[1]+3,8,2.4,'cer')
    # corpo de cera que escorre
    m=c.f([(t[0]-17,t[1]+2),(t[0]-7,t[1]-4),(t[0]+8,t[1]-4),(t[0]+17,t[1]+2),(o[0]+18,o[1]+6),(b[0]+22,b[1]-10),(b[0]+32,b[1]+1),(b[0]+18,b[1]+4),(b[0]+12,b[1]+14),(b[0]+5,b[1]+4),(b[0]-7,b[1]+6),(b[0]-13,b[1]+17),(b[0]-19,b[1]+3),(b[0]-32,b[1]+1),(b[0]-22,b[1]-10),(o[0]-18,o[1]+6)],'cer',.35,16)
    for a,z in((-13,26),(-7,19),(9,17),(14,29)): c.l([(o[0]+a,o[1]+4),(o[0]+a*1.2-l*.2,o[1]+4+z)],2,'cer',1 if a%2 else 2,m); c.l([(o[0]+a+2,o[1]+6),(o[0]+a*1.2+2-l*.2,o[1]+z)],1.2,'cer',5,m)
    c.flat(c.ell(t[0],t[1]-.6,13,4)&m,'cer',1); c.flat(c.ell(t[0],t[1],9,2.6)&m,'azu',2)
    # pavio grosso e labareda com cara de alma
    c.l([(t[0],t[1]),(t[0]+s*.2,t[1]-7)],2.8,'coal',0); f=P['f']; w=t[0]+s*.2; fogo(c,w,t[1]-2,40*f,13*f+1,s,'azu')
    if f>.6: [c.flat(c.ell(w+d+s*.2,t[1]-12*f,1.7,2.5),'azu',0) for d in(-3.4,3)]; c.flat(c.ell(w+s*.2,t[1]-6.6*f,1.9,2.2),'azu',0)
    for a,h,w_ in((-15,24,4),(-9,12,3.4),(7,10,3.2),(14.5,28,4.2)): p=(t[0]+a,t[1]+1); q=(t[0]+a*1.03-l*h/60,t[1]+h); c.limb(p,q,w_,w_*.85,'cer',.8); c.e(q[0],q[1]+1.4,w_*1.15,w_*1.35,'cer',.9,3)
    # cara derretida de caveira
    for a,z in((-5,5.6),(7,4.8)):
        c.flat(c.poly([(hx+a-z,hy-7),(hx+a+z*.8,hy-6.4),(hx+a+z,hy+1),(hx+a+z*.3,hy+4),(hx+a+z*.1,hy+9),(hx+a-z*.4,hy+4),(hx+a-z,hy+1)]),'coal',0)
        if i==5: xis(c,hx+a,hy-2,2.8,'azu',3)
        else: c.flat(c.ell(hx+a+.6,hy-1.6,2.6,2.6),'azu',2); c.flat(c.ell(hx+a+.8,hy-1.6,1.4,1.4),'azu',5); c.l([(hx+a-z*1.1,hy-9+(0 if a<0 else 3)),(hx+a+z*1.1,hy-6-(0 if a<0 else 3))],2.6,'cer',2)
    c.flat(c.poly([(hx-6,hy+11),(hx+9,hy+10),(hx+10,hy+12+j*.5),(hx+5,hy+16+j*.8),(hx-3,hy+16+j*.8),(hx-7,hy+13+j*.5)]),'coal',0); j>7 and c.flat(c.ell(hx+1.6,hy+13+j*.55,3.4,j*.2),'azu',2)
    for k in range(4): c.limb((hx-4+k*3.9,hy+9.6),(hx-4+k*3.9,hy+13+(k%2)*(2+j*.14)),1.5,.8,'cer',1)
    M=(o[0]+P['m'][0],o[1]+P['m'][1]); e=((o[0]+13+M[0])/2,(o[1]+M[1])/2+11); c.limb((o[0]+12,o[1]+4),e,6.6,5,'cer',.5); c.limb(e,M,5,4,'cer',.7); unhas(c,M,(-60 if i!=3 else -8),'cer',.9,1.0); pingo(c,e[0],e[1]+3,9+s*.3,2.6,'cer')
    if i==3 or (i==4 and P['j']>18):
        for k in range(7): a=12+k*8.4; c.e(hx+a,hy+17+math.sin(k*1.5)*4.6+k*.6,5-k*.45,4.2-k*.4,'azu',1.2-k*.12,3)
    return c.out()

# ---------- guarda da cripta: cavaleiro morto com a propria lapide ----------
def malho(c,x,y,a):
    u=giro(x,y,a); c.l([u(-30,0),u(46,0)],5,'lea',2); c.l([u(-29,-1.4),u(45,-1.4)],1.4,'lea',4); [c.l([u(d,-2.6),u(d+3,2.6)],2,'cob2',3) for d in(-12,-6,6)]; c.e(*u(-31,0),4,4,'plt',.4,3)
    for t in range(12): g=t*30+a; p=giro(*u(54,0),g); c.f([p(8,-4),p(22,0),p(8,4)],'plt',.8,2,False)
    m=c.e(*u(54,0),13,13,'plt',.2,11); [c.l([giro(*u(54,0),g)(4,0),giro(*u(54,0),g)(12,0)],1.4,'plt',1,m) for g in range(20,380,60)]; [c.f([giro(*u(54,0),g)(2,-2.4),giro(*u(54,0),g)(9,0),giro(*u(54,0),g)(2,2.4)],'plt',1.2,1,False) for g in(50,170,290)]
def guarda(i):
    P=[dict(x=72,y=0,l=4,h=(0,0),m=(-26,18),a=-112,e=(26,22),r=0,p=(17,-17),j=5,s=0),dict(x=72,y=1.8,l=4,h=(0,1.4),m=(-26,20),a=-111,e=(26,24),r=0,p=(17,-17),j=8,s=3),
       dict(x=64,y=5,l=-8,h=(-3,1),m=(-14,-18),a=-150,e=(28,16),r=-6,p=(21,-21),j=12,s=-6),dict(x=80,y=8,l=19,h=(4,3),m=(36,2),a=16,e=(-14,26),r=-16,p=(29,-29),j=26,s=13),
       dict(x=78,y=7,l=14,h=(3,3),m=(32,14),a=30,e=(-12,28),r=-12,p=(25,-25),j=10,s=8),dict(x=62,y=1,l=-12,h=(-6,-3),m=(-30,8),a=-112,e=(24,8),r=16,p=(11,-21),j=22,s=-10),
       dict(x=68,y=15,l=9,h=(3,9),m=(-24,18),a=-114,e=(28,18),r=12,p=(20,-20),j=16,s=2),dict(x=70,y=0,l=0,h=(0,2),m=(-8,20),a=-95,e=(24,18),r=6,p=(12,-11),j=18,s=0)]
    P=pose(P,i); fim=queda(i); c=T(252,172,46); x,y,l,s=P['x'],P['y'],P['l'],P['s']; q=(x,82+y); o=(x+l*.8,52+y); hx,hy=o[0]+9+P['h'][0]+l*.2,o[1]-32+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); E=(o[0]+P['e'][0],o[1]+P['e'][1]); atk=i in(3,4)
    if fim==2: c.af=tomba(x,G,-86,50,-18)
    m=c.f([(o[0]-22,o[1]-13),(o[0]+12,o[1]-15),(q[0]+6,q[1]+12),(q[0]-3-s*.8,G-8),(q[0]-9-s,G-19),(q[0]-17-s*1.6,G-3),(q[0]-23-s,G-18),(q[0]-35-s*1.8,G-9),(q[0]-31-s,q[1]+6),(o[0]-27-s*.4,o[1]+8)],'san',-.6,13); [c.l([(o[0]-16+k*5,o[1]),(q[0]-24+k*8-s,q[1]+18)],1.7,'san',1,m) for k in range(3)]
    if atk: lapide(c,E[0]-10,E[1]+2,P['r'],1.5)
    s1=(o[0]-13,o[1]-7) if atk else (o[0]+14,o[1]-6); e=((s1[0]+E[0])/2,(s1[1]+E[1])/2+7); osso(c,s1,e,4,'oss',-1,1.8); osso(c,e,E,3.6,'oss',-.9,1.8)
    def perna(d,k):
        a_=(q[0]+(6 if k<0 else -6),q[1]+4); jo=(q[0]+d*.8+7,q[1]+(G-q[1])*.45); t=(q[0]+d,G-10); osso(c,a_,jo,5,'oss',k,1.8); osso(c,jo,t,4.4,'oss',k,1.8)
        c.f([(a_[0]-8,a_[1]-6),(a_[0]+8,a_[1]-6),(jo[0]+3,jo[1]-7),(jo[0]-6,jo[1]-6)],'plt',k-.2,5); c.f([(jo[0]-7,jo[1]-6),(jo[0]+4,jo[1]-9),(jo[0]+11,jo[1]-1),(jo[0]+4,jo[1]+7),(jo[0]-6,jo[1]+5)],'plt',k+.4,5); c.f([(t[0]-6,G-23),(t[0]+7,G-23),(t[0]+6,G-9),(t[0]+15,G-5),(t[0]+17,G),(t[0]-8,G),(t[0]-7,G-9)],'plt',k+.2,6); c.l([(t[0]-6,G-9),(t[0]+7,G-9)],1.4,'plt',0)
    perna(P['p'][0],-1.1); bacia(c,q); costelas(c,o,(q[0],q[1]-3),'oss',l,1.12); perna(P['p'][1],.1)
    c.flat(c.ell(o[0]-1,o[1]+4,4.4,5),'azu',1); c.flat(c.ell(o[0]-1,o[1]+4,2.6,3),'azu',3)       # alma acesa no peito
    c.f([(q[0]-15,q[1]-5),(q[0]+14,q[1]-5),(q[0]+18,q[1]+8),(q[0]+9,q[1]+5),(q[0]+4,q[1]+18),(q[0]-4,q[1]+6),(q[0]-13,q[1]+12),(q[0]-18,q[1]+6)],'plt',-.1,6); c.l([(q[0]-15,q[1]-4),(q[0]+14,q[1]-4)],4,'lea',2); c.e(q[0]+2,q[1]-4,4,3.6,'cob2',.7,3)
    c.f([(o[0]-20,o[1]-11),(o[0]-5,o[1]-15),(o[0]-7,o[1]+2),(o[0]-13,o[1]+11),(o[0]-19,o[1]+4)],'plt',.2,7); c.l([(o[0]-17,o[1]-2),(o[0]-12,o[1]+3),(o[0]-13,o[1]+8)],1.4,'plt',0)      # couraca quebrada
    # elmo com chifres e crina
    osso(c,(o[0]+3,o[1]-11),(hx-3,hy+8),5,'oss',-.4); u=giro(hx,hy,l*.4)
    c.f([u(8,-14),u(14,-13),u(28,-21),u(32,-36),u(22,-28),u(11,-24)],'bone',-.6,4)
    caveira(c,hx,hy,l*.4,P['j'],i,'oss','azu'); c.f([u(-8,-22),u(-16-s*.6,-36),u(-32-s,-34),u(-38-s*1.4,-14),(u(-30,0)[0]-s,u(-30,0)[1]),u(-26,-12),u(-17,-14)],'san',.4,7)
    m=c.f([u(-17,8),u(-19,-8),u(-11,-22),u(3,-26),u(15,-19),u(19,-8),u(9,-11),u(-1,-10),u(-7,-4),u(-9,10)],'plt',.4,10); c.f([u(5,-13),u(10,-13),u(11,3),u(8,6),u(5,2)],'plt',.8,2,False); c.l([u(-16,-7),u(0,-14),u(17,-11)],2.4,'cob2',3); c.l([u(-13,-15),u(-3,-21),u(8,-19)],1.4,'plt',5)
    c.f([u(-10,-16),u(-3,-20),u(-6,-31),u(-19,-41),u(-21,-29),u(-16,-23)],'bone',.5,5)
    if not atk:
        lapide(c,E[0]+7,E[1]+4,P['r'],1.62); c.e(E[0]-8,E[1],5,4.6,'plt',.3,3)
    s2=(o[0]-15,o[1]-6) if not atk else (o[0]+13,o[1]-6); e=((s2[0]+M[0])/2+(-9 if not atk else 0),(s2[1]+M[1])/2+(4 if i!=2 else 2)+(6 if atk else 0))
    malho(c,*M,P['a']); osso(c,s2,e,4.4,'oss',.2,1.8); osso(c,e,M,4.4,'oss',.3,1.8); c.limb(((e[0]+M[0])/2,(e[1]+M[1])/2),M,6.4,6,'plt',.3); c.e(*M,7,6.4,'plt',.7,5); [c.l([(M[0]+d,M[1]-3),(M[0]+d,M[1]+3)],1.3,'plt',1) for d in(-2.4,1)]
    for a,k in((-17,.4),(17,0)):
        z=c.e(o[0]+a,o[1]-(10 if a<0 else 7),13 if a<0 else 10.5,11 if a<0 else 9,'plt',k,9); c.l([(o[0]+a-12,o[1]-5),(o[0]+a,o[1]-1),(o[0]+a+12,o[1]-5)],2,'cob2',3,z); [c.f([(o[0]+a+t-3,o[1]-17),(o[0]+a+t+3,o[1]-17),(o[0]+a+t*1.5+(-2 if a<0 else 2),o[1]-29+abs(t)*.7)],'plt',.9,2,False) for t in(-7,0,7)]
    return c.out()

# ---------- escrivao de chifre: tudo indeferido ----------
def carimbao(c,x,y,a,luz=0):
    u=giro(x,y,a); c.l([u(-46,0),u(30,0)],5.4,'lea',2); c.l([u(-45,-1.6),u(29,-1.6)],1.5,'lea',4); c.e(*u(-47,0),5,5,'cob2',.6,4); [c.f([u(d,-4),u(d+4,-4),u(d+4,4),u(d,4)],'cob2',.5,2,False) for d in(-20,8)]
    c.f([u(26,-5),u(32,-11),u(40,-11),u(46,-6),u(46,6),u(40,11),u(32,11),u(26,5)],'pel',.5,9); m=c.f([u(45,-20),u(57,-21),u(57,21),u(45,20)],'pel',.7,5,False); c.l([u(48,-19),u(48,19)],1.6,'cob2',3,m); c.f([u(57,-20),u(63,-19),u(63,19),u(57,20)],'san',1,2,False); [c.l([u(61,d),u(61,d+4)],2,'san',5) for d in range(-16,16,8)]
    if luz>.3: [c.l([u(66+luz*2,-20+t*6.6),u(72+luz*(3 if t%2 else 6),-26+t*8.6)],2.4,'moc',4) for t in range(7)]
def rolo(c,x,y,a,k=1.0,n=0):
    u=giro(x,y,a,k); m=c.f([u(-9,-12),u(9,-12),u(8,12),u(-10,12)],'pap',.2,4,False); [c.l([u(-6,d),u(5-d%3,d)],1.1,'pap',0,m) for d in(-7,-3)]; c.l([u(-6,6),u(6,1)],3,'san',3,m); [c.e(*u(0,d),10*k,3*k,'pap',.4,2,math.radians(a)) for d in(-12,12)]
def escrivao(i):
    P=[dict(x=72,y=0,l=5,h=(0,0),m=(46,16),a=88,n=(-28,12),s=0,j=4,t=0),dict(x=72,y=1.8,l=5,h=(0,1.4),m=(46,17),a=88,n=(-28,10),s=4,j=7,t=0),
       dict(x=64,y=3,l=-9,h=(-3,1),m=(-4,-18),a=212,n=(26,8),s=-8,j=14,t=0),dict(x=82,y=8,l=20,h=(5,4),m=(36,6),a=26,n=(-32,-6),s=14,j=26,t=1),
       dict(x=80,y=7,l=15,h=(4,3),m=(32,12),a=32,n=(-30,2),s=9,j=12,t=.3),dict(x=62,y=0,l=-13,h=(-6,-3),m=(38,10),a=64,n=(-28,-8),s=-12,j=20,t=0),
       dict(x=68,y=16,l=9,h=(3,9),m=(42,10),a=74,n=(-22,20),s=2,j=16,t=0),dict(x=70,y=0,l=0,h=(0,2),m=(38,16),a=84,n=(-20,16),s=0,j=18,t=0)]
    P=pose(P,i); fim=queda(i); c=T(256,164,39,.95); x,y,l,s=P['x'],P['y'],P['l'],P['s']; q=(x,82+y); o=(x+l*.8,50+y); hx,hy=o[0]+12+P['h'][0]+l*.2,o[1]-28+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    if fim==2: c.af=tomba(x,G,-86,48,-18)
    if i==2: carimbao(c,*M,P['a'])
    if fim<2: [rolo(c,x+a+s*.4*(1 if k%2 else -1),o[1]+b-s*.5*(1 if k%2 else -1),r_+s,.8) for k,(a,b,r_) in enumerate(((-52,-22,-20),(-38,-46,14),(-56,12,24)))]
    c.l(curva4([(q[0]-13,q[1]+10),(q[0]-32,q[1]+20),(q[0]-42-s*.6,q[1]+30),(q[0]-50-s,q[1]+18)]),3.4,'pel',2); z=(q[0]-50-s,q[1]+18); c.f([(z[0]-6,z[1]+3),(z[0]-3,z[1]-14),(z[0]+7,z[1]-1),(z[0]+1,z[1]+4)],'san',.5,3)
    s1=(o[0]-16,o[1]-5); e=((s1[0]+N[0])/2-5,(s1[1]+N[1])/2+8); c.limb(s1,e,11,9,'rob',-.9); c.f([(e[0]-6,e[1]-7),(N[0]-1,N[1]-7),(N[0]-3,N[1]+8),(e[0]-3-s*.2,e[1]+19),(e[0]-9,e[1]+8)],'rob',-.8,6); dedos(c,N,(150 if i!=2 else 10),'pel',-.4,1.15)
    if fim<2 and i!=2: u=giro(N[0]-6,N[1]-11,-8+s*.5); c.f([u(-16,-10),u(12,-12),u(14,9),u(-14,11)],'san',.2,4,False); c.l([u(-13,9),u(13,7)],3,'pap',4); c.f([u(-7,-5),u(5,-6),u(6,2),u(-6,3)],'cob2',.6,2,False)
    for d,k in((15,-1),(-13,0)): d+=s*.6*(1 if d>0 else -1.2); c.f([(q[0]+d-10,G),(q[0]+d-8,G-13),(q[0]+d+7,G-13),(q[0]+d+14,G)],'coal',1.2+k*.5,5); c.l([(q[0]+d+5,G-9),(q[0]+d+6,G)],1.7,'coal',0)
    m=c.f([(o[0]-24,o[1]-9),(o[0]-7,o[1]-18),(o[0]+13,o[1]-17),(o[0]+23,o[1]-6),(o[0]+20,o[1]+12),(q[0]+18,q[1]-4),(q[0]+25-s*.2,q[1]+20),(q[0]+27+s*.2,G-7),(q[0]+12,G-3),(q[0]-3-s*.4,G-6),(q[0]-15-s*.7,G-2),(q[0]-33-s*1.1,G-7),(q[0]-24-s*.5,q[1]+16),(q[0]-18,q[1]-4),(o[0]-24,o[1]+10)],'rob',.2,19)
    for a,b in((-11,-23),(-5,-9),(14,20)): c.l([(q[0]+a,q[1]+4),(q[0]+b-s*.5,G-10)],2,'rob',1,m); c.l([(q[0]+a+2.4,q[1]+6),(q[0]+b+3-s*.5,G-12)],1.3,'rob',4,m)
    c.l([(q[0]-31-s*1.1,G-10),(q[0]-15-s*.7,G-6),(q[0]-3-s*.4,G-10),(q[0]+12,G-7),(q[0]+26+s*.2,G-10)],3,'cob2',3,m)
    # estola de juiz com carimbos
    v=c.f([(o[0]-6,o[1]-17),(o[0]+14,o[1]-17),(q[0]+13,q[1]+2),(q[0]+13-s*.2,q[1]+29),(q[0]+4-s*.3,q[1]+23),(q[0]-5-s*.3,q[1]+30),(q[0]-3,q[1]+2)],'san',.2,8); c.l([(o[0]-6,o[1]-16),(q[0]-3,q[1]+2),(q[0]-5-s*.3,q[1]+29)],2,'cob2',4,v); c.l([(o[0]+14,o[1]-16),(q[0]+13,q[1]+2),(q[0]+13-s*.2,q[1]+28)],2,'cob2',3,v)
    for z in(12,20): c.l([(q[0]+1-s*.2,q[1]+z-3),(q[0]+8-s*.2,q[1]+z+3)],2.2,'pap',4,v); c.l([(q[0]+8-s*.2,q[1]+z-3),(q[0]+1-s*.2,q[1]+z+3)],2.2,'pap',4,v)
    c.l([(q[0]-18,q[1]-3),(q[0]+18,q[1]-4)],5,'lea',2); c.e(q[0]+5,q[1]-3.4,5,4.6,'cob2',.8,4); c.e(q[0]+5,q[1]-3.4,2.4,2.2,'san',1,1); corrente(c,curva4([(q[0]-15,q[1]),(q[0]-9,q[1]+11),(q[0]-1,q[1]+2)])); c.f([(q[0]-19,q[1]+4),(q[0]-11,q[1]+4),(q[0]-9,q[1]+15),(q[0]-21,q[1]+15)],'uni',.6,4); c.l([(q[0]-18,q[1]+3),(q[0]-12,q[1]+3)],3,'cob2',4)
    # gola de pele e cabeca de touro
    for k in range(9): a=-22+k*5.4; c.f([(o[0]+a-4,o[1]-13-6*math.sin(k/8*3.14)),(o[0]+a+4,o[1]-13-6*math.sin(k/8*3.14)),(o[0]+a+(k-4)*.7,o[1]-1-3*math.sin(k/8*3.14))],'cza',.6 if k%2 else .1,3)
    u=giro(hx,hy,l*.4); w=giro(*u(3,9),l*.4+P['j'])
    c.f([u(5,-13),u(13,-15),u(30,-14),u(42,-28),u(41,-46),u(52,-26),u(39,-6),u(22,-4),u(10,-6)],'bone',-.6,6)
    c.flat(c.poly([u(2,8),u(25,10),w(22,3),w(4,4)],False),'coal',0); c.f([w(-6,-3),w(4,4),w(15,4),w(23,1),w(24,8),w(13,13),w(2,10)],'pel',-.2,5); [c.f([w(d-1.8,4),w(d+1.8,4),w(d,-1.4)],'bone',.8,1,False) for d in(9,14,19)]
    c.f([w(4,10),w(17,11),w(14,22),w(11,36-s*.2),w(7,23)],'san',.4,5); [c.l([w(5,z),w(15,z)],2.4,'cob2',4) for z in(18,)]; c.e(*w(11,35),2.4,2.4,'cob2',.8,2)
    c.f([u(-13,-3),u(-29,-5+s*.2),u(-28,5),u(-12,6)],'pel',-.1,4)
    f=c.f([u(-14,-7),u(-5,-16),u(8,-14),u(17,-4),u(27,-1),u(30,8),u(24,13),u(10,11),u(-4,12),u(-13,6)],'pel',.6,12); c.f([u(16,-1),u(26,-1),u(31,7),u(25,13),u(15,11)],'cza',.6,6); c.flat(c.ell(*u(26,5),2.2,1.7),'coal',0); c.flat(c.ell(*u(20,4.6),1.6,1.3),'coal',0)
    # monoculos em brasa
    for a,z in((4,5.4),(14,4.2)):
        c.flat(c.ell(*u(a,-3),z,z*.94),'cob2',4); c.flat(c.ell(*u(a,-3),z-1.5,z*.94-1.5),'coal',0)
        if i==5: xis(c,*u(a,-3),2.2,'moc',5)
        else: c.flat(c.ell(*u(a,-3),z-2,z-2.4),'brs',3); c.flat(c.ell(*u(a+.4,-3),1.3,1.2),'brs',5)
    c.l([u(-4,-10),u(8,-8)],3,'pel',1); c.l(curva4([u(-1,0),u(-6,8),(o[0]-6,o[1]-8),(o[0]-3,o[1]+4)]),1.3,'cob2',4)
    c.f([u(-12,-11),u(-7,-25),u(-1,-18),u(5,-29),u(8,-18),u(16,-20),u(12,-9),u(2,-13)],'san',.5,5)
    c.f([u(-10,-9),u(-2,-15),u(-12,-20),u(-22,-34),u(-18,-52),u(-32,-37),u(-28,-17),u(-18,-9)],'bone',.5,7); c.l([u(-11,-9),u(-3,-16)],3,'cob2',4); [c.l([u(a,b),u(a+6,b-4)],1.4,'bone',1) for a,b in((-22,-15),(-28,-24),(-29,-34))]
    if i!=2: carimbao(c,*M,P['a'],P['t'])
    s2=(o[0]+17,o[1]-5) if i!=2 else (o[0]+4,o[1]-10); e=((s2[0]+M[0])/2+(3 if i!=2 else 4),(s2[1]+M[1])/2+(11 if i!=2 else 6)); c.limb(s2,e,11.5,9.4,'rob',.4); d=giro(*M,math.degrees(math.atan2(M[1]-e[1],M[0]-e[0]))); c.f([(e[0]-7,e[1]-7),d(-3,-8),d(-3,9),((e[0]+M[0])/2-s*.3,(e[1]+M[1])/2+21),(e[0]-5-s*.2,e[1]+17),(e[0]-8,e[1]+6)],'rob',.6,8); c.l([d(-3,-8),d(-3,9)],3,'cob2',4); dedos(c,M,P['a']+90,'pel',.7,1.3,False)
    return c.out()

# ---------- carcereiro das almas (elite): carrasco colossal ----------
def jaula(c,x,y,a,s=0,k=1.0):
    u=giro(x,y,a,k); c.f([u(-17,-14),u(0,-27),u(17,-14)],'plt',.1,6,False); c.e(*u(0,-28),4,4,'plt',.7,3); c.flat(c.poly([u(-16,-14),u(16,-14),u(16,20),u(-16,20)],False),'azu',0)
    for d,e,z in((-7,10,7.4),(7,3,6.6),(-6,-6,5.6)):
        p=u(d+s*.3,e); c.flat(c.ell(*p,z*k,z*1.15*k),'azu',2); c.flat(c.ell(*p,z*.72*k,z*.82*k),'azu',4); [c.flat(c.ell(p[0]+t*k,p[1]-1.4*k,1.3*k,1.9*k),'azu',0) for t in(-2.2,2.2)]; c.flat(c.ell(p[0],p[1]+2.8*k,1.5*k,2*k),'azu',0)
    for d in(-16,-8,0,8,16): c.l([u(d,-14),u(d,20)],2.6*k,'plt',2 if d else 3)
    c.f([u(-20,18),u(20,18),u(18,26),u(-18,26)],'plt',.3,4,False); c.l([u(-18,-14),u(18,-14)],3.6*k,'plt',4); [c.f([u(d-2.6,25),u(d+2.6,25),u(d,34)],'plt',.6,2,False) for d in(-13,0,13)]; c.e(*u(3,3),3.4*k,4*k,'cob2',.6,2); c.px(*u(3,4),'coal',0)
def machado(c,x,y,a):
    u=giro(x,y,a); c.l([u(-40,0),u(66,0)],6.4,'lea',1); c.l([u(-39,-2),u(65,-2)],1.6,'lea',4); [c.l([u(d,-3.4),u(d+4,3.4)],2.6,'pel',4) for d in range(-14,14,6)]; c.f([u(-46,-5),u(-38,-4),u(-38,4),u(-46,5),u(-52,0)],'plt',.5,3)
    m=c.f([u(40,3),u(44,13),u(28,31),u(48,37),u(68,30),u(78,14),u(66,12),u(62,3)],'plt',.35,9,False); c.l([u(29,31),u(48,36),u(67,29),u(76,15)],3,'plt',5,m); c.l([u(46,14),u(50,24)],1.5,'plt',1,m); c.l([u(58,12),u(56,20),u(60,25)],1.5,'plt',1,m); c.flat(c.poly([u(34,31),u(42,25),u(47,31),u(53,26),u(58,36),u(46,38)])&m,'san',3)
    c.f([u(44,-3),u(47,-10),u(40,-24),u(60,-14),u(62,-3)],'plt',.5,5,False); c.f([u(38,-5),u(68,-5),u(68,5),u(38,5)],'plt',-.2,4,False); c.f([u(68,-4),u(84,0),u(68,4)],'plt',.7,2,False)
def carcereiro(i):
    P=[dict(x=84,y=0,l=6,h=(0,0),m=(36,24),a=-72,g=(-42,40),s=0,p=(22,-22)),dict(x=84,y=2,l=6,h=(0,1.6),m=(36,27),a=-71,g=(-42,42),s=4,p=(22,-22)),
       dict(x=76,y=6,l=-10,h=(-3,2),m=(-4,-26),a=-152,g=(-38,36),s=-8,p=(27,-26)),dict(x=88,y=9,l=22,h=(5,5),m=(38,6),a=22,g=(-54,20),s=14,p=(34,-34)),
       dict(x=86,y=9,l=17,h=(4,5),m=(35,16),a=30,g=(-48,32),s=8,p=(30,-31)),dict(x=74,y=0,l=-14,h=(-7,-3),m=(36,18),a=-74,g=(-38,26),s=-13,p=(15,-26)),
       dict(x=80,y=17,l=11,h=(4,10),m=(34,24),a=-62,g=(-38,30),s=2,p=(25,-24)),dict(x=80,y=0,l=0,h=(0,2),m=(28,26),a=-84,g=(-34,30),s=0,p=(15,-14))]
    P=pose(P,i); fim=queda(i); c=T(296,188,52,1.02); x,y,l,s=P['x'],P['y'],P['l'],P['s']; q=(x,80+y); o=(x+l*.8,42+y); hx,hy=o[0]+9+P['h'][0]+l*.25,o[1]-40+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); g=(o[0]+P['g'][0],min(G-34,o[1]+P['g'][1])); tp=(g[0]+3,g[1]-40)
    if fim==2: c.af=tomba(x,G,-84,62,-24)
    m=c.f([(o[0]-30,o[1]-14),(o[0]+14,o[1]-18),(q[0]+18,q[1]+10),(q[0]+10-s*.5,G-14),(q[0]-3-s,G-6),(q[0]-10-s,G-19),(q[0]-22-s*1.4,G-3),(q[0]-28-s,G-18),(q[0]-42-s*1.6,G-8),(q[0]-36-s,q[1]+4),(o[0]-37,o[1]+10)],'cpz',.3,15); [c.l([(o[0]-24+k*9,o[1]),(q[0]-30+k*11-s,G-24)],2,'cpz',1,m) for k in range(4)]
    if i==2: machado(c,*M,P['a'])
    def perna(d,k):
        a_=(q[0]+(9 if k<0 else -9),q[1]+5); jo=(q[0]+d+5,q[1]+20); t=(q[0]+d,G-9); c.limb(a_,jo,16,12.5,'cpz',k+.9); c.limb(jo,t,12,9.4,'cpz',k+.9)
        c.e(jo[0]+3,jo[1]-1,10,9,'plt',k*.7,7); c.f([(jo[0]+1,jo[1]-3),(jo[0]+9,jo[1]-3),(jo[0]+17,jo[1]-10)],'plt',k+.8,2,False); v=c.f([(t[0]-11,G),(t[0]-10,G-17),(t[0]+9,G-18),(t[0]+20,G-7),(t[0]+21,G)],'plt',k*.7+.1,8); c.l([(t[0]-10,G-9),(t[0]+15,G-10)],1.8,'plt',0,v); [c.f([(t[0]+z,G-6),(t[0]+z+5,G-6),(t[0]+z+7,G+.4)],'plt',k+1,1,False) for z in(7,14)]
    perna(P['p'][0],-1); perna(P['p'][1],0)
    m=c.f([(q[0]-18,q[1]+6),(q[0]-21,q[1]-10),(o[0]-34,o[1]+3),(o[0]-31,o[1]-14),(o[0]-10,o[1]-24),(o[0]+17,o[1]-21),(o[0]+30,o[1]-7),(o[0]+26,o[1]+14),(q[0]+19,q[1]-10),(q[0]+18,q[1]+6)],'cza',.2,23)
    c.l([(o[0]+9,o[1]-12),(o[0]+9,o[1]+14),(q[0]+5,q[1]-3)],2,'cza',1,m); c.l([(o[0]-9,o[1]+12),(o[0]+8,o[1]+16),(o[0]+25,o[1]+8)],2.6,'cza',1,m); [c.l([(q[0]-9,q[1]-17+k*7),(q[0]+16,q[1]-19+k*7)],1.7,'cza',1,m) for k in range(3)]
    for a in(((-22,2),(-9,14)),((-23,9),(-14,17)),((16,-8),(22,2))): c.l([(o[0]+a[0][0],o[1]+a[0][1]),(o[0]+a[1][0],o[1]+a[1][1])],1.8,'san',3,m); 
    for p in([(o[0]-26,o[1]-12),(o[0]-6,o[1]+12),(o[0]+6,o[1]+22),(q[0]+17,q[1]-7)],[(o[0]+22,o[1]-12),(o[0]+9,o[1]+10),(q[0]-6,q[1]-12),(q[0]-18,q[1]-4)]): z=curva4(p); [c.e(*z[k],4.2 if n%2 else 2.8,3 if n%2 else 4,'plt',.5,2) for n,k in enumerate(range(0,len(z),2))]; [c.flat(c.ell(*z[k],1.8,1),'coal',0) for n,k in enumerate(range(0,len(z),2)) if n%2]
    c.e(o[0]+5,o[1]+15,7,7,'cob2',.5,4); c.e(o[0]+5,o[1]+15,3.6,3.6,'azu',.8,2)
    c.f([(q[0]-21,q[1]-3),(q[0]+20,q[1]-4),(q[0]+23,q[1]+14),(q[0]+13,q[1]+11),(q[0]+8-s*.3,q[1]+31),(q[0]-1-s*.3,q[1]+18),(q[0]-9-s*.5,q[1]+29),(q[0]-15,q[1]+12),(q[0]-24,q[1]+15)],'pel',-.2,8); c.l([(q[0]-21,q[1]-2),(q[0]+20,q[1]-3)],7,'lea',2); [c.e(q[0]+d,q[1]-2.4,2,2,'plt',1,1) for d in(-17,-10,14)]; caveira(c,q[0]+1,q[1]-1,0,4,0,'oss','azu',.52)
    u=giro(q[0]+18,q[1]+3,-s*.8); [c.e(*u(math.cos(t*.7)*7,8+math.sin(t*.7)*7),2,2,'cob2',.6,2) for t in range(9)]; [(c.l([u(d,14),u(d*2,32)],3,'cob2',3 if d else 5),c.l([u(d*2-.4,29),u(d*2+4,29)],2.4,'cob2',4)) for d in(-3.4,0,3.4)]
    # braco da jaula
    s1=(o[0]-26,o[1]-6); e=((s1[0]+tp[0])/2-8,(s1[1]+tp[1])/2+8); z=curva4([(tp[0]+2,tp[1]-4),(tp[0]+1,tp[1]+2),(g[0]+1,g[1]-33),(g[0],g[1]-28)]); [c.e(*z[k],3.4 if n%2 else 2.2,3.4,'plt',.5,2) for n,k in enumerate(range(0,len(z),3))]
    jaula(c,*g,-s*.7,s); c.limb(s1,e,12,10,'cza',-.4); c.limb(e,tp,10,7.6,'cza',-.2); c.limb(((e[0]+tp[0])/2,(e[1]+tp[1])/2),tp,9.4,8.4,'plt',-.1); c.e(*tp,8,7.4,'lea',.8,5)
    # capuz de carrasco
    c.f([(o[0]-19,o[1]-12),(hx-15,hy+8),(hx+14,hy+13),(o[0]+24,o[1]-9),(o[0]+14,o[1]-1),(o[0]+4,o[1]+4),(o[0]-9,o[1]-2)],'cpz',.7,9); u=giro(hx,hy,l*.4)
    c.f([u(-17,15),u(-19,-3),u(-15,-17),u(-18-s*.5,-33),u(-31-s,-43),u(-10,-39),u(5,-28),u(15,-14),u(19,2),u(15,15),u(6,24),u(-5,22)],'cpz',.9,14); [c.l([u(a,b),u(d,e_)],1.6,'cpz',1) for a,b,d,e_ in((-13,-14,-15,8),(-12,-30,-6,-17),(0,-26,-4,-16))]
    c.f([u(-5,-9),u(9,-11),u(17,-1),u(15,11),u(6,16),u(-5,9)],'coal',-1,5); [c.l([u(-3+k*4.4,7),u(-3+k*4.4,14)],2,'plt',3) for k in range(5)]; c.l([u(-5,10),u(14,11)],1.8,'plt',2)
    for a,z in((2,1),(11,-1)):
        if i==5: xis(c,*u(a,0),2.8,'azu',4)
        else: c.flat(c.poly([u(a-4.6,-3.4 if z>0 else -.6),u(a+3.8,-.4 if z>0 else -3.6),u(a+3,3.4),u(a-3.4,3.4)],False),'azu',2); c.flat(c.ell(*u(a,.8),2.4,1.8),'azu',5)
    if fim<2 and i!=5: fogo(c,*u(1,-2),11,2.6,-5+s*.3,'azu')
    # braco do machado e ombreiras com espinhos
    if i!=2: machado(c,*M,P['a'])
    s2=(o[0]+24,o[1]-6) if i!=2 else (o[0]+4,o[1]-13); e=((s2[0]+M[0])/2+(6 if i!=2 else 8),(s2[1]+M[1])/2+(11 if i!=2 else 5)); c.limb(s2,e,13.5,11,'cza',.4); c.limb(e,M,11,8.4,'cza',.6); d=giro(*M,math.degrees(math.atan2(M[1]-e[1],M[0]-e[0]))); c.f([d(-17,-10),d(-3,-9),d(-3,9),d(-17,10)],'plt',.4,7,False); c.l([d(-13,-9),d(-13,9)],1.8,'cob2',3); c.e(*M,9,8.4,'lea',.9,6); [c.l([(M[0]-3,M[1]+z),(M[0]+4,M[1]+z)],1.8,'lea',4) for z in(-4,0,4)]
    for a,k in((-29,.2),(28,.5)):
        z=c.e(o[0]+a,o[1]-(12 if a<0 else 8),16 if a<0 else 13,13 if a<0 else 11,'plt',k,11); c.l([(o[0]+a-15,o[1]-6),(o[0]+a,o[1]-1),(o[0]+a+15,o[1]-6)],2.6,'cob2',3,z); [c.f([(o[0]+a+t-4,o[1]-20),(o[0]+a+t+4,o[1]-20),(o[0]+a+t*1.6+(-4 if a<0 else 4),o[1]-38+abs(t)*.8)],'bone',.7,3,False) for t in(-9,0,9)]
    return c.out()

NOVOS={'alma_na_fila':alma,'vela_penada':vela,'guarda_da_cripta':guarda,'escrivao_de_chifre':escrivao,'carcereiro_das_almas':carcereiro}
TEMPOS={'alma_na_fila':tempos(1.1),'vela_penada':tempos(1.4,(0,0,2,.5)),'guarda_da_cripta':tempos(1.6,(0,0,2,.4)),'escrivao_de_chifre':tempos(1.5,(0,0,2,.15)),'carcereiro_das_almas':tempos(1.5,(0,0,2,.15))}
def um(t):
    n,k=t; q=TEMPOS[n][k]; r=NOVOS[n](q); return corta_chao(r,r.height-4) if queda(q) else r
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); tarefas=[(n,k) for n in NOVOS for k in range(12)]
    with ProcessPoolExecutor(6) as e: prontos=dict(zip(tarefas,e.map(um,tarefas)))
    for n in NOVOS:
        w,h=prontos[n,0].size; b=Image.new('RGBA',(w*12,h)); [b.paste(prontos[n,k],(k*w,0)) for k in range(12)]; b.save(f'{saida}/{n}.png')
