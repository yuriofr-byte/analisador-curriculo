import pytest
import os


@pytest.fixture
def api_key_mock(monkeypatch):
    """Fixture para mockar a chave da API"""
    monkeypatch.setenv("GEMINI_API_KEY", "chave-teste-12345")
    return "chave-teste-12345"


@pytest.fixture
def pdf_path():
    """Fixture com caminho de PDF de teste"""
    return "curriculo_teste.pdf"


@pytest.fixture
def texto_curriculo_sample():
    """Fixture com texto de currículo de exemplo"""
    return """
    Nome: João Silva
    Email: joao@email.com
    
    EXPERIÊNCIA:
    - Desenvolvedor Python (3 anos)
    - Desenvolvedor Backend (2 anos)
    
    HABILIDADES:
    - Python, Django, FastAPI
    - PostgreSQL, MongoDB
    - Docker, Kubernetes
    - Git, GitHub
    
    EDUCAÇÃO:
    - Bacharelado em Ciência da Computação
    - Certificações em Cloud Computing
    """


@pytest.fixture
def resposta_api_sucesso():
    """Fixture com resposta bem-sucedida da API"""
    return {
        "candidates": [
            {
                "content": {
                    "parts": [
                        {
                            "text": """
                            1. PONTUACAO GERAL: 8/10
                            
                            2. PONTOS FORTES:
                            - Sólida experiência em Python e backend
                            - Conhecimento em tecnologias modernas
                            - Boas práticas de controle de versão
                            
                            3. PONTOS A MELHORAR:
                            - Faltam detalhes de projetos específicos
                            - Poderia incluir métricas de impacto
                            - Poderia destacar soft skills
                            
                            4. SUGESTOES CONCRETAS DE MELHORIA:
                            - Adicione números e resultados mensuráveis
                            - Destaque projetos principais desenvolvidos
                            - Inclua certificações e cursos relevantes
                            
                            5. AREAS PROFISSIONAIS RECOMENDADAS:
                            - Senior Backend Developer
                            - DevOps Engineer
                            - Tech Lead
                            """
                        }
                    ]
                }
            }
        ]
    }


@pytest.fixture
def resposta_api_erro():
    """Fixture com resposta de erro da API"""
    return {"error": "Invalid API key", "error_description": "API key is invalid"}
