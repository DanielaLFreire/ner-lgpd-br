import hashlib
import time
from io import BytesIO
import asyncio
import json

import fitz
import httpx
import streamlit as st
import websockets

from config.settings import OCR_API_URL, HTTP_TIMEOUT


def criar_pdf_fatiado(pdf_bytes_original: bytes, paginas: list) -> bytes:
    """
    Cria um novo documento PDF em memória com páginas selecionadas.

    Args:
        pdf_bytes_original (bytes): O conteúdo do PDF original.
        paginas (list): Uma lista de números de página (base 1) a serem incluídos.

    Returns:
        bytes: O conteúdo do novo PDF fatiado.
    """
    doc_original = fitz.open(stream=pdf_bytes_original, filetype="pdf")
    doc_novo = fitz.open()

    indices_validos = [
        p - 1 for p in sorted(paginas) if 0 <= (p - 1) < doc_original.page_count
    ]

    for indice_pagina in indices_validos:
        doc_novo.insert_pdf(doc_original, from_page=indice_pagina, to_page=indice_pagina)

    output_buffer = BytesIO()
    doc_novo.save(output_buffer)
    doc_novo.close()
    doc_original.close()

    return output_buffer.getvalue()


async def listen_for_ocr_updates(task_id, progress_bar_api):
    """
    Conecta ao WebSocket e escuta por atualizações de progresso do OCR.

    Args:
        task_id (str): O ID da tarefa para monitorar.
        progress_bar_api (st.delta_generator.DeltaGenerator): O objeto de barra de
            progresso do Streamlit para atualizar.

    Returns:
        Optional[dict]: O dicionário de resultados se a tarefa for concluída com
        sucesso, ou None em caso de falha.
    """
    uri = f"{OCR_API_URL.replace('http', 'ws')}/ws/ocr/{task_id}"
    try:
        async with websockets.connect(uri) as websocket:
            async for message in websocket:
                data = json.loads(message)
                status = data.get("status")

                if status == "processing":
                    progress = data.get("progress", 0.0)
                    progress_bar_api.progress(
                        progress, text=f"Servidor OCR processando... ({progress:.0%})"
                    )
                elif status == "completed":
                    progress_bar_api.progress(1.0, text="Processamento OCR concluído!")
                    return data.get("result", {})
                elif status == "failed":
                    error_msg = data.get('error', 'Erro desconhecido')
                    st.error(f"A tarefa de OCR falhou no servidor: {error_msg}")
                    return None
    except Exception as e:
        st.error(f"Erro de conexão WebSocket com o servidor OCR: {e}")
        return None


def extrair_texto_pdf_via_api(arquivo_pdf, paginas_selecionadas):
    """
    Orquestra a extração de texto de um PDF usando a API de OCR via WebSocket.

    Args:
        arquivo_pdf (BytesIO): O arquivo PDF carregado.
        paginas_selecionadas (list): Lista de números de página (base 1) a processar.

    Returns:
        str: O texto combinado de todas as páginas processadas.
    """
    if not paginas_selecionadas:
        st.error("Nenhuma página foi selecionada para o processamento.")
        return ""

    pdf_bytes = arquivo_pdf.read()
    texto_por_pagina = {}
    paginas_para_ocr = []

    st.info("Analisando páginas localmente para extrair camada de texto...")
    progress_bar_local = st.progress(0)
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        for i, num_pagina in enumerate(paginas_selecionadas):
            page = doc.load_page(num_pagina - 1)
            texto_direto = page.get_text("text").strip()

            if len(texto_direto) < 20:
                paginas_para_ocr.append(num_pagina)
            else:
                texto_por_pagina[num_pagina] = f"=== Página {num_pagina} (Camada de Texto) ===\n{texto_direto}"
            progress_bar_local.progress((i + 1) / len(paginas_selecionadas))
        doc.close()
    except Exception as e:
        st.error(f"Erro ao processar o PDF localmente: {e}")
        return ""
    finally:
        progress_bar_local.empty()

    if paginas_para_ocr:
        st.warning(
            f"{len(paginas_para_ocr)} página(s) parecem não ter texto e serão "
            f"enviadas para OCR: {paginas_para_ocr}"
        )

        pdf_fatiado_bytes = criar_pdf_fatiado(pdf_bytes, paginas_para_ocr)
        files = {"file": (arquivo_pdf.name, pdf_fatiado_bytes, "application/pdf")}
        task_id = None

        try:
            with httpx.Client(timeout=HTTP_TIMEOUT) as client:
                response = client.post(f"{OCR_API_URL}/ocr", files=files)
                response.raise_for_status()
                task_id = response.json().get("task_id")

            if not task_id:
                st.error("Falha ao submeter a tarefa para a API de OCR.")
                return ""

            progress_bar_api = st.progress(0, text="Conectando ao servidor OCR...")
            result_data = asyncio.run(listen_for_ocr_updates(task_id, progress_bar_api))

            if result_data is None:
                return ""

            numeros_paginas_originais = sorted(paginas_para_ocr)
            for i, (num_pagina_api_str, texto_ocr) in enumerate(result_data.items()):
                num_pagina_original = numeros_paginas_originais[i]
                texto_por_pagina[num_pagina_original] = f"=== Página {num_pagina_original} (OCR) ===\n{texto_ocr}"

        except Exception as e:
            st.error(f"Erro ao comunicar com a API de OCR: {e}")

    texto_final_completo = [
        texto_por_pagina[num] for num in sorted(texto_por_pagina.keys())
    ]

    return "\n\n".join(texto_final_completo)


@st.cache_data(show_spinner=False)
def extrair_texto_pdf_cached(_pdf_hash, pdf_bytes, paginas_selecionadas, nome_arquivo):
    """
    Função wrapper para cachear a extração de texto do Streamlit.

    Args:
        _pdf_hash (str): Hash do conteúdo para invalidar o cache.
        pdf_bytes (bytes): O conteúdo do arquivo PDF.
        paginas_selecionadas (list): Lista de páginas a serem processadas.
        nome_arquivo (str): O nome original do arquivo.

    Returns:
        str: O texto extraído.
    """
    arquivo_pdf_like = BytesIO(pdf_bytes)
    arquivo_pdf_like.name = nome_arquivo
    return extrair_texto_pdf_via_api(arquivo_pdf_like, paginas_selecionadas)


def extrair_texto_pdf(arquivo_pdf):
    """
    Função principal chamada pela UI para extrair texto de um PDF.

    Args:
        arquivo_pdf (st.UploadedFile): O arquivo PDF carregado pelo usuário.

    Returns:
        str: O texto final extraído.
    """
    if arquivo_pdf is None:
        return ""

    paginas_selecionadas = st.session_state.get("paginas_selecionadas")
    if not paginas_selecionadas:
        return ""

    arquivo_pdf.seek(0)
    pdf_bytes = arquivo_pdf.read()
    arquivo_pdf.seek(0)

    paginas_str = "-".join(map(str, sorted(paginas_selecionadas)))
    pdf_hash = hashlib.md5(pdf_bytes + paginas_str.encode()).hexdigest()

    resultado = extrair_texto_pdf_cached(
        pdf_hash, pdf_bytes, paginas_selecionadas, arquivo_pdf.name
    )

    if resultado:
        st.session_state.pdf_stats = {
            "total_pages_pdf": st.session_state.get(
                "total_paginas_documento", "N/A"
            ),
            "paginas_processadas": paginas_selecionadas,
            "fonte_dados": "Híbrido (Local + API OCR)",
        }

    return resultado
