import regex as re  # Mudança principal: usar regex ao invés de re
import streamlit as st
from config.constants import CONFIANCA_BASE, NIVEIS_SENSIBILIDADE, PALAVRA_LIMPA
from config.constants import bancos_brasileiros, instituicoes_federais, instituicoes_estaduais, sobrenomes_brasileiros
from config.constants import empresas_grandes, sufixos_empresariais, universidades, indicadores_organizacao, siglas_conhecidas
from config.constants import estados_brasileiros, siglas_estados, capitais_brasileiras, cidades_sp, indicadores_lugar
from core.validation.validators import validar_dado_por_tipo


# =============================================================================
# DETECÇÃO - EXPRESSÕES REGULARES
# =============================================================================


def identificar_dados_sensiveis_regex(texto, confianca_minima=0.75):
    """Identifica dados sensíveis usando regex"""
    if not texto or not texto.strip():
        return []


    # Padrões otimizados com regex (melhor suporte Unicode)
    padroes_regex = {
        'CPF': r'\b\d{3}\s*\.?\s*\d{3}\s*\.?\s*\d{3}\s*-?\s*\d{2}\b',
        'CNPJ': r'\b\d{2}\s*\.?\s*\d{3}\s*\.?\s*\d{3}\s*/?\s*\d{4}\s*-?\s*\d{2}\b',
        'RG': r"\bRG\s*:?\s*(?:N[ºº°]?|n[ºº°]?|número)?\s*(\d{1,3}(?:\.\d{2,3}){2}-?[0-9Xx]|\d{5,9}-?[0-9Xx])\b",
        'Email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
        'Telefone': r'\b(?:\+55\s*)?(?:\(?\d{2}\)?\s*)?(?:9\s*)?\d{4,5}[-\s]?\d{4}\b',
        'CEP': r'\b(?:(?:CEP|Cep|cep)\s*:?\s*)?(\d{2}[\.\s]?\d{3}[\s\.-]*\d{3})\b',
        # Regex para datas brasileiras - melhor com Unicode
        'Data': r'(?:[0-3]?[0-9])(?:º|°)?\s+de\s+(?:janeiro|jan\.?|fevereiro|fev\.?|março|mar\.?|abril|abr\.?|maio|mai\.?|junho|jun\.?|julho|jul\.?|agosto|ago\.?|setembro|set\.?|outubro|out\.?|novembro|nov\.?|dezembro|dez\.?)\s+de\s+(?:19|20)\d{2}|(?:0?[1-9]|[12]\d|3[01])\s*[\/\-\.]\s*(?:0?[1-9]|1[0-2])\s*[\/\-\.]\s*(?:19|20)\d{2}|(?:19|20)\d{2}\s*-\s*(?:0?[1-9]|1[0-2])\s*-\s*(?:0?[1-9]|[12]\d|3[01])|(?:0?[1-9]|[12]\d|3[01])\s*[\/\-\.]\s*(?:0?[1-9]|1[0-2])\s*[\/\-\.]\s*\d{2}',
        'Cartão de Crédito': r'\b\d{4}\s*\d{4}\s*\d{4}\s*\d{4}\b',
        'Endereço': r'(?i)\b(?:Rua|R\.|Avenida|Av\.|Alameda|Travessa|Praça|Largo)\s+(?:das?|dos?|de|do)?\s*(?:[\p{L}]+[\s\.]?){1,6}(?:,\s*(?:n[ºº°]?\s*)?\d+)?(?:,\s*(?:apto?|apartamento|sala|andar)\s*\d+)?',
        'Conta Bancária': r'\b(?:Agência|Ag\.?)\s*:?\s*\d{4}-?\d?\s*(?:Conta|C/C|CC)?\s*:?\s*\d{4,8}-?\d?\b',
        'PIS/PASEP': r'\b\d{3}\s*\.?\s*\d{5}\s*\.?\s*\d{2}\s*-?\s*\d\b',
        'Moeda Brasileira': r'R(?:\$|&#36;)\s?\d{1,3}(?:\.\d{3})*(?:,\d{2})?',
        'OAB': r'\bOAB\s*[\/\-]?\s*[A-Z]{2}\s*[\/\-]?\s*\d{1,3}\.?\d{3}(?:\/[A-Z])?\b|\b\d{1,3}\.?\d{3}(?:\/[A-Z])?\s*[\/\-]?\s*[A-Z]{2}\b'
    }

   
    dados_encontrados = []
    posicoes_ocupadas = set()


    # Processando padrões regulares
    for tipo_dado, padrao in padroes_regex.items():
        matches = re.finditer(padrao, texto, re.IGNORECASE)

        for match in matches:
            inicio, fim = match.span()
            valor = match.group().strip()

            if any(pos in range(inicio, fim) for pos in posicoes_ocupadas):
                continue

            if not validar_dado_por_tipo(tipo_dado, valor):
                continue

            confianca_atual = CONFIANCA_BASE.get(tipo_dado, 0.8)
            if confianca_atual < confianca_minima:
                continue

            posicoes_ocupadas.update(range(inicio, fim))

            dados_encontrados.append({
                'tipo': tipo_dado,
                'valor': valor,
                'posicao_inicio': inicio,
                'posicao_fim': fim,
                'confianca': confianca_atual,
                'sensibilidade': NIVEIS_SENSIBILIDADE.get(tipo_dado, 2),
                'fonte': 'REGEX'
            })
           
    return sorted(dados_encontrados, key=lambda x: x['posicao_inicio'])


