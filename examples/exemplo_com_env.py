"""
Exemplo de uso com arquivo .env
"""

# 1. As configurações são carregadas automaticamente
from ner_lgpd.config import mostrar_configuracoes

# Mostrar configurações atuais
print("🔍 Verificando configurações carregadas do .env:\n")
mostrar_configuracoes()


# 2. Usar detector com configurações do .env
from ner_lgpd import NERDetector

print("\n" + "="*70)
print("🤖 Inicializando detector com configurações do .env")
print("="*70)

# O detector usa automaticamente as configurações do .env
detector = NERDetector()

# Testar detecção
texto = """
João da Silva Santos
CPF: 123.456.789-00
Email: joao.silva@email.com
Telefone: (11) 98765-4321
Endereço: Rua das Flores, 123, São Paulo - SP
CEP: 01234-567
"""

print("\n📝 Texto de teste:")
print(texto)

entidades = detector.detectar(texto)

print(f"\n✅ {len(entidades)} entidades detectadas:\n")
for ent in entidades:
    print(f"  {ent['tipo']:15} | {ent['valor']:40} | {ent['confianca']:.0%}")


# 3. Usar valores específicos do .env
print("\n" + "="*70)
print("⚙️  Usando valores específicos do .env")
print("="*70)

from ner_lgpd.config import (
    MODEL_PATH, 
    DEVICE, 
    CONFIANCA_MINIMA,
    MODELO_BASE,
    EPOCHS
)

print(f"""
Configurações atuais:
  📁 Modelo: {MODEL_PATH}
  💻 Dispositivo: {DEVICE}
  🎯 Confiança mínima: {CONFIANCA_MINIMA}
  🤖 Modelo base (treinamento): {MODELO_BASE}
  🔁 Épocas (treinamento): {EPOCHS}
""")


# 4. Sobrescrever configurações (se necessário)
print("\n" + "="*70)
print("🔧 Sobrescrevendo configurações pontualmente")
print("="*70)

# Criar detector com confiança diferente do .env
detector_rigoroso = NERDetector(confianca_minima=0.90)

print(f"\n🔒 Detector rigoroso (confiança 90%):")
entidades_rigorosas = detector_rigoroso.detectar(texto)
print(f"  {len(entidades_rigorosas)} entidades detectadas")

# Comparar
print(f"\n📊 Comparação:")
print(f"  Padrão (.env): {len(entidades)} entidades")
print(f"  Rigoroso (90%): {len(entidades_rigorosas)} entidades")
print(f"  Diferença: {len(entidades) - len(entidades_rigorosas)} entidades a menos")


# 5. Alterar .env em tempo de execução (não recomendado, mas possível)
print("\n" + "="*70)
print("⚡ Alterar configurações em tempo de execução")
print("="*70)

import os

print(f"\nAntes: DEVICE = {os.getenv('DEVICE')}")

# Alterar temporariamente (apenas nesta execução)
os.environ['DEVICE'] = 'cuda'

print(f"Depois: DEVICE = {os.getenv('DEVICE')}")
print("\n⚠️  Nota: Esta alteração NÃO modifica o arquivo .env")
print("   É apenas para esta execução do programa")


print("\n" + "="*70)
print("✅ Exemplo concluído!")
print("="*70)
print("""
💡 Dicas:
  1. Edite o arquivo .env para alterar configurações permanentemente
  2. Use .env.example como template
  3. Nunca versione o .env no Git
  4. Reinicie o programa após alterar o .env
""")
