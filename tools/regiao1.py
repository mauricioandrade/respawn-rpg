"""Arte das salas novas da regiao 1: chaos, vendedor do acampamento e fogo.
Uso: python3 tools/regiao1.py [pasta de saida, padrao assets/]"""
import sys
from herois import *
R.update({'cog':hexs('4a1420 7d2030 b23a3a dd6a4e f7a578 ffdcb8'),'pe':hexs('5c4a4a 94806f c8b596 ece0c4 fffbea'),
 'cas':hexs('0d0f18 171b28 252b3a 363f50 4c586a 6a7889'),'forro':hexs('2a1418 43212a 5f3138 7c454a 9a6060'),
 'len':hexs('1e1236 38235c 5a3a8c 7d58b4 a883d6 d3b8f2'),'moc':hexs('2a1c14 4a3322 6e4f33 947049 b99567 dcc094'),'ver':hexs('14301e 235232 3a7a48 62a860 9ed68a')})
W,H=896,448
def chao(seed,trilha=None,terra=(),pedra=(),margem=-7.2,amarelinha=None):
    """mesma escala de texturas_3d.py: 16 px por unidade, x de -28 a 28 e z de -12 a 16.
    terra e pedra sao manchas (x,z,raio x,raio z)."""
    from scenes import grass,dirt,bricks
    rng=np.random.default_rng(seed); yy,xx=np.mgrid[:H,:W]; X=xx/16-28; Z=yy/16-12
    def lay(q):
        im=Image.new('RGBA',(W,H)); [im.paste(q[(x*7+y*5+x*y)%3],(x*32,y*32)) for y in range(14) for x in range(28)]; return np.asarray(im)
    b=lay([grass(i) for i in range(3)]).copy(); D=lay([dirt(i) for i in range(3)]); P=lay([bricks('stone',3,16,16,i) for i in range(3)])
    n=nd.gaussian_filter(rng.random((H,W)),5); n=(n-n.mean())/n.std(); g=nd.gaussian_filter(rng.random((H,W)),26); g=(g-g.mean())/g.std()
    b[...,:3]=np.clip(b[...,:3]*(1+np.round(g*2)/2*.09)[...,None],0,255)
    d=Z<margem+n*.35
    if trilha: d|=np.abs(Z-trilha(X))<1.9+n*.24
    for x,z,a,c in terra: d|=((X-x)/a)**2+((Z-z)/c)**2<1+n*.09
    q=np.zeros((H,W),bool)
    for x,z,a,c in pedra: q|=(((X-x)/a)**4+((Z-z)/c)**4<1+n*.12)&~((n>1.0)&(g>.1))
    for m,L_ in((d,D),(q,P)):
        b[m]=L_[m]; e=m&~nd.binary_erosion(m,iterations=2,border_value=1); b[e,:3]=(b[e,:3]*.68).astype(np.uint8)
    o=Image.fromarray(b).convert('RGB')
    if amarelinha: risca(o,*amarelinha)
    return o
