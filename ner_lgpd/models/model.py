"""
Módulo para carregamento e gerenciamento de modelos NER
"""

from pathlib import Path
from typing import Optional
from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline


def carregar_modelo(
    caminho_modelo: Optional[str] = None,
    device: str = 'cpu'
):
    """
    Carrega modelo NER para detecção de entidades LGPD
    
    Args:
        caminho_modelo: Caminho para modelo customizado ou nome no HuggingFace Hub
                       Se None, usa modelo padrão incluído na biblioteca
        device: Dispositivo para inferência ('cpu' ou 'cuda')
        
    Returns:
        Pipeline de NER configurado
    """
    try:
        # Se não foi especificado, usa modelo padrão da biblioteca
        if caminho_modelo is None:
            caminho_modelo = _obter_caminho_modelo_padrao()
        
        # Verifica se o caminho existe
        if not Path(caminho_modelo).exists():
            print(f"⚠️  Modelo não encontrado em: {caminho_modelo}")
            print("💡 Use o caminho de um modelo treinado ou um nome do HuggingFace Hub")
            return None
        
        print(f"🤖 Carregando modelo de: {caminho_modelo}")
        
        # Carrega tokenizer e modelo
        tokenizer = AutoTokenizer.from_pretrained(caminho_modelo)
        model = AutoModelForTokenClassification.from_pretrained(caminho_modelo)
        
        # Cria pipeline
        ner_pipeline = pipeline(
            "ner",
            model=model,
            tokenizer=tokenizer,
            aggregation_strategy="simple",
            device=-1 if device == 'cpu' else 0
        )
        
        print("✅ Modelo carregado com sucesso")
        return ner_pipeline
        
    except Exception as e:
        print(f"❌ Erro ao carregar modelo: {e}")
        return None


def _obter_caminho_modelo_padrao() -> str:
    """
    Retorna o caminho para o modelo padrão da biblioteca
    
    Por padrão, procura em:
    1. Variável de ambiente NER_LGPD_MODEL_PATH
    2. ~/.ner_lgpd/modelo_padrao
    3. ./modelo_ner_lgpd (diretório atual)
    """
    import os
    
    # 1. Variável de ambiente
    env_path = os.environ.get('NER_LGPD_MODEL_PATH')
    if env_path and Path(env_path).exists():
        return env_path
    
    # 2. Diretório home do usuário
    home_path = Path.home() / '.ner_lgpd' / 'modelo_padrao'
    if home_path.exists():
        return str(home_path)
    
    # 3. Diretório atual
    current_path = Path('./modelo_ner_lgpd')
    if current_path.exists():
        return str(current_path)
    
    # Se nenhum encontrado, retorna o caminho esperado no home
    return str(home_path)


def baixar_modelo_padrao(destino: Optional[str] = None):
    """
    Baixa o modelo padrão do HuggingFace Hub
    
    Args:
        destino: Diretório de destino (usa default se None)
    """
    # TODO: Implementar download do HuggingFace Hub
    # quando o modelo for publicado
    
    if destino is None:
        destino = Path.home() / '.ner_lgpd' / 'modelo_padrao'
    
    print(f"📥 Baixando modelo para: {destino}")
    print("⚠️  Funcionalidade de download ainda não implementada")
    print("💡 Use um modelo treinado localmente por enquanto")


def listar_modelos_disponiveis():
    """Lista modelos disponíveis no sistema"""
    print("📋 Modelos disponíveis:")
    
    # Verifica variável de ambiente
    import os
    env_path = os.environ.get('NER_LGPD_MODEL_PATH')
    if env_path and Path(env_path).exists():
        print(f"  ✅ Env (NER_LGPD_MODEL_PATH): {env_path}")
    
    # Verifica home
    home_path = Path.home() / '.ner_lgpd' / 'modelo_padrao'
    if home_path.exists():
        print(f"  ✅ Home: {home_path}")
    
    # Verifica diretório atual
    current_path = Path('./modelo_ner_lgpd')
    if current_path.exists():
        print(f"  ✅ Atual: {current_path}")
    
    # Se nenhum, informa
    if not any([
        env_path and Path(env_path).exists(),
        home_path.exists(),
        current_path.exists()
    ]):
        print("  ⚠️  Nenhum modelo encontrado")
        print("  💡 Treine um modelo usando o pipeline de treinamento")
