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