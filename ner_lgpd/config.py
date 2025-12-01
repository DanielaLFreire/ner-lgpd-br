"""
Módulo de configuração - Carrega variáveis do .env
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Carrega variáveis do arquivo .env (se existir)
env_path = Path(__file__).parent.parent / '.env'
if env_path.exists():
    load_dotenv(dotenv_path=env_path)
    print(f"✅ Configurações carregadas de: {env_path}")
else:
    print("⚠️  Arquivo .env não encontrado. Usando configurações padrão.")


# =============================================================================
# CONFIGURAÇÕES PRINCIPAIS
# =============================================================================

# Caminho do modelo
MODEL_PATH = os.getenv('NER_LGPD_MODEL_PATH', './modelo_ner_lgpd')

# Dispositivo (cpu ou cuda)
DEVICE = os.getenv('DEVICE', 'cpu')

# Confiança mínima para detecção
CONFIANCA_MINIMA = float(os.getenv('CONFIANCA_MINIMA', '0.75'))

# Batch size
BATCH_SIZE = int(os.getenv('BATCH_SIZE', '8'))


# =============================================================================
# CONFIGURAÇÕES DE TREINAMENTO
# =============================================================================

# Modelo base
MODELO_BASE = os.getenv(
    'MODELO_BASE', 
    'neuralmind/bert-base-portuguese-cased'
)

# Hiperparâmetros
EPOCHS = int(os.getenv('EPOCHS', '10'))
LEARNING_RATE = float(os.getenv('LEARNING_RATE', '2e-5'))
WEIGHT_DECAY = float(os.getenv('WEIGHT_DECAY', '0.01'))


# =============================================================================
# CAMINHOS DE DADOS
# =============================================================================

DATA_DIR = Path(os.getenv('DATA_DIR', './data'))
RAW_TEXTS_DIR = Path(os.getenv('RAW_TEXTS_DIR', './data/raw_texts'))
ANNOTATED_DIR = Path(os.getenv('ANNOTATED_DIR', './data/annotated'))
DATASETS_DIR = Path(os.getenv('DATASETS_DIR', './data/datasets'))
OUTPUT_MODEL_DIR = Path(os.getenv('OUTPUT_MODEL_DIR', './modelo_ner_lgpd'))


# =============================================================================
# OUTRAS CONFIGURAÇÕES
# =============================================================================

LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', './ner_lgpd.log')
CACHE_DIR = Path(os.getenv('CACHE_DIR', './.cache'))


# =============================================================================
# FUNÇÃO DE DEBUG
# =============================================================================

def mostrar_configuracoes():
    """Mostra todas as configurações carregadas"""
    print("\n" + "="*70)
    print(" "*20 + "CONFIGURAÇÕES CARREGADAS")
    print("="*70)
    
    print("\n📍 MODELO:")
    print(f"  Caminho: {MODEL_PATH}")
    print(f"  Dispositivo: {DEVICE}")
    print(f"  Confiança mínima: {CONFIANCA_MINIMA}")
    
    print("\n🎓 TREINAMENTO:")
    print(f"  Modelo base: {MODELO_BASE}")
    print(f"  Épocas: {EPOCHS}")
    print(f"  Learning rate: {LEARNING_RATE}")
    print(f"  Weight decay: {WEIGHT_DECAY}")
    print(f"  Batch size: {BATCH_SIZE}")
    
    print("\n📁 DIRETÓRIOS:")
    print(f"  Dados: {DATA_DIR}")
    print(f"  Textos brutos: {RAW_TEXTS_DIR}")
    print(f"  Anotados: {ANNOTATED_DIR}")
    print(f"  Datasets: {DATASETS_DIR}")
    print(f"  Modelo de saída: {OUTPUT_MODEL_DIR}")
    
    print("\n🔧 OUTRAS:")
    print(f"  Log level: {LOG_LEVEL}")
    print(f"  Log file: {LOG_FILE}")
    print(f"  Cache: {CACHE_DIR}")
    
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    # Se executar diretamente, mostra as configurações
    mostrar_configuracoes()
