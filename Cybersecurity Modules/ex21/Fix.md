Como consertar essa vulnerabilidade
Princípios básicos
Nunca desserialize dados enviados por usuários ou qualquer dado não confiável usando pickle.

Esse é o problema central: o pickle não é seguro para dados externos.

Medidas práticas para evitar o problema
Não use pickle para desserializar dados do usuário

Em vez disso, use formatos seguros para entrada de dados, como JSON, que apenas carregam dados simples (strings, números, listas, dicionários) sem executar código.

Valide e filtre entradas

Se realmente precisar usar serialização, valide o conteúdo antes da desserialização.

Melhor ainda, defina "whitelist" dos tipos permitidos.

Use bibliotecas que implementam desserialização segura

Existem algumas bibliotecas que imitam pickle, mas só processam tipos seguros.

Outra abordagem é usar sandboxes (containers restritos) para executar a desserialização, assim mesmo um código malicioso ficaria isolado.

Implementar restrições no código

Por exemplo, impedir que o servidor faça desserialização de tipos arbitrários, ou usar técnicas como pickle.Unpickler personalizado.