def risca(im,x,z):
    """amarelinha de giz no chao; (x,z) e o canto da primeira casa"""
    d=ImageDraw.Draw(im); n=1; px,py=int((x+28)*16),int((z+12)*16); q=22
    for k,dupla in enumerate((0,1,0,1,0)):
        for y in((py-q//2,py+q//2) if dupla else (py,)): d.rectangle([px+k*q,y,px+k*q+q,y+q],outline=(222,226,236)); d.line([(px+k*q+10,y+7),(px+k*q+10,y+15)],fill=(222,226,236)); n+=1
    d.arc([px+5*q-q//2,py-4,px+6*q+4,py+q+4],-90,90,fill=(222,226,236))
CHAOS={
 '1a_dodo':dict(seed=17,trilha=lambda x:np.where(x>3,1.8,99),pedra=[(-3,.6,8.6,5.2)],amarelinha=(-5.6,2.6)),
 '1a_daniel':dict(seed=18,trilha=lambda x:1.8+.5*np.sin(x*.35),terra=[(-6.4,-2.6,1.6,1.2),(-1.4,-2.6,1.6,1.2),(3.6,-2.6,1.6,1.2)]),
 '1e_dodo':dict(seed=19,trilha=lambda x:np.where(x<-7,2.8,99),pedra=[(1,-.6,9.6,5.2)]),
 '1e_daniel':dict(seed=20,trilha=lambda x:np.where(x<6,2.8+.4*np.sin(x*.5),99),terra=[(3.4,-2.4,4.4,2.6),(-4,-2.8,3.2,1.7)]),
 '1a_gustavo':dict(seed=21,trilha=lambda x:np.where(x>-2,1.8+.4*np.sin(x*.4),99),terra=[(-6.4,-2,7,4.4)]),
 '1a_serginho':dict(seed=22,trilha=lambda x:1.6+.3*np.sin(x*.4),pedra=[(-1,-1.2,11.4,3.4)]),
 '1e_gustavo':dict(seed=23,trilha=lambda x:np.where(x<4,2.8+.3*np.sin(x*.5),99),terra=[(-5.4,-3.4,3.6,2.4),(4.5,-2,3.6,3.4)]),
 '1e_serginho':dict(seed=24,trilha=lambda x:np.where(x<-7,2.8,99),pedra=[(0,-1,10,4.6)]),
 '1a_rael':dict(seed=25,trilha=lambda x:np.where(x>-3,1.8+.4*np.sin(x*.4),99),terra=[(-4,-1.4,8.4,4.2)]),
 '1a_mauricio':dict(seed=26,trilha=lambda x:1.7+.3*np.sin(x*.35),pedra=[(-5.4,-2,6.6,3.6)]),
 '1e_rael':dict(seed=27,trilha=lambda x:np.where(x<-5,2.8+.3*np.sin(x*.5),99),terra=[(1,-1.8,8.6,4.4)]),
 '1e_mauricio':dict(seed=28,trilha=lambda x:np.where(x<-7,2.8,99),pedra=[(.6,-.8,10,5)]),
 '1a_anderson':dict(seed=29,trilha=lambda x:1.7+.3*np.sin(x*.35),pedra=[]),
 '1e_anderson':dict(seed=30,trilha=lambda x:np.where(x<-7,2.8,99),pedra=[(.6,-1.6,11,5)]),
 '1a_pedro':dict(seed=31,trilha=lambda x:1.7+.3*np.sin(x*.35),pedra=[(-7.6,-3.2,4,2)]),
 '1e_pedro':dict(seed=32,trilha=lambda x:np.where(x<-7,2.8,99),pedra=[(.6,-1.6,12,5)]),
 '1b':dict(seed=11,trilha=lambda x:1.2+1.9*np.sin(x*.3)),
 '1c':dict(seed=12,trilha=lambda x:2.2+.9*np.sin(x*.25),terra=[(0,.6,9,4.6),(7.5,-4.6,2.6,2)],margem=-9),
 '1e':dict(seed=13,trilha=lambda x:3.2+.3*np.sin(x*.5),pedra=[(0,-1.6,8.4,3.8)]),
 '1f':dict(seed=14,trilha=lambda x:2.6+.4*np.sin(x*.4),terra=[(0,.4,6.4,3.8)]),
 '1g':dict(seed=15,trilha=lambda x:1.2+1.2*np.sin(x*.2),pedra=[(-10,-1,6.5,5.4),(6,.4,8.6,6)],margem=-9),
 '1h':dict(seed=16,trilha=lambda x:np.where(x<-6,1.4,99),terra=[(1,.4,10.4,6)],pedra=[(1,.4,6.6,3.8)],margem=-8)}

def frasco(c,x,y,r,k=1):
    c.f([(x-2.8*k,y+4*k),(x-2.8*k,y),(x-1.1*k,y-2*k),(x-1.1*k,y-4*k),(x+1.1*k,y-4*k),(x+1.1*k,y-2*k),(x+2.8*k,y),(x+2.8*k,y+4*k)],r,1.2,2); c.l([(x-1.2*k,y-4.8*k),(x+1.2*k,y-4.8*k)],1.5*k,'lea',4)
def cogu(i=0,size=(112,96),g=(0,0,1)):
    """Cogu, o cogumelo mercador: capuz, lenco, mochilao e casaco cheio de mercadoria.
    Quadros: 0 e 1 respira, 2 pisca, 3 abre o casaco, 4 e 5 mostra"""
    c=S(*size); c.g=g; big=g[2]>1; b=(0,1,0,0,1,1)[i]; ab=(0,0,0,.55,1,1)[i]; T=lambda q:[(x,y+b) for x,y in q]
    # mochilao
    c.f(T([(14,48),(22,37),(40,35),(48,48),(46,82),(34,87),(16,84),(11,66)]),'moc',.2,12)
    c.f(T([(13,40),(18,34),(38,32),(44,38),(40,44),(18,46)]),'ver',.2,6); [c.l(T([(x,34.5),(x+1,45)]),1.8,'lea',2) for x in(21,36)]
    c.f(T([(14,64),(26,63),(27,78),(16,79)]),'moc',.7,5); c.l(T([(14,68),(26.6,67)]),1.5,'lea',1); c.e(20.6,71+b,1.3,1.3,'au',3)
    c.l(T([(12,56),(8,60)]),1.2,'lea',2); c.f(T([(5,61),(11,61),(12,70),(4,70)]),'fire',.6,3); c.l(T([(4.6,60.4),(11.4,60.4)]),1.8,'coal',3); c.l(T([(3.6,71),(12.4,71)]),1.8,'coal',3)
    # botas
    for x in(46,62): c.f([(x-6,82),(x+4,82),(x+5,92),(x-7,92)],'lea',.3,4); c.l([(x-7,91.6),(x+5,91.6)],1.4,'coal',1)
    # aba aberta: a mao segura o forro com as mercadorias
    X=70+31*ab
    if ab:
        c.f(T([(62,50),(X-3,47),(X+1,52),(X+2,72),(X,87),(X-6,84),(X-10,89),(64,86)]),'cas',.1,6)
        m=c.f(T([(62,53),(X-4,51),(X-2,60),(X-1,74),(X-3,83),(X-9,82),(64,84)]),'forro',0,14)
        for y in(67,80): c.l(T([(64,y),(X-3,y-.6)]),2,'lea',3,m)
        if ab==1:
            for x,y,r in((76.4,62.4,'crm'),(84.4,62.2,'tq'),(92.4,62,'au')): frasco(c,x,y+b,r,1.15)
            c.f(T([(73.4,71.6),(79.6,71.2),(79.6,79.4),(73.4,79.4)]),'ver',.6,2); c.f(T([(81.6,71.2),(88.2,71),(88.2,79.4),(81.6,79.4)]),'moc',1.2,2); c.l(T([(81.6,75),(88.2,75)]),1.1,'crm',3); c.e(93,75.4+b,3.2,3.5,'au',.6); c.e(93,75.4+b,1.3,1.5,'forro',-.5)
        else: frasco(c,68,57+b,'crm',.95); c.f(T([(66,68),(71,67.6),(71,75),(66,75)]),'ver',.6,2)
    # casaco
    k=(0,1,0,2,3,3)[i]
    q=c.f(T([(41,46),(55,44),(68,48),(72-k,58),(71-k*2,72),(72-k*2,88),(66-k,84),(62-k,89),(57,85),(52,90),(47,85),(42,90),(37,84),(32,87),(33,70),(34,56)]),'cas',.15,13)
    for p in(((44,60),(42,72),(43,84)),((57,64),(58,74),(56,84)),((37,66),(36,80))): c.l(T(p),1,'cas',1,q)
    c.l(T([(52,56),(51.6,70),(52.6,86)]),1.3,'cas',0,q)
    # cinto e cartucheira
    c.l(T([(34,70.6),(52,72.4),(70-k,70)]),4,'lea',2,q); c.l(T([(34,69.4),(52,71.2),(70-k,68.8)]),1,'lea',4,q); c.f(T([(49,69.6),(55.4,69.6),(55.4,75.4),(49,75.4)]),'au',.4,2)
    for x in(39,61): c.f(T([(x-3.4,71),(x+3.4,71),(x+3,78),(x-3,78)]),'moc',.3,2.4); c.l(T([(x-3,73.4),(x+3,73.4)]),1,'lea',1)
    # alca da mochila, bordada
    a=c.f(T([(40,48),(44.4,47),(42,59),(41,70),(37.4,70),(37.6,58)]),'crm',-.2,3)
    for y in range(50,70,4): c.px(41.4-(y-50)*.12,y+b,'au',3)
    # bracos
    c.limb((37,54+b),(31,66+b),5.2,4.6,'cas',.5); c.limb((31,66+b),(40,75+b),4.4,3.6,'cas',.7); c.e(42.6,75.6+b,3,2.8,'pe',.2); [c.l([(43.6+u,74+b+u),(46+u*.6,76+b+u)],1.1,'pe',3) for u in(0,1.8)]
    if ab: c.limb((67,53+b),(75+12*ab,49+b),5,4,'cas',.6); c.limb((75+12*ab,49+b),(X-3,50+b),4,3,'cas',.8); c.e(X-1,51+b,3,2.8,'pe',.4); [c.l([(X-2.6+u,51+b),(X-3+u,54.4+b)],1.2,'pe',2) for u in(0,2.2)]
    else: c.limb((67,54+b),(71.6,65+b),5,4.4,'cas',-.1); c.limb((71.6,65+b),(65,73+b),4.2,3.4,'cas',.1); c.e(63,73.6+b,2.8,2.6,'pe',0)
    # capuz e rosto na sombra
    c.f(T([(33,44),(36,32),(54,28),(72,32),(74,44),(69,55),(54,59),(38,55)]),'cas',.5,9)
    f=c.f(T([(40,44),(43,36),(54,34),(65,36),(67.6,44),(64,53),(54,56),(43.6,53)]),'cas',-2.4,8,False)
    l=c.f(T([(41,47.6),(47,46.4),(54,48),(61,46.4),(67,47.6),(65,55),(59,60),(54,64),(49,60),(43,55)]),'len',.25,7)
    for p in(((43,51),(50,53),(54,52.4)),((65,50.6),(59,54.6),(53.6,56))): c.l(T(p),1,'len',1,l)
    for x,y in((46,50),(50,56.4),(58,51),(62.4,51.6),(54.4,60)): c.px(x,y+b,'len',5);
    # olhos de vela
    if i==2: [c.l([(54+s*7-2.4,43.6),(54+s*7+2.4,43.6)],1.2,'pe',1) for s in(-1,1)]
    else:
        for s in(-1,1):
            x=54+s*7
            if big: c.flat(c.ell(x,42.6+b,3.1,2.5)&f,'pe',3); c.flat(c.ell(x+.5,42.8+b,1.5,2.1),'fire',2); c.flat(c.ell(x+.5,43+b,.7,1.3),'hr',0); c.flat(c.ell(x-.2,42+b,.5,.5),'lin',4); c.l([(x-3.6,40.6+b+(1 if s<0 else -.4)*s*-1),(x+3.2,40.4+b+(.4 if s<0 else 1.2))],1.3,'pe',1)
            else: [c.px(x+u,42.6+b+v,'fire',4 if (u,v)==(-1,0) else 3) for u in(-1,0,1) for v in(0,1)]; c.px(x+.4,43+b,'hr',0)
    # chapeu: continua sendo o Cogu
    c.T=(0,-7.5,1)
    m=c.f(T([(20,39),(23,27),(33,15),(48,8),(63,10),(77,19),(86,32),(87,39),(74,42.6),(54,44),(34,42.6)]),'cog',.1,13)
    c.f(T([(25,39),(40,37),(54,36.6),(69,37.4),(82,39),(72,42.2),(54,43.2),(36,42.2)]),'pe',-1.6,3)
    for x in range(32,80,5): c.l(T([(x,38.6),(54+(x-54)*.84,42)]),.7,'pe',0)
    for x,y,a,d in((37,24,5,4),(57,16,5.8,4.4),(74,29,4.2,4.2),(52,29,3,2.3),(28,33,2.4,2.4)): c.fill(c.ell(x,y+b,a,d)&m,'pe',3,bias=.5,dith=0)
    # remendo e etiqueta de preco pendurada
    c.f(T([(62,24),(68,23),(69,29),(63,30)]),'len',.4,2); [c.px(x,y+b,'pe',4) for x,y in((61,25),(66,22),(70,27),(64,31))]
    c.l(T([(83,40),(86,43)]),.9,'pe',2); c.f(T([(83,43),(89,42.6),(90,48.4),(84,49)]),'pe',.6,2); c.l(T([(85,45.8),(88.4,45.6)]),1,'crm',2)
    if i==5: [c.px(x+u,y+v+b,'lin',4) for x,y in((82,55),(95,69)) for u,v in((0,0),(1,0),(-1,0),(0,1),(0,-1))]
    c.T=(0,0,1); return c.out()

def fogo(n=6):
    """chama de fogueira, 6 quadros de 48x64, pe em y=62"""
    b=Image.new('RGBA',(48*n,64))
    for i in range(n):
        c=S(48,64); a=2*np.pi*i/n
        for r,w,h,l in((0,15,50,1),(1,11.4,40,2),(2,8,29,3),(3,4.6,17,5)):
            p=[(24-w,60),(24-w*1.06,50-h*.12)]
            for k,(x,y) in enumerate(((-.62,.62),(-.34,.5),(-.08,1),(.22,.6),(.5,.78),(.78,.42))): p.append((24+w*x+np.sin(a+k*1.9+r)*1.8,60-h*y*(1+.13*np.sin(a*(1+k%2)+k*2.3+r*.7))))
            p+=[(24+w*1.04,51-h*.1),(24+w,60),(24,62)]; c.flat(c.poly(p),'fire',l)
        for k in range(3):
            y=(i/n+k/3)%1; c.px(24+np.sin(k*2.4+y*5)*11,34-y*32,'fire',4 if y<.6 else 2)
        b.paste(c.render(False),(i*48,0))
    return b
def junta(f,n):
    q=[f(i) for i in range(n)]; b=Image.new('RGBA',(q[0].width*n,q[0].height)); [b.paste(p,(i*p.width,0)) for i,p in enumerate(q)]; return b
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('npcs','retratos','texturas','efeitos'): os.makedirs(f'{A}/{d}',exist_ok=True)
    for n,k in CHAOS.items(): chao(**k).save(f'{A}/texturas/chao_{n}.png')
    junta(cogu,6).save(f'{A}/npcs/cogu.png'); cogu(0,(96,96),(48-54*1.5,48-37*1.5,1.5)).save(f'{A}/retratos/cogu.png'); fogo().save(f'{A}/efeitos/fogo.png')
