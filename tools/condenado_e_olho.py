"""Condenado da Ultima Fila e Olho do Exame, da regiao 2. 12 quadros cada (ver tools/quadros.py), pe a 4 px da borda.
Uso: python3 tools/condenado_e_olho.py [pasta de saida]"""
import os,sys
import criaturas as K
from criaturas import tent,dentes
from inimigos_escola import *
from inimigos_mata import dente,brasa
R.update({
 'osc':hexs('14100f 352a26 665546 988468 c6b48e ece0bc'),
 'far':hexs('08090e 12151e 1f2432 303850 4a5674 74829e'),
 'mdr':hexs('120a08 2a1710 4a2a1a 6e4228 96603a c08a58'),
 'fer':hexs('0c0e12 1c2026 343a42 565e68 868e98 c0c6cc'),
 'grf':hexs('08080c 16171e 2c2e3a 4c5064 7e849c c4cadc'),
 'pgm':hexs('2a2018 5a4836 8e7656 bca47a dccaa0 f4eaca'),
 'crv':hexs('10060c 2a0e1a 4c1a28 742c36 a04a48 cc7c68'),
 'esb':hexs('3a1c20 7a4a42 b48c76 dcc4a4 f2e6cc fffaf0'),
 'sgu':hexs('2a0610 500c18 8a1a20 c43228 f05c3c ffb07c'),
 'gel':hexs('0a2c4c 1c6a9c 3cb4dc 90ecf4 e4ffff ffffff'),
 'amb':hexs('3a1404 8a3a08 e08418 ffc840 fff0a0 ffffff'),
})
def elos(c,a,b,cai,n,q=0):
    """corrente frouxa de a ate b"""
    for k in range(n+1):
        f=k/n; x=a[0]+(b[0]-a[0])*f; y=a[1]+(b[1]-a[1])*f+cai*4*f*(1-f)
        if k%2: c.e(x,y,3.4,2.4,'fer',q+.6,2); c.flat(c.ell(x,y,1.5,.8),'coal',0)
        else: c.e(x,y,1.8,2.4,'fer',q-.4,2)

# ---------- condenado da ultima fila ----------
def lanca(c,x,y,a):
    """lapis queimado, com a ponta de grafite lascada feito lanca"""
    u=giro(x,y,a); m=c.f([u(-46,-3.6),u(30,-4.2),u(30,4.2),u(-46,3.6)],'mdr',.1,4,False); c.l([u(-44,-1.4),u(29,-1.6)],1.1,'mdr',4,m)
    for d in(-36,-22,-9,9,20): c.l([u(d,-4),u(d+3,0),u(d+1,3)],1.2,'mdr',0,m)
    c.f([u(28,-6),u(40,-4),u(38,0),u(41,4),u(28,6),u(31,2),u(27,0),u(31,-3)],'mdr',1,3,False)
    c.f([u(36,-5),u(46,-7),u(68,0),u(50,4.6),u(46,8),u(43,4),u(36,5),u(39,0)],'grf',.6,3,False); c.l([u(41,-2),u(64,-.4)],1.2,'grf',5); c.f([u(52,-4),u(68,0),u(54,3)],'sgu',-.2,2,False)
    for d in(24,27,30): c.l([u(d,-5.4),u(d+1.4,5.4)],1.3,'fer',3)
    c.f([u(-50,-4.4),u(-44,-4.4),u(-44,4.4),u(-50,4.4)],'fer',.3,3,False)
