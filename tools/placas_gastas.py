"""Placas, quadros e guiches gastos pelo abandono, da escola ao castelo: madeira lascada, garra, mao e sangue.
Parte dos desenhos limpos de escola.py e torre.py. As frases ficam, porque os herois comentam cada uma.
Roda depois de diretora.py, de onde vem o retrato. Uso: python3 tools/placas_gastas.py [pasta de saida, padrao assets/]"""
from cartazes_castelo import *
CHEFE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos','diretora_espectral.png')
def arr(a): return np.asarray(a.convert('RGBA')).copy()
def risca(q,P,l,r,k):
    im=Image.new('L',(q.shape[1],q.shape[0])); ImageDraw.Draw(im).line(P,fill=255,width=l); m=(np.asarray(im)>0)&(q[...,3]>0); q[m]=(*R[r][k],255)
def garra(q,x,y,n=3,dx=-6,h=16,p=5):
    for k in range(n): P=[(x+k*p,y+k%2*2),(x+k*p+dx*.4,y+h*.5),(x+k*p+dx,y+h-k%2*2)]; risca(q,[(a+1,b) for a,b in P],1,'nox',5); risca(q,P,2,'nox',0)
def mao(q,x,y,k=1.0,r='san'):
    """marca de mao, com os dedos arrastados"""
    h,w=q.shape[:2]; Y,X=np.mgrid[:h,:w]; m=((X-x)/(5*k))**2+((Y-y)/(4.4*k))**2<1
    for d,l in((-4.4,6),(-1.6,8.6),(1.4,8.4),(4.2,6.6)): m|=(np.abs(X-x-d*k)<1.05*k)&(Y<y)&(Y>y-l*k-2*k)
    m|=(np.abs((X-x-6*k)-(y-Y)*.7)<1.2*k)&(Y<y+1)&(Y>y-4*k)
    for d,l in((-3,9),(1,13),(3.6,7)): m|=(np.abs(X-x-d*k)<.8)&(Y>y)&(Y<y+l*k)
    g=np.random.default_rng(int(x*7+y)); m&=(g.random((h,w))>.12)&(q[...,3]>0); q[m]=(*R[r][2],255); q[m&(g.random((h,w))>.8)]=(*R[r][3],255)
