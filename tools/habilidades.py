"""Icones de 24x24 das habilidades sem no proprio na arvore e simbolos de 9x9 dos golpes dos inimigos.
Uso: python3 tools/habilidades.py [pasta de assets]"""
from arvore import *
def xis(o,cx,cy,s,w=2.4,c='vme'):
    pinta(o,L([(cx-s,cy-s),(cx+s,cy+s)],w)|L([(cx+s,cy-s),(cx-s,cy+s)],w),c,2)
def sobe(o,x,y,cx,cy,c='verde',k=1.0):
    X,Y=(x-cx)/k,(y-cy)/k; m=quad(X,Y-2,1.3,3.4)|((np.abs(X)<Y+5.4)&(Y<-.6)&(np.abs(X)<4.4)); pinta(o,m,c,2); pinta(o,m&(X<0),c,3)
def certo(o,p,c='verde',w=2.4):
    pinta(o,L(p,w+1.4),c,1); pinta(o,L(p,w),c,3)
def brilho(o,x,y,cx,cy,s=2.6,c='pap'):
    pinta(o,(np.abs(x-cx)+np.abs(y-cy)*2.6<s)|(np.abs(x-cx)*2.6+np.abs(y-cy)<s),c,4)
# Anderson
def atolamento():
    o,x,y=I(); m=quad(x,y-3,10.4,5); pinta(o,m,'coal',3); pinta(o,m&(y<0),'coal',4); pinta(o,quad(x,y-1,7.6,1),'coal',0)
    z=(np.abs(x-np.sin(y*1.5)*1.6)<5.6)&(y>-11)&(y<-.6); pinta(o,z,'pap',3); pinta(o,z&(np.sin(y*1.5)>.2),'pap',1); pinta(o,quad(x-7,y-5,1.4,1.1),'vme',3); return o
def coquetel_cmyk():
    o,x,y=I(); s=np.abs(x); copo=(s<9.6-(y+9)*.95)&(y>-9)&(y<1); pinta(o,copo,'aco',4)
    for t,c in((-6.4,'ciano'),(-4,'vme'),(-1.6,'ouro')): pinta(o,(s<8-(y+9)*.95)&(np.abs(y-t)<1.25),c,3)
    pinta(o,quad(x,y-4.6,1,4.6)|quad(x,y-9.6,5.4,1),'aco',3); pinta(o,L([(15,6),(20,1)],1.6),'verde',3); return o
def formula_azul():
    o,x,y=I(); frasco(o,x,y,'azu',0,1); brilho(o,x,y,-2.4,3.4,2.4); return o
def limpar_cabecote():
    o,x,y=I(); a,b=gira(x,y,-45); pinta(o,quad(a-5.6,b,5.6,1.4),'crv',3); pinta(o,quad(a+.6,b,1.4,4),'aco',3); m=quad(a+5,b,4.2,4); pinta(o,m,'azu',3); pinta(o,m&(np.abs(b)%2.6<.8),'azu',2); [brilho(o,x,y,*p) for p in((-7,-6,3.4),(6,8,3))]; return o
def modo_rascunho():
    o,x,y=I(); a,b=gira(x,y,-6,-2,0); m=quad(a,b,7.4,9.8); pinta(o,m,'pap',1); pinta(o,m&(np.abs(a)<6.2)&(np.abs(b)<8.6),'pap',2); [pinta(o,quad(a,b-t,5,.6)&(np.floor(a)%3!=0),'coal',3) for t in(-6,-3,0,3)]
    a,b=gira(x,y,-55,5,3); c=quad(a,b,7.6,1.8); pinta(o,c,'ouro',2); pinta(o,c&(b<0),'ouro',3); pinta(o,(a<-7)&(a>-11)&(np.abs(b)<(a+11)*.5),'coal',1); return o
# Binga e Daniel
def atacar():
    o,x,y=I(); u=np.arctan2(y+4,x-4); d=np.hypot(x-4,y+4); m=d<6+np.cos(u*8)*2.6; pinta(o,m,'lrj',2); pinta(o,d<4+np.cos(u*8)*1.8,'ouro',4)
    pinta(o,L([(3,21),(14,10)],3.4),'crv',2); pinta(o,L([(3,20),(14,9)],1.3),'crv',4); pinta(o,el(x,y,2.6,-2.6,2.7,2.7),'rxo',3); return o