def identificar_nomes_proprios(texto, confianca_minima=0.75):
    """Identifica nomes próprios"""
    dados_encontrados = []

    # Padrão otimizado para nomes com melhor suporte Unicode
    padrao_nomes = r'\b\p{Lu}\p{Ll}{1,}(?:\s+(?:da|de|do|dos|das|e)\s+)?(?:\s+\p{Lu}\p{Ll}{1,}){1,4}\b'

    for match in re.finditer(padrao_nomes, texto):
        nome_candidato = match.group().strip()
        palavras = nome_candidato.split()

        if len(palavras) < 2 or len(palavras) > 5:
            continue

        nome_valido = True
        for palavra in palavras:
            palavra_limpa = palavra.lower()

            if palavra_limpa in ['da', 'de', 'do', 'dos', 'das', 'e']:
                continue

            if (len(palavra_limpa) < 2 or
                re.search(r'\d', palavra) or
                palavra.upper() in ['CPF', 'CNPJ', 'RG', 'PDF', 'LTDA', 'SA', 'ME', 'OAB', 'CRM', 'AV', 'CEP'] or
                palavra_limpa in PALAVRA_LIMPA):
                nome_valido = False
                break

        if nome_valido:
            tem_sobrenome_comum = any(palavra.lower() in sobrenomes_brasileiros for palavra in palavras)
            confianca = 0.85 if tem_sobrenome_comum else 0.70

            if confianca < confianca_minima:
                continue

            dados_encontrados.append({
                'tipo': 'Nome',
                'valor': nome_candidato,
                'posicao_inicio': match.start(),
                'posicao_fim': match.end(),
                'confianca': confianca,
                'sensibilidade': 4,
                'fonte': 'REGEX_NOMES'
            })

    return dados_encontrados



def identificar_localizacoes_brasileiras(texto, confianca_minima=0.75):
    """Identifica localizações brasileiras incluindo estados, capitais e cidades de SP"""
    dados_encontrados = []


    # Padrão otimizado para localizações com melhor suporte Unicode
    padrao_localizacoes = r'\b\p{Lu}\p{Ll}{1,}(?:\s+(?:da|de|do|dos|das|e)\s+)?(?:\s+\p{Lu}\p{Ll}{1,}){0,4}\b'


    # Buscar localizações no texto
    for match in re.finditer(padrao_localizacoes, texto):
        localizacao_candidata = match.group().strip()
        localizacao_lower = localizacao_candidata.lower()


        # Verificar se é uma sigla de estado (padrão específico)
        if re.match(r'^[A-Z]{2}$', localizacao_candidata) and localizacao_lower in siglas_estados:
            dados_encontrados.append({
                'tipo': 'Estado (Sigla)',
                'valor': localizacao_candidata.upper(),
                'posicao_inicio': match.start(),
                'posicao_fim': match.end(),
                'confianca': 0.95,
                'sensibilidade': 3,
                'fonte': 'SIGLA_ESTADO'
            })
            continue


        # Verificar comprimento mínimo e máximo
        palavras = localizacao_candidata.split()
        if len(palavras) > 5 or len(localizacao_candidata) < 3:
            continue


        # Filtrar palavras inválidas
        localizacao_valida = True
        for palavra in palavras:
            palavra_limpa = palavra.lower()

            if palavra_limpa in ['da', 'de', 'do', 'dos', 'das', 'e']:
                continue

            if (len(palavra_limpa) < 2 or
                re.search(r'\d', palavra) or
                palavra.upper() in ['CPF', 'CNPJ', 'RG', 'PDF', 'LTDA', 'SA', 'ME', 'OAB', 'CRM'] or
                palavra_limpa in ['email', 'telefone', 'celular', 'fone', 'fax', 'www', 'http', 'https']):
                localizacao_valida = False
                break

        if not localizacao_valida:
            continue

        # Determinar tipo e confiança
        tipo_localizacao = None
        confianca = 0.0

        if localizacao_lower in estados_brasileiros:
            tipo_localizacao = 'Estado'
            confianca = 0.95
        elif localizacao_lower in capitais_brasileiras:
            tipo_localizacao = 'Capital'
            confianca = 0.90
        elif localizacao_lower in cidades_sp:
            tipo_localizacao = 'Cidade (SP)'
            confianca = 0.85
        else:
            # Verificar se parece com nome de lugar (heurísticas)
           
            texto_contexto = texto[max(0, match.start()-50):min(len(texto), match.end()+50)].lower()
           
            tem_indicador = any(indicador in texto_contexto for indicador in indicadores_lugar)
           
            if tem_indicador or (len(palavras) >= 2 and any(p.lower() in ['santo', 'santa', 'são'] for p in palavras)):
                tipo_localizacao = 'Localização'
                confianca = 0.70

        if tipo_localizacao and confianca >= confianca_minima:
            dados_encontrados.append({
                'tipo': tipo_localizacao,
                'valor': localizacao_candidata,
                'posicao_inicio': match.start(),
                'posicao_fim': match.end(),
                'confianca': confianca,
                'sensibilidade': 3,
                'fonte': 'REGEX_LOCALIZACOES'
            })

    return dados_encontrados


