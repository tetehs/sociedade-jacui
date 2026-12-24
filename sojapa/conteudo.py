"""Dados institucionais verificados da SOJAPA (baseados no dossiê público de dez/2026)."""

ENTIDADE = {
    "sigla": "SOJAPA",
    "nome": "Sociedade Jacuí de Preservação Ambiental",
    "cidade": "Cachoeira do Sul, RS",
    "fundacao": "1999",
    "natureza": "Associação civil sem fins lucrativos, de caráter social",
    "finalidade": (
        "Defesa e preservação do meio ambiente e promoção do desenvolvimento "
        "sustentável nas bacias hidrográficas do Rio Jacuí."
    ),
    "slogan_principal": "O Rio Jacuí é a nossa maior riqueza",
    "slogans": [
        "O Rio Jacuí é a nossa maior riqueza",
        "Unidos pelo Jacuí",
        "Não deixem morrer meu rio",
    ],
    "instagram_url": "https://www.instagram.com/sociedade_jacui/",
    "instagram_handle": "@sociedade_jacui",
}

NUMEROS_REAIS = [
    {
        "valor": "1999",
        "unidade": "ano de fundação",
        "descricao": "Atuação contínua em Cachoeira do Sul na defesa da bacia do Rio Jacuí.",
    },
    {
        "valor": "38 km",
        "unidade": "Trilha Aquática",
        "descricao": "Da Vila Pertile ao balneário São Lourenço, primeira do RS na Rede Brasileira de Trilhas.",
    },
    {
        "valor": "76",
        "unidade": "conjuntos de lixeiras",
        "descricao": "46 entregues às escolas municipais em 2025 e 30 à rede municipal de educação em 2026.",
    },
    {
        "valor": "7",
        "unidade": "bebedouros doados",
        "descricao": "Entregues em novembro de 2026 a escolas, projetos esportivos, entidades e Oncologia HCB.",
    },
]

FRENTES_ATUACAO = [
    {
        "titulo": "Revitalização da Orla do Rio Jacuí",
        "local": "Praia Velha e Praça Velha",
        "resumo": (
            "Frente principal para requalificar a margem urbana, "
            "integrando lazer, turismo sustentável e educação ambiental."
        ),
        "rota": "sojapa.projeto_orla",
        "acao": "Etapas da orla",
    },
    {
        "titulo": "Semana do Rio Jacuí",
        "local": "Rede escolar e espaços comunitários",
        "resumo": (
            "Mobilização anual com palestras, plantio nativo, mutirões "
            "e concursos estudantis de desenho, poesia e fotografia."
        ),
        "rota": "sojapa.acoes",
        "acao": "Ver 3 edições",
    },
    {
        "titulo": "Educação ambiental e equipamentos",
        "local": "Escolas e instituições sociais",
        "resumo": (
            "Entrega de lixeiras ecológicas e bebedouros viabilizados por editais "
            "judiciais e fundos cooperativos."
        ),
        "rota": "sojapa.acoes",
        "acao": "Entregas às escolas",
    },
    {
        "titulo": "Ações de campo e travessias",
        "local": "Praia Nova, Praça Honorato e Baixo Jacuí",
        "resumo": (
            "Limpeza de margens, plantio de ciprestes, apoio à Travessia 300 "
            "e lançamento da Trilha Aquática."
        ),
        "rota": "sojapa.institucional",
        "acao": "Histórico completo",
    },
]

ETAPAS_ORLA = [
    {
        "periodo": "Abr 2024",
        "marco": "Pré-projeto acadêmico da UFSM na Câmara",
        "detalhe": (
            "Apresentação da proposta preliminar elaborada por estudantes e docentes de "
            "Arquitetura e Urbanismo da UFSM Campus Cachoeira do Sul aos vereadores."
        ),
    },
    {
        "periodo": "Out 2024",
        "marco": "Lançamento da pedra fundamental",
        "detalhe": (
            "Ato simbólico na região da Praia Velha durante a 1ª Semana do Rio Jacuí, "
            "consolidando a mobilização comunitária pela frente ribeirinha."
        ),
    },
    {
        "periodo": "Set 2025",
        "marco": "Emenda impositiva e Termo de Fomento nº 016/2025",
        "detalhe": (
            "Destinação de R$ 20 mil por emenda impositiva parlamentar (vereador Alex da Farmácia) "
            "e formalização do Termo de Fomento com a Prefeitura Municipal."
        ),
    },
    {
        "periodo": "Out 2025",
        "marco": "Contratação técnica da Jacuhy Consultoria Ambiental",
        "detalhe": (
            "Assinatura de contrato com prazo de 12 meses para elaboração dos estudos técnicos "
            "e projeto executivo de revitalização da orla."
        ),
    },
    {
        "periodo": "Jul e Ago 2026",
        "marco": "Estudos preliminares apresentados à diretoria e ao Executivo",
        "detalhe": (
            "Revisão parcial com a diretoria da SOJAPA e apresentação ao prefeito municipal, "
            "com compromisso de continuidade dos recursos."
        ),
    },
    {
        "periodo": "09 Dez 2026",
        "marco": "Audiência pública na Câmara de Vereadores",
        "detalhe": (
            "Apresentação aberta do Projeto de Revitalização da Orla à comunidade cachoeirense "
            "para escuta social e contribuições."
        ),
    },
]

