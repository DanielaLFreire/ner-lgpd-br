"""
Exemplo completo de uso da biblioteca NER-LGPD

Este script demonstra:
1. Detecção básica de entidades
2. Anonimização de texto
3. Processamento em lote
4. Estatísticas e análises
"""

import sys
sys.path.insert(0, '/tmp')  # Ajusta path para importar módulo

from ner_lgpd import NERDetector


def exemplo_deteccao_basica():
    """Demonstra detecção básica de entidades"""
    print("="*70)
    print("1. DETECÇÃO BÁSICA DE ENTIDADES")
    print("="*70)
    
    # Texto de exemplo (documento jurídico fictício)
    texto = """
    PROCESSO Nº 1234567-89.2024.8.26.0100
    
    AUTOR: João da Silva Santos
    CPF: 123.456.789-00
    RG: 12.345.678-9
    Endereço: Rua das Flores, 123, Jardim Paulista, São Paulo - SP
    CEP: 01234-567
    Email: joao.silva@email.com
    Telefone: (11) 98765-4321
    
    ADVOGADO: Dr. Pedro Oliveira
    OAB/SP 123.456
    
    RÉU: Empresa XYZ Tecnologia Ltda
    CNPJ: 12.345.678/0001-90
    Endereço: Av. Paulista, 1000, São Paulo - SP
    
    Trata-se de ação movida pelo autor em 15/03/2024.
    Conta bancária para depósito: Agência 1234, Conta 56789-0
    """
    
    # Inicializar detector
    detector = NERDetector(confianca_minima=0.75)
    
    # Detectar entidades
    entidades = detector.detectar(texto)
    
    # Mostrar resultados
    print(f"\n✅ {len(entidades)} entidades detectadas:\n")
    
    for ent in entidades:
        print(f"  {ent['tipo']:15} | {ent['valor']:40} | {ent['confianca']:.0%}")
    
    print()


def exemplo_anonimizacao():
    """Demonstra anonimização de texto"""
    print("="*70)
    print("2. ANONIMIZAÇÃO DE TEXTO")
    print("="*70)
    
    texto_original = """
    Eu, Maria Santos, CPF 987.654.321-00, residente na Rua das Acácias, 456,
    Belo Horizonte - MG, autorizo o processamento dos meus dados pessoais.
    
    Contato: maria.santos@email.com ou (31) 99876-5432
    """
    
    detector = NERDetector()
    
    # Anonimizar
    texto_anonimizado = detector.anonimizar(texto_original)
    
    print("\n📄 TEXTO ORIGINAL:")
    print(texto_original)
    
    print("\n🔒 TEXTO ANONIMIZADO:")
    print(texto_anonimizado)
    
    print()


def exemplo_estatisticas():
    """Demonstra análise estatística"""
    print("="*70)
    print("3. ESTATÍSTICAS E ANÁLISES")
    print("="*70)
    
    documentos = [
        "João Silva, CPF 111.222.333-44, email: joao@email.com",
        "Maria Santos, CPF 555.666.777-88, telefone: (11) 91234-5678",
        "Pedro Oliveira, OAB/SP 999.888, residente em São Paulo",
        "Empresa ABC Ltda, CNPJ 12.345.678/0001-90, Av. Paulista, 1000",
        "Ana Costa, email: ana@email.com, CEP: 01234-567"
    ]
    
    detector = NERDetector()
    
    print(f"\n📊 Analisando {len(documentos)} documentos...\n")
    
    # Análise individual
    for i, doc in enumerate(documentos, 1):
        stats = detector.estatisticas(doc)
        print(f"Doc {i}: {stats['total_entidades']} entidades | "
              f"Tipos: {', '.join(stats['contagem_por_tipo'].keys())}")
    
    # Análise consolidada
    print("\n📈 ANÁLISE CONSOLIDADA:")
    
    todas_entidades = []
    for doc in documentos:
        todas_entidades.extend(detector.detectar(doc))
    
    tipos = {}
    for ent in todas_entidades:
        tipos[ent['tipo']] = tipos.get(ent['tipo'], 0) + 1
    
    print(f"\nTotal geral: {len(todas_entidades)} entidades")
    print("\nDistribuição por tipo:")
    for tipo, count in sorted(tipos.items(), key=lambda x: x[1], reverse=True):
        print(f"  {tipo:15} : {count:3} ({count/len(todas_entidades)*100:.1f}%)")
    
    print()


def exemplo_batch_processing():
    """Demonstra processamento em lote"""
    print("="*70)
    print("4. PROCESSAMENTO EM LOTE")
    print("="*70)
    
    textos = [
        "João Silva, CPF 123.456.789-00",
        "Maria Santos, email: maria@email.com, Tel: (11) 98765-4321",
        "CNPJ: 12.345.678/0001-90, Endereço: Rua ABC, 123",
        "OAB/SP 123.456, residente em São Paulo - SP",
        "Conta: Agência 1234, Conta 56789-0, CEP: 01234-567"
    ]
    
    detector = NERDetector()
    
    print(f"\n🔄 Processando {len(textos)} textos em lote...\n")
    
    # Processar em lote
    resultados = detector.detectar_batch(textos)
    
    # Mostrar resultados
    for i, (texto, entidades) in enumerate(zip(textos, resultados), 1):
        print(f"Texto {i}: \"{texto[:50]}...\"")
        print(f"  → {len(entidades)} entidades: ", end="")
        print(", ".join(f"{e['tipo']}" for e in entidades))
        print()


def exemplo_customizacao():
    """Demonstra opções de customização"""
    print("="*70)
    print("5. CUSTOMIZAÇÃO E CONFIGURAÇÕES")
    print("="*70)
    
    texto = "João Silva, CPF 123.456.789-00, email: joao@email.com"
    
    # Diferentes níveis de confiança
    print("\n🎯 Testando diferentes níveis de confiança:\n")
    
    for confianca in [0.5, 0.75, 0.9]:
        detector = NERDetector(confianca_minima=confianca)
        entidades = detector.detectar(texto)
        print(f"  Confiança {confianca:.0%}: {len(entidades)} entidades detectadas")
    
    # Anonimização customizada
    print("\n🔒 Anonimização customizada:\n")
    
    detector = NERDetector()
    
    # Diferentes substituições
    anon1 = detector.anonimizar(texto, substituir_por="[DADO_SENSÍVEL]")
    print(f"  Padrão 1: {anon1}")
    
    anon2 = detector.anonimizar(texto, substituir_por="***")
    print(f"  Padrão 2: {anon2}")
    
    anon3 = detector.anonimizar(texto, substituir_por="█████")
    print(f"  Padrão 3: {anon3}")
    
    print()


def exemplo_completo():
    """Executa todos os exemplos"""
    print("\n" + "="*70)
    print(" "*15 + "NER-LGPD: EXEMPLOS DE USO")
    print("="*70 + "\n")
    
    try:
        exemplo_deteccao_basica()
        exemplo_anonimizacao()
        exemplo_estatisticas()
        exemplo_batch_processing()
        exemplo_customizacao()
        
        print("="*70)
        print("✅ TODOS OS EXEMPLOS EXECUTADOS COM SUCESSO!")
        print("="*70)
        
    except Exception as e:
        print(f"\n❌ Erro ao executar exemplos: {e}")
        print("\n💡 Certifique-se de que:")
        print("  1. A biblioteca está instalada corretamente")
        print("  2. Existe um modelo treinado disponível")
        print("  3. As dependências estão instaladas")


if __name__ == "__main__":
    exemplo_completo()
