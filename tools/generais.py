"""O Expedito, o frentista por tras do Rei Demonio, em 128x96 (pe em y=91): tres quadros no mapa e o retrato. Os nove generais estao em generais_grandes.py.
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

# ---------- Rei Demonio ----------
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

GENERAIS={}
# O Expedito, depois da luta, tem so tres quadros e mora com os personagens do mapa.
GENERAIS['expedito']=expedito
def quadros(nome): return 3 if nome=='expedito' else 6
def quadro(p): return GENERAIS[p[0]](p[1])
def retrato(im,x,y):
    """busto do quadro parado, ampliado duas vezes"""
    b=im.crop((x,y,x+48,y+48)); b.paste((0,0,0,0),(45,24,48,48)); return b.resize((96,96),0)
RETRATOS={'expedito':('expedito',30,5)}
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); nomes=sys.argv[2:] or list(GENERAIS)
    with Pool(min(6,os.cpu_count() or 1)) as p: prontos=iter(p.map(quadro,[(n,i) for n in nomes for i in range(quadros(n))],2))
    for nome in nomes:
        q=quadros(nome); b=Image.new('RGBA',(W*q,H)); [b.paste(next(prontos),(i*W,0)) for i in range(q)]
        b.save(f'{saida}/../npcs/{nome}.png' if nome=='expedito' and len(sys.argv)<2 else f'{saida}/{nome}.png')
    if len(sys.argv)<2:
        for nome,(folha,x,y) in RETRATOS.items(): retrato(quadro((folha,0)),x,y).save(f'{saida}/../retratos/{nome}.png')
