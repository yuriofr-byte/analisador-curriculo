"""
Suite de testes para o módulo analisador de currículos com IA.

Testes unitários e de integração para garantir a qualidade e robustez
das funções de leitura de PDF e análise com IA.
"""

import pytest
from unittest.mock import Mock, MagicMock


class TestLerPdf:
    """Testes para a função ler_pdf"""

    def test_ler_pdf_com_sucesso(self, mocker):
        """Testa se a função ler_pdf extrai texto corretamente"""
        from analisador import ler_pdf
        # Mock do fitz.open
        mock_documento = MagicMock()
        mock_pagina = MagicMock()
        mock_pagina.get_text.return_value = "Texto da página 1"
        mock_documento.__iter__.return_value = [mock_pagina]

        mocker.patch("analisador.fitz.open", return_value=mock_documento)

        resultado = ler_pdf("curriculo.pdf")

        assert resultado == "Texto da página 1"
        assert isinstance(resultado, str)

    def test_ler_pdf_multiplas_paginas(self, mocker):
        """Testa se a função ler_pdf concatena múltiplas páginas"""
        from analisador import ler_pdf
        # Mock com múltiplas páginas
        mock_documento = MagicMock()
        mock_pagina1 = MagicMock()
        mock_pagina2 = MagicMock()
        mock_pagina1.get_text.return_value = "Página 1\n"
        mock_pagina2.get_text.return_value = "Página 2\n"
        mock_documento.__iter__.return_value = [mock_pagina1, mock_pagina2]

        mocker.patch("analisador.fitz.open", return_value=mock_documento)

        resultado = ler_pdf("curriculo.pdf")

        assert resultado == "Página 1\nPágina 2\n"
        assert "Página 1" in resultado
        assert "Página 2" in resultado

    def test_ler_pdf_arquivo_vazio(self, mocker):
        """Testa comportamento com PDF vazio"""
        from analisador import ler_pdf
        mock_documento = MagicMock()
        mock_documento.__iter__.return_value = []

        mocker.patch("analisador.fitz.open", return_value=mock_documento)

        resultado = ler_pdf("curriculo_vazio.pdf")

        assert resultado == ""
        assert isinstance(resultado, str)

    def test_ler_pdf_arquivo_nao_encontrado(self, mocker):
        """Testa se a função lida com arquivo não encontrado"""
        from analisador import ler_pdf
        mocker.patch("analisador.fitz.open", side_effect=FileNotFoundError())

        with pytest.raises(FileNotFoundError):
            ler_pdf("arquivo_inexistente.pdf")

    def test_ler_pdf_arquivo_invalido(self, mocker):
        """Testa tratamento de arquivo inválido"""
        from analisador import ler_pdf
        mocker.patch(
            "analisador.fitz.open",
            side_effect=Exception("Arquivo corrompido")
        )

        with pytest.raises(Exception) as excinfo:
            ler_pdf("arquivo_invalido.pdf")
        assert "Erro ao ler o PDF" in str(excinfo.value)