def completa_ai():
    o,x,y=I(); m=el(x,y,0,1,10.6,10.6)&(y<6); pinta(o,m,'coal',2); pinta(o,el(x,y,0,1,8.8,8.8)&(y<4.6),'pap',4); [pinta(o,L(p,1.5),c,2) for p,c in(([(5,12),(8,13)],'vme'),([(12,5),(12,8)],'coal'),([(19,12),(16,13)],'verde'))]
    pinta(o,L([(12,15),(18,9)],2),'vme',2); pinta(o,el(x,y,0,3.4,2,2),'coal',1); gota(o,x,y,0,8,2.6); return o
def ducha_gratis():
    o,x,y=I(); pinta(o,L([(3,2),(12,2),(12,7)],2),'aco',2); m=el(x,y,0,-2,8.6,4.4)&(y<-1); pinta(o,m,'aco',2); pinta(o,m&(x<-1),'aco',4); pinta(o,quad(x,y+.6,8.6,.9),'aco',1)
    [gota(o,x,y,cx,cy,1.5) for cx,cy in((-7,4),(-2.4,5),(2.4,4),(7,5),(-5,10),(0,10),(5,10))]; return o
def maco_inteiro():
    o,x,y=I()
    for t,h in((-4,-9),(-.6,-10.6),(2.8,-8)): pinta(o,quad(x-t,y-h-4,1.5,5),'pap',3); pinta(o,quad(x-t,y-h+.4,1.5,1.2),'lrj',3)
    m=quad(x,y-4,7,7); pinta(o,m,'vme',2); pinta(o,m&(x<-3),'vme',3); pinta(o,m&(y<-1),'pap',4); pinta(o,quad(x,y-5.4,4,2),'ouro',3); return o
def vazamento():
    o,x,y=I(); m=quad(x,y+5,11,3.2); pinta(o,m,'aco',2); pinta(o,m&(y<-6),'aco',4); [pinta(o,quad(x-t,y+5,1.5,4.2),'aco',3) for t in(-8.6,8.6)]; pinta(o,L([(11,4),(13,7),(11,9)],1.6),'coal',0)
    pinta(o,L([(12,9),(12,16)],2.4),'azu',3); pinta(o,el(x,y,0,8,9.4,2.6),'azu',2); pinta(o,el(x,y,-1,7.6,6,1.4),'azu',4); [gota(o,x,y,cx,3,1.3) for cx in(-5,5)]; return o
def conta_smurf():
    o,x,y=I(); s=np.abs(x); m=((s<9.6)&(y>-8)&(y<1))|((y>=1)&(el(x,y,0,1,9.6,9.4))); pinta(o,m,'azu',2); pinta(o,m&(x<1),'azu',3); pinta(o,quad(x,y+7,9.6,1.2),'azu',4)
    [pinta(o,el(x,y,t,-2,2.6,1.7),'coal',0) for t in(-4.2,4.2)]; pinta(o,L([(7,15),(10,17),(14,17),(17,15)],1.6),'coal',0); return o
def espirito_bugado():
    o,x,y=I(); fantasma(o,x,y,0,0,1.25)
    for r in(6,7,14,15): o[r]=np.roll(o[r],3 if r<10 else -3,axis=0)
    [pinta(o,quad(x-a_,y-b_,2,.6),c,3) for a_,b_,c in((9,-5,'vme'),(-9,3,'ciano'),(8,7,'verde'))]; return o
def incorporar():
    o,x,y=I(); b=el(x,y,0,11,9.6,8)|el(x,y,0,-1,4.8,5.4); pinta(o,b,'coal',3); pinta(o,b&(x<0),'coal',4); fantasma(o,x,y,0,1.4,.62); [pinta(o,L(p,1.5),'esp',3) for p in([(3,12),(3,6),(6,3)],[(21,12),(21,6),(18,3)])]; return o
def raid():
    o,x,y=I(); [fantasma(o,x,y,cx,cy,.6,r) for cx,cy,r in((-6.4,-4.6,'rxo'),(6.4,-4.6,'verde'),(-6.4,6,'esp'),(6.4,6,'vme'))]; raio(o,((14,2),(9,12),(14,12),(10,21)),1.8); return o
