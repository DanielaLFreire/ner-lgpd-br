import re
import streamlit as st
from config.constants import NIVEIS_SENSIBILIDADE
from core.preprocessing.text_processor import preprocessar_texto_para_ner
from core.validation.validators import validar_nome_ner


# =============================================================================
# DETECÇÃO - NER
# =============================================================================

def identificar_entidades_ner(texto, modelo_ner, confianca_minima=0.75):
    """Identifica entidades usando modelo NER"""
    if not modelo_ner or not texto or not texto.strip():
        return []

    try:
        texto_preprocessado = preprocessar_texto_para_ner(texto)

        entidades = modelo_ner(texto_preprocessado)
        dados_encontrados = []
        entidades_processadas = set()

        for entidade in entidades:
            if entidade['score'] < confianca_minima:
                continue

            valor_entidade = entidade['word'].strip()
            valor_entidade = re.sub(r'^#+\s*|#+\s*', '', valor_entidade)
            valor_entidade = valor_entidade.replace('##', '')

            if len(valor_entidade) < 2:
                continue

            tipo_mapeado = mapear_tipo_entidade_ner(entidade.get('entity_group', ''))
            if not tipo_mapeado:
                continue

            if tipo_mapeado == 'Nome':
                if not validar_nome_ner(valor_entidade):
                    continue

            chave_entidade = f"{valor_entidade.lower()}_{tipo_mapeado}"
            if chave_entidade in entidades_processadas:
                continue
            entidades_processadas.add(chave_entidade)

            posicao_real = encontrar_posicao_no_texto(texto, valor_entidade)

            dados_encontrados.append({
                'tipo': tipo_mapeado,
                'valor': valor_entidade,
                'posicao_inicio': posicao_real[0],
                'posicao_fim': posicao_real[1],
                'confianca': round(entidade['score'], 3),
                'sensibilidade': NIVEIS_SENSIBILIDADE.get(tipo_mapeado, 2),
                'fonte': 'NER'
            })

        return sorted(dados_encontrados, key=lambda x: x['posicao_inicio'])

    except Exception as e:
        st.error(f"Erro no processamento NER: {e}")
        return []

def mapear_tipo_entidade_ner(entity_group):
    """Mapeia tipos de entidade do modelo NER"""
    mapeamento_entidades = {
        'PER': 'Nome',
        'PERSON': 'Nome',
        'LOC': 'Localização',
        'LOCATION': 'Localização',
        'ORG': 'Organização',
        'ORGANIZATION': 'Organização'
    }
    return mapeamento_entidades.get(entity_group)


def encontrar_posicao_no_texto(texto, valor):
    """Encontra a posição real de um valor no texto original"""
    try:
        inicio = texto.find(valor)
        if inicio != -1:
            return (inicio, inicio + len(valor))

        inicio_lower = texto.lower().find(valor.lower())
        if inicio_lower != -1:
            return (inicio_lower, inicio_lower + len(valor))

        return (0, 0)
    except:
        return (0, 0)
