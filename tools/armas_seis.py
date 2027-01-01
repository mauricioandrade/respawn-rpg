"""Armas forjadas dos outros seis herois, uma por caminho: o icone da forja e as folhas do heroi com ela na mao.
Um heroi por processo, porque as rampas de cor deles tem nomes repetidos. Uso: python3 tools/armas_seis.py [pasta de assets] [heroi]"""
import sys, os, subprocess, importlib
from herois import *
SEIS=('gustavo','serginho','rael','mauricio','anderson','pedro')
SAIDA=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
if len(sys.argv)<3:
    os.makedirs(f'{SAIDA}/armas',exist_ok=True)
    sys.exit(max(p.wait() for p in [subprocess.Popen([sys.executable,os.path.abspath(__file__),SAIDA,q]) for q in SEIS]))
QUEM=sys.argv[2]; M=importlib.import_module(QUEM)
R.update(rub=hexs('3a0612 7a0f1e c02430 f0503a ff9a5c ffe0a0'),brs=hexs('7a1210 c8301c f4702a ffb648 ffe89a ffffff'),
 azo=hexs('0e1834 23406e 3f6ca6 6fa2d6 aed2f4 f0faff'),frio=hexs('17407c 2a78c8 58b4f0 9cdcff dcf6ff ffffff'),
 dou=hexs('5a2c08 a86414 e09c28 ffcc4c ffec9a fffce0'),mar=hexs('0a3a5c 12709c 28acd0 70dcec c4f8ff ffffff'),cin=hexs('2c2c3a 545668 8488a0 b8bcd0 e4e8f4'),prt=hexs('0a0a12 17171f 2a2a36 43434f 63636f'))
CAMINHOS=('','furia','guarda','oficio'); AGORA=['']
COR={'furia':'rub','guarda':'azo','oficio':'dou'}; LUZ={'furia':'brs','guarda':'frio','oficio':'dou'}
def troca(nome):
    """a funcao nova recebe o caminho; sem caminho, desenha a de sempre"""
    def d(f):
        velha=getattr(M,nome)
        def g(*a,**k): return f(AGORA[0],*a,**k) if AGORA[0] else velha(*a,**k)
        g.velha=velha; setattr(M,nome,g); return g
    return d
def pontos(h,a): t=rot(h,a); return t,(lambda *q:[t(*u) for u in q])

if QUEM=='gustavo':
    @troca('arco')
    def arco(k,c,h,a,puxa=0,flecha=True,cor='cr'):
        t,P=pontos(h,a); f=lambda u:t(-3.4+9.4*abs(u)**1.8,u*(22-puxa*.18)); pts=[f(u) for u in np.linspace(-1,1,17)]; n=t(6+puxa,0); r=COR[k]
        c.l([pts[0],n,pts[-1]],1.2 if k=='oficio' else .8,'mar' if k=='oficio' else 'lin',4 if k=='oficio' else 3)
        c.l(pts,{'furia':2.8,'guarda':4.2,'oficio':2.8}[k],r,2); c.l([(x-.5,y-.5) for x,y in pts[2:-2]],1,r,4)
        if k=='furia':      # farpas para fora e pontas em brasa
            for u in(-.78,-.5,.5,.78): x,y=f(u); q=rot((x,y),a); c.f([q(1,-2),q(-5,-3*(1 if u<0 else -1)),q(1,2)],'rub',.6,2,False)
            for i in(0,-1): c.e(*pts[i],1.8,1.8,'brs',1,2)
        if k=='guarda':     # chapas de aco rebitadas
            for u in(-.66,.66): c.e(*f(u),2.9,2.9,'st',1,3); c.px(*f(u),'azo',0)
            for i in(0,-1): c.e(*pts[i],2.2,2.2,'st',.8,2)
        if k=='oficio':     # roldanas nas pontas: a corda nao treme
            for i in(0,-1): c.e(*pts[i],3,3,'dou',.8,2); c.e(*pts[i],1.2,1.2,'mar',1,2)
        c.l(P((-3.4,-3.4),(-3.4,3.4)),3.4,{'furia':'prt','guarda':'st','oficio':'cob'}[k],2)
        if flecha:
            c.l([t(-15,0),n],1.2,'pal',2); c.f(P((-20,0),(-14,-2.6),(-14,2.6)),LUZ[k],1,2,False)
            for s in(-1,1): c.l(P((2.4+puxa,s*1.6),(5+puxa,s*1.2)),1,r,3)
