# 🚀 Guia de Início Rápido - NER-LGPD

## 📦 Instalação

```bash
# Instalar dependências
pip install -r requirements.txt

# Instalar biblioteca localmente (modo desenvolvimento)
pip install -e .
```

## 🎯 Uso Rápido (3 passos)

### 1️⃣ Executar Pipeline Completo

```bash
# Gera 1000 textos, anota, treina e avalia
python pipeline_master.py --modo completo --textos 1000 --epochs 10
```

### 2️⃣ Testar Modelo

```python
from ner_lgpd import NERDetector

detector = NERDetector(caminho_modelo='./modelo_ner_lgpd')
texto = "João Silva, CPF 123.456.789-00, email: joao@email.com"
entidades = detector.detectar(texto)

for ent in entidades:
    print(f"{ent['tipo']}: {ent['valor']}")
```

### 3️⃣ Distribuir Biblioteca

```bash
# Criar pacote
python setup.py sdist bdist_wheel

# Instalar localmente
pip install dist/ner-lgpd-br-0.1.0.tar.gz

# (Opcional) Publicar no PyPI
twine upload dist/*
```

## 📊 Pipeline por Etapas

### Etapa 1: Gerar Textos

```bash
python pipeline_master.py --modo coleta --textos 1000
```

### Etapa 2: Anotar Textos

```bash
python pipeline_master.py --modo anotar
```

### Etapa 3: Gerar Datasets

```bash
python pipeline_master.py --modo gerar
```

### Etapa 4: Treinar Modelo

```bash
python pipeline_master.py --modo treinar --epochs 10 --batch 8
```

### Etapa 5: Avaliar

```bash
python pipeline_master.py --modo avaliar
```

## 🎓 Usar Seus Próprios Textos

### Opção 1: Adicionar textos à pasta

```bash
# Coloque seus arquivos .txt em:
data/raw_texts/

# Execute anotação
python pipeline_master.py --modo anotar
```

### Opção 2: Programaticamente

```python
from training.auto_annotator import AutoAnnotator

# Seus textos
textos = [
    "Seu texto 1 com dados sensíveis",
    "Seu texto 2 com mais dados",
    # ...
]

# Anotar
anotador = AutoAnnotator()
anotacoes = anotador.anotar_batch(textos)
anotador.salvar_anotacoes(anotacoes, 'data/annotated/meus_dados.json')

# Continuar pipeline
# python pipeline_master.py --modo gerar --input data/annotated/meus_dados.json
```

## 🔧 Customização

### Ajustar Tipos de Entidades

Edite `training/dataset_generator.py`:

```python
LABEL_LIST = [
    'O',
    'B-PESSOA', 'I-PESSOA',
    'B-SEU_TIPO', 'I-SEU_TIPO',  # Adicione seus tipos
    # ...
]
```

### Usar Modelo Base Diferente

```python
from training.train import pipeline_treinamento

trainer = pipeline_treinamento(
    modelo_base='pierreguillou/bert-base-cased-pt-lenerbr',  # Outro modelo
    epochs=15,
    batch_size=16
)
```

### Ajustar Confiança

```python
from ner_lgpd import NERDetector

# Mais rigoroso (menos falsos positivos)
detector = NERDetector(confianca_minima=0.90)

# Mais permissivo (mais detecções)
detector = NERDetector(confianca_minima=0.60)
```

## 📈 Melhorar Performance

### 1. Mais Dados

```bash
# Gerar mais textos sintéticos
python pipeline_master.py --modo coleta --textos 5000

# Ou adicionar dados reais anonimizados
```

### 2. Mais Épocas

```bash
python pipeline_master.py --modo treinar --epochs 20
```

### 3. Usar GPU

```python
detector = NERDetector(device='cuda')  # Requer CUDA
```

### 4. Fine-tuning

```python
# Treinar a partir de modelo existente
from transformers import AutoModelForTokenClassification

model = AutoModelForTokenClassification.from_pretrained('./modelo_ner_lgpd')
# Continue treinamento com mais dados
```

## 🐛 Troubleshooting

### Modelo não carrega

```python
# Verificar modelos disponíveis
from ner_lgpd.models import listar_modelos_disponiveis
listar_modelos_disponiveis()

# Definir caminho manualmente
detector = NERDetector(caminho_modelo='/caminho/completo/para/modelo')
```

### Erros de memória

```python
# Reduzir batch size
python pipeline_master.py --modo treinar --batch 4

# Ou processar em lote menor
detector.detectar_batch(textos[:100])  # Processa 100 por vez
```

### Performance baixa

1. Verifique qualidade das anotações
2. Aumente quantidade de dados
3. Aumente épocas de treinamento
4. Experimente modelos base diferentes

## 📚 Recursos Adicionais

- **Documentação completa**: Ver `README.md`
- **Exemplos**: Ver `examples/uso_basico.py`
- **Testes**: Ver `tests/`
- **Issues**: https://github.com/seu-usuario/ner-lgpd-br/issues

## 🆘 Precisa de Ajuda?

```bash
# Ver ajuda do pipeline
python pipeline_master.py --help

# Ver documentação do código
python -c "from ner_lgpd import NERDetector; help(NERDetector)"
```

---

**Boa sorte com seu projeto! 🎉**
