"""
Gerador de Dataset para treinamento de NER
Converte anotações automáticas para formato BIO (Beginning, Inside, Outside)
"""

import json
import re
from typing import List, Dict, Tuple
from pathlib import Path
from collections import Counter
import random


# =============================================================================
# CONFIGURAÇÃO DE TAGS
# =============================================================================

# Lista completa de tags BIO
LABEL_LIST = [
    'O',  # Outside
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
# CLASSE PRINCIPAL DO GERADOR
# =============================================================================

class DatasetGenerator:
    """
    Gera datasets de treinamento a partir de anotações automáticas
    """
    
    def __init__(self):
        self.label2id = label2id
        self.id2label = id2label
    
    def tokenizar_texto(self, texto: str) -> List[str]:
        """
        Tokeniza texto preservando pontuação
        
        Args:
            texto: Texto para tokenizar
            
        Returns:
            Lista de tokens
        """
        # Adiciona espaços ao redor de pontuação
        texto = re.sub(r'([.,;:!?(){}[\]"])', r' \1 ', texto)
        # Remove espaços múltiplos
        texto = re.sub(r'\s+', ' ', texto)
        # Divide em tokens
        tokens = texto.strip().split()
        return tokens
    
    def alinhar_entidades_com_tokens(
        self, 
        texto: str, 
        tokens: List[str], 
        entidades: List[Dict]
    ) -> List[str]:
        """
        Alinha entidades com tokens e gera tags BIO
        
        Args:
            texto: Texto original
            tokens: Lista de tokens
            entidades: Lista de entidades anotadas
            
        Returns:
            Lista de tags BIO correspondentes aos tokens
        """
        # Inicializa todas as tags como 'O' (Outside)
        tags = ['O'] * len(tokens)
        
        # Reconstrói posições dos tokens no texto original
        posicoes_tokens = []
        texto_lower = texto.lower()
        pos_atual = 0
        
        for token in tokens:
            # Encontra próxima ocorrência do token
            token_lower = token.lower()
            pos = texto_lower.find(token_lower, pos_atual)
            
            if pos == -1:
                # Token não encontrado, usa posição aproximada
                posicoes_tokens.append((pos_atual, pos_atual + len(token)))
                pos_atual += len(token) + 1
            else:
                posicoes_tokens.append((pos, pos + len(token)))
                pos_atual = pos + len(token)
        
        # Marca tokens que pertencem a entidades
        for entidade in entidades:
            inicio_ent = entidade['inicio']
            fim_ent = entidade['fim']
            tipo_ent = entidade['tipo']
            
            primeira_tag = True
            
            for i, (inicio_token, fim_token) in enumerate(posicoes_tokens):
                # Verifica se token está dentro da entidade
                if inicio_token >= inicio_ent and fim_token <= fim_ent:
                    if primeira_tag:
                        tags[i] = f'B-{tipo_ent}'
                        primeira_tag = False
                    else:
                        tags[i] = f'I-{tipo_ent}'
                # Verifica sobreposição parcial
                elif (inicio_token < fim_ent and fim_token > inicio_ent):
                    if primeira_tag:
                        tags[i] = f'B-{tipo_ent}'
                        primeira_tag = False
                    else:
                        tags[i] = f'I-{tipo_ent}'
        
        return tags
    
    def converter_anotacao_para_exemplo(self, anotacao: Dict) -> Dict:
        """
        Converte uma anotação para exemplo de treinamento
        
        Args:
            anotacao: Dicionário com texto e entidades
            
        Returns:
            Exemplo formatado com tokens e tags
        """
        texto = anotacao['texto']
        entidades = anotacao['entidades']
        
        # Tokeniza
        tokens = self.tokenizar_texto(texto)
        
        # Alinha entidades
        tags = self.alinhar_entidades_com_tokens(texto, tokens, entidades)
        
        # Converte tags para IDs
        tag_ids = [self.label2id.get(tag, 0) for tag in tags]
        
        return {
            'tokens': tokens,
            'ner_tags': tag_ids,
            'ner_tags_str': tags  # Mantém versão string para debug
        }
    
    def processar_anotacoes(
        self, 
        anotacoes: List[Dict],
        mostrar_estatisticas=True
    ) -> List[Dict]:
        """
        Processa múltiplas anotações
        
        Args:
            anotacoes: Lista de anotações
            mostrar_estatisticas: Se deve mostrar estatísticas
            
        Returns:
            Lista de exemplos de treinamento
        """
        exemplos = []
        
        for i, anotacao in enumerate(anotacoes):
            try:
                exemplo = self.converter_anotacao_para_exemplo(anotacao)
                exemplos.append(exemplo)
            except Exception as e:
                print(f"⚠️  Erro ao processar anotação {i}: {e}")
                continue
        
        if mostrar_estatisticas:
            self._mostrar_estatisticas(exemplos)
        
        return exemplos
    
    def _mostrar_estatisticas(self, exemplos: List[Dict]):
        """Mostra estatísticas do dataset"""
        print("\n=== ESTATÍSTICAS DO DATASET ===")
        print(f"Total de exemplos: {len(exemplos)}")
        
        # Conta tokens
        total_tokens = sum(len(ex['tokens']) for ex in exemplos)
        print(f"Total de tokens: {total_tokens}")
        print(f"Média de tokens por exemplo: {total_tokens / len(exemplos):.1f}")
        
        # Conta tags
        contagem_tags = Counter()
        for exemplo in exemplos:
            contagem_tags.update(exemplo['ner_tags_str'])
        
        print("\nDistribuição de tags:")
        for tag, count in contagem_tags.most_common():
            if tag != 'O':
                porcentagem = (count / total_tokens) * 100
                print(f"  {tag:20} : {count:6} ({porcentagem:5.2f}%)")
        
        # Entidades por tipo
        print("\nEntidades por tipo:")
        tipos = set()
        for tag in contagem_tags.keys():
            if tag.startswith('B-'):
                tipo = tag[2:]
                tipos.add(tipo)
                count_b = contagem_tags.get(f'B-{tipo}', 0)
                count_i = contagem_tags.get(f'I-{tipo}', 0)
                print(f"  {tipo:20} : {count_b} entidades ({count_b + count_i} tokens)")
    
    def dividir_dataset(
        self,
        exemplos: List[Dict],
        treino_ratio=0.8,
        validacao_ratio=0.1,
        seed=42
    ) -> Tuple[List[Dict], List[Dict], List[Dict]]:
        """
        Divide dataset em treino, validação e teste
        
        Args:
            exemplos: Lista de exemplos
            treino_ratio: Proporção de treino
            validacao_ratio: Proporção de validação
            seed: Seed para reprodutibilidade
            
        Returns:
            Tupla (treino, validacao, teste)
        """
        random.seed(seed)
        exemplos_shuffled = exemplos.copy()
        random.shuffle(exemplos_shuffled)
        
        n = len(exemplos_shuffled)
        n_treino = int(n * treino_ratio)
        n_val = int(n * validacao_ratio)
        
        treino = exemplos_shuffled[:n_treino]
        validacao = exemplos_shuffled[n_treino:n_treino + n_val]
        teste = exemplos_shuffled[n_treino + n_val:]
        
        print(f"\n📊 Dataset dividido:")
        print(f"  Treino: {len(treino)} ({len(treino)/n*100:.1f}%)")
        print(f"  Validação: {len(validacao)} ({len(validacao)/n*100:.1f}%)")
        print(f"  Teste: {len(teste)} ({len(teste)/n*100:.1f}%)")
        
        return treino, validacao, teste
    
    def salvar_dataset(
        self, 
        exemplos: List[Dict], 
        caminho_saida: str,
        formato='json'
    ):
        """
        Salva dataset em arquivo
        
        Args:
            exemplos: Lista de exemplos
            caminho_saida: Caminho do arquivo de saída
            formato: Formato do arquivo ('json' ou 'conll')
        """
        if formato == 'json':
            with open(caminho_saida, 'w', encoding='utf-8') as f:
                json.dump(exemplos, f, ensure_ascii=False, indent=2)
        
        elif formato == 'conll':
            with open(caminho_saida, 'w', encoding='utf-8') as f:
                for exemplo in exemplos:
                    tokens = exemplo['tokens']
                    tags = exemplo['ner_tags_str']
                    
                    for token, tag in zip(tokens, tags):
                        f.write(f"{token}\t{tag}\n")
                    f.write("\n")  # Linha vazia entre exemplos
        
        print(f"✅ Dataset salvo em: {caminho_saida}")


# =============================================================================
# FUNÇÕES AUXILIARES
# =============================================================================

def carregar_anotacoes(caminho: str) -> List[Dict]:
    """Carrega anotações de arquivo JSON"""
    with open(caminho, 'r', encoding='utf-8') as f:
        anotacoes = json.load(f)
    print(f"📁 Carregadas {len(anotacoes)} anotações de {caminho}")
    return anotacoes


# =============================================================================
# PIPELINE COMPLETO
# =============================================================================

def pipeline_geracao_dataset(
    caminho_anotacoes: str,
    diretorio_saida: str,
    prefixo='dataset'
):
    """
    Pipeline completo de geração de dataset
    
    Args:
        caminho_anotacoes: Caminho para arquivo de anotações
        diretorio_saida: Diretório para salvar datasets
        prefixo: Prefixo dos arquivos de saída
    """
    print("🚀 Iniciando pipeline de geração de dataset...")
    
    # 1. Carregar anotações
    anotacoes = carregar_anotacoes(caminho_anotacoes)
    
    # 2. Gerar exemplos
    print("\n🔄 Convertendo anotações para formato de treinamento...")
    gerador = DatasetGenerator()
    exemplos = gerador.processar_anotacoes(anotacoes, mostrar_estatisticas=True)
    
    # 3. Dividir dataset
    treino, validacao, teste = gerador.dividir_dataset(exemplos)
    
    # 4. Salvar datasets
    Path(diretorio_saida).mkdir(parents=True, exist_ok=True)
    
    print("\n💾 Salvando datasets...")
    gerador.salvar_dataset(
        treino, 
        f"{diretorio_saida}/{prefixo}_treino.json"
    )
    gerador.salvar_dataset(
        validacao, 
        f"{diretorio_saida}/{prefixo}_validacao.json"
    )
    gerador.salvar_dataset(
        teste, 
        f"{diretorio_saida}/{prefixo}_teste.json"
    )
    
    # Salva também em formato CoNLL para compatibilidade
    gerador.salvar_dataset(
        treino, 
        f"{diretorio_saida}/{prefixo}_treino.conll",
        formato='conll'
    )
    
    print("\n✅ Pipeline concluído com sucesso!")
    return treino, validacao, teste


# =============================================================================
# EXEMPLO DE USO
# =============================================================================

if __name__ == "__main__":
    # Exemplo de uso do gerador
    
    # Carrega anotações geradas pelo auto-anotador
    anotacoes_path = '/tmp/anotacao_exemplo.json'
    
    if Path(anotacoes_path).exists():
        pipeline_geracao_dataset(
            caminho_anotacoes=anotacoes_path,
            diretorio_saida='/tmp/datasets',
            prefixo='lgpd_ner'
        )
    else:
        print(f"⚠️  Arquivo não encontrado: {anotacoes_path}")
        print("Execute primeiro o auto_annotator.py para gerar anotações")
