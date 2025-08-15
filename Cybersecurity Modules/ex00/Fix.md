# Correções Propostas para Evitar XSS

1. Escapar caracteres especiais (`<`, `>`, `"`, `'`) antes de exibir qualquer dado controlado pelo usuário.

2. Usar bibliotecas/frameworks que sanitizam entradas automaticamente (ex: DOMPurify para JavaScript).

3. Implementar cabeçalhos HTTP de segurança:
   - `Content-Security-Policy: default-src 'self'`

4. Validar e limpar entradas no backend antes de processá-las.

