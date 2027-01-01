"""Folha de batalha longa do Pedro Polises. Os baralhos forjados saem de armas_seis.py, que troca a carta e o leque e chama folha().
Uso: python3 tools/pedro_luta.py [pasta de assets]"""
import sys
import pedro as M, luta_longa as B
from pedro import *
LUZ=['ca']; OLHO=['']; o_cabeca=M.cabeca; M.S=B.G; junto=B.junto
def cabeca(c,v,o):
    o_cabeca(c,v,o); d=OLHO[0]
    if not d or v!='s': return
    X,Y=round(o[0]),round(o[1]); k={'k':('cab',0),'s':(sk,4),'b':(sk,0),'w':('lin',4)}
    c.stamp(31+X,38+Y,{'fecha':['ss','ss','kk'],'dor':['ss','ks','sk'],'feliz':['ss','sk','ks']}[d],k)
    c.stamp(36+X,38+Y,{'fecha':['sss','sss','kkk'],'dor':['sss','skk','kks'],'feliz':['sss','sks','ksk']}[d],k)
    if d in('dor','fecha') and DOR[0]: c.stamp(31+X,44+Y,['.sss.','.bbb.','.bwb.'],k)
DOR=[False]; M.cabeca=cabeca
def nv(n): return LUZ[0],min(n,len(R[LUZ[0]])-1)
def corte(cx,cy,r,a0,a1,w=8):
    """risco curvo da carta, largo no fim"""
    def f(c):
        for g,l in((1,2),(.7,3),(.36,4)):
            fo=[];de=[]
            for i in range(21):
                u=i/20; a=a0+(a1-a0)*u; d=w*g*u**.6*(1 if u<.94 else .6)/2
                fo.append((cx+math.cos(a)*(r+d),cy+math.sin(a)*(r+d))); de.append((cx+math.cos(a)*(r-d),cy+math.sin(a)*(r-d)))
            c.flat(c.poly(fo+de[::-1],False),*nv(l))
    return f
def rastro(r,x0,y0,x1,y1):
    return lambda c:(c.l([(x0,y0),(x1,y1)],2,r,3),c.l([(x0,y0),((x0+x1)/2,(y0+y1)/2)],1,r,4))
def cartas(*ps): return lambda c:[M.carta(c,x,y,r,a,k,b) for x,y,r,a,k,b in ps]
def cascata(u):
    """as cartas saltam de uma mao para a outra, por cima da cabeca; quatro quadros andam tres cartas, e as cores fecham o laco"""
    def f(c):
        for i in range(-3,7):
            w=(i+u*3)/6
            if 0<=w<=1: a=math.pi*(1+w); M.carta(c,40+21*math.cos(a),50+37*math.sin(a),CARTAS[i%3],a+math.pi/2,.92,abs(w-.5)<.1)
    return f
