# -*- coding: utf-8 -*-
"""Fotos reais de obras da Proteus (pastas do Douglas). Arquivos em site/img e site/img/obras.
Para adicionar: coloque o .webp em site/img/obras e acrescente uma linha em OBRAS."""

# fotos reais de carregadores, em site/img/carregador-real-<nome>-campinas.webp
EV_REAL = [
    ("byd", "Wallbox BYD com quadro de proteção dedicado", "Carregador de carro elétrico BYD instalado pela Proteus, com quadro de proteção, em Campinas e região"),
    ("weg", "Wallbox WEG com quadro DR e DPS ao lado", "Carregador WEG WEMOB instalado pela Proteus em garagem, Campinas e região"),
    ("coluna", "Carregador em coluna, junto ao portão", "Carregador de carro elétrico instalado em coluna com quadro no topo, Campinas e região"),
    ("quadro", "Quadro com DR, DPS e disjuntor exclusivos", "Quadro de proteção do carregador veicular com DR e DPS, instalação Proteus em Campinas"),
    ("externo", "Garagem externa com eletroduto aparente alinhado", "Carregador veicular em garagem externa com eletroduto e quadro de proteção, Campinas e região"),
    ("porsche", "Ponto de recarga com tomada industrial", "Ponto de recarga veicular com tomada industrial e quadro de proteção, instalação Proteus em Campinas"),
]

# outras obras, em site/img/obras/<nome>-campinas.webp: (nome, legenda, texto alternativo, serviços)
OBRAS = [
    ("quadro-de-distribuicao", "Quadro de distribuição montado e identificado", "Quadro de distribuição montado pela Proteus com disjuntores identificados, Campinas", ["instalacoes-eletricas", "manutencao-eletrica", "engenharia-eletrica"]),
    ("camera-de-seguranca-intelbras", "Câmera com eletroduto metálico, sem fio aparente", "Câmera de segurança Intelbras instalada com eletroduto pela Proteus em Campinas", ["cameras-de-seguranca"]),
    ("armario-tecnico-rede-cftv", "Armário técnico com rede, gravador e fontes", "Armário técnico com equipamentos de rede e CFTV organizados pela Proteus, Campinas", ["redes-de-internet", "cameras-de-seguranca", "telecomunicacoes"]),
    ("fechadura-eletroima-controle-de-acesso", "Eletroímã e botoeira em porta de acesso", "Fechadura eletroímã com botoeira de saída instalada pela Proteus, controle de acesso em Campinas", ["controle-de-acesso"]),
    ("quadro-comando-bombas", "Quadro de comando de bombas", "Quadro de comando de bombas instalado pela Proteus em casa de máquinas, Campinas", ["engenharia-eletrica", "eletricista-industrial"]),
    ("central-seguranca-rede", "Central de segurança e rede organizada na parede", "Central de alarme, rede e equipamentos organizados pela Proteus, Campinas e região", ["redes-de-internet", "automacao-residencial"]),
    ("painel-de-comando", "Painel de comando com sinaleiros", "Painel de comando elétrico instalado pela Proteus em Campinas", ["eletricista-industrial", "alarmes-de-incendio"]),
    ("trabalho-em-altura-rede-aerea", "Trabalho em altura com EPI na rede aérea", "Equipe da Proteus em trabalho em altura com EPI em poste, Campinas e região", ["telecomunicacoes", "instalacoes-eletricas"]),
]

PHOTOS, WORKS = {}, []
for n, cap, alt in EV_REAL:
    WORKS.append({"src": f"/img/carregador-real-{n}-campinas.webp", "alt": alt, "caption": cap, "services": ["carregador-veicular"], "real": True})
for n, cap, alt, svcs in OBRAS:
    WORKS.append({"src": f"/img/obras/{n}-campinas.webp", "alt": alt, "caption": cap, "services": svcs, "real": True})
for w in WORKS:
    for s in w["services"]:
        PHOTOS.setdefault(s, w)
