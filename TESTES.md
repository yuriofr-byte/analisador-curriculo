# TESTES COM PYTEST

Este projeto inclui testes abrangentes usando pytest e pytest-mock.

## Instalação das dependências de teste

```bash
# Instalar pytest e pytest-mock
pip install pytest pytest-mock

# Ou, se estiver usando o venv do projeto
.venv/bin/pip install pytest pytest-mock
```

## Executar os testes

### Executar todos os testes
```bash
pytest test_main.py -v
```

### Executar testes de uma classe específica
```bash
pytest test_main.py::TestLerPdf -v
pytest test_main.py::TestAnalisarCurriculo -v
pytest test_main.py::TestIntegracaoBasica -v
```

### Executar um teste específico
```bash
pytest test_main.py::TestLerPdf::test_ler_pdf_com_sucesso -v
```

### Executar com coverage (cobertura de testes)
```bash
pip install pytest-cov
pytest test_main.py --cov=analisador --cov-report=html
```

### Executar com mais detalhes (traceback completo)
```bash
pytest test_main.py -vv --tb=long
```

## Estrutura dos testes

### TestLerPdf
Testa a função `ler_pdf()` que extrai texto de PDFs:
- `test_ler_pdf_com_sucesso` - Extração com sucesso
- `test_ler_pdf_multiplas_paginas` - Concatenação de múltiplas páginas
- `test_ler_pdf_arquivo_vazio` - Comportamento com PDF vazio
- `test_ler_pdf_arquivo_nao_encontrado` - Tratamento de erro de arquivo não encontrado

### TestAnalisarCurriculo
Testa a função `analisar_curriculo()` que analisa com IA:
- `test_analisar_curriculo_com_sucesso` - Análise bem-sucedida
- `test_analisar_curriculo_chamada_api_correta` - Validação dos parâmetros da API
- `test_analisar_curriculo_api_erro` - Tratamento de erro da API
- `test_analisar_curriculo_json_invalido` - Tratamento de JSON inválido
- `test_analisar_curriculo_sem_chave_api` - Funcionamento sem API key
- `test_analisar_curriculo_com_texto_vazio` - Análise de texto vazio

### TestIntegracaoBasica
Testa o fluxo completo:
- `test_fluxo_completo_leitura_analise` - Integração de leitura e análise

## Fixtures disponíveis

No arquivo `conftest.py` estão disponíveis fixtures reutilizáveis:
- `api_key_mock` - Mocka a variável de ambiente da chave da API
- `pdf_path` - Caminho do PDF de teste
- `texto_curriculo_sample` - Texto de currículo de exemplo
- `resposta_api_sucesso` - Resposta bem-sucedida da API
- `resposta_api_erro` - Resposta de erro da API

## Status dos testes

 **11 testes passando**

## Observações

- Os testes usam `pytest-mock` para mockar chamadas HTTP e I/O
- Nenhum teste faz chamadas reais à API
- Nenhum arquivo real é criado durante os testes
- Os testes são independentes e podem ser executados em qualquer ordem
