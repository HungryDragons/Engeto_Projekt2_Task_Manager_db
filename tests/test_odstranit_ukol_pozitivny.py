import builtins
from src.ui import odstranit_ukol
from src.db import get_connection, DB_task_manager_jmeno_tabulky
import pytest


# 1. POZITÍVNY test na overenie, že
## odstranit_ukol vymaže úkol
## údaje sa naozaj zmažú z DB

def test_odstranit_ukol_pozitivny(monkeypatch, use_test_db):
    
    # simulácia vstupu používateľa na pridanie úkolu - manuálne vloženie dát, pretože chceme obísť funkciu pridat_ukol (ktorá sama o sebe nemusí 
    # správne fungovať, čo tady ale netestujeme)
        
    conn = get_connection(use_test_db=True)
    cursor = conn.cursor(dictionary=True)

    cursor.execute(f"INSERT INTO {DB_task_manager_jmeno_tabulky} (nazev, popis) VALUES ('Testovací úkol', 'Popis testovacieho úkolu')")
    conn.commit()

    # simulácia vstupu užívateľa na odstránenie úkolu
    monkeypatch.setattr(builtins, "input", lambda _: "1")

    # zavolanie UI funkcie na odstránenie úkolu
    odstranit_ukol(use_test_db=True)

    # overenie, že úkol bol zmazaný
    cursor.execute(f"SELECT * FROM {DB_task_manager_jmeno_tabulky}")
    tasks = cursor.fetchall()

    cursor.close()
    conn.close()

    #overenie zmazania, že zoznam je prázdny
    assert tasks == []

    cursor.close()
    conn.close()
    