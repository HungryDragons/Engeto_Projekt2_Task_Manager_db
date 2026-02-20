import pytest
from src.ui import pridat_ukol, odstranit_ukol
from src.db import get_connection, DB_task_manager_jmeno_tabulky
import builtins



# 2. NEGATÍVNY test na overenie, že
## po 3 nesprávnych vstupoch sa funkcia ukončí
## funkcia remove_task sa nespustí

# Databázová vrstva je izolovaná pomocou monkeypatch. Integračný test mazania je pokrytý samostatným pozitívnym testom.

def test_odstranit_ukol_max_pokusy(monkeypatch, use_test_db):
    
    # simulácia existujúceho úkolu (obchádzam DB)
    def fake_get_tasks(*args, **kwargs):
        return [
            {"id": 1,
             "nazev": "Testovací úkol",
             "popis": "Popis",
             "stav": 1
             }
        ]

    monkeypatch.setattr("src.ui.get_tasks", fake_get_tasks)

    # simulácia 3 neplatných vstupov užívateľa (voľba úkolu)
    inputs = iter(["abc", "8", "xxx"])
    call_count = 0

    def fake_input(_):
        nonlocal call_count
        call_count += 1
        return next(inputs)
    
    monkeypatch.setattr("builtins.input", fake_input)

    # sledujem, či funkcia remove_task bola spustená
    called = False 

    def fake_remove_task(*args, **kwargs): 
        # náhradná funkcia za remove_task, netestujem db, ale iba či by sa mazanie spustilo
        nonlocal called 
        called = True 

    monkeypatch.setattr("src.operation.remove_task", fake_remove_task)

    # zavolanie UI funkcie na odstránenie úkolu
    odstranit_ukol(use_test_db=True)

    # overujem, že funkcia vyžiadala vstup presne 3×
    # a že nedošlo k spusteniu remove_task
    assert call_count == 3
    assert called is False
