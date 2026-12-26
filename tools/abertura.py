"""Arte da abertura: Deus, cliente, carro, texturas do posto e do salao, e o bipe da bomba.
Uso: python3 tools/abertura.py [pasta de saida, padrao assets/]"""
import sys, wave
from herois import *
R.update({'skV':hexs('6b3a35 a3614a d08d6a eab491 fbd8b8 fff0dc'),'skC':hexs('4a2520 7d4a35 aa6f4c cc9468 e6b88c f7d9b4'),
 'neve':hexs('6a6f96 989fc2 c4cae2 e6eaf7 ffffff'),'manto':hexs('5d5a86 8f8db4 bfc0dc e4e4f4 fbfaff'),'terno':hexs('171a24 262b3a 3a4156 566078 7a86a0'),
 'lata':hexs('142a3c 1f4a62 2f7288 4fa0ae 8cd0d2 d2f2ee'),'vidro':hexs('0b1220 16243c 29446a 5b86b4 a8d0ea'),'pneu':hexs('08080c 15151d 26262f 3d3d48'),
 'asfalto':hexs('15161f 1e202b 292c39 363a49 474c5d'),'azulejo':hexs('5b6684 8c98b4 b7c1d6 d8dfec f0f4fb'),'marmore':hexs('3a3560 5c5688 8982b0 b9b3d4 e2def0 fbfaff'),
 'papel':hexs('8a7f78 bdb1a2 ddd3c0 f3ecdc fffaf0')})

def oculos(c,x0,y,w,r='au',l=2):
    """no quadro pequeno, so a meia-lua de leitura, para nao cobrir os olhos"""
    if c.g[2]==1:
        for s in(-1,1):
            for k in range(-2,3): c.px(x0+s*5+k,y,r,3)
        for k in(-1,0,1): c.px(x0+k,y-1,r,2)
        return
    for s in(-1,1):
        x=x0+s*4.6; c.l([(x-w,y-1.6),(x+w,y-1.6),(x+w,y+1.6),(x-w,y+1.6),(x-w,y-1.6)],.7 if c.g[2]>1 else 1,r,l)
    c.l([(x0-1.6,y-1),(x0+1.6,y-1)],.7 if c.g[2]>1 else 1,r,l)

