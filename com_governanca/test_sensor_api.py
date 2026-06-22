"""
CENARIO COM GOVERNANCA
# [AI-ASSISTED] Testes gerados com auxilio de IA generativa (REG-04).
Cobrem o filtro de data (bug OMNI-417) e confirmam que a query e parametrizada,
sem concatenacao de entrada do usuario.

Para executar (dentro da pasta com_governanca): pytest test_sensor_api.py
"""
from unittest.mock import MagicMock, patch

import sensor_api


def _client():
    sensor_api.app.testing = True
    return sensor_api.app.test_client()


@patch("sensor_api.get_connection")
def test_filtro_de_data_e_passado_como_parametro(mock_conn):
    cur = MagicMock()
    cur.fetchall.return_value = []
    mock_conn.return_value.cursor.return_value = cur

    _client().get(
        "/equipamento/leituras"
        "?equipamento_id=184&data_inicio=2026-06-01&data_fim=2026-06-18"
    )

    # A query e executada com parametros (segundo argumento), nao por
    # concatenacao: comprova a correcao do filtro e a protecao contra SQLi.
    args, _ = cur.execute.call_args
    sql, params = args[0], args[1]
    assert "BETWEEN %s AND %s" in sql
    assert params == ("184", "2026-06-01", "2026-06-18")


@patch("sensor_api.get_connection")
def test_retorna_apenas_colunas_esperadas(mock_conn):
    cur = MagicMock()
    cur.fetchall.return_value = [(1, "vibracao", 3.2, "2026-06-10")]
    mock_conn.return_value.cursor.return_value = cur

    resp = _client().get(
        "/equipamento/leituras"
        "?equipamento_id=184&data_inicio=2026-06-01&data_fim=2026-06-18"
    )

    assert resp.status_code == 200
    assert resp.get_json() == [
        {"id": 1, "sensor": "vibracao", "valor": 3.2, "data_leitura": "2026-06-10"}
    ]
