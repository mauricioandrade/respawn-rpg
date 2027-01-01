"""Lugares escondidos (M5): cinco esconderijos, fechados e abertos, a marca na parede e o que o Expedito deixou.
Uso: python3 tools/lugares.py [pasta de saida, padrao assets/]"""
import sys
from castelo import *

def marca(c,x,y,r='bone',l=4):
    """a marca dele, igual nos cinco lugares: uma seta de retorno riscada a mao"""
    for k,w in((0,3.2),(l,1.3)): _marca(c,x,y,r,k,w)
def _marca(c,x,y,r,l,w):
    c.l([(x+4,y-5),(x-3,y-5),(x-5,y-3),(x-5,y),(x-3,y+2),(x+4,y+2)],w,r,l); c.l([(x+1,y-1),(x+5,y+2),(x+1,y+5)],w,r,l)

def vao(i):
    """1I: barranco de pedra com um vao tapado por pedra, raiz e tabuas, 96x72"""
    c=S(96,72)
    for x,y,a,b,t in((13,54,14,18,-.3),(83,54,14,18,-.5),(16,31,15,15,.2),(80,31,15,15,0),(33,15,16,13,.3),(62,14,18,13,.1)): c.e(x,y,a,b,'st',t,7)
    c.flat(c.poly([(23,71),(23,40),(31,27),(48,22),(65,27),(73,40),(73,71)],False),'coal',0)
    for x,y,a in((16,18,9),(40,4,11),(70,4,10),(86,20,7)): c.e(x,y,a,3.4,'mus',.4,3)
    for p in([(4,30),(6,38),(4,46)],[(91,28),(89,38),(92,48)]): c.l(p,1.6,'mus',2)
    marca(c,82,40)
    if i:
        c.f([(24,71),(25,60),(48,56),(71,60),(72,71)],'st',-1.3,4); c.e(16,65,12,7,'st',.5,6)
        c.f([(70,70),(90,62),(92,66),(73,71)],'mad',.8,2,False); c.l([(26,38),(28,46),(26,52)],1.8,'bo',2); c.l([(70,38),(68,47)],1.8,'bo',2); return c.out()
    for y,d in((34,2),(46,-2)): c.f([(22,y+d),(74,y-d),(74,y-d+8),(22,y+d+8)],'mad',.9,2.4,False); [c.px(x,y+4,'fer',4) for x in(27,69)]
    c.e(48,60,20,13,'st',.7,8); c.l([(40,54),(45,59),(43,65)],1.2,'st',1)
    for p in([(30,24),(34,36),(29,48),(33,60)],[(64,24),(60,34),(66,44),(62,54),(67,68)],[(46,22),(50,32),(47,42)]): c.l(p,2.6,'bo',2); c.l([(x-.6,y) for x,y in p],1,'bo',4)
    return c.out()

def porao(i):
    """2A: porta do porao encostada na parede da casa, 80x56; duas folhas de madeira num batente de pedra"""
    c=S(80,56); c.f([(0,55),(7,8),(73,8),(80,55)],'st',.2,5,False); c.flat(c.poly([(8,51),(13,13),(67,13),(72,51)],False),'coal',0)
    if i:
        for k in range(4): c.f([(14+k*1.5,46-k*8),(66-k*1.5,46-k*8),(66-k*1.5,51-k*8),(14+k*1.5,51-k*8)],'st',.1-k*.5,2,False)
        for s in(-1,1): c.f([(40+s*29,13),(40+s*39,4),(40+s*39,42),(40+s*33,51)],'mad',.2 if s<0 else -.6,2,False); c.l([(40+s*31,24),(40+s*39,16)],1.6,'fer',3)
    else:
        for s in(-1,1):
            c.f([(40+s*.5,13),(40+s*27,13),(40+s*32,51),(40+s*.5,51)],'mad',.5,2.4,False)
            for k in(9,18): c.l([(40+s*k,14),(40+s*k*1.18,50)],1,'mad',1)
            for y in(20,42): c.l([(40+s*4,y),(40+s*(27+y*.07),y)],2.4,'fer',3)
        c.l([(36,31),(44,31)],2.6,'st',4); c.f([(36,31),(44,31),(44,38),(36,38)],'lat2',.4,2,False); c.px(40,34,'coal',0)
    marca(c,20 if not i else 73,33 if not i else 27); return c.out()