def deus(i=0,size=(80,96),g=(0,0,1)):
    """0-1 lendo a prancheta (o pe bate no chao), 2-3 olhando o relogio"""
    c=S(*size); c.g=g; big=g[2]>1; bob=[0,1,0,0][i]; Y=lambda y:y+bob; T=lambda q:[(x,Y(y)) for x,y in q]; olha=i>=2
    # aureola torta
    c.l([(40+11*math.cos(a),Y(15.5+1.8*math.cos(a)+3*math.sin(a))) for a in np.linspace(0,2*np.pi,30)],1.8,'au',4); c.l([(40+11*math.cos(a),Y(15+1.8*math.cos(a)+3*math.sin(a))) for a in np.linspace(3.3,6,12)],.9,'au',5)
    # sandalias; na contagem par a ponta do pe sobe
    for s in(-1,1):
        x=40+s*5; up=2 if s>0 and i%2 else 0; c.f([(x-3.4,87),(x+3.4,87),(x+4+s,91-up),(x-4+s,91-up)],'skV',0,2,False); c.l([(x-4+s,91-up),(x+4+s,91-up)],1.2,'lea',2); c.l([(x-3,88.6-up*.5),(x+3,88.6-up*.5)],1.1,'lea',3)
    # manto
    q=c.f(T([(32,50),(48,50),(50,62),(53,76),(55,88),(47,89.5),(40,88.6),(33,89.5),(25,88),(27,76),(30,62)]),'manto',.35,10)
    for a,k in(([(34,66),(30,87)],-1),([(40,66),(39.4,88)],-1),([(46,66),(50,87)],-1),([(37,68),(35,87)],1),([(43.4,68),(45,87)],1)): c.fold(T(a),k,q,1.5)
    c.l(T([(25.4,86.6),(33,88.2),(40,87.2),(47,88.2),(54.6,86.6)]),1.7,'au',3,q)
    c.f(T([(47,51),(50,53),(40,72),(35.6,89),(30.6,88.4),(33,72)]),'crm',.7,4); c.l(T([(47.6,51.6),(36.6,71),(32.6,88)]),1,'au',3)
    c.l(T([(30.6,65),(49.6,65)]),2.2,'au',2); c.l(T([(30.6,64.4),(49.6,64.4)]),.9,'au',4)
    # braco da prancheta (esquerda da tela) e o do relogio
    hl=(28,62); hr=(49,57) if olha else (45,64)
    def manga(a,b,bi):
        el=((a[0]+b[0])/2+(-4 if b[0]<40 else 5),(a[1]+b[1])/2+3); w=lerp(el,b,.72)
        c.limb(a,el,4,4.4,'manto',bi); c.limb(el,w,4.4,4.8,'manto',bi); c.l([(w[0],w[1]-4.4),(w[0],w[1]+4.6)],1.5,'au',3); c.limb(w,b,1.9,1.8,'skV',bi)
    manga((32,Y(54)),(hl[0],Y(hl[1])),.3); manga((48,Y(54)),(hr[0],Y(hr[1])),0)
    # prancheta
    a=(-.2 if not olha else -.05); t=rot((25,Y(61 if not olha else 65)),a)
    c.f([t(-8,-10),t(7,-10),t(7,10),t(-8,10)],'lea',.6,3,False); c.f([t(-6.6,-8),t(5.6,-8),t(5.6,8.8),t(-6.6,8.8)],'papel',.8,2,False,False); c.l([t(-3,-10),t(2,-10)],3,'st',4)
    for k in range(5): c.l([t(-5,-5+k*3),t(3.8 if k%2 else 1.4,-5+k*3)],.9 if big else 1,'st',2)
    c.l([t(1.6,6),t(3,7.4),t(5.4,3)],1.1,'crm',3); hand(c,(hl[0]-1,Y(hl[1]+3)),'skV')
    if olha: c.l([(hr[0]-2.4,Y(hr[1]+1.6)),(hr[0]+1.6,Y(hr[1]+3))],2,'lea',2); c.e(hr[0]-.6,Y(hr[1]+2),1.8,1.8,'au',1.4); c.px(hr[0]-1,Y(hr[1]+2),'lin',4); hand(c,(hr[0]-2.6,Y(hr[1]-1.4)),'skV')
    else:
        hand(c,(hr[0]-1,Y(hr[1])),'skV'); c.l([(hr[0]+1,Y(hr[1]-5)),(hr[0]-4,Y(hr[1]+2))],1.2,'cob',3)
    # cabeca: cabelo e barba brancos
    H=(0,bob); c.T=(0,bob,1)
    m=c.f([(29.6,30),(28,40),(28.6,50),(33,55),(47,55),(51.4,50),(52,40),(50.4,30),(45,23),(35,23)],'neve',-1,8)
    for x in(30.6,49.4): c.e(x,39.6,1.7,2.6,'skV',-.2)
    c.fill(c.poly(FD),'skV',7,bias=.6,dith=0,edge=False)
    b=c.f([(30.8,40),(33,43),(36,43.4),(40,42.6),(44,43.4),(47,43),(49.2,40),(50.6,49),(47,58),(42.6,63),(40,67),(37.4,63),(33,58),(29.4,49)],'neve',.2,8)
    for q in([(35,48),(37,60)],[(40,50),(40,65)],[(45,48),(43,60)]): c.fold(q,-1,b,1.1)
    c.f([(33.4,44.8),(36.6,42.6),(40,43.4),(43.4,42.6),(46.6,44.8),(43,46),(40,45),(37,46)],'neve',.9,3)
    c.l([(38.4,46.8),(41.6,46.8)],1,'crm',1)
    if big: c.l([(38.6,42),(40,42.8),(41.4,42)],.6,'skV',1)
    else: c.px(40,42,'skV',2); c.px(39,41,'skV',5)
    # olhos: baixos para a papelada, ou de lado para o relogio
    dx=1 if olha else -1
    for s in(-1,1):
        x=40+s*4.6
        if big:
            c.flat(c.ell(x,39.6,2,1.5),'lin',4); c.flat(c.ell(x+dx*.6,40.2,.9,1),'cob',1); c.l([(x-2.2,38.4),(x+2.2,38.4)],.8,'skV',1); c.l([(x-2,42),(x+1.6,42.2)],.4,'skV',1)
        else:
            for k in(-1,0,1): c.px(x+k,38,'skV',1); c.px(x+k,39,'lin',4)
            c.px(x+dx*.6,39,'cob',1); c.px(x+dx*.6,40,'cob',1)
        c.l([(x-s*2.6,36.6),(x,35),(x+s*3.4,35.8)],1.7,'neve',4 if big else 3)
    oculos(c,40,41 if not big else 40.8,2.4)
    # testa alta, cabelo jogado para os lados
    for s in(-1,1): c.f([(40+s*x,y) for x,y in((1,25),(6,22.6),(10.4,26),(12,34),(10.6,41),(8.6,37),(7.6,31.4),(4,28.4))],'neve',.5 if s<0 else 0,5)
    c.f([(36,24),(40,20.6),(44.6,23.4),(42,27),(38,26.6)],'neve',.6,3)
    c.T=(0,0,1); return c.out()

