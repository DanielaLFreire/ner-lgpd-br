# =============================================================================
# CONSTANTES - CONFIGURAÇÕES DO SISTEMA
# =============================================================================

# Cores suaves para visualização (ideal para impressão e uso corporativo)
CORES_CATEGORIAS = {
    'Nome': '#fff3cd',           # Amarelo muito suave
    'CPF': '#f8d7da',            # Rosa muito suave
    'Email': '#d1ecf1',          # Azul muito suave
    'Telefone': '#fff3cd',       # Amarelo muito suave
    'Endereço': '#d4edda',       # Verde muito suave
    'CNPJ': '#e2e3e5',           # Cinza muito suave
    'RG': '#e2e3e5',             # Cinza muito suave
    'CEP': '#f8d7da',            # Rosa muito suave
    'Cartão de Crédito': '#f8d7da',  # Rosa muito suave
    'Data': '#d1ecf1',           # Azul muito suave
    'Localização': '#d4edda',    # Verde muito suave
    'Organização': '#fff3cd',    # Amarelo muito suave
    #'Moeda Brasileira': '#e2e3e5',   # Cinza muito suave
    'Conta Bancária': '#ff5722', # Laranja (mantido original)
    'PIS/PASEP': '#3f51b5',      # Azul (mantido original)
    'OAB': '#e1f5fe'             # Azul muito claro
}

# Cores vibrantes para visualização digital (melhor contraste visual)
CORES_VIBRANTES = {
    'Nome': '#FF6B6B',           # Vermelho vibrante
    'CPF': '#4ECDC4',            # Turquesa
    'Email': '#45B7D1',          # Azul vibrante
    'Telefone': '#96CEB4',       # Verde menta
    'Endereço': '#FFEAA7',       # Amarelo suave
    'CNPJ': '#DDA0DD',           # Plum
    'RG': '#98D8C8',             # Menta
    'CEP': '#F7DC6F',            # Amarelo dourado
    'Cartão de Crédito': '#F1948A',  # Salmão
    'Data': '#85C1E9',           # Azul claro
    'Localização': '#82E0AA',    # Verde claro
    'Organização': '#F8C471',    # Laranja claro
    'Moeda Brasileira': '#ff5722', # Laranja
    'Conta Bancária': '#FF7675',  # Vermelho coral
    'PIS/PASEP': '#6C5CE7',      # Roxo vibrante
    'OAB': '#00B894',             # Verde vibrante
    'Banco': '#fff3cd',           # Amarelo muito suave
    'Estado': '#d1ecf1',          # Azul muito suave
    'Capital': '#fff3cd',       # Amarelo muito suave
    'Instituição Federal': '#d4edda',       # Verde muito suave
    'Instituição Estadual': '#e2e3e5',           # Cinza muito suave
    'Empresa': '#3f51b5',      # Azul (mantido original)
    'Universidade/Ensino': '#e1f5fe',            # Azul muito claro
    'Cidade(SP)': '#fff3cd',       # Amarelo muito suave
}

# Níveis de sensibilidade dos dados (1 = baixo, 5 = alto)
NIVEIS_SENSIBILIDADE = {
    'CPF': 5,                    # Altamente sensível
    'CNPJ': 4,                   # Muito sensível
    'RG': 5,                     # Altamente sensível
    'Cartão de Crédito': 5,      # Altamente sensível
    'Conta Bancária': 5,         # Altamente sensível
    'PIS/PASEP': 4,              # Muito sensível
    'Email': 3,                  # Moderadamente sensível
    'Telefone': 3,               # Moderadamente sensível
    'CEP': 2,                    # Pouco sensível
    'Endereço': 3,               # Moderadamente sensível
    'Data': 1,                   # Baixa sensibilidade
    'Moeda Brasileira': 1,       # Baixa sensibilidade
    'Nome': 4,                   # Muito sensível
    'Localização': 2,            # Pouco sensível
    'Organização': 3,            # Moderadamente sensível
    'OAB': 4,                   # Muito sensível
    'Banco': 1,       # Baixa sensibilidade
    'Estado':  1,       # Baixa sensibilidade
    'Capital': 1,       # Baixa sensibilidade
    'Instituição Federal': 1,       # Baixa sensibilidade
    'Instituição Estadual' : 1,       # Baixa sensibilidade
    'Empresa': 1,       # Baixa sensibilidade
    'Universidade/Ensino': 1,       # Baixa sensibilidade
    'Cidade(SP)': 1       # Baixa sensibilidade
}

