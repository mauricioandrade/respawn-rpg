"""Arte dos prologos do Dodo (sala de aula) e do Daniel (quarto) e das salas que so eles visitam.
Uso: python3 tools/prologos.py [pasta de saida, padrao assets/]"""
import sys, wave
from herois import *
from scenes import tex,noise,img,bricks,F
R.update({'skC':hexs('4a2520 7d4a35 aa6f4c cc9468 e6b88c f7d9b4'),
 'uni':hexs('6b7394 a3accb d3daec f2f5fc ffffff'),'cal':hexs('141b33 222c50 34437a 4d60a0 7488c4'),
 'ruivo':hexs('3a120c 6e2412 a63f18 d6652a f49a52'),'loiro':hexs('5e3a14 98641e cc9630 efc45a ffe89a'),
 'reboco':hexs('7c7a8c 9b99aa b4b2c0 c8c6d0 dad8e0'),'taco':hexs('2e1a14 4c2c1e 6b4129 8a5936 a87348'),
 'lousa':hexs('0c2620 12352c 184539 215547 2c6757'),'giz':hexs('6f8f84 a9c2b8 dbe8e0 f8fbf6'),
 'ecto':hexs('1c4a5c 2f7a8c 55b0b8 8edcd6 c8f6ec f4fffb'),'noite':hexs('070a18 0e1430 182250 2a3a78 5a70b8'),
 'luz':hexs('8a4a1c d08a30 ffcf60 fff0b0')})

# ---------- a turma: 72x80, pe em y=76, sentada e virada para a direita; quadros 0-1 distraida, 2 atenta ----------
def rosto(c,x,y,sk,hr,corte,modo):
    c.e(x-7.6,y+1,1.8,2.6,sk,-.4); m=c.f([(x-8,y-5),(x-2,y-10),(x+6,y-9),(x+9.4,y-3),(x+9.6,y+3),(x+6,y+8.6),(x+1,y+9.6),(x-5,y+7),(x-8,y+2)],sk,.4,7)
    if corte=='longo': c.f([(x-9,y-6),(x-11,y+4),(x-10,y+14),(x-3,y+13),(x-4,y+2)],hr,-.2,5)
    q=[(x-9,y+2),(x-11,y-5),(x-7,y-11.6),(x+1,y-13.4),(x+8,y-11),(x+10.4,y-5),(x+5,y-6),(x-1,y-5),(x-5,y-1)]
    if corte=='espetado': q=[(x-9,y+3),(x-12,y-4),(x-10,y-9),(x-11,y-13),(x-5,y-12),(x-2,y-16),(x+2,y-12.6),(x+7,y-15),(x+8,y-10),(x+12,y-7),(x+5,y-5.6),(x-3,y-5),(x-5,y)]
    c.f(q,hr,.4,6,corte!='espetado')
    if corte=='crespo': [c.e(x+a,y+b,4,3.6,hr,.2,3) for a,b in((-8,-6),(-4,-11),(2,-13),(7,-10),(-10,0))]
    if modo=='dorme':
        for a in(2,7): c.l([(x+a-1.4,y+1),(x+a+1.4,y+1.4)],1,'hr',0)
        c.l([(x+4,y+6),(x+6,y+6)],1,'crm',1); return
    if modo=='baixo':
        for a in(2.4,7.4): c.l([(x+a-1.4,y+1.4),(x+a+1.4,y+1.4)],1.1,'hr',0)
        c.l([(x+4,y+5.6),(x+6.4,y+5.6)],1,sk,0); return
    for a in(2,7):
        for u in(0,1):
            for w in(-1,0,1): c.px(x+a+u,y+w,'lin',4)
        c.px(x+a+1,y,'hr',0); c.px(x+a+1,y+1,'hr',0); c.l([(x+a-.6,y-3.4),(x+a+2,y-3.6)],1,hr,0)
    c.e(x+5,y+5.6,1.8,1.6,'crm',-1)
