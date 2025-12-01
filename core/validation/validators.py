import re
from typing import Optional, Dict
from datetime import datetime
from config.constants import faixas_CEPs

# =============================================================================
# FUNÇÕES DE VALIDAÇÃO
# =============================================================================

def validar_cpf(cpf):
    """Valida CPF"""
    numeros = re.sub(r'\D', '', cpf)

    if len(numeros) != 11 or numeros == numeros[0] * 11:
        return False

    def calcular_digito(numeros, peso_inicial):
        soma = sum(int(num) * peso for num, peso in zip(numeros, range(peso_inicial, 1, -1)))
        resto = soma % 11
        return 0 if resto < 2 else 11 - resto

    digito1 = calcular_digito(numeros[:9], 10)
    digito2 = calcular_digito(numeros[:10], 11)

    return numeros[-2:] == f"{digito1}{digito2}"

def validar_cnpj(cnpj):
    """Valida CNPJ"""
    numeros = re.sub(r'\D', '', cnpj)

    if len(numeros) != 14 or numeros == numeros[0] * 14:
        return False

    def calcular_digito_cnpj(numeros, pesos):
        soma = sum(int(num) * peso for num, peso in zip(numeros, pesos))
        resto = soma % 11
        return 0 if resto < 2 else 11 - resto

    pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    pesos2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]

    digito1 = calcular_digito_cnpj(numeros[:12], pesos1)
    digito2 = calcular_digito_cnpj(numeros[:13], pesos2)

    return numeros[-2:] == f"{digito1}{digito2}"

def validar_email(email):
    """Valida email"""
    if email.count('@') != 1:
        return False

    local, dominio = email.split('@')

    if not local or not dominio or len(local) > 64 or len(dominio) > 253:
        return False

    if not re.match(r'^[A-Za-z0-9._%+-]+$', local):
        return False

    if not re.match(r'^[A-Za-z0-9.-]+$', dominio) or '.' not in dominio:
        return False

    return True

def validar_telefone(telefone):
    """Valida telefone brasileiro"""
    numeros = re.sub(r'\D', '', telefone)

    if len(numeros) < 10 or len(numeros) > 13:
        return False

    if numeros.startswith('55'):
        numeros = numeros[2:]

    if len(set(numeros)) < 3:
        return False

    if len(numeros) >= 10:
        ddd = int(numeros[:2])
        if not (11 <= ddd <= 99):
            return False

    return True

def validar_cartao_credito(cartao):
    """Valida cartão de crédito usando algoritmo de Luhn"""
    numeros = re.sub(r'\D', '', cartao)

    if len(numeros) != 16:
        return False

    def luhn_check(num_str):
        total = 0
        reverse_digits = num_str[::-1]

        for i, digit in enumerate(reverse_digits):
            n = int(digit)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n = n // 10 + n % 10
            total += n

        return total % 10 == 0

    return luhn_check(numeros)


def validar_rg(rg):
    """Valida RG brasileiro"""
    numeros = re.sub(r'[^\dX]', '', rg.upper())

    if len(numeros) < 8 or len(numeros) > 10:
        return False

    numeros_sem_dv = numeros[:-1]
    if len(set(numeros_sem_dv)) < 2:
        return False

    return True


def validar_oab(oab):
    """Valida registro OAB em formatos variados"""
    oab_limpo = oab.upper().strip()

    # Regex para capturar número, UF e possível sufixo (ex: /A)
    padrao = re.compile(
        r'\b(?:OAB\s*[\/\-]?)?\s*([A-Z]{2})\s*[\/\-]?\s*(\d{1,3}\.?\d{3})(?:\/[A-Z])?\b'
    )

    match = padrao.search(oab_limpo)
    if not match:
        return False

    uf = match.group(1)
    ufs_validas = {
        'AC', 'AL', 'AP', 'AM', 'BA', 'CE', 'DF', 'ES', 'GO',
        'MA', 'MT', 'MS', 'MG', 'PA', 'PB', 'PR', 'PE', 'PI',
        'RJ', 'RN', 'RS', 'RO', 'RR', 'SC', 'SP', 'SE', 'TO'
    }

    return uf in ufs_validas


def validar_data(data):
    """Valida data em formatos numéricos e por extenso"""
    try:
        data = data.strip()

        # Tenta validar formatos numéricos comuns
        data_limpa = re.sub(r'[\/\-.]', '/', data)
        partes = data_limpa.split('/')
        if len(partes) == 3:
            dia, mes, ano = map(int, partes)
            if not (1 <= dia <= 31 and 1 <= mes <= 12 and 1900 <= ano <= 2055):
                return False
            datetime(ano, mes, dia)
            return True

        # Tenta validar data por extenso: "05 de fevereiro de 2021"
        match = re.match(
            r'(?i)\b(\d{1,2})\s+de\s+'
            r'(janeiro|fevereiro|março|abril|maio|junho|julho|agosto|'
            r'setembro|outubro|novembro|dezembro)\s+de\s+(\d{4})\b',
            data
        )
        if match:
            dia = int(match.group(1))
            mes_nome = match.group(2).lower()
            ano = int(match.group(3))

            meses = {
                'janeiro': 1, 'fevereiro': 2, 'março': 3, 'abril': 4,
                'maio': 5, 'junho': 6, 'julho': 7, 'agosto': 8,
                'setembro': 9, 'outubro': 10, 'novembro': 11, 'dezembro': 12}
            mes = meses.get(mes_nome)
            if not mes:
                return False

            datetime(ano, mes, dia)
            return True

        return False

    except (ValueError, TypeError):
        return False


def validar_dado_por_tipo(tipo, valor):
    """Aplica validação específica por tipo"""
    validadores = {
        'CPF': validar_cpf,
        'CNPJ': validar_cnpj,
        'Data': validar_data,
        'Telefone': validar_telefone,
        'Email': validar_email,
        'Cartão de Crédito': validar_cartao_credito,
        'CEP': validar_cep,
        'RG': validar_rg,
        'OAB': validar_oab
    }

    validador = validadores.get(tipo)
    return validador(valor) if validador else True

def validar_nome_ner(nome):
    """Valida se o texto identificado pelo NER é realmente um nome válido"""
    if len(nome) < 3 or any(char.isdigit() for char in nome):
        return False

    siglas_invalidas = ['CPF', 'CNPJ', 'RG', 'PDF', 'LTDA', 'SA', 'ME', 'EPP', 'EIRELI', 'OAB', 'CRM']
    if nome.upper() in siglas_invalidas:
        return False

    if not any(char.isupper() for char in nome):
        return False

    if not any(char.isalpha() for char in nome):
        return False

    return True


def validar_cep(cep: str) -> bool:
    """
    Valida se um CEP brasileiro é válido.
    
    Args:
        cep (str): CEP a ser validado
        
    Returns:
        bool: True se válido, False caso contrário
    """
    # Remove caracteres não numéricos
    cep_limpo = re.sub(r'\D', '', cep)
    
    # Verifica se tem exatamente 8 dígitos
    if len(cep_limpo) != 8:
        return False
    
    # Verifica se não é uma sequência de números iguais
    if re.match(r'^(\d)\1{7}$', cep_limpo):
        return False
    
    # Verifica se todos os caracteres são números
    if not cep_limpo.isdigit():
        return False
    
    # Valida faixas por região/estado
    cep_numerico = int(cep_limpo)
    
    # Verifica se o CEP está dentro de alguma faixa válida
    for min_cep, max_cep, estados in faixas_CEPs:
        if min_cep <= cep_numerico <= max_cep:
            return True
    
    return False
