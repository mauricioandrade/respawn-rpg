"""Folha de batalha longa do Dodo, com a espada comum e com as tres forjadas, na ordem de quadros de binga_luta.py.
Uso: python3 tools/dodo_luta.py [pasta de assets]"""
import sys
import armas, binga_luta as B
from armas import *
COR={'':'st','furia':'brs','guarda':'frio','oficio':'dou'}
OLHO=['']; ESPADA=[True]; o_eyes,o_sword=H.eyes,armas.sword
def cor(l): r=COR[armas.AGORA[0]]; return r,min(l+(r=='st'),len(R[r])-1)
def sword(c,h,a):
    if ESPADA[0]: o_sword(c,h,a)
H.sword=sword
def eyes(c,who,v,y,blink=False):
    if not OLHO[0] or who!='dodo' or v!='s': return o_eyes(c,who,v,y,blink)
    k={'k':('hrD',0)}
    f={'fecha':(['..','..','kk','..'],['...','...','kkk','...']),'dor':(['k.','.k','k.','..'],['..k','kk.','..k','...']),
       'feliz':(['..','k.','.k','..'],['...','.k.','k.k','...'])}[OLHO[0]]
    c.stamp(31,y,f[0],k); c.stamp(37,y,f[1],k)
H.eyes=eyes
def arco(hx,hy,r0,r1,a0,a1,cauda=.5,niveis=(2,3,4,5)):
    """rastro da lamina: fino no comeco, largo no fim"""
    def f(c):
        for (k0,k1),l in zip(((r0,r1),(r0+4,r1-.8),(r0+8,r1-1.6),(r0+12,r1-2.4)),niveis):
            n=18; fo=[];de=[]
            for i in range(n+1):
                u=i/n; a=a0+(a1-a0)*u; d=(k1-k0)*u**cauda
                fo.append((hx+math.sin(a)*k1,hy-math.cos(a)*k1)); de.append((hx+math.sin(a)*(k1-d),hy-math.cos(a)*(k1-d)))
            c.flat(c.poly(fo+de[::-1],False),*cor(l))
    return f
def brilho(x,y,g=1):
    """estrela de quatro pontas na lamina"""
    def f(c):
        for i in range(-2*g,2*g+1):
            l=5 if abs(i)<=g else 3; c.px(x+i,y,*cor(l)); c.px(x,y+i,*cor(l))
    return f
