"""
Utilitários de pré-processamento de texto
"""

import re


def preprocessar_texto(texto: str) -> str:
    """
    Pré-processa texto para melhorar detecção de entidades
    
    Aplica:
    1. Normalização de quebras de linha
    2. Remoção de tabs e espaços múltiplos
    3. Conversão de palavras em MAIÚSCULAS para Title Case
    
    Args:
        texto: Texto para preprocessar
        
    Returns:
        Texto preprocessado
    """
    try:
        # 1. Normaliza quebras de linha
        texto_norm = texto.replace('\r\n', '\n').replace('\r', '\n')
        
        # 2. Remove tabs e espaços especiais
        texto_norm = re.sub(r'[\t\f\v]+', ' ', texto_norm)
        
        # 3. Colapsa múltiplos espaços
        texto_norm = re.sub(r' {2,}', ' ', texto_norm)
        
        # 4. Limpa espaços no início/fim de cada linha
        linhas = [linha.strip() for linha in texto_norm.split('\n')]
        texto_norm = '\n'.join(linhas)
        
        # 5. Colapsa múltiplas linhas vazias
        texto_norm = re.sub(r'\n{3,}', '\n\n', texto_norm)
        
        # 6. Remove espaço antes de pontuação
        texto_norm = re.sub(r'\s+([\.,;:?!])', r'\1', texto_norm)
        
        # 7. Colapsa quebras de linha simples entre palavras
        texto_norm = re.sub(r'(?<=[^\n])\n(?=[^\n])', ' ', texto_norm)
        
        # 8. Converte palavras em MAIÚSCULAS para Title Case
        def converter_maiusculas(match):
            palavra = match.group()
            if len(palavra) > 2 and palavra.isupper() and palavra.isalpha():
                return palavra.title()
            return palavra
        
        texto_processado = re.sub(r'\b[A-Z]{3,}\b', converter_maiusculas, texto_norm)
        
        return texto_processado.strip()
        
    except Exception:
        # Se algo falhar, retorna texto original
        return texto
