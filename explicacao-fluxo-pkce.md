# Fluxo PKCE

## O que é PKCE?

**PKCE** (do inglês _Proof Key for Code Exchange_) é uma camada extra de segurança para o protocolo OAuth 2.0, criado para proteger aplicativos móveis e páginas web contra a interceptação de códigos de autorização.


## Explicação do fluxo: 
1. A aplicação cria:
   - state (valor aleatório para proteção contra CSRF)
   - code_verifier (segredo aleatório do PKCE)

2. A aplicação calcula o code_challenge
   (SHA-256 + Base64URL do code_verifier)

3. A aplicação redireciona o usuário para o Google enviando:
   - client_id
   - scopes
   - redirect_uri
   - state
   - code_challenge
   - code_challenge_method=S256

4. Após o login e o consentimento, o Google redireciona para:
   /callback?code=XXX&state=YYY

5. A aplicação:
   - verifica se o state recebido é igual ao salvo na sessão
   - se estiver correto, envia ao Google:
       - code
       - code_verifier
     para trocar o code pelos tokens

6. O Google calcula o code_challenge a partir do code_verifier
   recebido e compara com o code_challenge armazenado.

7. Se os dois coincidirem:
   ✓ devolve access_token (e, dependendo do caso,
     refresh_token e id_token)

   Caso contrário:
   ✗ rejeita a solicitação.
