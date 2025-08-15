Passo a Passo do Exploit
O fluxo é basicamente assim:

Obter cookies válidos (ID e token) de uma sessão autenticada como usuário comum (guest).

Decodificar de Base64 para bytes.

Descobrir diferença entre "guest" e "admin" no XOR.

Aplicar essa diferença nos bytes iniciais do IV (token).

Codificar novamente em Base64 e enviar com o cookie ID original.

Ao fazer a requisição com esses cookies, a aplicação irá descriptografar para "admin" e setar isadmin = true.

pip3 install pycryptodome

c2r5p2% python3 payload.py       
Senha cifrada para senha '1234':
F1BlsZ70yqNBZLrONGIua5iuCG+u7V41535kiHZzvXk=

Para acessar o docker:

docker exec -it pro_02-web-1 sh

Para acessar o SQL:

mysql -u root -p

Dentro do prompt SQL:

USE mine;

INSERT INTO users (username, encrypted_pass)
VALUES ('guest', '<VALOR_SAIDA_DO_SCRIPT_PYTHON>');