# Dodo
def expulso_de_sala():
    o,x,y=I(); m=quad(x+3.6,y,7,10.6); pinta(o,m,'crv',1); d=quad(x+3.6,y+.6,5.4,9.6); pinta(o,d,'coal',0); f=(x>-9)&(x<-3)&(np.abs(y+.4)<9.4+(x+3)*-.2); pinta(o,f,'crv',3); pinta(o,el(x,y,-4.6,1,.9,.9),'ouro',4)
    seta_=quad(x-4.4,y-1,4.4,1.5)|((x>5.4)&(x<11.4)&(np.abs(y-1)<11.4-x)); pinta(o,seta_,'vme',3); return o
def professor_titular():
    o,x,y=I(); m=quad(x,y-3.4,5.8,3.8); pinta(o,m,'coal',1); t=np.abs(x)*.5+np.abs(y+3)<5.8; pinta(o,t,'coal',2); pinta(o,t&(y<-3),'coal',4); pinta(o,L([(12,9),(20,11),(20,17)],1.3),'ouro',3); pinta(o,quad(x-8,y-7,1.4,2),'ouro',2); return o
def recuperacao():
    o,x,y=I(); folha_de_prova(o,x,y,-8,-2); coracaozao(o,x,y,'verde',.72,4.4,4.6); return o
# Gustavo
def calote_geral():
    o,x,y=I(); [flecha(o,x,y,g,dx,dy,.86) for g,dx,dy in((-28,0,-6),(0,1,0),(28,0,6))]; return o
def flecha_perdida():
    o,x,y=I(); p=[(2,20),(8,6),(13,17),(17,8)]; pinta(o,L(p,2.4),'crv',2); pinta(o,L(p,1),'crv',4); a,b=gira(x,y,-62,6.6,-6); pinta(o,(a>-3)&(a<4.4)&(np.abs(b)<(4.4-a)*.6),'aco',4); [brilho(o,x,y,*q,3.4,'ouro') for q in((-4,-7.6),(1,6.8))]; return o
def nome_limpo():
    o,x,y=I(); papel(o,x,y,0,-2,0,1); certo(o,[(11,16),(14,20),(21,10)]); brilho(o,x,y,8,-8,3.2,'ouro'); return o
def o_fiador_fugiu():
    o,x,y=I(); m=((x>-4)&(x<3)&(y>-9)&(y<4))|((x>-4)&(x<10)&(y>1)&(y<7)&(x<10-(5-y)*.8)); pinta(o,m,'crv',2); pinta(o,m&(x<0),'crv',3); pinta(o,quad(x-.4,y+8,4.2,1.4),'crv',4); pinta(o,quad(x-3,y-8,7.4,1.2),'coal',1); [pinta(o,L(p,1.5),'pap',3) for p in([(1,8),(6,8)],[(0,13),(5,13)],[(2,18),(6,18)])]; return o
# Mauricio
def divida_ativa():
    o,x,y=I(); [moeda(o,x,y,cx,cy,4.2) for cx,cy in((-6,7),(-1,3.4),(-6,-.4))]; sobe(o,x,y,6.4,-1,'vme',1.4); return o
def martelada():
    o,x,y=I(); martelo(o,x,y,1,-1); pinta(o,quad(x-3,y-9.4,7.4,1.5),'crv',1); return o
def pena_perpetua():
    o,x,y=I(); t=np.linspace(0,2*math.pi,40); p=[(11.5+9*math.sin(a),11.5+5.6*math.sin(2*a)) for a in t]
    pinta(o,L(p,4.4),'ouro',1); pinta(o,L(p,3),'ouro',2); pinta(o,L(p,1.3),'ouro',4); return o
def prisao_preventiva():
    o,x,y=I(); pinta(o,quad(x,y,9,9),'coal',1); pinta(o,el(x,y,0,8,6,6)&(y<9),'lrj',2); pinta(o,el(x,y,0,-1.6,3.8,4.2),'pel',3); pinta(o,el(x,y,0,-4.4,3.9,2),'cbl',1)
    [pinta(o,quad(x-t,y,1,10),'aco',3) for t in(-7.5,-2.5,2.5,7.5)]; [pinta(o,quad(x,y-t,10.4,1.3),'aco',2) for t in(-9,9)]; return o
