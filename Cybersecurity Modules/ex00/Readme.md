# Vulnerabilidade Encontrada: Cross-Site Scripting (XSS)

O site possui uma vulnerabilidade de Cross-Site Scripting, que permite que um atacante injete scripts maliciosos na página. Essa falha permite, por exemplo, capturar cookies do usuário.

Identifiquei isso ao inserir payloads JavaScript em campos de entrada, e observar que o conteúdo era executado no navegador ao invés de ser tratado como texto.

Como poderia me aproveitar:

1. Roubo de Sessão e Roubo de Cookies
2. Defacement e Manipulação de Conteúdo
3. Keylogging e Captura de Interações
4. Realização de Ações Maliciosas em Nome da Vítima
5. Elevação de Privilégio e Escalada Interna

