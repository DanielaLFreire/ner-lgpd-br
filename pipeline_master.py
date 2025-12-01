#!/usr/bin/env python3
"""
Pipeline Master - NER-LGPD

Este script executa todo o pipeline de criação da biblioteca NER-LGPD:
1. Coleta/geração de textos
2. Anotação automática usando detectores do ner-lgpd
3. Geração de datasets de treinamento
4. Treinamento do modelo
5. Avaliação
6. Publicação da biblioteca

USO:
    python pipeline_master.py --modo [coleta|anotar|gerar|treinar|avaliar|completo]
    
EXEMPLOS:
    # Pipeline completo
    python pipeline_master.py --modo completo
    
    # Apenas anotação
    python pipeline_master.py --modo anotar --textos data/raw_texts --output data/annotated
    
    # Apenas treinamento
    python pipeline_master.py --modo treinar --datasets data/datasets --epochs 10
"""

import argparse
import sys
from pathlib import Path
import json

# Adiciona paths necessários
sys.path.insert(0, str(Path(__file__).parent / "ner-lgpd"))
sys.path.insert(0, str(Path(__file__).parent / "training"))


# =============================================================================
# ETAPA 1: COLETA/GERAÇÃO DE TEXTOS
# =============================================================================

def etapa_coleta_textos(num_textos=1000, output_dir='data/raw_texts'):
    """
    Gera textos sintéticos para treinamento
    
    Args:
        num_textos: Quantidade de textos a gerar
        output_dir: Diretório de saída
    """
    print("\n" + "="*70)
    print("ETAPA 1: COLETA/GERAÇÃO DE TEXTOS")
    print("="*70)
    
    from faker import Faker
    import random
    
    fake = Faker('pt_BR')
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Templates de documentos variados
    templates = [
        # Documento simples
        """Nome: {nome}
CPF: {cpf}
Email: {email}
Telefone: {telefone}""",
        
        # Processo judicial
        """PROCESSO Nº {processo}

AUTOR: {nome}
CPF: {cpf}
RG: {rg}
Endereço: {endereco}
CEP: {cep}
Email: {email}
Telefone: {telefone}

ADVOGADO: {advogado}
OAB/{uf} {oab}

Data de nascimento: {data_nasc}""",
        
        # Documento empresarial
        """CONTRATO DE PRESTAÇÃO DE SERVIÇOS

CONTRATANTE: {empresa}
CNPJ: {cnpj}
Endereço: {endereco_empresa}

CONTRATADO: {nome}
CPF: {cpf}
Email: {email}

Data de assinatura: {data}""",
        
        # Cadastro
        """FICHA CADASTRAL

Nome completo: {nome}
CPF: {cpf}
RG: {rg}
Data de nascimento: {data_nasc}
Endereço: {endereco}
CEP: {cep}
Cidade: {cidade}
Email: {email}
Telefone: {telefone}
Celular: {celular}""",
        
        # Autorização
        """AUTORIZAÇÃO DE PROCESSAMENTO DE DADOS

Eu, {nome}, portador(a) do CPF {cpf}, residente em {endereco},
{cidade}, CEP {cep}, autorizo o processamento dos meus dados pessoais.

Email para contato: {email}
Telefone: {telefone}

Data: {data}"""
    ]
    
    print(f"📝 Gerando {num_textos} textos sintéticos...")
    
    textos_gerados = []
    
    for i in range(num_textos):
        template = random.choice(templates)
        
        # Gera dados fictícios
        dados = {
            'nome': fake.name(),
            'cpf': fake.cpf(),
            'rg': fake.rg(),
            'cnpj': fake.cnpj(),
            'email': fake.email(),
            'telefone': fake.phone_number(),
            'celular': fake.cellphone_number(),
            'endereco': fake.street_address(),
            'endereco_empresa': fake.street_address(),
            'cep': fake.postcode(),
            'cidade': fake.city(),
            'uf': fake.estado_sigla(),
            'data': fake.date(),
            'data_nasc': fake.date_of_birth(minimum_age=18, maximum_age=80).strftime('%d/%m/%Y'),
            'processo': f"{random.randint(1000000, 9999999)}-{random.randint(10, 99)}.{random.randint(2020, 2024)}.8.26.{random.randint(0, 9):04d}",
            'advogado': f"Dr. {fake.name()}",
            'oab': f"{random.randint(100000, 999999)}",
            'empresa': fake.company(),
        }
        
        texto = template.format(**dados)
        textos_gerados.append(texto)
        
        # Salva em arquivo individual
        with open(output_path / f"texto_{i+1:04d}.txt", 'w', encoding='utf-8') as f:
            f.write(texto)
        
        if (i + 1) % 100 == 0:
            print(f"  Gerados: {i+1}/{num_textos}")
    
    print(f"✅ {len(textos_gerados)} textos salvos em: {output_dir}")
    return textos_gerados


