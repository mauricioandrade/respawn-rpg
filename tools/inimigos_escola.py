"""Inimigos da regiao 2 (escola): Repetente, Inspetor de Osso, Mumia da Enfermaria e Carnical da Cantina.
192x144 por quadro, 12 quadros (ver tools/quadros.py), pe a 4 px da borda de baixo.
Uso: python3 tools/inimigos_escola.py [pasta de saida]"""
import os,sys
from mitologicos import *
R.update({
 'oss':hexs('1e1420 4a3638 846a58 bca582 e6d6ac fff8dc'),
 'osv':hexs('1c0a18 48202c 80443c b8785a e0b48a fbe8c4'),
 'uni':hexs('0a0e22 162040 263666 405694 6484c0 9cb8e4'),
 'cas':hexs('08080f 14141f 242438 3a3c58 5a5f80 8c94b4'),
 'moc':hexs('200a12 4c1820 842c24 bc4e2c e67e3e fcb668'),
 'lap':hexs('4a200e 8c4a14 cc7e1c f0b034 fcdc6c fff4b8'),
 'fai':hexs('241a24 54443e 8c7858 c0aa78 e4d4a0 fcf4d0'),
 'fan3':hexs('0a2c4c 1c6a9c 3cb4dc 90ecf4 e4ffff ffffff'),
 'zum':hexs('0e1a20 22383c 3c5a50 5e8064 8cac80 c4d8a8'),
 'jal':hexs('24243a 54587a 8c92ac c0c6d4 e8ecf0 ffffff'),
 'gos':hexs('10301c 226c2c 4cac34 98dc4c dcfa8c ffffe0'),
})
W3,H3,G3=192,144,123       # G3 em coordenadas do desenho; na folha o pe fica em 139
def Tela():
    c=S(W3,H3); c.g=(14,16,1); return c
def osso(c,a,b,w,r='oss',q=0,n=1.5):
    c.limb(a,b,w,w,r,q); 
    for p in(a,b): c.e(p[0],p[1],w*.5*n+.6,w*.5*n+.4,r,q+.4,3)
