"""Quadradinhos do livro de criaturas: a cabeça de cada inimigo, pela metade do tamanho.

Uso: python3 bestiario.py [pasta de saída, padrão ../assets]
"""
import sys
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
LADO = 56
LONGA = 12

# Página: (folha em assets/inimigos, centro da cabeça no desenho parado, já sem as bordas vazias).
CABECAS = {
    "gosma_de_musgo": ("inimigos/lodo_devorador.png", (95, 45)),
    "corvo_ladrao": ("inimigos/corvo_carniceiro.png", (92, 48)),
    "lobo_cinzento": ("inimigos/lobo_cinzento.png", (72, 28)),
    "lobo_alfa": ("inimigos/lobo_alfa.png", (78, 30)),
    "minotauro_perdido": ("inimigos/minotauro_perdido.png", (97, 45)),
    "hidra_do_lago": ("inimigos/hidra_do_lago.png", (150, 50)),
    "javali_de_musgo": ("inimigos/javali_flagelo.png", (125, 58)),
    "pedregulho_aposentado": ("inimigos/pedregulho_aposentado.png", (82, 58)),
    "dragao_da_reserva": ("inimigos/dragao_da_reserva.png", (138, 38)),
    "repetente": ("inimigos/condenado_da_ultima_fila.png", (86, 30)),
    "inspetor_de_osso": ("inimigos/inspetor_de_osso.png", (50, 28)),
    "mumia_da_enfermaria": ("inimigos/mumia_da_enfermaria.png", (65, 35)),
    "carnical_da_cantina": ("inimigos/carnical_da_cantina.png", (78, 48)),
    "fiscal_de_prova": ("inimigos/olho_do_exame.png", (122, 85)),
    "apostila_faminta": ("inimigos/apostila_faminta.png", (90, 80)),
    "diretora_espectral": ("inimigos/diretora_espectral.png", (78, 42)),
    "minhoca_de_graxa": ("inimigos/minhoca_de_graxa.png", (98, 45)),
    "besouro_de_betume": ("inimigos/besouro_de_betume.png", (112, 50)),
    "diabrete_da_brasa": ("inimigos/diabrete_da_brasa.png", (88, 32)),
    "boi_de_carga": ("inimigos/boi_de_carga.png", (100, 48)),
    "escaravelho_blindado": ("inimigos/escaravelho_blindado.png", (125, 72)),
    "calango_turbinado": ("inimigos/calango_turbinado.png", (178, 28)),
    "borra_do_tanque": ("inimigos/borra_do_tanque.png", (100, 90)),
    "verme_da_refinaria": ("inimigos/verme_da_refinaria.png", (138, 75)),
    "alma_na_fila": ("inimigos/alma_na_fila.png", (53, 35)),
    "vela_penada": ("inimigos/vela_penada.png", (55, 60)),
    "guarda_da_cripta": ("inimigos/guarda_da_cripta.png", (88, 45)),
    "escrivao_de_chifre": ("inimigos/escrivao_de_chifre.png", (88, 50)),
    "carcereiro_das_almas": ("inimigos/carcereiro_das_almas.png", (80, 45)),
    "despachante_do_alem": ("inimigos/despachante_do_alem.png", (88, 45)),
    "ladrao_de_lembrancas": ("inimigos/ladrao_de_lembrancas.png", (92, 75)),
    "rival": ("inimigos/rival_binga.png", (25, 28)),
    "estagiario_do_inferno": ("inimigos/estagiario_do_inferno.png", (65, 50)),
    "caveira_de_plantao": ("inimigos/caveira_de_plantao.png", (52, 45)),
    "cobrador_de_metas": ("inimigos/cobrador_de_metas.png", (82, 55)),
    "minotauro_da_seguranca": ("inimigos/minotauro_da_seguranca.png", (90, 45)),
    "gerente_de_garras": ("inimigos/gerente_de_garras.png", (122, 45)),
    "fornalheiro": ("inimigos/fornalheiro.png", (148, 55)),
    "devorador_de_curriculos": ("inimigos/devorador_de_curriculos.png", (95, 80)),
    "superintendente_do_abismo": ("inimigos/superintendente_do_abismo.png", (90, 45)),
    "tarkrysio": ("inimigos/tarkrysio.png", (112, 40)),
    "seu_completa": ("inimigos/seu_completa.png", (85, 38)),
    "rito_jogos": ("inimigos/rito_jogos.png", (82, 40)),
    "tonho_strala": ("inimigos/tonho_strala.png", (85, 38)),
    "vraunelas": ("inimigos/vraunelas.png", (108, 42)),
    "tokinho": ("inimigos/tokinho.png", (85, 48)),
    "bolsolauro": ("inimigos/bolsolauro.png", (78, 38)),
    "hepson": ("inimigos/hepson.png", (80, 35)),
    "cariri": ("inimigos/cariri.png", (78, 35)),
    "rei": ("inimigos/rei_demonio.png", (100, 48)),
}


def cabeca(folha, centro):
    img = Image.open(RAIZ / "assets" / folha).convert("RGBA")
    quadros = LONGA if img.width / img.height >= LONGA else 6
    quadro = img.crop((0, 0, img.width // quadros, img.height))
    quadro = quadro.crop(quadro.getbbox())
    x, y = centro[0] - LADO // 2, max(0, centro[1] - LADO // 2)
    pequeno = quadro.crop((x, y, x + LADO, y + LADO)).resize((LADO // 2, LADO // 2), Image.BOX)
    # Sem meia transparência: a borda continua dura, como no resto do jogo.
    alfa = pequeno.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
    pequeno.putalpha(alfa)
    return pequeno


def main():
    saida = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "assets"
    pasta = saida / "bestiario"
    pasta.mkdir(parents=True, exist_ok=True)
    for pagina, (folha, centro) in CABECAS.items():
        cabeca(folha, centro).save(pasta / f"{pagina}.png")


if __name__ == "__main__":
    main()
