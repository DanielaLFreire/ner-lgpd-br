"""
Detector principal de entidades LGPD
"""

from typing import List, Dict, Optional
from .models.model import carregar_modelo
from .utils.preprocessing import preprocessar_texto


class NERDetector:
    """
    Detector de entidades relacionadas à LGPD
    
    Identifica dados pessoais e sensíveis em textos em português,
    incluindo: CPF, CNPJ, RG, nomes, emails, telefones, endereços, etc.
    
    Exemplo:
        >>> detector = NERDetector()
        >>> texto = "João Silva, CPF 123.456.789-00"
        >>> entidades = detector.detectar(texto)
        >>> print(entidades)
        [
            {
                'tipo': 'PESSOA',
                'valor': 'João Silva',
                'inicio': 0,
                'fim': 10,
                'confianca': 0.95
            },
            {
                'tipo': 'CPF',
                'valor': '123.456.789-00',
                'inicio': 17,
                'fim': 31,
                'confianca': 0.98
            }
        ]
    """
    
    def __init__(
        self,
        caminho_modelo: Optional[str] = None,
        confianca_minima: float = 0.75,
        device: str = 'cpu'
    ):
        """
        Inicializa o detector
        
        Args:
            caminho_modelo: Caminho para modelo customizado (usa modelo padrão se None)
            confianca_minima: Threshold de confiança (0.0 a 1.0)
            device: Dispositivo para inferência ('cpu' ou 'cuda')
        """
        self.confianca_minima = confianca_minima
        self.device = device
        
        # Carrega modelo
        self.pipeline = carregar_modelo(caminho_modelo, device)
        
        if self.pipeline is None:
            raise RuntimeError("Falha ao carregar modelo NER")
    
    def detectar(
        self,
        texto: str,
        confianca_minima: Optional[float] = None,
        preprocessar: bool = True
    ) -> List[Dict]:
        """
        Detecta entidades LGPD no texto
        
        Args:
            texto: Texto para análise
            confianca_minima: Confiança mínima (sobrescreve default)
            preprocessar: Se deve preprocessar o texto
            
        Returns:
            Lista de dicionários com entidades detectadas
        """
        if not texto or not texto.strip():
            return []
        
        # Usa confiança mínima específica ou default
        threshold = confianca_minima if confianca_minima is not None else self.confianca_minima
        
        # Pré-processa texto se necessário
        if preprocessar:
            texto_processado = preprocessar_texto(texto)
        else:
            texto_processado = texto
        
        # Executa pipeline NER
        try:
            entidades_raw = self.pipeline(texto_processado)
        except Exception as e:
            print(f"Erro ao processar texto: {e}")
            return []
        
        # Formata resultados
        entidades = []
        for ent in entidades_raw:
            if ent['score'] < threshold:
                continue
            
            # Remove prefixos B- e I-
            tipo = ent['entity_group'].replace('B-', '').replace('I-', '')
            
            # Limpa valor
            valor = ent['word'].strip()
            valor = valor.replace('##', '')  # Remove tokens BERT
            
            if len(valor) < 2:
                continue
            
            # Encontra posição no texto original
            inicio, fim = self._encontrar_posicao(texto, valor)
            
            entidades.append({
                'tipo': tipo,
                'valor': valor,
                'inicio': inicio,
                'fim': fim,
                'confianca': round(ent['score'], 3)
            })
        
        # Remove duplicatas
        entidades = self._remover_duplicatas(entidades)
        
        # Ordena por posição
        entidades.sort(key=lambda x: x['inicio'])
        
        return entidades
    
    def detectar_batch(
        self,
        textos: List[str],
        confianca_minima: Optional[float] = None,
        preprocessar: bool = True
    ) -> List[List[Dict]]:
        """
        Detecta entidades em múltiplos textos
        
        Args:
            textos: Lista de textos
            confianca_minima: Confiança mínima
            preprocessar: Se deve preprocessar os textos
            
        Returns:
            Lista de listas de entidades (uma lista por texto)
        """
        resultados = []
        for texto in textos:
            entidades = self.detectar(texto, confianca_minima, preprocessar)
            resultados.append(entidades)
        return resultados
    
    def anonimizar(
        self,
        texto: str,
        confianca_minima: Optional[float] = None,
        substituir_por: str = '[REDACTED]'
    ) -> str:
        """
        Detecta e anonimiza entidades no texto
        
        Args:
            texto: Texto para anonimizar
            confianca_minima: Confiança mínima
            substituir_por: String para substituir entidades
            
        Returns:
            Texto anonimizado
        """
        entidades = self.detectar(texto, confianca_minima, preprocessar=False)
        
        # Ordena por posição decrescente para não afetar índices
        entidades.sort(key=lambda x: x['inicio'], reverse=True)
        
        texto_anonimizado = texto
        for ent in entidades:
            inicio = ent['inicio']
            fim = ent['fim']
            
            # Substitui entidade
            texto_anonimizado = (
                texto_anonimizado[:inicio] +
                substituir_por +
                texto_anonimizado[fim:]
            )
        
        return texto_anonimizado
    
    def estatisticas(self, texto: str) -> Dict:
        """
        Retorna estatísticas sobre entidades detectadas
        
        Args:
            texto: Texto para análise
            
        Returns:
            Dicionário com estatísticas
        """
        entidades = self.detectar(texto)
        
        # Conta por tipo
        contagem_tipos = {}
        for ent in entidades:
            tipo = ent['tipo']
            contagem_tipos[tipo] = contagem_tipos.get(tipo, 0) + 1
        
        # Calcula confiança média
        if entidades:
            confianca_media = sum(e['confianca'] for e in entidades) / len(entidades)
        else:
            confianca_media = 0.0
        
        return {
            'total_entidades': len(entidades),
            'tipos_unicos': len(contagem_tipos),
            'contagem_por_tipo': contagem_tipos,
            'confianca_media': round(confianca_media, 3)
        }
    
    def _encontrar_posicao(self, texto: str, valor: str) -> tuple:
        """Encontra posição de um valor no texto"""
        try:
            inicio = texto.find(valor)
            if inicio != -1:
                return (inicio, inicio + len(valor))
            
            # Tenta case-insensitive
            inicio = texto.lower().find(valor.lower())
            if inicio != -1:
                return (inicio, inicio + len(valor))
            
            return (0, 0)
        except:
            return (0, 0)
    
    def _remover_duplicatas(self, entidades: List[Dict]) -> List[Dict]:
        """Remove entidades duplicadas"""
        unicos = {}
        
        for ent in entidades:
            chave = f"{ent['valor'].lower()}_{ent['tipo']}"
            
            if chave not in unicos:
                unicos[chave] = ent
            else:
                # Mantém a de maior confiança
                if ent['confianca'] > unicos[chave]['confianca']:
                    unicos[chave] = ent
        
        return list(unicos.values())


# =============================================================================
# FUNÇÕES AUXILIARES PARA USO RÁPIDO
# =============================================================================

def detectar_entidades(texto: str, confianca_minima: float = 0.75) -> List[Dict]:
    """
    Função auxiliar para detecção rápida
    
    Args:
        texto: Texto para análise
        confianca_minima: Confiança mínima
        
    Returns:
        Lista de entidades
    """
    detector = NERDetector(confianca_minima=confianca_minima)
    return detector.detectar(texto)


def anonimizar_texto(texto: str, confianca_minima: float = 0.75) -> str:
    """
    Função auxiliar para anonimização rápida
    
    Args:
        texto: Texto para anonimizar
        confianca_minima: Confiança mínima
        
    Returns:
        Texto anonimizado
    """
    detector = NERDetector(confianca_minima=confianca_minima)
    return detector.anonimizar(texto)
