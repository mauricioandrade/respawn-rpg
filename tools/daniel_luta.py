"""Folha de batalha longa do Daniel, com o grimorio comum e com os tres forjados, na ordem de quadros de binga_luta.py.
Uso: python3 tools/daniel_luta.py [pasta de assets]"""
import sys
import armas, binga_luta as B
from armas import *
COR={'':'tq','furia':'brs','guarda':'frio','oficio':'dou'}
OLHO=['']; ALMA=[None]; o_eyes=H.eyes
def cor(): return COR[armas.AGORA[0]]
def eyes(c,who,v,y,blink=False):
    if not OLHO[0] or who!='daniel' or v!='s': return o_eyes(c,who,v,y,blink)
    k={'k':('hr',0)}
    f={'fecha':(['..','..','kk','..'],['...','...','kkk','...']),'dor':(['k.','.k','k.','..'],['..k','kk.','..k','...']),
       'feliz':(['..','k.','.k','..'],['...','.k.','k.k','...'])}[OLHO[0]]
    c.stamp(31,y,f[0],k); c.stamp(37,y,f[1],k)
H.eyes=eyes
def espirito(c,x,y,s=1,fase=0,cara='',rastro=None):
    """o espirito: a barra balanca conforme a fase, e a cara muda"""
    r=cor()
    if rastro:      # (ponto de partida, ponto do meio): cauda que afina para tras
        (x0,y0),(x1,y1)=rastro
        for larg,l in((5.4,1),(3.6,2),(1.8,3)):
            e=[];d=[]
            for i in range(15):
                t=i/14; X=(1-t)**2*x0+2*t*(1-t)*x1+t*t*x; Y=(1-t)**2*y0+2*t*(1-t)*y1+t*t*(y+2*s)
                u,w=2*(1-t)*(x1-x0)+2*t*(x-x1),2*(1-t)*(y1-y0)+2*t*(y+2*s-y1); n=math.hypot(u,w) or 1; g=larg*s*t**.8
                e.append((X-w/n*g,Y+u/n*g)); d.append((X+w/n*g,Y-u/n*g))
            c.flat(c.poly(e+d[::-1],False),r,l)
    b=[(0,0,0),(1.2,-1,.8),(0,-2,0),(-1.2,-1,-.8)][fase%4]
    c.fill(c.poly([(x-6*s,y+1),(x-5.4*s,y-5*s),(x,y-8.4*s),(x+5.4*s,y-5*s),(x+6.4*s,y+2*s),(x+(8+b[0])*s,y+(8+b[1])*s),(x+4*s,y+6.6*s),(x+(3+b[0])*s,y+(11+b[2])*s),(x,y+7*s),(x-(3.6-b[0])*s,y+(9.4-b[2])*s),(x-5*s,y+5*s)]),r,6*s,bias=1,dith=0,edge=False)
    ol=[x-3*s,x+1.4*s]; yo=y-1.5*s
    if cara in('','bravo','susto'):
        for o in ol: c.flat(c.ell(o,yo,(1.25 if cara!='susto' else 1.6)*s,(1.9 if cara!='susto' else 2.3)*s),r,0)
    if cara=='bravo':
        c.l([(x-5*s,y-4.6*s),(x-1.6*s,y-3*s)],1.5*s,r,4); c.l([(x+3.6*s,y-4.6*s),(x+.2*s,y-3*s)],1.5*s,r,4)
        c.flat(c.ell(x-1*s,y+2.6*s,2*s,1.5*s),r,0)
    elif cara=='susto': c.flat(c.ell(x-.8*s,y+3*s,1.1*s,1.5*s),r,0)
    elif cara=='fecha':
        for o in ol: c.l([(o-1.3*s,yo),(o+1.3*s,yo)],1,r,0)
    elif cara=='feliz':
        for o in ol: c.l([(o-1.5*s,yo+1),(o,yo-1),(o+1.5*s,yo+1)],1,r,0)
        c.flat(c.ell(x-.8*s,y+2.4*s,1.9*s,1.3*s),r,0)
    elif cara=='triste':
        for o,k in zip(ol,(1,-1)): c.flat(c.ell(o,yo+.5,1.2*s,1.5*s),r,0); c.l([(o-1.6*s,yo-(1.6-k)*s),(o+1.6*s,yo-(1.6+k)*s)],1,r,1)
        c.l([(x-2*s,y+3.4*s),(x-.8*s,y+2.4*s),(x+.6*s,y+3.4*s)],1,r,0); c.px(x-3*s,y+2.4*s,'cob',4); c.px(x-3*s,y+3.4*s,'cob',5)
    else: c.flat(c.ell(x-1.2*s,y+2.4*s,1.3*s,.8*s),r,1)