def aluno(k,i):
    sk,hr,corte=[('skA','ruivo','espetado'),('skC','hr','crespo'),('skB','loiro','longo'),('skD','hrD','liso')][k]
    c=S(72,80); at=i==2; b=0 if at else i%2; dx=2 if at else 0
    # cadeira da escola
    for x in(17,33): c.l([(x,54),(x-(1 if x<20 else -1),76)],1.8,'iron' if 'iron' in R else 'st',2)
    c.l([(17,54),(15,30)],2.2,'st',2); c.f([(12,28),(18,28),(19,42),(14,42)],'wood',.4,3); c.f([(15,52),(37,52),(37,56),(15,56)],'wood',.5,3)
    c.limb((27,53),(45,54),4.4,4,'cal',-.6); c.limb((45,54),(44,71),3.6,3,'cal',-.6); c.f([(40,71),(46,71),(51,76),(40,76)],'crm',.2,3)
    c.limb((27,52),(41,53),4.4,4,'cal',.2); c.limb((41,53),(39,71),3.6,3,'cal',.2); c.f([(35,71),(41,71),(47,76),(35,76)],'crm',.8,3)
    if k==0 and not at:                                    # dorme em cima dos bracos
        t=c.f([(20,54),(21,40),(29,33+b),(40,37+b),(38,47),(33,55)],'uni',.2,8); c.l([(24,53),(26,38)],1.6,'cal',3,t)
        c.limb((34,42),(52,43),3.4,3,'uni',.5); hand(c,(54,43),sk); rosto(c,46,34+b,sk,hr,corte,'dorme')
        z=10-(4*b); c.l([(60,z+8),(64,z+8),(60,z+13),(64,z+13)],1,'uni',4); c.l([(66,z),(69,z),(66,z+3),(69,z+3)],1,'uni',3); return c.out()
    c.limb((29,37),(41,46),3,2.8,'uni',-1); hand(c,(44,43),sk,-.5)
    t=c.f([(21,55),(20+dx,40),(23+dx,31),(33+dx,31),(37+dx,39),(35,55)],'uni',.3,8); c.l([(23,54),(23+dx,33)],1.6,'cal',3,t); c.f([(30+dx,31),(36+dx,32),(33+dx,37)],'cal',.4,2)
    hx,hy=32+dx*1.5,20+(b if k!=2 else -b)
    if k==1 and not at: hx+=2; hy+=2
    rosto(c,hx,hy,sk,hr,corte,'alto' if at or k>=2 else 'baixo')
    if k==1 and not at:                                    # celular aceso
        c.f([(46,34+b),(50,33+b),(52,41+b),(48,42+b)],'coal',1,2,False); c.l([(46.6,35+b),(48.4,41+b)],1.2,'tq',4)
    if k==2:                                               # fones, balancando a cabeca
        c.l([(hx-8,hy-3),(hx-6,hy-12),(hx+1,hy-14.6)],1.8,'crm',3); c.e(hx-7.6,hy+1,3,3.8,'crm',.6)
    ax,ay=(50,43)
    if k==3 and not at: ax,ay=(46+4*b,31-4*b)              # vai soltar o aviaozinho
    c.limb((27+dx,36),(37,45 if ay>40 else 39),3.4,3,'uni',.4); c.limb((37,45 if ay>40 else 39),(ax-2,ay+1),2.8,2.6,'uni',.6); hand(c,(ax,ay),sk)
    if k==3 and not at: x,y=ax+4,ay-3; c.f([(x-6,y+1),(x+8,y-4),(x-1,y+4)],'uni',1,2,False); c.l([(x-6,y+1),(x+8,y-4)],1,'uni',1)
    if at: c.f([(hx+14,2),(hx+18,2),(hx+17,11),(hx+15,11)],'au',1,2,False); c.e(hx+16,15,1.7,1.7,'au',1)
    return c.out()
def retrato_turma():
    """a classe inteira olhando, 96x96"""
    b=Image.new('RGBA',(96,96))
    for k,x,y,z in((3,-30,-6,2),(1,22,-4,2),(2,-10,8,2)): q=aluno(k,2).crop((8,0,45,52)); q=q.resize((q.width*z,q.height*z),0); b.alpha_composite(q.crop((max(0,-x),max(0,-y),q.width,q.height)),(max(0,x),max(0,y)))
    return b

