# App Login - Google

Este projeto realiza um login com o Google, retornando o nome e o email do usuário logado.

## Instalação

Instale os seguinte pacotes:
```bash
pip install flask authlib python-dotenv
```
- `flask`: servidor web
- `authlib`: servidor web
- `python-dotenv`: exportat variáveis de ambiente


## Variáveis de ambiente

Aqui, coloque os valores do arquivo baixado:
```bash
SECRET_KEY=xxxxx
CLIENT_ID=xxxxx
CLIENT_SECRET=xxxxx
```
- `SECRET_KEY`: xxxx
- `CLIENT_ID`: xxxx
- `CLIENT_SECRET`: xxxx

## Código
```python
# Importa a classe principal do Flask para criar a aplicação web
# url_for: gera URLs de rotas automaticamente
# session: armazena dados do usuário entre requisições (ex: login)
from flask import Flask, url_for, session, redirect

# Biblioteca que facilita autenticação OAuth (Google, GitHub, etc)
from authlib.integrations.flask_client import OAuth

# Carrega variáveis de ambiente do arquivo .env
from dotenv import load_dotenv

# Biblioteca para acessar variáveis de ambiente do sistema
import os

# carrega o arquivo .env para dentro das variáveis de ambiente
load_dotenv()

# dicicionário com as configurações da aplicação

config = {
    'CLIENT_ID': os.getenv('CLIENT_ID'),    # ID da aplicação no Google Cloud
    'CLIENT_SECRET': os.getenv('CLIENT_SECRET'), # chave secreta do Google
    'SECRET_KEY': os.getenv('SECRET_KEY'),  # chave usada pelo Flask para sessões
}

# cria a aplicação Flask
app = Flask(__name__)

# define a chave secreta usada pelo Flask para proteger sessões
# sem isso o Flask não consegue usar session
app.secret_key = config['SECRET_KEY']

# cria o objeto OAuth que gerencia autenticação externa
oauth = OAuth(app)

# registra o provedor de login (Google)
google = oauth.register(
    
    "myApp",  # nome interno do provedor
    
    # ID do cliente fornecido pelo Google Cloud
    client_id=config["CLIENT_ID"],
    
    # segredo do cliente fornecido pelo Google Cloud
    client_secret=config["CLIENT_SECRET"],
    
    # endpoint de configuração automática do Google
    # ele informa URLs de login, token, userinfo etc
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    
    # Dados que queremos receber do usuário
    client_kwargs={'scope': 'openid email profile'},
)

# rota da página inicial da aplicação
@app.route('/')
def homepage():
    print('home page')
    return '<a href="/login">Log in with Google</a>'

# rota de login
@app.route('/login')
def login():
    redirect_uri = url_for('callback', _external=True)
    return google.authorize_redirect(redirect_uri)

# função callback do google
@app.route('/callback')
def callback():
    # o Google envia um "authorization code"
    # esta função troca esse code por um access_token
    token = google.authorize_access_token()

    # faz uma requisição para a API do Google
    # para obter os dados do usuário logado
    resp = google.get('https://openidconnect.googleapis.com/v1/userinfo')
    userinfo = resp.json()
    
    # salva os dados do usuário na sessão
    session['user'] = userinfo

    return redirect('/profile')


@app.route('/profile')
def profile():

    # pega os dados salvos na sessão
    userinfo = session.get('user')

    # se não existir usuário na sessão
    # significa que não está logado
    if userinfo is None:
        return redirect('/')
    
    # pega os dados do usuário
    # .get evita erro caso o campo não exista
    nome = userinfo.get('given_name', 'Not name')
    email = userinfo.get('email', 'Not email')
    picture = userinfo.get('picture', 'Not picture')

    # cria a página HTML
    page = f"<h2>Hello {nome}</h2>"

    # foto do usuário
    page += f"<img src='{picture}' alt='foto do usuário' width='120' style='border-radius:50%;'><br><br>"

    # email
    page += "<p><strong>Your email:</strong></p>"
    page += f"<p>{email}</p>"

    return page

if __name__ == '__main__':
    app.run(debug=True)
```

## Rodando servidor

Para rodar o projeto, execute:
```bash
python app.py
```

A aplicaçao ficará disponível em: http://localhost:5000
