"""
Auto-anotador que usa os detectores REGEX e NER do ner-lgpd
para gerar anotações automáticas de entidades LGPD
"""

import sys
import os
import json
from typing import List, Dict, Tuple
from pathlib import Path


# Importa os detectores do ner-lgpd
from core.detection.regex_detector import (
    identificar_dados_sensiveis_regex,
    identificar_nomes_proprios,
    identificar_localizacoes_brasileiras,
    identificar_organizacoes_brasileiras
)
from core.detection.ner_detector import identificar_entidades_ner
from core.preprocessing.text_processor import preprocessar_texto_para_ner
from ner_lgpd.models.ner_model import carregar_modelo_ner


# =============================================================================
# MAPEAMENTO DE TIPOS PARA TAGS BIO
# =============================================================================

TIPO_PARA_TAG = {
    'Nome': 'PESSOA',
    'CPF': 'CPF',
    'CNPJ': 'CNPJ',
    'RG': 'RG',
    'OAB': 'OAB',
    'Email': 'EMAIL',
    'Telefone': 'TELEFONE',
    'Endereço': 'ENDERECO',
    'CEP': 'CEP',
    'Data': 'DATA',
    'Conta Bancária': 'CONTA',
    'Cartão de Crédito': 'CARTAO',
    'PIS/PASEP': 'PIS',
    'Localização': 'LOCALIZACAO',
    'Organização': 'ORGANIZACAO',
    'Estado': 'LOCALIZACAO',
    'Capital': 'LOCALIZACAO',
    'Cidade(SP)': 'LOCALIZACAO',
    'Banco': 'ORGANIZACAO',
    'Instituição Federal': 'ORGANIZACAO',
    'Instituição Estadual': 'ORGANIZACAO',
    'Empresa': 'ORGANIZACAO',
    'Universidade/Ensino': 'ORGANIZACAO',
}


# =============================================================================
# CLASSE PRINCIPAL DO AUTO-ANOTADOR
# =============================================================================

class AutoAnnotator:
    """
    Anotador automático que usa os detectores do ner-lgpd para
    gerar anotações de entidades LGPD
    """
    
    def __init__(self, usar_regex=True, usar_ner=True, confianca_minima=0.75):
        """
        Inicializa o auto-anotador
        
        Args:
            usar_regex: Se deve usar detectores REGEX
            usar_ner: Se deve usar modelo NER
            confianca_minima: Confiança mínima para aceitar detecção
        """
        self.usar_regex = usar_regex
        self.usar_ner = usar_ner
        self.confianca_minima = confianca_minima
        self.modelo_ner = None
        
        if usar_ner:
            print("🤖 Carregando modelo NER...")
            self.modelo_ner = carregar_modelo_ner()
            if self.modelo_ner:
                print("✅ Modelo NER carregado com sucesso")
            else:
                print("⚠️  Falha ao carregar modelo NER, usando apenas REGEX")
                self.usar_ner = False
    
    def detectar_entidades(self, texto: str) -> List[Dict]:
        """
        Detecta entidades no texto usando REGEX e/ou NER
        
        Args:
            texto: Texto para análise
            
        Returns:
            Lista de entidades detectadas
        """
        dados_encontrados = []
        
        # Pré-processa texto
        texto_processado = preprocessar_texto_para_ner(texto)
        
        # REGEX
        if self.usar_regex:
            # Padrões estruturados
            dados_regex = identificar_dados_sensiveis_regex(
                texto_processado, self.confianca_minima
            )
            dados_encontrados.extend(dados_regex)
            
            # Nomes próprios
            nomes = identificar_nomes_proprios(
                texto_processado, self.confianca_minima
            )
            dados_encontrados.extend(nomes)
            
            # Localizações
            locais = identificar_localizacoes_brasileiras(
                texto_processado, self.confianca_minima
            )
            dados_encontrados.extend(locais)
            
            # Organizações
            orgs = identificar_organizacoes_brasileiras(
                texto_processado, self.confianca_minima
            )
            dados_encontrados.extend(orgs)
        
        # NER
        if self.usar_ner and self.modelo_ner:
            dados_ner = identificar_entidades_ner(
                texto_processado, self.modelo_ner, self.confianca_minima
            )
            dados_encontrados.extend(dados_ner)
        
        # Remove duplicatas
        dados_unicos = self._remover_duplicatas(dados_encontrados)
        
        return dados_unicos
    
    def _remover_duplicatas(self, dados: List[Dict]) -> List[Dict]:
        """Remove detecções duplicadas, priorizando maior confiança"""
        prioridade_fonte = {'NER': 3, 'REGEX': 2, 'REGEX_NOMES': 1, 
                           'REGEX_LOCALIZACOES': 1, 'REGEX_ORGANIZACOES': 1}
        
        dados_unicos = {}
        
        for dado in dados:
            valor = dado['valor'].lower()
            fonte_atual = dado.get('fonte', 'REGEX')
            confianca_atual = dado.get('confianca', 0.5)
            
            if valor not in dados_unicos:
                dados_unicos[valor] = dado
            else:
                dado_existente = dados_unicos[valor]
                fonte_existente = dado_existente.get('fonte', 'REGEX')
                confianca_existente = dado_existente.get('confianca', 0.5)
                
                # Prioriza maior confiança, depois fonte
                if (confianca_atual > confianca_existente or
                    (confianca_atual == confianca_existente and
                     prioridade_fonte.get(fonte_atual, 0) > 
                     prioridade_fonte.get(fonte_existente, 0))):
                    dados_unicos[valor] = dado
        
        return list(dados_unicos.values())
    
    def anotar_texto(self, texto: str) -> Dict:
        """
        Anota um texto completo com entidades detectadas
        
        Args:
            texto: Texto para anotar
            
        Returns:
            Dicionário com texto e entidades anotadas
        """
        entidades = self.detectar_entidades(texto)
        
        # Converte para formato de anotação
        entidades_formatadas = []
        for ent in entidades:
            # Mapeia tipo para tag padronizada
            tipo_original = ent.get('tipo', 'OUTROS')
            tag = TIPO_PARA_TAG.get(tipo_original, tipo_original.upper())
            
            entidades_formatadas.append({
                'inicio': ent.get('posicao_inicio', 0),
                'fim': ent.get('posicao_fim', 0),
                'tipo': tag,
                'valor': ent.get('valor', ''),
                'confianca': ent.get('confianca', 0.0),
                'fonte': ent.get('fonte', 'UNKNOWN')
            })
        
        return {
            'texto': texto,
            'entidades': entidades_formatadas,
            'metadados': {
                'total_entidades': len(entidades_formatadas),
                'tipos_unicos': len(set(e['tipo'] for e in entidades_formatadas)),
                'confianca_media': sum(e['confianca'] for e in entidades_formatadas) / len(entidades_formatadas) if entidades_formatadas else 0
            }
        }
    
    def anotar_batch(self, textos: List[str], mostrar_progresso=True) -> List[Dict]:
        """
        Anota múltiplos textos
        
        Args:
            textos: Lista de textos para anotar
            mostrar_progresso: Se deve mostrar barra de progresso
            
        Returns:
            Lista de anotações
        """
        anotacoes = []
        
        for i, texto in enumerate(textos):
            if mostrar_progresso and (i + 1) % 10 == 0:
                print(f"Processado: {i + 1}/{len(textos)} textos")
            
            anotacao = self.anotar_texto(texto)
            anotacoes.append(anotacao)
        
        return anotacoes
    
    def salvar_anotacoes(self, anotacoes: List[Dict], caminho_saida: str):
        """Salva anotações em JSON"""
        import numpy as np

        caminho_arquivo = Path(caminho_saida)
        caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)

        # Converter float32/numpy types para tipos Python nativos
        def converter_tipos(obj):
            if isinstance(obj, dict):
                return {k: converter_tipos(v) for k, v in obj.items()}
            elif isinstance(obj, list):
                return [converter_tipos(item) for item in obj]
            elif isinstance(obj, np.floating):
                return float(obj)
            elif isinstance(obj, np.integer):
                return int(obj)
            return obj

        anotacoes_convertidas = converter_tipos(anotacoes)

        with open(caminho_arquivo, 'w', encoding='utf-8') as f:
            json.dump(anotacoes_convertidas, f, ensure_ascii=False, indent=2)

        print(f"✅ {len(anotacoes)} textos anotados salvos em: {caminho_saida}")


