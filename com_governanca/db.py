import os
import psycopg2

# CENARIO COM GOVERNANCA
# [AI-ASSISTED] Conexao revisada com auxilio de IA generativa.
# Credenciais movidas para variaveis de ambiente (REG-02): nenhum segredo fica
# hardcoded nem e enviado a ferramentas de IA externas.
# Requer peer review antes do merge (REG-03).


def get_connection():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASS"],
    )
