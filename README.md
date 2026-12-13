# MyHeader

Visualizador Web de Metadados Multimídia

## Versão do Python

Este projeto usa **Python 3.12** (testado com a versão **3.12.3**).

> Requisito mínimo: **Python 3.9+**, por causa do Flask 3.1. Recomendado: **3.12.x**.

## Requisitos

- **Python 3.12** (com `pip`)
- **ExifTool** (binário em Perl) — obrigatório para a leitura dos metadados
- `git` (opcional, apenas para clonar o repositório)

> Importante: o `PyExifTool` é apenas um *wrapper* em Python. Ele **não** extrai metadados sozinho; é preciso ter o binário `exiftool` instalado no sistema.

## Instalação

### 1. Instalar o ExifTool

No **Linux Mint / Ubuntu / Debian**:

```bash
sudo apt update
sudo apt install libimage-exiftool-perl
```

Confirme que funcionou:

```bash
exiftool -ver
```

### 2. Criar o ambiente virtual (recomendado)

Na raiz do projeto (`MyHeader/`):

```bash
python3 -m venv .venv
```

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

> No **Windows**, a ativação é: `.venv\Scripts\activate`

### 3. Instalar as dependências

Com o `.venv` ativado:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Dependências instaladas (definidas em `requirements.txt`):

```
blinker==1.9.0
click==8.5.1
Flask==3.1.3
itsdangerous==2.2.0
Jinja2==3.1.6
MarkupSafe==3.0.4
PyExifTool==0.5.6
Werkzeug==3.1.9
```

## Como rodar a aplicação

Com o `.venv` ativado, na raiz do projeto:

```bash
python main.py
```

Depois abra no navegador:

```
http://127.0.0.1:5000/
```

Para parar o servidor: `Ctrl + C`.
Para sair do ambiente virtual: `deactivate`.

## Como usar

1. Abra a página inicial.
2. Clique em **Selecione** e escolha um arquivo de mídia (ex.: imagem JPEG ou áudio MP3).
3. O upload é feito automaticamente ao escolher o arquivo.
4. O arquivo é salvo em `temp/`, analisado com o ExifTool e **apagado em seguida**.
5. Os metadados retornam no JSON da resposta e aparecem no console do navegador.

## Estrutura do projeto

```
MyHeader/
├── main.py              # cria o app Flask e inicia o servidor
├── views.py             # rotas (/, /jpeg, /mp3, /upload)
├── requirements.txt     # dependências do projeto
├── templates/
│   └── index.html       # página inicial
├── static/
│   └── index.js         # upload via fetch + FormData
└── temp/                # criada automaticamente; arquivos são apagados após a análise
```

## Observações

- A pasta `temp/` é criada automaticamente no primeiro upload (`os.makedirs(..., exist_ok=True)`), então não precisa existir no repositório.
- O `.gitignore` já ignora `.venv/`, `__pycache__/`, `*.pyc` e `temp/`.
- A rota `/upload` aceita apenas `POST`; sem arquivo retorna **400**. Se o ExifTool falhar, o upload ainda responde **200** com um campo `aviso`.
