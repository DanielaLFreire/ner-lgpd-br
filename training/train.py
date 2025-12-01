"""
Script de treinamento do modelo NER-LGPD
Usa os datasets gerados automaticamente para treinar um modelo customizado
"""

import json
import torch
from pathlib import Path
from datasets import Dataset
from transformers import (
    AutoTokenizer,
    AutoModelForTokenClassification,
    TrainingArguments,
    Trainer,
    DataCollatorForTokenClassification,
    EarlyStoppingCallback
)
from seqeval.metrics import classification_report, f1_score, precision_score, recall_score
import numpy as np


# =============================================================================
# CONFIGURAÇÃO
# =============================================================================

# Labels (deve ser o mesmo do dataset_generator.py)
LABEL_LIST = [
    'O',
    'B-PESSOA', 'I-PESSOA',
    'B-CPF', 'I-CPF',
    'B-CNPJ', 'I-CNPJ',
    'B-RG', 'I-RG',
    'B-OAB', 'I-OAB',
    'B-EMAIL', 'I-EMAIL',
    'B-TELEFONE', 'I-TELEFONE',
    'B-ENDERECO', 'I-ENDERECO',
    'B-CEP', 'I-CEP',
    'B-DATA', 'I-DATA',
    'B-CONTA', 'I-CONTA',
    'B-CARTAO', 'I-CARTAO',
    'B-PIS', 'I-PIS',
    'B-LOCALIZACAO', 'I-LOCALIZACAO',
    'B-ORGANIZACAO', 'I-ORGANIZACAO',
]

label2id = {label: i for i, label in enumerate(LABEL_LIST)}
id2label = {i: label for i, label in enumerate(LABEL_LIST)}


# =============================================================================
# FUNÇÕES AUXILIARES
# =============================================================================

def carregar_dataset_json(caminho: str) -> Dataset:
    """
    Carrega dataset de arquivo JSON
    
    Args:
        caminho: Caminho do arquivo JSON
        
    Returns:
        Dataset do HuggingFace
    """
    with open(caminho, 'r', encoding='utf-8') as f:
        dados = json.load(f)
    
    # Extrai tokens e tags
    tokens = [item['tokens'] for item in dados]
    ner_tags = [item['ner_tags'] for item in dados]
    
    # Cria dataset
    dataset = Dataset.from_dict({
        'tokens': tokens,
        'ner_tags': ner_tags
    })
    
    return dataset


def tokenize_and_align_labels(examples, tokenizer):
    """
    Tokeniza e alinha labels com subword tokens
    
    Args:
        examples: Batch de exemplos
        tokenizer: Tokenizer do modelo
        
    Returns:
        Batch tokenizado com labels alinhadas
    """
    tokenized_inputs = tokenizer(
        examples['tokens'],
        truncation=True,
        is_split_into_words=True,
        padding='max_length',
        max_length=512
    )

    labels = []
    for i, label in enumerate(examples['ner_tags']):
        word_ids = tokenized_inputs.word_ids(batch_index=i)
        previous_word_idx = None
        label_ids = []
        
        for word_idx in word_ids:
            if word_idx is None:
                # Token especial (CLS, SEP, PAD)
                label_ids.append(-100)
            elif word_idx != previous_word_idx:
                # Primeira subword do token
                label_ids.append(label[word_idx])
            else:
                # Subwords subsequentes
                current_label = label[word_idx]
                if current_label != 0:  # Se não for 'O'
                    # Se for B-, mantém B-; se for I-, mantém I-
                    label_ids.append(current_label)
                else:
                    label_ids.append(0)
            
            previous_word_idx = word_idx

        labels.append(label_ids)

    tokenized_inputs["labels"] = labels
    return tokenized_inputs


def compute_metrics(eval_pred):
    """
    Calcula métricas de avaliação
    
    Args:
        eval_pred: Predições e labels
        
    Returns:
        Dicionário com métricas
    """
    predictions, labels = eval_pred
    predictions = np.argmax(predictions, axis=2)

    # Converte IDs para tags
    true_predictions = [
        [id2label[p] for (p, l) in zip(prediction, label) if l != -100]
        for prediction, label in zip(predictions, labels)
    ]
    true_labels = [
        [id2label[l] for (p, l) in zip(prediction, label) if l != -100]
        for prediction, label in zip(predictions, labels)
    ]

    # Calcula métricas
    results = {
        "precision": precision_score(true_labels, true_predictions),
        "recall": recall_score(true_labels, true_predictions),
        "f1": f1_score(true_labels, true_predictions),
    }
    
    return results


