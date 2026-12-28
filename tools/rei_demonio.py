"""Rei Demonio em tres formas, uma por etapa: Entrevista, Hora Extra e Contraproposta. 370x192 por quadro, 12 quadros (ver tools/quadros.py), pe a 4 px da borda.
Salva tambem os dois retratos dele: rei_demonio, antes da luta, e rei_cansado, depois.
Uso: python3 tools/rei_demonio.py [pasta de saida]"""
import os,sys
from inimigos_castelo import *
R.update({
 'rpl':hexs('240612 4e0e1c 861c26 c03832 ea6a4c ffb486'),
 'rcp':hexs('1c0412 420a1e 74142a aa2430 dc4640 ff8a68'),
 'rte':hexs('08080f 141522 242739 3a3f58 5c6382 98a0c0'),
 'rch':hexs('10101c 24263a 40455e 666d8a 98a0b8 dce0ea'),
 'rba':hexs('16141c 2c2a36 4c4a58 78788a a8a8b6 dadae2'),
 'run':hexs('0a1236 14265e 2042a0 3a6cd2 6ca4f0 b4d8ff'),
 'ror':hexs('3c1c10 7e4818 c07e24 ecb440 ffe27c fffad0'),
 'fgr':hexs('5a0c08 b02c0c f0641c ffa838 ffe078 fffbe0'),
})
def coroa(c,u,k=1.0):
    m=c.f([u(-17*k,4),u(-21*k,-14*k),u(-12*k,-6*k),u(-8*k,-22*k),u(-1*k,-8*k),u(5*k,-25*k),u(9*k,-8*k),u(18*k,-20*k),u(19*k,-5*k),u(26*k,-12*k),u(22*k,5),u(3,8)],'ror',.6,6)
    c.l([u(-17*k,3),u(3,7),u(22*k,4)],2.4,'ror',4,m)
    for a,b in((-8,-22),(5,-25),(18,-20)): c.e(*u(a*k,b*k),2.4,2.4,'ror',1,2)
    c.e(*u(5*k,-2),4,4.4,'san',.9,3); c.px(*u(4*k,-3.6),'cam',5); [c.e(*u(a*k,-1),2.2,2.4,'azu',1,2) for a in(-8,16)]
def bico(c,u,chama,s,k=1.0):
    """bico de bomba de gasolina; u(0,0) e onde ele encaixa, x para a frente"""
    c.f([u(-2*k,-8*k),u(20*k,-10*k),u(26*k,-5*k),u(26*k,7*k),u(16*k,10*k),u(-2*k,8*k)],'san',.6,6,False); c.f([u(2*k,-7*k),u(17*k,-8*k),u(17*k,-3*k),u(2*k,-2*k)],'cam',.8,3,False)
    c.l([u(0,11*k),u(8*k,18*k),u(20*k,16*k),u(22*k,8*k)],2.4,'rch',2); c.f([u(24*k,-5*k),u(40*k,-5*k),u(50*k,2*k),u(47*k,8*k),u(37*k,3*k),u(24*k,4*k)],'rch',1,5,False)
    t=u(49*k,5*k)
    if chama: fogo(c,t[0],t[1]+3,chama,chama*.3,s,'fgr')
    return t
def jato(c,t,a,L,s,g=1.0):
    """lingua de fogo saindo do bico"""
    u=giro(*t,a)
    for f,n in((1,1),(.78,2),(.56,3),(.32,5)):
        c.flat(c.poly(curva4([u(0,-3*f*g),u(L*.3*f,-11*f*g),u(L*.55*f,-13*f*g+s),u(L*.8*f,-21*f*g),u(L*f,-9*f*g)])+curva4([u(L*f,-9*f*g),u(L*.84*f,-2*f*g),u(L*1.06*f,5*f*g),u(L*.78*f,8*f*g),u(L*.9*f,20*f*g),u(L*.55*f,14*f*g),u(L*.3*f,11*f*g),u(0,3*f*g)]),False),'fgr',n)
