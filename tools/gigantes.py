"""Gigantes do castelo (regiao 5): Fornalheiro, Superintendente do Abismo e Devorador de Curriculos.
224x160 por quadro, 12 quadros (ver tools/quadros.py), pe a 4 px da borda de baixo.
Uso: python3 tools/gigantes.py [pasta de saida]"""
import os,sys
from mitologicos import *
R.update({
 'infe':hexs('1c050c 420b18 76141e aa2626 da4a2e ff9048'),
 'ferr':hexs('0c0c16 1c1e2c 343848 565c70 868ea2 c0c8d4'),
 'abis':hexs('140824 2c1248 4c2478 7440a8 a470d4 d8b0f4'),
 'aco': hexs('08080f 15162a 2a2d4a 484e72 767ea6 c0c8e4'),
 'alm': hexs('0c3a1e 1c7a34 5cc83c b4f050 ecff9c ffffff'),
 'carn':hexs('20040c 460c1a 741826 a02e36 cc5448 f29a80'),
 'geng':hexs('4a0c20 8c2038 cc4c58 f08c8c ffc4b8 ffe8dc'),
})
def olho(c,p,q,r='brs',n=3,s=1.0):
    """olho em fenda: p canto de dentro, q canto de fora"""
    mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2
    c.flat(c.poly([(p[0]-1.6,p[1]-1),(mx,my-3.4*s),(q[0]+1.6,q[1]-1),(mx,my+2.8*s)],False),'coal',0)
    c.flat(c.poly([p,(mx,my-1.9*s),q,(mx,my+1.6*s)],False),r,n); c.px(mx,my-.4,r,5)
def mao(c,x,y,r,q,k=1.0,punho=True,a=0):
    """punho enorme; a gira os dedos"""
    u=giro(x,y,a,k)
    c.e(x,y,13*k,11*k,r,q+.2,9)
    for d in(-7,-1,5,11):
        c.f([u(d-3.4,-4),u(d+3,-5),u(d+4.4,5),u(d+1,11),u(d-3,8)],r,q+.35,4)
        if punho: c.f([u(d-2,7),u(d+2.4,8),u(d+3.6,13)],'bone',q+.4,2,False)
        else: c.f([u(d-2,8),u(d+3,8),u(d+4,20)],'bone',q+.5,2,False)
def labareda(c,x,y,h,w,s,n=1):
    for k,(f,m) in enumerate(((1,n),(.68,n+2),(.36,n+4))):
        c.flat(c.poly([(x-w*f,y),(x-w*.8*f+s*.3,y-h*.35*f),(x-w*.2*f+s*.5,y-h*.6*f),(x+s,y-h*f),(x+w*.35*f+s*.5,y-h*.55*f),(x+w*.7*f+s*.3,y-h*.7*f),(x+w*f,y)]),'brs',min(m,5))

