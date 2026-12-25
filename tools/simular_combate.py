"""Simula o chefe da regiao 1 com cada heroi e modo. Uso: python3 tools/simular_combate.py
Politica: jogador razoavel que erra (acao aleatoria) em ERRO das acoes."""
import random
ERRO=.25; N=4000
MODOS={'História':(.85,.75),'Aventura':(1,1),'Isekai Raiz':(1.05,1.12)}   # (vida, dano) do inimigo
HEROIS={'Dodo':dict(vida=110,mp=20,atk=24,df=24),'Binga':dict(vida=96,mp=60,atk=36,df=14),'Daniel':dict(vida=106,mp=52,atk=27,df=17)}
CHEFE=dict(vida=240,atk=30,df=18,poder=36)   # Javali de Musgo; a cada 3 turnos anuncia uma Investida (x2)
def dano(p,a,d,r): return max(1,p*a/(a+d)*r.uniform(.95,1.05))
def luta(nome,modo,r):
    h=HEROIS[nome]; mv,md=MODOS[modo]; hp,mp=h['vida'],h['mp']; E=CHEFE['vida']*mv; poc=3; molhado=False; aut=0; esp=[]; tilt=0; perde=False
    for t in range(1,41):
        forte=t%3==0; defe=False; bate=lambda p:dano(p,h['atk'],CHEFE['df'],r)
        for _ in range(0 if perde else 2):
            op=['atacar','defender']+(['pocao'] if poc else [])
            if nome=='Binga': op+=['jato','folego']+(['faisca'] if mp>=8 else [])
            if nome=='Dodo': op+=['reprovado'] if aut>=3 else []
            if nome=='Daniel': op+=['respira']+(['invocar'] if mp>=8 and len(esp)<2 else [])
            if r.random()<ERRO: a=r.choice(op)
            elif hp<h['vida']*.42 and poc: a='pocao'
            elif forte and not defe: a='defender'
            elif nome=='Binga': a='faisca' if molhado and mp>=8 else 'folego' if mp<8 else 'jato'
            elif nome=='Dodo': a='reprovado' if aut>=3 else 'atacar'
            else: a='respira' if tilt>=75 or mp<8 and len(esp)<2 else 'invocar' if len(esp)<2 else 'atacar'
            if a=='atacar': E-=bate(18); aut=min(5,aut+1)
            elif a=='defender': defe=True
            elif a=='pocao': hp=min(h['vida'],hp+h['vida']*.4); poc-=1
            elif a=='jato': E-=bate(16); molhado=True
            elif a=='faisca': mp-=8; E-=bate(32)*(2 if molhado else 1); molhado=False
            elif a=='folego': mp=min(h['mp'],mp+24)
            elif a=='reprovado': aut-=3; E-=bate(44+30*(1-max(E,0)/(CHEFE['vida']*mv)))
            elif a=='invocar': mp-=8; esp.append(3)
            elif a=='respira': tilt=0; mp=min(h['mp'],mp+20)
        perde=False
        for _ in esp: E-=bate(12*(1+tilt/150))
        esp=[x-1 for x in esp if x>1]
        if E<=0: return True,t
        d=dano(CHEFE['poder']*(2 if forte else 1),CHEFE['atk'],h['df'],r)*md*(.45 if defe else 1)*(1-.12*len(esp)); hp-=d
        if defe: aut=min(5,aut+1)
        if nome=='Daniel':   # o Tilt e so dele
            tilt+=16
            if tilt>=100: perde=True; tilt=40
        if hp<=0: return False,t
    return False,40
if __name__=='__main__':
    r=random.Random(1); print(f"{'':8}"+''.join(f'{m:>22}' for m in MODOS))
    for h in HEROIS:
        o=''
        for m in MODOS:
            x=[luta(h,m,r) for _ in range(N)]; v=[t for ok,t in x if ok]; o+=f"{100*len(v)/N:10.0f}% {sum(v)/max(1,len(v)):4.1f} turnos"
        print(f'{h:8}{o}')