# Níveis de confiança base para detecção (0.0 = baixo, 1.0 = alto)
CONFIANCA_BASE = {
    'CPF': 0.9,                  # Alta confiança na detecção
    'CNPJ': 0.9,                 # Alta confiança na detecção
    'Email': 0.95,               # Muito alta confiança
    'Telefone': 0.8,             # Boa confiança
    'CEP': 0.85,                 # Boa confiança
    'RG': 0.75,                   # Confiança moderada
    'Cartão de Crédito': 0.85,   # Boa confiança
    'Moeda Brasileira': 0.9,     # Alta confiança
    'Data': 0.75,                # Confiança moderada
    'Endereço': 0.75,             # Confiança moderada
    'Conta Bancária': 0.8,       # Boa confiança
    'PIS/PASEP': 0.85,           # Boa confiança
    'Nome': 0.8,                 # Boa confiança
    'OAB': 0.9,                   # Alta confiança
    'Banco':  0.75,             # Confiança moderada
    'Estado':  0.9,                   # Alta confiança
    'Capital': 0.9,                   # Alta confiança
    'Instituição Federal':0.75,             # Confiança moderada
    'Instituição Estadual' :0.75,             # Confiança moderada
    'Empresa':0.75,             # Confiança moderada
    'Universidade/Ensino': 0.75,             # Confiança moderada
    'Cidade(SP)': 0.9,                   # Alta confiança
}

# Configurações de interface
CONFIGURACOES_UI = {
    'altura_maxima_texto': 400,   # Altura máxima do container de texto
    'linhas_por_pagina': 50,      # Linhas por página em listagens
    'colunas_legenda': 4,         # Número máximo de colunas na legenda
    'tamanho_fonte_texto': 14,    # Tamanho da fonte no texto destacado
    'padding_container': 20       # Padding interno dos containers
}

# Mensagens do sistema
MENSAGENS = {
    'erro_destaque': "Erro ao processar destaques",
    'erro_exibicao': "Erro ao exibir texto destacado",
    'nenhum_dado': "Nenhum dado selecionado para destaque",
    'processando': "Processando dados...",
    'concluido': "Processamento concluído"
}