def cliente(i=0,size=(80,96),g=(0,0,1)):
    """Terno de fim de expediente e um sorriso que nao chega nos olhos. So diz uma palavra."""
    c=S(*size); c.g=g; big=g[2]>1; bob=i%2; Y=lambda y:y+bob; T=lambda q:[(x,Y(y)) for x,y in q]
    for s in(-1,1):
        x=40+s*4.4; c.limb((x-s*.4,66),(x,86),3.7,3.2,'terno',0 if s<0 else -.5); c.f([(x-3.2,86),(x+3.2,86),(x+3.6+s,91),(x-3.6+s,91)],'pneu',1,3,False)
    for a,b,k in(((32,54),(28,68),.2),((48,54),(52,68),-.3)): c.limb((a[0],Y(a[1])),(b[0],Y(b[1]-2)),3.7,3.1,'terno',k); hand(c,(b[0],Y(b[1]+1)),'skC')
    t=c.f(T([(31.4,51),(48.6,51),(49,60),(48.8,73),(31.2,73),(31,60)]),'terno',.4,8); c.fold(T([(40,60),(40,73)]),-1,t)
    c.flat(c.poly(T([(36,50),(44,50),(40.4,63)]),False),'lin',4); c.flat(c.poly(T([(39,51.6),(41.2,51.6),(41.8,60),(40.2,63),(38.6,60)]),False),'crm',2)
    for s in(-1,1): c.l(T([(40+s*4.6,50.4),(40+s*5.4,56),(40+s*.4,64)]),1.2,'terno',3 if s<0 else 2)
    c.px(40,Y(67),'st',5); c.f(T([(43.6,57.6),(47,57),(47,59),(43.6,59.4)]),'lin',.5,1,False,False)
    c.T=(0,bob,1)
    for x in(30.4,49.6): c.e(x,39.8,1.7,2.6,'skC',-.2)
    f=c.fill(c.poly(FD),'skC',7,bias=.6,dith=0,edge=False); c.sh([(46.6,30),(50,30),(50,44),(42,49),(38,48.6),(44,46),(47,41)],-1,f)
    m=c.f([(30.6,38),(29.6,31),(31.4,25.6),(36,22.6),(44,22.4),(48.8,25.6),(50.4,31),(49.4,38),(48,32),(43,30),(36,27.8),(33,32)],'hrD',.5,7); c.fold([(35.4,28),(37,23)],-1,m); c.fold([(38,27),(44,25),(48,28)],1,m,1.3)
    for s in(-1,1):
        x=40+s*4.6
        if big: c.flat(c.ell(x,39.6,2,1.9),'lin',4); c.flat(c.ell(x,39.6,.8,.9),'hr',0); c.l([(x-2.2,37.8),(x+2.2,37.8)],.8,'hrD',0); c.l([(x-2.4,35.2),(x+2.4,35.2)],1,'hrD',0); c.l([(x-1.6,42.4),(x+1.6,42.4)],.5,'skC',1)
        else:
            for k in(-1,0,1): c.px(x+k,37,'hrD',0); c.px(x+k,39,'lin',4); c.px(x+k,40,'lin',4)
            c.px(x,39,'hr',0); c.px(x,40,'hr',0)
    if big: c.l([(38.8,42.6),(40,43.2),(41.2,42.6)],.6,'skC',1); c.f([(35,44.6),(45,44.6),(43,47),(40,47.6),(37,47)],'lin',1,1,True,False); c.l([(34.6,44.4),(40,45),(45.4,44.4)],.6,'skC',0); c.l([(36.6,46),(43.4,46)],.3,'lin',2)
    else:
        c.px(40,42,'skC',2)
        for k in range(-3,4): c.px(40+k,45 if abs(k)<3 else 44,'lin' if abs(k)<3 else 'skC',4 if abs(k)<3 else 1)
        for k in(-1,0,1): c.px(40+k,46,'skC',1)
    c.T=(0,0,1); return c.out()