# ---------- fantasma que responde atrasado: 80x96, 4 quadros ----------
def fantasma(i=0,size=(80,96),g=(0,0,1)):
    c=S(*size); c.g=g; big=g[2]>1; b=[0,1,2,1][i]; T=lambda q:[(x,y+b) for x,y in q]; w=[0,1.6,0,-1.6][i]
    m=c.f(T([(28,40),(31,26),(40,20),(49,26),(52,40),(54,58),(55+w,74),(50,80),(46+w,74),(42,84),(37+w,75),(32,81),(27+w,72),(26,58)]),'ecto',.2,12)
    c.sh(T([(48,28),(53,44),(56,76),(48,78),(47,50)]),-1,m)
    c.f(T([(30,33),(40,29),(50,33),(49,43),(40,46),(31,43)]),'ecto',1.3,6)
    # boina e bigode de quem esta aqui faz tempo
    c.f(T([(27,27),(33,18),(46,17),(53,24),(56,28),(40,27)]),'vio',.1,6); c.l(T([(28,27.6),(55,28.4)]),1.6,'vio',0); c.e(41,17+b,1.6,1.4,'vio',1)
    for s in(-1,1):
        x=40+s*5
        if big: c.flat(c.ell(x,36+b,2.3,2.9),'hr',0); c.flat(c.ell(x-.7,35+b,.8,1),'lin',4); c.l(T([(x-2.4,31.6),(x+2.4,31.4)]),1,'uni',3)
        else:
            for u in(0,1):
                for v in(0,1,2): c.px(x-1+u,35+b+v,'hr',0)
            c.px(x-1,35+b,'lin',4)
    c.f(T([(33,42.6),(37,40),(40,41),(43,40),(47,42.6),(43,44.4),(40,43),(37,44.4)]),'uni',.6,2)
    c.limb((30,50+b),(24,60+b),3,2.6,'ecto',.8); c.limb((50,50+b),(55,58+b),3,2.6,'ecto',.2)
    # relogio de bolso parado
    c.l([(55,60+b),(56,66+b)],.9,'au',3); c.e(56.4,69+b,3.6,3.6,'au',.8); c.flat(c.ell(56.4,69+b,2.2),'uni',4); c.l([(56.4,69+b),(56.4,67.4+b)],.8,'hr',0)
    return c.out()

# ---------- quadros de parede ----------
def quadro(w,h,r,l): c=S(w,h); c.flat(c.poly([(-1,-1),(w+1,-1),(w+1,h+1),(-1,h+1)],False),r,l); return c
def escreve(im,x,y,s,r='giz',l=2):
    d=ImageDraw.Draw(im); d.fontmode='1'; d.text((x,y),s,font=F,fill=tuple(int(v) for v in R[r][l]))
def lousa(k,velha=False):
    """lousa de 192x72; k = quantas frases o Dodo ja escreveu"""
    v=1.8+np.kron(noise(41,3),np.ones((3,6)))[:72,:192]*1.4; q=img(tex('lousa',v)).convert('RGBA'); d=ImageDraw.Draw(q); d.fontmode='1'; pd=lambda r,l:tuple(int(a) for a in R[r][l])
    if velha:
        escreve(q,14,16,'a turma saiu',l=0); escreve(q,14,34,'volto já',l=1); escreve(q,120,44,'1+1=3',l=0)
        for p in([(150,0),(141,18),(152,30),(138,52)],[(60,72),(66,60),(58,50)]): d.line(p,fill=pd('lousa',0),width=2)
    else:
        if k>2: escreve(q,48,12,'O professor',l=3)
        if k>0: escreve(q,30,34,'O aluno dorme.',l=3)
        if k>1: escreve(q,30,50,'O celular toca.',l=3)
        for a,b in((6,30),(146,162)): d.line([(a,62),(b,61)],fill=pd('giz',0))
    for t,r,l in((0,'taco',1),(1,'taco',3),(2,'taco',3),(3,'taco',1)): d.rectangle([t,t,191-t,71-t],outline=pd(r,l))
    return q
def janela_sala():
    """janela da escola de manha, 48x64"""
    c=quadro(48,64,'reboco',4); c.flat(c.poly([(4,4),(44,4),(44,60),(4,60)],False),'uni',1); a=c.render(False); d=ImageDraw.Draw(a)
    for y in range(4,61): t=(y-4)/56; d.line([(4,y),(44,y)],fill=(int(120+110*t),int(180+50*t),int(236-20*t)))
    for x,y,w in((12,18,12),(28,30,14)): d.ellipse([x,y,x+w,y+5],fill=(246,250,255)); d.ellipse([x+3,y-3,x+w-3,y+4],fill=(246,250,255))
    for x,r in((6,9),(18,7),(32,10),(42,6)): d.ellipse([x-r,58-r,x+r,64],fill=(58,120,72))
    d.rectangle([0,58,47,63],fill=tuple(R['reboco'][3])); 
    for p in([22,4,25,58],[4,28,44,30]): d.rectangle(p,fill=tuple(R['reboco'][4]))
    d.rectangle([0,0,47,63],outline=tuple(R['reboco'][1])); d.rectangle([4,4,44,58],outline=tuple(R['reboco'][1])); return a
