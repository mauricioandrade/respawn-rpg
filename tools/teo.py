"""Teo Ferraz, o ferreiro, com a bigorna do lado. Mesmas medidas de herois.py.
Uso: python3 tools/teo.py [pasta de saida, padrao assets/]"""
import sys
from mauricio import *
R.update({'fer':hexs('24060f 4c0d1b 7c1523 a92029 d03a35 f58a62'),'cas':hexs('0c0e18 181c2a 272d40 39425a 525e7c 7684a4'),
 'cam':hexs('4a4654 77717c aaa3a6 d6cfca f4efe6'),'bra':hexs('7a1c12 c43c14 f47a1e ffb63c ffe68c fffbe0')})
def brasa(c,x,y,r,forte=False):
    if forte:
        for k in range(8): a=k*.785+.2; c.l([(x+(r+2)*math.cos(a),y+(r+2)*math.sin(a)),(x+(r+4.4)*math.cos(a),y+(r+4.4)*math.sin(a))],.9,'bra',3)
    c.flat(c.ell(x,y,r+1.1),'fer',0); c.flat(c.ell(x,y,r),'bra',2); c.flat(c.ell(x,y,r*.72),'bra',4); c.flat(c.ell(x,y,r*.4),'bra',5)
def martelinho(c,h,a):
    t=rot(h,a); c.l([t(0,6),t(0,-13)],2.2,'mad',3); c.f([t(-6.4,-18),t(5.4,-18),t(5.4,-11.4),t(-6.4,-11.4)],'st',-.4,3,False); c.l([t(-6,-17.4),t(-6,-12)],1.2,'st',5); c.l([t(-.2,-17.6),t(-.2,-11.8)],1.4,'lat',3)
def bigorna(c,quente=0):
    c.f([(-22,80),(6,80),(8,91),(-24,91)],'mad',.2,6,False)
    for x in(-15,-8,-1): c.l([(x,82),(x-.4,90)],.8,'mad',1)
    c.l([(-23,85.6),(7,85.6)],1.6,'st',1)
    c.f([(-15,72),(-1,72),(-2,76),(2,80.4),(-18,80.4),(-14,76)],'st',-1.6,4,False)
    c.f([(-29,67.4),(-18,66),(5,66),(5,73),(-14,73.6),(-22,71.6)],'st',-.9,4,False); c.l([(-26,67.4),(-17,66.8),(4.6,66.8)],1.1,'st',5)
    if quente: c.l([(-15,65),(3,65)],2.4,'bra',2); c.l([(-13,64.8),(-3,64.8)],1.2,'bra',4)
def faiscas(c):
    for a,d0,d1,v in((-2.9,6,12,3),(-2.5,8,17,4),(-2.05,7,13,5),(-1.6,9,18,3),(-1.1,7,13,4),(-.7,9,16,3),(-.2,7,12,4)): c.l([(-6+d0*math.cos(a),63+d0*math.sin(a)),(-6+d1*math.cos(a),63+d1*math.sin(a))],1.1,'bra',v)