def carro():
    """Sedan velho de lado, 144x64, roda no y=62"""
    c=S(144,64)
    q=c.f([(4,38),(8,33),(34,30),(48,14),(56,11),(92,11),(101,15),(114,30),(134,33),(140,39),(140,51),(134,54),(8,54),(3,50)],'lata',.2,12)
    c.f([(39,30),(51,16.4),(57,14.4),(73,14.4),(73,30)],'vidro',.6,6,False); c.f([(77,14.4),(91,14.4),(97,17),(107,30),(77,30)],'vidro',.6,6,False)
    for p in([(50,29),(60,15)],[(54,29),(64,15)],[(84,29),(92,16)]): c.l(p,1.6,'vidro',4)
    for p in([(75,14),(75,52)],[(38,31),(40,52)],[(108,31),(106,52)]): c.fold(p,-1,q,1.4)
    c.l([(5,42),(139,42)],1.4,'st',4); c.l([(6,43.4),(138,43.4)],1,'lata',0)
    c.l([(66,36),(72,36)],1.6,'st',5); c.l([(98,36),(104,36)],1.6,'st',5)
    c.f([(3,49),(20,50),(20,55),(4,55)],'st',.2,3,False); c.f([(124,50),(141,49),(140,55),(124,55)],'st',.2,3,False)
    c.f([(3,37),(9,36),(9,42),(3,43)],'fire',1.6,2,False,False); c.f([(136,37),(140.6,38),(140.6,44),(136,43)],'crm',.8,2,False,False)
    c.f([(116,34),(123,34),(123,41),(116,41)],'lata',-1,2,False); c.flat(c.ell(119.5,37.5,2.2),'pneu',1)   # bocal do tanque aberto
    for x in(29,117):
        c.flat(c.ell(x,53,11.4,10.6),'pneu',0); c.e(x,53,9.4,9.2,'pneu',1); c.e(x,53,5,5,'st',.2); c.flat(c.ell(x,53,1.6),'st',1)
    return c.out()

