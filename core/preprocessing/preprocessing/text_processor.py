import re


# =============================================================================
# PRÉ-PROCESSAMENTO DE TEXTO PARA NER (VERSÃO APRIMORADA)
# =============================================================================


def preprocessar_texto_para_ner(texto):
    """
    Pré-processa texto para melhorar detecção de entidades nomeadas (NER),
    aplicando:
      1) Normalização de quebras de linha (Windows/Mac → \n)
      2) Remoção de tabs e espaços em branco especiais
      3) Colapso de múltiplos espaços em um só
      4) Limpeza de espaços no início/fim de cada linha
      5) Colapsa mais de duas linhas vazias em até duas
      6) Remoção de espaço antes de pontuações
      7) Colapsa quebras de linha simples (entre palavras) em espaço
      8) Conversão de palavras totalmente em MAIÚSCULAS (≥3 chars) para Title Case
    """
    try:
        # 1) Quebras de linha
        texto_norm = texto.replace('\r\n', '\n').replace('\r', '\n')
        # 2) Tabs e espaços especiais → espaço simples
        texto_norm = re.sub(r'[\t\f\v]+', ' ', texto_norm)
        # 3) Colapsa múltiplos espaços
        texto_norm = re.sub(r' {2,}', ' ', texto_norm)
        # 4) Limpa espaços no início/fim de cada linha
        linhas = [linha.strip() for linha in texto_norm.split('\n')]
        texto_norm = '\n'.join(linhas)
        # 5) Colapsa mais de duas linhas vazias em até duas
        texto_norm = re.sub(r'\n{3,}', '\n\n', texto_norm)
        # 6) Espaço antes de pontuação → remove
        texto_norm = re.sub(r'\s+([\.,;:?!])', r'\1', texto_norm)
        # 7) Colapsa quebras de linha simples (entre palavras) em espaço
        texto_norm = re.sub(r'(?<=[^\n])\n(?=[^\n])', ' ', texto_norm)


        # 8) Converter palavras MAIÚSCULAS longas para Title Case
        def converter_nomes_maiusculos(match):
            palavra = match.group()
            if len(palavra) > 2 and palavra.isupper() and palavra.isalpha():
                return palavra.title()
            return palavra


        texto_processado = re.sub(r'\b[A-Z]{3,}\b', converter_nomes_maiusculos, texto_norm)
        return texto_processado


    except Exception:
        # Se algo falhar, retorna o texto original sem alterações
        return texto


def limpar_texto_assinatura_digital(texto: str) -> str:
    if not texto:
        return ""

    texto_processado = texto.lower()

    # Remove blocos de assinatura digital (até 3 linhas) com possíveis referências -
    texto_processado = re.sub(
        r"""
        (                                   # início do grupo
            fls?\.?\s*\d*                    # fls. + número
            (?:\s*\n.*?){0,5}                # até 5 linhas depois
            assinado\s+digitalmente          # termo-chave
            [\s\S]*?                         # qualquer coisa até...
            (?=                              # lookahead
                para\s+acessar|
                para\s+verificar|
                acesse\s+o\s+site|
                informe\s+o\s+processo|
                $                           
            )
        )
        """,
        " ",
        texto_processado,
        flags=re.IGNORECASE | re.DOTALL | re.VERBOSE
    )

    # Remove blocos de múltiplas assinaturas em sequência 
    texto_processado = re.sub(
        r"assinado digitalmente por.*?(?=para verificar|acesse o site|informe o processo|$)",
        " ",
        texto_processado,
        flags=re.IGNORECASE | re.DOTALL
    )

    # Remove URLs, códigos, referências a processos e palavras comuns de assinatura 
    padroes = [
        r"\bfls?\.?\s*\d*\b",
        r"(acessar|acesse)\s+o site\s+https?://[^\s,]+",
        r"(informe|informar)?\s*o?\s*processo\s*[\d\-\.]+",
        r"c[oó]digo\s+[a-z0-9\-]+\.?",
        r"\bdocumento\b",
        r"\beletr[oô]nico\b",
        r"\boriginal\b",
        r"\bc[oó]pia\b",
        r"\bautos processuais\b",
        r"\bautenticidade\b",
        r"\bacessar\b",
        r"\bacesse\b",
        r"\binforme\b",
        r"\binformar\b",
        r"\bverificar\b",
        r"\bdesta\b",
        r"\bdeste\b",
        r"\bimpressa\b",
        r"https?://\S+"
    ]

    for p in padroes:
        texto_processado = re.sub(rf"\s*{p}\s*", " ", texto_processado, flags=re.IGNORECASE)

    # Limpeza final
    texto_processado = re.sub(r"[,.;:]", " ", texto_processado)          # remove pontuação
    texto_processado = re.sub(r"[^a-zà-ú\s]", " ", texto_processado)     # mantém apenas letras
    texto_processado = re.sub(r"\b\w{1,2}\b", " ", texto_processado)     # remove palavras muito curtas
    texto_processado = re.sub(r"\s{2,}", " ", texto_processado)          # normaliza múltiplos espaços

    return texto_processado.strip()