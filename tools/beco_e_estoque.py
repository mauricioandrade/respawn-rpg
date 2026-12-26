"""Arte dos prologos do Gustavo (beco) e do Serginho (estoque do mercado) e das salas que so eles visitam.
Uso: python3 tools/beco_e_estoque.py [pasta de saida, padrao assets/]"""
import sys
from prologos import *
R.update({'terno':hexs('0b0c18 171a30 262b4c 3b4270 5b66a0'),'papelao':hexs('4a2f1c 7a5030 a87442 cf9c62 ecc78e'),
 'lonaA':hexs('5a1a16 9c2f24 d14a34 ee7a52 ffb48c'),'lonaB':hexs('7a7060 b4a68c dccfb0 f4ead0 fffbea'),
 'refA':hexs('4a0a18 8f1424 cf2636 f25a50 ffb09c'),'refB':hexs('0a2450 123f8a 2468c8 5a9cf0 b8dcff'),
 'aluminio':hexs('4a5068 7a84a0 aab4cc d4dcec ffffff'),'neon':hexs('4a0a3a a01a78 f03cb0 ff8cdc ffe0f8')})
esc=lambda r,l:tuple(int(v) for v in R[r][l])

# ---------- cobradores: 80x96, pe em y=91, virados para a esquerda; 2 quadros ----------
def cobrador(k,i=0,size=(80,96),g=(0,0,1)):
    """0 largo e baixo, 1 comprido e magro; terno, chapeu e uma lanterna na mao"""
    c=S(*size); c.g=g; big=g[2]>1; l,t=((15,17),(9.4,3))[k]; b=i%2; Y=lambda y:y+b*(1 if y<76 else 0); x=41
    P=lambda q:[(x+a,Y(t+d)) for a,d in q]; base=91; quadril=70
    for s in(1,-1): c.limb((x+s*l*.42,quadril-4),(x+s*l*.46,base-4),4.6 if k==0 else 3.4,3.6 if k==0 else 2.8,'terno',-.6 if s>0 else -.2); c.f([(x+s*l*.46-6,base),(x+s*l*.46+3.6,base),(x+s*l*.46+3.4,base-4.6),(x+s*l*.46-2,base-5)],'coal',.6,3,False)
    c.limb((x+l*.86,Y(t+33)),(x+l*1.05,Y(t+52)),4,3.4,'terno',-.6); hand(c,(x+l*1.05,Y(t+55)),'skB',-.4)
    q=c.f([(x-l,Y(t+31)),(x-l*.5,Y(t+26)),(x+l*.5,Y(t+26)),(x+l,Y(t+31)),(x+l*1.02,Y(quadril)),(x-l*1.02,Y(quadril))],'terno',.3,9); c.fold([(x+l*.5,Y(t+36)),(x+l*.6,Y(quadril-2))],-1,q)
    c.flat(c.poly([(x-l*.62,Y(t+26)),(x+l*.12,Y(t+26)),(x-l*.26,Y(t+46))]),'lin',4); c.f([(x-l*.34,Y(t+27)),(x-l*.12,Y(t+27)),(x-l*.1,Y(t+44)),(x-l*.26,Y(t+48)),(x-l*.4,Y(t+44))],'crm',.4,2,False)
    c.l([(x-l*.64,Y(t+27)),(x-l*.28,Y(t+46)),(x-l*.28,Y(quadril))],1.2,'terno',4); c.e(x-l*.2,Y(t+53),1,1,'ouro' if 'ouro' in R else 'au',2)
    r=8.6 if k==0 else 6.6; hy=Y(t+17)
    c.e(x+r*.9,hy+1,1.7,2.4,'skB',-.4); c.f([(x-r,hy-5),(x+r,hy-5),(x+r*.96,hy+5),(x+r*.4,hy+9),(x-r*.7,hy+9),(x-r*1.02,hy+4)],'skB',.3,6)
    c.f([(x-r*1.02,hy+4.4),(x+r*.2,hy+4.4),(x+r*.9,hy+1),(x+r*.96,hy+6),(x+r*.4,hy+9.6),(x-r*.7,hy+9.6)],'coal',.6,3) if k==0 else c.l([(x-r*.9,hy+3.6),(x-r*.1,hy+3.4)],1.5,'coal',1)
    c.l([(x-r*.8,hy+6.2 if k==0 else hy+6),(x-r*.1,hy+6)],1,'skA' if 'skA' in R else 'skB',0)
    for a in(-.72,-.02): c.f([(x+r*a-2.6,hy-2.6),(x+r*a+2.4,hy-2.6),(x+r*a+1.8,hy+.8),(x+r*a-2,hy+.8)],'coal',.2,1,False); c.l([(x+r*a-1.6,hy-1.6),(x+r*a-.4,hy-1.6)],.9,'terno',4)
    c.l([(x-r,hy-2.4),(x+r,hy-2.4)],1,'coal',0)
    c.f([(x-r*.9,hy-6),(x-r*.86,hy-14),(x-r*.1,hy-13),(x+r*.8,hy-14.4),(x+r*.94,hy-6)],'terno',.5,4); c.l([(x-r*.9,hy-7.4),(x+r*.92,hy-7.4)],2.4,'crm',2); c.f([(x-r*1.7,hy-5.6),(x-r*.8,hy-7),(x+r*.9,hy-7),(x+r*1.5,hy-5.6),(x+r*.8,hy-4),(x-r*.8,hy-4)],'terno',.9,2)
    mx,my=x-l*1.15-2,Y(t+45); c.limb((x-l*.84,Y(t+33)),(x-l*1.02,Y(t+44)),4,3.4,'terno',.3); c.limb((x-l*1.02,Y(t+44)),(mx,my),3.2,2.8,'terno',.6)
    c.f([(mx-7,my-3.4),(mx-3,my-2),(mx+4,my-1.6),(mx+4,my+1.8),(mx-3,my+2),(mx-7,my+3.4)],'st',.8,2,False); c.flat(c.ell(mx-7,my,1.2,3),'au',4); hand(c,(mx,my),'skB',.6); return c.out()