sobrenomes_brasileiros = {
        'silva', 'santos', 'oliveira', 'souza', 'rodrigues', 'ferreira', 'freire',
        'alves', 'pereira', 'lima', 'gomes', 'ribeiro', 'carvalho', 'lopes',
        'almeida', 'soares', 'fernandes', 'vieira', 'barbosa', 'rocha', 'dias',
        'nascimento', 'araújo', 'melo', 'cardoso', 'machado', 'costa', 'martins',
        'jesus', 'campos', 'reis', 'moura', 'monteiro', 'freitas', 'ramos',
        'castro', 'correia', 'cunha', 'pinto', 'fonseca', 'teixeira', 'mendes',
        'morais', 'cavalcanti', 'pires', 'antunes', 'braga', 'batista', 'moreira',
        'tavares', 'farias', 'bezerra', 'miranda', 'aguiar', 'brito', 'paiva',
        'macedo', 'araujo', 'queiroz', 'siqueira', 'neves', 'barros', 'coelho',
        'meireles', 'valentim', 'figueiredo', 'bastos', 'amaral', 'dantas', 'fontes',
        'serra', 'sales', 'saraiva', 'menezes', 'abreu', 'bandeira', 'goulart',
        'guerra', 'lacerda', 'mattos', 'passos', 'prado', 'quintana', 'rezende',
        'saldanha', 'sampaio', 'teles', 'torres', 'viana', 'xavier', 'zanetti', 'junior', 'filho', 'neto',
        
        # Sobrenomes adicionais comuns no Brasil
        'andrade', 'assunção', 'ávila', 'azevedo', 'borges', 'brandão', 'bueno',
        'calixto', 'camargo', 'cândido', 'carneiro', 'cerqueira', 'chagas', 'duarte',
        'esteves', 'faria', 'flores', 'fogaça', 'galvão', 'garcia', 'godoy',
        'guedes', 'guimarães', 'henriques', 'leal', 'leite', 'magalhães', 'marques',
        'medeiros', 'mesquita', 'moreno', 'nogueira', 'novais', 'pacheco', 'paz',
        'pessoa', 'porto', 'ramos', 'rangel', 'reis', 'rocha', 'santana', 'senna',
        'silva', 'simões', 'taveira', 'toledo', 'vargas', 'vasconcellos', 'vaz',
        'ventura', 'vidal', 'vilela', 'xavier', 'ximenes', 'zago', 'zimmermann',
        
        # Sobrenomes de origem italiana (comuns no Brasil)
        'alberti', 'antonelli', 'bacci', 'barbieri', 'bernardi', 'bianchi', 'bruno',
        'carbone', 'colombo', 'conti', 'de luca', 'ferrari', 'fontana', 'franco',
        'galli', 'greco', 'leone', 'lombardi', 'mancini', 'marchetti', 'mariani',
        'marino', 'martinelli', 'mazza', 'moretti', 'palma', 'parisi', 'pellegrini',
        'ricci', 'rinaldi', 'romano', 'rossi', 'russo', 'santoro', 'serra', 'testa',
        'villa', 'vitale', 'volpe',
        
        # Sobrenomes de origem alemã (comuns no Brasil)
        'becker', 'braun', 'fischer', 'hoffmann', 'klein', 'koch', 'krause',
        'lange', 'lehmann', 'meyer', 'mueller', 'neumann', 'richter', 'schmidt',
        'schneider', 'schulz', 'wagner', 'weber', 'weiss', 'wolf', 'zimmer',
        
        # Sobrenomes de origem japonesa (comuns no Brasil)
        'fujiwara', 'hayashi', 'ikeda', 'ishikawa', 'ito', 'kato', 'kobayashi',
        'matsumoto', 'nakamura', 'sato', 'suzuki', 'takahashi', 'tanaka', 'watanabe',
        'yamamoto', 'yamazaki', 'yoshida',
        
        # Sobrenomes de origem árabe/libanesa (comuns no Brasil)
        'abdalla', 'abraham', 'assad', 'cury', 'fares', 'haddad', 'hayek', 'jorge',
        'karam', 'maluf', 'mansur', 'nader', 'nassar', 'said', 'salim', 'simão',
        'tuma', 'zacarias',
        
        # Sobrenomes compostos ou com preposições
        'da costa', 'da cunha', 'da rosa', 'da silva', 'de almeida', 'de andrade',
        'de castro', 'de jesus', 'de lima', 'de melo', 'de oliveira', 'de paula',
        'de souza', 'do carmo', 'do nascimento', 'dos anjos', 'dos reis', 'dos santos',
        
        # Outros sobrenomes brasileiros regionais
        'alencar', 'assunção', 'bahia', 'belém', 'brasil', 'ceará', 'goiás',
        'maranhão', 'minas', 'pará', 'paraná', 'pernambuco', 'piauí', 'rio',
        'santa', 'são', 'sergipe', 'tocantins',
        
        # Sobrenomes indígenas brasileiros
        'cauã', 'iara', 'jaci', 'juraci', 'kauã', 'maiara', 'raoni', 'tainá',
        'ubirajara', 'yara',
        
        # Sobrenomes menos comuns mas presentes
        'acosta', 'aguirre', 'albano', 'alcântara', 'amorim', 'anjos', 'apolinário',
        'aragão', 'assis', 'ataíde', 'austregésilo', 'baldoino', 'barreto', 'basto',
        'bernardes', 'bittencourt', 'boaventura', 'botelho', 'brasil', 'caetano',
        'caldas', 'caldeira', 'calheiros', 'câmara', 'canedo', 'capeletti', 'cardona',
        'carneiro', 'casanova', 'castilho', 'cavalcante', 'chaves', 'cirilo', 'coimbra',
        'cordeiro', 'cortês', 'coutinho', 'cruz', 'damasceno', 'delfino', 'della',
        'delpino', 'drummond', 'espírito', 'evangelista', 'fagundes', 'falcão',
        'ferraz', 'figueira', 'filho', 'fonseca', 'formiga', 'fortunato', 'fragoso',
        'francisco', 'galindo', 'garção', 'gaspar', 'gentil', 'giraldo', 'gonçalves',
        'gouveia', 'graciano', 'gregório', 'grimaldi', 'gusmão', 'herculano', 'horta',
        'húngaro', 'ibiapina', 'inácia', 'jacinto', 'jatobá', 'joão', 'josé',
        'junqueira', 'lafayette', 'lamego', 'landim', 'lavrador', 'leitão', 'lenzi',
        'lobato', 'lobo', 'lucena', 'ludgero', 'luxemburgo', 'lyra', 'macedônio',
        'madeira', 'magno', 'maia', 'malta', 'mamede', 'manoel', 'marabá', 'marcelo',
        'marcos', 'marinho', 'matos', 'maurício', 'maximiano', 'medina', 'melquíades',
        'milagres', 'milhomem', 'moreira', 'müller', 'negrão', 'neto', 'nóbrega',
        'noronha', 'omena', 'ornelas', 'otávio', 'paes', 'palácio', 'palmeira',
        'paranhos', 'paraíso', 'parente', 'patrício', 'pavão', 'pedrosa', 'penha',
        'pequeno', 'perdigão', 'perez', 'peters', 'pimentel', 'pinheiro', 'pires',
        'pitanga', 'plaza', 'policarpo', 'pompeu', 'portela', 'portugal', 'proença',
        'quaresma', 'quevedo', 'rabelo', 'rafael', 'raposo', 'rebelo', 'ricardo',
        'rios', 'roberto', 'rodrigo', 'rosário', 'rubim', 'sacramento', 'salazar',
        'salvador', 'samuel', 'sandro', 'seabra', 'sebastião', 'sérgio', 'severino',
        'silveira', 'souto', 'souza', 'teixiera', 'teodoro', 'thomaz', 'tibério',
        'toledo', 'tomé', 'torquato', 'trajano', 'trindade', 'uchoa', 'ulhoa',
        'valença', 'valadares', 'valente', 'valle', 'veloso', 'veríssimo', 'vicente',
        'vilhena', 'washington', 'wellington', 'werneck', 'wilton', 'xavier', 'ximenes',
        'yves', 'zacarias', 'zarur', 'zenóbio'
    }