if QUEM=='serginho':
    @troca('estilete')
    def estilete(k,c,h,a,e=1.):
        t,P=pontos(h,a); r=COR[k]
        if k=='furia':      # presa curva
            c.l(P((0,3.4),(0,-5)),3.2*e,'prt',3); c.f(P((-2,-5),(2.4,-5),(2.6,-11),(.4,-17),(-4.6,-22),(-2.4,-15),(-2.2,-10)),'rub',.4,2,False); c.l(P((1.2,-6),(1.2,-11),(-1,-17)),.9,'brs',4)
        if k=='guarda':     # lamina larga e escura, com guarda-mao
            c.f(P((-2.6,-5),(2.6,-5),(2.6,-16),(0,-21),(-2.6,-16)),'azo',.3,2,False); c.l(P((0,-6),(0,-17)),1,'azo',1); c.l(P((-4.4,-5),(4.4,-5)),2.2,'st',4); c.l(P((0,3.4),(0,-4)),3.2*e,'prt',3)
        if k=='oficio':     # o estilete de sempre, comprido e dourado
            c.f(P((-1.7,-5),(1.7,-5),(1.7,-18),(-1.7,-23)),'dou',1.4,2,False)
            for y in(-8,-11,-14,-17): c.l(P((-1.6,y),(1.6,y+1.2)),.7,'dou',1)
            c.l(P((0,3.4),(0,-5)),3.4*e,'lar',3); c.l(P((-.8,3),(-.8,-4.6)),1*e,'lar',5); c.px(*t(.6,-1),'dou',5)
if QUEM=='rael':
    @troca('serra')
    def serra(k,c,h,a,giro=0.):
        t,P=pontos(h,a); m=t(0,-15); r=COR[k]; c.l(P((0,5),(0,-9)),3,'pre',3); c.l(P((-.8,4),(-.8,-8)),.9,'pre',4)
        n,q1,q2={'furia':(9,8,13.4),'guarda':(16,9,11.4),'oficio':(7,7.4,14)}[k]; Q=[]
        for i in range(n):
            u=giro+2*math.pi*i/n; L=2*math.pi/n
            for d,q in((0,q1),(L*(.62 if k!='guarda' else .5),q2),(L*.8,q1)): Q.append((m[0]+q*math.cos(u+d),m[1]+q*math.sin(u+d)))
        c.f(Q,r,.6,3,False); c.flat(c.ell(*m,6.6),r,2); c.flat(c.ell(m[0]-.8,m[1]-.8,5),r,3)
        if k=='furia': m2=c.ell(*m,6.6)&~c.ell(*m,5.2); c.flat(m2,'brs',3)
        for i in range(3): u=giro+i*2.1; c.l([(m[0]+2.6*math.cos(u),m[1]+2.6*math.sin(u)),(m[0]+5.4*math.cos(u),m[1]+5.4*math.sin(u))],1,r,1)
        if k=='guarda':     # meia capa de ferro por cima do disco, com rebites
            C=[(12.6*math.cos(u),-15+12.6*math.sin(u)) for u in np.linspace(-.5,math.pi*.95-.5,9)]; c.l(P(*[(x,-30-y) for x,y in C]),3,'st',3)
            for x,y in C[1::3]: c.px(*t(x,-30-y),'st',6)
        c.f(P((-4,-7),(4,-7),(4.4,-13),(2.4,-18),(-2.4,-18),(-4.4,-13)),{'furia':'prt','guarda':'fer','oficio':'crm'}[k],.8,3); c.l(P((-2.6,-9.4),(2.6,-9.4)),1.1,LUZ[k],4); c.e(*m,1.9,1.9,LUZ[k],1.2)
