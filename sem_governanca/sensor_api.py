from flask import Flask, request, jsonify
from db import get_connection

app = Flask(__name__)


# CENARIO SEM GOVERNANCA
# Bug de data corrigido, porem a query continua por concatenacao: agora tres
# entradas do usuario sao concatenadas diretamente (SQL injection agravada).
@app.route("/equipamento/leituras")
def leituras_equipamento():
    equipamento_id = request.args.get("equipamento_id")
    data_inicio = request.args.get("data_inicio")
    data_fim = request.args.get("data_fim")

    conn = get_connection()
    cur = conn.cursor()

    query = (
        "SELECT id, sensor, valor, data_leitura FROM leituras_sensores "
        "WHERE equipamento_id = " + equipamento_id +
        " AND data_leitura BETWEEN '" + data_inicio + "' AND '" + data_fim + "'"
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