# Bancos brasileiros
bancos_brasileiros = {
    'banco do brasil', 'bb', 'caixa econômica federal', 'caixa', 'cef',
    'bradesco', 'itaú', 'itau', 'santander', 'nubank', 'inter', 'banco inter',
    'btg pactual', 'safra', 'banco safra', 'votorantim', 'banrisul',
    'banco de brasília', 'bdb', 'sicredi', 'unicred', 'banco original',
    'c6 bank', 'banco pan', 'banco bmg', 'banco daycoval', 'banco pine',
    'banco modal', 'banco mercantil', 'banco fibra', 'banco topázio',
    'banco bv', 'banco bmf', 'banco abc', 'banco credit suisse',
    'hsbc', 'banco do nordeste', 'bnb', 'banco da amazônia', 'basa'
}

# Instituições públicas federais
instituicoes_federais = {
    'receita federal', 'ibama', 'anvisa', 'anatel', 'aneel', 'anp', 'ans',
    'bacen', 'banco central', 'cvm', 'susep', 'inss', 'fgts', 'pis', 'pasep',
    'ibge', 'incra', 'funai', 'iphan', 'icmbio', 'inca', 'fiocruz',
    'embrapa', 'inpe', 'cnpq', 'capes', 'finep', 'bndes', 'serpro',
    'datasus', 'detran', 'polícia federal', 'pf', 'polícia rodoviária federal',
    'prf', 'exército brasileiro', 'marinha do brasil', 'força aérea brasileira',
    'fab', 'ministério da fazenda', 'ministério da saúde', 'ministério da educação',
    'mec', 'ministério da justiça', 'ministério do trabalho', 'ministério público federal',
    'mpf', 'advocacia geral da união', 'agu', 'tribunal de contas da união',
    'tcu', 'supremo tribunal federal', 'stf', 'superior tribunal de justiça',
    'stj', 'tribunal superior eleitoral', 'tse', 'tribunal superior do trabalho',
    'tst', 'conselho nacional de justiça', 'cnj'
}

# Instituições estaduais comuns
instituicoes_estaduais = {
    'secretaria de estado', 'secretaria estadual', 'governo do estado',
    'assembleia legislativa', 'tribunal de justiça', 'tj', 'ministério público estadual',
    'mpe', 'defensoria pública', 'polícia militar', 'pm', 'polícia civil',
    'pc', 'corpo de bombeiros', 'cbm', 'procon', 'junta comercial',
    'receita estadual', 'sefaz', 'secretaria da fazenda'
}

