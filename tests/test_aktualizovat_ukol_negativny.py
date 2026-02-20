import pytest
from src.ui import aktualizovat_ukol
from src.db import get_connection
import builtins

# 2. NEGATÍVNY test na overenie, že
## program zobrazí informáciu o prázdnom zozname taskov


def test_aktualizovat_ukol_negativny(use_test_db, capsys):
    
    aktualizovat_ukol(use_test_db=True)

    captured = capsys.readouterr()

    assert "Žádné úkoly zatím nebyly přidány." in captured.out
    
