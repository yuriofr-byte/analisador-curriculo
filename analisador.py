"""
Analisador de Currículos com IA - Google Gemini

Este módulo fornece ferramentas para análise automática de currículos em PDF
utilizando a API Google Gemini. Realiza uma análise completa com pontuação,
pontos fortes, áreas de melhoria e recomendações.
"""

import fitz
import requests
import os
from typing import Optional

API_KEY = os.environ.get("GEMINI_API_KEY", "")
MODELO = "gemini-2.5-flash"


def ler_pdf(caminho: str) -> str:
    """
    Extrai todo o texto de um arquivo PDF.
    
    Args:
        caminho (str): Caminho absoluto ou relativo do arquivo PDF
        
    Returns:
        str: Texto completo extraído de todas as páginas do PDF
        
    Raises:
        FileNotFoundError: Se o arquivo PDF não existir
        fitz.FileError: Se o arquivo não for um PDF válido
        
    Example:
        >>> texto = ler_pdf("curriculo.pdf")
        >>> print(len(texto))
        1250
    """
    try:
        documento = fitz.open(caminho)
        texto = ""
        for pagina in documento:
            texto += pagina.get_text()
        return texto
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo PDF não encontrado: {caminho}")
    except Exception as e:
        raise Exception(f"Erro ao ler o PDF: {str(e)}")


def analisar_curriculo(texto: str) -> Optional[str]:
    """
    Analisa um currículo usando a API Google Gemini.
    
    Realiza uma análise completa do currículo incluindo:
    - Pontuação geral (0 a 10)
    - Pontos fortes (top 3)
    - Áreas de melhoria (top 3)
    - Sugestões concretas
    - Áreas profissionais recomendadas
    
    Args:
        texto (str): Conteúdo do currículo em texto
        
    Returns:
        str: Análise completa do currículo em português
        
    Raises:
        ValueError: Se a chave da API não estiver configurada
        requests.RequestException: Se houver erro na chamada à API
        KeyError: Se a resposta da API estiver em formato inesperado
        
    Example:
        >>> texto = "Profissional Python com 5 anos de experiência"
        >>> analise = analisar_curriculo(texto)
        >>> print(analise)
        Pontuação: 8/10...
    """
    if not API_KEY:
        raise ValueError(
            "Chave da API não configurada. "
            "Configure a variável de ambiente GEMINI_API_KEY"
        )
    
    if not texto or not texto.strip():
        raise ValueError("Texto do currículo não pode estar vazio")
    
    prompt = f"""
Es um especialista em recrutamento e analise de curriculos.
Analisa o seguinte curriculo e responde em portugues com:

1. PONTUACAO GERAL (0 a 10)
2. PONTOS FORTES (lista os 3 principais)
3. PONTOS A MELHORAR (lista os 3 principais)
4. SUGESTOES CONCRETAS DE MELHORIA
5. AREAS PROFISSIONAIS RECOMENDADAS

Curriculo:
{texto}
"""
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent?key={API_KEY}"

        resposta = requests.post(
            url,
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=30
        )
        
        resposta.raise_for_status()
        resultado = resposta.json()
        
        return resultado["candidates"][0]["content"]["parts"][0]["text"]
    
    except (KeyError, IndexError) as e:
        raise KeyError(f"Formato inesperado na resposta da API: {str(e)}")
    except Exception as e:
        raise Exception(f"Erro na chamada à API: {str(e)}")


def main():
    """
    Função principal que executa o fluxo de análise de currículo.
    
    Solicita ao usuário o caminho do arquivo PDF, extrai o texto,
    realiza a análise com IA e exibe os resultados.
    """
    print("=" * 50)
    print("   ANALISADOR DE CURRICULOS COM IA")
    print("=" * 50)

    try:
        caminho = input("\nCaminho do teu curriculo PDF: ").strip()
        
        if not caminho:
            print("❌ Erro: É necessário informar um caminho para o arquivo PDF")
            return

        print("\n📖 A ler o curriculo...")
        texto = ler_pdf(caminho)
        
        if not texto.strip():
            print("❌ Erro: O PDF não contém texto")
            return

        print("🤖 A analisar com IA...")
        analise = analisar_curriculo(texto)

        print("\n" + "=" * 50)
        print("RESULTADO DA ANALISE:")
        print("=" * 50)
        print(analise)
        print("=" * 50)
        
    except FileNotFoundError as e:
        print(f"❌ Erro: {e}")
    except ValueError as e:
        print(f"❌ Erro de validação: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")


if __name__ == "__main__":
    main()
