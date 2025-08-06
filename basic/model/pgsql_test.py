#model/pgsql_test.py

import psycopg
import psycopg_pool
from config import config

pool_default = psycopg_pool.ConnectionPool(
    config.PGSQL_TEST_DATABASE_STRING,
    min_size=config.PGSQL_TEST_POOL_MIN_SIZE,
    max_size=config.PGSQL_TEST_POOL_MAX_SIZE,
    max_idle=config.PGSQL_TEST_POOL_MAX_IDLE
)

def list_admin():
    try:
        with pool_default.connection() as conn:
            cur = conn.cursor(row_factory=psycopg.rows.dict_row)
            results = cur.execute("SELECT * FROM TB_ADMIN").fetchall()
            return results
    except psycopg.OperationalError as err:
        print(f'Error query: {err}')
        return []
    except psycopg.ProgrammingError as err:
        print("Database error via psycopg. %s", err)
        return []
    except psycopg.IntegrityError as err:
        print("Postgres integrity error via psycopg. %s", err)
        return []
    except Exception as err:
        print(f"Unexpected error: {err}")
        return []