def janela_quarto(k):
    """0 aberta, com o predio vizinho e uma janela acesa; 1 fechada, com persiana"""
    a=Image.new('RGB',(48,64),tuple(R['taco'][2])); d=ImageDraw.Draw(a); col=lambda r,l:tuple(int(v) for v in R[r][l])
    if k==0:
        for y in range(4,60): d.line([(4,y),(43,y)],fill=col('noite',2 if y>34 else 1))
        d.ellipse([8,8,15,15],fill=col('uni',3)); [d.point(p,fill=col('uni',2)) for p in((22,9),(30,16),(38,8),(12,24),(24,20))]
        d.rectangle([18,24,43,59],fill=col('noite',0))
        for x in(21,29,37):
            for y in(28,37,46): d.rectangle([x,y,x+4,y+5],fill=col('luz',2) if (x,y)==(29,37) else col('noite',1))
        d.rectangle([30,39,32,42],fill=col('hr',0)); d.rectangle([4,4,7,59],fill=col('vio',2)); d.rectangle([40,4,43,59],fill=col('vio',2))
    else:
        for y in range(4,60): d.line([(4,y),(43,y)],fill=col('reboco',[3,2,2,0][y%4]))
        d.line([(38,4),(38,46)],fill=col('uni',4))
    d.rectangle([0,0,47,63],outline=col('taco',0)); d.rectangle([3,3,44,60],outline=col('taco',4)); return a
