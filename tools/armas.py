"""Armas forjadas do Binga, do Dodo e do Daniel, uma por caminho: o icone da forja e as folhas do heroi com ela na mao.
Troca as funcoes de arma de herois.py pelas daqui. Uso: python3 tools/armas.py [pasta de assets]"""
import sys
import herois as H
from herois import *
R.update(rub=hexs('3a0612 7a0f1e c02430 f0503a ff9a5c ffe0a0'),brs=hexs('7a1210 c8301c f4702a ffb648 ffe89a ffffff'),
 azo=hexs('0e1834 23406e 3f6ca6 6fa2d6 aed2f4 f0faff'),frio=hexs('17407c 2a78c8 58b4f0 9cdcff dcf6ff ffffff'),
 dou=hexs('5a2c08 a86414 e09c28 ffcc4c ffec9a fffce0'),mar=hexs('0a3a5c 12709c 28acd0 70dcec c4f8ff ffffff'),cin=hexs('2c2c3a 545668 8488a0 b8bcd0 e4e8f4'))
CAMINHOS=('','furia','guarda','oficio'); AGORA=['']
o_staff,o_sword,o_book,o_ghost,o_hero=H.staff,H.sword,H.book,H.ghost,H.hero
def staff(c,h,a,fire=1):
    k=AGORA[0]
    if not k: return o_staff(c,h,a,fire)
    t=rot(h,a); P=lambda *q:[t(*u) for u in q]
    pau,met,lz={'furia':('rub','dou','brs'),'guarda':('cin','azo','frio'),'oficio':('dou','dou','mar')}[k]
    c.l(P((0,24),(.5,8),(0,-14)),2.4,pau,1 if k!='guarda' else 2); c.l(P((-.6,22),(-.2,-14)),.9,pau,3)
    for y in(-13,-3,9): c.l(P((-1.8,y),(1.8,y)),1.7,met,3)
    if k=='furia':      # fornalha: cesto de ferro com o fogo solto por cima
        x,y=t(0,-27); c.fill(c.poly([(x-5,y+4),(x-4,y-3),(x-2,y-1),(x-.6,y-9),(x+2,y-3),(x+4,y-6),(x+5,y+4)]),'brs',4,bias=0,dith=0,edge=False)
        for q in(-5,0,5): c.l(P((0,-14),(q,-18),(q*1.1,-24)),1.7,'rub',2 if q else 3)
        c.l(P((-5.4,-20),(5.4,-20)),1.5,'dou',3); x,y=t(0,-22); c.e(x,y,2.4,2.6,'brs',1.4)
    if k=='guarda':     # cinza: anel fechado em volta de um cristal frio
        x,y=t(0,-22); m=c.ell(x,y,7,7)&~c.ell(x,y,4.8,4.8); c.fill(m,'azo',2,bias=.6,dith=0); c.fill(c.poly(P((0,-27.4),(3.2,-22),(0,-16.6),(-3.2,-22)),False),'frio',3,bias=.6,dith=0,edge=False)
        for q in((0,-30.5),(-8,-22),(8,-22)): c.px(*t(*q),'azo',4)
    if k=='oficio':     # mare: onda dourada segurando uma gota
        c.l(P((0,-14),(-5,-17),(-6,-23),(-2,-28),(3,-28.4),(5,-25.6),(3,-24.4)),2.2,'dou',3); c.l(P((0,-14),(4.4,-15.6),(6,-19)),1.8,'dou',2)
        c.fill(c.poly(P((-.4,-26),(2.8,-20.6),(0,-17),(-3,-20.6))),'mar',3,bias=.8,dith=0,edge=False); c.px(*t(-1,-21),'mar',5)
