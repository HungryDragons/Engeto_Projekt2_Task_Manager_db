from src.db import insert_task, show_tasks, change_status, delete_task, DB_stav_ukolu

MAX_NAZEV_LEN = 50
MAX_POPIS_LEN = 100



def validate_create_task(nazev, popis, use_test_db: bool = False):
    """Validuje vstup a vytvorí nový úkol"""

    if not nazev or not popis:
        raise ValueError("Název i popis musí být vyplněny.")

    if len(nazev) > MAX_NAZEV_LEN:
        raise ValueError("Název je příliš dlouhý (max 50 znaků).")

    if len(popis) > MAX_POPIS_LEN:
        raise ValueError("Popis je příliš dlouhý (max 100 znaků).")

    insert_task(nazev, popis, use_test_db=use_test_db)



def get_tasks(use_test_db: bool = False, active_only=False):
    """validuje a zobrazí zoznam, ak nie je prázdny"""
    ukoly = show_tasks(use_test_db=use_test_db, active_only=active_only)

    if not ukoly:
        raise ValueError("Žádné úkoly zatím nebyly přidány.\n")
    
    return ukoly



def validate_task_choice(volba: str, max_tasks: int) -> int:
    if not volba.isdigit():
        raise ValueError(f"Zadejte číslo úkolu od 1 do {max_tasks}.")

    cislo = int(volba)

    if not (1 <= cislo <= max_tasks):
        raise ValueError(f"Takový úkol neexistuje, zadejde číslo úkolu od 1 do {max_tasks}.")

    return cislo



def validate_status_choice(volba: str) -> int:
    if not volba.isdigit():
        raise ValueError("Zadejte číslo nového stavu (1-3).")

    stav = int(volba)

    if stav not in DB_stav_ukolu:
        raise ValueError("Povolené hodnoty jsou pouze 1, 2 nebo 3.")

    return stav



def update_task_status(task_id: int, status_choice: int, use_test_db: bool = False) -> None:
    # niet čo validovať, pre zachovanie štruktúry postupnosti main - ui - operation - db vložený "placeholder"
    new_status = DB_stav_ukolu[status_choice]
    change_status(task_id, new_status, use_test_db=use_test_db)


def remove_task(task_id: int, use_test_db: bool = False) -> None:
    # niet čo validovať, pre zachovanie štruktúry postupnosti main - ui - operation - db vložený "placeholder"
    delete_task(task_id, use_test_db=use_test_db)