# =============================================================================
# CLASSE DE TREINAMENTO
# =============================================================================

class NERTrainer:
    """Classe para gerenciar treinamento do modelo NER"""
    
    def __init__(
        self,
        modelo_base='neuralmind/bert-base-portuguese-cased',
        output_dir='./modelo_ner_lgpd',
        use_gpu=False
    ):
        """
        Inicializa o trainer
        
        Args:
            modelo_base: Nome do modelo base no HuggingFace
            output_dir: Diretório para salvar modelo
            use_gpu: Se deve usar GPU
        """
        self.modelo_base = modelo_base
        self.output_dir = output_dir
        self.device = 'cuda' if (use_gpu and torch.cuda.is_available()) else 'cpu'
        
        print(f"🤖 Modelo base: {modelo_base}")
        print(f"💻 Dispositivo: {self.device}")
    
    def carregar_datasets(
        self,
        caminho_treino: str,
        caminho_validacao: str,
        caminho_teste: str = None
    ):
        """
        Carrega datasets de treinamento, validação e teste
        
        Args:
            caminho_treino: Caminho do dataset de treino
            caminho_validacao: Caminho do dataset de validação
            caminho_teste: Caminho do dataset de teste (opcional)
        """
        print("📁 Carregando datasets...")
        
        self.dataset_treino = carregar_dataset_json(caminho_treino)
        self.dataset_val = carregar_dataset_json(caminho_validacao)
        
        print(f"  ✅ Treino: {len(self.dataset_treino)} exemplos")
        print(f"  ✅ Validação: {len(self.dataset_val)} exemplos")
        
        if caminho_teste and Path(caminho_teste).exists():
            self.dataset_teste = carregar_dataset_json(caminho_teste)
            print(f"  ✅ Teste: {len(self.dataset_teste)} exemplos")
        else:
            self.dataset_teste = None
    
    def preparar_modelo(self):
        """Carrega tokenizer e modelo"""
        print("🔧 Preparando modelo...")
        
        self.tokenizer = AutoTokenizer.from_pretrained(self.modelo_base)
        self.model = AutoModelForTokenClassification.from_pretrained(
            self.modelo_base,
            num_labels=len(LABEL_LIST),
            id2label=id2label,
            label2id=label2id
        )
        
        # Move para GPU se disponível
        self.model.to(self.device)
        
        print(f"  ✅ Modelo preparado: {len(LABEL_LIST)} labels")
    
    def tokenizar_datasets(self):
        """Tokeniza os datasets"""
        print("🔤 Tokenizando datasets...")
        
        self.dataset_treino_tokenizado = self.dataset_treino.map(
            lambda x: tokenize_and_align_labels(x, self.tokenizer),
            batched=True
        )
        
        self.dataset_val_tokenizado = self.dataset_val.map(
            lambda x: tokenize_and_align_labels(x, self.tokenizer),
            batched=True
        )
        
        if self.dataset_teste:
            self.dataset_teste_tokenizado = self.dataset_teste.map(
                lambda x: tokenize_and_align_labels(x, self.tokenizer),
                batched=True
            )
        
        print("  ✅ Tokenização concluída")
    
    def treinar(
        self,
        num_epochs=10,
        batch_size=8,
        learning_rate=2e-5,
        early_stopping_patience=3,
        save_steps=500
    ):
        """
        Treina o modelo
        
        Args:
            num_epochs: Número de épocas
            batch_size: Tamanho do batch
            learning_rate: Taxa de aprendizado
            early_stopping_patience: Paciência para early stopping
            save_steps: Frequência de salvamento
        """
        print(f"\n🏋️ Iniciando treinamento...")
        print(f"  Épocas: {num_epochs}")
        print(f"  Batch size: {batch_size}")
        print(f"  Learning rate: {learning_rate}")
        
        # Configuração de treinamento
        training_args = TrainingArguments(
            output_dir=self.output_dir,
            eval_strategy="epoch",
            save_strategy="epoch",
            learning_rate=learning_rate,
            per_device_train_batch_size=batch_size,
            per_device_eval_batch_size=batch_size,
            num_train_epochs=num_epochs,
            weight_decay=0.01,
            logging_dir=f'{self.output_dir}/logs',
            logging_steps=50,
            load_best_model_at_end=True,
            metric_for_best_model="f1",
            save_total_limit=3,
            push_to_hub=False,
            report_to="none",  # Desabilita wandb
        )
        
        # Data collator
        data_collator = DataCollatorForTokenClassification(self.tokenizer)
        
        # Callbacks
        callbacks = []
        if early_stopping_patience > 0:
            callbacks.append(
                EarlyStoppingCallback(early_stopping_patience=early_stopping_patience)
            )
        
        # Criar trainer
        self.trainer = Trainer(
            model=self.model,
            args=training_args,
            train_dataset=self.dataset_treino_tokenizado,
            eval_dataset=self.dataset_val_tokenizado,
            tokenizer=self.tokenizer,
            data_collator=data_collator,
            compute_metrics=compute_metrics,
            callbacks=callbacks,
        )
        
        # Treinar
        self.trainer.train()
        
        print("\n✅ Treinamento concluído!")
    
    def avaliar(self, dataset='validacao'):
        """
        Avalia o modelo
        
        Args:
            dataset: Qual dataset avaliar ('validacao' ou 'teste')
        """
        print(f"\n📊 Avaliando modelo no dataset de {dataset}...")
        
        if dataset == 'validacao':
            results = self.trainer.evaluate()
        elif dataset == 'teste' and self.dataset_teste:
            results = self.trainer.evaluate(self.dataset_teste_tokenizado)
        else:
            print("⚠️  Dataset de teste não disponível")
            return
        
        print("\n=== RESULTADOS ===")
        print(f"Precision: {results['eval_precision']:.4f}")
        print(f"Recall: {results['eval_recall']:.4f}")
        print(f"F1-Score: {results['eval_f1']:.4f}")
        
        return results
    
    def salvar_modelo(self, caminho=None):
        """
        Salva o modelo treinado
        
        Args:
            caminho: Caminho para salvar (usa self.output_dir se None)
        """
        caminho = caminho or self.output_dir
        
        print(f"\n💾 Salvando modelo em {caminho}...")
        self.trainer.save_model(caminho)
        self.tokenizer.save_pretrained(caminho)
        
        # Salva também configuração de labels
        config_path = Path(caminho) / 'label_config.json'
        with open(config_path, 'w') as f:
            json.dump({
                'label_list': LABEL_LIST,
                'label2id': label2id,
                'id2label': {str(k): v for k, v in id2label.items()}
            }, f, indent=2)
        
        print("✅ Modelo salvo com sucesso!")