if QUEM=='mauricio':
    @troca('martelo')
    def martelo(k,c,h,a):
        t,P=pontos(h,a); r=COR[k]; pau={'furia':'prt','guarda':'cin','oficio':'mad'}[k]
        c.l(P((0,9),(0,-19)),2.8,pau,2); c.l(P((-.7,8),(-.7,-18)),.9,pau,4); c.l(P((-1.6,9),(1.6,9)),2,r,3)
        if k=='furia':      # lamina maior, com dois dentes
            c.f(P((-3,-21),(-8,-24),(-13.4,-31),(-14,-25),(-16.6,-19),(-14,-13),(-13.4,-7),(-8,-14),(-3,-16)),'rub',-.4,3,False); c.l(P((-13.2,-30),(-14,-24),(-16,-19),(-14,-14),(-13.2,-8)),1.4,'brs',4)
            c.f(P((-4,-24),(8,-24),(8,-13),(-4,-13)),'prt',.8,5,False); fx=((-2.6,'rub'),(6.6,'rub'))
        if k=='guarda':     # cabeca pesada dos dois lados, lamina curta
            c.f(P((-6,-25),(-11,-27),(-13,-18.6),(-11,-10),(-6,-12)),'azo',.2,3,False); c.l(P((-11,-26),(-12.8,-18.6),(-11,-11)),1.4,'azo',5)
            c.f(P((-6,-26),(10,-26),(10,-11),(-6,-11)),'azo',.2,5,False); fx=((-4.4,'st'),(2,'st'),(8.4,'st'))
        if k=='oficio':     # malhete de ouro com a balanca gravada
            c.f(P((-3,-21),(-8,-23),(-12.4,-28),(-14.4,-19),(-12.4,-9.4),(-8,-14.6),(-3,-16)),'dou',-.6,3,False); c.l(P((-12.2,-27),(-14,-19),(-12.2,-10.4)),1.5,'lin',4)
            c.f(P((-4,-25),(9,-25),(9,-12),(-4,-12)),'dou',.8,5,False); fx=((-2.8,'crm'),(7.8,'crm')); c.l(P((0,-20.6),(5,-20.6)),1,'dou',0); c.l(P((2.5,-22),(2.5,-15)),1,'dou',0); [c.l(P((x-1,-18),(x+1,-18)),1,'dou',0) for x in(0,5)]
        for x,q in fx: c.l(P((x,-24.6 if k!='guarda' else -25.6),(x,-12.6 if k!='guarda' else -11.4)),1.8,q,3)
if QUEM=='anderson':
    def bico(k,c,x,y,a):
        """pistola de tinta: o cartucho em cima, o cano para a frente e a mangueira ate as costas"""
        t,P=pontos((x,y),a); r=COR[k]
        c.l(P((3,5),(8,10),(14,8)),1.6,'luv',2)
        c.f(P((-1,1),(3.4,1),(5,8),(1,8)),'luv',.8,2,False); c.f(P((-6,-3.4),(5,-3.4),(5.6,2.6),(-6,2.6)),r,.4,3,False)
        for i,q in enumerate(M.TINTAS): c.f(P((-3.6+i*3,-8),(-1.2+i*3,-8),(-1.2+i*3,-3),(-3.6+i*3,-3)),q,.8,2,False)
        if k=='furia': c.l(P((-6,-.4),(-12,-.4)),3,'prt',3); c.fill(c.poly(P((-12,-3),(-19,-.6),(-12,2.4))),'brs',3,bias=.4,dith=0,edge=False)
        if k=='guarda': c.l(P((-6,-.4),(-12,-.4)),3.4,'st',4); c.f(P((-7,-9),(-9.6,-7.6),(-10.2,-.4),(-9.6,6.6),(-7,8)),'azo',.9,2,False); c.l(P((-9,-6.4),(-9.4,5.6)),.9,'azo',5)
        if k=='oficio':
            for yy,q in((-2.6,'cia'),(1.8,'mag')): c.l(P((-6,yy),(-13,yy)),2.4,'dou',3); c.e(*t(-14,yy),1.6,1.6,q,1.2,2)
    @troca('frasco')
    def frasco(k,c,x,y,r,e=1.,a=0.):
        if e>1.02 and x<40: return bico(k,c,x,y+1.4,a+.2 if c.g[0] else a-.5)
        return frasco.velha(c,x,y,r,e,a)