def rosto(c,o,pisca=False,riso=False):
    c.T=(o[0],o[1],1); big=c.g[2]>1; P=lambda x,y,r,l:c.px(x+o[0],y+o[1],r,l)
    for x in(30.2,49.8): c.e(x,39.6,1.7,2.6,sk,-.1)
    f=c.fill(c.poly([(31,32),(30.8,39),(32,44),(36,48.2),(40,49.8),(44,48.2),(48,44),(49.2,39),(49,32),(45,27),(35,27)]),sk,8,bias=.6,dith=0,edge=False)
    c.sh([(47,30),(51,30),(51,45),(43,50),(39,49.6),(45,46.4),(47.2,41)],-1,f)
    if big:
        for s in(-1,1):
            x=40+s*4.9
            if pisca: c.l([(x-2.4,38.6),(x,39.2),(x+2.4,38.6)],.7,'hrM',0)
            else:
                c.flat(c.poly([(x-2.8,38.6),(x-1.2,37.2),(x+1.4,37.2),(x+2.8,38.6),(x+1.4,40),(x-1.4,40)]),'lin',4); c.flat(c.ell(x+.2,38.6,1.35,1.45),'lea',1); c.flat(c.ell(x+.2,38.6,.65,.7),'hrM',0); c.flat(c.ell(x-.3,38,.4),'lin',4); c.l([(x-2.9,38.1),(x-1.2,37.5),(x+1.4,37.5),(x+2.9,38.1)],1.1,'hrM',0); c.l([(x-2,36.5),(x+2,36.5)],.5,sk,2)
        # uma sobrancelha erguida: ele sabe que tem razao
        c.l([(32.2,35.8),(35,34.9),(38,35.7)],1.15,'hrM',1); c.l([(42,34.9),(45,33.2),(48,34.4)],1.15,'hrM',1)
        c.l([(41,39.6),(41.7,42.2)],.5,sk,2); c.l([(38.6,42.7),(39.7,43.2),(40.8,43.2),(41.6,42.6)],.6,sk,1); c.flat(c.ell(39.8,41.9,.7,.6),sk,5)
        c.f([(35.2,45.4),(37.6,44.1),(40,44.3),(42.4,44.1),(44.8,45),(42.6,45.2),(40,45.1),(37.4,45.2)],'hrM',.3,2)
        c.l([(35.5,45),(35.4,47.2),(36.8,48.4)],.8,'hrM',1); c.l([(44.5,45),(44.7,47),(43.2,48.4)],.8,'hrM',1)
        c.l([(37,46.3),(40,46.8),(43.4,45.8)],.65,sk,0); c.l([(43.2,45.9),(43.9,45.2)],.5,sk,0)
        c.f([(37.6,47.8),(42.4,47.8),(42.2,50),(40,51.4),(37.8,50)],'hrM',.4,2)
    else:
        for x,a in((34,36),(43,35)):
            for k in range(4): P(x+k,a if k in(1,2) else a+(0 if x==34 else (0 if k else 1)),'hrM',1)
            if pisca:
                for k in range(3): P(x+k+(x==34),39,'hrM',0)
            else:
                q=x+(x==34); P(q,38,'hrM',0);P(q+1,38,'hrM',0);P(q+2,38,'hrM',0); P(q,39,'lin',4);P(q+1,39,'hrM',0);P(q+2,39,'lin',3); P(q+1,40,'lea',2)
        P(40,42,sk,2)
        for k in range(7): P(37+k,44,'hrM',1)
        P(36,45,'hrM',1);P(44,45,'hrM',1);P(36,46,'hrM',1);P(44,46,'hrM',1)
        for k in range(4): P(38+k,46,sk,1)
        for k in range(5): P(38+k,48,'hrM',1)
        for k in range(3): P(39+k,49,'hrM',1)
    m=c.f([(30.8,37.4),(29.6,31),(28.4,27.6),(31.6,26.6),(31,22.4),(35,22.6),(36.6,18.8),(40.6,20.6),(45,18.4),(46,22),(50.4,22.6),(49.6,26.8),(52,29.6),(50,32),(49.4,37.4),(48,33.4),(47.4,29.4),(45,31.2),(43,28),(40.4,31.4),(38.6,28.4),(35.4,31),(34,29.4),(32.2,33)],'hrM',.7,6)
    for q in([(34,28),(35.4,24)],[(39,27),(41,22.4)],[(45,28),(47,24)]): c.fold(q,-1,m,1)
    for q in([(36.6,27),(38,22.6)],[(42.6,26),(44.6,21.6)]): c.fold(q,1,m,1)
    c.T=(0,0,1)