# ---------- fornalheiro: a fornalha do castelo mora dentro dele ----------
def fornalheiro(i):
    P=[dict(x=76,y=0,a=0,h=(6,-5),ha=3,j=6,m=(4,133),n=(62,131),br=0,r=0),dict(x=76,y=2,a=1,h=(6,-3),ha=5,j=8,m=(4,133),n=(62,131),br=1,r=4),
       dict(x=72,y=8,a=-15,h=(2,14),ha=-14,j=28,m=(-8,6),n=(60,-2),br=1.4,r=-8),dict(x=84,y=7,a=9,h=(4,-2),ha=14,j=34,m=(58,127),n=(92,125),br=2.4,r=10),
       dict(x=82,y=5,a=7,h=(4,-2),ha=11,j=16,m=(48,132),n=(86,130),br=.6,r=5),dict(x=72,y=6,a=-9,h=(2,8),ha=-18,j=28,m=(-2,129),n=(58,118),br=-.6,r=9),
       dict(x=74,y=11,a=5,h=(0,8),ha=10,j=22,m=(10,133),n=(76,132),br=-1.4,r=4),dict(x=74,y=22,a=17,h=(8,18),ha=17,j=10,m=(34,134),n=(112,134),br=-3,r=-2)]
    P=pose(P,i); fim=queda(i); s=pose((0,1.6,-3,6,4,-6,-3,0),i,True); c=Quadro(); x,y=P['x'],P['y']; px,py=x-30,104+y; u=giro(px,py,P['a']); lag=getattr(i,'lag',0)
    F=(x+P['m'][0],P['m'][1]); B=(x+P['n'][0]-8,P['n'][1]); alto=F[1]<60
    # cauda grossa com brasa na ponta
    r=P['r']; m,t=tubo(c,[(px-2,py+8),(px-20,py+22),(px-34,py+20+r*.3),(px-40,py+4+r)],10,2.4,'infe',-.3); espinhos(c,t,1,'ferr',.4,6,5,3); T=t[-1]; fim<2 and labareda(c,T[0],T[1]+4,16+lag*3,6,-3+s*.4)
    def braco(om,p,q,k,frente):
        dx,dy=p[0]-om[0],p[1]-om[1]; cot=(om[0]+dx*.45+(-13 if frente else 5),om[1]+dy*.5+(5 if alto else -2))
        c.limb(om,cot,19*k,13*k,'infe',q); c.limb(cot,p,14*k,12*k,'infe',q); g=giro(cot[0]*.35+p[0]*.65,cot[1]*.35+p[1]*.65,math.degrees(math.atan2(p[1]-cot[1],p[0]-cot[0])))
        z=c.f([g(-7,-14*k),g(7,-13*k),g(7,13*k),g(-7,14*k)],'ferr',q+.5,5,False); [c.px(*g(0,d),'ferr',5 if q>0 else 3) for d in(-8,0,8)]
        c.f([(cot[0]-10*k,cot[1]-5),(cot[0]-4*k,cot[1]+7),(cot[0]-20*k,cot[1]-9 if not alto else cot[1]+10)],'ferr',q+.6,3,False)
        mao(c,p[0],p[1]-3 if not alto else p[1],'infe',q+.1,1.05*k,True,180 if alto else 0)
        if frente:
            for a_,b_ in(((om[0]-8,om[1]-2),(om[0]-1,om[1]+10)),((om[0]+6,om[1]-9),(om[0]+3,om[1]+4))): 
                v=((a_[0]+b_[0])/2+3,(a_[1]+b_[1])/2); c.l([a_,v,b_],2.4,'infe',0); c.l([a_,v,b_],1.1,'brs',max(0,min(4,2+P['br'])))
    braco(u(64,-54),B,-1.1,.92,False)
    # perna de tras
    def perna(d,q):
        a=u(10 if q<0 else -2,2); f=x+d; jo=(f+13,a[1]+(G-a[1])*.42); ja=(f-7,a[1]+(G-a[1])*.74)
        c.limb(a,jo,17,11,'infe',q); c.limb(jo,ja,10,7,'infe',q); c.limb(ja,(f,G-6),7,7,'infe',q); pata(c,f,G,'infe',q,1.15)
    perna(-10,-1.2)
    # chamines
    for a_,b_,q in((26,-66,-.5),(6,-50,.2)):
        p,e=u(a_,b_),u(a_-13,b_-27); c.limb(p,e,7,6,'ferr',q); d=giro(*e,P['a']-116); c.f([d(-3,-9),d(4,-9),d(4,9),d(-3,9)],'ferr',q+.6,3,False); c.flat(c.ell(*d(4,0),2.4,7,math.radians(P['a']-116)),'brs',max(0,min(3,int(1+P['br']))))
        if not fim:
            c.f([(e[0]-6,e[1]-3),(e[0]-13-lag,e[1]-7),(e[0]-14-lag*2,e[1]-14),(e[0]-24-lag*3,e[1]-13-lag*2),(e[0]-19-lag,e[1]-5),(e[0]-11,e[1]+2)],'ferr',.9,4)
    # tronco corcunda
    m=c.f([u(-18,4),u(-15,-26),u(3,-54),u(30,-75),u(56,-78),u(76,-62),u(77,-38),u(64,-14),u(40,2),u(18,15),u(-6,16)],'infe',.15,24)
    c.sh([u(-10,16),u(20,15),u(50,0),u(72,-26),u(60,-20),u(34,-6),u(10,4)],-1,m)
    escamas(c,m,px-20,py-70,px+40,py,'infe',9)
    for a_,b_ in((-14,-28),(-4,-44),(42,-77),(56,-78)): c.f([u(a_-4,b_+5),u(a_+7,b_+2),u(a_-8,b_-13)],'ferr',.4,3,False)      # placas do dorso
    # a porta da fornalha, no peito
    p=u(58,-29); ro=math.radians(P['a']-16); c.e(*p,20,22,'ferr',.3,5,ro); c.flat(c.ell(*p,14.6,16.6,ro),'brs',0)
    n=P['br']; 
    if fim<2:
        g=c.ell(*p,14.6,16.6,ro); z=c.poly([(p[0]-14,p[1]+18),(p[0]-12,p[1]-1-n*2),(p[0]-7,p[1]+5),(p[0]-3+s*.3,p[1]-10-n*2),(p[0]+3,p[1]+2),(p[0]+8,p[1]-6-n*2),(p[0]+14,p[1]+18)])&g; c.flat(g,'brs',1 if n>-1 else 0); c.flat(z,'brs',2 if n<0 else 3)
        c.flat(c.poly([(p[0]-10,p[1]+18),(p[0]-6,p[1]+8-n*2),(p[0],p[1]-1-n*2),(p[0]+5,p[1]+8-n*2),(p[0]+10,p[1]+18)])&g,'brs',4 if n>-1 else 3)
    g=giro(*p,P['a']-16)
    for d in(-9,-3,3,9): c.l([g(d,-15),g(d,15)],2.2,'ferr',1); c.l([g(d-.6,-14),g(d-.6,12)],.9,'ferr',3)
    c.l([g(-15,0),g(15,0)],2.4,'ferr',2)
    for k in range(8): c.px(*g(18*math.cos(k*.785+.4),20*math.sin(k*.785+.4)),'ferr',5)
    # cabeca baixa, com juba de fogo
    hx,hy=u(80,-58); hx+=P['h'][0]; hy+=P['h'][1]; hy=min(hy,120); v=giro(hx,hy,P['ha'],1.12); w=giro(*v(-6,4),P['ha']+P['j'],1.12)
    c.f([u(48,-76),v(-14,-14),v(0,8),v(-8,16),u(62,-34)],'infe',-.3,12)
    if fim<2:
        for k,(a_,b_) in enumerate(((-24,2),(-20,-10),(-12,-18),(-2,-20))): q=v(a_,b_); labareda(c,q[0],q[1]+7,17+k%2*5+n*2+lag*(1 if k%2 else -1)*2,7,-7+s*.3)
    tubo(c,[v(12,-15),v(14,-28),v(26,-37),v(42,-32)],5.4,1,'ferr',-.9,ponta=True)
    c.flat(c.poly([v(-2,4),v(26,4),w(33,2),w(6,6)],False),'geng',0)
    c.f([w(-6,-4),w(8,3),w(22,2),w(35,0),w(37,8),w(26,17),w(8,18),w(-6,10)],'infe',-.35,7)
    for d,t_ in((33,13),(25,6),(18,8),(11,5)): c.f([w(d-3,3),w(d+3,3),w(d+1,3-t_)],'bone',1.2,2,False)
    m=c.f([v(-18,-4),v(-12,-17),v(2,-21),v(14,-15),v(24,-9),v(33,-8),v(35,2),v(24,6),v(8,7),v(-6,12),v(-16,6)],'infe',.45,11)
    c.sh([v(-14,4),v(2,2),v(20,1),v(34,0),v(24,7),v(8,8),v(-8,13)],-1,m); [c.l([v(d,-9),v(d+2,-4)],1.2,'infe',1,m) for d in(21,25,29)]
    for d,t_ in((31,6),(22,9),(14,5)): c.f([v(d-2.6,3.6),v(d+2.6,3.6),v(d,4+t_)],'bone',1.4,2,False)
    c.flat(c.ell(*v(31,-5),1.8,1.4),'infe',0)
    if i==5: xis(c,*v(11,-6),3.6)
    else: olho(c,v(5,-9),v(17,-4),'brs',3,1.15)
    c.f([v(0,-14),v(8,-15),v(21,-7),v(18,-4),v(6,-9)],'infe',1,4)
    m,t=tubo(c,[v(-2,-16),v(-6,-33),v(8,-46),v(27,-45)],7.4,1,'ferr',.5,ponta=True)
    for k in range(4,20,4): a_=t[k]; c.l([(a_[0]+a_[2]*a_[4],a_[1]+a_[3]*a_[4]),(a_[0]-a_[2]*a_[4],a_[1]-a_[3]*a_[4])],1.2,'ferr',1,m)
    perna(-38,.25)
    braco(u(34,-54),F,.35,1.08,True)
    if i==3:       # o chao racha e pega fogo
        for d,h in((-26,18),(-12,30),(4,40),(20,30),(33,18)): labareda(c,F[0]+16+d,G+1,h,8,d*.2)
    return c.out()