SEMANAS_JACUI = [
    {
        "edicao": "3ª Semana do Rio Jacuí",
        "data": "Novembro de 2026",
        "tema": "Concursos estudantis e equipamentos comunitários",
        "destaques": (
            "Concursos de desenho, poesia e fotografia na rede escolar. Jantar em 05/11 no Sindilojas "
            "com entrega de 30 lixeiras à Secretaria Municipal de Educação e 7 bebedouros a C-18, "
            "Mococa, Botafogo, Bahia, Escola Tonon, Oncologia HCB e Ucasp."
        ),
        "fonte_url": "https://www.instagram.com/p/DfmHDZtEatr/",
    },
    {
        "edicao": "2ª Semana do Rio Jacuí",
        "data": "Outubro de 2025",
        "tema": "Rio Jacuí, nossa maior riqueza",
        "destaques": (
            "Entrega de 46 conjuntos de lixeiras ecológicas às escolas municipais (cerca de R$ 17 mil "
            "via Vara de Execução Penal) e assinatura do contrato técnico do projeto da orla."
        ),
        "fonte_url": "https://www.instagram.com/sociedade_jacui/",
    },
    {
        "edicao": "1ª Semana do Rio Jacuí",
        "data": "7 a 12 de outubro de 2024",
        "tema": "Educação ambiental e pedra fundamental da orla",
        "destaques": (
            "Ciclo de palestras nas escolas, plantio de ciprestes na Praça Honorato, jantar com "
            "palestra musicada de Doroteo Fagundes e lançamento da pedra fundamental na Praia Velha."
        ),
        "fonte_url": "https://www.instagram.com/p/DBCZEwBR2RI/",
    },
]

LINHA_DO_TEMPO = [
    ("1999", "Fundação da Sociedade Jacuí de Preservação Ambiental em Cachoeira do Sul."),
    ("Jun 2023", "Parceria com a UFSM Campus Cachoeira do Sul e doação de notebooks pelo Sicredi para palestras."),
    ("Ago 2023", "Recepção da expedição Travessia 300 no balneário São Lourenço."),
    ("Mar 2024", "Lançamento da Trilha Aquática do Rio Jacuí (38 km, primeira do RS na Rede Brasileira de Trilhas)."),
    ("Abr 2024", "Apresentação do pré-projeto da orla elaborado com Arquitetura e Urbanismo da UFSM na Câmara."),
    ("Out 2024", "Realização da 1ª Semana do Rio Jacuí e pedra fundamental da revitalização na Praia Velha."),
    ("Jan 2025", "Mutirão de limpeza da orla na Praia Nova com a Secretaria Municipal do Meio Ambiente."),
    ("Jul 2025", "Posse da diretoria gestão 2025 a 2027, sob presidência inicial de Edson Roos de Vargas."),
    ("Ago 2025", "Homologação no Fórum de projetos aprovados em edital da Vara de Execuções Penais."),
    ("Set 2025", "Emenda impositiva de R$ 20 mil e assinatura do Termo de Fomento nº 016/2025 com a Prefeitura."),
    ("Out 2025", "2ª Semana do Rio Jacuí, entrega de 46 conjuntos de lixeiras e contrato com a Jacuhy Ambiental."),
    ("Ago 2026", "Fernando Cantarelli assume a presidência e apresenta estudos preliminares da orla ao Executivo."),
    ("Nov 2026", "3ª Semana do Rio Jacuí com premiação estudantil, 30 lixeiras para a educação e 7 bebedouros."),
    ("Dez 2026", "Audiência pública do Projeto da Orla na Câmara em 09/12 e encerramento anual em 16/12."),
]