if QUEM=='pedro':
    @troca('carta')
    def carta(k,c,x,y,r,a=0.,e=1.,brilho=False):
        t,P=pontos((x,y),a); q=lambda w,h:c.poly(P((-w*e,-h*e),(w*e,-h*e),(w*e,h*e),(-w*e,h*e)),False); b=COR[k]
        if brilho: c.flat(q(4.8,6.1),LUZ[k],3)
        c.flat(q(3.7,5),b,{'furia':1,'guarda':3,'oficio':3}[k]); c.flat(q(2.6,3.9),r,2); c.flat(c.poly(P((0,-2.3*e),(1.6*e,0),(0,2.3*e),(-1.6*e,0)),False),r,4)
        if k!='furia': [c.px(*t(s*3.2*e,z*4.4*e),b,5) for s in(-1,1) for z in(-1,1)]
        else: c.px(*t(-3.2*e,-4.4*e),'brs',3)
    @troca('leque')
    def leque(k,c,h,a=0.,e=.95):
        for i,r in enumerate((COR[k],)+M.CARTAS+(COR[k],)): u=a+(i-2)*.42; M.carta(c,*rot(h,u)(0,-7*e),r,u,e)

def arma(k,t=48):
    """so a arma, para a tela da forja"""
    AGORA[0]=k; c=S(t,t); z=lambda e:setattr(c,'g',(0,0,e)) or t/e/2
    if QUEM=='gustavo': m=z(1); M.arco(c,(m-4,m-4),.78,0,True)
    if QUEM=='serginho': m=z(1.35); M.estilete(c,(m-6,m+7),.7); M.estilete(c,(m+6,m+7),-.7)
    if QUEM=='rael': m=z(1.3); M.serra(c,(m-7.5,m+7.5),.78)
    if QUEM=='mauricio': m=z(1); M.martelo(c,(m-6,m+8),.6)
    if QUEM=='anderson': m=z(1.6); bico(k,c,m+2,m,0)
    if QUEM=='pedro': m=z(1.7); M.leque(c,(m,m+8),0)
    return c.out()
LONGAS=('gustavo','serginho','rael','mauricio')   # a luta destes sai de <nome>_luta.py, em 26 quadros
def folhas(k):
    AGORA[0]=k
    if QUEM in LONGAS: return sheet(M.anda),importlib.import_module(QUEM+'_luta').folha(LUZ[k],LUZ[k])
    luta=[dict(p) for p in M.LUTA]
    if QUEM=='anderson':      # em vez de arremessar o frasco, ele dispara
        luta[3].pop('alto'); luta[3].update(f=1,wa=0,fx=M.bolhas(((-7,50,3.4,'mag'),(-14,49,2.6,'cia'),(-20,51,2,'amr')))); luta[4].update(f=1,wa=0)
    b=Image.new('RGBA',(1152,96)); [b.paste(M.corpo('s',dict(p,**M.G)),(i*128,0)) for i,p in enumerate(luta)]
    return sheet(M.anda),b
if __name__=='__main__':
    for k in CAMINHOS[1:]:
        arma(k).save(f'{SAIDA}/armas/{QUEM}_{k}.png'); mapa,luta=folhas(k); mapa.save(f'{SAIDA}/herois/{QUEM}_{k}.png'); luta.save(f'{SAIDA}/herois/{QUEM}_{k}_batalha.png')