# =============================================================================
# FUNÇÕES AUXILIARES
# =============================================================================

def carregar_textos_raw(diretorio: str) -> List[str]:
    """
    Carrega textos brutos de um diretório
    
    Args:
        diretorio: Caminho do diretório com arquivos .txt
        
    Returns:
        Lista de textos
    """
    textos = []
    diretorio_path = Path(diretorio)
    
    for arquivo in diretorio_path.glob("*.txt"):
        with open(arquivo, 'r', encoding='utf-8') as f:
            textos.append(f.read())
    
    print(f"📁 Carregados {len(textos)} textos de {diretorio}")
    return textos


# =============================================================================
# EXEMPLO DE USO
# =============================================================================

if __name__ == "__main__":
    # Exemplo de uso do auto-anotador
    
    # 1. Inicializar anotador
    print("🚀 Inicializando auto-anotador...")
    anotador = AutoAnnotator(
        usar_regex=True,
        usar_ner=True,
        confianca_minima=0.75
    )
    
    # 2. Texto de exemplo
    texto_exemplo = """
    PROCESSO Nº 1234567-89.2024.8.26.0100
    
    AUTOR: João da Silva Santos
    CPF: 123.456.789-00
    RG: 12.345.678-9
    Endereço: Rua das Flores, 123, São Paulo - SP
    CEP: 01234-567
    Email: joao.silva@email.com
    Telefone: (11) 98765-4321
    
    ADVOGADO: Dr. Pedro Oliveira
    OAB/SP 123.456
    
    Trata-se de ação movida pelo autor contra a empresa XYZ Ltda,
    CNPJ 12.345.678/0001-90, com sede em Santos - SP.
    """
    
    # 3. Anotar texto
    print("\n📝 Anotando texto de exemplo...")
    anotacao = anotador.anotar_texto(texto_exemplo)
    
    # 4. Mostrar resultados
    print("\n=== RESULTADO DA ANOTAÇÃO ===")
    print(f"Total de entidades: {anotacao['metadados']['total_entidades']}")
    print(f"Tipos únicos: {anotacao['metadados']['tipos_unicos']}")
    print(f"Confiança média: {anotacao['metadados']['confianca_media']:.2%}")
    
    print("\nEntidades detectadas:")
    for ent in anotacao['entidades']:
        print(f"  {ent['tipo']:15} | {ent['valor']:30} | Confiança: {ent['confianca']:.2%} | Fonte: {ent['fonte']}")
    
    # 5. Salvar anotação
    print("\n💾 Salvando anotação...")
    anotador.salvar_anotacoes([anotacao], '/tmp/anotacao_exemplo.json')
    
    # 6. Exemplo com múltiplos textos
    # textos = carregar_textos_raw('data/raw_texts')
    # anotacoes = anotador.anotar_batch(textos)
    # anotador.salvar_anotacoes(anotacoes, 'data/annotated/dataset.json')
