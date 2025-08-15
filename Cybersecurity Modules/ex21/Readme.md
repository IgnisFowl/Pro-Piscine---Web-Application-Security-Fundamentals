O que é a vulnerabilidade de deserialização insegura no Flask (Pickle)?
Deserialização insegura ocorre quando uma aplicação aceita dados serializados (por exemplo, usando o módulo pickle do Python) de fontes externas e os desserializa (ou seja, os reconstrói em objetos Python) sem validação adequada.

O problema: o módulo pickle pode executar código arbitrário durante a desserialização, porque ele precisa reconstruir objetos complexos que podem envolver execuções de funções ou comandos.

Se uma aplicação web (como um app Flask) recebe dados serializados do usuário e faz pickle.loads() ou algo similar diretamente, um atacante pode enviar um “objeto” especial que, ao ser desserializado, executa código no servidor — inclusive comandos do sistema operacional.

Como podemos explorar essa vulnerabilidade?
Criando um objeto malicioso:
Você cria uma classe em Python cuja função especial (__reduce__) indica para o pickle executar um comando, como os.popen('cat /etc/passwd').

Serializando e formatando o objeto:
O objeto é serializado com pickle.dumps().
Às vezes, é necessário adicionar ajustes para o formato esperado pelo backend (exemplo: prefixo de 4 bytes nulos, usado em alguns apps Flask antigos).

Codificando em base64:
Para enviar pelo formulário web sem corromper os bytes, codifica-se o resultado em base64.

Enviando o payload pelo site:
O payload base64 é enviado através do campo “Enter Serialized Data”.
Se o backend desserializar esse input usando pickle, o comando será executado no servidor.

O resultado:
Se o comando for, por exemplo, cat /etc/passwd, o conteúdo desse arquivo será mostrado na resposta do site.

Por que é tão perigoso?
Execução Remota de Código (RCE): Qualquer comando pode ser executado no servidor.

Pode resultar em:
- vazamento de dados
- controle total do servidor
- destruição de arquivos