# =============================================================================
# ETAPA 2: ANOTAÇÃO AUTOMÁTICA
# =============================================================================

def etapa_anotacao(input_dir='data/raw_texts', output_file='data/annotated/dataset.json'):
    """
    Anota textos automaticamente usando detectores do ner-lgpd
    
    Args:
        input_dir: Diretório com textos brutos
        output_file: Arquivo de saída com anotações
    """
    print("\n" + "="*70)
    print("ETAPA 2: ANOTAÇÃO AUTOMÁTICA")
    print("="*70)
    
    from training.auto_annotator import AutoAnnotator, carregar_textos_raw
    
    # Carrega textos
    textos = carregar_textos_raw(input_dir)
    
    if not textos:
        print("⚠️  Nenhum texto encontrado. Execute a etapa de coleta primeiro.")
        return None
    
    # Inicializa anotador
    print("\n🤖 Inicializando auto-anotador...")
    anotador = AutoAnnotator(
        usar_regex=True,
        usar_ner=True,
        confianca_minima=0.75
    )
    
    # Anota textos
    print(f"\n📝 Anotando {len(textos)} textos...")
    anotacoes = anotador.anotar_batch(textos, mostrar_progresso=True)
    
    # Salva anotações
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    anotador.salvar_anotacoes(anotacoes, output_file)
    
    # Mostra estatísticas
    total_entidades = sum(len(a['entidades']) for a in anotacoes)
    print(f"\n📊 Estatísticas:")
    print(f"  Total de entidades anotadas: {total_entidades}")
    print(f"  Média por texto: {total_entidades / len(anotacoes):.1f}")
    
    return anotacoes


# =============================================================================
# ETAPA 3: GERAÇÃO DE DATASETS
# =============================================================================

def etapa_geracao_datasets(
    input_file='data/annotated/dataset.json',
    output_dir='data/datasets'
):
    """
    Gera datasets de treinamento, validação e teste
    
    Args:
        input_file: Arquivo com anotações
        output_dir: Diretório de saída
    """
    print("\n" + "="*70)
    print("ETAPA 3: GERAÇÃO DE DATASETS")
    print("="*70)
    
    from training.dataset_generator import pipeline_geracao_dataset
    
    treino, val, teste = pipeline_geracao_dataset(
        caminho_anotacoes=input_file,
        diretorio_saida=output_dir,
        prefixo='lgpd_ner'
    )
    
    return treino, val, teste


# =============================================================================
# ETAPA 4: TREINAMENTO
# =============================================================================

def etapa_treinamento(
    datasets_dir='data/datasets',
    output_dir='modelo_ner_lgpd',
    epochs=10,
    batch_size=8
):
    """
    Treina modelo NER
    
    Args:
        datasets_dir: Diretório com datasets
        output_dir: Diretório para salvar modelo
        epochs: Número de épocas
        batch_size: Tamanho do batch
    """
    print("\n" + "="*70)
    print("ETAPA 4: TREINAMENTO DO MODELO")
    print("="*70)
    
    from training.train import pipeline_treinamento
    
    trainer = pipeline_treinamento(
        dir_datasets=datasets_dir,
        dir_output=output_dir,
        modelo_base='neuralmind/bert-base-portuguese-cased',
        epochs=epochs,
        batch_size=batch_size,
        use_gpu=False  # Mude para True se tiver GPU
    )
    
    return trainer


# =============================================================================
# ETAPA 5: AVALIAÇÃO
# =============================================================================