# ---------- superintendente do abismo ----------
def carimbo(c,x,y,a,k=1.0):
    u=giro(x,y,a,k); c.l([u(-30,0),u(48,0)],6,'ferr',1); c.l([u(-30,-1.4),u(48,-1.4)],1.6,'ferr',4)
    for d in range(-10,14,6): c.l([u(d,-3),u(d+3,3)],2,'abis',3)
    c.f([u(-37,0),u(-31,-5),u(-27,0),u(-31,5)],'alm',.6,3,False)
    # cabo do carimbo de um lado, base do outro
    c.f([u(40,-10),u(60,-10),u(60,10),u(40,10)],'ferr',.3,6,False)
    c.f([u(43,-10),u(57,-10),u(55,-22),u(61,-27),u(58,-34),u(42,-34),u(39,-27),u(45,-22)],'aco',.5,6)
    c.f([u(34,10),u(66,10),u(70,22),u(30,22)],'aco',.4,6,False); m=c.f([u(28,22),u(72,22),u(72,29),u(28,29)],'ferr',.5,3,False)
    c.f([u(29,29),u(71,29),u(71,33),u(29,33)],'alm',-.2,2,False); [c.px(*u(d,16),'aco',5) for d in(38,50,62)]
    c.l([u(44,0),u(50,-5),u(56,0),u(50,5),u(44,0)],1.8,'alm',3)
