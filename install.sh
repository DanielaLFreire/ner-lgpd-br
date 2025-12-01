#!/bin/bash
# ============================================================================
# Script de Instalação - NER-LGPD
# Instalação automática de dependências compatível com Ubuntu 18.04+
# ============================================================================

set -e  # Para na primeira erro

echo "============================================================================"
echo "  INSTALAÇÃO NER-LGPD - Dependências"
echo "============================================================================"
echo ""

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Verificar se está no ambiente virtual
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo -e "${YELLOW}⚠️  Ambiente virtual não ativado!${NC}"
    echo ""
    echo "Por favor, ative o ambiente virtual primeiro:"
    echo "  source .venv/bin/activate"
    echo ""
    exit 1
fi

echo -e "${GREEN}✅ Ambiente virtual ativado: $VIRTUAL_ENV${NC}"
echo ""

# Atualizar pip
echo "📦 Atualizando pip..."
pip install --upgrade pip --quiet
echo -e "${GREEN}✅ pip atualizado${NC}"
echo ""

# Detectar versão do Ubuntu
if [ -f /etc/os-release ]; then
    . /etc/os-release
    OS_VERSION=$VERSION_ID
    echo "🐧 Sistema detectado: $PRETTY_NAME"
else
    OS_VERSION="unknown"
    echo "🐧 Sistema: Desconhecido"
fi
echo ""

# Instalar dependências baseado na versão do Ubuntu
if [[ "$OS_VERSION" == "18.04" ]] || [[ "$OS_VERSION" == "16.04" ]]; then
    echo -e "${YELLOW}📌 Ubuntu 18.04 detectado - Usando versões compatíveis${NC}"
    echo ""
    echo "📥 Instalando numpy, pyarrow e datasets (versões compatíveis)..."
    pip install "numpy<2.0.0" "pyarrow<15.0.0" "datasets<2.20.0" --only-binary=:all: --quiet
    echo -e "${GREEN}✅ Pacotes base instalados${NC}"
    echo ""
fi

# Instalar demais dependências
echo "📥 Instalando dependências do requirements.txt..."
pip install -r requirements.txt --only-binary=:all: --quiet
echo -e "${GREEN}✅ Todas as dependências instaladas${NC}"
echo ""

# Verificar instalação
echo "🔍 Verificando instalação..."
python << EOF
import sys
try:
    import torch
    import transformers
    import datasets
    import numpy as np
    import faker
    
    print(f"✅ PyTorch: {torch.__version__}")
    print(f"✅ Transformers: {transformers.__version__}")
    print(f"✅ Datasets: {datasets.__version__}")
    print(f"✅ NumPy: {np.__version__}")
    print(f"✅ Faker: {faker.__version__}")
    
except ImportError as e:
    print(f"❌ Erro ao importar: {e}")
    sys.exit(1)
EOF

if [ $? -eq 0 ]; then
    echo ""
    echo "============================================================================"
    echo -e "${GREEN}✅ INSTALAÇÃO CONCLUÍDA COM SUCESSO!${NC}"
    echo "============================================================================"
    echo ""
    echo "Próximos passos:"
    echo "  1. Execute o pipeline: python pipeline_master.py --modo treinar"
    echo "  2. Ou veja exemplos: python examples/uso_basico.py"
    echo ""
else
    echo ""
    echo "============================================================================"
    echo -e "${RED}❌ INSTALAÇÃO FALHOU${NC}"
    echo "============================================================================"
    echo ""
    echo "Tente instalar manualmente:"
    echo "  pip install -r requirements-pinned.txt --only-binary=:all:"
    echo ""
    exit 1
fi