def recurso_negado():
    o,x,y=I(); papel(o,x,y,-6); m=el(x,y,2,3,7,7); pinta(o,m,'vme',2); pinta(o,el(x,y,2,3,5.4,5.4),'pap',4); xis(o,14,15,3); return o
def transito_em_julgado():
    o,x,y=I(); a=el(x,y,0,-3,6.4,7.4)&~el(x,y,0,-3,3.8,4.8)&(y<0); pinta(o,a,'aco',3); m=quad(x,y-4,8.4,6.4); pinta(o,m,'ouro',2); pinta(o,m&(x<-1),'ouro',3); pinta(o,el(x,y,0,2.4,1.8,1.8)|quad(x,y-6,.9,2.6),'coal',0); return o
# Pedro
def ate_a_falha():
    o,x,y=I(); pinta(o,quad(x,y+5,10.8,1.1),'aco',3)
    for s in(-1,1): m=quad(x-s*7.4,y+5,2,6); pinta(o,m,'coal',2); pinta(o,m&(y<-8),'coal',4); pinta(o,quad(x-s*10.4,y+5,1,3.6),'vme',2)
    carta(o,x,y,'vme',0,0,4,.8); [gota(o,x,y,cx,8,1.7) for cx in(-8,8)]; return o
def baralho_viciado():
    o,x,y=I(); [carta(o,x,y,'vme',g,dx,dy,.84) for g,dx,dy in((-22,-5.4,1),(22,5.4,1),(0,0,-1))]; return o
def carta_na_manga():
    o,x,y=I(); carta(o,x,y,'ouro',14,3,-4,.86); a,b=gira(x,y,14,0,6); m=quad(a,b,7.4,5.6); pinta(o,m,'azu',2); pinta(o,m&(a<-2),'azu',3); pinta(o,quad(a,b+4.4,7.8,1.5),'pap',3); return o
def drop_set():
    o,x,y=I(); carta(o,x,y,'vme',0,-6,-2,.92); carta(o,x,y,'lrj',0,2.6,2,.66); carta(o,x,y,'ouro',0,8.4,5,.44); return o
def jogar_carta():
    o,x,y=I(); carta(o,x,y,'azu',28,4,-1,.98); [pinta(o,L(p,1.6),'pap',k) for p,k in(([(1,8),(7,7)],3),([(0,13),(6,12)],4),([(2,19),(8,17)],3))]; return o
def treino_completo():
    o,x,y=I(); carta(o,x,y,'verde',0,0,-1,1); pinta(o,quad(x,y-6,10.6,1.1),'aco',3); [pinta(o,quad(x-s*8,y-6,1.7,4.6),'coal',k) for s in(-1,1) for k in(2,)]; [pinta(o,quad(x-s*8,y-9,1.7,1.2),'coal',4) for s in(-1,1)]; return o
# Rael
def coracao_partido():
    o,x,y=I(); coracaozao(o,x,y,'vme',1.16); r=L([(13,3),(10,9),(14,13),(11,22)],2.2); o[r]=0; return o
def deu_match():
    o,x,y=I(); coracaozao(o,x,y,'rxo',.72,4.6,-3.6); coracaozao(o,x,y,'vme',.84,-3.4,2.6); return o
def serra_quente():
    o,x,y=I(); [chama(o,x,y,*p) for p in((-6,0,1.0),(5,-1,1.1),(0,-3,1.0))]; lamina(o,x,y,0,4,6.6); return o
def serrada():
    o,x,y=I(); lamina(o,x,y,-1,-1,9); [pinta(o,L(p,1.5),'ouro',4) for p in([(19,17),(22,20)],[(15,20),(16,23)],[(21,13),(23,14)])]; return o
# Serginho
def black_friday():
    o,x,y=I(); a,b=gira(x,y,-20); m=(np.abs(b)<6.4)&(a>-10)&(a<10)&(np.abs(b)<a+15); pinta(o,m,'coal',1); pinta(o,m&(b<-4.8),'coal',3); pinta(o,el(a,b,-7.4,0,1.4,1.4),'pap',4)
    pinta(o,(np.abs((a-2.4)+b*.7)<.9)&(np.abs(b)<4),'ouro',4); [pinta(o,el(a,b,cx,cy,1.6,1.6),'ouro',3) for cx,cy in((-1.4,-2.2),(6.2,2.2))]; return o