def superintendente(i):
    P=[dict(x=80,y=0,l=0,m=(52,34),a=-57,n=(-34,24),p=(20,-22),r=0,g=0),dict(x=80,y=2,l=0,m=(52,36),a=-56,n=(-34,27),p=(20,-22),r=4,g=1),
       dict(x=74,y=5,l=-7,m=(8,-13),a=-167,n=(24,-20),p=(22,-25),r=-8,g=2),dict(x=86,y=10,l=14,m=(36,24),a=27,n=(22,32),p=(30,-28),r=4,g=3),
       dict(x=82,y=10,l=11,m=(30,28),a=22,n=(18,36),p=(28,-28),r=7,g=1),dict(x=70,y=3,l=-12,m=(50,26),a=-50,n=(-38,4),p=(14,-22),r=-7,g=-1),
       dict(x=78,y=21,l=-2,m=(50,20),a=-52,n=(-28,30),p=(22,-24),r=2,g=-1),dict(x=80,y=0,l=0,m=(38,36),a=-60,n=(-28,30),p=(16,-16),r=0,g=-3)]
    P=pose(P,i); fim=queda(i); s=pose((0,1.6,-4,8,5,-7,-3,0),i,True); c=Quadro(); x,y,l=P['x'],P['y'],P['l']; duas=i in(2,3,4)
    if fim==2: c.af=tomba(x,G,-86,62,-27)
    q=(x,90+y); o=(x+l*.6,50+y); hx,hy=x+21+l*1.1,21+y+(3 if l>9 else 0); M=(o[0]+P['m'][0],o[1]+P['m'][1]); b=(o[0]+P['n'][0],o[1]+P['n'][1])
    if duas: b=giro(*M,P['a'])(-20,0)
    r=P['r']
    # capa rasgada
    m=c.f([(o[0]-18,o[1]-20),(o[0]+14,o[1]-20),(q[0]+20,q[1]+20),(q[0]+10-r*.3,G-14),(q[0]+2-r*.6,G-24),(q[0]-8-r,G-7),(q[0]-20-r,G-21),(q[0]-32-r*1.4,G-5),(q[0]-38-r*1.4,G-22),(q[0]-54-r*1.6,G-13),(q[0]-42-r,q[1]+6),(o[0]-34,o[1]+4)],'crm',-1,16)
    for a_,b_ in(((o[0]-20,o[1]),(q[0]-36-r*1.3,G-20)),((o[0]-12,o[1]+6),(q[0]-18-r,G-24))): c.l([a_,((a_[0]+b_[0])/2-4,(a_[1]+b_[1])/2),b_],2,'crm',0,m)
    if i==2: carimbo(c,*M,P['a'])
    def braco(om,p,w,frente):
        cot=((om[0]+p[0])/2+(-9 if frente else -6),(om[1]+p[1])/2+(9 if not duas else 5))
        c.limb(om,cot,14,10,'abis',w); c.limb(cot,p,11,9,'aco',w); d=giro(*cot,math.degrees(math.atan2(p[1]-cot[1],p[0]-cot[0])))
        c.f([d(-8,-11),d(5,-12),d(9,0),d(5,12),d(-8,11),d(-16,0)],'aco',w+.4,5); c.f([d(-10,-4),d(-10,5),d(-25,2)],'ferr',w+.7,3,False)
        L_=math.hypot(p[0]-cot[0],p[1]-cot[1]); c.f([d(L_-9,-11),d(L_-3,-11),d(L_-3,11),d(L_-9,11)],'aco',w+.6,4,False); c.l([d(L_-6,-10),d(L_-6,10)],1.2,'alm',2 if w>0 else 1)
    def punho(p,w):
        c.e(*p,9.6,8.8,'ferr',w+.6,6); [c.l([(p[0]+k-1,p[1]-6),(p[0]+k+1,p[1]+5)],1.2,'ferr',1) for k in(-4,0,4)]
    if i!=2: braco((o[0]-23,o[1]-9),b,-1.1,False)
    if not duas:
        punho(b,-.7); [c.f([(b[0]+k-2,b[1]+6),(b[0]+k+2,b[1]+6),(b[0]+k+2,b[1]+17)],'bone',-.2,2,False) for k in(-6,0,6)]
    # pernas: coxa roxa, greva de aco, pe com garras
    for d_,w in((P['p'][0],-.9),(P['p'][1],.2)):
        a_=(q[0]+(10 if w<0 else -9),q[1]+4); jo=(q[0]+d_+8,q[1]+(G-q[1])*.42); f=q[0]+d_-1
        c.limb(a_,jo,16,12,'abis',w); c.limb(jo,(f,G-7),11,8,'aco',w); pata(c,f,G,'aco',w,1.12)
        c.f([(jo[0]-11,jo[1]-7),(jo[0]+1,jo[1]-13),(jo[0]+13,jo[1]-6),(jo[0]+10,jo[1]+7),(jo[0]-8,jo[1]+8)],'aco',w+.5,6); c.f([(jo[0]+4,jo[1]-5),(jo[0]+10,jo[1]+4),(jo[0]+22,jo[1]-9)],'ferr',w+.8,3,False)
    # tronco: barriga escamada e peitoral
    m=c.f([(o[0]-26,o[1]-6),(o[0]+24,o[1]-8),(q[0]+19,q[1]-8),(q[0]+19,q[1]+7),(q[0]-19,q[1]+7),(q[0]-20,q[1]-8)],'abis',0,16); escamas(c,m,q[0]-18,o[1]+18,q[0]+20,q[1],'abis',8)
    m=c.f([(o[0]-31,o[1]-14),(o[0]-14,o[1]-25),(o[0]+12,o[1]-25),(o[0]+31,o[1]-13),(o[0]+28,o[1]+9),(o[0]+14,o[1]+22),(o[0]+2,o[1]+28),(o[0]-12,o[1]+22),(o[0]-28,o[1]+11)],'aco',.25,18)
    c.l([(o[0]+4,o[1]-24),(o[0]+5,o[1]+26)],1.6,'aco',1,m); c.l([(o[0]-26,o[1]+10),(o[0]-10,o[1]+13),(o[0]+3,o[1]+19),(o[0]+14,o[1]+13),(o[0]+27,o[1]+8)],1.8,'lat2',3,m); c.l([(o[0]-26,o[1]+12),(o[0]-10,o[1]+15),(o[0]+3,o[1]+21),(o[0]+14,o[1]+15),(o[0]+27,o[1]+10)],1.1,'aco',0,m)
    n=max(1,min(4,2+int(P['g']))); c.f([(o[0]+19,o[1]-11),(o[0]+27,o[1]-1),(o[0]+19,o[1]+10),(o[0]+11,o[1]-1)],'ferr',.4,3,False); c.flat(c.poly([(o[0]+19,o[1]-7),(o[0]+23.6,o[1]-1),(o[0]+19,o[1]+6),(o[0]+14.4,o[1]-1)],False),'alm',n if fim<2 else 0)
    for d in(-1,1): c.l([(o[0]+5+d*10,o[1]-2),(o[0]+5+d*20,o[1]-8)],1.3,'alm',n-1 if fim<2 else 0,m)
    # cinto com caveira e saiote de placas
    for k,(d,h) in enumerate(((-15,20),(15,20),(0,27))): c.f([(q[0]+d-9,q[1]+3),(q[0]+d+9,q[1]+3),(q[0]+d+8-s*.2,q[1]+h-5),(q[0]+d-s*.4,q[1]+h+4),(q[0]+d-8-s*.2,q[1]+h-5)],'aco' if k<2 else 'crm',.1+k*.1,6,False); c.l([(q[0]+d-7,q[1]+h-7),(q[0]+d-s*.3,q[1]+h),(q[0]+d+7,q[1]+h-7)],1.3,'lat2',3)
    c.l([(q[0]-20,q[1]+2),(q[0]+19,q[1]+2)],8,'ferr',1); c.l([(q[0]-20,q[1]-1),(q[0]+19,q[1]-1)],1.4,'ferr',4)
    c.e(q[0]+1,q[1]+1,8,7.4,'bone',.8,5); c.f([(q[0]-3,q[1]+5),(q[0]+5,q[1]+5),(q[0]+4,q[1]+12),(q[0]-2,q[1]+12)],'bone',.4,2,False); [c.flat(c.ell(q[0]+d,q[1]+1,2,2.4),'coal',0) for d in(-2,4)]
    # gola e elmo
    c.f([(hx-20,hy+8),(hx-10,hy+16),(hx+8,hy+20),(hx+20,hy+12),(hx+16,hy+26),(o[0]-2,o[1]-8),(o[0]-20,o[1]-14)],'ferr',-.2,6)
    tubo(c,[(hx+9,hy-9),(hx+22,hy-15),(hx+34,hy-22),(hx+32,hy-32)],5.4,1,'ferr',-.8,ponta=True)
    m=c.f([(hx-15,hy-4),(hx-9,hy-16),(hx+4,hy-18),(hx+15,hy-10),(hx+20,hy+2),(hx+16,hy+14),(hx+9,hy+23),(hx+1,hy+15),(hx-11,hy+12)],'aco',.45,12)
    c.l([(hx+7,hy-17),(hx+10,hy-2),(hx+9,hy+22)],2,'aco',5,m); c.l([(hx+9,hy-16),(hx+12,hy-2),(hx+11,hy+20)],1.2,'aco',1,m)
    for k in range(3): c.l([(hx+13,hy+7+k*3.4),(hx+18-k,hy+6+k*3.4)],1.3,'coal',0,m); c.l([(hx+1,hy+8+k*3.2),(hx+6,hy+9+k*3.2)],1.3,'coal',0,m)
    if i==5: xis(c,hx+3,hy+1,3,'alm',2); xis(c,hx+15,hy+1,2.4,'alm',2)
    else:
        olho(c,(hx-3,hy-2),(hx+8,hy+3),'alm',3,1.1); olho(c,(hx+18.6,hy-1),(hx+12.6,hy+3),'alm',3,.9)
        if P['g']>1.5: c.l(curva4([(hx-3,hy-2),(hx-14,hy-7),(hx-24-s,hy-5),(hx-31-s,hy-12)]),1.8,'alm',3)
    c.l([(hx-14,hy-6),(hx+3,hy-9),(hx+17,hy-7)],2.6,'lat2',3)
    m,t=tubo(c,[(hx-10,hy-9),(hx-25,hy-12),(hx-37,hy-19),(hx-34,hy-31)],7,1,'ferr',.5,ponta=True)
    for k in range(4,20,4): a_=t[k]; c.l([(a_[0]+a_[2]*a_[4],a_[1]+a_[3]*a_[4]),(a_[0]-a_[2]*a_[4],a_[1]-a_[3]*a_[4])],1.2,'ferr',1,m)
    for d,h in((-6,10),(3,14),(11,9)): c.f([(hx+d-4,hy-12),(hx+d+4,hy-13),(hx+d-1,hy-15-h)],'ferr',.6,3,False)
    # braco da frente e o carimbo
    om=(o[0]+(9 if not duas else 7),o[1]-4) if i!=2 else (o[0]-17,o[1]-11)
    if fim==2: g,c.af=c.af,None; carimbo(c,166,G-49,86); c.af=g
    elif i!=2: carimbo(c,*M,P['a'])
    if duas and i!=2: punho(b,-.3)
    braco(om,M,.3,True); punho(M,.35)
    # ombreira com pontas
    for d,h in((-13,15),(-2,17)): c.f([(om[0]+d-5,om[1]-9),(om[0]+d+5,om[1]-9),(om[0]+d*1.5-11,om[1]-10-h)],'ferr',.4,3,False)
    m=c.f([(om[0]-20,om[1]+8),(om[0]-17,om[1]-10),(om[0]-2,om[1]-18),(om[0]+14,om[1]-11),(om[0]+19,om[1]+7),(om[0],om[1]+3)],'aco',.6,10); c.l([(om[0]-18,om[1]+5),(om[0],om[1]),(om[0]+17,om[1]+4)],1.8,'lat2',3,m)
    if i==3:       # carimbada: onda verde
        p=giro(*M,P['a'])(50,33); c.l([(p[0]-34,G),(p[0]+18,G)],2.4,'alm',4)
        for d,h in((-30,12),(-18,20),(-4,14),(8,20),(19,11)): c.f([(p[0]+d-3.4,G),(p[0]+d+3.4,G),(p[0]+d*1.2,G-h)],'alm',1,2,False)
    return c.out()

