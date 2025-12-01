"""
NER-LGPD: Biblioteca para detecção de dados pessoais/sensíveis (LGPD) em português

Esta biblioteca fornece um modelo NER treinado especificamente para identificar
dados pessoais e sensíveis conforme a Lei Geral de Proteção de Dados (LGPD).

Uso básico:
    >>> from ner_lgpd import NERDetector
    >>> detector = NERDetector()
    >>> texto = "João Silva, CPF 123.456.789-00, mora em São Paulo"
    >>> entidades = detector.detectar(texto)
    >>> print(entidades)
"""

__version__ = "0.1.0"
__author__ = "Seu Nome"
__license__ = "MIT"

from .detector import NERDetector
from .models.model import carregar_modelo

__all__ = ['NERDetector', 'carregar_modelo']