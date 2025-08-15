Esse exercício é um clássico de Server-Side Template Injection (SSTI), uma das vulnerabilidades do OWASP em aplicações web. A seguir explico como identificar, explorar e exemplos de payloads para exibir o conteúdo do arquivo /etc/passwd:

1. Como identificar SSTI no seu site
O campo “Enter your input” que resulta em “Hello, {seu input}!” sugere que sua entrada vai diretamente para o template e pode ser avaliada como código.
Exemplo:
Se você inserir {{7*7}} e a saída for “Hello, 49!” — bingo, o engine é vulnerável a template injection usando sintaxe tipo Jinja2, Twig, etc.
