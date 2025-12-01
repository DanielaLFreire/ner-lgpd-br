import streamlit as st
import os
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env.
# A chamada é feita no `principal.py` para garantir que carregue no início.

# =============================================================================
# CONFIGURAÇÕES DA APLICAÇÃO
# =============================================================================

# URL para o worker de OCR. Pega da variável de ambiente ou usa um padrão.
OCR_API_URL = os.getenv("OCR_API_URL", "http://localhost:8000")
HTTP_TIMEOUT = 120.0  # Timeout para requisições HTTP


# =============================================================================
# FUNÇÕES DE INICIALIZAÇÃO
# =============================================================================


def inicializar_estado():
    """Inicializa variáveis de estado da sessão Streamlit"""
    estado_inicial = {
        'modelo_ner': None,
        'dados_sugeridos': [],
        'texto_processado': "",
        'termos_adicionais': {}
    }

    for chave, valor in estado_inicial.items():
        if chave not in st.session_state:
            st.session_state[chave] = valor