def sword(c,h,a):
    k=AGORA[0]
    if not k: return o_sword(c,h,a)
    t=rot(h,a); P=lambda *q:[t(*u) for u in q]
    if k=='furia':      # gume ondulado, em brasa no meio
        e=[(-3,-6),(-4,-11),(-2.6,-16),(-4,-21),(-2.4,-27),(-3.2,-31),(0,-39),(2.4,-31),(3.6,-27),(2.4,-21),(4,-16),(2.6,-11),(3.4,-6)]
        c.fill(c.poly(P(*e),False),'rub',2.4,bias=-.7,dith=0); c.l(P((0,-7),(0,-33)),1.1,'brs',3)
        c.l(P((-7,-8.4),(-4,-5),(0,-4.2),(4,-5),(7,-8.4)),2.4,'hr',3); g='brs'
    if k=='guarda':     # larga, de ponta curta, guarda reta e pesada
        c.fill(c.poly(P((-4.4,-6),(-4.4,-30),(0,-36),(4.4,-30),(4.4,-6)),False),'azo',2.6,bias=.7,dith=0); c.l(P((-1.6,-8),(-1.6,-30)),1,'azo',1); c.l(P((1.6,-8),(1.6,-30)),1,'azo',1)
        c.l(P((-7.6,-5.2),(7.6,-5.2)),3.4,'st',3); c.l(P((-7,-6.4),(7,-6.4)),.9,'st',6); g='frio'
    if k=='oficio':     # dourada, com a guarda em forma de livro aberto
        c.fill(c.poly(P((-3,-6),(-2.6,-31),(0,-38),(2.6,-31),(3,-6)),False),'dou',2.4,bias=.8,dith=0); c.l(P((0,-9),(0,-31)),1,'lin',4)
        for s in(-1,1): c.f(P((0,-3.6),(s*7.4,-6),(s*7.4,-9.4),(0,-6.6)),'lin',.4,2,False); c.l(P((0,-3.2),(s*7.6,-5.4)),1.3,'cob',3)
        g='cob'
    c.l(P((0,-3),(0,4)),2.2,'lea',2); c.e(*t(0,6),2.1,2.1,g,.8); x,y=t(0,-5); c.flat(c.ell(x,y,1.3),g,4)
COR={'furia':('rub','brs'),'guarda':('azo','frio'),'oficio':('dou','dou')}
def book(c,x,y,glow=True):
    k=AGORA[0]
    if not k: return o_book(c,x,y,glow)
    a,b=COR[k]
    c.f([(x-8,y-3.4),(x,y-1),(x+8,y-3.4),(x+8,y+4),(x,y+6),(x-8,y+4)],a,.4,2,False)
    for s in(-1,1): c.f([(x+s*6.6,y-4.4),(x+s*.4,y-2.2),(x+s*.4,y+3.8),(x+s*6.6,y+1.8)],'lin',.4 if s<0 else -.1,2,False,False)
    for j in range(2):
        for i in range(4): c.px(x-5.6+i,y-1.6+j*2,a,2); c.px(x+2+i,y-1.6+j*2,a,2)
    for q in((-7,-7),(0,-6),(6,-8)): c.px(x+q[0],y+q[1],b,3)
def ghost(c,x,y,s=1,face=1):
    k=AGORA[0]
    if not k: return o_ghost(c,x,y,s,face)
    r={'furia':'brs','guarda':'frio','oficio':'dou'}[k]
    o_ghost(c,x,y,s,face)
    novo=(c.ramp=='tq')&c.poly([(x-7*s,y-9*s),(x+9*s,y-9*s),(x+9*s,y+12*s),(x-7*s,y+12*s)],False); c.ramp[novo]=r
def hero(who,v,p):
    solto=who=='daniel' and v=='s' and AGORA[0]
    im=o_hero(who,v,dict(p,bk=0) if solto else p)
    if who=='daniel' and v=='s' and AGORA[0]:   # o grimorio forjado flutua na frente dele
        c=S(*p.get('size',(80,96))); c.g=p.get('g',(0,0,1)); hf=p.get('hf',(29+p.get('st',0)*3,66)); book(c,hf[0]-9,hf[1]-3+p.get('bob',0)+(9 if p.get('ext') else 0)); im=im.copy(); im.alpha_composite(c.out())
    return im
H.staff,H.sword,H.book,H.ghost,H.hero=staff,sword,book,ghost,hero
def arma(who,k,t=48):
    """so a arma, para a tela da forja"""
    AGORA[0]=k; c=S(t,t); m=t/2
    if who=='binga': staff(c,(m-1.5,m+1.5),.78)
    if who=='dodo': sword(c,(m-11.5,m+11.5),.78)
    if who=='daniel': c.g=(0,0,2); book(c,m/2,m/2)
    return c.out()
def folhas(who,k):
    AGORA[0]=k; b=None
    if who not in H.LONGA: b=Image.new('RGBA',(1152,96)); [b.paste(H.battle(who,i),(i*128,0)) for i in range(9)]
    return H.sheet(lambda v,i:H.walk(who,v,i)),b
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(f'{saida}/armas',exist_ok=True)
    for who in H.SKN:
        for k in CAMINHOS[1:]:
            arma(who,k).save(f'{saida}/armas/{who}_{k}.png'); mapa,luta=folhas(who,k); mapa.save(f'{saida}/herois/{who}_{k}.png')
            if luta: luta.save(f'{saida}/herois/{who}_{k}_batalha.png')
