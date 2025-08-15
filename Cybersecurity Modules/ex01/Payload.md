No console do navegador:

fetch('http://localhost:8080/transfer', {
  method: 'POST',
  body: new URLSearchParams({ amount: '1000' }), // valor a transferir
  credentials: 'include' // inclui os cookies (sessão autenticada)
})
.then(response => response.json()) // processa a resposta como JSON
.then(data => console.log('Resultado da transferência:', data))
.catch(error => console.error('Erro na transferência:', error));


fetch('http://localhost:8080/transfer', {
  method: 'POST',
  body: new URLSearchParams({ amount: '1000' }),
  credentials: 'include'
});


