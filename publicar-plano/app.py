from flask import Flask, redirect, request, session, url_for, render_template, jsonify
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
import os
from services.google_api import get_classroom_service


app = Flask(__name__)
app.secret_key = "segredo"

CACHE_USERS = {}

SCOPES = [
    # sempre aparecem - inseridos pelo OpenID Connect (OIDC)
    "openid", # usado para autenticacao do usuario com a conta Google
    "https://www.googleapis.com/auth/userinfo.profile", # informações basicas do perfil do usuario (nome, foto, etc)
    "https://www.googleapis.com/auth/userinfo.email", # permite acessar o email da conta do usuário autenticado

    # precisa adicionar manualmente
    "https://www.googleapis.com/auth/classroom.courses.readonly",      # Listar e consultar informações das turmas
    "https://www.googleapis.com/auth/classroom.coursework.me",          # Acessar as atividades do usuário autenticado
    "https://www.googleapis.com/auth/classroom.coursework.students",    # Gerenciar atividades das turmas em que o usuário é professor
    # "https://www.googleapis.com/auth/classroom.announcements",        # Criar e gerenciar avisos das turmas
    "https://www.googleapis.com/auth/classroom.topics",                # Ver, criar e editar tópicos no Google Sala de Aula
]

# apenas em ambiente de desenvolvimento
# para permitir usar o OAuth sem HTTPS
os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

@app.route("/")
def index():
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

    print('creds.scopes:', creds.scopes)

    # dados - email
    oauth2 = build("oauth2", "v2", credentials=creds)

    user_info = oauth2.userinfo().get().execute()

    email = user_info["email"]

    print(f'Email do user: {email}')

    # salva credencias do user e associar requisição ao usuário
    session['email'] = email

    CACHE_USERS[email] = creds

    return redirect(url_for('form_page'))


@app.route("/form")
def form_page():

    email = session.get("email")
    if not email:
        return redirect("/login")

    service = get_classroom_service(CACHE_USERS[email])

    response = service.courses().list().execute()

    turmas = response.get("courses", [])

    return render_template("form.html", turmas=turmas)


@app.route("/get-topics/<course_id>")
def get_topics(course_id):

    email = session.get("email")
    if not email:
        return jsonify({"erro": "Usuário não autenticado"}), 401

    service = get_classroom_service(CACHE_USERS[email])

    response = (
        service.courses()
        .topics()
        .list(courseId=course_id)
        .execute()
    )

    return jsonify(response.get("topic", []))

if __name__ == "__main__":
    app.run(port=5000)