def estiletada():
    o,x,y=I(); a,b=gira(x,y,-45); m=quad(a+4,b,6.6,2.6); pinta(o,m,'lrj',2); pinta(o,m&(b<-.6),'lrj',3); pinta(o,quad(a+4,b,3.4,.7),'coal',1); l=(a>2.4)&(a<10+b)&(np.abs(b)<1.9); pinta(o,l,'aco',3); pinta(o,l&(b<0),'aco',4); [pinta(o,L(p,1.4),'vme',3) for p in([(13,21),(21,13)],[(17,22),(22,17)])]; return o
def fim_de_expediente():
    o,x,y=I(); m=el(x,y,-1,0,10,10)&~el(x,y,4,-3,8.6,8.6); pinta(o,m,'ouro',2); pinta(o,m&(x<-6),'ouro',3); m=el(x,y,4,3,6.4,6.4); pinta(o,m,'coal',2); pinta(o,el(x,y,4,3,5,5),'pap',4); pinta(o,L([(16,11),(16,15),(19,15)],1.4),'vme',2); return o
def lote_vencido():
    o,x,y=I(); [lata(o,x,y,cx,cy,'verde',k) for cx,cy,k in((-5.6,3,1),(5.6,3,1))]; pinta(o,el(x,y,0,-6,4.4,3.8)|quad(x,y+2.6,2.4,1.8),'pap',4); [pinta(o,el(x,y,t,-6,1.2,1.3),'coal',0) for t in(-1.8,1.8)]; return o
def queima_de_estoque():
    o,x,y=I(); [chama(o,x,y,*p) for p in((-6,2,1.0),(6,2,1.0),(0,-1,1.15))]; lata(o,x,y,0,5,'vme',.98); return o
HABILIDADES=(atolamento,coquetel_cmyk,formula_azul,limpar_cabecote,modo_rascunho,atacar,completa_ai,ducha_gratis,maco_inteiro,vazamento,conta_smurf,espirito_bugado,incorporar,raid,expulso_de_sala,professor_titular,recuperacao,calote_geral,flecha_perdida,nome_limpo,o_fiador_fugiu,divida_ativa,martelada,pena_perpetua,prisao_preventiva,recurso_negado,transito_em_julgado,ate_a_falha,baralho_viciado,carta_na_manga,drop_set,jogar_carta,treino_completo,coracao_partido,deu_match,serra_quente,serrada,black_friday,estiletada,fim_de_expediente,lote_vencido,queima_de_estoque)
# Na ordem de EnemyMoveData.Kind: golpe, forte, magia, praga, apoio.
GOLPES=(('.......aa','......aba','.....aba.','.d..aba..','.ddaba...','..dda....','..cddd...','.cc..dd..','cc.......'),
    ('....e....','e...e...e','.e.fff.e.','..fgggf..','eefgggfee','..fgggf..','.e.fff.e.','e...e...e','....e....'),
    ('....h....','....h....','...hih...','..hiiih..','hhiiiiihh','..hiiih..','...hih...','....h....','....h....'),
    ('..jjjjj..','.jkkkkkj.','.k..k..k.','.k..k..k.','.kkk.kkk.','..kkkkk..','..k.k.k..','..j.j.j..','.........'),
    ('...lll...','...lml...','...lml...','llllmllll','lmmmmmmml','llllmllll','...lml...','...lml...','...lll...'))
CORES=dict(a=('aco',4),b=('aco',3),c=('crv',2),d=('ouro',3),e=('lrj',3),f=('vme',3),g=('ouro',4),h=('rxo',3),i=('pap',4),j=('verde',2),k=('verde',3),l=('verde',2),m=('pap',4))
def golpes():
    o,_,_=novo(9*len(GOLPES),9)
    for i,g in enumerate(GOLPES):
        for r,l in enumerate(g):
            for c,t in enumerate(l):
                if t!='.': o[r,i*9+c]=(*R[CORES[t][0]][CORES[t][1]][:3],255)
    return o
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(f'{saida}/habilidades',exist_ok=True)
    for f in HABILIDADES: folha([borda(f(),R['coal'][0])]).save(f'{saida}/habilidades/{f.__name__}.png')
    folha([golpes()]).save(f'{saida}/habilidades/golpes.png')
