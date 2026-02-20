import pytest
from src.ui import aktualizovat_ukol
from src.db import get_connection, DB_task_manager_jmeno_tabulky
import builtins

# 1. POZITÍVNY test na overenie, že
## validate_task_choice a validate_status_choice prejdú
## nový stav tasku sa v DB skutočne prepíše


def test_aktualizovat_ukol_pozitivny(monkeypatch, use_test_db):
    # simulácia vstupu používateľa na pridanie úkolu - manuálne vloženie dát, pretože chceme obísť funkciu pridat_ukol (ktorá sama o sebe nemusí 
    # správne fungovať, čo tady ale netestujeme)
        
    conn = get_connection(use_test_db=True)
    cursor = conn.cursor(dictionary=True)

    cursor.execute(f"INSERT INTO {DB_task_manager_jmeno_tabulky} (nazev, popis) VALUES ('Testovací úkol', 'Popis testovacieho úkolu')")
    conn.commit()

    # simulácia vstupu užívateľa na voľbu úkolu a voľbu nového stavu
    input = iter([
        "1",     # výber úkolu
        "2"      # nový stav
    ])

    monkeypatch.setattr(builtins, "input", lambda _: next(input))
    
    # zavolanie UI funkcie
    aktualizovat_ukol(use_test_db=True)


    # overenie, že úkol bol aktualizovaný
    cursor.execute(f"SELECT stav FROM {DB_task_manager_jmeno_tabulky} where id = 1")
    tasks = cursor.fetchall()

    cursor.close()
    conn.close()

    assert tasks[0]["stav"] == "probíhá"