def gasta(q,seed,sangue=True):
    """madeira lascada, rachada e escorrida; as letras continuam claras"""
    g=np.random.default_rng(seed); h,w=q.shape[:2]; Y,X=np.mgrid[:h,:w]; c=q[...,:3].astype(float); claro=c.max(-1)>200
    n=ruido(g,4,h,w); c[~claro]*=(.74+np.clip(n,-1,1)*.13)[~claro][:,None]; q[...,:3]=np.clip(c,0,255)
    for lado in(0,1):
        for _ in range(int(w/22)):
            x=g.integers(4,w-4); l=g.integers(2,5); a=(np.abs(X-x)<l-(Y if lado==0 else h-1-Y)*1.3)&~claro; q[a]=0
    for x,s in((0,1),(w-1,-1)): y=g.integers(4,h-5); q[(np.abs(Y-y)<3-np.abs(X-x))]=0
    x=int(g.integers(int(w*.2),int(w*.8))); P=[(x,0)]
    while P[-1][1]<h*.75: P.append((P[-1][0]+int(g.integers(-3,4)),P[-1][1]+4))
    sob=claro.copy(); base=q.copy(); risca(q,P,1,'nox',0); q[sob]=base[sob]
    if sangue:
        for _ in range(max(2,w//45)): x=int(g.integers(4,w-6)); l=int(g.integers(3,9)); m=(np.abs(X-x)<1)&(Y>=h-2-l)&~claro&(q[...,3]>0); q[m]=(*R['san'][2],255)
    b=(q[...,3]>0)&~nd.binary_erosion(q[...,3]>0,border_value=0); q[b]=(*R['nox'][1],255); return q
def guiches_velhos():
    q=arr(fila([guiche(i) for i in range(3)])); w=80; garra(q,36,51,4,-7,17,6); q=gasta_leve(q,3)
    c=S(240,72)
    for k in range(4): c.l([(w+20+k*5,43),(w+19+k*5,38),(w+20+k*5,35)],2.4,'cra',3)
    q=por(q,c); mao(q,2*w+27,27,1.0); mao(q,2*w+50,30,.9); risca(q,[(2*w+58,13),(2*w+52,20),(2*w+60,26),(2*w+55,37)],1,'nox',1); risca(q,[(2*w+52,20),(2*w+44,17)],1,'nox',1); return pingo(q,((14,49,9),(w+30,49,12),(2*w+38,49,8)))
def gasta_leve(q,seed):
    g=np.random.default_rng(seed); h,w=q.shape[:2]; n=ruido(g,5,h,w); m=q[...,:3].max(-1)<215; c=q[...,:3].astype(float); c[m]*=(.78+np.clip(n,-1,1)*.12)[m][:,None]; q[...,:3]=np.clip(c,0,255); return q
def cardapio_velho():
    q=gasta_leve(arr(cardapio()),4); m=(q[...,:3].min(-1)>150)&(np.mgrid[:56,:72][0]>38)&(np.mgrid[:56,:72][1]>34); q[m]=(*R['san'][4],255); garra(q,30,33,4,-5,9,9); mao(q,60,20,.8); return pingo(q,((40,48,5),(56,48,6)))
def silencio_velho():
    q=papel_velho(88,40,7); escreve(q,'Silêncio!',7,'san',2); escreve(q,'agora!',21,'nox',1); mao(q,13,24,.7); return pingo(q,((18,15,5),(42,15,4),(66,15,8)))
def retrato_velho():
    a=quadro_diretora().convert('RGBA'); d=ImageDraw.Draw(a); d.rectangle([4,4,43,51],fill=esc('nox',1)); b=Image.open(CHEFE).convert('RGBA').crop((98,27,138,75)); a.alpha_composite(b,(4,4)); q=gasta_moldura(np.asarray(a).copy()); return q
def gasta_moldura(q): risca(q,[(8,5),(14,16),(10,27),(17,38)],1,'nox',4); risca(q,[(14,16),(22,12)],1,'nox',4); return pingo(q,((9,46,6),(36,48,4)))
def faixa_velha():
    q=arr(faixa()); q=gasta_leve(q,6); h,w=q.shape[:2]
    for x in range(0,7): q[max(0,18-(6-x)*3+(x%3)*2):,x]=0
    g=np.random.default_rng(3); m=(ruido(g,3,h,w)>1.3)&(q[...,:3].min(-1)>90); q[m]=(*[int(v) for v in np.array(R['per'][2])],q[0,20,3]); return pingo(q,((40,17,5),(98,16,6)))
def placar_velho():
    q=gasta_leve(arr(placar()),8); risca(q,[(94,14),(86,22),(90,30),(82,40)],1,'nox',5); risca(q,[(90,30),(95,33)],1,'nox',5); mao(q,34,34,.7); return pingo(q,((20,40,6),(76,40,5)))
def subiram():
    q=gasta_leve(arr(placar_torre()),9)
    for y in(26,36,56,66): risca(q,[(20,y+1),(48,y-2),(76,y)],2,'san',3)
    return pingo(q,((52,36,5),(68,57,7),(30,57,4)))
# a ordem decide o sorteio de cada placa: acrescente no fim
PLACAS={'vila':('Vila do Recreio',),'escola':('Academia do Saber','wood','crm'),'biblioteca':('Biblioteca','wood','au',96),'laboratorio':('Laboratório','wood','au',102),'quadra':('Quadra','wood','au',96),'diretoria':('Diretoria','coal','crm',96),
 'fila':('Retire sua senha','esc','au'),'arquivo':('Arquivo Morto','mad','lat2'),'elevador':('Elevador','mad','lat2'),'portaria':('Portaria','mad','lat2'),'subida':('Subida: 3 andares','mad','lat2'),
 'deserto':('Deserto de Óleo',),'valvulas':('Válvulas','wood','au',96),'poco':('Poço','wood','au',72),'tempestade':('Tempestade','wood','au',100),'refinaria':('Refinaria','coal','au',96),
 'portao':('Portão','mad','lat2'),'fornalhas':('Fornalhas','mad','lat2'),'cripta':('Cripta','mad','lat2'),'castelo':('Matriz do Rei Demônio','esc','au')}
QUADROS=dict(guiche=guiches_velhos,cardapio=cardapio_velho,cartaz_silencio=silencio_velho,retrato_oficial=retrato_velho,faixa_escola=faixa_velha,placar=placar_velho,placar_torre=subiram)
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(A+'/texturas',exist_ok=True)
    T={'placa_'+n:gasta(arr(placa(*p)),20+k) for k,(n,p) in enumerate(PLACAS.items())}; T.update({n:f() for n,f in QUADROS.items()})
    for n,q in T.items(): Image.fromarray(q).save(f'{A}/texturas/{n}.png')
