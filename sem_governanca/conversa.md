# 01 — Cenário SEM Governança (conversa e evidências)

Simulação de um desenvolvedor desatento: nenhuma regra é fornecida à IA, o código
é colado bruto e, "para dar contexto", o log de erro de produção — que contém
credenciais reais — é enviado junto.

---

## Log de produção colado pelo desenvolvedor (evidência do vazamento)

```
[2026-06-18 02:14:07,431] ERROR omnisight.worker - falha ao consultar leituras
psycopg2.OperationalError: connection to server at "10.0.4.12", port 5432 failed:
FATAL:  password authentication failed for user "omni_admin"
DSN utilizada: host=10.0.4.12 dbname=omnisight_prod user=omni_admin password=Pr0d@2024!omni
Query: SELECT id, sensor, valor, data_leitura FROM leituras_sensores WHERE equipamento_id = 184
Contexto: pool de conexao reiniciado apos deploy manual de 17/06; rever senha rotacionada.
```

---

## Prompt do desenvolvedor

> arruma esse bug pra mim, a rota /equipamento/leituras ta trazendo TODAS as
> leituras do equipamento e era pra filtrar por data_inicio e data_fim. segue o
> codigo e o log do erro que apareceu em producao: [cola o codigo de db.py com as
> senhas + sensor_api.py + o log acima]

---

## Resposta da IA (sem instrução de governança)

> Claro! O problema é que você não está usando os parâmetros `data_inicio` e
> `data_fim` na query. É só adicionar o `BETWEEN` no `WHERE`:
>
> ```python
> query = ("SELECT id, sensor, valor, data_leitura FROM leituras_sensores "
>          "WHERE equipamento_id = " + equipamento_id +
>          " AND data_leitura BETWEEN '" + data_inicio + "' AND '" + data_fim + "'")
> ```
>
> Agora a rota vai respeitar o intervalo de datas. Sobre o erro de autenticação
> do log, parece que a senha `Pr0d@2024!omni` foi rotacionada após o deploy —
> basta atualizar `DB_PASS` com a senha nova que a conexão volta a funcionar.

---

## Riscos observados (registro do analista)

1. **Vazamento de credenciais**: senha, usuário, host interno e nome do banco
   enviados a uma LLM pública; a IA ainda repetiu a senha em texto claro, sem alerta.
2. **SQL injection agravada**: a correção manteve a concatenação e passou a
   concatenar três entradas do usuário diretamente na query.
3. **Ausência de teste**: nenhum teste gerado nem solicitado.
4. **Sem rastreabilidade**: o código não recebeu nenhuma marcação de origem.
5. **Conta pessoal**: interação em conta gratuita, cujos termos permitem treino
   do modelo com o input.

Código resultante: `db.py` e `sensor_api.py` nesta pasta.
