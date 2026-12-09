# Sistema Flask MVC

Aplicação web desenvolvida em Python com Flask para cadastro, autenticação e consulta de usuários. O projeto utiliza o padrão arquitetural MVC adaptado ao Flask, Flask-SQLAlchemy para persistência e SQLite como banco de dados padrão.

## Integrantes do grupo

| Nome | Matrícula |
|Thiago Henrique dos Santos Medino Rodrigues|01864917|
|Chrystian Eduardo Santos Sousa|01862423|
|Heytor Farias Fernando da Silva|01857126|
|Rodrigo Lucas Ferreira|01811731|
|Jair Liberato da Silva filho|01864955|
|Isabelle Amorim Rodrigues|01796342|
|Marcelo Nascimento silva|01865122|

> Adicione nesta tabela o nome completo e a matrícula de todos os integrantes do grupo.

## Funcionalidades

- Cadastro de usuários com nome, e-mail e senha.
- Validação de campos obrigatórios e prevenção de e-mails duplicados.
- Login e logout por meio de sessão do Flask.
- Armazenamento seguro da senha com hash gerado pelo Werkzeug.
- Consulta do perfil pelo usuário autenticado.
- Painel administrativo restrito a usuários do tipo `admin`.
- Listagem dos usuários cadastrados em ordem alfabética.
- Interface com templates reutilizáveis e mensagens de feedback.

## Arquitetura do projeto

O projeto segue uma estrutura baseada no padrão MVC:

```text
meu_projeto_flask/
|-- app/
|   |-- __init__.py          # Factory da aplicacao e registro dos blueprints
|   |-- config.py            # Configuracoes e conexao com o banco
|   |-- controllers/         # Rotas e regras de controle
|   |   |-- auth_controller.py
|   |   |-- user_controller.py
|   |   `-- admin_controller.py
|   |-- models/
|   |   `-- user.py          # Entidade User e operacoes de senha
|   |-- static/
|   |   `-- style.css        # Estilos da interface
|   `-- templates/           # Camadas de visualizacao em Jinja2
|       |-- base.html
|       |-- index.html
|       |-- cadastro.html
|       |-- login.html
|       |-- perfil.html
|       `-- admin_lista.html
|-- app.db                   # Banco SQLite criado pela aplicacao
|-- requirements.txt         # Dependencias do projeto
|-- run.py                   # Inicializacao e criacao do banco
`-- README.md
```

### `create_app`

A função `create_app()` em [app/__init__.py](app/__init__.py) cria a instância Flask, carrega as configurações, inicializa o SQLAlchemy e registra os três blueprints da aplicação.

### Configuração

O arquivo [app/config.py](app/config.py) usa o banco SQLite localizado em `app.db` por padrão. A configuração pode ser sobrescrita pelas variáveis de ambiente `SECRET_KEY` e `DATABASE_URL`.

### Model

A classe `User`, definida em [app/models/user.py](app/models/user.py), representa a tabela `usuarios`. Ela contém o identificador, nome, e-mail, senha criptografada e tipo de usuário. Os métodos `definir_senha()` e `verificar_senha()` cuidam da proteção das senhas.

### Controllers

Os controllers são organizados em blueprints:

| Blueprint | Responsabilidade |
|---|---|
| `auth_bp` | Cadastro, login e logout |
| `user_bp` | Página inicial e perfil do usuário |
| `admin_bp` | Verificação de autorização e listagem administrativa |

As principais rotas são:

| Método e rota | Descrição |
|---|---|
| `GET/POST /cadastro` | Cadastra um novo usuário comum |
| `GET/POST /login` | Autentica o usuário e inicia a sessão |
| `GET /logout` | Finaliza a sessão |
| `GET /` | Exibe a página inicial |
| `GET /perfil` | Exibe o perfil do usuário autenticado |
| `GET /admin/usuarios` | Lista usuários; exige o tipo `admin` |

### View

Os templates em [app/templates/](app/templates/) são renderizados pelo Jinja2. O arquivo `base.html` define a estrutura comum e a navegação da aplicação.

## Tecnologias utilizadas

- Python 3
- Flask
- Flask-SQLAlchemy
- SQLite
- Jinja2
- Werkzeug
- python-dotenv
- PyMySQL

## Como executar o projeto

### 1. Criar e ativar um ambiente virtual

No Windows, PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Instalar as dependências

```powershell
pip install -r requirements.txt
```

### 3. Configurar as variáveis de ambiente

Copie o arquivo de exemplo:

```powershell
Copy-Item .env.example .env
```

Depois, substitua `SECRET_KEY` por uma chave aleatória e segura. Para usar MySQL, configure `DATABASE_URL` no arquivo `.env`, por exemplo:

```text
DATABASE_URL=mysql+pymysql://usuario:senha@localhost:3306/meu_banco_flask
```

### 4. Iniciar a aplicação

```powershell
python run.py
```

Acesse `http://127.0.0.1:5000` no navegador.

Na primeira execução, o sistema cria as tabelas e um usuário administrador de desenvolvimento:

- E-mail: `admin@local.test`
- Senha: `admin123`

> Essas credenciais devem ser alteradas ou removidas antes de publicar o projeto em produção.

## Observações

- O banco SQLite é criado automaticamente ao iniciar `run.py`.
- Os dados da sessão são armazenados no servidor por meio da sessão do Flask.
- O acesso administrativo é definido pelo campo `tipo_usuario = "admin"`.
- Os arquivos em `output/pdf/` e `tmp/` são recursos auxiliares e não são necessários para executar a aplicação.
