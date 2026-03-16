# App - Google Classroom API

Este projeto realiza um login com o Google, conecta-se ao Google Classroom e retorna uma lsta de disciplinas refernetes ao usuário, tanto as criadas, quanto as que participa.


## Configuração do Google - Parte 2

### Ativação da API

Para consguir utilizar os recursos do Classroom, será necessário ativar a API. Para isso:

- Pesquise por [APIs e serviços](https://console.cloud.google.com/apis/library)
- Pesquise por **classroom** e acesse o recurso
- Clique em **ativar**, bastanto apenas esperar alguns segundos para processar

> API ativada!!!


### Configurar escopo - Parte 2

Para o projeto, será necessário ativar o escopo `https://www.googleapis.com/auth/classroom.courses.readonly`, responsável por permitir a listagem dos cursos/disciplinas.

Para isso:
- Acesse a aba [Acesso a dados](https://console.cloud.google.com/auth/scopes)
- Clique em **Adicionar ou remover escopos**
- Habilite o escopo: <br>
    | Escopo |  Descrição |
    | -- | -- |
    | `https://www.googleapis.com/auth/classroom.courses.readonly` | Ver suas turmas do Google Sala de Aula |
- Clique em **save** para confirmar

> Escopos configurados!!!


## Instalação

Instale os seguinte pacotes:
```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

## Código
```python
from flask import Flask, redirect, request, session
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
import os

app = Flask(__name__)
app.secret_key = "segredo"

SCOPES = [
    # sempre aparecem - inseridos pelo OpenID Connect (OIDC)
    "openid", # usado para autenticacao do usuario com a conta Google
    "https://www.googleapis.com/auth/userinfo.profile", # informações basicas do perfil do usuario (nome, foto, etc)
    "https://www.googleapis.com/auth/userinfo.email", # permite acessar o email da conta do usuário autenticado

    # precisa adicionar manualmente
    "https://www.googleapis.com/auth/classroom.courses.readonly", # listar cursos
    # "https://www.googleapis.com/auth/classroom.coursework.me", # usado para ver ou gerenciar tarefas do aluno/professor
    # "https://www.googleapis.com/auth/classroom.announcements", # listar e criar avisos
]

# apenas em ambiente de desenvolvimento
# para permitir usar o OAuth sem HTTPS
os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

# retorna um link simples que inicia o login com Google
@app.route("/")
def home():
    return '<a href="/login">Login com Google</a>'

@app.route("/login")
def login():

    # cria o objeto Flow do OAuth usando o arquivo de credenciais (client_secrets.json, mas alterado para credentials.json)
    flow = Flow.from_client_secrets_file(
        "credentials.json",
        scopes=SCOPES,
        redirect_uri="http://localhost:5000/callback"
    )

    auth_url, state = flow.authorization_url(
        access_type="offline", # permite receber refresh token (acesso mesmo após expiração)
        include_granted_scopes="true" # reutiliza permissões já concedidas anteriormente
    )

    # salva o estado na sessão para evitar ataques CSRF
    session["state"] = state

    # salva o code_verifier (usado no PKCE para segurança do OAuth)
    session["code_verifier"] = flow.code_verifier

    return redirect(auth_url)


# rota que o Google chama após o usuário fazer login
@app.route("/callback")
def callback():

    # recria o fluxo OAuth com os mesmos dados usados no login
    # recebe 'state' e o 'code_verifier' para validar a requisição

    # state: segurança contra CSRF (garante que a resposta veio do login iniciado pelo seu app)
    # code_verifier: parte do PKCE, prova que quem troca o token é quem iniciou o login
    flow = Flow.from_client_secrets_file(
        "credentials.json",
        scopes=SCOPES,
        state=session.get("state"), # recupera o state salvo para validar a requisição
        redirect_uri="http://localhost:5000/callback"
    )

    # recupera o code_verifier salvo na sessão (necessário para PKCE)
    flow.code_verifier = session.get("code_verifier")

    # troca o código de autorização recebido do Google por um token de acesso
    flow.fetch_token(authorization_response=request.url)

    creds = flow.credentials

    # cria um cliente da API do Google Classroom
    service = build("classroom", "v1", credentials=creds)

    results = service.courses().list(pageSize=10).execute()
    courses = results.get("courses", [])

    courses_html = "\n".join(
        f"<li><a href='{course['alternateLink']}' target='_blank'>{course['name']}</a></li>"
        for course in courses
    )

    response = f"""
    <h1>Cursos</h1>
    <ul>
    {courses_html}
    </ul>
    """

    return response

if __name__ == "__main__":
    app.run(port=5000)
```

## Rodando servidor

Para rodar o projeto, execute:
```bash
python app.py
```

A aplicaçao ficará disponível em: http://localhost:5000