class TestAnalisarCurriculo:
    """Testes para a função analisar_curriculo"""

    @pytest.fixture
    def resposta_api_valida(self):
        """Fixture com resposta válida da API"""
        return {
            "candidates": [
                {
                    "content": {
                        "parts": [
                            {
                                "text": "1. PONTUACAO GERAL: 7/10\n2. PONTOS FORTES: Python, Git, Comunicação"
                            }
                        ]
                    }
                }
            ]
        }

    @pytest.fixture
    def api_key_set(self, monkeypatch):
        """Fixture que define a API_KEY para os testes"""
        monkeypatch.setenv("GEMINI_API_KEY", "teste-key-12345")
        # Reimportar o módulo para atualizar API_KEY
        import importlib
        import analisador
        importlib.reload(analisador)
        return "teste-key-12345"

    def test_analisar_curriculo_com_sucesso(self, mocker, resposta_api_valida, api_key_set):
        """Testa se a análise retorna resultado esperado"""
        mock_post = mocker.patch("analisador.requests.post")
        mock_post.return_value.json.return_value = resposta_api_valida
        mock_post.return_value.raise_for_status = Mock()

        from analisador import analisar_curriculo
        resultado = analisar_curriculo("Texto do currículo")

        assert "PONTUACAO GERAL" in resultado
        assert "7/10" in resultado
        mock_post.assert_called_once()

    def test_analisar_curriculo_chamada_api_correta(self, mocker, resposta_api_valida, api_key_set):
        """Testa se a chamada à API é feita com os parâmetros corretos"""
        mock_post = mocker.patch("analisador.requests.post")
        mock_post.return_value.json.return_value = resposta_api_valida
        mock_post.return_value.raise_for_status = Mock()

        from analisador import analisar_curriculo
        texto_curriculo = "Experiência em Python"
        analisar_curriculo(texto_curriculo)

        # Verificar se a URL está correta
        args, kwargs = mock_post.call_args
        assert "generativelanguage.googleapis.com" in args[0]
        assert "gemini-2.5-flash" in args[0]
        assert texto_curriculo in str(kwargs)
        assert kwargs.get("timeout") == 30

    def test_analisar_curriculo_api_erro(self, mocker, api_key_set):
        """Testa tratamento de erro da API"""
        mock_post = mocker.patch("analisador.requests.post")
        mock_post.side_effect = Exception("API Error")

        from analisador import analisar_curriculo
        with pytest.raises(Exception) as excinfo:
            analisar_curriculo("Texto do currículo")
        assert "Erro na chamada à API" in str(excinfo.value)

    def test_analisar_curriculo_resposta_invalida(self, mocker, api_key_set):
        """Testa tratamento de resposta JSON inválida"""
        mock_post = mocker.patch("analisador.requests.post")
        mock_post.return_value.json.return_value = {"error": "Invalid API key"}
        mock_post.return_value.raise_for_status = Mock()

        from analisador import analisar_curriculo
        with pytest.raises(KeyError) as excinfo:
            analisar_curriculo("Texto do currículo")
        assert "Formato inesperado" in str(excinfo.value)

    def test_analisar_curriculo_sem_chave_api(self, mocker):
        """Testa se a função valida a chave da API"""
        mocker.patch.dict("os.environ", {"GEMINI_API_KEY": ""}, clear=False)
        
        # Reimportar o módulo para atualizar a constante API_KEY
        import importlib
        import analisador
        importlib.reload(analisador)

        with pytest.raises(ValueError) as excinfo:
            analisador.analisar_curriculo("Texto")
        assert "Chave da API não configurada" in str(excinfo.value)

    def test_analisar_curriculo_com_texto_vazio(self, api_key_set):
        """Testa análise com texto vazio"""
        from analisador import analisar_curriculo
        with pytest.raises(ValueError) as excinfo:
            analisar_curriculo("")
        assert "não pode estar vazio" in str(excinfo.value)

    def test_analisar_curriculo_com_espacos_em_branco(self, api_key_set):
        """Testa análise com apenas espaços em branco"""
        from analisador import analisar_curriculo
        with pytest.raises(ValueError) as excinfo:
            analisar_curriculo("   \n  \t  ")
        assert "não pode estar vazio" in str(excinfo.value)

    def test_analisar_curriculo_timeout(self, mocker, api_key_set):
        """Testa comportamento em caso de timeout"""
        mock_post = mocker.patch("analisador.requests.post")
        mock_post.side_effect = Exception("Requisição expirou")

        from analisador import analisar_curriculo
        with pytest.raises(Exception) as excinfo:
            analisar_curriculo("Texto do currículo")
        assert "Erro na chamada à API" in str(excinfo.value)


class TestIntegracaoBasica:
    """Testes de integração básicos"""

    @pytest.fixture
    def api_key_set(self, monkeypatch):
        """Fixture que define a API_KEY para os testes"""
        monkeypatch.setenv("GEMINI_API_KEY", "teste-key-12345")
        # Reimportar o módulo para atualizar API_KEY
        import importlib
        import analisador
        importlib.reload(analisador)
        return "teste-key-12345"

    def test_fluxo_completo_leitura_analise(self, mocker, api_key_set):
        """Testa o fluxo completo de ler e analisar currículo"""
        # Mock do PDF
        mock_documento = MagicMock()
        mock_pagina = MagicMock()
        mock_pagina.get_text.return_value = "Profissional em Python com 5 anos"
        mock_documento.__iter__.return_value = [mock_pagina]
        mocker.patch("analisador.fitz.open", return_value=mock_documento)

        # Mock da API
        resposta_api = {
            "candidates": [
                {
                    "content": {
                        "parts": [{"text": "Excelente profissional: 8/10"}]
                    }
                }
            ]
        }
        mock_post = mocker.patch("analisador.requests.post")
        mock_post.return_value.json.return_value = resposta_api
        mock_post.return_value.raise_for_status = Mock()

        # Executar fluxo
        from analisador import ler_pdf, analisar_curriculo
        texto = ler_pdf("test.pdf")
        analise = analisar_curriculo(texto)

        assert "Profissional em Python" in texto
        assert "8/10" in analise

    def test_fluxo_com_multiplas_paginas(self, mocker, api_key_set):
        """Testa o fluxo com PDF de múltiplas páginas"""
        # Mock do PDF com múltiplas páginas
        mock_documento = MagicMock()
        mock_pagina1 = MagicMock()
        mock_pagina2 = MagicMock()
        mock_pagina1.get_text.return_value = "Experiência: 5 anos\n"
        mock_pagina2.get_text.return_value = "Habilidades: Python, Java\n"
        mock_documento.__iter__.return_value = [mock_pagina1, mock_pagina2]
        mocker.patch("analisador.fitz.open", return_value=mock_documento)

        # Mock da API
        resposta_api = {
            "candidates": [
                {
                    "content": {
                        "parts": [
                            {
                                "text": "PONTUACAO: 8/10\nPONTOS FORTES: Experiência sólida"
                            }
                        ]
                    }
                }
            ]
        }
        mock_post = mocker.patch("analisador.requests.post")
        mock_post.return_value.json.return_value = resposta_api
        mock_post.return_value.raise_for_status = Mock()

        # Executar fluxo
        from analisador import ler_pdf, analisar_curriculo
        texto = ler_pdf("test_multi.pdf")
        analise = analisar_curriculo(texto)

        assert "Experiência: 5 anos" in texto
        assert "Habilidades: Python, Java" in texto
        assert "PONTUACAO: 8/10" in analise
