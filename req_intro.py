"""
Utilizando a API JSONPlaceholder:
https://jsonplaceholder.typicode.com/users
Desenvolva um programa Python que:
1. Realize uma requisição GET.
2. Apresente o código de status HTTP.
3. Exiba o nome e o e-mail de todos os usuários.
4. Informe quantos usuários foram encontrados.
"""

import requests
url= "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)

print("Status:", response.status_code)
print("Usuarios encontrados:", len(response.json()))

usuarios = response.json()

for usuario in usuarios:
    print("Nome:", usuario["name"])
    print("Email:", usuario["email"])
    print("-" *30)

print("="*10,"\nQUESTAO 2\n")
"""
Utilize o endereço:
https://jsonplaceholder.typicode.com/posts/1
Desenvolva um programa que apresente o título e o conteúdo da 
"""

url2= "https://jsonplaceholder.typicode.com/posts/1"
getUrl = requests.get(url2)
post =getUrl.json()
#print(post.json())
print("Titulo:", post["title"])
print("-"*30)
print("Corpo:", post["body"])

print("="*10,"\nQUESTAO 3\n")
"""
Utilize o endpoint:
https://httpbin.org/post
Envie um objeto JSON contendo:
• Nome do estudante.
• Matrícula.
• Curso.
• Instituição de ensino.
Apresente na tela os dados recebidos pelo servidor
"""

url3= "https://httpbin.org/post"
dados={
    "nome estudante": "maria poliana",
    "matricula": "20251148060034",
    "curso": "tsi",
    "instituicao": "ifrn"
}
response= requests.post(url3,json=dados, timeout=30)
resultado = response.json()
print("Status:", response.status_code)
print("Dados enviados:", resultado["json"])


print("="*10,"\nQUESTAO 4\n")
"""
12.4 Exercício 4 — Comparação com curl
Execute uma requisição GET utilizando Requests e outra utilizando curl para consultar:
https://httpbin.org/get?disciplina=Redes&unidade=HTTP
Compare:
1. Os códigos de status.
2. Os parâmetros recebidos.
3. Os cabeçalhos HTTP.
4. O conteúdo das respostas.
"""

url4 = "https://httpbin.org/get"
params = {
    "disciplina": "Redes",
    "unidade": "HTTP"
}

response = requests.get(url, params=params, timeout=10)

print("Status:", response.status_code)
print("Cabeçalhos da resposta:", response.headers)
print("Conteúdo JSON:", response.json())


# curl -i -G "https://httpbin.org/get" \
#--data-urlencode "disciplina=Redes" \
#--data-urlencode "unidade=HTTP"
# ou curl -i "https://httpbin.org/get?disciplina=Redes&unidade=HTTP"
# Resposta com o curl
"""
HTTP/2 200 
access-control-allow-credentials: true
access-control-allow-origin: *
access-control-expose-headers: Retry-After, RateLimit, RateLimit-Policy, WWW-Authenticate
content-length: 280
content-type: application/json
x-content-type-options: nosniff
date: Tue, 08 Dec 2026 18:46:03 GMT

{
  "args": {
    "disciplina": "Redes",
    "unidade": "HTTP"
  },
  "headers": {
    "Accept": "*/*",
    "Host": "httpbin.org",
    "User-Agent": "curl/8.5.0"
  },
  "method": "GET",
  "origin": "51.8.152.69",
  "url": "https://httpbin.org/get?disciplina=Redes&unidade=HTTP"
}
"""

print("="*10,"\nQUESTAO 4\n")
"""
12.5 Exercício 5 — Tratamento de erros
Desenvolva um programa que consulte:
https://httpbin.org/status/500
Implemente o tratamento de exceções utilizando try, except e raise_for_status().
Explique a diferença entre um erro de conexão e uma resposta HTTP com código 500.
"""

url5 = "https://httpbin.org/status/500"

try:
    response = requests.get(url5, timeout=10)
    # Verifica se o status HTTP é 4xx ou 5xx e lança HTTPError se for
    response.raise_for_status()
    print("Requisição bem-sucedida:", response.text)

except requests.exceptions.HTTPError as erro:
    print(f"Erro HTTP capturado (status {response.status_code}): {erro}")

except requests.exceptions.ConnectionError:
    print("Erro de conexão: não foi possível alcançar o servidor.")

except requests.exceptions.Timeout:
    print("Erro de tempo limite: o servidor demorou muito para responder.")

except requests.exceptions.RequestException as erro:
    print("Outro erro na requisição:", erro)


"""
2. Diferença entre Erro de Conexão e Resposta HTTP 500 (para anotar na resposta)Erro de Conexão (ConnectionError): Ocorre antes mesmo de existir uma conversa HTTP completa. O cliente (seu código Python) sequer conseguiu estabelecer comunicação TCP/IP com o servidor — por exemplo, por falta de internet, queda de DNS, servidor desligado ou bloqueio de firewall. Não há código de status HTTP porque nenhuma resposta chegou a ser enviada pelo servidor.Resposta HTTP com código 500 (HTTPError - Internal Server Error): A comunicação de rede funcionou perfeitamente; o cliente conectou-se ao servidor, enviou a requisição e recebeu uma resposta HTTP válida de volta. Porém, durante o processamento dessa requisição, ocorreu uma falha interna na aplicação ou no servidor (como um bug no código do back-end ou falha no banco de dados), fazendo com que ele respondesse com o status 500.
"""