DIRETORIA = [
    {"cargo": "Presidente (desde ago/2026)", "nome": "Fernando Cantarelli"},
    {"cargo": "Vice-presidente", "nome": "Luiz Carlos Vieira"},
    {"cargo": "Secretária", "nome": "Nadir Petrucci"},
    {"cargo": "Tesoureiro (presidente anterior)", "nome": "Edson Roos de Vargas"},
    {"cargo": "Responsável técnica do projeto da orla", "nome": "Jacuhy Consultoria Ambiental"},
]

RECURSOS_TRANSPARENCIA = [
    {
        "instrumento": "Vara de Execuções Penais (Ago/Out 2025)",
        "destinacao": "Aquisição e entrega de 46 conjuntos de lixeiras ecológicas às escolas municipais",
        "valor": "Cerca de R$ 17 mil (edital de até R$ 18 mil)",
    },
    {
        "instrumento": "Emenda Impositiva e Termo de Fomento nº 016/2025 (Set 2025)",
        "destinacao": "Elaboração técnica do Projeto de Revitalização da Orla do Rio Jacuí (vereador Alex da Farmácia e Prefeitura)",
        "valor": "R$ 20 mil",
    },
    {
        "instrumento": "Vara de Execuções Criminais e Fundo Social Sicredi Gerações (Nov 2026)",
        "destinacao": "30 lixeiras para a Secretaria Municipal de Educação e 7 bebedouros para entidades comunitárias e HCB",
        "valor": "Editais homologados em 2026",
    },
    {
        "instrumento": "Doação institucional Sicredi (Jun 2023)",
        "destinacao": "Notebooks destinados às palestras e oficinas de educação ambiental nas escolas",
        "valor": "Equipamentos em uso",
    },
]

PARCEIROS = [
    "Prefeitura Municipal de Cachoeira do Sul",
    "Câmara Municipal de Vereadores",
    "Secretaria Municipal do Meio Ambiente",
    "Secretaria Municipal de Educação",
    "Defesa Civil de Cachoeira do Sul",
    "Comtur Cachoeira do Sul",
    "UFSM Campus Cachoeira do Sul",
    "Movimento Rotário (Distrito 4780: Princesa do Jacuí, Pérolas do Jacuí e Integração)",
    "Sicredi Gerações",
    "Sindilojas Vale do Jacuí",
    "Jacuhy Consultoria Ambiental",
    "Esporte Clube Bahia, Norquímica e empresas locais",
]

KIT_MARCA = [
    {
        "titulo": "Logo do header (letras na folha)",
        "formato": "SVG vetorial e PNG transparente",
        "uso": "Cabeçalho principal do site: sigla SOJAPA esculpida no formato e nas cores da folha e do rio.",
        "arquivo": "img/logo-sojapa-header-folha.svg",
    },
    {
        "titulo": "Logo tipográfica folha e rio (opção 2)",
        "formato": "SVG vetorial e PNG transparente",
        "uso": "Variação tipográfica condensada preenchida pela folha verde e atravessada pela bacia azul.",
        "arquivo": "img/logo-sojapa-header-tipografico.svg",
    },
    {
        "titulo": "Emblema oficial vetorial",
        "formato": "SVG vetorial escalável",
        "uso": "Impressos, placas de obras, banners, camisetas e documentos oficiais.",
        "arquivo": "img/logo-sojapa-emblema.svg",
    },
    {
        "titulo": "Símbolo folha e bacia do Jacuí",
        "formato": "SVG vetorial puro",
        "uso": "Ícones de aplicativo, favicon, selos e sinalização ambiental.",
        "arquivo": "img/logo-sojapa-simbolo.svg",
    },
    {
        "titulo": "Emblema para fundos escuros",
        "formato": "SVG e PNG transparente",
        "uso": "Rodapés noturnos, projeções e materiais sobre fundo verde ou azul escuro.",
        "arquivo": "img/logo-sojapa-emblema-negativa.svg",
    },
    {
        "titulo": "Emblema em alta definição (Nano Banana)",
        "formato": "PNG com fundo transparente",
        "uso": "Redes sociais, apresentações em slides e edição rápida de imagens.",
        "arquivo": "img/logo-sojapa-emblema.png",
    },
]

PENDENCIAS_CONFIRMACAO = [
    "CNPJ, endereço da sede física, telefone e e-mail institucional oficial.",
    "Estatuto social, ata de fundação de 1999 e registros históricos anteriores a 2023.",
    "Procedimento formal de associação de voluntários e eventual chave Pix institucional.",
    "Pranchas técnicas e perspectivas do Projeto da Orla elaboradas pela Jacuhy Ambiental.",
]
