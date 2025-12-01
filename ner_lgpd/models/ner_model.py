
from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline

# =============================================================================
# CARREGAMENTO DE MODELO NER
# =============================================================================

def carregar_modelo_ner():
    """Carrega modelo NER multilíngue"""
    try:
        
        tokenizer = AutoTokenizer.from_pretrained("Babelscape/wikineural-multilingual-ner")
        model = AutoModelForTokenClassification.from_pretrained("Babelscape/wikineural-multilingual-ner")

        ner_pipeline = pipeline(
            "ner",
            model=model,
            tokenizer=tokenizer,
            aggregation_strategy="simple",
            device=-1
        )

        return ner_pipeline

    except Exception as e:
        print(f"Erro ao carregar modelo NER: {e}")
        return None