def condenado(i):
    P=[dict(x=70,y=4,l=9,h=(2,3),j=8,m=(27,18),a=-52,n=(-16,20),p=(18,-20),r=0),dict(x=70,y=5.6,l=9,h=(2,4.6),j=11,m=(27,20),a=-51,n=(-16,22),p=(18,-20),r=3),
       dict(x=62,y=8,l=0,h=(0,4),j=16,m=(-10,4),a=-6,n=(-22,8),p=(20,-22),r=-6),dict(x=74,y=10,l=19,h=(5,4),j=30,m=(33,8),a=5,n=(-18,-4),p=(29,-30),r=9),
       dict(x=72,y=9,l=15,h=(4,5),j=14,m=(30,14),a=-12,n=(-18,10),p=(25,-26),r=5),dict(x=60,y=4,l=-6,h=(-5,-2),j=26,m=(24,16),a=-66,n=(-20,-2),p=(14,-21),r=-7),
       dict(x=62,y=16,l=10,h=(4,10),j=22,m=(25,14),a=-56,n=(-16,20),p=(19,-22),r=2),dict(x=66,y=0,l=0,h=(-1,2),j=22,m=(20,22),a=-72,n=(-20,18),p=(11,-9),r=0)]
    P=pose(P,i); fim=queda(i); c=S(212,H3); c.g=(16,16,1); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,82+y); o=(x+l,54+y); hx,hy=o[0]+15+P['h'][0]+l*.2,o[1]-20+P['h'][1]
    if fim==2: c.af=tomba(x,G3,-86,46,-15)
    M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    # carteira acorrentada nas costas: tampo rachado, encosto e pes de ferro
    u=giro(o[0]-20,o[1]-2,-24+l*.5+r*.4)
    for a,b in(((-16,-22),(-30,-36)),((14,-24),(6,-42)),((-16,20),(-32,30))): c.l([u(*a),u(*b)],4,'fer',1); c.l([u(*a),u(*b)],1.5,'fer',3); c.e(*u(*b),2.8,2.4,'fer',.2,2)
    t=c.f([u(-19,-25),u(-4,-27),u(-2,-22),u(3,-28),u(17,-25),u(18,4),u(13,8),u(17,12),u(16,24),u(-17,24),u(-20,2)],'mdr',.15,7,False)
    for d in(-9,1,10): c.l([u(d,-26),u(d+1,-4),u(d-1,23)],1.2,'mdr',0,t)
    for k in range(5): c.l([u(-14+k*3,-14),u(-14+k*3,-5)],1.4,'mdr',5,t)      # riscos de quem conta os dias
    c.l([u(-16,-6),u(1,-13)],1.4,'mdr',5,t); [c.l([u(-13+k*3,4),u(-13+k*3,12)],1.4,'mdr',5,t) for k in range(3)]
    # farrapos longos do uniforme, por tras
    m=c.f([(o[0]-15,o[1]-10),(o[0]+9,o[1]-11),(q[0]+12,q[1]+6),(q[0]+8-r*.4,q[1]+25),(q[0]+2-r*.5,q[1]+15),(q[0]-4-r*.8,q[1]+33),(q[0]-10-r,q[1]+18),(q[0]-19-r*1.3,q[1]+30),(q[0]-19-r,q[1]+8),(o[0]-18,o[1]+8)],'far',-.8,10)
    s=(o[0]-10,o[1]-7); e=((s[0]+N[0])/2-7,(s[1]+N[1])/2+3); osso(c,s,e,3.6,'osc',-1.2,1.8); osso(c,e,N,3.4,'osc',-1.1,1.8); dedos(c,N,70+r,'osc',-.8,1.05)
    def perna(d,k):
        a_=(q[0]+(5 if k<0 else -5),q[1]+4); jo=(q[0]+d*.75+9,q[1]+(G3-q[1])*.46); t=(q[0]+d,G3-6); osso(c,jo,t,3.8,'osc',k,1.9); osso(c,a_,jo,4.8,'osc',k,1.9)
        c.f([(a_[0]-8,a_[1]-5),(a_[0]+8,a_[1]-5),(jo[0]+7,jo[1]-6),(jo[0]+5,jo[1]+3),(jo[0]+1,jo[1]-3),(jo[0]-3,jo[1]+8),(jo[0]-7,jo[1]-5)],'far',k,6)
        for z in(-3,2,7): c.limb((t[0]+z*.4,G3-5),(t[0]+z+7,G3-1.6),2,1.5,'osc',k+.2); dente(c,(t[0]+z+7,G3-2),(t[0]+z+12,G3-.4),1.4,k+.8,'osc')
        c.e(t[0]-1,G3-4,4,3.4,'osc',k,2); c.f([(t[0]-6,G3-15),(t[0]+6,G3-15),(t[0]+6,G3-9),(t[0]-6,G3-9)],'fer',k+.4,3,False); return t
    perna(P['p'][0],-1.1); bacia(c,q,'osc'); costelas(c,o,(q[0],q[1]-3),'osc',l)
    if not fim: c.flat(c.ell(o[0]+1,o[1]+4,4.4,4),'gel',1); c.flat(c.ell(o[0]+1,o[1]+4,2.4,2.2),'gel',3)      # o que ainda queima la dentro
    tn=perna(P['p'][1],.2)
    # grilhao arrastando a bola
    bx=max(9,tn[0]-25) ; elos(c,(tn[0]-6,G3-12),(bx+4,G3-9),4,6,-.2); c.e(bx-2,G3-9,9,9,'fer',-.5,8); c.l([(bx-6,G3-12),(bx-3,G3-15)],1.6,'fer',4)
    # trapos na frente e correntes cruzadas no peito
    m=c.f([(o[0]-14,o[1]-12),(o[0]-4,o[1]-12),(o[0]-8,o[1]+3),(o[0]-5,o[1]+15),(o[0]-9,o[1]+12),(o[0]-11,o[1]+26+r*.2),(o[0]-15,o[1]+14),(o[0]-19,o[1]+21),(o[0]-17,o[1]+2)],'far',.5,6)
    c.f([(o[0]+8,o[1]-12),(o[0]+14,o[1]-10),(o[0]+17,o[1]+3),(o[0]+14,o[1]+7),(o[0]+13,o[1]+17),(o[0]+10,o[1]+6)],'far',.1,4)
    elos(c,(o[0]-14,o[1]-9),(o[0]+15,o[1]+10),2,8); elos(c,(o[0]+13,o[1]-8),(o[0]-14,o[1]+14),2,8)
    # coleira de ferro com o numero da chamada
    osso(c,(o[0]+3,o[1]-10),(hx-3,hy+8),5,'osc',-.5)
    v=giro(o[0]+4,o[1]-10,16); c.f([v(-10,-4),v(10,-4),v(11,3),v(-11,3)],'fer',.4,4,False); [dente(c,v(d,-3),v(d*1.25,-10),2,.6,'fer') for d in(-8,-1,6)]
    u,w=caveira(c,hx,hy,10+l*.5,P['j'],i,'osc','gel',1.06)
    # capuz rasgado
    m=c.f([u(3,-19),u(9,-24),u(-4,-28),u(-17,-22),u(-23,-8),u(-21,6),u(-24,15),u(-14,11),u(-10,14),u(-11,3),u(-9,-6),u(-3,-13)],'far',.3,7); c.l([u(3,-19),u(-3,-13),u(-9,-6),u(-11,3)],1.4,'far',0); c.f([u(-20,-14),u(-32,-10+r*.4),u(-37,1+r*.6),u(-28,-1+r*.4),u(-22,2)],'far',-.4,4)
    c.l([u(6,-17),u(3,-11),u(6,-8)],1.2,'osc',0)
    lanca(c,*M,P['a']); s=(o[0]+11,o[1]-6); e=((s[0]+M[0])/2-3,(s[1]+M[1])/2+9)
    osso(c,(s[0]+1,s[1]+3),e,3.6,'osc',.3,1.9); c.f([(s[0]-7,s[1]-6),(s[0]+5,s[1]-6),(s[0]+8,s[1]+5),(s[0]+4,s[1]+3),(s[0]+1,s[1]+12),(s[0]-3,s[1]+5),(s[0]-7,s[1]+8)],'far',.8,5); osso(c,e,M,3.4,'osc',.5,1.9)
    z=giro(M[0],M[1],math.degrees(math.atan2(M[1]-e[1],M[0]-e[0]))); c.f([z(-9,-4.4),z(-4,-4.4),z(-4,4.4),z(-9,4.4)],'fer',.5,3,False); dedos(c,M,P['a']+90,'osc',.7,1.05,False)
    return c.out()