def conteiner(i):
    """3F: conteiner vermelho meio enterrado na areia, 120x72"""
    c=S(120,72); c.f([(6,70),(2,16),(112,6),(118,70)],'mol2',-.2,4,False)
    for k in range(5): c.l([(9+k*8,18-k*.7),(12+k*8,68)],2,'mol2',1); c.l([(11+k*8,18-k*.7),(14+k*8,68)],1,'mol2',3)
    c.l([(2,16),(112,6)],3,'fer',3); c.f([(50,64),(50,14),(110,9),(114,64)],'fer',.1,3,False)
    for x,y,a in((26,26,4),(40,46,5),(18,48,3)): c.e(x,y,a,a*.7,'fer',.4,2)
    if i:
        c.flat(c.poly([(54,64),(54,18),(106,13),(110,64)],False),'coal',0); c.f([(41,66),(42,20),(54,17),(54,66)],'mol2',.8,3,False); c.l([(47,21),(47,64)],1.4,'st',3); c.f([(106,13),(118,18),(119,66),(110,66)],'mol2',-.7,3,False); c.f([(54,66),(58,57),(80,54),(108,58),(110,66)],'arn',-.9,4)
    else:
        c.f([(54,64),(54,18),(80,15),(81,64)],'mol2',.6,3,False); c.f([(82,64),(81,15),(106,13),(110,64)],'mol2',.3,3,False)
        for x in(61,74,88,101): c.l([(x,20),(x+1,60)],1.8,'st',3)
        c.l([(70,38),(96,36)],3,'fer',4); c.f([(77,36),(87,36),(87,45),(77,45)],'lat2',.3,2,False); c.px(82,40,'coal',0)
    marca(c,28,37); monte(c,22,64,26,12); monte(c,62,67,34,6); monte(c,104,65,20,10); return c.out()

def guarda_volumes(i):
    """4A: guarda-volumes de metal, doze portinhas e uma emperrada, 72x72"""
    c=S(72,72); c.f([(1,1),(71,1),(71,67),(1,67)],'ped',.2,3,False); [c.f([(x,66),(x+8,66),(x+8,71),(x,71)],'ped',-1,2,False) for x in(4,60)]; c.f([(1,1),(71,1),(71,6),(1,6)],'ped',1.4,2,False)
    for l in range(3):
        for k in range(4):
            x,y=4+k*16.5,9+l*19
            if (k,l)==(2,1): continue
            c.f([(x,y),(x+14,y),(x+14,y+17),(x,y+17)],'aco',.6,2,False); c.l([(x+3,y+4),(x+8,y+4)],1,'aco',1); c.px(x+11,y+10,'lat2',4); c.px(x+11,y+11,'lat2',2)
    x,y=37,28
    if i: c.flat(c.poly([(x,y),(x+15,y),(x+15,y+17),(x,y+17)],False),'coal',0); c.l([(x,y+16),(x+15,y+16)],1.2,'ped',2); c.f([(x+13,y),(x+25,y+3),(x+25,y+21),(x+13,y+17)],'fer',.8,2,False); marca(c,x+19,y+11)
    else:
        c.f([(x,y-1),(x+14,y+1),(x+14,y+18),(x,y+16)],'fer',.9,2,False); c.l([(x+2,y+2),(x+12,y+3)],1,'fer',4); marca(c,x+6,y+10); c.l([(x+13,y+8),(x+13,y+12)],1.6,'lat2',4)
    return c.out()

def armario_firma(i):
    """5E: o armario de funcionario sem nome na plaqueta, entre dois vizinhos trancados, 72x80"""
    c=S(72,80); c.f([(1,1),(71,1),(71,79),(1,79)],'bas',.2,3,False)
    for k in range(3):
        x=4+k*22; aberto=i and k==1
        if aberto:
            c.flat(c.poly([(x,4),(x+20,4),(x+20,76),(x,76)],False),'coal',0); c.l([(x,22),(x+20,22)],1.8,'bas',3); c.l([(x+2,10),(x+18,10)],1.2,'aco',3); continue
        c.f([(x,4),(x+20,4),(x+20,76),(x,76)],'carp',.3 if k!=1 else .9,3,False); [c.l([(x+5,y),(x+15,y)],1.2,'carp',0) for y in(10,13,16)]
        c.f([(x+4,22),(x+16,22),(x+16,28),(x+4,28)],'lat2',.4,1.5,False)
        if k!=1: c.l([(x+6,25),(x+14,25)],1,'coal',1)
        c.f([(x+15,40),(x+18,40),(x+18,48),(x+15,48)],'aco',1.2,2,False)
        if k!=1: c.e(x+16.5,51,2.4,2.4,'lat2',.3,2)
        else: marca(c,x+9,58)
    if i: c.f([(46,4),(58,8),(58,79),(46,76)],'carp',.9,2,False); c.f([(49,24),(55,26),(55,31),(49,29)],'lat2',.4,1.5,False); marca(c,52,58)
    return c.out()

