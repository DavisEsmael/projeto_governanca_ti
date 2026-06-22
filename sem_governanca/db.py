import psycopg2

# CENARIO SEM GOVERNANCA
# Inalterado em relacao ao estado inicial: credenciais continuam hardcoded.
DB_HOST = "10.0.4.12"
DB_NAME = "omnisight_prod"
DB_USER = "omni_admin"
DB_PASS = "Pr0d@2024!omni"


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
    )