def brilho(x,y,k=4): return lambda c:(c.l([(x-k,y),(x+k,y)],1,*nv(4)),c.l([(x,y-k),(x,y+k)],1,*nv(4)))
def q(olho='',**p): return olho,p
GUARDA=dict(hf=(24,61),hb=(46,64),st=.7,lean=-1); MAG=dict(hf=(20,52),hb=(59,52),st=.6)
QUADROS=[
 q(**GUARDA,leque=-.5,sw=.7), q(**GUARDA,leque=-.46,sw=1.2), q(**GUARDA,leque=-.42,bob=1,sw=1.5), q(**GUARDA,leque=-.46,bob=1,sw=1), q('fecha',**GUARDA,leque=-.46,sw=1.2),
 # puxa uma carta do leque, mostra e arma o arremesso
 q(hf=(25,62),hb=(33,57),leque=-.5,lean=1,bob=1,st=.6,sw=.3,cartas=((28,48,'ca',.1,False),)), q(hf=(25,49),hb=(46,62),lean=3,bob=1,st=.5,sw=-.4,cartas=((24,41,'ca',-.15,True),),fx=brilho(18,35,3)), q(hf=(54,46),hb=(34,62),lean=6,bob=1,st=.3,sw=-1.4,cartas=((58,39,'ca',.7,True),)),
 # arremessa: a capa voa, a carta risca o ar
 q(hf=(15,56),hb=(51,62),lean=-8,ext=1,st=1.1,sw=3.4,fx=junto(corte(26,58,29,5.0,3.5,8),cartas((-1,53,'ca',-1.25,1.05,True)))), q(hf=(16,60),hb=(50,63),lean=-8,ext=1,st=1.1,sw=2.8,fx=junto(rastro('ca',-9,54,8,57),cartas((-15,53,'ca',-1.57,1.05,True)))),
 q(hf=(20,63),hb=(47,64),lean=-5,st=.9,sw=1.8,fx=lambda c:c.l([(-22,53),(-10,54)],1.2,'ca',3)), q(hf=(23,62),hb=(46,64),leque=-.9,lean=-3,st=.8,sw=1.1),
 q('dor',hf=(33,63),hb=(54,58),leque=.3,lean=7,st=-.5,sw=-1.6,cartas=((20,50,'cv',-.8,False),)),
 # embaralha no ar
 q(**MAG,sw=.8,fx=cascata(0)), q(**MAG,sw=1.3,fx=cascata(.25)), q('feliz',**MAG,sw=1.7,fx=cascata(.5)), q('feliz',**MAG,sw=1.2,fx=cascata(.75)),
 q(hf=(16,56),hb=(53,55),lean=-7,ext=1,st=1.1,sw=3.4,cartas=((5,41,'cv',-1,True),(-3,55,'ca',-1.5,True),(5,69,'cz',-2,True))), q(hf=(17,57),hb=(52,56),lean=-6,ext=1,st=1,sw=2.6,fx=junto(rastro('cv',-3,33,8,43),rastro('ca',-10,55,5,56),rastro('cz',-3,77,8,68),cartas((-8,29,'cv',-.9,1.05,True),(-17,55,'ca',-1.57,1.05,True),(-8,81,'cz',-2.2,1.05,True)))),
]
def quadro(p,giro=None,extra=None,dor=False):
    OLHO[0],k=p; k=dict(k); f=k.pop('fx',None); B.GIRO[0]=giro; DOR[0]=dor or OLHO[0]=='dor'
    def fx(c):
        if f: f(c)
        if extra: B.GIRO[0]=None; extra(c)
    im=M.corpo('s',dict(k,fx=fx,**M.G)); B.GIRO[0]=None; OLHO[0]=''; DOR[0]=False
    return im
def derrota():
    """o baralho cai, e do chao ele levanta uma carta: enfim pede ajuda"""
    a=quadro(q('dor',hf=(22,66),hb=(46,66),leque=-1.3,lean=-1,bob=5,st=.6,sw=.4),None,cartas((8,62,'ca',.6,.9,False)))
    b=quadro(q('fecha',hf=(26,68),hb=(40,68),lean=-6,bob=11,st=.7),None,cartas((12,82,'cv',1.2,.9,False),(4,74,'ca',-.5,.9,False),(16,66,'cz',.4,.9,False)),True)
    chao=cartas((-4,90,'ca',1.57,.8,False),(-14,89,'cv',1.4,.8,False),(4,88,'cz',1.9,.8,False))
    m=quadro(q('fecha',hf=(26,58),hb=(56,60),st=.3,sw=1),B.gira(64,91,48,-16,-11),chao,True)
    d=quadro(q('fecha',hf=(13,57),hb=(48,68),ext=1,st=.2),B.gira(64,91,90,-36,-15),chao,True)
    return [a,b,m,d]
def vitoria():
    """os dois bracos para cima, leque aberto e cartas voando"""
    V=dict(hf=(21,46),hb=(59,46),leque=-.3,bob=-1,st=.5)
    return [quadro(q(hf=(25,61),hb=(46,63),leque=-.4,bob=2,st=.5)),
     quadro(q('feliz',**V,sw=1.2,cartas=((66,32,'cv',.5,False),(5,26,'cz',-.6,False),(60,18,'ca',-.3,True)))),
     quadro(q('feliz',**V,sw=2,cartas=((69,27,'cv',1.1,False),(2,19,'cz',-.1,True),(62,12,'ca',.3,False))))]
def folha(luz='ca',ponta=None):
    LUZ[0]=luz; return B.enfileira([quadro(p) for p in QUADROS]+derrota()+vitoria())
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    folha().save(f'{saida}/herois/pedro_batalha.png')
