import fitz
import requests
import os

API_KEY = os.environ.get("GEMINI_API_KEY", "")
MODELO = "gemini-2.5-flash"


def ler_pdf(caminho):
    documento = fitz.open(caminho)
    texto = ""
    for pagina in documento:
        texto += pagina.get_text()
    return texto


def analisar_curriculo(texto):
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
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent?key={API_KEY}"

    resposta = requests.post(
        url,
        json={{"contents": [{{"parts": [{{"text": prompt}}]}}]}}
    )

    resultado = resposta.json()
    return resultado["candidates"][0]["content"]["parts"][0]["text"]


def main():
    print("=" * 40)
    print("   ANALISADOR DE CURRICULOS COM IA")
    print("=" * 40)

    caminho = input("\nCaminho do teu curriculo PDF: ")

    print("\nA ler o curriculo...")
    texto = ler_pdf(caminho)

    print("A analisar com IA...")
    analise = analisar_curriculo(texto)

    print("\nRESULTADO DA ANALISE:")
    print("-" * 40)
    print(analise)
    print("-" * 40)


main()
