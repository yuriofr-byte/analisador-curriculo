# 🤖 Analisador de Currículos com IA

Ferramenta automatizada que analisa currículos em PDF usando Inteligência Artificial (Google Gemini) e fornece feedback detalhado para ajudar profissionais a melhorarem o seu perfil.

## 🎯 Funcionalidades

- 📄 Lê qualquer currículo em formato PDF
- 🤖 Analisa o conteúdo com IA (Google Gemini 2.5 Flash)
- ⭐ Gera uma pontuação de 0 a 10
- 💪 Identifica os 3 principais pontos fortes
- 🔧 Aponta as 3 principais áreas de melhoria
- 💡 Sugere melhorias concretas e acionáveis
- 🎓 Recomenda áreas profissionais adequadas

## 🛠️ Tecnologias Utilizadas

- **Python 3.13+** - Linguagem de programação
- **PyMuPDF** - Leitura e extração de texto de PDFs
- **Requests** - Chamadas HTTP para a API
- **Google Gemini AI** - Análise inteligente de currículos
- **Pytest** - Framework de testes automatizados
- **pytest-mock** - Mocking para testes

## 📋 Requisitos

- Python 3.10+
- Chave da API Google Gemini (gratuita em [Google AI Studio](https://aistudio.google.com/apikey))

## 🚀 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/yuriofr-byte/analisador-curriculo.git
cd analisador-curriculo
```

### 2. Crie um ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate  # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a chave da API

```bash
export GEMINI_API_KEY="sua-chave-aqui"  # Linux/Mac
# ou
set GEMINI_API_KEY=sua-chave-aqui  # Windows
```

Ou crie um arquivo `.env` na raiz do projeto:
```
GEMINI_API_KEY=sua-chave-aqui
```

## 💻 Como Usar

### Executar a análise

```bash
python analisador.py
```

Após executar, será solicitado o caminho para o arquivo PDF:
```
==================================================
   ANALISADOR DE CURRICULOS COM IA
==================================================

Caminho do teu curriculo PDF: /path/to/curriculo.pdf
```

### Saída

A ferramenta fornecerá um relatório detalhado com:

```
1. PONTUACAO GERAL: 8/10

2. PONTOS FORTES:
   - Experiência sólida em Python
   - Conhecimento em tecnologias modernas
   - Boas práticas de código

3. PONTOS A MELHORAR:
   - Adicionar projetos específicos com resultados
   - Melhorar descrição de impacto
   - Incluir certificações relevantes

4. SUGESTOES CONCRETAS DE MELHORIA:
   - Descrever resultados mensuráveis
   - Quantificar impacto em projetos
   - Adicionar palavras-chave relevantes

5. AREAS PROFISSIONAIS RECOMENDADAS:
   - Senior Developer
   - Tech Lead
   - Arquiteto de Software
```

## ✅ Testes

### Executar todos os testes

```bash
pytest test_main.py -v
```

### Rodar com cobertura

```bash
pip install pytest-cov
pytest test_main.py --cov=analisador --cov-report=html
```

### Testes disponíveis

- **5 testes** - Leitura de PDFs
- **8 testes** - Análise com IA
- **2 testes** - Integração completa

**Total: 15 testes** ✅

Veja [TESTES.md](TESTES.md) para mais detalhes.

## 📂 Estrutura do Projeto

```
analisador-curriculo/
├── analisador.py          # Módulo principal com as funções
├── criar_pdf.py           # Utilitário para criar PDFs de teste
├── test_main.py           # Suite de testes
├── conftest.py            # Configurações e fixtures de teste
├── README.md              # Este arquivo
├── TESTES.md              # Documentação dos testes
├── requirements.txt       # Dependências principais
├── requirements-dev.txt   # Dependências de desenvolvimento
├── .gitignore             # Arquivo de exclusão do Git
└── .venv/                 # Ambiente virtual Python
```

## 🔧 Desenvolvimento

### Instalar dependências de desenvolvimento

```bash
pip install -r requirements-dev.txt
```

### Executar testes com verbose

```bash
pytest test_main.py -vv --tb=short
```

### Verificar cobertura de testes

```bash
pytest test_main.py --cov=analisador
```

## ⚠️ Limitações e Considerações

- A análise depende da qualidade do texto extraído do PDF
- PDFs com imagens ou texto em imagens não serão analisados
- Requer conexão com a internet para acessar a API Gemini
- Existe um limite de requisições da API Gemini (verifique sua conta)

## 🐛 Troubleshooting

### Erro: "Chave da API não configurada"

Certifique-se de que a variável de ambiente `GEMINI_API_KEY` está definida:

```bash
# Verifique se a variável foi definida
echo $GEMINI_API_KEY  # Linux/Mac
echo %GEMINI_API_KEY%  # Windows
```

### Erro: "Arquivo PDF não encontrado"

Verifique o caminho do arquivo e certifique-se de que ele existe:

```bash
# Linux/Mac
ls -la /path/to/file.pdf

# Windows
dir C:\path\to\file.pdf
```

## 📝 Licença

Este projeto é de código aberto e disponível sob a licença MIT.

## 👤 Autor

Feito por **Yuri Franca**
- GitHub: [@yuriofr-byte](https://github.com/yuriofr-byte)
- E-mail: yuri@email.com

## 🤝 Contribuições

Contribuições são bem-vindas! Abra uma issue ou envie um pull request.

## 📞 Suporte

Se encontrar problemas, abra uma [issue](https://github.com/yuriofr-byte/analisador-curriculo/issues) no repositório.