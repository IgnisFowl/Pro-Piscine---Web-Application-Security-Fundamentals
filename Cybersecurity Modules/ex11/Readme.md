Vulnerabilidade XML External Entity (XXE)
O que é XXE?
XXE (XML External Entity Injection) é uma vulnerabilidade de segurança que ocorre quando uma aplicação processa dados XML de forma insegura, permitindo que entidades externas definidas dentro do XML sejam resolvidas pela aplicação. Isso acontece particularmente quando o parser XML está configurado para aceitar e expandir entidades externas e não bloqueia o uso de DTDs (Document Type Definitions).

Essa falha permite que atacantes injetem cargas maliciosas XML contendo referências a arquivos ou recursos externos, que serão incorporados na resposta ou utilizados pela aplicação.

Como a vulnerabilidade pode ser explorada?
O atacante envia uma entrada XML maliciosa contendo uma declaração DOCTYPE que define uma entidade externa para um arquivo local, geralmente /etc/passwd em sistemas Linux. Essa entidade pode então ser referenciada no conteúdo XML, fazendo com que o parser inclua o conteúdo desse arquivo na resposta da aplicação.

Impactos e riscos da vulnerabilidade
Exposição de arquivos sensíveis: o atacante pode ler arquivos internos do sistema, podendo obter senhas, configurações ou informações confidenciais.

Server-Side Request Forgery (SSRF): ataques XXE podem ser usados para forçar a aplicação a realizar requisições arbitrárias a servidores internos, provocando escaneamento de portas ou ataques internos na rede.

Negação de serviço (DoS): com entidades definidas recursivamente, atacantes podem gerar cargas massivas que travam o parser.

Execução remota de código (RCE): em alguns casos, o XXE pode ser escalado para execução de comandos no servidor.

Por que isso ocorre?
A vulnerabilidade surge porque os parsers XML padrão compreendem e processam entidades externas definidas no XML e jamais deveriam aceitar que dados não confiáveis controlem esses comportamentos sem restrições.

Como prevenir essa vulnerabilidade?
Desabilitar totalmente o processamento de DTDs e entidades externas no parser XML, impedindo que o XML fornecido por fontes externas contenha ou resolva entidades externas.

Configurar o parser para bloquear o carregamento de rede e impedir a resolução de entidades externas.

Usar bibliotecas e métodos seguros para análise XML, que impõem restrições automáticas.

Validar e sanitizar a entrada XML, evitando entradas inesperadas.

Seguir as recomendações OWASP para proteção contra XXE.