def costelas(c,o,q,r='oss',l=0,w=1.0):
    """gaiola: fundo escuro, espinha, costelas e esterno; o = peito, q = bacia"""
    x,y=o; c.f([(x-13*w,y-9),(x+13*w,y-9),(x+15*w,y+4),(x+9*w,y+17),(x-8*w,y+17),(x-14*w,y+5)],'coal',-1,10)
    c.l([(x-3,y-10),(x-4+l*.2,y+10),q],4.4,r,1); 
    for k in range(6):
        t=k/5; p=(x-3+(q[0]-x+3)*(.25+t*.7)*.9,y+6+(q[1]-y-6)*t); c.e(p[0]-.5,p[1]+4,3,2,r,.1,2)
    for k in range(4):
        yy=y-7+k*5.6; ww=(13.5,15,14,10.5)[k]*w; a=curva4([(x-2,yy),(x+ww*.65,yy-1.6),(x+ww,yy+2),(x+ww*.45,yy+5.4)]); b=curva4([(x-3,yy),(x-ww*.7,yy-1.4),(x-ww,yy+2.4),(x-ww*.6,yy+5.6)])
        c.l(b,2.9,r,2); c.l([(u,v-.7) for u,v in b],1.1,r,3); c.l(a,3.1,r,3); c.l([(u,v-.8) for u,v in a[:len(a)*2//3]],1.2,r,5)
def bacia(c,q,r='oss'):
    x,y=q; c.f([(x-12,y-5),(x-4,y-2),(x+5,y-2),(x+12,y-5),(x+11,y+3),(x+4,y+8),(x-3,y+8),(x-11,y+3)],r,-.2,5); c.flat(c.ell(x-5,y+2,2,2),'coal',0); c.flat(c.ell(x+6,y+2,2,2),'coal',0)
def caveira(c,x,y,a,j,i,r='oss',olho='fan3',k=1.0):
    """3/4 para a direita; j = queixo aberto"""
    u=giro(x,y,a,k); v=giro(*u(-3,8),a+j,k)
    c.flat(c.poly([u(-4,6),u(14,7),v(17,7),v(2,7)],False),'coal',0)
    c.f([v(-3,-2),v(1,4),v(9,5),v(17,3),v(18,9),v(11,13),v(2,11),v(-4,4)],r,.2,5)
    for d in(5,9,13,16.4): c.f([v(d-1.7,5),v(d+1.7,5),v(d+1.2,.6),v(d-1.2,.6)],'oss',.9,1.5,False)
    m=c.f([u(-14,-3),u(-12,-13),u(-2,-18.5),u(9,-16),u(15,-7),u(16,1),u(18,7),u(11,9),u(3,8),u(-3,9),u(-10,5)],r,.8,14)
    c.sh([u(-13,1),u(-6,3),u(2,8),u(-3,10),u(-11,6)],-1,m)
    for d in(5,9,13,16.6): c.f([u(d-1.8,7),u(d+1.8,6.6),u(d+1.2,11.6),u(d-1.2,11.8)],'oss',1.1,1.5,False)
    for d,z in((2.4,4.7),(12,3.7)):
        c.flat(c.poly([u(d-z,-4.4),u(d+z*.7,-5),u(d+z,.6),u(d,2.6),u(d-z*.9,1)]),'coal',0)
        if i==5: xis(c,*u(d,-1.2),2.2,r,4)
        else: c.flat(c.ell(*u(d+.6,-.8),2.3*k,2*k),olho,2); c.flat(c.ell(*u(d+.9,-.7),1.2*k,1.1*k),olho,4)
    c.l([u(-3,-6.6),u(6,-3.6)],1.8,r,2); c.l([u(9,-3.8),u(16,-6)],1.6,r,2)      # testa brava
    c.flat(c.poly([u(7.6,2),u(9.6,2),u(10.4,5.4),u(7.2,5.4)],False),'coal',0)
    c.l([u(-7,-14),u(-4,-9),u(-7,-6),u(-5,-3)],1.1,r,1,m)
    return u,v
def dedos(c,p,a,r='oss',q=.4,k=1.0,aberta=True):
    u=giro(*p,a,k); c.e(*p,4.4*k,4*k,r,q,3)
    for d in(-4,-1.3,1.4,4):
        if aberta: c.l([u(2,d*.7),u(7,d*1.4),u(12,d*1.2)],2.2,r,3); c.l([u(10,d*1.3),u(13.4,d*1.1)],1.3,r,5)
        else: c.l([u(-2.6,d),u(3.6,d)],2.2,r,3); c.px(*u(3,d),r,5)
def fogo_frio(c,x,y,h,w,s,r='fan3'):
    for k,(f,n) in enumerate(((1,1),(.6,3))): c.flat(c.poly([(x-w*f,y),(x-w*.7*f+s*.4,y-h*.5*f),(x+s,y-h*f),(x+w*.6*f+s*.4,y-h*.45*f),(x+w*f,y)]),r,n)

# ---------- repetente: trezentos anos na mesma serie ----------
def lapis(c,x,y,a,k=1.0):
    u=giro(x,y,a,k); c.f([u(-34,-4.6),u(30,-4.6),u(30,4.6),u(-34,4.6)],'lap',.2,5,False); c.l([u(-33,-1.6),u(29,-1.6)],1.1,'lap',5); c.l([u(-33,2),u(29,2)],1.1,'lap',1)
    for d in(-20,-8,7,17): c.l([u(d,-4),u(d+2.6,-1),u(d+1,1.6)],1.2,'lap',0)       # mordidas
    c.f([u(29,-5),u(45,-1.8),u(45,1.8),u(29,5),u(32,2),u(29.6,0),u(32,-2)],'cour',.8,3,False); c.f([u(42,-2.4),u(53,0),u(42,2.4)],'coal',1.4,2,False); c.l([u(44,-1),u(50,-.2)],1,'coal',4)
    c.f([u(-39,-5),u(-33,-5),u(-33,5),u(-39,5)],'aco2' if 'aco2' in R else 'st',.5,3,False); c.f([u(-46,-4.6),u(-39,-5),u(-39,5),u(-46,4.2)],'ros',.3,4)
def repetente(i):
    P=[dict(x=66,y=0,l=5,h=(0,0),j=6,m=(27,18),a=-56,n=(-17,19),p=(16,-17),r=0),dict(x=66,y=1.6,l=5,h=(0,1.4),j=9,m=(27,20),a=-55,n=(-17,21),p=(16,-17),r=3),
       dict(x=58,y=5,l=-3,h=(-2,2),j=14,m=(-10,4),a=-6,n=(-24,6),p=(19,-19),r=-6),dict(x=72,y=8,l=17,h=(4,2),j=28,m=(35,8),a=6,n=(-18,-6),p=(28,-28),r=9),
       dict(x=70,y=7,l=12,h=(3,3),j=12,m=(30,14),a=-14,n=(-18,8),p=(24,-24),r=5),dict(x=58,y=1,l=-9,h=(-6,-3),j=24,m=(24,16),a=-70,n=(-20,-4),p=(12,-19),r=-7),
       dict(x=60,y=12,l=8,h=(3,10),j=20,m=(25,14),a=-60,n=(-16,20),p=(18,-20),r=2),dict(x=66,y=0,l=0,h=(-1,2),j=22,m=(25,20),a=-66,n=(-20,18),p=(11,-9),r=0)]
    P=pose(P,i); fim=queda(i); c=Tela(); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,82+y); o=(x+l,54+y); hx,hy=o[0]+13+P['h'][0]+l*.2,o[1]-25+P['h'][1]
    if fim==2: c.af=tomba(x,G3,-86,46,-15)
    M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    # mochila estourando de prova
    b=(o[0]-21,o[1]+6)
    for a_,d,e_ in((-30,-6,-21),(-8,3,-24),(16,10,-20),(-52,-13,-13)): u=giro(b[0]+d,b[1]+e_,a_+r*.6); c.f([u(-6,-8),u(6,-8),u(6,9),u(-6,9)],'pap',.1,3,False); c.l([u(-3,-4),u(3,-4)],1.2,'crm',3); c.l([u(-3,0),u(3,0)],1,'pap',1)
    m=c.f([(b[0]-13,b[1]-15),(b[0]+7,b[1]-17),(b[0]+12,b[1]+4),(b[0]+9,b[1]+19),(b[0]-9,b[1]+20),(b[0]-16,b[1]+7)],'moc',.1,12); c.l([(b[0]-14,b[1]-4),(b[0]+9,b[1]-5)],1.6,'moc',0,m); c.f([(b[0]-13,b[1]+3),(b[0]+1,b[1]+3),(b[0]+1,b[1]+15),(b[0]-11,b[1]+15)],'moc',.6,5); c.l([(b[0]-8,b[1]+9),(b[0]-3,b[1]+9)],1.6,'lat2',4)
    # braco de tras
    s=(o[0]-10,o[1]-7); e=((s[0]+N[0])/2-7,(s[1]+N[1])/2+3); osso(c,s,e,3.6,'oss',-1.2,1.8); osso(c,e,N,3.4,'oss',-1.1,1.8); dedos(c,N,70+r,'oss',-.8,.95)
    # pernas: osso, bermuda rasgada, tenis
    def perna(d,k):
        a_=(q[0]+(5 if k<0 else -5),q[1]+4); jo=(q[0]+d*.75+7,q[1]+(G3-q[1])*.48); t=(q[0]+d,G3-9); osso(c,jo,t,4,'oss',k,1.9); osso(c,a_,jo,5,'oss',k,1.8)
        c.f([(a_[0]-8,a_[1]-5),(a_[0]+8,a_[1]-5),(jo[0]+7,jo[1]-7),(jo[0]+5,jo[1]-1),(jo[0]+1,jo[1]-6),(jo[0]-3,jo[1]+1),(jo[0]-8,jo[1]-7)],'uni',k,6)
        c.f([(t[0]-7,G3),(t[0]-7,G3-9),(t[0]+3,G3-10),(t[0]+13,G3-5),(t[0]+14,G3)],'moc',k+.5,5); c.l([(t[0]-6,G3-1),(t[0]+13,G3-1)],2,'pap',3 if k>0 else 1); c.l([(t[0],G3-8),(t[0]+4,G3-6)],1.2,'pap',3)
    perna(P['p'][0],-1.1)
    bacia(c,q); costelas(c,o,(q[0],q[1]-3),'oss',l)
    perna(P['p'][1],.2)
    # camisa em farrapos e gravata
    m=c.f([(o[0]-14,o[1]-12),(o[0]-5,o[1]-13),(o[0]-7,o[1]+3),(o[0]-5,o[1]+17),(o[0]-9,o[1]+13),(o[0]-12,o[1]+23+r*.2),(o[0]-15,o[1]+13),(o[0]-19,o[1]+18),(o[0]-17,o[1]+2)],'uni',.2,6)
    c.f([(o[0]+8,o[1]-12),(o[0]+14,o[1]-10),(o[0]+17,o[1]+2),(o[0]+14,o[1]+5),(o[0]+14,o[1]+12),(o[0]+11,o[1]+5)],'uni',-.2,4)
    c.l([(o[0]-6,o[1]-12),(o[0]+1,o[1]-8),(o[0]+9,o[1]-12)],3,'uni',3); g=(o[0]+2,o[1]-8); c.f([(g[0]-2.5,g[1]),(g[0]+3,g[1]),(g[0]+4-r*.4,g[1]+13),(g[0]+1-r*.6,g[1]+20),(g[0]-3-r*.5,g[1]+14)],'crm',.6,3,False)
    # caveira, bone rasgado virado para tras
    osso(c,(o[0]+3,o[1]-10),(hx-3,hy+8),5,'oss',-.5)
    u,v=caveira(c,hx,hy,l*.5,P['j'],i)
    m=c.f([u(-15,-5),u(-14,-14),u(-3,-21),u(8,-19),u(13,-11),u(4,-13),u(-6,-9)],'lap',.2,7); c.l([u(-13,-8),u(-4,-12),u(6,-15)],1.4,'lap',1,m); c.f([u(-12,-9),u(-24,-7+r*.2),u(-27,-1+r*.3),u(-15,-3)],'lap',-.4,3); c.f([u(-6,-19),u(1,-20),u(0,-14),u(-6,-13)],'crm',.7,2,False)
    # lapis-lanca e bracos
    lapis(c,*M,P['a']); s=(o[0]+11,o[1]-6); e=((s[0]+M[0])/2-3,(s[1]+M[1])/2+9)
    c.f([(s[0]-6,s[1]-6),(s[0]+5,s[1]-6),(s[0]+8,s[1]+4),(s[0]+4,s[1]+2),(s[0]+1,s[1]+8),(s[0]-3,s[1]+3),(s[0]-7,s[1]+6)],'uni',.6,5)
    osso(c,(s[0]+1,s[1]+3),e,3.6,'oss',.2,1.9); osso(c,e,M,3.4,'oss',.4,1.9); dedos(c,M,P['a']+90,'oss',.6,1,False)
    return c.out()

# ---------- inspetor de osso: casacao, quepe, regua de aco e o sino na corrente ----------
def regua(c,x,y,a,k=1.0):
    u=giro(x,y,a,k); c.f([u(3,-6),u(62,-6),u(70,2),u(62,6),u(3,6)],'lapd',.6,6,False); c.l([u(4,-4),u(64,-4)],1.2,'lapd',5)
    for d in range(8,62,5): c.l([u(d,6),u(d,1.6 if d%2 else 3.4)],1.1,'coal',1)
    c.f([u(-1,-9),u(4,-9),u(4,9),u(-1,9)],'lat2',.4,3,False); c.l([u(-13,0),u(0,0)],5,'lea',2); c.e(*u(-14,0),3.4,3.4,'lat2',.4,3)
def sino(c,x,y,a,k=1.0):
    u=giro(x,y,a,k); m=c.f([u(-3,0),u(3,0),u(8,6),u(9,17),u(14,23),u(-14,23),u(-9,17),u(-8,6)],'lat2',.2,9); c.l([u(-10,18),u(10,18)],1.5,'lat2',1,m); c.f([u(-14,22),u(14,22),u(13,26),u(-13,26)],'lat2',-.6,2,False); c.e(*u(1,28),3.4,3.4,'ferr' if 'ferr' in R else 'st',.6,3); c.l([u(4,4),u(6,14)],1.2,'lat2',0,m); c.e(*u(0,-2),3.4,3,'lat2',.5,2)
def inspetor(i):
    P=[dict(x=70,y=0,l=0,h=(0,0),j=4,m=(20,20),a=-34,n=(-26,12),s=0,p=(10,-11),r=0),dict(x=70,y=1.6,l=0,h=(0,1),j=6,m=(20,22),a=-33,n=(-26,14),s=5,p=(10,-11),r=3),
       dict(x=68,y=4,l=-7,h=(-1,0),j=12,m=(-4,-22),a=-146,n=(-24,16),s=-18,p=(14,-15),r=-7),dict(x=74,y=6,l=13,h=(3,2),j=24,m=(27,12),a=22,n=(-30,-4),s=34,p=(24,-24),r=11),
       dict(x=76,y=6,l=11,h=(3,2),j=10,m=(26,18),a=30,n=(-28,6),s=14,p=(21,-21),r=6),dict(x=62,y=1,l=-10,h=(-5,-3),j=22,m=(20,14),a=-58,n=(-28,-2),s=-26,p=(9,-14),r=-8),
       dict(x=64,y=14,l=5,h=(3,9),j=16,m=(22,16),a=-20,n=(-22,14),s=-4,p=(12,-14),r=2),dict(x=70,y=0,l=0,h=(0,3),j=18,m=(20,24),a=-70,n=(-24,18),s=0,p=(9,-8),r=0)]
    P=pose(P,i); fim=queda(i); c=Tela(); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,78+y); o=(x+l*.7,50+y); hx,hy=o[0]+8+P['h'][0]+l*.3,o[1]-30+P['h'][1]
    if fim==2: c.af=tomba(x,G3,-86,48,-15)
    M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    # capa e aba de tras do casaco
    m=c.f([(o[0]-17,o[1]-13),(o[0]+8,o[1]-14),(q[0]+10,q[1]+10),(q[0]+4-r*.3,G3-7),(q[0]-4-r*.5,G3-15),(q[0]-13-r,G3-4),(q[0]-20-r,G3-14),(q[0]-30-r*1.4,G3-6),(q[0]-28-r,q[1]+6),(o[0]-22,o[1]+6)],'cas',-1.1,12); c.l([(o[0]-14,o[1]),(q[0]-19-r*.7,q[1]+16),(q[0]-21-r,G3-16)],1.4,'cas',0,m)
    if i==2: regua(c,*M,P['a'])
    # braco de tras com o sino
    s=(o[0]-13,o[1]-7); e=((s[0]+N[0])/2-6,(s[1]+N[1])/2+4); c.limb(s,e,8.5,7,'cas',-1); c.limb(e,N,7,6,'cas',-.9); dedos(c,N,80,'osv',-.8,.9,False)
    a_=P['s']; u=giro(*N,a_); [c.e(*u(math.sin(k)*.8,5+k*3.4),1.8,2,'st',.4-(k%2)*.8,2) for k in range(4)]; sino(c,*u(0,20),a_,.92)
    def perna(d,k):
        a_=(q[0]+(5 if k<0 else -5),q[1]+4); jo=(q[0]+d*.8+4,q[1]+(G3-q[1])*.5); t=(q[0]+d,G3-9); c.limb(a_,jo,9,7,'uni',k-.3); c.limb(jo,t,7,5.5,'uni',k-.4)
        m=c.f([(t[0]-6,G3-19),(t[0]+6,G3-19),(t[0]+6,G3-8),(t[0]+14,G3-5),(t[0]+15,G3),(t[0]-7,G3)],'cas',k+.4,5); c.l([(t[0]-5,G3-17),(t[0]+5,G3-17)],1.4,'lat2',3 if k>0 else 1,m)
    perna(P['p'][0],-1); perna(P['p'][1],.1)
    # casaco aberto com as costelas a mostra
    m=c.f([(o[0]-19,o[1]-10),(o[0]-8,o[1]-15),(o[0]+9,o[1]-15),(o[0]+18,o[1]-9),(o[0]+16,o[1]+8),(q[0]+12,q[1]),(q[0]+16-r*.3,q[1]+22),(q[0]+8-r*.4,q[1]+16),(q[0]-1-r*.4,q[1]+25),(q[0]-9-r*.5,q[1]+17),(q[0]-18-r*.6,q[1]+24),(q[0]-13,q[1]),(o[0]-17,o[1]+8)],'cas',.25,12)
    costelas(c,(o[0]+2,o[1]),(o[0]+1,o[1]+20),'oss',0,.62)
    c.l([(o[0]-6,o[1]-13),(o[0]-7,o[1]+4),(q[0]-3,q[1]-6)],2.4,'cas',4); c.l([(o[0]+12,o[1]-13),(o[0]+14,o[1]+3),(q[0]+7,q[1]-6)],2.4,'cas',4)
    for k in range(3): c.e(o[0]-11,o[1]-3+k*8,1.8,1.8,'lat2',.8,2)
    c.l([(q[0]-13,q[1]-2),(q[0]+12,q[1]-2)],5,'lea',1); c.f([(q[0]-4,q[1]-6),(q[0]+5,q[1]-6),(q[0]+5,q[1]+2),(q[0]-4,q[1]+2)],'lat2',.6,2,False)
    u=giro(q[0]-9,q[1]+2,r*1.2); c.flat(c.ell(*u(0,4),4,4),'lat2',3); c.flat(c.ell(*u(0,4),2,2),'coal',0); [c.l([u(d,7),u(d*1.8,16)],1.9,'st',4) for d in(-2.4,0,2.4)]     # chaves
    # gola alta, caveira vermelha, quepe com caveira
    c.f([(o[0]-13,o[1]-10),(hx-15,hy+3),(hx-8,hy+12),(hx+4,hy+15),(hx+16,hy+7),(o[0]+17,o[1]-10),(o[0]+3,o[1]-6)],'cas',.3,6)
    u,v=caveira(c,hx,hy,l*.4,P['j'],i,'osv','brs')
    m=c.f([u(-17,-8),u(-20,-17),u(-9,-26),u(7,-27),u(17,-21),u(15,-11),u(0,-9)],'cas',.5,9); c.l([u(-16,-11),u(0,-12),u(15,-13)],4,'cas',1); c.l([u(-16,-13),u(0,-14),u(15,-15)],1.3,'lat2',4)
    c.f([u(1,-11),u(15,-13),u(25,-7),u(23,-4),u(10,-7)],'coal',1.4,3); c.e(*u(3,-20),4,3.6,'oss',.8,2); [c.px(*u(3+d,-20),'coal',0) for d in(-1.6,1.6)]
    # regua e braco da frente
    if i!=2: regua(c,*M,P['a'])
    s=(o[0]+17,o[1]-5) if i!=2 else (o[0]+4,o[1]-9); e=((s[0]+M[0])/2+(1 if i!=2 else -1),(s[1]+M[1])/2+7); c.limb(s,e,9,7.5,'cas',.2); c.limb(e,M,7.5,6,'cas',.4); d=giro(e[0]*.2+M[0]*.8,e[1]*.2+M[1]*.8,math.degrees(math.atan2(M[1]-e[1],M[0]-e[0]))); c.l([d(-2,-5),d(-2,5)],2,'lat2',3); dedos(c,M,P['a']+90,'osv',.6,1.05,False)
    for z,b_ in((s,.6),((o[0]-14,o[1]-9),.2)):
        m=c.f([(z[0]-10,z[1]+1),(z[0]-8,z[1]-7),(z[0],z[1]-10),(z[0]+9,z[1]-6),(z[0]+11,z[1]+2)],'lat2',b_-.4,5); [c.l([(z[0]+k,z[1]),(z[0]+k*1.1-r*.1,z[1]+7)],1.8,'lat2',4 if k%2 else 2) for k in(-8,-5,-2,1,4,7)]
    return c.out()

# ---------- mumia da enfermaria: a faixa e que manda no corpo ----------
def faixa(c,p,w=5,q=0,s=0):
    m,t=tubo(c,p,w*.5,w*.34,'fai',q,3); [c.l([(a[0]+a[2]*w*.4,a[1]+a[3]*w*.4),(a[0]-a[2]*w*.4,a[1]-a[3]*w*.4)],1,'fai',2 if q>0 else 1,m) for a in t[2::5]]; return t
def enfaixa(c,m,x0,y0,x1,y1,passo=6,inc=.28,r='fai'):
    """voltas de faixa: linha escura e luz logo abaixo"""
    k=0; y=y0-abs(x1-x0)*inc
    while y<y1+abs(x1-x0)*inc:
        d=inc if k%2 else -inc; h=(x1-x0)*d/2; c.l([(x0,y-h),((x0+x1)/2,y+1.6),(x1,y+h)],1.4,r,1,m); c.l([(x0,y-h+1.5),((x0+x1)/2,y+3.1),(x1,y+h+1.5)],1,r,4,m); y+=passo*(1.1 if k%3 else .8); k+=1
def seringa(c,x,y,a,k=1.0):
    u=giro(x,y,a,k); c.l([u(30,0),u(52,0)],1.6,'st',5); c.f([u(26,-3),u(31,-2),u(31,2),u(26,3)],'st',.6,2,False); c.f([u(-14,-7),u(27,-7),u(27,7),u(-14,7)],'jal',.3,6,False); c.f([u(0,-5),u(25,-5),u(25,5),u(0,5)],'gos',.6,5,False); [c.l([u(d,-6),u(d,-2)],1.1,'coal',1) for d in range(0,26,5)]; c.l([u(-11,-4),u(24,-4)],1.1,'jal',5)
    c.l([u(-28,0),u(-12,0)],3,'st',3); c.l([u(-16,-10),u(-16,10)],3.4,'st',2); c.l([u(-29,-7),u(-29,7)],3.4,'st',3)
def mumia(i):
    P=[dict(x=66,y=0,l=6,h=(0,0),m=(32,26),n=(-20,26),p=(15,-15),r=0,t=0),dict(x=66,y=1.6,l=6,h=(0,1.6),m=(32,29),n=(-20,29),p=(15,-15),r=4,t=0),
       dict(x=58,y=4,l=-4,h=(-2,0),m=(-22,-16),n=(24,16),p=(18,-18),r=-7,t=0),dict(x=72,y=7,l=17,h=(4,2),m=(40,-2),n=(-24,6),p=(26,-26),r=11,t=1),
       dict(x=70,y=6,l=12,h=(3,3),m=(38,14),n=(-22,14),p=(22,-22),r=6,t=.35),dict(x=58,y=1,l=-9,h=(-6,-2),m=(26,4),n=(-24,4),p=(11,-18),r=-9,t=0),
       dict(x=62,y=13,l=9,h=(3,9),m=(26,26),n=(-14,26),p=(16,-18),r=3,t=0),dict(x=66,y=0,l=2,h=(0,2),m=(26,26),n=(-18,26),p=(10,-9),r=0,t=0)]
    P=pose(P,i); fim=queda(i); c=Tela(); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,81+y); o=(x+l,51+y); hx,hy=o[0]+10+P['h'][0]+l*.2,o[1]-24+P['h'][1]
    if fim==2: c.af=tomba(x,G3,-86,46,-15)
    M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    # faixas soltas nas costas, vivas
    for a_,k in(((-14,-8),1),((-17,4),.8),((-12,16),1.1)):
        z=(o[0]+a_[0],o[1]+a_[1]); faixa(c,[z,(z[0]-15*k,z[1]-10+r*.8),(z[0]-24*k,z[1]+4+r),(z[0]-33*k,z[1]-8*k+r*1.6)],6,-.9)
    seringa(c,o[0]-13,o[1]-12,-118+r*.6,.86)
    # braco de tras
    def braco(s,p,w,k,frente):
        e=((s[0]+p[0])/2+(-4 if frente else -7),(s[1]+p[1])/2+(7 if p[1]>s[1]-4 else -5)); a=c.limb(s,e,w,w*.8,'fai',k); b=c.limb(e,p,w*.85,w*.66,'fai',k)
        for A_,B_ in((s,e),(e,p)):
            g=giro(*A_,math.degrees(math.atan2(B_[1]-A_[1],B_[0]-A_[0]))); L_=math.hypot(B_[0]-A_[0],B_[1]-A_[1])
            for d in range(2,int(L_),6): c.l([g(d,-w*.46),g(d+3,w*.46)],1.2,'fai',1 if k>0 else 0)
        dedos(c,p,math.degrees(math.atan2(p[1]-e[1],p[0]-e[0])),'zum',k+.4,1.15); return e
    braco((o[0]-12,o[1]-7),N,9.4,-1.1,False)
    def perna(d,k):
        a_=(q[0]+(6 if k<0 else -6),q[1]+2); jo=(q[0]+d*.8+5,q[1]+(G3-q[1])*.5); t=(q[0]+d,G3-7); c.limb(a_,jo,12,9.5,'fai',k); c.limb(jo,t,9.5,7.5,'fai',k)
        for A_,B_,w in((a_,jo,15),(jo,t,11)):
            for d_ in(.2,.5,.8): X,Y=A_[0]+(B_[0]-A_[0])*d_,A_[1]+(B_[1]-A_[1])*d_; c.l([(X-w*.46,Y-2),(X+w*.46,Y+2)],1.2,'fai',1 if k>0 else 0)
        c.f([(t[0]-8,G3),(t[0]-7,G3-8),(t[0]+3,G3-10),(t[0]+12,G3-5),(t[0]+13,G3)],'fai',k+.3,5); c.l([(t[0]-1,G3-8),(t[0]+3,G3-1)],1.2,'fai',1)
        [c.px(t[0]+d,G3-1,'zum',3) for d in(8,10,12)]
    perna(P['p'][0],-1.1); perna(P['p'][1],.1)
    m=c.f([(o[0]-19,o[1]-9),(o[0]-7,o[1]-16),(o[0]+10,o[1]-15),(o[0]+19,o[1]-7),(o[0]+18,o[1]+8),(q[0]+12,q[1]-3),(q[0]+12,q[1]+6),(q[0]-13,q[1]+6),(q[0]-13,q[1]-3),(o[0]-18,o[1]+8)],'fai',.15,15); enfaixa(c,m,o[0]-20,o[1]-16,o[0]+20,q[1]+6)
    h=c.flat(c.poly([(o[0]-10,o[1]-4),(o[0]+3,o[1]-6),(o[0]+6,o[1]+5),(o[0]-2,o[1]+13),(o[0]-9,o[1]+8)]),'coal',0)       # rombo nas faixas
    [c.l([(o[0]-9,o[1]+k*4.4),(o[0]+5,o[1]-2+k*4.4)],2,'oss',3,h) for k in range(3)]; c.flat(c.ell(o[0]-2,o[1]+4,3.4,3.4)&h,'gos',3 if fim<2 else 1)
    # avental manchado
    m=c.f([(q[0]-11,q[1]-9),(q[0]+10,q[1]-9),(q[0]+13-r*.3,q[1]+17),(q[0]+7-r*.4,q[1]+13),(q[0]+2-r*.4,q[1]+22),(q[0]-5-r*.5,q[1]+15),(q[0]-13-r*.5,q[1]+20)],'jal',-1.4,8); c.l([(q[0]-13,q[1]-8),(q[0]+13,q[1]-9)],2.4,'jal',1)
    c.flat(c.poly([(q[0]-13,q[1]-7),(q[0]+12,q[1]-8),(q[0]+12,q[1]),(q[0]+9,q[1]+9),(q[0]+7,q[1]+1),(q[0]+4,q[1]+4),(q[0]+2-r*.2,q[1]+17),(q[0]-1,q[1]+5),(q[0]-4,q[1]+2),(q[0]-7-r*.2,q[1]+12),(q[0]-9,q[1]+1),(q[0]-13,q[1]+4)])&m,'crm',1); c.flat(c.poly([(q[0]-8,q[1]-7),(q[0]+8,q[1]-8),(q[0]+3,q[1]-2),(q[0]+1,q[1]+7),(q[0]-1,q[1]-1),(q[0]-6,q[1]-2)])&m,'crm',0)
    # cabeca
    c.limb((o[0]+3,o[1]-10),(hx-2,hy+8),11,10,'fai',-.5); u=giro(hx,hy,l*.5); v=giro(*u(-2,8),l*.5+6+max(0,r)*2+(12 if i==5 else 0))
    c.flat(c.poly([u(0,6),u(15,6),v(15,5),v(3,6)],False),'coal',0); c.f([v(-6,-2),v(1,4),v(9,4),v(15,2),v(15,8),v(7,12),v(-3,8)],'fai',-.5,5); [c.f([v(d-1.4,4.6),v(d+1.4,4.6),v(d,.6)],'oss',.8,1,False) for d in(4,8,12)]
    m=c.f([u(-15,-3),u(-12,-14),u(0,-19),u(11,-15),u(16,-5),u(16,5),u(9,9),u(-2,9),u(-11,7)],'fai',.35,12)
    for k,(a_,b_) in enumerate((((-15,-8),(14,-13)),((-14,-4),(6,-8)),((-13,2),(3,0)),((-10,7),(15,3)),((-4,8),(16,7)))): c.l([u(*a_),u(*b_)],1.3,'fai',1,m); c.l([u(a_[0],a_[1]+1.5),u(b_[0],b_[1]+1.5)],1,'fai',4,m)
    h=c.flat(c.poly([u(2,-7),u(16,-9),u(17,1),u(10,2),u(3,1)]),'coal',0)
    if i==5: xis(c,*u(10,-3),2.8,'gos',3)
    else: c.flat(c.ell(*u(10,-3),4.2,3.4),'gos',2); c.flat(c.ell(*u(10.6,-3),2.8,2.4),'gos',4); c.flat(c.ell(*u(11.4,-3),1,2),'coal',0); c.l([u(3,-8),u(16,-5.6)],2,'fai',2)
    [c.f([u(d-1.6,7),u(d+1.6,7),u(d+.3,13)],'oss',1,1,False) for d in(3,7,11,15)]
    m=c.f([u(6,-20),u(13,-13),u(16,-9),u(6,-10),u(-5,-12),u(-11,-6),u(-14,6),u(-12,20+r*.3),u(-18,14+r*.5),u(-23,25+r*.8),u(-25,8+r*.4),u(-22,-10),u(-10,-22)],'fai',-.7,7); [c.l([u(a_,b_),u(a_-2,b_+13)],1.2,'fai',0,m) for a_,b_ in((-15,-10),(-19,2),(-4,-18))]
    for a_,b_,d_,e_ in((-7,-18,-14,-31),(3,-19,2,-33),(11,-15,17,-27)): c.l([u(a_,b_),u(d_,e_)],2.4,'st',2); c.l([u(a_,b_),u(d_,e_)],1,'st',4); c.e(*u(d_,e_),2.8,2,'st',.4,2)
    # braco da frente e o chicote de faixa
    if fim!=2: 
        t=P['t']; z=M
        if i==2: faixa(c,[z,(z[0]-12,z[1]-12),(z[0]-22,z[1]+4),(z[0]-34,z[1]-6)],7,.3)
        elif t>.8: tt=faixa(c,[z,(z[0]+12,z[1]-10),(z[0]+22,z[1]+8),(164,z[1]-3)],8,.6)
        else: faixa(c,[z,(z[0]+5+t*20,z[1]+13-t*10),(z[0]-4+t*34,z[1]+22-t*10),(z[0]+7+t*50,min(G3-3,z[1]+36-t*8))],6,.3)
    braco((o[0]+14 if i!=2 else o[0]-2,o[1]-6),M,9.6,.3,True)
    return c.out()