def etapa_avaliacao(modelo_dir='modelo_ner_lgpd'):
    """
    Avalia modelo treinado
    
    Args:
        modelo_dir: Diretório do modelo
    """
    print("\n" + "="*70)
    print("ETAPA 5: AVALIAÇÃO DO MODELO")
    print("="*70)
    
    from training.evaluate import avaliar_modelo
    
    # TODO: Implementar avaliação completa
    print("💡 Avaliação detalhada será implementada")
    print(f"📁 Modelo em: {modelo_dir}")


# =============================================================================
# PIPELINE COMPLETO
# =============================================================================

def pipeline_completo(
    num_textos=1000,
    epochs=10,
    batch_size=8
):
    """
    Executa pipeline completo
    
    Args:
        num_textos: Quantidade de textos a gerar
        epochs: Épocas de treinamento
        batch_size: Tamanho do batch
    """
    print("\n" + "="*70)
    print(" "*20 + "PIPELINE COMPLETO NER-LGPD")
    print("="*70)
    
    try:
        # 1. Coleta
        textos = etapa_coleta_textos(num_textos=num_textos)
        
        # 2. Anotação
        anotacoes = etapa_anotacao()
        
        if not anotacoes:
            print("❌ Falha na anotação. Abortando.")
            return
        
        # 3. Geração de datasets
        treino, val, teste = etapa_geracao_datasets()
        
        # 4. Treinamento
        trainer = etapa_treinamento(epochs=epochs, batch_size=batch_size)
        
        # 5. Avaliação
        etapa_avaliacao()
        
        print("\n" + "="*70)
        print("✅ PIPELINE COMPLETO EXECUTADO COM SUCESSO!")
        print("="*70)
        print("\n📦 Próximos passos:")
        print("  1. Teste o modelo treinado")
        print("  2. Ajuste hiperparâmetros se necessário")
        print("  3. Publique a biblioteca (python setup.py sdist bdist_wheel)")
        print()
        
    except Exception as e:
        print(f"\n❌ Erro no pipeline: {e}")
        import traceback
        traceback.print_exc()


# =============================================================================
# MAIN
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description='Pipeline Master - NER-LGPD',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    
    parser.add_argument(
        '--modo',
        choices=['coleta', 'anotar', 'gerar', 'treinar', 'avaliar', 'completo'],
        default='completo',
        help='Etapa do pipeline a executar'
    )
    
    parser.add_argument('--textos', type=int, default=1000, help='Número de textos a gerar')
    parser.add_argument('--epochs', type=int, default=10, help='Épocas de treinamento')
    parser.add_argument('--batch', type=int, default=8, help='Tamanho do batch')
    parser.add_argument('--input', type=str, help='Diretório/arquivo de entrada')
    parser.add_argument('--output', type=str, help='Diretório/arquivo de saída')
    
    args = parser.parse_args()
    
    if args.modo == 'coleta':
        output = args.output or 'data/raw_texts'
        etapa_coleta_textos(num_textos=args.textos, output_dir=output)
    
    elif args.modo == 'anotar':
        input_dir = args.input or 'data/raw_texts'
        output_file = args.output or 'data/annotated/dataset.json'
        etapa_anotacao(input_dir=input_dir, output_file=output_file)
    
    elif args.modo == 'gerar':
        input_file = args.input or 'data/annotated/dataset.json'
        output_dir = args.output or 'data/datasets'
        etapa_geracao_datasets(input_file=input_file, output_dir=output_dir)
    
    elif args.modo == 'treinar':
        datasets_dir = args.input or 'data/datasets'
        output_dir = args.output or 'modelo_ner_lgpd'
        etapa_treinamento(
            datasets_dir=datasets_dir,
            output_dir=output_dir,
            epochs=args.epochs,
            batch_size=args.batch
        )
    
    elif args.modo == 'avaliar':
        modelo_dir = args.input or 'modelo_ner_lgpd'
        etapa_avaliacao(modelo_dir=modelo_dir)
    
    elif args.modo == 'completo':
        pipeline_completo(
            num_textos=args.textos,
            epochs=args.epochs,
            batch_size=args.batch
        )


if __name__ == "__main__":
    main()
