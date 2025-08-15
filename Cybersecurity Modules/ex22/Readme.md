A vulnerabilidade do sistema está no uso da cifra AES no modo CBC para proteger a identidade do usuário no cookie e na sessão, porém sem usar nenhuma forma de autenticação ou integridade dos dados, como um MAC (Message Authentication Code). Isso significa que o servidor:

Cripta a identidade do usuário (como "guest") com AES-128-CBC usando uma chave secreta fixa.

Utiliza um IV (vetor de inicialização) gerado aleatoriamente a cada sessão e o armazena como cookie separado.

Envia para o cliente o cookie com o texto criptografado e outro cookie com o IV.

Quando o cliente faz requisições, o servidor simplesmente faz o descriptografar o cookie usando a chave e o IV fornecido pelo cliente, sem validação de integridade.

Se o texto descriptografado for exatamente "admin", o servidor concede privilégios administrativos.

O problema: Como o IV é enviado pelo cliente e o texto criptografado também, um invasor pode alterar os cookies para que, após a descriptografia, o texto seja alterado para "admin", mesmo sem conhecer a chave secreta.

Isso é possível porque o modo CBC permite um ataque chamado Bit Flipping (injeção por alteração de bits) na criptografia, manipulando o IV ou blocos anteriores para causar mudanças controladas na mensagem inicial descriptografada.

Exemplos de exploit
Exploit 1: Alterar o IV para trocar "guest" por "admin"
Você faz login normal e obtém os cookies ID (criptotexto) e token (IV).

Decodifica ambos de base64 para bytes.

Sabe que a mensagem original inicial é "guest" (5 letras).

Quer modificar o IV para que a mensagem ao descriptografar seja "admin".

Calcula o XOR da string "guest" com "admin" — isso gera a diferença exata de bits entre ambas as strings.

Aplica essa diferença no IV (byte a byte, nos 5 primeiros bytes).

Codifica o IV modificado em base64 e substitui o cookie token.

Envia novamente o cookie junto com o cookie ID original.

Na descriptografia, o XOR entre o IV e o bloco descriptografado muda "guest" para "admin".

O servidor percebe "admin" na identidade e setta isadmin = true.

Exploit 2: Modificar o bloco de texto criptografado
Se por algum motivo o usuário tem controle no texto criptografado (cookie ID), pode-se modificar os blocos do criptotexto para causar o mesmo efeito, alterando bits no bloco criptografado anterior a um bloco contendo os bytes que deseja modificar.

Mas como o código usa o IV para o primeiro bloco, o exploit mais simples costuma ser modificar o IV.