def tela(k):
    """monitor, 64x40: 0 fila de partida, 1 partida, 2 derrota"""
    a=Image.new('RGB',(64,40),tuple(R['noite'][1])); d=ImageDraw.Draw(a); d.fontmode='1'; col=lambda r,l:tuple(int(v) for v in R[r][l])
    if k==0: d.rectangle([12,13,51,26],fill=col('au',3),outline=col('au',1)); d.text((16,16),'FILA',font=F,fill=col('hr',0)); d.rectangle([4,4,59,6],fill=col('noite',3)); d.rectangle([4,33,40,35],fill=col('noite',3))
    elif k==1:
        for y in range(40): d.line([(0,y),(63,y)],fill=col('green',1 if (y//5)%2 else 2))
        d.line([(0,39),(63,2)],fill=col('boot',3),width=9); [d.ellipse([x-2,y-2,x+2,y+2],fill=col('crm',3)) for x,y in((40,14),(46,10),(50,17),(36,20),(43,21))]; d.ellipse([18,25,23,30],fill=col('tq',4))
        d.rectangle([0,0,63,4],fill=col('coal',0)); d.rectangle([2,1,8,3],fill=col('tq',3)); d.rectangle([12,1,60,3],fill=col('crm',3)); d.rectangle([48,28,62,38],fill=col('coal',0))
    else: d.rectangle([0,0,63,39],fill=col('crm',0)); d.text((4,16),'DERROTA',font=F,fill=col('crm',4)); d.line([(4,12),(59,12)],fill=col('crm',3)); d.line([(4,28),(59,28)],fill=col('crm',3))
    return a
def cartaz(k):
    """0 e 1 da escola, 2 e 3 do quarto; 32x48"""
    r,l=[('loiro',4),('uni',3),('vio',1),('noite',2)][k]; c=quadro(32,48,r,l)
    if k==0:
        for n,(x,y) in enumerate(((9,14),(22,14),(9,28),(22,28))): c.e(x,y,4.4,4.4,['crm','cob','green','au'][n],.6)
        c.l([(6,40),(26,40)],2,'cal',2)
    elif k==1:
        c.f([(8,30),(16,8),(24,30)],'cob',.4,3,False); c.l([(6,36),(26,36)],1.4,'cal',2); c.l([(6,41),(20,41)],1.4,'cal',2)
    elif k==2:                                             # dragao
        c.f([(6,34),(9,22),(5,14),(13,18),(17,9),(21,18),(28,13),(24,24),(27,35),(17,30)],'crm',.6,5,False); c.px(14,21,'au',4); c.px(20,21,'au',4); c.l([(6,42),(26,42)],2,'au',3)
    else:                                                  # espada na lua
        c.flat(c.ell(16,18,10),'loiro',4); c.f([(14.6,36),(14.6,10),(16,6),(17.4,10),(17.4,36)],'st',1,2,False); c.l([(10,34),(22,34)],2.4,'au',2); c.l([(6,43),(26,43)],2,'tq',3)
    o=c.render(False).convert('RGB'); ImageDraw.Draw(o).rectangle([0,0,31,47],outline=tuple(int(v) for v in R[r][max(0,l-2)])); return o
def reboco(): return img(tex('reboco',2.2+noise(51,2)*.9+noise(52,7)*.6))
def taco():
    """piso de taco em espinha simples, 32x32"""
    yy,xx=np.mgrid[:32,:32]; row=yy//8; X=xx+row%2*8; v=1.7+((X//16*5+row*3)%4)*.35+noise(53,1.4)*.7; v[yy%8==0]=.4; v[X%16==0]=.4; v[yy%8==1]+=.5; return img(tex('taco',v))

# ---------- sons ----------
def grava(p,s,sr=22050):
    with wave.open(p,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(s,-1,1)*32767).astype('<i2').tobytes())
def tombo(p,sr=22050):
    """a madeira range, silencio curto e o baque"""
    rng=np.random.default_rng(4); t=np.arange(int(sr*.45))/sr; r=np.sin(2*np.pi*np.cumsum(190+120*t+30*np.sin(2*np.pi*17*t))/sr); r=np.tanh(3*r)*(np.sin(2*np.pi*13*t)>.1)*.12
    u=np.arange(int(sr*.5))/sr; b=np.sin(2*np.pi*(70*u-30*u*u))*np.exp(-u*9)*.6+nd.gaussian_filter1d(rng.normal(size=u.size),6)*np.exp(-u*16)*1.4
    grava(p,np.concatenate([r,np.zeros(int(sr*.12)),b]))
def derrota(p,sr=22050):
    """quatro notas descendo"""
    q=[]
    for f,d in((392,.16),(330,.16),(262,.16),(196,.6)): t=np.arange(int(sr*d))/sr; q.append(np.tanh(2*np.sin(2*np.pi*f*t))*.2*np.minimum(1,np.minimum(t/.005,(d-t)/.05)))
    grava(p,np.concatenate(q))

def fila(q,vertical=False):
    w,h=q[0].size; b=Image.new(q[0].mode,(w,h*len(q)) if vertical else (w*len(q),h)); [b.paste(p,(0,i*h) if vertical else (i*w,0)) for i,p in enumerate(q)]; return b
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('npcs','retratos','texturas','sons'): os.makedirs(f'{A}/{d}',exist_ok=True)
    for k,n in enumerate(('dorme','celular','fone','aviaozinho')): fila([aluno(k,i) for i in range(3)]).save(f'{A}/npcs/aluno_{n}.png')
    fila([fantasma(i) for i in range(4)]).save(f'{A}/npcs/fantasma.png'); k=2.1; fantasma(0,(96,96),(48-40*k,48-36*k,k)).save(f'{A}/retratos/fantasma.png'); retrato_turma().save(f'{A}/retratos/turma.png')
    fila([lousa(i) for i in range(4)],True).convert('RGB').save(f'{A}/texturas/lousa.png'); lousa(0,True).convert('RGB').save(f'{A}/texturas/lousa_velha.png')
    janela_sala().convert('RGB').save(f'{A}/texturas/janela_sala.png'); fila([janela_quarto(i) for i in(0,1)]).save(f'{A}/texturas/janela_quarto.png'); fila([tela(i) for i in range(3)]).save(f'{A}/texturas/tela.png')
    fila([cartaz(i) for i in range(4)]).save(f'{A}/texturas/cartazes.png'); reboco().convert('RGB').save(f'{A}/texturas/reboco.png'); taco().convert('RGB').save(f'{A}/texturas/taco.png')
    tombo(f'{A}/sons/tombo.wav'); derrota(f'{A}/sons/derrota.wav')
