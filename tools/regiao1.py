"""Arte das salas novas da regiao 1: chaos, vendedor do acampamento e fogo.
Uso: python3 tools/regiao1.py [pasta de saida, padrao assets/]"""
import sys
from herois import *
R.update({'cog':hexs('4a1420 7d2030 b23a3a dd6a4e f7a578 ffdcb8'),'pe':hexs('5c4a4a 94806f c8b596 ece0c4 fffbea'),'ves':hexs('16243a 24405c 356684 5590a8 8cc0cc')})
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

def cogu(i=0,size=(80,96),g=(0,0,1)):
    """Cogu, o cogumelo que vende pocao: chapeu enorme, colete e uma mochila de frascos"""
    c=S(*size); c.g=g; big=g[2]>1; b=i%2; T=lambda q:[(x,y+b) for x,y in q]
    # mochila
    c.f(T([(50,50),(64,49),(67,60),(66,80),(52,82)]),'lea',.3,6); c.l(T([(51,60),(66,59)]),1.4,'au',2); c.f(T([(47,46),(68,45),(69,51),(48,52)]),'cre2' if 'cre2' in R else 'pe',.2,4)
    for x,y,r in((69,64,'crm'),(70,74,'tq')): c.f(T([(x-2.6,y+4),(x-2.6,y),(x-1,y-2),(x-1,y-4),(x+1,y-4),(x+1,y-2),(x+2.6,y),(x+2.6,y+4)]),r,1.2,2); c.l(T([(x-1,y-4.6),(x+1,y-4.6)]),1.4,'lea',3)
    for s in(-1,1): x=39+s*6; c.f([(x-4,85),(x+4,85),(x+5,91),(x-5,91)],'lea',.4,3,False)
    # corpo e colete
    q=c.f(T([(28,52),(50,52),(53,66),(53,82),(46,88),(32,88),(25,82),(25,66)]),'pe',.1,11)
    for s in(-1,1):
        v=c.f(T([(39+s*x,y) for x,y in((4,54),(11.6,54),(14.4,66),(13.6,80),(5,82),(3,66))]),'ves',.6 if s<0 else 0,6); c.l(T([(39+s*4,55),(39+s*3.2,66),(39+s*5,81)]),1.1,'au',3,v)
    c.e(39,72+b,1.4,1.4,'au',1); c.e(39,78+b,1.4,1.4,'au',1)
    # bracos: um esfrega o outro, bom negocio
    k=1 if b else -1
    c.limb((27,62+b),(24,71+b),3.4,3,'pe',.2); c.limb((24,71+b),(35,72+b+k),3,2.8,'pe',.5); c.limb((52,62+b),(55,71+b),3.4,3,'pe',-.4); c.limb((55,71+b),(43,73+b-k),3,2.8,'pe',.1)
    # rosto
    for s in(-1,1):
        x=39+s*5.4
        if big: c.flat(c.ell(x,56+b,1.9,2.5),'hr',0); c.flat(c.ell(x-.6,55+b,.7,.8),'lin',4); c.l([(x-2.6,52),(x+2.4,51.6 if s<0 else 52.4)],1.1,'lea',1)
        else:
            for u,w in((0,0),(1,0),(0,1),(1,1),(0,2),(1,2)): c.px(x-1+u,55+b+w,'hr',0)
            c.px(x-1,55+b,'lin',4)
    for s in(-1,1): c.flat(c.ell(39+s*9,60+b,1.8,1.1),'cog',4)
    c.l(T([(34,61.4),(37,63.6),(41,63.6),(44.6,61)]),1.2 if not big else .9,'lea',0)
    c.f(T([(33,59.6),(36,58),(39,59),(42,58),(45,59.6),(42,61),(39,60.4),(36,61)]),'pe',1.4,2)
    # chapeu
    c.T=(0,-3,1)
    m=c.f(T([(10,48),(13,34),(22,22),(36,16),(50,18),(62,28),(68,42),(68,49),(56,53.5),(39,55),(22,53.6)]),'cog',.25,14)
    c.f(T([(14,48.6),(28,46.6),(39,46),(52,46.8),(65,48.6),(56,53),(39,54.4),(22,53)]),'pe',-1.2,3)
    for x in range(20,62,5): c.l(T([(x,48.4),(39+(x-39)*.8,52.6)]),.7,'pe',0)
    for x,y,a,d in((26,34,5,4),(43,26,5.6,4.4),(57,38,4.2,4.4),(38,40,3,2.4),(17.6,42,2.4,2.6)): c.fill(c.ell(x,y+b,a,d)&m,'pe',3,bias=.7,dith=0)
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
    junta(cogu,2).save(f'{A}/npcs/cogu.png'); cogu(0,(96,96),(48-39*1.65,48-42*1.65,1.65)).save(f'{A}/retratos/cogu.png'); fogo().save(f'{A}/efeitos/fogo.png')