def asfalto():
    v=1.2+noise(31,1)*1.1+noise(32,5)*.7; a=tex('asfalto',v); rng=np.random.default_rng(9)
    for _ in range(26): a[rng.integers(0,T),rng.integers(0,T)]=R['asfalto'][4]
    return img(a)
def azulejo():
    v=2.6+noise(33,4)*.9; v[::16]=.4; v[:,::16]=.4; v[1::16]+=.8; v[:,1::16]+=.5; return img(tex('azulejo',v))
def marmore():
    """piso xadrez do salao, 64x64"""
    N=64; yy,xx=np.mgrid[:N,:N]; n=np.kron(noise(34,3),np.ones((2,2))); v=np.where((yy//32+xx//32)%2,3.5,1.7)+n*.8-.3
    v[np.abs(n-.5)<.012]+=1; v[yy%32==0]-=1.2; v[xx%32==0]-=1.2; return img(tex('marmore',v))
def vitrine():
    """frente da loja de conveniencia, 192x64 (12 x 4 unidades)"""
    c=S(192,64); c.flat(c.poly([(-1,-1),(193,-1),(193,65),(-1,65)],False),'azulejo',2)
    c.flat(c.poly([(-1,-1),(193,-1),(193,13),(-1,13)],False),'crm',2); c.flat(c.poly([(-1,10),(193,10),(193,13),(-1,13)],False),'au',3); c.flat(c.poly([(-1,58),(193,58),(193,65),(-1,65)],False),'asfalto',1)
    rng=np.random.default_rng(12)
    for x in(8,50,134):
        c.flat(c.poly([(x,18),(x+38,18),(x+38,54),(x,54)],False),'terno',1); c.flat(c.poly([(x+2,20),(x+36,20),(x+36,52),(x+2,52)],False),'fire',3)
        for y in(30,41,52):
            for k in range(x+3,x+35,3):
                h=int(rng.integers(4,8)); r=['crm','cob','tq','vio','green'][int(rng.integers(0,5))]
                c.flat(c.poly([(k,y-h),(k+2,y-h),(k+2,y),(k,y)],False),r,int(rng.integers(2,4)))
            c.flat(c.poly([(x+2,y),(x+36,y),(x+36,y+1),(x+2,y+1)],False),'terno',2)
        c.shift(c.poly([(x+6,20),(x+14,20),(x+4,40),(x+2,40),(x+2,30)],False),1)
    c.flat(c.poly([(96,16),(126,16),(126,58),(96,58)],False),'terno',1)
    for x in(98,112): c.flat(c.poly([(x,18),(x+12,18),(x+12,58),(x,58)],False),'vidro',2); c.l([(x+3,40),(x+9,22)],1.4,'vidro',3)
    c.flat(c.poly([(110,36),(111,36),(111,44),(110,44)],False),'st',5); c.flat(c.poly([(114,36),(115,36),(115,44),(114,44)],False),'st',5)
    d=ImageDraw.Draw(o:=c.render(False)); d.fontmode='1'; d.text((96-8*9//2,2),'LOJA 24 H',font=F,fill=(255,247,214)); return o
def placa():
    """totem de precos, 48x80"""
    c=S(48,80); c.flat(c.poly([(-1,-1),(49,-1),(49,81),(-1,81)],False),'terno',0); c.flat(c.poly([(2,2),(46,2),(46,18),(2,18)],False),'crm',3)
    for y in(22,42,62): c.flat(c.poly([(2,y),(46,y),(46,y+16),(2,y+16)],False),'terno',1)
    o=c.render(False); d=ImageDraw.Draw(o); d.fontmode='1'; d.text((4,7),'POSTO',font=F,fill=(255,247,214))
    for y,a,p in((22,'GAS','5,89'),(42,'ALC','4,19'),(62,'GNV','4,99')): d.text((4,y),a,font=F,fill=(151,160,190)); d.text((13,y+9),p,font=F,fill=(255,200,69))
    return o
def bomba():
    """frente da bomba quando era nova, 32x48; a da regiao 1 e a mesma, com musgo (texturas_3d.py)"""
    c=Cv(32,48); c.fill(c.poly([(1,1),(31,1),(31,47),(1,47)],False),'red',5,bias=.6); c.flat(c.poly([(4,5),(28,5),(28,22),(4,22)],False),'white',4)
    for y in(10,17): c.flat(c.poly([(6,y-3),(26,y-3),(26,y+2),(6,y+2)],False),'black',0); [c.px(x,y+k,'gold',4-(k<0)) for x in range(9,24,3) for k in(-1,0)]
    c.flat(c.poly([(4,26),(28,26),(28,29),(4,29)],False),'gold',3)
    for x,r in((6,'green'),(14,'gold'),(22,'cob')): c.flat(c.poly([(x,33),(x+5,33),(x+5,38),(x,38)],False),r,3)
    return c.render(False)
def papeis(seed=1):
    """pilha de processos, 32x48"""
    c=S(32,48); rng=np.random.default_rng(seed); y=47.
    while y>4:
        x=16+rng.uniform(-2.4,2.4); w=rng.uniform(10,12.6); h=rng.uniform(1.6,3.4); r='papel' if rng.random()<.72 else ['lea','crm','cob'][int(rng.integers(0,3))]
        c.flat(c.poly([(x-w,y-h),(x+w,y-h),(x+w,y),(x-w,y)],False),r,3); c.flat(c.poly([(x-w,y-1),(x+w,y-1),(x+w,y),(x-w,y)],False),r,1); y-=h
    return c.out()
def bipe(path):
    """tres bipes curtos de bomba eletronica, o ultimo longo; onda quadrada suavizada"""
    sr=22050; seg=[]
    for f,d,p in((1568,.09,.09),(1568,.09,.09),(1568,.75,.35)):
        t=np.arange(int(sr*d))/sr; s=np.tanh(3*np.sin(2*np.pi*f*t))*.22; e=np.minimum(1,np.minimum(t/.004,(d-t)/.02)); seg+=[s*e,np.zeros(int(sr*p))]
    with wave.open(path,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.concatenate(seg)*32767).astype('<i2').tobytes())

def retrato_terra(quem,k=2.35):
    """o mesmo corpo de terra(), ampliado como nos outros retratos"""
    import herois
    def quadro(*_): c=S(96,96); c.g=(48-40*k,48-37.5*k,k); return c
    herois.S=quadro
    try: return terra(quem,'d',0)
    finally: herois.S=S
def junta(f,n): 
    q=[f(i) for i in range(n)]; b=Image.new('RGBA',(q[0].width*n,q[0].height)); [b.paste(p,(i*p.width,0)) for i,p in enumerate(q)]; return b
if __name__=='__main__':
    from scenes import tex,noise,img,F,T
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('npcs','retratos','texturas','sons'): os.makedirs(f'{A}/{d}',exist_ok=True)
    junta(deus,4).save(f'{A}/npcs/deus.png'); junta(cliente,2).save(f'{A}/npcs/cliente.png'); carro().save(f'{A}/npcs/carro.png'); papeis().save(f'{A}/npcs/papeis.png')
    G=lambda k,dy:dict(size=(96,96),g=(48-40*k,48-dy*k,k))
    deus(0,**G(1.75,36)).save(f'{A}/retratos/deus.png'); cliente(0,**G(2.35,37.5)).save(f'{A}/retratos/cliente.png')
    for n in('binga','dodo','daniel'): retrato_terra(n).save(f'{A}/retratos/{n}_terra.png')
    for n,f in(('asfalto',asfalto),('azulejo',azulejo),('marmore',marmore),('vitrine',vitrine),('placa',placa),('bomba_nova',bomba)): f().convert('RGB').save(f'{A}/texturas/{n}.png')
    bipe(f'{A}/sons/bipe.wav')