def identificar_organizacoes_brasileiras(texto, confianca_minima=0.75):
    """Identifica organizações brasileiras incluindo bancos, instituições públicas e empresas"""
    dados_encontrados = []

    # Padrão otimizado para organizações com melhor suporte Unicode
    padrao_organizacoes = r'\b\p{Lu}\p{Ll}{1,}(?:\s+(?:da|de|do|dos|das|e|&)\s+)?(?:\s+[\p{Lu}\p{Ll}0-9][\p{Ll}0-9]{0,}){0,6}\b'

    for match in re.finditer(padrao_organizacoes, texto):
        organizacao_candidata = match.group().strip()
        organizacao_lower = organizacao_candidata.lower()

        # Verificar se é uma sigla conhecida (2-5 caracteres)
        if re.match(r'^[A-Z]{2,5}$', organizacao_candidata):
            if organizacao_lower in siglas_conhecidas:
                dados_encontrados.append({
                    'tipo': 'Organização (Sigla)',
                    'valor': organizacao_candidata.upper(),
                    'posicao_inicio': match.start(),
                    'posicao_fim': match.end(),
                    'confianca': 0.90,
                    'sensibilidade': 2,
                    'fonte': 'SIGLA_ORGANIZACAO'
                })
                continue

        palavras = organizacao_candidata.split()
        if len(palavras) > 7 or len(organizacao_candidata) < 3:
            continue

        # Filtrar palavras inválidas
        organizacao_valida = True
        for palavra in palavras:
            palavra_limpa = palavra.lower()

            if palavra_limpa in ['da', 'de', 'do', 'dos', 'das', 'e', '&']:
                continue

            if (len(palavra_limpa) < 2 or
                palavra_limpa in ['email', 'telefone', 'celular', 'fone', 'fax', 'www', 'http', 'https']):
                organizacao_valida = False
                break

        if not organizacao_valida:
            continue

        # Determinar tipo e confiança
        tipo_organizacao = None
        confianca = 0.0

        if organizacao_lower in bancos_brasileiros:
            tipo_organizacao = 'Banco'
            confianca = 0.95
        elif organizacao_lower in instituicoes_federais:
            tipo_organizacao = 'Instituição Federal'
            confianca = 0.95
        elif organizacao_lower in instituicoes_estaduais:
            tipo_organizacao = 'Instituição Estadual'
            confianca = 0.90
        elif organizacao_lower in universidades:
            tipo_organizacao = 'Universidade/Ensino'
            confianca = 0.90
        elif organizacao_lower in empresas_grandes:
            tipo_organizacao = 'Empresa'
            confianca = 0.85
        else:
            # Verificar sufixos empresariais
            tem_sufixo = any(sufixo in organizacao_lower for sufixo in sufixos_empresariais)
           
            # Verificar indicadores contextuais
            texto_contexto = texto[max(0, match.start()-50):min(len(texto), match.end()+50)].lower()
            tem_indicador = any(indicador in texto_contexto for indicador in indicadores_organizacao)
           
            # Verificar padrões típicos de organizações
            tem_padrao_organizacao = (
                any(palavra.lower() in ['banco', 'empresa', 'instituto', 'fundação', 'associação', 'cooperativa'] for palavra in palavras) or
                re.search(r'\b(grupo|cia|corp|holding)\b', organizacao_lower) or
                tem_sufixo
            )

            if tem_padrao_organizacao or tem_indicador or tem_sufixo:
                if tem_sufixo:
                    tipo_organizacao = 'Empresa'
                    confianca = 0.85
                elif any(palavra.lower() in ['banco', 'caixa'] for palavra in palavras):
                    tipo_organizacao = 'Banco'
                    confianca = 0.80
                elif any(palavra.lower() in ['universidade', 'faculdade', 'instituto', 'colégio'] for palavra in palavras):
                    tipo_organizacao = 'Universidade/Ensino'
                    confianca = 0.80
                elif any(palavra.lower() in ['ministério', 'secretaria', 'tribunal', 'conselho'] for palavra in palavras):
                    tipo_organizacao = 'Instituição Pública'
                    confianca = 0.80
                else:
                    tipo_organizacao = 'Organização'
                    confianca = 0.70

        if tipo_organizacao and confianca >= confianca_minima:
            dados_encontrados.append({
                'tipo': tipo_organizacao,
                'valor': organizacao_candidata,
                'posicao_inicio': match.start(),
                'posicao_fim': match.end(),
                'confianca': confianca,
                'sensibilidade': 2,
                'fonte': 'REGEX_ORGANIZACOES'
            })

    return dados_encontrados