# ---------- devorador de curriculos ----------
def folha(c,x,y,a,k=1.0,q=.7):
    u=giro(x,y,a,k); c.f([u(-7,-9),u(4,-9),u(7,-6),u(7,9),u(-7,9)],'lin',q,3,False); c.f([u(-5,-7),u(-1,-7),u(-1,-2),u(-5,-2)],'cob',.6,1,False)
    for d in(1,4,7): c.l([u(-4,d),u(5 if d<7 else 1,d)],1,'lin',1)
def devorador(i):
    # w,h = metade da largura e altura do corpo; g = boca aberta; m = garra do bracao
    P=[dict(x=80,w=56,h=96,l=0,g=20,m=(66,60),ca=0,r=0),dict(x=80,w=57.5,h=93,l=0,g=23,m=(67,64),ca=3,r=4),
       dict(x=70,w=54,h=104,l=-9,g=30,m=(12,12),ca=-62,r=-6),dict(x=92,w=61,h=88,l=14,g=40,m=(88,90),ca=30,r=10),
       dict(x=88,w=60,h=88,l=9,g=12,m=(84,86),ca=26,r=5),dict(x=70,w=52,h=99,l=-13,g=34,m=(42,32),ca=-34,r=-8),
       dict(x=80,w=62,h=74,l=-4,g=26,m=(68,92),ca=30,r=2),dict(x=80,w=74,h=48,l=4,g=9,m=(92,128),ca=-14,r=0)]
    P=pose(P,i); fim=queda(i); s=pose((0,1.6,-3,6,4,-6,-2,0),i,True); c=Quadro(); x,w,h,l=P['x'],P['w'],P['h'],P['l']; b=G-4; g=P['g']; lag=getattr(i,'lag',0)
    u=lambda a,q_:(x+a*w+l*q_,b-q_*h)
    # curriculos no chao
    for a_,d_ in((-60,8),(-46,-14),(60,12)): folha(c,x+a_,G-2,80+d_,.8,-.3)
    # perna e bracinho de tras
    c.limb(u(.5,.2),u(.62,.06),15,12,'carn',-1.1); pata(c,u(.68,0)[0],G,'carn',-1.1,1.1)
    # corpo: um saco de carne
    m=c.f([u(-1,.06),u(-1.04,.3),u(-.9,.62),u(-.62,.88),u(-.2,1),u(.24,.98),u(.6,.84),u(.88,.56),u(1.0,.3),u(.96,.05),u(.4,-.03),u(-.5,-.03)],'carn',.1,30)
    c.sh([u(-.9,.02),u(-.8,.16),u(0,.1),u(.9,.12),u(.96,0),u(0,-.05)],-1,m)
    rng=np.random.default_rng(4)
    for k in range(22):        # verrugas e veias
        a_,q_=rng.uniform(-.88,.75),rng.uniform(.12,.93)
        if a_*a_+(q_-.4)**2*1.6<.95: p=u(a_,q_); t_=rng.uniform(1.6,3.8); c.e(p[0],p[1],t_,t_*.85,'carn',.9,3); c.l([(p[0]-t_,p[1]+t_),(p[0]+t_*.6,p[1]+t_+.6)],1,'carn',1,m)
    for a_ in((-.9,.5,-.6,.66,-.4,.6),(-.7,.24,-.5,.32,-.36,.24),(-.3,.93,-.1,.84,.02,.9)): c.l([u(*a_[:2]),u(*a_[2:4]),u(*a_[4:])],1.6,'carn',1,m)
    # espinhos de osso nas costas
    for a_,q_,t_ in((-1.0,.44,11),(-.86,.68,15),(-.6,.88,18),(-.28,.98,14)): p=u(a_,q_); d=math.atan2(q_-.45,a_); c.f([(p[0]-4,p[1]+4),(p[0]+5,p[1]+2),(p[0]+math.cos(d)*t_-3,p[1]-math.sin(d)*t_)],'bone',.1,3,False)
    # olhos demais
    for k,(a_,q_,r0) in enumerate(((.42,.80,7.4),(.12,.86,5),(.66,.68,4.6),(-.12,.76,3.6),(.3,.95,3.2))):
        p=u(a_,q_); c.e(p[0],p[1],r0+2.4,r0+2,'carn',-.6,3)
        if i==5: xis(c,*p,r0*.6)
        else:
            c.flat(c.ell(*p,r0,r0*.88),'lin',4); c.flat(c.ell(p[0]+1,p[1]+1.6,r0*.9,r0*.6),'lin',3); c.flat(c.ell(p[0]+r0*.32,p[1]+.6,r0*.52,r0*.56),'brs',2); c.flat(c.ell(p[0]+r0*.36,p[1]+.6,r0*.18+.6,r0*.42),'coal',0); c.px(p[0],p[1]-r0*.4,'lin',4)
            c.l([(p[0]-r0-1,p[1]-r0*.9),(p[0]+r0+1,p[1]-r0*.45)],2.6,'carn',1)
    # a boca, de um lado ao outro do corpo
    cx,cy=u(.24,.36); W3=w*.82; q1=lambda t:(cx+math.cos(t)*W3,cy-math.sin(t)*(g*.62 if math.sin(t)>0 else g*.8)-math.cos(t)*4)
    T=np.linspace(0,2*np.pi,30,endpoint=False); fora=[(cx+(p[0]-cx)*1.1,cy+(p[1]-cy)*1.12+(4 if p[1]>cy else -4)) for p in map(q1,T)]
    c.f(fora,'geng',.2,5); boca=c.flat(c.poly([q1(t) for t in T]),'geng',0)
    lg=c.f([(cx-W3*.5,cy+g*.7),(cx-W3*.2,cy+g*.18),(cx+W3*.3,cy+g*.2),(cx+W3*.6,cy+g*.75),(cx,cy+g)],'geng',.8,8)
    if fim<2:
        folha(c,cx-W3*.12,cy+g*.05,-18+s,.9*min(1,g/18)); folha(c,cx+W3*.36,cy+g*.12,28-s,.9*min(1,g/18),.4)
    for k in range(9):         # dentes tortos, em cima e embaixo
        t=math.pi*(.07+k*.1075); p=q1(t); z=(8+(k*5%4)*2.6)*min(1.2,.45+g/34); c.f([(p[0]-4.4,p[1]-3),(p[0]+4.4,p[1]-3),(p[0]+(k%3-1)*1.6,p[1]+z)],'bone',1.1-(k<2)*.6,3,False)
        p=q1(-t); z=(7+(k*7%5)*2.2)*min(1.2,.45+g/34); c.f([(p[0]-4.6,p[1]+3.4),(p[0]+4.6,p[1]+3.4),(p[0]+(k%2*2-1)*1.4,p[1]-z)],'bone',.9-(k<2)*.6,3,False)
    if fim<2:                 # gravata que sobrou de alguem, e baba
        p=q1(-1.35); d=s*.5; c.f([(p[0]-3,p[1]-2),(p[0]+4,p[1]-2),(p[0]+3,p[1]+3),(p[0]-2,p[1]+3)],'cob',.8,2,False); c.f([(p[0]-2,p[1]+2),(p[0]+3,p[1]+2),(p[0]+6-d,p[1]+17),(p[0]+1-d,p[1]+22),(p[0]-4-d,p[1]+17)],'cob',.5,3,False); c.l([(p[0]-2-d*.5,p[1]+10),(p[0]+4-d*.5,p[1]+7)],1.4,'cob',5)
        p=q1(-.7); c.l([p,(p[0]+1,p[1]+8+lag*3)],1.8,'geng',4); p=q1(-2.3); c.l([p,(p[0],p[1]+6+lag*2)],1.6,'geng',4)
    # perna curta da frente
    c.limb(u(-.5,.2),(u(-.52,0)[0],G-10),18,14,'carn',.25); pata(c,u(-.5,0)[0],G,'carn',.25,1.3)
    # bracinho inutil
    p=u(-.62,.5); q_=(p[0]-16-s*.4,p[1]+13); c.limb(p,q_,8,5,'carn',.5); [c.l([q_,(q_[0]+d,q_[1]+9)],2.2,'bone',2) for d in(-5,0,5)]
    # o bracao: osso e tendao, sai do ombro e passa por cima da boca
    om=u(-.3,.72) if fim<2 else u(-.1,.8); M=(x+P['m'][0],P['m'][1]); dx,dy=M[0]-om[0],M[1]-om[1]; D=math.hypot(dx,dy) or 1
    k_=max(16,52-D*.2); cot=(om[0]+dx*.42+dy/D*k_*(.75 if i!=2 else .3),om[1]+dy*.42-abs(dx)/D*k_-(6 if i!=2 else -16))
    c.limb(om,cot,14,9,'carn',.5); c.limb(cot,M,9.4,7,'carn',.6); c.e(*cot,9.6,9,'carn',.8,7); c.f([(cot[0]-7,cot[1]-3),(cot[0]+5,cot[1]-6),(cot[0]-6,cot[1]-20)],'bone',.4,3,False)
    c.l([(om[0]+2,om[1]-4),(cot[0]+2,cot[1]+2),(M[0]-2,M[1]-1)],1.5,'carn',1); 
    v=giro(*M,P['ca']+58); c.e(*M,11,10,'carn',.7,7)
    for k,(d,t_) in enumerate(((-9,24),(-3,30),(4,29),(10,22))): c.limb(v(4,d*.7),v(t_*.56,d*1.25),4,3,'carn',.6); c.f([v(t_*.5,d*1.25-3.2),v(t_*.5,d*1.25+3.2),v(t_*1.12,d*1.0+4)],'bone',.8,3,False)
    c.limb(v(-2,-8),v(-1,-18),3.8,2.8,'carn',.4); c.f([v(-3.4,-16),v(2,-17),v(8,-27)],'bone',.6,2,False)
    if i==3:
        for a_,q_,r_ in((104,30,20),(88,14,-30),(112,62,50)): folha(c,x-12+a_,q_,r_,.8)
    return c.out()

NOVOS={'fornalheiro':fornalheiro,'superintendente_do_abismo':superintendente,'devorador_de_curriculos':devorador}
TEMPOS={'fornalheiro':tempos(1.5,(2,0,2,.3)),'superintendente_do_abismo':tempos(1.5,(0,0,2,.12)),'devorador_de_curriculos':tempos(1.6,(0,0,2,.4))}
def um(t): n,k=t; q=TEMPOS[n][k]; r=NOVOS[n](q); return corta_chao(r,H2-4) if queda(q) else r
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); tarefas=[(n,k) for n in NOVOS for k in range(12)]
    with ProcessPoolExecutor(6) as e: prontos=dict(zip(tarefas,e.map(um,tarefas)))
    for n in NOVOS:
        b=Image.new('RGBA',(W2*12,H2)); [b.paste(prontos[n,k],(k*W2,0)) for k in range(12)]; b.save(f'{saida}/{n}.png')