# =============================================================================
# PIPELINE COMPLETO DE TREINAMENTO
# =============================================================================

def pipeline_treinamento(
    dir_datasets='/tmp/datasets',
    dir_output='./modelo_ner_lgpd',
    modelo_base='neuralmind/bert-base-portuguese-cased',
    epochs=10,
    batch_size=8,
    use_gpu=False
):
    """
    Pipeline completo de treinamento
    
    Args:
        dir_datasets: Diretório com datasets
        dir_output: Diretório para salvar modelo
        modelo_base: Modelo base do HuggingFace
        epochs: Número de épocas
        batch_size: Tamanho do batch
        use_gpu: Se deve usar GPU
    """
    print("="*70)
    print("🚀 PIPELINE DE TREINAMENTO NER-LGPD")
    print("="*70)
    
    # 1. Inicializar trainer
    trainer = NERTrainer(
        modelo_base=modelo_base,
        output_dir=dir_output,
        use_gpu=use_gpu
    )
    
    # 2. Carregar datasets
    trainer.carregar_datasets(
        caminho_treino=f"{dir_datasets}/lgpd_ner_treino.json",
        caminho_validacao=f"{dir_datasets}/lgpd_ner_validacao.json",
        caminho_teste=f"{dir_datasets}/lgpd_ner_teste.json"
    )
    
    # 3. Preparar modelo
    trainer.preparar_modelo()
    
    # 4. Tokenizar datasets
    trainer.tokenizar_datasets()
    
    # 5. Treinar
    trainer.treinar(
        num_epochs=epochs,
        batch_size=batch_size,
        learning_rate=2e-5,
        early_stopping_patience=3
    )
    
    # 6. Avaliar
    trainer.avaliar('validacao')
    if trainer.dataset_teste:
        trainer.avaliar('teste')
    
    # 7. Salvar
    trainer.salvar_modelo()
    
    print("\n" + "="*70)
    print("✅ PIPELINE CONCLUÍDO COM SUCESSO!")
    print("="*70)
    
    return trainer


# =============================================================================
# EXEMPLO DE USO
# =============================================================================

if __name__ == "__main__":
    # Executa pipeline completo
    trainer = pipeline_treinamento(
        dir_datasets='/tmp/datasets',
        dir_output='/tmp/modelo_ner_lgpd',
        modelo_base='neuralmind/bert-base-portuguese-cased',
        epochs=5,  # Use mais épocas em produção
        batch_size=8,
        use_gpu=False  # Mude para True se tiver GPU
    )
