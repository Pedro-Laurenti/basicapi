# BasicAPI

API básica construída com FastAPI, um framework Python moderno e de alta performance para desenvolvimento de APIs.

## Sobre o Projeto

Este projeto é uma API RESTful simples que demonstra:

- **FastAPI**: Framework web moderno e rápido
- **Validação de dados**: Usando Pydantic para modelos de dados
- **Documentação automática**: Swagger UI e ReDoc integrados
- **Segurança**: Headers de segurança e middlewares CORS
- **Modularização**: Rotas organizadas em módulos separados

## Funcionalidades

- Rota de exemplo `/config/ola` que retorna uma mensagem de saudação
- Documentação interativa disponível em `/docs`
- Headers de segurança HTTP configurados
- CORS habilitado para integração com frontends
- Middleware de sessão configurado

## Tecnologias Utilizadas

- **Python 3.x**: Linguagem de programação
- **FastAPI**: Framework web
- **Uvicorn**: Servidor ASGI
- **Pydantic**: Validação de dados

## Estrutura do Projeto

```
basicapi/
├── main.py           # Aplicação principal e configuração
├── routers.py        # Definição de rotas
├── requirements.txt  # Dependências do projeto
├── start.sh         # Script de inicialização (Linux/Mac)
└── README.md        # Documentação
```

## Endpoints Disponíveis

- `GET /config/ola` - Retorna uma mensagem de saudação
- `GET /docs` - Documentação interativa Swagger UI
- `GET /redoc` - Documentação alternativa ReDoc

---

# Como Rodar o Projeto

## 1. Instalar o Git

### Windows
1. Acesse https://git-scm.com/download/win
2. Baixe o instalador e execute
3. Siga o assistente de instalação com as opções padrão
4. Verifique a instalação: `git --version`

### Linux
```bash
sudo apt-get update
sudo apt-get install git
```

### Mac
```bash
brew install git
```

## 2. Clonar o Repositório

```bash
git clone <URL_DO_REPOSITORIO>
cd basicapi
```

## 3. Instalar o Python

### Windows
1. Acesse https://www.python.org/downloads/
2. Baixe o Python 3.10 ou superior
3. **IMPORTANTE**: Marque "Add Python to PATH" durante a instalação
4. Verifique a instalação: `python --version`

### Linux
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv
```

## 4. Criar Ambiente Virtual

No diretório do projeto:

```bash
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

## 5. Instalar Dependências

Com o ambiente virtual ativado:

```bash
pip install -r requirements.txt
```

## 6. Executar a Aplicação

### Opção 1: Usando Python diretamente
```bash
python main.py
```

### Opção 2: Usando Uvicorn (Linux/Mac)
```bash
bash start.sh
```

### Opção 3: Usando Uvicorn manualmente
```bash
uvicorn main:app --host 0.0.0.0 --port 3002
```

## 7. Acessar a Solução

Após iniciar a aplicação, acesse:

- **API**: http://localhost:3002
- **Documentação Swagger**: http://localhost:3002/docs
- **Documentação ReDoc**: http://localhost:3002/redoc
- **Endpoint de exemplo**: http://localhost:3002/config/ola

## Parar a Aplicação

Pressione `Ctrl+C` no terminal onde a aplicação está rodando.
