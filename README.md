# Autenticação com Google

![Python](https://img.shields.io/badge/Python-FFD43B?style=for-the-badge&logo=python&logoColor=blue)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=for-the-badge&logo=google-cloud&logoColor=white)

Estes projetos demonstram como autenticar usuários com o Google.

## Projetos

- [Login Simples](./app-login/README.md)
- [Login + Dados Classroom](./app-classroom-list-courses/README.md)

Para ambos os projetos, serão necessários realizar as configuração abaixo.

## Configuração do Google

### Criar um projeto no Google Cloud

- Acesse: [Google Cloud](https://console.cloud.google.com/welcome)
- No canto superior esquerdo, clique em **Selecionar um projeto**
- Clique em **Novo projeto**
- Dê um nome ao seu projeto. Ex: `my-first-project`

> Projeto criado!!!


### Configurar a tela de permissão OAuth

- Pesquise e vá para a aba [Google OAuth Platform](https://console.cloud.google.com/auth/overview)
- Na aba [Clientes](https://console.cloud.google.com/auth/clients), clique em **+ Criar cliente**
- Informe o tipo de aplicativo. Neste caso, **Aplicativo da Web**
- No campo `Origens JavaScript autorizadas`, insira a URL da sua aplicação. Ex: `http://localhost:5000`.
- - No campo `URIs de redirecionamento autorizados`, insira a URL da sua aplicação, contento a função RPC. Ex: `http://localhost:5000/callback`.
- Clique em **criar** para confirmar

> Nota: *RPC (Remote Procedure Call)* é modelo de comunicação onde um programa cliente solicita a execução de uma função ou método em um servidor remoto. Neste exemplo, `callback` se refere a função do backend a ser chamada.

> Client OAuth criado!!!


### Arquivo `client_secrets`

Ao finalizar a configuração do OAuth no Google Cloud, o Google disponibiliza um arquivo JSON contendo as credenciais da aplicação.

Esse arquivo possui uma estrutura semelhante a:

```json
{
    "web": {
        "client_id": "client-id",
        "project_id": "my-project-id",
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
        "client_secret": "client-secret"
    }
}
```
Copie os valores `client_id` e `client_secret` e cole no arquivo `.env`, que será explicado mais adiante.

> Credenciais salvas com sucesso!!!


### Configurar escopo
*Scope* (Escopo) são as permissões sobre os dados que a sua aplicação vai solicitar ao usuário, como acesso a fotos, drive, etc.
Para este projeto, vamos solictar nome do usuário, email e foto de perfil.

Para isso:
- Acesse a aba [Acesso a dados](https://console.cloud.google.com/auth/scopes)
- Clique em **Adicionar ou remover escopos**
- Habilite os seguintes escopos: <br>
    | Escopo |  Descrição |
    | -- | -- |
    | `.../auth/userinfo.email` | Ver o endereço de e-mail principal da sua Conta do Google |
    | `.../auth/userinfo.profile` | Ver suas informações pessoais, inclusive aquelas que você disponibilizou publicamente |
    | `openid` | Associar suas informações pessoais a você no Google |
- Clique em **save** para confirmar

> Escopos configurados!!!


## Próximos passos

Com isso, já temos todas as configurações necessárias para integrar a autenticação com o Google.  
A partir daqui, os próximos passos dependem da implementação dentro do projeto.
