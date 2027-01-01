"""Folha de batalha longa do Serginho. Os estiletes forjados saem de armas_seis.py, que troca o estilete e chama folha().
Uso: python3 tools/serginho_luta.py [pasta de assets]"""
import sys
import serginho as M, luta_longa as B
from serginho import *
LUZ=['st']; OLHO=['']; o_estilete,o_cabeca=M.estilete,M.cabeca; M.S=B.G
def estilete(c,h,a,k=1.):
    if a is not None: o_estilete(c,h,a,k)      # angulo None: a mao esta vazia
M.estilete=estilete
def cabeca(c,v,o):
    o_cabeca(c,v,o)
    if not OLHO[0] or v!='s': return
    X,Y=round(o[0]),round(o[1])
    for x in(31,32,36,37,38):
        for y in(38,39,40): c.px(x+X,y+Y,sk,4 if x<37 else 3)
    f={'fecha':(['..','..','kk'],['...','...','kkk']),'dor':(['k.','.k','k.'],['..k','kk.','..k']),'feliz':(['..','k.','.k'],['...','.k.','k.k'])}[OLHO[0]]
    c.stamp(31+X,38+Y,f[0],{'k':(hr,0)}); c.stamp(36+X,38+Y,f[1],{'k':(hr,0)})
M.cabeca=cabeca
def L(n): return LUZ[0],min(n+(LUZ[0]=='st'),len(R[LUZ[0]])-1)
def corte(cx,cy,r,a0,a1,w=5):
    """risco curvo, fino nas pontas"""
    def f(c):
        for g,l in((1,2),(.62,4),(.3,5)):
            fo=[];de=[]
            for i in range(19):
                u=i/18; a=a0+(a1-a0)*u; d=w*g*math.sin(math.pi*u)**.7/2
                fo.append((cx+math.cos(a)*(r+d),cy+math.sin(a)*(r+d))); de.append((cx+math.cos(a)*(r-d),cy+math.sin(a)*(r-d)))
            c.flat(c.poly(fo+de[::-1],False),*L(l))
    return f
def brilho(x,y,g=1):
    def f(c):
        for i in range(-2*g,2*g+1):
            l=5 if abs(i)<=g else 3; c.px(x+i,y,*L(l)); c.px(x,y+i,*L(l))
    return f
def faiscas(*ps): return lambda c:[c.px(x,y,*L(l)) for x,y,l in ps]
def risco(*ps): return lambda c:[c.l([(x0,y),(x1,y)],w,*L(l)) for x0,x1,y,w,l in ps]
def etiqueta(x,y,a=0.):
    """a etiqueta de promocao que persegue o repositor"""
    def f(c):
        t=rot((x,y),a); m=c.flat(c.poly([t(-8,-5),t(5,-5),t(8.6,0),t(5,5),t(-8,5)],False),'au',4); c.l([t(-8,4.6),t(5,4.6)],1,'au',2,m)
        c.flat(c.ell(*t(5,0),1.1),'cafe',0); c.l([t(-5.6,2.4),t(.6,-2.6)],1.2,'crm',2); c.flat(c.ell(*t(-5,-2),1.1),'crm',2); c.flat(c.ell(*t(.2,2),1.1),'crm',2)
    return f