def retrato_cobradores():
    """os dois lado a lado, 96x96"""
    b=Image.new('RGBA',(96,96))
    for k,dx,k2 in((1,68,2.1),(0,28,2.0)): b.alpha_composite(cobrador(k,0,(96,96),(dx-41*k2,(40 if k==0 else 32)-(34 if k==0 else 20)*k2,k2)))
    return b

# ---------- texturas ----------
def placa_bar():
    """letreiro de neon do bar, 64x32"""
    a=Image.new('RGB',(64,32),esc('terno',0)); d=ImageDraw.Draw(a); d.fontmode='1'; d.rectangle([1,1,62,30],outline=esc('neon',1)); d.rectangle([3,3,60,28],outline=esc('neon',2)); m=letras('BAR',2)
    q=np.asarray(a).copy(); nd_=nd.binary_dilation(m); cola3(q,nd_,8,9,R['neon'][1]); cola3(q,m,8,9,R['neon'][4]); return Image.fromarray(q)
def letras(t,k=1):
    im=Image.new('1',(len(t)*8,8)); ImageDraw.Draw(im).text((0,0),t,font=F,fill=1); return np.kron(np.asarray(im),np.ones((k,k),bool)).astype(bool)
def cola3(o,m,x,y,cor): o[y:y+m.shape[0],x:x+m.shape[1]][m]=np.array(cor,int)
def papel_cartaz(txt,w,h,r='pal',tom=2):
    """papel pregado na parede com um texto curto por linha"""
    a=Image.new('RGB',(w,h),esc('lonaB',3)); d=ImageDraw.Draw(a); d.fontmode='1'; d.rectangle([0,0,w-1,h-1],outline=esc('lonaB',1)); y=(h-len(txt)*10)//2+1
    for s,cor in txt: d.text(((w-len(s)*8)//2,y),s,font=F,fill=cor); y+=10
    for p in((3,3),(w-4,3)): d.point(p,fill=esc('crm',2))
    return a
def fardo(r):
    """fardo de seis latas embrulhado, uma face de 24x20"""
    a=Image.new('RGB',(24,20),esc(r,0)); d=ImageDraw.Draw(a)
    for k in range(3):
        x=k*8
        for u,l in enumerate((1,2,3,4,3,2,2,1)): d.line([(x+u,2),(x+u,17)],fill=esc(r,l) if l<4 else esc(r,3))
        d.line([(x+1,1),(x+6,1)],fill=esc('aluminio',3)); d.line([(x+1,2),(x+6,2)],fill=esc('aluminio',1)); d.line([(x+1,18),(x+6,18)],fill=esc('aluminio',1))
        d.line([(x+1,12),(x+3,8),(x+6,7)],fill=esc('lin',4)); d.line([(x+1,13),(x+3,9),(x+6,8)],fill=esc('lin',3)); d.point((x+3,4),fill=esc('lin',4))
    d.line([(2,0),(21,0)],fill=esc('aluminio',4)); d.line([(0,5),(23,3)],fill=esc(r,4)); return a
def caixa():
    """papelao com fita, 32x32"""
    v=2.2+noise(61,2)*.35; v[:,13:19]=3.6; v[:,13]=v[:,18]=2.9; v[0:2]=1; v[30:]=.6; v[:,0:1]=1; v[:,31:]=.8; a=img(tex('papelao',v)).convert('RGB'); d=ImageDraw.Draw(a)
    d.line([(4,26),(4,21),(2,23)],fill=esc('papelao',0)); d.line([(4,21),(6,23)],fill=esc('papelao',0)); d.line([(8,26),(8,21),(10,23)],fill=esc('papelao',0)); d.rectangle([22,20,28,27],fill=esc('lin',4)); d.line([(23,22),(27,22)],fill=esc('terno',1)); d.line([(23,24),(26,24)],fill=esc('terno',1)); return a
def prateleira():
    """gondola de mercado cheia, 96x80; cada fileira com um produto"""
    g=np.random.default_rng(9); a=Image.new('RGB',(96,80),esc('terno',0)); d=ImageDraw.Draw(a); cores=[('refA',2),('loiro',3),('refB',2),('green',2),('lonaA',3),('vio',2),('cob',3)]
    for n in range(4):
        y=20*n; x=1
        while x<88:
            r,l=cores[int(g.integers(len(cores)))]; w=int(g.integers(5,11)); h=int(g.integers(10,15)); rep=int(g.integers(1,4))
            for _ in range(rep):
                if x+w>94: break
                if g.random()>.06: d.rectangle([x,y+17-h,x+w-1,y+16],fill=esc(r,l)); d.line([(x,y+17-h),(x+w-2,y+17-h)],fill=esc(r,min(4,l+1))); d.line([(x+w-1,y+18-h),(x+w-1,y+16)],fill=esc(r,l-1)); d.rectangle([x+1,y+20-h,x+w-3,y+22-h],fill=esc('lin',4))
                x+=w+1
        d.rectangle([0,y+17,95,y+19],fill=esc('aluminio',2)); d.line([(0,y+17),(95,y+17)],fill=esc('aluminio',4))
        for q in range(5,92,22): d.rectangle([q,y+17,q+8,y+19],fill=esc('au',4))
    return a
def lona():
    """toldo listrado, 32x32"""
    v=2.6+noise(62,2)*.4; a=np.asarray(img(tex('lonaA',v)).convert('RGB')).copy(); b=np.asarray(img(tex('lonaB',v)).convert('RGB')); m=(np.arange(32)//8)%2==1; a[:,m]=b[:,m]; return Image.fromarray(a)
def tabua():
    """parede de tabuas gastas, 32x32"""
    yy,xx=np.mgrid[:32,:32]; v=1.9+noise(63,1.2)*.5+((xx//8)*7%3)*.35+np.sin(yy*.5+(xx//8)*2)*.14; v[:,::8]=.3; v[:,1::8]+=.5; return img(tex('taco',v))
def palha():
    """fardo de feno, 32x32"""
    g=np.random.default_rng(64); v=2+noise(65,1.5)*.6
    for _ in range(150): x,y,l=int(g.integers(32)),int(g.integers(32)),int(g.integers(3,8)); s=g.choice([-1,0,1]); [v.__setitem__(((y+int(s*k*.4))%32,(x+k)%32),g.choice([1.2,3,3.7])) for k in range(l)]
    v[8:10]=.9; v[23:25]=.9; return img(tex('loiro',v))
def alvo_velho():
    """alvo de palha, 48x48, com fundo transparente"""
    a=Image.new('RGBA',(48,48)); d=ImageDraw.Draw(a)
    for r,(q,l) in zip((23,18,13,8,3),(('lonaB',3),('refA',2),('lonaB',4),('refA',2),('au',4))): d.ellipse([24-r,24-r,23+r,23+r],fill=(*esc(q,l),255))
    d.arc([1,1,46,46],20,150,fill=(*esc('lonaB',1),255),width=2); return a
def flecha_cravada():
    """flecha espetada, vista de lado, 20x9"""
    c=S(20,9); c.l([(1,4.5),(14,4.5)],1.4,'wood',4); c.f([(12,1.4),(18,1),(19.4,4.5),(18,8),(12,7.6),(14,4.5)],'crm',.6,3,False); return c.out()
def espantalho():
    """espantalho de chapeu, 64x96, com o pe embaixo"""
    c=S(64,96); c.l([(32,95),(32,40)],3.6,'wood',2); c.l([(8,48),(56,46)],3,'wood',3)
    q=c.f([(18,44),(46,43),(48,72),(42,76),(37,72),(31,77),(25,73),(17,75)],'refB',-.3,8); c.f([(36,56),(43,55),(43,63),(36,63)],'lonaA',.6,2,False)
    for x,s in((10,-1),(54,1)): c.f([(x-3*s,43),(x+6*s,42),(x+7*s,52),(x-2*s,54)],'refB',0,3); [c.l([(x+4*s,48+k*2),(x+10*s,46+k*3)],1,'loiro',3) for k in range(4)]
    for k in range(7): c.l([(22+k*4,74),(21+k*4,81)],1,'loiro',2+k%2)
    c.e(32,30,10,11,'lonaB',.2,7); [c.l([(x-2,29-k*2),(x+2,29+k*2)],1.3,'coal',0) for x in(28,36) for k in(-1,1)]; c.l([(26,36),(30,38),(35,37),(38,38)],1.1,'coal',0)
    c.f([(12,22),(24,18),(27,6),(38,5),(41,18),(53,21),(32,25)],'loiro',-.2,6); c.l([(24,17),(41,17)],2.2,'refA',2); return c.out()
def carrinho():
    """carrinho de mercado abandonado, 80x64"""
    c=S(80,64); m='st'
    for x in(26,58): c.e(x,58,4.4,4.4,'coal',.8); c.e(x,58,1.4,1.4,m,1.4)
    c.l([(12,8),(20,10),(28,50),(64,50)],2.4,m,3); c.l([(4,8),(13,8)],3.6,'refA',3)
    for k in range(8): c.l([(24+k*6.4,18-k*.6),(28+k*4.9,40)],1,m,2)
    for y in(18,25,32,40): t=(y-18)/22; c.l([(22+t*5.4,y),(72-t*9,y-3.6*(1-t))],1.4,m,4 if y==18 else 3)
    return c.out()

# ---------- sons ----------
def ricochete(p,sr=22050):
    """a pedra bate no metal e assobia"""
    t=np.arange(int(sr*.5))/sr; s=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((2350,.28,16),(3720,.16,22),(5230,.08,30))); f=2600-2900*t; grava(p,s+.12*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*7)*np.minimum(1,t/.03))
def desaba(p,sr=22050):
    """latas caindo umas por cima das outras"""
    g=np.random.default_rng(7); s=np.zeros(int(sr*1.7))
    for k in range(34):
        a=int(sr*(.02+1.05*(k/34)**1.3)); n=int(sr*.22); t=np.arange(n)/sr; f=g.uniform(480,1500); q=(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*g.uniform(22,40))*.1+nd.gaussian_filter1d(g.normal(size=n),3)*np.exp(-t*30)*.22; s[a:a+n]+=q[:s.size-a]*g.uniform(.5,1)
    grava(p,np.tanh(s*1.6)*.7)
def lata_rolando(p,sr=22050):
    """uma lata so, rolando devagar ate parar"""
    d=2.6; t=np.arange(int(sr*d))/sr; v=np.clip(1-t/d,0,1); fase=np.cumsum(2+9*v)/sr; bate=np.clip(np.sin(2*np.pi*fase),0,1)**6; g=np.random.default_rng(8); r=nd.gaussian_filter1d(g.normal(size=t.size),4)
    grava(p,(r*.5*(.25+bate)+np.sin(2*np.pi*930*t)*bate*.09+np.sin(2*np.pi*1710*t)*bate*.05)*v**.6*.8)

if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('npcs','retratos','texturas','sons'): os.makedirs(f'{A}/{d}',exist_ok=True)
    for k,n in enumerate(('largo','comprido')): fila([cobrador(k,i) for i in(0,1)]).save(f'{A}/npcs/cobrador_{n}.png')
    retrato_cobradores().save(f'{A}/retratos/cobradores.png')
    deve,preco=esc('refA',1),esc('terno',1)
    T=dict(placa_bar=placa_bar(),cartaz_fiado=papel_cartaz([('FIADO',deve),('SO',preco),('AMANHA',preco)],56,40),cartaz_procura=papel_cartaz([('DEVE',deve),('????',preco),('E MUITO',deve)],64,40),precos=papel_cartaz([('TOMATE 3',preco),('ALHO 5',preco),('NADA 0',deve)],72,40),
     fardo_vermelho=fardo('refA'),fardo_azul=fardo('refB'),caixa=caixa(),prateleira=prateleira(),lona=lona(),tabua=tabua().convert('RGB'),palha=palha().convert('RGB'),alvo_velho=alvo_velho(),flecha_cravada=flecha_cravada(),espantalho=espantalho(),carrinho=carrinho())
    for n,q in T.items(): q.save(f'{A}/texturas/{n}.png')
    ricochete(f'{A}/sons/ricochete.wav'); desaba(f'{A}/sons/desaba.wav'); lata_rolando(f'{A}/sons/lata_rolando.wav')