# Universidades e instituições de ensino
universidades = {
    'universidade de são paulo', 'usp', 'universidade estadual de campinas',
    'unicamp', 'universidade estadual paulista', 'unesp', 'universidade federal',
    'ufmg', 'ufrj', 'ufrgs', 'ufsc', 'ufpr', 'ufpe', 'ufba', 'ufc', 'ufg',
    'unb', 'ufam', 'ufpa', 'ufal', 'ufes', 'ufms', 'ufmt', 'ufs', 'ufpb',
    'ufrn', 'ufpi', 'ufma', 'ufac', 'unifesp', 'unifei', 'fatec', 'etec',
    'instituto federal', 'ifsp', 'ifrj', 'ifmg', 'cefet', 'senai', 'senac',
    'sesi', 'sebrae'
}

# Empresas estatais e grandes empresas brasileiras
empresas_grandes = {
    'petrobras', 'vale', 'correios', 'eletrobras', 'sabesp', 'cemig',
    'copel', 'celesc', 'banco do brasil', 'caixa econômica',
    'infraero', 'embraer', 'jbs', 'brf', 'ambev', 'ultrapar',
    'magazine luiza', 'via varejo', 'lojas americanas', 'mercado livre',
    'gerdau', 'usiminas', 'csn', 'suzano', 'klabin', 'fibria',
    'telefônica', 'vivo', 'tim', 'claro', 'oi', 'net', 'sky',
    'globo', 'sbt', 'record', 'band', 'tv cultura'
}

# Sufixos empresariais
sufixos_empresariais = {
    'ltda', 'me', 'mei', 'eireli', 's.a.', 'sa', 's/a', 'sociedade anônima',
    'sociedade limitada', 'empresa individual', 'microempresa',
    'empresa de pequeno porte', 'epp', 'cooperativa', 'fundação',
    'instituto', 'associação', 'organização', 'ong', 'oscip'
}

indicadores_organizacao = [
                'empresa', 'companhia', 'corporação', 'holding', 'grupo',
                'banco', 'instituição', 'fundação', 'instituto', 'associação',
                'cooperativa', 'sindicato', 'federação', 'confederação',
                'ministério', 'secretaria', 'tribunal', 'conselho',
                'agência', 'autarquia', 'departamento', 'diretoria'
            ]

# Estados brasileiros
estados_brasileiros = {
    'acre', 'alagoas', 'amapá', 'amazonas', 'bahia', 'ceará', 'distrito federal',
    'espírito santo', 'goiás', 'maranhão', 'mato grosso', 'mato grosso do sul',
'minas gerais', 'pará', 'paraíba', 'paraná', 'pernambuco', 'piauí',
'minas gerais', 'pará', 'paraíba', 'paraná', 'pernambuco', 'piauí',
    'rio de janeiro', 'rio grande do norte', 'rio grande do sul', 'rondônia',
    'roraima', 'santa catarina', 'são paulo', 'sergipe', 'tocantins'
}

# Siglas dos estados
siglas_estados = {
    'ac', 'al', 'ap', 'am', 'ba', 'ce', 'df', 'es', 'go', 'ma', 'mt', 'ms',
    'mg', 'pa', 'pb', 'pr', 'pe', 'pi', 'rj', 'rn', 'rs', 'ro', 'rr', 'sc',
    'sp', 'se', 'to'
}

# Capitais brasileiras
capitais_brasileiras = {
    'rio branco', 'maceió', 'macapá', 'manaus', 'salvador', 'fortaleza',
    'brasília', 'vitória', 'goiânia', 'são luís', 'cuiabá', 'campo grande',
    'belo horizonte', 'belém', 'joão pessoa', 'curitiba', 'recife', 'teresina',
    'rio de janeiro', 'natal', 'porto alegre', 'porto velho', 'boa vista',
    'florianópolis', 'são paulo', 'aracaju', 'palmas'
}

