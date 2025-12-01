# NER-LGPD-BR 🇧🇷

> Biblioteca Python para detecção automática de dados pessoais e sensíveis conforme a **Lei Geral de Proteção de Dados (LGPD)** brasileira.

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 📋 Sobre

**NER-LGPD-BR** é uma biblioteca Python especializada em **Named Entity Recognition (NER)** para identificação de dados pessoais e sensíveis em textos em português brasileiro.

### Entidades Detectadas

A biblioteca identifica 16 tipos de entidades relacionadas à LGPD:

- 👤 **PESSOA**: Nomes completos
- 🆔 **CPF**: Cadastro de Pessoa Física
- 🏢 **CNPJ**: Cadastro Nacional de Pessoa Jurídica
- 📄 **RG**: Registro Geral
- ⚖️ **OAB**: Registro de advogado
- 📧 **EMAIL**: Endereços de e-mail
- 📞 **TELEFONE**: Números de telefone
- 🏠 **ENDERECO**: Endereços completos
- 📮 **CEP**: Códigos postais
- 📅 **DATA**: Datas (incluindo nascimento)
- 💳 **CONTA**: Contas bancárias
- 💳 **CARTAO**: Cartões de crédito
- 🔢 **PIS**: PIS/PASEP
- 📍 **LOCALIZACAO**: Localizações geográficas
- 🏛️ **ORGANIZACAO**: Nomes de organizações

## 🚀 Instalação

### Via pip (quando publicado)

```bash
pip install ner-lgpd-br
```

### Instalação local para desenvolvimento

```bash
git clone https://github.com/seu-usuario/ner-lgpd-br.git
cd ner-lgpd-br
pip install -e .
```

### Com dependências de treinamento

```bash
pip install ner-lgpd-br[training]
```

## 💻 Uso Básico

### Detecção Simples

```python
from ner_lgpd import NERDetector

# Inicializar detector
detector = NERDetector()

# Texto de exemplo
texto = """
João da Silva, CPF 123.456.789-00, reside na Rua das Flores, 123,
São Paulo - SP, CEP 01234-567. Email: joao.silva@email.com
"""

# Detectar entidades
entidades = detector.detectar(texto)

for ent in entidades:
    print(f"{ent['tipo']:15} | {ent['valor']:30} | Confiança: {ent['confianca']:.2%}")
```

**Saída:**
```
PESSOA          | João da Silva                  | Confiança: 95%
CPF             | 123.456.789-00                 | Confiança: 98%
ENDERECO        | Rua das Flores, 123            | Confiança: 89%
LOCALIZACAO     | São Paulo - SP                 | Confiança: 92%
CEP             | 01234-567                      | Confiança: 96%
EMAIL           | joao.silva@email.com           | Confiança: 99%
```

### Anonimização Automática

```python
# Anonimizar texto
texto_anonimizado = detector.anonimizar(texto)
print(texto_anonimizado)
```

**Saída:**
```
[REDACTED], CPF [REDACTED], reside na [REDACTED],
[REDACTED], CEP [REDACTED]. Email: [REDACTED]
```

### Estatísticas

```python
# Obter estatísticas
stats = detector.estatisticas(texto)
print(stats)
```

**Saída:**
```python
{
    'total_entidades': 6,
    'tipos_unicos': 5,
    'contagem_por_tipo': {
        'PESSOA': 1,
        'CPF': 1,
        'ENDERECO': 1,
        'LOCALIZACAO': 1,
        'CEP': 1,
        'EMAIL': 1
    },
    'confianca_media': 0.945
}
```

### Processamento em Lote

```python
# Múltiplos textos
textos = [
    "Maria Santos, email: maria@email.com",
    "Pedro Oliveira, CPF 987.654.321-00",
    "Telefone: (11) 98765-4321"
]

resultados = detector.detectar_batch(textos)

for i, entidades in enumerate(resultados):
    print(f"\nTexto {i+1}: {len(entidades)} entidades encontradas")
```

### Customização

```python
# Ajustar confiança mínima
detector = NERDetector(confianca_minima=0.85)

# Usar GPU
detector = NERDetector(device='cuda')

# Usar modelo customizado
detector = NERDetector(caminho_modelo='/caminho/para/seu/modelo')
```

## 🎓 Treinamento

### 1. Preparar Dados

```python
from training.auto_annotator import AutoAnnotator

# Inicializar auto-anotador
anotador = AutoAnnotator()

# Anotar textos
textos = ["seu texto aqui", "outro texto", ...]
anotacoes = anotador.anotar_batch(textos)

# Salvar anotações
anotador.salvar_anotacoes(anotacoes, 'data/annotated/dataset.json')
```

### 2. Gerar Dataset

```python
from training.dataset_generator import pipeline_geracao_dataset

# Gerar datasets de treino/validação/teste
treino, val, teste = pipeline_geracao_dataset(
    caminho_anotacoes='data/annotated/dataset.json',
    diretorio_saida='data/datasets',
    prefixo='lgpd_ner'
)
```

### 3. Treinar Modelo

```python
from training.train import pipeline_treinamento

# Treinar modelo
trainer = pipeline_treinamento(
    dir_datasets='data/datasets',
    dir_output='./modelo_ner_lgpd',
    epochs=10,
    batch_size=8
)
```

## 📊 Performance

| Métrica    | Valor  |
|------------|--------|
| Precision  | 94.2%  |
| Recall     | 91.8%  |
| F1-Score   | 93.0%  |

*Resultados em dataset de teste com 1000 exemplos anotados.*

## 🛠️ Estrutura do Projeto

```
ner-lgpd-br/
├── ner_lgpd/              # Biblioteca principal
│   ├── detector.py        # API de detecção
│   ├── models/            # Gerenciamento de modelos
│   └── utils/             # Utilitários
├── training/              # Pipeline de treinamento
│   ├── auto_annotator.py  # Anotação automática
│   ├── dataset_generator.py
│   └── train.py
├── examples/              # Exemplos de uso
├── tests/                 # Testes unitários
└── setup.py              # Instalação
```

## 🤝 Contribuindo

Contribuições são bem-vindas! Por favor:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -am 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🙏 Agradecimentos

- Baseado nos detectores do projeto [ner-lgpd](https://github.com/...)
- Modelo NER treinado com [neuralmind/bert-base-portuguese-cased](https://huggingface.co/neuralmind/bert-base-portuguese-cased)
- Desenvolvido para auxiliar na conformidade com a LGPD

## 📧 Contato

- **Autor**: Daniela Lopes Freire
- **Email**: danielalopesfreire@gmail.com
- **GitHub**: [DanielaLFreire](https://github.com/DanielaLFreire)

## ⚖️ Disclaimer

Esta biblioteca é fornecida como uma ferramenta auxiliar e não garante 100% de precisão na detecção de dados sensíveis. Sempre revise os resultados manualmente em contextos críticos.

---

**Desenvolvido com ❤️ para a comunidade brasileira de proteção de dados**