def faiscas(*ps): return lambda c:[c.px(x,y,*cor(l)) for x,y,l in ps]
junto=B.junto
def q(olho='',**p): return olho,p
GUARDA=dict(hf=(29,64),wa=-.55,hb=(46,63),st=.5)
QUADROS=[
 q(**GUARDA,sw=.5), q(**GUARDA,sw=1), q(**GUARDA,bob=1,sw=.7), q(**GUARDA,bob=1,sw=.1), q('fecha',**GUARDA,sw=1),
 # preparo: abaixa, puxa a espada, leva para tras da cabeca
 q(hf=(31,62),wa=-.25,lean=1,stf=1,st=.45,sw=0,bob=1,hb=(46,62)), q(hf=(26,49),wa=.12,lean=3,stf=1,st=.3,sw=-.5,hb=(47,60)), q(hf=(47,46),wa=1.1,lean=6,stf=1,st=.2,sw=-1.4,hb=(49,58)),
 # golpe e fim do golpe
 q(hf=(23,59),wa=-1.5,lean=-6,stf=1,ext=1,st=1,sw=2.6,hb=(52,58),fx=arco(23,59,12,38,-.1,-1.42)),
 q(hf=(25,67),wa=-2.25,lean=-6,stf=1,ext=1,st=1,sw=3.2,hb=(53,60),fx=arco(25,67,26,38,-1.3,-2.2,.8,(2,3,4,5))),
 q(hf=(27,67),wa=-1.7,lean=-3,stf=1,st=.8,sw=1.6,hb=(49,62)), q(hf=(28,65),wa=-1.05,lean=-1,stf=1,st=.6,sw=.2,hb=(47,63)),
 # dano
 q('dor',hf=(26,67),wa=-1.0,lean=7,st=-.5,stf=1,sw=-2,hb=(55,56)),
 # canalizando: o brilho sobe pela lamina
 q('fecha',hf=(23,50),wa=-.04,lean=1,stf=1,hb=(47,62),st=.4,sw=.4,fx=brilho(23,38)), q('fecha',hf=(23,49),wa=-.04,lean=1,stf=1,hb=(47,61),st=.4,sw=1.2,fx=junto(brilho(22,30),faiscas((15,40,3),(30,26,3)))),
 q('fecha',hf=(23,48),wa=-.04,lean=1,stf=1,hb=(47,60),st=.4,sw=1.9,fx=junto(brilho(22,21,2),faiscas((14,32,3),(31,18,3)))), q('fecha',hf=(23,49),wa=-.04,lean=1,stf=1,hb=(47,61),st=.4,sw=1,fx=junto(brilho(21,13,3),faiscas((13,24,3),(30,10,3)))),
 # solta
 q(hf=(21,53),wa=-1.15,lean=-6,stf=1,ext=1,st=1,sw=2.6,hb=(52,58),fx=junto(lambda c:c.flat(c.ell(-13,38,4.4),*cor(3)),lambda c:c.flat(c.ell(-13,38,3),*cor(5)),brilho(-13,38,4),faiscas((-20,31,4),(-6,30,4),(-19,46,3),(-7,47,3)))), q(hf=(22,54),wa=-1.15,lean=-5,stf=1,ext=1,st=.9,sw=1.5,hb=(51,59),fx=faiscas((-15,30,4),(-19,39,3),(-8,28,3),(-16,46,3))),
]
def quadro(p,giro=None,extra=None,espada=True):
    OLHO[0],k=p; B.GIRO[0]=giro; ESPADA[0]=espada; k=dict(k); f=k.pop('fx',None)
    def fx(c):
        if f: f(c)
        if extra: B.GIRO[0]=None; extra(c)
    im=H.hero('dodo','s',dict(k,fx=fx,size=(128,96),g=(24,0,1)))
    OLHO[0],B.GIRO[0],ESPADA[0]='',None,True
    return im
PX,PY=20,56   # onde a espada fica fincada
def derrota():
    fincada=lambda c:o_sword(c,(PX,PY),math.pi)
    a=quadro(q('dor',hf=(PX,PY-6),wa=math.pi,lean=-1,bob=6,stf=1,st=.5,sw=1,hb=(48,60)))
    b=quadro(q('fecha',hf=(PX,PY-12),wa=math.pi,lean=-5,bob=12,stf=1,st=.7,sw=.4,hb=(45,58)))
    m=quadro(q('fecha',hf=(30,62),hb=(50,60),st=.3,sw=-1),B.gira(64,91,48,-6,-10),fincada,False)
    d=quadro(q('fecha',hf=(33,68),hb=(47,66),st=.2,sw=-3.4),B.gira(64,91,90,-11,-14),fincada,False)
    return [a,b,m,d]
def vitoria():
    return [quadro(q('feliz',hf=(26,59),wa=-.3,bob=1,stf=1,hb=(47,62),st=.5,sw=-.4)),
     quadro(q('feliz',hf=(23,44),wa=-.14,bob=-1,stf=1,ext=1,hb=(49,61),st=.5,sw=2,fx=brilho(18,9,3))),
     quadro(q('feliz',hf=(23,43),wa=-.14,bob=-1,stf=1,ext=1,hb=(49,61),st=.5,sw=1.2,fx=junto(brilho(19,16),faiscas((12,6,4),(25,5,4)))))]
def quadros(): return [quadro(p) for p in QUADROS]+derrota()+vitoria()
def folha(caminho=''):
    armas.AGORA[0]=caminho; Q=quadros(); armas.AGORA[0]=''
    b=Image.new('RGBA',(128*len(Q),96)); [b.paste(f,(128*i,0)) for i,f in enumerate(Q)]
    return b
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for k in armas.CAMINHOS: folha(k).save(f"{saida}/herois/dodo{'_'+k if k else ''}_batalha.png")