# Principais cidades do estado de São Paulo
cidades_sp = {
    'adamantina', 'águas de lindóia', 'alphaville', 'americana', 'amparo',
    'araçatuba', 'araraquara', 'araras', 'arujá', 'assis', 'atibaia',
    'avaré', 'barretos', 'barueri', 'bauru', 'bebedouro', 'botucatu',
    'bragança paulista', 'brooklin', 'campinas', 'campos do jordão',
    'caraguatatuba', 'carapicuíba', 'casa verde', 'catanduva', 'caxias do sul',
    'cotia', 'cubatão', 'diadema', 'embu das artes', 'ferraz de vasconcelos',
    'franca', 'franco da rocha', 'garulhos', 'guaratinguetá', 'guarujá',
    'guarulhos', 'hortolândia', 'ibirapuera', 'indaiatuba', 'ipanema',
    'itapecerica da serra', 'itapetininga', 'itapevi', 'itaquaquecetuba',
    'itu', 'jaboticabal', 'jacareí', 'jandira', 'jaú', 'jundiaí',
    'limeira', 'lins', 'lorena', 'marília', 'matão', 'mauá', 'mogi das cruzes',
    'mogi guaçu', 'mogi mirim', 'nova odessa', 'osasco', 'ourinhos',
    'piracicaba', 'presidente prudente', 'ribeirão pires', 'ribeirão preto',
    'rio claro', 'santos', 'são bernardo do campo', 'são caetano do sul',
    'são carlos', 'são josé do rio preto', 'são josé dos campos',
    'são paulo', 'são vicente', 'sorocaba', 'sumaré', 'suzano',
    'taboão da serra', 'taubaté', 'ubatuba', 'valinhos', 'vinhedo',
    'votuporanga'
}

indicadores_lugar = [
    'cidade', 'município', 'vila', 'bairro', 'distrito', 'região',
    'centro', 'zona', 'jardim', 'parque', 'praia', 'serra', 'vale'
]

siglas_conhecidas = {'bb', 'cef', 'usp', 'cnj', 'stf', 'stj', 'tse', 'tst', 'mpf', 'agu', 'tcu', 'fab', 'mec', 'pf', 'prf', 'pm', 'pc', 'cbm'}
            

PALAVRA_LIMPA = ['email', 'telefone', 'celular', 'fone', 'fax', 'rua', 'avenida', 'bloco', 'travessa',
                                  'danos', 'morais', 'senhor', 'doutor', 'vossa', 'excelência', 'juiz', 'pessoas', 
                                  'jurídicas', 'gratuidade', 'processual', 'fatos', 'direito', 'constituição',
                                  'federal', 'desembargador', 'apelação', 'civil', 'cível', 'parte', 'autora', 'réu',
                                  'valores', 'controversos', 'incontroversos',  'valor', 'controverso', 'incontroverso',
                                  'cadastro', 'nacional', 'juros', 'contratados', 'órgão', 'jugador', 'pedidos', 'prova',
                                  'aplilcados', 'reais','código', 'superior', 'carta', 'magna', 'tribunal', 'supremo', 
                                  'nossa', 'autor', 'recorrido', 'recorrente', 'requerido', 'requerente', 'dispositivos', 'extrajudiciais', 'bairro', 'são paulo', 'minas gerais',
                                  'mato grosso', 'praça', 'segunda', 'câmera', 'primeira', 'terceira', 'relator', 'relatora', 'ministro', 'ministra']


# Faixas válidas do CEP brasileiro por região
faixas_CEPs = [
        # Região Sudeste
        (1000000, 19999999, ['SP']),
        (20000000, 28999999, ['RJ', 'ES']),
        (30000000, 39999999, ['MG']),
        
        # Região Nordeste
        (40000000, 48999999, ['BA', 'SE']),
        (49000000, 49999999, ['BA']),
        (50000000, 56999999, ['PE']),
        (57000000, 57999999, ['AL']),
        (58000000, 58999999, ['PB']),
        (59000000, 59999999, ['RN']),
        (60000000, 63999999, ['CE']),
        (64000000, 64999999, ['PI']),
        (65000000, 65999999, ['MA']),
        
        # Região Centro-Oeste
        (70000000, 72999999, ['DF']),
        (73000000, 73999999, ['TO']),
        (74000000, 76999999, ['GO']),
        (78000000, 78999999, ['MT']),
        (79000000, 79999999, ['MS']),
        
        # Região Sul
        (80000000, 87999999, ['PR']),
        (88000000, 89999999, ['SC']),
        (90000000, 99999999, ['RS']),
        
        # Região Norte
        (68000000, 68999999, ['AC']),
        (69000000, 69999999, ['AM', 'RR']),
        (66000000, 68999999, ['AP']),
        (77000000, 77999999, ['RO']),
]