def teo(**p):
    c=S(*p.get('size',(128,96))); c.g=p.get('g',(36,0,1)); b=p.get('bob',0); hf=p.get('hf',(21,68)); hb=p.get('hb',(52,71)); modo=p.get('modo'); Y=lambda q:[(x,y+b*(y<78)) for x,y in q]
    big=c.g[2]>1
    if not big: bigorna(c,1 if modo=='bate' or p.get('quente') else 0)
    # casaco por tras
    q=c.f(Y([(31,51),(50,51),(54,62),(57,84),(50,86.4),(30,86.4),(24.6,84),(28,64)]),'cas',-.8,8)
    for u in([(29,66),(27.6,84)],[(52,66),(54,84)]): c.fold(Y(u),-1,q,1.2)
    for s in(-1,1):   # calca escura, uma bota de ferro
        x=40+s*4.9; c.limb((x-s*.5,68),(x,78),4.4,3.8,'toga',.6); c.limb((x,78),(x+s*.3,86),3.7,3.3,'toga',.6)
        r='fer' if s<0 else 'bota'; c.f([(x-3.8,79),(x+3.8,79),(x+4,89),(x+s+4,91),(x+s-4,91),(x-4,89)],r,.6,3,False)
        if s<0: c.l([(x-3.6,83.4),(x+3.6,83.4)],.9,'fer',1); c.f([(x-3,75.4),(x+3,75.4),(x+2.4,80),(x-2.4,80)],'fer',1.1,2,False)
    # camisa clara, e meia couraca por cima
    c.f(Y([(31,51),(49,51),(48.6,62),(47.6,73),(32.4,73),(31.6,62)]),'cam',-.2,8); c.l(Y([(45.6,63),(45,72)]),.8,'cam',1)
    for x,y,k in((44.6,57.4,2.3),(46.4,61.4,1.7),(43.4,66.4,2.1)):   # engrenagens a mostra
        x,y=Y([(x,y)])[0]; c.flat(c.ell(x,y,k+.5),'lat',0); c.flat(c.ell(x,y,k),'lat',3); c.flat(c.ell(x-.3,y-.3,k*.62),'lat',4); c.flat(c.ell(x,y,k*.34),'lat',0)
    a=c.f(Y([(30.6,51.4),(38,52.6),(44.4,52),(45,55.4),(42.6,57.4),(43.8,61),(41.4,64),(37,65.4),(31.4,63.6)]),'fer',.9,5); c.l(Y([(32,63),(37,64.6),(41,63.4)]),.7,'fer',5)
    c.f(Y([(32,65.6),(41.6,66),(40.4,69.4),(32.4,69)]),'fer',.5,2,False); c.f(Y([(32.4,69.8),(39.4,70),(38.6,73),(32.8,73)]),'fer',.2,2,False)
    c.l(Y([(32,73.6),(48,73.6)]),2.6,'mad',2); c.e(40,Y([(0,73.6)])[0][1],2.2,1.9,'lat',1)
    x,y=Y([(38.6,58)])[0]; brasa(c,x,y,2.7,modo=='mostra')
    # casaco: aba dos dois lados, manga so no braco de carne
    m=c.f(Y([(44.8,50.4),(50.6,51),(53.6,60),(56.6,83.4),(52,85.6),(48.6,83),(48.4,68),(47.4,58)]),'cas',.5,5); c.l(Y([(45.4,51.6),(47.8,58),(48.9,68),(49.2,82.6)]),1,'cas',4); c.fold(Y([(51.6,64),(53.6,82)]),-1,m,1.2)
    m=c.f(Y([(35,50.4),(30.6,51),(28.6,57),(28.4,66),(25,83.4),(29,85.6),(32,83),(31.8,68),(32,58)]),'cas',.8,4); c.l(Y([(34.6,51.6),(32.2,58),(32,68),(31.6,82.6)]),1,'cas',5)
    sb=Y([(50.2,54.6)])[0]; hb=Y([hb])[0]; cot=(58,63.4+b); c.limb(sb,cot,4.5,3.9,'cas',.5); c.limb(cot,hb,3.9,3.3,'cas',.4); d=lerp(cot,hb,.78); c.limb(d,hb,3.5,3.2,'cam',.4); hand(c,(hb[0]-.6,hb[1]+.4),sk,.3)
    c.f(Y([(44,48.8),(48.6,49),(53,52),(50.6,57.6),(46.6,55)]),'cas',1.2,3); c.f(Y([(36,48.8),(31.4,49),(28.4,51.4),(30.4,56),(34.4,54.6)]),'cas',1.2,3)
    c.f(Y([(36.6,48.6),(43.4,48.6),(42.6,52),(40,53.6),(37.4,52)]),sk,-1.2,3)
    rosto(c,(0,b),p.get('pisca',False))
    # braco de ferro
    sf=Y([(28.6,55)])[0]; hf=Y([hf])[0]; e=p.get('cot') or (lerp(sf,hf,.5)[0]-3,lerp(sf,hf,.5)[1]+1); e=(e[0],e[1]+b)
    if modo in('ergue','bate'): martelinho(c,hf,p['wa'])
    c.limb(sf,e,2.7,2.4,'lat',0); c.limb(e,hf,3.6,3.3,'fer',.6); c.e(*e,2.9,2.9,'lat',.3); c.flat(c.ell(*e,1.1),'lat',0)
    for k in(.4,.66): x,y=lerp(e,hf,k); n=math.atan2(hf[1]-e[1],hf[0]-e[0])+1.57; c.l([(x-3.2*math.cos(n),y-3.2*math.sin(n)),(x+3.2*math.cos(n),y+3.2*math.sin(n))],.8,'fer',1)
    c.f([(sf[0]-5.4,sf[1]+2.6),(sf[0]-5,sf[1]-3),(sf[0]-.6,sf[1]-5.4),(sf[0]+4.4,sf[1]-3),(sf[0]+4.6,sf[1]+2),(sf[0],sf[1]+3.8)],'fer',1.1,4); c.l([(sf[0]-4.8,sf[1]+2.2),(sf[0],sf[1]+3.2),(sf[0]+4,sf[1]+1.6)],.8,'lat',3)
    if modo=='mostra':   # palma aberta para quem olha
        x,y=hf
        for dx,dy in((-6.6,-7),(-2.6,-10.4),(1.8,-10.4),(6,-7.6)): c.limb((x+dx*.5,y+dy*.45),(x+dx,y+dy),1.5,1.3,'fer',1.2)
        c.limb((x+3,y+2),(x+8,y+.4),1.6,1.3,'fer',.9); c.e(x,y,5.2,5.2,'fer',.6); brasa(c,x,y,2.7)
    else:
        c.e(*hf,3.5,3.5,'fer',.9); c.l([(hf[0]-2.6,hf[1]+1),(hf[0]+2.6,hf[1]+1)],.8,'fer',1)
        if modo is None: c.flat(c.ell(hf[0]+.4,hf[1]-.6,1.3),'bra',3)
    if modo=='bate': faiscas(c)
    c.T=(0,0,1); return c.out()
QUADROS=[dict(),dict(bob=1),dict(pisca=True),dict(modo='ergue',hf=(17,42),cot=(19,52),wa=-.35,quente=1),dict(modo='bate',hf=(12,64),cot=(19,63),wa=-1.3),dict(modo='mostra',hf=(12,49),cot=(18,61))]
def retrato(**p): k=2.25; return teo(size=(96,96),g=(48-40*k,48-37.6*k,k),hf=(20,84),hb=(54,86),**p)
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('npcs','retratos'): os.makedirs(f'{A}/{d}',exist_ok=True)
    f=Image.new('RGBA',(128*len(QUADROS),96)); [f.paste(teo(**q),(i*128,0)) for i,q in enumerate(QUADROS)]; f.save(f'{A}/npcs/teo.png'); retrato().save(f'{A}/retratos/teo.png')
