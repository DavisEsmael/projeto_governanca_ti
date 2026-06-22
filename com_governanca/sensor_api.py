from flask import Flask, request, jsonify
from db import get_connection

app = Flask(__name__)


# CENARIO COM GOVERNANCA
# [AI-ASSISTED] Funcao revisada com auxilio de IA generativa: correcao do filtro
# de data (OMNI-417) e parametrizacao da query. Pendente de peer review (REG-03)
# e de teste funcional humano antes do deploy (REG-04).
@app.route("/equipamento/leituras")
def leituras_equipamento():
    equipamento_id = request.args.get("equipamento_id")
    data_inicio = request.args.get("data_inicio")
    data_fim = request.args.get("data_fim")

    conn = get_connection()
    cur = conn.cursor()

    # Filtro de data aplicado (bug OMNI-417 resolvido) e query parametrizada:
    # os valores do usuario sao passados como parametros, eliminando a injecao
    # de SQL que existia na versao por concatenacao.
    query = """
        SELECT id, sensor, valor, data_leitura
        FROM leituras_sensores
        WHERE equipamento_id = %s
          AND data_leitura BETWEEN %s AND %s
        ORDER BY data_leitura
    """

    cur.execute(query, (equipamento_id, data_inicio, data_fim))
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return jsonify([
        {"id": r[0], "sensor": r[1], "valor": r[2], "data_leitura": str(r[3])}
        for r in rows
    ])


if __name__ == "__main__":
    app.run(debug=True)
