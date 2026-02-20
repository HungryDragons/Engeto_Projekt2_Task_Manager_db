import pytest
from src.db import init_db, get_connection, DB_task_manager_jmeno_tabulky

@pytest.fixture
def use_test_db():
    # setup testovacej databázy
    init_db(use_test_db=True)

    yield

    # vyčistenie tabuľky po teste
    conn = get_connection(use_test_db=True)
    cursor = conn.cursor()
    
    try:
        cursor.execute(f"DROP TABLE IF EXISTS {DB_task_manager_jmeno_tabulky}")
        conn.commit()
    finally:
        cursor.close()
        conn.close()
    