# ---------- carnical da cantina: enorme, o caldeirao vai nas costas ----------
def cutelo(c,x,y,a,k=1.0):
    u=giro(x,y,a,k); c.l([u(-12,0),u(14,0)],5.4,'lea',2); [c.px(*u(d,0),'lat2',4) for d in(-8,-2,4)]
    m=c.f([u(12,-6),u(44,-9),u(46,10),u(40,13),u(33,11),u(27,14),u(13,12)],'lapd',.3,7,False); c.l([u(14,11),u(27,13),u(33,10),u(40,12),u(45,9)],1.8,'lapd',5,m); c.flat(c.ell(*u(39,-4),2,2),'coal',0); c.flat(c.poly([u(18,14),u(21,5),u(24,8),u(28,1),u(31,7),u(37,4),u(43,14)],False)&m,'crm',2); c.l([u(14,11),u(27,13),u(33,10),u(40,12),u(45,9)],1.2,'crm',4,m); [c.px(*u(*z),'crm',2) for z in((26,-3),(35,0),(20,1))]
def carnical(i):
    P=[dict(x=64,y=0,l=14,h=(0,0),j=16,m=(34,34),a=-46,n=(18,30),p=(20,-18),r=0),dict(x=64,y=2,l=14,h=(0,2),j=21,m=(34,36),a=-45,n=(18,32),p=(20,-18),r=3),
       dict(x=58,y=4,l=4,h=(-1,-2),j=26,m=(-2,-26),a=-128,n=(20,32),p=(22,-21),r=-6),dict(x=70,y=9,l=22,h=(3,2),j=42,m=(38,22),a=30,n=(2,32),p=(28,-28),r=9),
       dict(x=68,y=8,l=19,h=(3,3),j=20,m=(37,29),a=14,n=(6,34),p=(25,-25),r=5),dict(x=56,y=1,l=3,h=(-5,-4),j=38,m=(30,24),a=-40,n=(-10,24),p=(16,-20),r=-8),
       dict(x=62,y=14,l=17,h=(3,8),j=30,m=(33,32),a=-20,n=(14,30),p=(21,-20),r=2),dict(x=64,y=0,l=6,h=(0,4),j=30,m=(22,34),a=-50,n=(-8,38),p=(12,-11),r=0)]
    P=pose(P,i); fim=queda(i); c=Tela(); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,86+y); o=(x+l*.6,54+y); hx,hy=o[0]+27+P['h'][0]+l*.2,o[1]-9+P['h'][1]
    if fim==2: c.af=tomba(x,G3,-74,52,-22)
    M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    # caldeirao nas costas, transbordando
    b=giro(o[0]-22,o[1]-17,-34+r*.8)
    m=c.f([b(-17,-8),b(17,-8),b(19,5),b(12,18),b(-12,18),b(-19,5)],'ferr' if 'ferr' in R else 'coal',.3,12); c.f([b(-19,-12),b(19,-12),b(19,-7),b(-19,-7)],'ferr' if 'ferr' in R else 'coal',.9,3,False); c.f([b(-15,-13),b(-9,-17-r*.3),b(-3,-14),b(4,-18+r*.3),b(10,-14),b(15,-13),b(15,-10),b(-15,-10)],'gos',.4,4)
    for d,h in((-11,9),(-4,5)): c.f([b(d-2,-11),b(d+2,-11),b(d+1.6,-11+h),b(d,-9+h),b(d-1.6,-11+h)],'gos',.7,2)
    if fim<2: [c.e(*b(d,-22-k*3-r*.5),1.8,1.8,'gos',.8,2) for k,d in enumerate((-6,5))]
    osso(c,b(9,-12),b(16,-27),3,'oss',-.2)
    def braco(s,p,w,k):
        alto=p[1]<s[1]; e=((s[0]+p[0])/2+(-10 if not alto else -8),(s[1]+p[1])/2+(0 if not alto else 6)); c.limb(s,e,w,w*.72,'zum',k); c.limb(e,p,w*.74,w*.6,'zum',k); c.f([(e[0]-6,e[1]-1),(e[0]+3,e[1]-4),(e[0]-9,e[1]+5)],'oss',k,2,False); return e
    braco((o[0]-3,o[1]-3),N,10,-1.1); dedos(c,N,80,'zum',-.8,1.35)
    def perna(d,k):
        a_=(q[0]+(7 if k<0 else -7),q[1]); jo=(q[0]+d+9,q[1]+(G3-q[1])*.45); t=(q[0]+d-2,G3-7); c.limb(a_,jo,13.5,10,'zum',k); c.limb(jo,t,9,7,'zum',k); c.f([(a_[0]-10,a_[1]-6),(a_[0]+10,a_[1]-6),(jo[0]+7,jo[1]-2),(jo[0]+2,jo[1]-5),(jo[0]-2,jo[1]+3),(jo[0]-8,jo[1]-3)],'pelo',k+.1,6); pata(c,t[0]+1,G3,'zum',k,.95)
    perna(P['p'][0],-1.1)
    # tronco corcunda com barriga
    m=c.f([(q[0]-16,q[1]+4),(q[0]-20,q[1]-14),(o[0]-19,o[1]-8),(o[0]-6,o[1]-20),(o[0]+12,o[1]-20),(o[0]+21,o[1]-6),(o[0]+18,o[1]+12),(q[0]+17,q[1]-6),(q[0]+13,q[1]+7)],'zum',.15,18)
    for k in range(5): p=(o[0]-13+k*5.4,o[1]-13-k*1.4+abs(k-2)); c.f([(p[0]-3,p[1]+2),(p[0]+3,p[1]+1),(p[0]-3,p[1]-7)],'oss',.2,2,False)      # vertebras
    for k in range(4): c.l([(o[0]-15+k,o[1]-2+k*6),(o[0]-7+k,o[1]+1+k*6)],1.4,'zum',1,m)
    # avental de acougueiro
    m=c.f([(o[0]+4,o[1]-8),(o[0]+19,o[1]-6),(o[0]+20,o[1]+10),(q[0]+18-r*.2,q[1]+2),(q[0]+17-r*.4,q[1]+20),(q[0]+9-r*.4,q[1]+16),(q[0]+3-r*.5,q[1]+24),(q[0]-4-r*.5,q[1]+15),(q[0]-3,q[1]-6),(o[0]+1,o[1]+8)],'jal',.15,11)
    for p,rx,ry in(((o[0]+11,o[1]+8),5,7),((q[0]+6,q[1]+3),7,5),((q[0]+12,q[1]+13),3,4),((o[0]+15,o[1]-2),2,2)): c.flat(c.ell(*p,rx,ry,.4)&m,'crm',2); c.flat(c.ell(p[0]-1,p[1]-1,rx*.5,ry*.5)&m,'crm',3)
    c.l([(q[0]-17,q[1]-8),(q[0]-2,q[1]-4)],2.2,'jal',2)
    perna(P['p'][1],.2)
    # cabeca baixa, bocarra
    c.f([(o[0]+4,o[1]-19),(hx-6,hy-11),(hx+2,hy+8),(o[0]+18,o[1]+2),(o[0]+6,o[1]-4)],'zum',0,8); u=giro(hx,hy,l*.35-4); v=giro(*u(-5,5),l*.35-4+P['j'],1)
    c.flat(c.poly([u(-6,3),u(17,3),v(20,5),v(2,6)],False),'coal',0); c.f([v(4,2),v(12,1),v(19+r*.2,5),v(15,8),v(6,6)],'ros',.2,4)
    c.f([v(-7,-2),v(0,5),v(10,6),v(20,3),v(22,9),v(12,14),v(0,12),v(-8,6)],'zum',-.3,7); [c.f([v(d-1.8,6.4),v(d+1.8,6.4),v(d+(.8 if k%2 else -.6),-.6-k%2*2.6)],'oss',1,2,False) for k,d in enumerate((4,8,12,16,19))]
    m=c.f([u(-16,-3),u(-13,-13),u(-2,-17),u(10,-14),u(18,-7),u(21,1),u(16,6),u(6,5),u(-4,8),u(-12,6)],'zum',.45,11); c.f([u(-13,-4),u(-23,-11+r*.2),u(-21,-2),u(-12,3)],'zum',-.1,4)
    [c.f([u(d-1.9,3.6),u(d+1.9,3.6),u(d,9.4+k%2*2)],'oss',1.2,2,False) for k,d in enumerate((3,7,11,15,18))]; [c.px(*u(d,-2),'coal',0) for d in(16.4,19)]; c.l([u(12,-3),u(16,-5)],1.1,'zum',1,m)
    for d,z in((1,4.2),(11,3.2)):
        c.flat(c.ell(*u(d,-6),z,z*.86),'coal',0)
        if i==5: xis(c,*u(d,-6),2.2,'zum',4)
        else: c.flat(c.ell(*u(d+.6,-5),z*.56,z*.5),'brs',3); c.px(*u(d+1,-5),'brs',5)
    c.l([u(-6,-10.5),u(6,-6.6)],3,'zum',2); c.l([u(-6,-11.8),u(6,-8)],1.1,'zum',4); c.l([u(8,-6.8),u(16,-9.6)],2.8,'zum',2)
    m=c.f([u(-12,-12),u(-20,-20),u(-17,-30),u(-6,-29),u(1,-35),u(9,-29),u(15,-26),u(12,-17),u(8,-13),u(-2,-15)],'jal',.2,8); c.l([u(-12,-14),u(-2,-17),u(8,-15)],2.4,'jal',2,m); c.flat(c.ell(*u(2,-25),3.6,3)&m,'crm',2); c.l([u(-8,-26),u(-7,-18)],1.2,'jal',2,m)
    # cutelo e braco da frente
    if i==2: s=(o[0]+1,o[1]-9)
    else: s=(o[0]+6,o[1]-4)
    cutelo(c,*M,P['a']); braco(s,M,10.5,.4); dedos(c,M,P['a']+90,'zum',.6,1.25,False)
    return c.out()

NOVOS={'repetente':repetente,'inspetor_de_osso':inspetor,'mumia_da_enfermaria':mumia,'carnical_da_cantina':carnical}
TEMPOS={'repetente':tempos(1.6),'inspetor_de_osso':tempos(1.5,(0,0,2,.12)),'mumia_da_enfermaria':tempos(1.7,(0,0,2,.15)),'carnical_da_cantina':tempos(1.6,(0,0,2,.12))}
def um(t): n,k=t; q=TEMPOS[n][k]; r=NOVOS[n](q); return corta_chao(r,H3-4) if queda(q) else r
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); tarefas=[(n,k) for n in NOVOS for k in range(12)]
    with ProcessPoolExecutor(6) as e: prontos=dict(zip(tarefas,e.map(um,tarefas)))
    for n in NOVOS:
        b=Image.new('RGBA',(W3*12,H3)); [b.paste(prontos[n,k],(k*W3,0)) for k in range(12)]; b.save(f'{saida}/{n}.png')