# ---------- olho do exame ----------
def pena_(c,x,y,a,k=1.0):
    """caneta-tinteiro de ferro, com a pena pingando"""
    u=giro(x,y,a,k); c.f([u(-30,-1.6),u(-6,-3.4),u(4,-3.6),u(4,3.6),u(-6,3.4),u(-30,1.6)],'grf',-.3,3,False); c.l([u(-26,-.6),u(2,-1.4)],1,'grf',4); c.f([u(3,-4.2),u(8,-4.2),u(8,4.2),u(3,4.2)],'amb',-.4,2,False)
    c.f([u(8,-4),u(15,-4.8),u(29,0),u(15,4.8),u(8,4)],'fer',.8,3,False); c.l([u(14,0),u(27,0)],1,'coal',0); c.f([u(22,-2.4),u(30,0),u(22,2.4)],'sgu',.4,2,False)
def olho(i):
    P=[dict(x=88,y=0,a=0,o=(6,2),s=0,k=1.0,g=0,v=0),dict(x=88,y=-4,a=1,o=(6,3),s=5,k=1.1,g=0,v=5),dict(x=80,y=-9,a=-12,o=(3,-3),s=-8,k=.6,g=.6,v=-26),dict(x=96,y=2,a=10,o=(12,1),s=13,k=1.5,g=1,v=18),
       dict(x=92,y=3,a=7,o=(9,3),s=8,k=1.2,g=.3,v=10),dict(x=78,y=-4,a=-16,o=(-4,0),s=-12,k=.5,g=0,v=-14),dict(x=86,y=22,a=8,o=(3,5),s=2,k=.8,g=0,v=30),dict(x=86,y=0,a=0,o=(0,0),s=0,k=1,g=0,v=0)]
    P=pose(P,i); fim=queda(i); c=K.T(296,184,54,1.0); G=K.G; x,y,s=P['x'],58+P['y'],P['s']
    if fim==2:
        c.f([(34,G),(44,G-20),(60,G-33),(84,G-30),(104,G-34),(122,G-17),(132,G)],'crv',.3,15); c.f([(50,G-13),(80,G-19),(114,G-12),(106,G-6),(80,G-9),(58,G-6)],'crv',1.1,4); c.l([(54,G-9),(82,G-12),(110,G-9)],2.4,'coal',0)
        for a in(40,58,78,98,116): dente(c,(a,G-22+abs(a-78)*.3),(a-3,G-42+abs(a-78)*.5),3.4,.2,'osc')
        c.f([(96,G),(112,G-4),(140,G-3),(158,G)],'sgu',-.4,3)
        for a,b,d in((20,G-5,176),(148,G-6,8),(66,G-4,3)): pena_(c,a,b,d)
        return c.out()
    u=giro(x,y,P['a'])
    # aureola de cinco penas, apontadas para fora; no golpe viram para a frente
    for k in range(5):
        a=-168+k*39+s*.4+P['v']*.5; X,Y=x-4+C(a)*66,y+Z(a)*58; pena_(c,X,Y,a+P['v']+(0 if P['g']<.5 else (12-a)*(P['g']-.5)*1.5),.92)
    c.l(curva4([(x-4+C(a)*56,y+Z(a)*49) for a in range(-176,0,24)]),1.6,'amb',1)
    # nervos com ganchos
    for k in range(8):
        a=-32+k*8.4; b=u(a,24); L=(38,48,42,54,44,50,38,32)[k]; e=(b[0]-9-s*1.6+(k-4)*1.6,min(G-6,b[1]+L)); tent(c,[b,(b[0]-5-s*.4,b[1]+L*.35),(b[0]+5-s*.9,b[1]+L*.7),e],4.6,1.6,'crv',-.5 if k%2 else .3)
        dente(c,e,(e[0]+7,e[1]+5),2.2,.4,'osc')
    # coroa de espinhos de osso
    for k in range(9): a=-172+k*20.5; p=u(C(a)*39,-3+Z(a)*37); q=u(C(a-5)*(56 if k%2 else 49),-3+Z(a-5)*(56 if k%2 else 48)); dente(c,p,q,5,.1 if k%2 else -.4,'osc')
    m=c.f([u(-42,4),u(-40,-20),u(-24,-38),u(2,-43),u(28,-36),u(43,-16),u(43,8),u(32,28),u(8,38),u(-18,35),u(-36,22)],'crv',.3,25)
    for p in([(-36,-14),(-27,-24),(-17,-22),(-21,-12)],[(-39,6),(-30,12),(-32,22),(-24,27)],[(18,-34),(28,-27),(26,-19)],[(-30,-3),(-22,2),(-25,9)]): c.l([u(*q) for q in p],2.4,'crv',1,m); c.l([u(a+1.5,b+1.5) for a,b in p],1.1,'crv',5,m)
    # palpebra costurada com arame, arrancada para ficar aberta
    c.flat(c.ell(*u(12,2),30,24.5,math.radians(P['a'])),'coal',0); c.e(*u(12,2),27,21.5,'esb',.6,17)
    for g in(148,163,180,197,214,128,232,-40,40): p=giro(*u(12,2),g+P['a']); c.l([p(26,0),p(20,2),p(15,-1)],1.4,'sgu',2+(g%2)); c.l([p(20,2),p(17,5)],1,'sgu',3)
    X,Y=u(12+P['o'][0],2+P['o'][1])
    if i==5: c.f([u(-18,-3),u(-6,-18),u(13,-22),u(32,-16),u(42,1),u(28,12),u(12,15),u(-6,11)],'crv',.6,9); c.l(curva4([u(-17,1),u(-4,11),u(13,14),u(30,10),u(41,2)]),2.4,'coal',0); [c.l([u(a,b),u(a-1,b+5)],1.4,'sgu',2) for a,b in((-3,12),(12,15),(27,12))]
    else:
        c.flat(c.ell(X,Y,15,15),'sgu',0); c.flat(c.ell(X,Y,13.2,13.2),'amb',1); [c.l([giro(X,Y,g)(4,0),giro(X,Y,g)(12.4,0)],1.5,'amb',3 if g%45 else 2) for g in range(0,360,15)]; c.flat(c.ell(X,Y,13.2,13.2)&~c.ell(X+1,Y+1.4,12,12),'amb',0)
        k=P['k']; c.flat(c.poly([(X,Y-12.4),(X+3.4*k,Y-3),(X+3.4*k,Y+3),(X,Y+12.4),(X-3.4*k,Y+3),(X-3.4*k,Y-3)]),'coal',0); c.flat(c.ell(X-5,Y-6,2.6,2),'esb',5)
        if P['g']>.2: w=12*P['g']; c.f([(X+5,Y-4),(X+82,Y-w-4),(X+90,Y),(X+82,Y+w+4),(X+5,Y+4)],'sgu',1.4,4,False); c.f([(X+4,Y-2),(X+82,Y-w*.45),(X+86,Y),(X+82,Y+w*.45),(X+4,Y+2)],'amb',2.4,2,False)
    g=P['g']; c.f([u(-20,-1),u(-13,-19),u(8,-28),u(30,-22),u(43,0),u(34,-4-g*5),u(20,-7-g*7),u(8,-13-g*4),u(-6,-10-g*3)],'crv',.9,7); c.l([u(-20,-1),u(-6,-10-g*3),u(8,-13-g*4),u(20,-7-g*7),u(34,-4-g*5),u(43,0)],2.4,'coal',0)
    c.f([u(-17,10),u(-3,20),u(13,24),u(29,20),u(41,8),u(34,26),u(12,33),u(-9,28)],'crv',.5,5)
    for a,b,d,e in((-7,-12,-12,-24),(6,-16,3,-29),(19,-11,21,-27),(31,-7,36,-21),(-3,21,-8,31),(12,25,12,35),(26,22,31,31)): c.l([u(a,b),u(d,e)],1.4,'fer',4); c.e(*u(d,e),1.8,1.8,'fer',.4,1)      # pontos de arame
    for d,h in((2,15),(23,20)): p=u(d,24); c.l([p,(p[0],p[1]+h+s*.3)],2.2,'sgu',2); c.e(p[0],p[1]+h+s*.3,2,2.6,'sgu',.6,2)      # choro de tinta
    # prova pregada, riscada de vermelho
    w=giro(x-23,y+27,P['a']-9+s*.4,1); m=c.f([w(-11,-2),w(11,-2),w(12,20),w(7,17),w(3,25),w(-2,19),w(-8,24),w(-12,18)],'pgm',.2,4,False)
    for k in range(4): c.l([w(-7,3+k*4),w(6-(k%2)*3,3+k*4)],1,'pgm',1,m)
    c.l([w(-8,2),w(8,17)],2.2,'sgu',2,m); c.l([w(8,2),w(-8,17)],2.2,'sgu',2,m); c.e(*w(0,-1),2.4,2.4,'fer',.6,2)
    return c.out()
C=lambda a:math.cos(math.radians(a)); Z=lambda a:math.sin(math.radians(a))
SERIOS={'condenado_da_ultima_fila':(condenado,tempos(1.6)),'olho_do_exame':(olho,tempos(1.2))}
def quadro(a):
    n,k=a; f,t=SERIOS[n]; r=f(t[k]); return corta_chao(r,r.height-4) if queda(t[k]) else r
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    sai=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos'); os.makedirs(sai,exist_ok=True)
    ts=[(n,k) for n in SERIOS for k in range(12)]
    with ProcessPoolExecutor(max(1,min(8,(os.cpu_count() or 2)-2))) as ex: qs=dict(zip(ts,ex.map(quadro,ts)))
    for n in SERIOS:
        w,h=qs[n,0].size; fo=Image.new('RGBA',(w*12,h)); [fo.paste(qs[n,k],(k*w,0)) for k in range(12)]; fo.save(f'{sai}/{n}.png')