junto=B.junto
def q(olho='',**p): return olho,p
GUARDA=dict(st=.7,lean=-1,wb=-1.3,hb=(43,58))
QUADROS=[
 q(**GUARDA,hf=(25,61),wa=-1.1,sw=.7), q(**GUARDA,hf=(25,61),wa=-1.05,sw=1.3), q(**GUARDA,hf=(25,61),wa=-1.0,bob=1,sw=.9), q(**GUARDA,hf=(25,61),wa=-1.05,bob=1,sw=.2), q('fecha',**GUARDA,hf=(25,61),wa=-1.05,sw=1.3),
 # preparo: agacha e puxa as duas laminas para tras
 q(hf=(30,60),wa=-.6,hb=(45,58),wb=-.6,lean=0,bob=3,st=.6,sw=.2), q(hf=(40,54),wa=.5,hb=(50,57),wb=.3,lean=3,bob=3,st=.4,sw=-.6), q(hf=(45,52),wa=1.0,hb=(53,57),wb=.8,lean=6,bob=4,st=.6,sw=-1.3),
 # primeiro corte de cima, segundo de baixo: um X
 q(hf=(18,60),wa=-1.7,hb=(29,65),wb=-1.9,lean=-8,ext=1,bob=1,st=1.1,sw=3,fx=junto(corte(22,40,30,2.75,1.35,7),risco((56,72,58,1,2),(60,80,66,.8,2)))),
 q(hf=(21,50),wa=-.9,hb=(25,62),wb=-1.5,lean=-7,ext=1,st=1.1,sw=3.2,fx=junto(corte(24,74,31,3.45,4.75,6),corte(22,40,30,2.45,1.75,2.6),faiscas((-12,46,4),(-15,62,3),(-4,38,3)))),
 q(hf=(23,57),wa=-1.3,hb=(37,61),wb=-1.6,lean=-4,st=.9,sw=1.6), q(hf=(24,60),wa=-1.15,hb=(41,59),wb=-1.4,lean=-2,st=.8,sw=.4),
 q('dor',hf=(25,55),wa=-.5,hb=(53,55),wb=1.0,lean=7,st=-.5,sw=-1.8),
 # o estilete gira na mao
 q('fecha',hf=(21,49),wa=-.2,hb=(45,60),wb=-.4,lean=1,st=.5,sw=.6), q('fecha',hf=(21,48),wa=-1.8,hb=(45,60),wb=-.4,lean=1,st=.5,sw=1.3,fx=corte(21,48,15,4.6,3.0,2.4)),
 q('fecha',hf=(21,48),wa=-3.35,hb=(45,60),wb=-.4,lean=1,st=.5,sw=1.8,fx=junto(corte(21,48,15,3.0,1.4,2.4),faiscas((8,34,4),(28,30,3)))), q('fecha',hf=(21,49),wa=-4.9,hb=(45,60),wb=-.4,lean=1,st=.5,sw=1,fx=junto(corte(21,49,15,1.4,-.2,2.4),brilho(10,36))),
 # solta
 q(hf=(18,53),wa=-1.5,hb=(51,52),wb=1.0,lean=-6,ext=1,st=1.1,sw=3,fx=junto(risco((-22,0,53,2.6,3),(-22,-2,53,1,5),(-16,4,48,.9,3),(-16,4,58,.9,3)),brilho(-1,53,3))),
 q(hf=(19,54),wa=-1.5,hb=(50,54),wb=.8,lean=-5,ext=1,st=1,sw=1.8,fx=junto(risco((-23,-12,53,1,4)),faiscas((-14,46,4),(-6,60,3),(-18,61,3)))),
]
def quadro(p,giro=None,extra=None):
    OLHO[0],k=p; k=dict(k); f=k.pop('fx',None); B.GIRO[0]=giro
    def fx(c):
        if f: f(c)
        if extra: B.GIRO[0]=None; extra(c)
    im=M.corpo('s',dict(k,fx=fx,**M.G)); B.GIRO[0]=None; OLHO[0]=''
    return im
def derrota():
    """os estiletes fincam no chao, e uma etiqueta de promocao cai em cima dele"""
    a=quadro(q('dor',hf=(27,64),wa=-2.3,hb=(44,64),wb=-2.3,lean=0,bob=6,st=.5,sw=1,))
    b=quadro(q('fecha',hf=(25,66),wa=None,hb=(40,66),wb=None,lean=-6,bob=12,st=.7,sw=.4),None,lambda c:(o_estilete(c,(-10,73),math.pi+.15)))
    def chao(c): o_estilete(c,(-10,73),math.pi+.15); o_estilete(c,(76,73.6),math.pi-.3)
    def ar(c): o_estilete(c,(-10,73),math.pi+.15); o_estilete(c,(62,22),.9); etiqueta(18,20,-.5)(c)
    m=quadro(q('fecha',hf=(29,58),wa=None,hb=(53,58),wb=None,st=.3,sw=-1),B.gira(64,91,48,-20,-9),ar)
    d=quadro(q('fecha',hf=(33,68),wa=None,hb=(47,67),wb=None,st=.2,sw=-3),B.gira(64,91,90,-46,-15),lambda c:(chao(c),etiqueta(26,62,-.12)(c)))
    return [a,b,m,d]
def vitoria():
    """joga o estilete para cima e pega"""
    return [quadro(q(hf=(25,58),wa=-.5,hb=(47,60),wb=-.3,bob=2,st=.5,sw=-.3)),
     quadro(q('feliz',hf=(22,48),wa=None,hb=(48,62),wb=-.3,bob=-1,ext=1,st=.5,sw=1.5,fx=junto(lambda c:o_estilete(c,(13,28),-2.3),corte(13,28,13,2.4,1,2)))),
     quadro(q('feliz',hf=(22,47),wa=None,hb=(48,62),wb=-.3,bob=-1,ext=1,st=.5,sw=.8,fx=junto(lambda c:o_estilete(c,(17,19),-.5),corte(17,19,13,3.2,4,2),brilho(8,4))))]
def folha(luz='st',ponta=None):
    LUZ[0]=luz; return B.enfileira([quadro(p) for p in QUADROS]+derrota()+vitoria())
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    folha().save(f'{saida}/herois/serginho_batalha.png')