def rei(i,fase,busto=False):
    """busto: so do peito para cima, em 96x96 e sem a arma, para o retrato; o da terceira forma ja perdeu a coroa"""
    P=[dict(x=104,y=0,l=5,h=(0,0),m=(64,24),a=-83,n=(-42,30),s=0,j=4,p=(26,-26)),dict(x=104,y=2.4,l=5,h=(0,1.6),m=(64,26),a=-82,n=(-42,32),s=4,j=6,p=(26,-26)),
       dict(x=94,y=6,l=-10,h=(-2,1),m=(24,16),a=-16,n=(-46,14),s=-9,j=16,p=(32,-32)),dict(x=108,y=12,l=20,h=(6,5),m=(50,8),a=8,n=(-50,2),s=16,j=26,p=(42,-41)),
       dict(x=106,y=11,l=16,h=(4,5),m=(46,18),a=24,n=(-48,14),s=10,j=12,p=(38,-37)),dict(x=92,y=1,l=-15,h=(-8,-3),m=(58,16),a=-98,n=(-48,-4),s=-14,j=22,p=(18,-32)),
       dict(x=100,y=20,l=12,h=(5,10),m=(50,20),a=-66,n=(-34,36),s=3,j=14,p=(30,-29)),dict(x=100,y=33,l=16,h=(9,16),m=(40,46),a=0,n=(-26,44),s=0,j=8,p=(26,-26))]
    if fase==3:
        for p,m,a in zip(P,((44,12),(44,14),(48,0),(50,-2),(46,6),(44,2),(42,18),(38,42)),(-34,-32,-62,2,14,-60,20,30)): p['m'],p['a']=m,a
    P=pose(P,i); fim=queda(i); c=T(370,192,60,.88); x,y,l,s=P['x'],P['y'],P['l'],P['s']
    if busto: c=S(96,96); c.g=(-79,83,1.0)
    q=(x,66+y); o=(x+l*.85,20+y); hx,hy=o[0]+18+P['h'][0]+l*.25,o[1]-40+P['h'][1]; M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    cal=('rte','rte','run')[fase-1]; man=('rte','cam','run')[fase-1]; f3=fase==3
    # brasas atras na hora extra
    if fase==2 and fim<2:
        for a,b,h,w in((-34,8,52,13),(-22,-10,60,14),(-6,-20,50,12),(16,-18,38,10)): fogo(c,o[0]+a,o[1]+b,h+(s*.5 if s>0 else 0),w,-10-s*.9,'fgr')
    # capa
    if not f3:
        t=s if fim<2 else 0; rasgo=fase==2
        z=[(o[0]-24,o[1]-22),(o[0]+18,o[1]-22),(q[0]+26,q[1]+20)]+([(q[0]+20,G-2),(q[0]-8-t*.6,G),(q[0]-34-t,G-1),(q[0]-72-t*1.4,G),(q[0]-92-t*1.7,G-7)] if not rasgo else [(q[0]+16,G-12),(q[0]+6,G-24),(q[0]-8-t*.6,G-3),(q[0]-20-t*.8,G-26),(q[0]-36-t,G-4),(q[0]-44-t*1.2,G-24),(q[0]-80-t*1.6,G-10)])+[(q[0]-60-t*1.2,q[1]+8),(o[0]-44-t*.4,o[1]+14),(o[0]-38,o[1]-8)]
        m=c.f(z,'rcp',-.1,22)
        for a,b in((-28,-60),(-16,-38),(-4,-14)): c.l(curva4([(o[0]+a,o[1]),(q[0]+(a+b)/2-6-t*.6,q[1]-4),(q[0]+b-t*1.2,G-12)]),2.6,'rcp',1,m); c.l(curva4([(o[0]+a+4,o[1]),(q[0]+(a+b)/2-1-t*.6,q[1]-4),(q[0]+b+5-t*1.2,G-12)]),1.3,'rcp',4,m)
        if not rasgo: c.l([(q[0]-91-t*1.7,G-6),(q[0]-72-t*1.4,G-2),(q[0]-34-t,G-3),(q[0]-8-t*.6,G-2),(q[0]+20,G-3)],2.4,'ror',3,m)
        else: [c.l([(z[k][0]-4,z[k][1]-3),(z[k][0]+4,z[k][1]-3)],2.6,'fgr',3,m) for k in(3,5,7,9)]
        g=c.f([(o[0]-20,o[1]-16),(o[0]-45,o[1]-46),(o[0]-28,o[1]-43),(o[0]-24,o[1]-60),(o[0]-8,o[1]-42),(o[0]+14,o[1]-22)] if fase==1 else [(o[0]-20,o[1]-16),(o[0]-42,o[1]-38),(o[0]-24,o[1]-37),(o[0]-8,o[1]-32),(o[0]+14,o[1]-22)],'rcp',.1,8); c.l([(o[0]-42,o[1]-44),(o[0]-28,o[1]-40),(o[0]-23,o[1]-56),(o[0]-7,o[1]-39)] if fase==1 else [(o[0]-39,o[1]-36),(o[0]-24,o[1]-34),(o[0]-8,o[1]-29)],2.2,'ror',3,g)
    # tanque nas costas e mangueira ate a arma
    ta=giro(o[0]-32,o[1]+2,l*.6-6)
    if fase>1:
        c.f([ta(-13,-26),ta(11,-28),ta(13,24),ta(-12,24)],'san' if f3 else 'rch',-.3,10); c.f([ta(-9,-16),ta(7,-17),ta(7,-3),ta(-9,-3)],'cam',.2,3,False); c.l([ta(-6,-11),ta(4,-11)],1.6,'coal',1); c.l([ta(-6,-7),ta(2,-7)],1.6,'san',2); c.l([ta(-12,10),ta(12,9)],3,'ror',2)
    # braco de tras
    s1=(o[0]-26,o[1]-9); e=((s1[0]+N[0])/2-8,(s1[1]+N[1])/2+4); c.limb(s1,e,14,11,man,-.9); c.limb(e,N,11,9,'rpl' if fase>1 else man,-.7)
    if fase==1: c.l([(N[0]-9,N[1]-8),(N[0]+7,N[1]-9)],4,'cam',3)
    if fim<2:
        if fase==1:      # curriculo na prancheta
            u=giro(N[0]-4,N[1]+8,-12-s*.6); c.f([u(-17,-14),u(15,-14),u(15,28),u(-17,28)],'lea',.2,5,False); c.f([u(-13,-9),u(11,-9),u(11,24),u(-13,24)],'cam',.5,4,False); c.f([u(-7,-17),u(5,-17),u(5,-10),u(-7,-10)],'rch',.8,3,False); [c.l([u(-3,b),u(8,b)],1.5,'coal',2) for b in(-4,0)]; [c.l([u(-10,b),u(8-(b%3)*2,b)],1.5,'coal',2) for b in(8,12,16)]; c.f([u(-11,-6),u(-5,-6),u(-5,2),u(-11,2)],'azu',.4,2,False); xis(c,*u(4,20),3,'san',3)
        elif fase==2:    # cafe em chamas
            caneca(c,N[0]-6,N[1]-4,-6-s*.8); fogo(c,N[0]-7,N[1]-17,20,8,-s*.4,'fgr')
        else:            # a proposta de contrato
            u=giro(N[0]-2,N[1]+6,8-s*.8); c.f([u(-13,-10),u(12,-10),u(13,22),u(3,25),u(-13,21)],'cam',.4,4,False); [c.l([u(-9,b),u(8,b)],1.5,'coal',2) for b in(-4,1,6)]; c.l(curva4([u(-8,15),u(-3,11),u(1,17),u(8,12)]),1.6,'azu',3); c.e(*u(6,19),3,3,'san',.8,2)
    unhas(c,N,96,'rpl',-.1,1.15)
    w=giro(*M,P['a'])
    if fim==2: w=giro(o[0]+42,G-7,2)
    if f3 or fase==2:      # mangueira
        b=w(-8,0) if f3 else w(-66,0); ini=ta(-2,26); c_=[ini,(ini[0]+8,G-6),(q[0]+30,G-3),((q[0]+M[0])/2+22,min(G-4,M[1]+44)),b] if f3 else [ini,(ini[0]+10,G-4),(q[0]+34,G-2),b]
        h=curva4(c_); c.l(h,6,'coal',1); c.l([(a,d-1.6) for a,d in h],1.6,'coal',4)
    # pernas
    def perna(d,k):
        a_=(q[0]+(11 if k<0 else -11),q[1]+3)
        if fim==2:
            jo=(a_[0]+(30 if k<0 else 18),G-10); c.limb(a_,jo,17,12,cal,k+.3); c.limb(jo,(jo[0]-34,G-7),11,8,cal,k+.1); return
        jo=(q[0]+d*.75+9,(q[1]+G)/2-3); p_=(q[0]+d,G-9); c.limb(a_,jo,17,13,cal,k+.3); c.limb(jo,p_,12.4,10,cal,k+.2)
        if fase==2: c.f([(jo[0]-9,jo[1]-8),(jo[0]+7,jo[1]-9),(jo[0]+13,jo[1]),(jo[0]+5,jo[1]+12),(jo[0]-7,jo[1]+9)],'ror',k*.6+.1,5)
        c.f([(p_[0]-13,G),(p_[0]-12,G-13),(p_[0]+8,G-14),(p_[0]+24,G-6),(p_[0]+26,G)],'coal' if f3 else 'rch',k*.5+(.6 if f3 else -.5),6); c.l([(p_[0]-12,G-1.6),(p_[0]+25,G-1.6)],2,'coal',0 if not f3 else 1)
        if not f3: c.l([(p_[0]-11,G-12),(p_[0]+9,G-13)],2.4,'ror',2 if k<0 else 3)
    perna(P['p'][0],-1); perna(P['p'][1],0)
    # tronco
    B=[(q[0]-22,q[1]+8),(q[0]-24,q[1]-10),(o[0]-36,o[1]+8),(o[0]-35,o[1]-14),(o[0]-16,o[1]-27),(o[0]+17,o[1]-26),(o[0]+35,o[1]-11),(o[0]+33,o[1]+11),(q[0]+23,q[1]-9),(q[0]+22,q[1]+8)]
    m=c.f(B,man if fase!=2 else 'cam',.35,24)
    if fase==1:
        for a in range(-30,34,7): c.l([(o[0]+a,o[1]-26),(q[0]+a*.72,q[1]+8)],1.1,'rte',4 if a%2 else 3,m)
        c.f([(o[0]-9,o[1]-26),(o[0]+21,o[1]-26),(o[0]+19,o[1]-4),(o[0]+10,o[1]+22),(o[0]-2,o[1]-4)],'cam',.4,4,False)
        c.f([(o[0]+5,o[1]-21),(o[0]+14,o[1]-21),(o[0]+12,o[1]-13),(o[0]+17-s*.2,o[1]+6),(o[0]+10-s*.4,o[1]+20),(o[0]+4-s*.2,o[1]+6),(o[0]+8,o[1]-13)],'san',.8,5)
        c.f([(o[0]-9,o[1]-28),(o[0]-23,o[1]-17),(o[0]-15,o[1]-6),(o[0]-20,o[1]-1),(o[0]+9,o[1]+27),(o[0]-1,o[1]-4)],'rte',1.3,5,False); c.f([(o[0]+21,o[1]-27),(o[0]+31,o[1]-15),(o[0]+25,o[1]-6),(o[0]+29,o[1]-1),(o[0]+10,o[1]+27),(o[0]+18,o[1]-4)],'rte',1,5,False)
        [c.e(o[0]+10-l*.1*k,o[1]+31+k*8,2,2,'ror',.8,2) for k in(0,1)]; c.f([(o[0]-29,o[1]+1),(o[0]-17,o[1]+3),(o[0]-17,o[1]+7),(o[0]-29,o[1]+5)],'san',.6,2,False)
        c.l(curva4([(q[0]-19,q[1]-9),(q[0]-8,q[1]-2),(q[0]+8,q[1]-12)]),1.8,'ror',4)
    elif fase==2:      # camisa rasgada, peito aberto e couraca rachada
        z=c.f([(o[0]-6,o[1]-26),(o[0]+24,o[1]-22),(o[0]+27,o[1]-3),(q[0]+14,q[1]-6),(q[0]+2,q[1]+1),(o[0]-3,o[1]+9),(o[0]-9,o[1]-6)],'rpl',.7,13); c.l(curva4([(o[0]-6,o[1]-5),(o[0]+3,o[1]+2),(o[0]+12,o[1]-3)]),2.2,'rpl',1,z); c.l(curva4([(o[0]+12,o[1]-3),(o[0]+20,o[1]+1),(o[0]+27,o[1]-6)]),2.2,'rpl',1,z); c.l([(o[0]+12,o[1]-20),(o[0]+11,o[1]+2),(q[0]+9,q[1]-4)],2,'rpl',1,z); [c.l([(o[0]+1,o[1]+k),(o[0]+21,o[1]+k-1)],1.8,'rpl',2,z) for k in(11,20)]
        for p in([(20,-20),(15,-12),(19,-7),(14,0)],[(3,-14),(8,-9),(5,-3)],[(5,14),(10,19),(7,25)]): c.l([(o[0]+a,o[1]+b) for a,b in p],2.6,'fgr',1,z); c.l([(o[0]+a,o[1]+b) for a,b in p],1.3,'fgr',4,z)
        k_=c.f([(o[0]-36,o[1]-14),(o[0]-18,o[1]-26),(o[0]-9,o[1]-25),(o[0]-15,o[1]-6),(o[0]-6,o[1]+9),(q[0]-3,q[1]-6),(q[0]-2,q[1]+6),(q[0]-22,q[1]+8),(q[0]-24,q[1]-10),(o[0]-36,o[1]+8)],'rte',.8,14,False)
        for a,b in((-13,12),(-9,25)): c.e(o[0]+a,o[1]+b,2.4,2.4,'ror',.8,2)
        c.l([(o[0]-34,o[1]+6),(o[0]-24,o[1]+12),(o[0]-29,o[1]+20),(o[0]-19,o[1]+27)],2.4,'fgr',2,k_); c.l([(o[0]-33,o[1]+7),(o[0]-24,o[1]+12),(o[0]-29,o[1]+20)],1.2,'fgr',4,k_)
        for a,b in((2,5),(-1,17)): c.e(o[0]+a-4,o[1]+b,2.8,2.4,'cafe',.4,2)
        c.f([(o[0]+2-s*.2,o[1]-24),(o[0]+10-s*.2,o[1]-22),(o[0]+3-s*.8,o[1]-6),(o[0]-3-s*1.2,o[1]+13),(o[0]-9-s*1.1,o[1]+4),(o[0]-1-s*.5,o[1]-12)],'san',.5,4)
    else:              # uniforme de frentista
        c.l([(o[0]+9,o[1]-24),(o[0]+11,o[1]+8),(q[0]+8,q[1]+7)],2,'run',1,m); c.l([(o[0]-38,o[1]+13),(o[0]+36,o[1]+11)],7,'ror',3,m); c.l([(o[0]-38,o[1]+13),(o[0]+36,o[1]+11)],2.6,'cam',4,m)
        c.f([(o[0]-7,o[1]-28),(o[0]-15,o[1]-17),(o[0]-1,o[1]-10),(o[0]+9,o[1]-20)],'run',1.4,4,False); c.f([(o[0]+20,o[1]-27),(o[0]+27,o[1]-17),(o[0]+17,o[1]-10),(o[0]+9,o[1]-20)],'run',1.1,4,False); c.f([(o[0]+2,o[1]-26),(o[0]+17,o[1]-26),(o[0]+9,o[1]-17)],'rpl',.4,3,False)
        c.f([(o[0]-26,o[1]-9),(o[0]-7,o[1]-8),(o[0]-7,o[1]+3),(o[0]-26,o[1]+2)],'cam',.6,3,False); c.l(curva4([(o[0]-23,o[1]-3),(o[0]-18,o[1]-5),(o[0]-14,o[1]-2),(o[0]-10,o[1]-4)]),1.6,'azu',2)
        c.f([(o[0]+16,o[1]-6),(o[0]+30,o[1]-7),(o[0]+30,o[1]+4),(o[0]+17,o[1]+5)],'run',1,3,False); c.l([(o[0]+21,o[1]-11),(o[0]+21,o[1]-3)],2,'san',3); c.l([(o[0]+26,o[1]-11),(o[0]+26,o[1]-3)],2,'rch',4)
        for a,b in((-14,24),(4,29),(-20,-14)): c.e(o[0]+a,o[1]+b,4,3,'run',-1.6,3)
        c.f([(q[0]-19,q[1]+4),(q[0]-7,q[1]+4),(q[0]-8-s*.4,q[1]+25),(q[0]-13-s*.5,q[1]+21),(q[0]-20-s*.5,q[1]+27)],'san',.4,5)
    c.l([(q[0]-23,q[1]+3),(q[0]+22,q[1]+2)],7.4 if not f3 else 6,'ror' if not f3 else 'lea',2 if not f3 else 1)
    if not f3: c.e(q[0]+7,q[1]+3,8.4,8,'ror',.8,5); c.e(q[0]+7,q[1]+3,5,4.8,'rpl',.7,3); [c.px(q[0]+a,q[1]+2,'fgr',5) for a in(5,6,9,10)]
    else: c.f([(q[0]+3,q[1]-3),(q[0]+13,q[1]-3),(q[0]+13,q[1]+7),(q[0]+3,q[1]+7)],'rch',.8,3,False)
    # gola de pele ou ombreiras
    if not f3:
        for k in range(12 if fase==1 else 6): t=k/11; c.e(o[0]-37+t*75,o[1]-20-math.sin(t*3.14)*8,7.6,6.8,'cam',.3-(k%2)*.7,5)
        if fase==1: [c.f([(o[0]-37+k*6.8-2,o[1]-14-math.sin(k/11*3.14)*8),(o[0]-37+k*6.8+3,o[1]-14-math.sin(k/11*3.14)*8),(o[0]-37+k*6.8,o[1]-7-math.sin(k/11*3.14)*8)],'coal',.6,2,False) for k in(0,2,9,11)]
    if fase==2:
        a=o[0]-30; c.e(a,o[1]-14,19,16,'rch',.4,12); c.l(curva4([(a-17,o[1]-8),(a,o[1]-1),(a+17,o[1]-8)]),2.8,'ror',3); [c.f([(a+t-5,o[1]-24),(a+t+5,o[1]-25),(a+t*1.8-6,o[1]-48+abs(t)*.8)],'bone',.6,4,False) for t in(-10,1,11)]; c.l([(a+3,o[1]-28),(a-1,o[1]-19),(a+5,o[1]-12)],2,'fgr',3)
    # cabeca
    c.limb((o[0]+7,o[1]-18),(hx-3,hy+10),14,13,'rpl',-.6); u=giro(hx,hy,l*.4+(10 if fim==2 else 0)); v=giro(*u(3,9),l*.4+P['j'])
    def chifrao(p,k): 
        m,t=tubo(c,p,8.4,1.2,'rch',k,ponta=True)
        for a in range(3,len(t)-6,4): z=t[a]; c.l([(z[0]+z[2]*z[4],z[1]+z[3]*z[4]),(z[0]-z[2]*z[4],z[1]-z[3]*z[4])],1.4,'rch',1,m)
    if not f3: chifrao([u(12,-15),u(32,-21),u(45,-36),u(40,-58)],-.2)
    else: c.f([u(8,-10),u(15,-20),u(27,-25),u(33,-31),u(30,-23),u(37,-21),u(29,-14),u(17,-8)],'rch',0,5); c.f([u(30,-25),u(37,-22),u(30,-20)],'bone',.4,2,False)
    c.f([u(-14,-4),u(-28,-9-s*.3),u(-43,-15-s*.5),u(-33,0),u(-16,9)],'rpl',.1,6); c.l([u(-18,0),u(-34,-9-s*.4)],2.4,'rpl',1); c.e(*u(-27,3),2.6,3.4,'ror',1,2)
    c.f([v(-12,-2),v(4,4),v(18,3),v(22,8),v(15,17),v(-3,15)],'rpl',-.1,7)
    c.flat(c.poly([u(0,8),u(24,8),v(20,5),v(2,6)],False),'coal',0); [c.f([v(d-2,5),v(d+2,5),v(d,-1)],'bone',.8,1,False) for d in(6,17)]
    # barba comprida
    c.f([v(-13,-3),v(-3,6),v(8,8),v(20,7),v(22,15),v(15,26-s*.1),v(9,22),v(4-s*.3,41),v(-2,28),v(-8-s*.2,34),v(-13,18),v(-17,8)],'rba',.5,10); [c.l(curva4([v(a,10),v(a-1,19),v(a-2-s*.2,28)]),1.6,'rba',1 if a%2 else 4) for a in(-8,-1,5,12)]
    f=c.f([u(-19,-3),u(-16,-17),u(-3,-23),u(12,-20),u(22,-9),u(25,1),u(23,9),u(13,11),u(2,9),u(-9,12),u(-17,7)],'rpl',.7,16)
    c.f([u(17,-5),u(26,-1),u(35,7),u(31,12),u(20,9)],'rpl',1.1,6); c.l([u(31,11),u(24,9)],1.8,'rpl',0); [c.f([u(d-2.2,9),u(d+2.2,9),u(d+.6,17)],'bone',.9,1,False) for d in(7,21)]
    c.f([u(-2,8),u(9,5),u(19,8),u(27,11),u(26,16),u(16,12),u(8,12),u(-1,17),u(-8,14)],'rba',.9,4)
    c.l([u(-11,-2),u(-6,5),u(-9,10)],1.8,'rpl',1,f); f3 and [c.l([u(a,3.4),u(a+7,4)],1.8,'rpl',1) for a in(0,13)]
    for a,z in((4,6.6),(17,5)):
        c.flat(c.ell(*u(a,-3),z+1,z*.8),'coal',0)
        if busto and f3: c.flat(c.ell(*u(a,-1.6),z-.4,z*.8-2.4),'fgr',3); c.flat(c.ell(*u(a+1,-1.4),1.9,z*.8-2.4),'coal',0); c.f([u(a-z-1,-8),u(a+z+1,-7),u(a+z+1,-2.4),u(a-z-1,-3)],'rpl',.6,3,False)
        elif fim==2: c.l([u(a-z,-2),u(a+z*.7,-1)],2.6,'rpl',4)
        elif i==5: xis(c,*u(a,-3),3,'fgr',4)
        else: f3 and c.l([u(a-z,-7.4),u(a+z,-6.4)],2.6,'rpl',2); c.flat(c.ell(*u(a,-2.8),z-.4,z*.8-1.4),'fgr',3 if fase!=2 else 4); c.flat(c.ell(*u(a+1,-2.8),1.7,z*.8-1.4),'coal' if f3 or fase==1 else 'cam',0 if f3 or fase==1 else 5)
    b=(-9,-3) if not f3 else (-12,-8); c.f([u(-7,b[0]-4),u(1,b[0]-3),u(11,b[1]-2),u(10,b[1]+1),u(-6,b[0]+1)],'rba',-.8 if not f3 else .6,3); c.f([u(13,b[1]-1),u(24,b[0]-2),u(24,b[0]+2),u(14,b[1]+2)],'rba',-.8 if not f3 else .6,3)
    if fase==2 and fim<2: [fogo(c,*u(a,-19),h+(s*.4 if s>0 else 0),6,-5-s*.6,'fgr') for a,h in((-13,24),(-2,30),(9,26))]
    chifrao([u(-11,-13),u(-31,-17),u(-46,-34),u(-39,-59)],.7)
    if fim==2: coroa(c,giro(o[0]+72,G-9,-16),1.05)
    elif not(busto and f3): coroa(c,giro(*u(0,-25) if not f3 else u(4,-23),l*.4+(-7 if not f3 else 15)),1.05)
    if busto: return c.out()
    # braco da frente e arma
    at=i==2
    s2=(o[0]+28,o[1]-4) if not at else (o[0]+23,o[1]-5); e=((s2[0]+M[0])/2-(3 if not at or f3 else 6),(s2[1]+M[1])/2+(12 if not at or f3 else 20))
    if f3:
        t=bico(c,giro(*w(-4,-4),P['a'] if fim<2 else 2,1.15),0 if i in(3,4) or fim==2 else (15 if not at else 30),-3-s*.4)
    else:
        L=(-68,42); c.l([w(L[0],0),w(L[1],0)],8,'rch',1); c.l([w(L[0],-1.6),w(L[1],-1.6)],2.4,'rch',4); [c.l([w(d,-4),w(d+3,4)],2.4,'ror',3) for d in(-60,-52,-16,14,22,30)]; c.f([w(L[0]-9,0),w(L[0],-6),w(L[0]+4,0),w(L[0],6)],'ror',.8,4,False)
        c.f([w(33,-12),w(43,-7),w(45,7),w(35,12),w(38,0)],'ror',.7,5); t=bico(c,giro(*w(42,0),P['a'] if fim<2 else 2,1.0),0 if i in(3,4) or fim==2 else (20 if not at else 27)+(10 if fase==2 else 0),-4-s*.4)
    if i==3: jato(c,t,P['a']+4,(72,80,92)[fase-1],2,(1.1,1.4,1.5)[fase-1])
    if i==4: jato(c,t,P['a']+8,34,0,.7)
    c.limb(s2,e,15.4 if f3 or fase==1 else 13,12.4 if f3 or fase==1 else 11,man,.6 if fase!=2 else -.6); c.limb(e,M,12.4,9.8,man if fase==1 else 'rpl',.6)
    if fase==1: d=giro(*M,math.degrees(math.atan2(M[1]-e[1],M[0]-e[0]))); c.f([d(-13,-9.6),d(-6,-9.6),d(-6,9.6),d(-13,9.6)],'cam',.9,3,False); c.px(*d(-9,4),'ror',4)
    if fase>1: c.f([(s2[0]-11,s2[1]-11),(s2[0]+9,s2[1]-13),(e[0]+11,e[1]-6),(e[0]+8,e[1]+6),(e[0]-8,e[1]+9),(s2[0]-12,s2[1]+10)],man,.9 if f3 else -.5,9); c.l([(e[0]-9,e[1]+7),(e[0]+9,e[1]+4)],3.4,man,2)
    if f3: c.l([((s2[0]+e[0])/2-11,(s2[1]+e[1])/2+4),((s2[0]+e[0])/2+12,(s2[1]+e[1])/2-1)],4.6,'ror',3)
    unhas(c,M,P['a']+90 if fim<2 else 60,'rpl',.8,1.15)
    return c.out()

RETRATOS={'rei_demonio':1,'rei_cansado':3}
NOVOS={'rei_demonio':lambda i:rei(i,1),'rei_demonio_2':lambda i:rei(i,2),'rei_demonio_3':lambda i:rei(i,3)}
TEMPOS={n:tempos(1.4,(0,0,2,.2)) for n in NOVOS}
def um(t):
    n,k=t; q=TEMPOS[n][k]; r=NOVOS[n](q); return corta_chao(r,r.height-4) if queda(q) else r
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); tarefas=[(n,k) for n in NOVOS for k in range(12)]
    with ProcessPoolExecutor(6) as e: prontos=dict(zip(tarefas,e.map(um,tarefas)))
    for n in NOVOS:
        w,h=prontos[n,0].size; b=Image.new('RGBA',(w*12,h)); [b.paste(prontos[n,k],(k*w,0)) for k in range(12)]; b.save(f'{saida}/{n}.png')
    if len(sys.argv)<2:
        for n,f in RETRATOS.items(): rei(TEMPOS['rei_demonio'][0],f,True).save(f'{saida}/../retratos/{n}.png')
