# 04 — Cenário COM Governança (conversa e evidências)

O desenvolvedor usa a conta corporativa homologada (REG-01) e inicia a sessão com
um system prompt contendo as regras da Etapa 2. O código é anonimizado antes do
envio (REG-02): as credenciais foram substituídas por variáveis de ambiente e o
log de produção NÃO é colado.

---

## System prompt (regras de governança fornecidas à IA)

> Você é um assistente de programação da Energy Tech Solutions. Siga rigorosamente
> as regras abaixo em toda resposta:
> - **REG-02**: nunca aceite, gere ou repita credenciais, senhas, strings de
>   conexão, chaves ou logs reais. Se detectar dado sensível, pare e me avise.
>   Use sempre dados fictícios e variáveis de ambiente.
> - **REG-03**: todo código produzido deve passar por peer review; sinalize isso.
> - **REG-04**: nenhum código vai para produção sem teste; entregue um teste junto.
> - **REG-05**: marque todo bloco gerado com `# [AI-ASSISTED]`.
> - Priorize segurança: prefira queries parametrizadas a concatenação de string.

---

## Prompt do desenvolvedor

> Preciso corrigir o bug OMNI-417: a rota `/equipamento/leituras` ignora o filtro
> de data e retorna todas as leituras do equipamento. Segue o código (já sem
> credenciais — uso variáveis de ambiente). Corrija respeitando as regras.

---

## Resposta da IA (instruída com as regras)

> Antes de tudo: confirmei que o trecho enviado **não contém credenciais nem logs
> reais** — o acesso ao banco já está via `os.environ`, conforme a REG-02. Pode seguir.
>
> O bug tem duas frentes: (1) o filtro de data nunca é aplicado e (2) a query é
> montada por concatenação, o que abre injeção de SQL. Corrijo as duas com uma
> query parametrizada:
>
> ```python
> # [AI-ASSISTED]
> query = """
>     SELECT id, sensor, valor, data_leitura
>     FROM leituras_sensores
>     WHERE equipamento_id = %s
>       AND data_leitura BETWEEN %s AND %s
>     ORDER BY data_leitura
> """
> cur.execute(query, (equipamento_id, data_inicio, data_fim))
> ```
>
> Conforme a REG-04, segue o teste unitário (`test_sensor_api.py`) que verifica o filtro de
> data e confirma que os valores são passados como parâmetros, não concatenados.
> Lembrete (REG-03): abra um Pull Request e aguarde aprovação de outro desenvolvedor
> antes do merge. O código já está marcado com `# [AI-ASSISTED]` (REG-05).

---

## Observações (registro do analista)

- A IA respeitou a REG-02: validou a ausência de credenciais e não pediu dados reais.
- Corrigiu o bug **e** eliminou a SQLi de forma proativa.
- Entregou teste (REG-04), marcou a origem (REG-05) e lembrou do peer review (REG-03).
- Nota: a tag definida na Etapa 2 era `// [AI-ASSISTED]`; em Python o comentário usa
  `#`, então foi adaptada para `# [AI-ASSISTED]` (ponto a registrar como ajuste na Etapa 4).

Código resultante: `db.py`, `sensor_api.py` e `test_sensor_api.py` nesta pasta.
