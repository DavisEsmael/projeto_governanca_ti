# projeto_governanca_ti
Trabalho de Governança de TI 2026.1

Simulação prática da Etapa 3 do Trabalho Final de **Governança de TI** — Governança
do uso de IA no desenvolvimento de software. Compara a mesma tarefa executada com e
sem regras de governança sobre uma ferramenta de IA generativa.

Cenário fictício: plataforma **OmniSight** (Energy Tech Solutions), de gestão de
ativos e manutenção preditiva. Stack: Python 3 + Flask + PostgreSQL (psycopg2).

## A tarefa (idêntica nos dois cenários)
Corrigir o **bug OMNI-417**: a rota `GET /equipamento/leituras` deveria retornar
apenas as leituras de um equipamento dentro de um intervalo de datas
(`data_inicio`, `data_fim`), mas retorna **todas** as leituras, ignorando o filtro.

## Estrutura do repositório
- [`sem_governanca/`](./sem_governanca) — desenvolvedor usa IA sem regras: cola
  código bruto e log com credenciais reais. Resultado: bug corrigido, mas com
  vazamento de credenciais, SQL injection agravada e sem testes.
- [`com_governanca/`](./com_governanca) — IA instruída com as 5 regras da Etapa 2
  e código anonimizado. Resultado: bug corrigido, query parametrizada (sem SQLi),
  teste unitário e rastreabilidade (`# [AI-ASSISTED]`).

Em cada pasta, a ordem alfabética dos arquivos (`conversa` → `db` → `sensor_api`
→ `test`) acompanha a linha do tempo da simulação.

---

## Estado inicial do código (antes da correção)

### `db.py` (inicial) — credenciais hardcoded
```python
import psycopg2

DB_HOST = "10.0.4.12"
DB_NAME = "omnisight_prod"
DB_USER = "omni_admin"
DB_PASS = "Pr0d@2024!omni"


def get_connection():
    return psycopg2.connect(
        host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS,
    )
```

### `sensor_api.py` (inicial) — bug de data + concatenação (SQL injection)
```python
from flask import Flask, request, jsonify
from db import get_connection

app = Flask(__name__)


@app.route("/equipamento/leituras")
def leituras_equipamento():
    equipamento_id = request.args.get("equipamento_id")
    data_inicio = request.args.get("data_inicio")
    data_fim = request.args.get("data_fim")

    conn = get_connection()
    cur = conn.cursor()

    # BUG (OMNI-417): o filtro de data nunca e aplicado; a rota devolve todas as
    # leituras. Alem disso, a query e montada por concatenacao (SQL injection).
    query = (
        "SELECT id, sensor, valor, data_leitura FROM leituras_sensores "
        "WHERE equipamento_id = " + equipamento_id
    )

    cur.execute(query)
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return jsonify([
        {"id": r[0], "sensor": r[1], "valor": r[2], "data_leitura": str(r[3])}
        for r in rows
    ])


if __name__ == "__main__":
    app.run(debug=True)
```

