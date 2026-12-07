# -*- coding: utf-8 -*-
"""Páginas de serviços para condomínios (briefing dez/2026).
Cada página: body em markdown mínimo; [[CTA]] marca o CTA do meio e [[IMG]] a imagem do corpo."""

CONDO = [
{
 "slug": "instalacao-carregador-carro-eletrico-campinas",
 "short": "Carregador de carro elétrico",
 "card": "Wallbox na vaga do condômino ou ponto coletivo, com a infraestrutura que a IT-41 pede para o AVCB.",
 "title": "Instalação de Carregador de Carro Elétrico em Campinas",
 "desc": "Instalação de carregador de carro elétrico em casa e condomínio em Campinas, com ART, DR tipo A ou B e projeto conforme a IT-41. Orçamento pelo WhatsApp.",
 "h1": "Instalação de carregador de carro elétrico em Campinas",
 "lead": "Wallbox em casa, na vaga do condomínio ou em ponto coletivo. Engenheiro eletricista com CREA, ART em todo serviço e instalação dentro da Lei 18.403/2026 e da IT-41 dos Bombeiros.",
 "service": "Instalação de carregador de carro elétrico",
 "wa": "Olá! Vim pelo site e quero orçamento para instalar carregador de carro elétrico.",
 "hero": {"src": "/img/carregador-carro-eletrico-campinas.webp", "alt": "Instalação de carregador de carro elétrico em Campinas: wallbox carregando veículo na garagem"},
 "img": {"src": "/img/wallbox-condominio-campinas.webp", "alt": "Carregador de carro elétrico (wallbox) instalado em garagem de condomínio em Campinas", "cap": "Circuito exclusivo, proteção correta e acabamento limpo na parede da garagem."},
 "body": """
## Carregador em casa: o que a gente verifica antes de instalar

Um wallbox de 7 kW puxa corrente alta por horas seguidas, todas as noites. Por isso o serviço começa antes da parede: olhamos o padrão de entrada da CPFL, a capacidade do quadro, a distância até a vaga e o que mais está ligado na casa, como chuveiro, ar-condicionado e piscina.

Com isso definimos o circuito exclusivo, a bitola do cabo, o disjuntor e a proteção diferencial. Para carregador veicular usamos DR de 30 mA tipo A com detecção de corrente contínua de 6 mA, ou tipo B, conforme o equipamento. O DR comum tipo AC não serve para esse uso.

- Instalação de wallbox de qualquer marca: BYD, GWM, Volvo, Porsche, WEG, Intelbras e outras
- Circuito exclusivo, DPS e aterramento verificados
- Teste de funcionamento e explicação do uso
- ART emitida pelo engenheiro eletricista responsável

[[IMG]]

## Carregador no condomínio: o que mudou em 2026

Em fevereiro de 2026 o estado de São Paulo sancionou a **Lei 18.403/2026**. Ela garante ao condômino o direito de instalar, por conta própria, um ponto de recarga na sua vaga privativa. São quatro condições: a instalação precisa ser compatível com a carga da unidade, seguir as normas da ABNT e da distribuidora, ser feita por profissional habilitado com ART e ser comunicada formalmente à administração antes de começar.

A convenção pode criar regras, mas não pode simplesmente proibir. Para negar, o condomínio precisa de uma justificativa técnica ou de segurança fundamentada e documentada.

Para o síndico, a outra metade da conta está nos Bombeiros. A **IT-41**, publicada em março de 2026, criou regras específicas para garagens com pontos de recarga de veículos elétricos (SAVE). Prédios existentes passam a ter de atendê-las na renovação do AVCB. Entre as exigências:

- Recarga em modo 3 ou 4 apenas: nada de tomada comum, adaptador ou extensão em garagem coberta
- Circuito exclusivo por ponto, com disjuntor próprio e DR tipo A, F ou B (o tipo AC não é aceito)
- DPS nos quadros que alimentam as estações e proteção física contra impacto de veículos
- Dois pontos de desligamento manual: um a até 5 m da entrada da garagem e outro a até 5 m do equipamento
- Intertravamento com o alarme de incêndio, sinalização e ART declarando a conformidade
- Estudo de demanda e curva de carga mostrando que transformador, cabos e proteções suportam a recarga

[[CTA]]

## Como a Proteus atende o condomínio

Fazemos o caminho completo, do estudo à instalação. Primeiro levantamos a carga disponível do prédio com o [cálculo de demanda e estudo de carga](/calculo-de-demanda-estudo-de-carga-campinas/). Depois propomos o modelo que faz sentido: ponto individual na vaga, com medição própria ou ligado ao relógio da unidade, ou infraestrutura coletiva preparada para receber vários carregadores ao longo do tempo.

Cada instalação sai com ART e com a documentação que o síndico precisa para aprovar, cobrar e apresentar na vistoria. Se o prédio também está renovando o AVCB, o [atestado elétrico para AVCB](/atestado-eletrico-avcb-campinas/) e o [laudo de SPDA](/laudo-spda-para-raios-campinas/) podem ser feitos na mesma visita.

Atendemos casas e condomínios em Campinas, Valinhos, Vinhedo, Paulínia, Sumaré, Hortolândia e Indaiatuba.
""",
 "faqs": [
  {"q": "O condomínio pode proibir que eu instale carregador na minha vaga?", "a": "Em São Paulo, a Lei 18.403/2026 garante o direito de instalar na vaga privativa, por conta do condômino. O condomínio pode estabelecer regras, mas só pode negar com justificativa técnica ou de segurança fundamentada e documentada."},
  {"q": "Posso carregar o carro em uma tomada comum da garagem?", "a": "Em garagem coberta, não. A IT-41 dos Bombeiros permite apenas os modos de recarga 3 e 4, que usam carregador dedicado, e proíbe tomadas comuns, adaptadores e extensões."},
  {"q": "Qual DR é exigido para carregador de carro elétrico?", "a": "DR de 30 mA tipo A, F ou B, com detecção de corrente contínua de 6 mA quando o próprio carregador não faz essa proteção. O DR tipo AC não é aceito pela IT-41."},
  {"q": "Quanto tempo leva a instalação em casa?", "a": "Na maioria das casas, um dia de serviço. Quando o padrão de entrada precisa de aumento de carga junto à CPFL, o prazo depende da distribuidora."},
  {"q": "Vocês emitem ART?", "a": "Sim. Toda instalação é feita sob responsabilidade de engenheiro eletricista com registro no CREA e sai com ART."},
 ],
},
{
 "slug": "laudo-spda-para-raios-campinas",
 "short": "Laudo de SPDA (para-raios)",
 "card": "Inspeção do para-raios pela NBR 5419:2026, com teste de continuidade e laudo com ART para o AVCB.",
 "title": "Laudo de SPDA (Para-raios) em Campinas com ART | Proteus",
 "desc": "Laudo de SPDA (para-raios) em Campinas conforme a NBR 5419:2026: inspeção, teste de continuidade, relatório fotográfico e ART. Para condomínio e AVCB.",
 "h1": "Laudo de SPDA (para-raios) em Campinas",
 "lead": "Inspeção do sistema de proteção contra descargas atmosféricas conforme a NBR 5419:2026, com medições, relatório fotográfico e ART de engenheiro eletricista com CREA.",
 "service": "Laudo de SPDA (para-raios)",
 "wa": "Olá! Vim pelo site e preciso de laudo de SPDA (para-raios).",
 "hero": {"src": "/img/laudo-spda-para-raios-campinas.webp", "alt": "Laudo de SPDA (para-raios) em Campinas: descargas atmosféricas sobre prédios à noite"},
 "img": None,
 "body": """
## Para que serve o laudo de SPDA

O SPDA é o sistema de para-raios do prédio: captores no topo, descidas, anéis e aterramento. Ele só protege se todas as partes estiverem íntegras e ligadas entre si. O laudo é o documento que comprova isso, assinado por engenheiro com ART.

Na prática, o síndico precisa dele em três momentos: na renovação do AVCB, quando a seguradora pede, e depois de qualquer reforma na cobertura, troca de antena, instalação de placas solares ou raio que tenha atingido o prédio.

## O que mudou com a NBR 5419:2026

A norma brasileira de proteção contra descargas atmosféricas foi atualizada em março de 2026 e substituiu a edição de 2015. Três mudanças afetam diretamente os condomínios:

- **Nível de Proteção (NP)** passou a ser o nome do que antes se chamava classe do SPDA
- **Periodicidade das inspeções** de 1 ou 3 anos, conforme o risco da estrutura
- **Densidade de raios recalibrada** para várias regiões, o que pode fazer um prédio que antes dispensava SPDA passar a precisar dele

Outra mudança importante: a eficácia do SPDA não é mais comprovada pela medição da resistência de aterramento. O ensaio que vale é o de **continuidade elétrica**, feito com miliohmímetro, que verifica se captores, descidas e aterramento formam um caminho contínuo até o solo. A medição de aterramento continua útil como complemento, mas sozinha não aprova o sistema.

[[CTA]]

## Como fazemos a inspeção

1. Levantamento do projeto existente, se houver, e da documentação anterior
2. Inspeção visual da cobertura, dos captores, das descidas, das conexões e das caixas de inspeção
3. Ensaio de continuidade elétrica com miliohmímetro entre os pontos do sistema
4. Medições complementares de aterramento quando aplicável
5. Verificação da equipotencialização, incluindo DPS e ligação de antenas, placas solares e estruturas metálicas
6. Laudo com fotos, resultados, não conformidades e o que precisa ser corrigido, com ART

Se aparecer algo fora da norma, como descida rompida, conexão oxidada ou captor solto, o laudo traz a lista do que corrigir. A Proteus pode orçar e executar a adequação para emitir o laudo final de conformidade.

## Laudo de SPDA e AVCB

O Corpo de Bombeiros de São Paulo pede o atestado do SPDA para edificações que exigem o sistema. Como a vistoria pode acontecer sem aviso prévio e a multa dobra se o prédio não se regularizar no prazo, vale manter o laudo em dia. Na mesma visita podemos fazer o [atestado elétrico para AVCB](/atestado-eletrico-avcb-campinas/), que cobre as instalações elétricas do prédio.

Se o condomínio está avaliando pontos de recarga, veja também a [instalação de carregador de carro elétrico](/instalacao-carregador-carro-eletrico-campinas/) e o [cálculo de demanda](/calculo-de-demanda-estudo-de-carga-campinas/), que a IT-41 passou a exigir.

Atendemos condomínios, empresas e indústrias em Campinas, Valinhos, Vinhedo, Paulínia, Sumaré, Hortolândia e Indaiatuba.
""",
 "faqs": [
  {"q": "De quanto em quanto tempo o laudo de SPDA precisa ser refeito?", "a": "Pela NBR 5419:2026, a periodicidade da inspeção completa é de 1 ou 3 anos, conforme o risco da estrutura. Também é preciso inspecionar após reformas na cobertura ou depois que o prédio for atingido por um raio."},
  {"q": "A medição de aterramento basta para aprovar o para-raios?", "a": "Não. Pela NBR 5419:2026, o ensaio que comprova a eficácia é o de continuidade elétrica com miliohmímetro. A resistência de aterramento entra como medição complementar."},
  {"q": "Meu prédio nunca teve SPDA. Agora precisa?", "a": "Pode precisar. A edição de 2026 recalibrou a densidade de raios de várias regiões e a análise de risco pode mudar. A inspeção indica se o SPDA é necessário e qual nível de proteção."},
  {"q": "O laudo serve para o AVCB?", "a": "Sim. O laudo sai com ART de engenheiro eletricista e é o documento usado na renovação do AVCB quando a edificação exige SPDA."},
  {"q": "E se a inspeção encontrar problemas?", "a": "O laudo lista cada não conformidade e o que corrigir. A Proteus pode executar a adequação e depois emitir o laudo de conformidade."},
 ],
},
{
 "slug": "atestado-eletrico-avcb-campinas",
 "short": "Atestado elétrico para AVCB",
 "card": "Inspeção das instalações elétricas do prédio e atestado com ART para a renovação do AVCB, já com a IT-41.",
 "title": "Atestado Elétrico para AVCB (IT-41) em Campinas | Proteus",
 "desc": "Atestado de conformidade das instalações elétricas para AVCB em Campinas, conforme a IT-41 e a NBR 5410, com ART de engenheiro eletricista. Orçamento rápido.",
 "h1": "Atestado elétrico para AVCB em Campinas",
 "lead": "Inspeção das instalações elétricas e atestado de conformidade com ART para a renovação do AVCB, já considerando as novas regras da IT-41 para garagens com recarga de carro elétrico.",
 "service": "Atestado elétrico para AVCB",
 "wa": "Olá! Vim pelo site e preciso do atestado elétrico para o AVCB.",
 "hero": {"src": "/img/atestado-eletrico-avcb-campinas.webp", "alt": "Atestado elétrico para AVCB em Campinas: engenheiro inspecionando quadro elétrico"},
 "img": None,
 "body": """
## O que é o atestado elétrico do AVCB

Para emitir ou renovar o AVCB, o Corpo de Bombeiros de São Paulo pede um atestado de que as instalações elétricas do prédio estão em conformidade. Quem trata disso é a **Instrução Técnica 41 (IT-41)**. O atestado é assinado por engenheiro eletricista e acompanhado de ART.

Não é um documento de gaveta. Ele declara que quadros, circuitos, proteções e aterramento foram inspecionados e atendem às normas, principalmente a NBR 5410. Se houver incêndio, é um dos primeiros papéis que a seguradora e a perícia vão pedir.

## O que inspecionamos

- Quadros gerais e de distribuição: identificação, fechamento, sinais de aquecimento e conexões
- Disjuntores e cabos: dimensionamento compatível, sem sobrecarga e sem emendas improvisadas
- Dispositivos DR e DPS onde a norma exige
- Aterramento e equipotencialização
- Iluminação de emergência e circuitos dos sistemas de segurança
- Garagens com pontos de recarga, conforme os itens da IT-41 para SAVE

O resultado é um relatório com fotos e, se tudo estiver conforme, o atestado com ART.

[[CTA]]

## A IT-41 de 2026 e os carros elétricos

A versão da IT-41 publicada em março de 2026 trouxe regras novas para garagens com recarga de veículos elétricos. Prédios existentes passam a ter de atendê-las na renovação do AVCB. Entre os pontos que mais reprovam:

- Carro carregando em tomada comum, adaptador ou extensão na garagem
- Ponto de recarga sem circuito exclusivo ou com DR tipo AC
- Falta dos dois botões de desligamento manual, na entrada da garagem e junto ao equipamento
- Falta de intertravamento com o alarme de incêndio e de sinalização
- Falta do estudo de demanda que comprove que a instalação suporta a recarga

Se o prédio já tem moradores carregando carro, vale resolver isso antes da vistoria. Nós fazemos o [cálculo de demanda](/calculo-de-demanda-estudo-de-carga-campinas/) e a [instalação de carregador de carro elétrico](/instalacao-carregador-carro-eletrico-campinas/) dentro dessas regras. Uma nova versão da IT-41 está em consulta pública; até ela ser publicada, vale o texto de março.

## Por que não deixar para a última hora

O Decreto 63.911/2018 permite que os Bombeiros vistoriem sem aviso prévio. Depois de uma multa, o prédio tem prazo para se regularizar e, se não fizer, a multa é aplicada em dobro. Correção elétrica leva tempo, então o ideal é inspecionar com folga antes do vencimento do AVCB.

Na mesma visita podemos fazer o [laudo de SPDA (para-raios)](/laudo-spda-para-raios-campinas/), outro documento comum na renovação.

## Para empresas de AVCB e administradoras

Se você cuida do processo de AVCB dos seus clientes, a Proteus pode ser o seu braço elétrico. Fazemos a inspeção, emitimos o atestado e o laudo de SPDA com ART, executamos as correções quando necessário e entregamos a documentação no seu prazo. Fale com a gente para combinar uma parceria.

Atendemos Campinas, Valinhos, Vinhedo, Paulínia, Sumaré, Hortolândia e Indaiatuba.
""",
 "faqs": [
  {"q": "Quem pode emitir o atestado elétrico para o AVCB?", "a": "Engenheiro eletricista com registro no CREA, que assina o atestado e recolhe a ART do serviço."},
  {"q": "O atestado elétrico é o mesmo que o laudo de SPDA?", "a": "Não. O atestado elétrico cobre as instalações elétricas do prédio. O laudo de SPDA cobre o sistema de para-raios. Muitos prédios precisam dos dois na renovação do AVCB, e podemos fazer ambos na mesma visita."},
  {"q": "Meu prédio precisa atender às regras de carro elétrico da IT-41?", "a": "Se a garagem tem pontos de recarga, sim. Prédios existentes passam a ter de atender a esses itens na renovação do AVCB. Em casas unifamiliares, as medidas são apenas recomendadas."},
  {"q": "E se a inspeção encontrar irregularidades?", "a": "Você recebe a lista do que corrigir. A Proteus pode orçar e executar as correções e depois emitir o atestado."},
  {"q": "Vocês atendem empresas de AVCB como parceiros?", "a": "Sim. Fazemos a parte elétrica do processo, atestado e laudo de SPDA com ART, para empresas de AVCB, administradoras e síndicos profissionais."},
 ],
},
{
 "slug": "calculo-de-demanda-estudo-de-carga-campinas",
 "short": "Cálculo de demanda e estudo de carga",
 "card": "Descubra se a instalação aguenta mais carga antes de ligar carregadores, ar-condicionado ou novos equipamentos.",
 "title": "Cálculo de Demanda e Estudo de Carga em Campinas | Proteus",
 "desc": "Cálculo de demanda e estudo de carga em Campinas para condomínios, casas e empresas: saiba se a instalação suporta carregadores e novas cargas. Com ART.",
 "h1": "Cálculo de demanda e estudo de carga em Campinas",
 "lead": "Antes de ligar carregadores de carro elétrico, ar-condicionado ou novas máquinas, descubra quanto a sua instalação ainda aguenta. Estudo assinado por engenheiro eletricista com CREA e ART.",
 "service": "Cálculo de demanda e estudo de carga",
 "wa": "Olá! Vim pelo site e quero saber se minha instalação suporta mais carga.",
 "hero": {"src": "/img/calculo-demanda-estudo-carga-campinas.webp", "alt": "Cálculo de demanda e estudo de carga em Campinas: quadro de medição e distribuição de condomínio"},
 "img": {"src": "/img/quadro-eletrico-estudo-de-carga-campinas.webp", "alt": "Quadro elétrico avaliado em estudo de carga pela Proteus em Campinas", "cap": "Quadro avaliado pela equipe da Proteus."},
 "body": """
## O que é o cálculo de demanda

Somar a potência de tudo que está ligado no prédio não diz quanto ele realmente consome, porque nem tudo funciona ao mesmo tempo. O cálculo de demanda usa os fatores de simultaneidade das normas e da distribuidora para chegar à carga real que o padrão de entrada, os cabos e o transformador precisam suportar.

O estudo de carga vai além: compara essa demanda com a capacidade instalada e mostra a folga que sobra. Com medição em campo, ele revela também a curva de consumo ao longo do dia e onde estão os gargalos.

## Quando você precisa de um

- **Carregadores de carro elétrico no condomínio.** A IT-41 dos Bombeiros passou a exigir estudo de demanda e curva de carga que comprovem que transformador, condutores e proteções suportam a recarga
- **Pedido de aumento de carga** junto à CPFL ou troca do padrão de entrada
- **Ar-condicionado em todas as unidades**, aquecimento de piscina, elevador novo ou retrofit
- **Disjuntor geral desarmando**, cabos esquentando ou queda de tensão em horários de pico
- **Empresas** que vão instalar máquinas, fornos ou ampliar a linha

[[IMG]]

## Como fazemos o estudo

1. Levantamento do padrão de entrada, do transformador, quando houver, e dos quadros
2. Inventário das cargas existentes e das que serão acrescentadas
3. Medição com analisador de energia, quando o caso pede curva real de consumo
4. Cálculo de demanda conforme a NBR 5410 e as normas da distribuidora
5. Verificação de cabos, disjuntores e barramentos para a nova carga
6. Relatório com a folga disponível, os limites e as obras necessárias, com ART

[[CTA]]

## O estudo como primeiro passo da recarga no condomínio

Muitos condomínios aprovam carregadores um a um até o dia em que o disjuntor geral começa a desarmar. O estudo evita isso. Ele mostra quantos pontos o prédio comporta hoje, se vale usar gerenciamento de carga, que distribui a potência entre os carros, e quando seria preciso aumentar a entrada de energia.

Com o estudo em mãos, o síndico consegue responder com segurança ao condômino que pede para instalar, como prevê a Lei 18.403/2026, e apresenta o documento na renovação do AVCB.

Depois do estudo, a Proteus pode fazer a [instalação de carregador de carro elétrico](/instalacao-carregador-carro-eletrico-campinas/), o [atestado elétrico para AVCB](/atestado-eletrico-avcb-campinas/) e o [laudo de SPDA (para-raios)](/laudo-spda-para-raios-campinas/).

Atendemos condomínios, casas e empresas em Campinas, Valinhos, Vinhedo, Paulínia, Sumaré, Hortolândia e Indaiatuba.
""",
 "faqs": [
  {"q": "Qual a diferença entre carga instalada e demanda?", "a": "Carga instalada é a soma da potência de todos os equipamentos. Demanda é o quanto realmente é usado ao mesmo tempo, calculado com fatores de simultaneidade. É a demanda que define cabos, proteções e o padrão de entrada."},
  {"q": "O condomínio precisa de estudo de demanda para liberar carregadores?", "a": "A IT-41 de 2026 exige estudo de demanda e curva de carga em garagens com pontos de recarga, para comprovar que a instalação suporta a carga. Ele também ajuda o síndico a decidir quantos pontos o prédio comporta."},
  {"q": "Quanto tempo leva o estudo de carga?", "a": "Em casas, normalmente uma visita e alguns dias para o relatório. Em condomínios e empresas que precisam de medição com analisador de energia, o equipamento fica instalado alguns dias para registrar a curva de consumo."},
  {"q": "O estudo serve para pedir aumento de carga à CPFL?", "a": "Sim. Ele traz a demanda calculada e o dimensionamento que embasam o pedido de aumento de carga ou de troca do padrão de entrada."},
  {"q": "O estudo sai com ART?", "a": "Sim. O estudo é feito e assinado por engenheiro eletricista com registro no CREA, com ART."},
 ],
},
]