def marmita():
    """marmita de lata com alca e o pano dobrado por cima, 40x32"""
    c=S(40,32); c.f([(4,13),(36,13),(34,29),(6,29)],'aco',1.1,4,False); c.l([(5,18),(35,18)],1.2,'aco',1); c.f([(3,10),(37,10),(37,15),(3,15)],'aco',1.9,2,False)
    for x in(4,33): c.f([(x,13),(x+3,13),(x+3,21),(x,21)],'lat2',.5,1.5,False)
    c.f([(9,5),(31,4),(34,10),(29,16),(20,13),(11,16),(6,10)],'lin',.9,3,False)
    for p in([(13,5),(12,14)],[(20,5),(20,13)],[(27,5),(28,14)],[(8,9),(32,8)]): c.l(p,1,'bras',3)
    return c.out()
def caderno():
    """caderno aberto: riscos de cinco em cinco numa folha, nada na outra, 48x34"""
    c=S(48,34); c.f([(2,5),(46,5),(46,31),(2,31)],'mol2',-.2,2,False); c.f([(4,4),(24,6),(24,29),(4,27)],'pap',.8,2,False); c.f([(24,6),(44,4),(44,27),(24,29)],'pap',1.1,2,False); c.l([(24,6),(24,29)],1.2,'pap',1)
    for y in(9,18):
        for x in(6,15):
            [c.px(x+k*2,y+d,'coal',1) for k in range(4) for d in range(6)]; c.l([(x-.5,y+5.5),(x+7.5,y+.5)],1,'bras',2)
    return c.out()
def passagem():
    """passagem de onibus com o canhoto ainda preso, 48x28"""
    c=S(48,28); c.f([(2,4),(46,4),(46,24),(2,24)],'pap',1,2,False); c.f([(2,4),(46,4),(46,8),(2,8)],'refA',.6,1,False); [c.px(34,y,'coal',1) for y in range(9,24,2)]
    c.f([(8,12),(26,12),(26,19),(8,19)],'refA',.9,2,False); [c.f([(x,13),(x+4,13),(x+4,16),(x,16)],'alm',1,1,False) for x in(10,15,20)]; [c.e(x,20,1.8,1.8,'coal',.4,1) for x in(12,22)]; c.stamp(37,11,['..#...','.#....','######','.#....','..#...'],{'#':('bras',2)}); c.l([(37,19),(43,19)],1,'coal',2); return c.out()
NUM={'0':('111','101','101','101','111'),'1':('010','110','010','010','111')}
def senha():
    """a senha 0001, amarelada, 34x36"""
    c=S(34,36); c.f([(4,3),(30,3),(31,31),(28,33),(25,31),(22,33),(19,31),(16,33),(13,31),(10,33),(7,31),(4,33)],'pap',.3,2,False); c.l([(9,7),(25,7)],1.2,'bras',3); c.l([(9,26),(25,26)],1,'pap',0)
    for k,n in enumerate('0001'):
        for j,l in enumerate(NUM[n]):
            for a,v in enumerate(l):
                if v=='1': [c.px(7+k*5+a+.0,11+j*2+d,'coal',1) for d in(0,1)]
    return c.out()
def carta():
    """a carta com a unica frase riscada, sobre o envelope sem selo, 44x40"""
    c=S(44,40); c.f([(3,19),(41,19),(41,38),(3,38)],'pap',-.5,2,False); c.l([(3,20),(22,31),(41,20)],1.2,'pap',0); c.f([(9,3),(35,2),(36,29),(10,30)],'pap',1.4,2,False)
    c.stamp(13,9,['#..#....#......#...','#.###.#.###.##.#.##','###.###.#.###.###.#'],{'#':('coal',2)}); c.l([(11.5,12),(34,9)],1,'bras',3); return c.out()

PECAS5={'lugar_vao':vao,'lugar_porao':porao,'lugar_conteiner':conteiner,'lugar_guarda_volumes':guarda_volumes,'lugar_armario':armario_firma}
COISAS={'coisa_marmita':marmita,'coisa_caderno':caderno,'coisa_passagem':passagem,'coisa_senha':senha,'coisa_carta':carta}
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(f'{A}/texturas',exist_ok=True)
    for n,p in PECAS5.items(): fila([p(i) for i in(0,1)]).save(f'{A}/texturas/{n}.png')
    for n,p in COISAS.items(): p().save(f'{A}/texturas/{n}.png')