def ghost(c,x,y,s=1,face=1):
    if ALMA[0]: espirito(c,**ALMA[0])
H.ghost=ghost
def faiscas(*ps): return lambda c:[c.px(x,y,cor(),l) for x,y,l in ps]
def q(alma,olho='',livro=None,**p): return alma,olho,livro,p
def A(x,y,s=.95,f=0,cara='',rastro=None): return dict(x=x,y=y,s=s,fase=f,cara=cara,rastro=rastro)
GUARDA=dict(hf=(28,61),hb=(48,63)); AR=(20,64)
QUADROS=[
 q(A(62,30,f=0),**GUARDA), q(A(62.6,28.4,f=1),**GUARDA,sw=.5), q(A(62,27.4,f=2),**GUARDA,bob=1,sw=.2), q(A(61.4,28.8,f=3),**GUARDA,bob=1,sw=-.3), q(A(62.6,28.4,f=1,cara='fecha'),'fecha',**GUARDA,sw=.5),
 # preparo: chama o espirito, ergue a mao, aponta
 q(A(58,24,1,1),hf=(29,57),hb=(48,63),lean=1,bob=1,sw=-.3), q(A(55,14,1.1,2,'bravo'),hf=(24,47),hb=(49,62),lean=3,sw=-.8), q(A(60,13,1.25,3,'bravo'),hf=(27,38),hb=(50,61),lean=5,sw=-1.3),
 # o espirito mergulha e acerta
 q(A(3,46,1.5,1,'bravo',((44,10),(14,8))),hf=(20,56),hb=(51,60),lean=-6,ext=1,st=.9,sw=2), q(A(-5,58,1.4,2,'bravo',((6,22),(-6,36))),hf=(20,60),hb=(52,60),lean=-6,ext=1,st=.9,sw=2.6,fx=faiscas((-19,48,4),(-16,42,3),(-20,64,3),(6,66,3),(-14,72,4))),
 # volta para perto dele
 q(A(12,28,1.1,3,'',((-4,44),(-4,32))),hf=(24,62),hb=(50,62),lean=-3,st=.6,sw=1.2), q(A(44,13,1,0,'',((18,16),(30,8))),hf=(27,62),hb=(49,63),lean=-1,st=.3,sw=.2),
 q(A(68,21,1,1,'susto'),'dor',hf=(27,51),hb=(55,57),lean=7,st=-.5,sw=-1.6,bk=0),
 # canaliza: as maos sobem, o espirito cresce
 q(A(63,20,1,0,'fecha'),'fecha',AR,hf=(27,45),hb=(53,47),lean=1,bk=0,fx=faiscas((20,40,3),(58,40,3))), q(A(62,16,1.12,1,'fecha'),'fecha',AR,hf=(26,42),hb=(54,44),lean=1,sw=.7,bk=0,fx=faiscas((22,32,4),(17,48,3),(57,33,3))),
 q(A(61,13,1.25,2),'fecha',AR,hf=(26,40),hb=(54,42),lean=1,sw=1.1,bk=0,fx=faiscas((18,28,3),(28,26,4),(14,44,2),(52,30,3))), q(A(62,15,1.16,3),'fecha',AR,hf=(26,42),hb=(54,44),lean=1,sw=.4,bk=0,fx=faiscas((24,22,3),(14,36,3),(49,27,2))),
 q(A(2,30,1.5,1,'bravo',((40,6),(20,6))),hf=(17,54),hb=(27,49),lean=-6,ext=1,st=.9,sw=2.4,bk=0), q(A(-3,27,1.35,2,'bravo'),hf=(18,55),hb=(28,50),lean=-5,ext=1,st=.8,sw=1.3,bk=0,fx=faiscas((-18,22,4),(-16,36,3),(12,18,3))),
]
def quadro(p,giro=None,extra=None):
    alma,OLHO[0],livro,k=p; k=dict(k); f=k.pop('fx',None); forjado=armas.AGORA[0]
    ALMA[0]=alma; B.GIRO[0]=giro; 
    if forjado: k['bk']=0
    def fx(c):
        if f: f(c)
        if extra: B.GIRO[0]=None; extra(c)
    im=armas.o_hero('daniel','s',dict(k,fx=fx,size=(128,96),g=(24,0,1)))
    B.GIRO[0]=None
    if forjado and not livro: livro=(k['hf'][0]-9,k['hf'][1]-3+k.get('bob',0)+(9 if k.get('ext') else 0))
    if livro and not extra:
        c=S(128,96); c.g=(24,0,1); armas.book(c,*livro); im.alpha_composite(c.out())
    OLHO[0],ALMA[0]='',None
    return im
