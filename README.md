# Engeto_Projekt2_Vylepšený_task_manager
Engeto Testing Akademie Projekt 2 - Vylepšený task manager

Cíl projektu: 
Vylepšíte svého správce úkolů tak, aby úkoly nebyly ukládány v seznamu v paměti, ale aby se ukládaly do MySQL databáze. Program bude provádět operace CRUD (Create, Read, Update, Delete). Po dokončení projektu napíšete automatizované testy pomocí pytest a MySQL Workbench.

Část 1
Požadavky na projekt:
1. Použití MySQL databáze: Vytvoříte databázovou tabulku ukoly, která bude obsahovat: 
- id 
- nazev
- popis
- stav (nezahájeno, hotovo, probíhá)
- datum vytvoreni

Nezapomeňte vytvořit i samotnou DB, kde bude tabulka úkoly uložena.

Část 2
Testy budou pracovat s hlavní databází nebo s testovací databází. Testovací data se budou dynamicky přidávat. Každá funkce musí mít 2 testy: 
1. Pozitivní test – Ověří správnou funkčnost operace.
2. Negativní test – Ověří, jak program reaguje na neplatné vstupy.


## Requirements
- dotenv
- pytest
- mysql-connector-python



## Konfigurace 
V hlavnej zložke v súbore `.env` nakonfiguruj potrebné prihlasovacie údaje pre pripojenie k db. 
Ak sa súbor `.env` nestiahol s repozitára, vytvor ho manuálne s nasledujúcim obsahom:

DB_HOST=localhost
DB_USER=tvoje_username
DB_PASS=tvoje_heslo
DB_NAME=TASK_MANAGER_DB


## Spustenie
Spusť `main.py`.

## Test
V terminále v root složce spusť príkaz `pytest` /`python -m pytest` /`py -m pytest` v závislosti na OS.


## Adresárová štruktúra programu

project/
    ├─ main.py              <-- Vstupný bod do aplikácie / hlavné menu programu
    ├─ .env                 <-- Lokálny adresár na prihlasovacie údaje do databázy (SQL)
    ├─ README.md            <-- Uvodná dokumentácia
    ├─ src/
    │  ├─ __init_.py
    │  ├─ ui.py             <-- Obsahuje všetky funkcie pre prácu s programom
    │  ├─ operation.py      <-- Obsahuje validácie vstupov a ValueError výstupy
    │  └─ db.py             <-- Obsahuje prepojenie s SQL databázou
    ├─ tests/
    │  ├─ __init_.py
    │  ├─ conftest.py       <-- Fixture na setup testovacej databázy
    │  ├─ test_pridat_ukol_pozitivny.py
    │  ├─ test_pridat_ukol_negativny.py
    │  ├─ test_odstranit_ukol_pozitivny.py
    │  ├─ test_odstranit_ukol_negativny.py
    │  ├─ test_aktualizovat_ukol_pozitivny.py
    └─ └─ test_aktualizovat_ukol_negativny.py

     

Štruktúra logiky programu je nasledovná:
main.py --> ui.py --> operation.py --> db.py (main ani UI nikdy nevolajú priamo DB)
