import builtins
from src.ui import pridat_ukol
from src.db import get_connection, DB_task_manager_jmeno_tabulky
import pytest

# 1. POZITÍVNY test na overenie, že
## validate_create_task prejde
## insert_task vloží údaje do DB
## údaje sa naozaj nachádzajú v DB

def test_pridat_ukol_pozitivny(monkeypatch, use_test_db):
    
    # simulácia vstupu používateľa na vloženie dát do tabuľky
    input = iter([
        "Testovací úkol",     # názov
        "Popis testovacího úkolu"      # popis
    ])

    monkeypatch.setattr(builtins, "input", lambda _: next(input))

    # zavolanie UI funkcie
    pridat_ukol(use_test_db=True)

    # overenie, že úkol je v DB
    conn = get_connection(use_test_db=True)
    cursor = conn.cursor(dictionary=True)

    cursor.execute(f"SELECT * FROM {DB_task_manager_jmeno_tabulky}")
    tasks = cursor.fetchall()

    cursor.close()
    conn.close()

    assert len(tasks) == 1
    assert tasks[0]["nazev"] == "Testovací úkol"
    assert tasks[0]["popis"] == "Popis testovacího úkolu"