def solto(x,y,g):
    """o livro caindo, girado"""
    def f(c):
        B.GIRO[0]=B.gira(x+24,y,g); armas.book(c,x,y); B.GIRO[0]=None
    return f
def derrota():
    a=quadro(q(A(60,32,.95,1,'susto'),'dor',hf=(33,58),hb=(47,60),lean=0,bob=6,st=.3,sw=.6))
    b=quadro(q(A(56,26,.95,2,'susto'),'fecha',hf=(25,65),hb=(38,64),lean=-5,bob=12,st=.5,sw=.8))
    m=quadro(q(None,'fecha',hf=(30,58),hb=(52,58),sw=.6,bk=0),B.gira(64,91,48,-28,-10),B.junto(lambda c:espirito(c,10,24,.95,3,'susto'),solto(0,56,-.5*57)))
    d=quadro(q(None,'fecha',hf=(34,67),hb=(47,66),sw=-2,bk=0),B.gira(64,91,90,-52,-13),B.junto(lambda c:espirito(c,42,50,.95,0,'triste'),lambda c:armas.book(c,84,86)))
    return [a,b,m,d]
def vitoria():
    return [quadro(q(A(50,12,1,1,'feliz'),'feliz',hf=(28,56),hb=(48,63),bob=1,sw=-.3)),
     quadro(q(A(11,30,1.1,2,'feliz'),'feliz',(8,62) if armas.AGORA[0] else None,hf=(23,38),hb=(48,62),bob=-1,ext=1,sw=.9,fx=faiscas((20,28,4),(15,44,3),(26,30,3)))),
     quadro(q(A(9,26,1.1,0,'feliz'),'feliz',(8,61) if armas.AGORA[0] else None,hf=(23,39),hb=(48,62),sw=.3))]
def quadros(): return [quadro(p) for p in QUADROS]+derrota()+vitoria()
def folha(caminho=''):
    armas.AGORA[0]=caminho; Q=quadros(); armas.AGORA[0]=''
    b=Image.new('RGBA',(128*len(Q),96)); [b.paste(f,(128*i,0)) for i,f in enumerate(Q)]
    return b
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for k in armas.CAMINHOS: folha(k).save(f"{saida}/herois/daniel{'_'+k if k else ''}_batalha.png")
