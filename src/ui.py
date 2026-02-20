from src.operation import validate_create_task, get_tasks, validate_task_choice, validate_status_choice, update_task_status, remove_task, DB_stav_ukolu


def pridat_ukol(use_test_db: bool = False):
    while True:
        nazev = input("\nZadejte název úkolu (nebo napište 'zrušit'): ").strip()

        if nazev.lower() == "zrušit":
            print("Přidání úkolu zrušeno.")
            return

        popis = input("Zadejte popis úkolu: ").strip()

        try:
            validate_create_task(nazev, popis, use_test_db=use_test_db)
            print(f'\nÚkol "{nazev}" byl přidán.\n')
            return

        except ValueError as e:
            print(f"\nCHYBA: {e}\n")


def zobrazit_ukoly(use_test_db: bool = False):
    print("\nSeznam úkolů:")

    try:
        ukoly = get_tasks(use_test_db=use_test_db, active_only=True)

        for i, ukol in enumerate(ukoly, start=1):
            print(
                f"{i}. ID: {ukol['id']} - název: {ukol['nazev']} - {ukol['popis']} - stav: {ukol['stav']}"
            )

    except ValueError as e:
        print(e)



def aktualizovat_ukol(use_test_db: bool = False):
    #1. zobraziť zoznam úkolov
    try:
        ukoly = get_tasks(use_test_db=use_test_db, active_only=False)
    except ValueError as e:
        print(e)
        return

    print("\nSeznam úkolů:")
    for i, ukol in enumerate(ukoly, start=1):
        print(
            f"{i}. ID: {ukol['id']} - {ukol['nazev']} - {ukol['popis']} - stav: {ukol['stav']}"
        )

    #2. výber úkolu
    max_pokusy = 3
    pokus = 0

    while pokus < max_pokusy:
        volba = input("\nZadejte číslo úkolu, který chcete aktualizovat (nebo napište 'zrušit'): ").strip()

        if volba.lower() == "zrušit":
            print("Aktualizace úkolu zrušena.")
            return

        try:
            cislo_ukolu = validate_task_choice(volba, len(ukoly))
            break
        except ValueError as e:
            pokus += 1
            print(f"CHYBA: {e}")
            print(f"Pokus {pokus}/{max_pokusy}")
    else:
        print("Příliš mnoho neplatných pokusů. Návrat do menu.")
        return


    # 3. výber stavu
    print("\nVyberte nový stav:")
    for c, s in DB_stav_ukolu.items():
        if c != 1:
            print(f"{c}. {s}")

    max_pokusy = 3
    pokus = 0

    while pokus < max_pokusy:
        volba = input("Zadejte číslo nového stavu (nebo napište 'zrušit'): ").strip()

        if volba.lower() == "zrušit":
            print("Aktualizace úkolu zrušena.")
            return
        
        try:
            novy_stav = validate_status_choice(volba)
            break
        except ValueError as e:
            pokus += 1
            print(f"CHYBA: {e}")
            print(f"Pokus {pokus}/{max_pokusy}")
    else:
        print("Příliš mnoho neplatných pokusů. Návrat do menu.")
        return

    vybrany_ukol = ukoly[cislo_ukolu - 1]
    update_task_status(vybrany_ukol["id"], novy_stav, use_test_db=use_test_db)
        
    print(
        f"\nStav úkolu '{vybrany_ukol['nazev']}' byl změněn na {novy_stav}.\n"
        )
    


def odstranit_ukol(use_test_db: bool = False):
    #1. zobraziť zoznam úkolov
    try:
        ukoly = get_tasks(use_test_db=use_test_db)
    except ValueError as e:
        print(e)
        return
    
    print("\nSeznam úkolů:")
    for i, ukol in enumerate(ukoly, start=1):
        print(
            f"{i}. {ukol['nazev']} - {ukol['popis']} - (stav: {ukol['stav']})"
        )

    # 2. výber úkolu
    max_pokusy = 3
    pokus = 0

    while pokus < max_pokusy:
        volba = input("\nZadejte číslo úkolu, který chcete odstranit (nebo napište 'zrušit'): ").strip()

        if volba.lower() == "zrušit":
            print("Odstranění úkolu zrušeno.")
            return

        try:
            cislo_ukolu = validate_task_choice(volba, len(ukoly))
            break
        except ValueError as e:
            pokus += 1
            print(f"CHYBA: {e}")
            print(f"Pokus {pokus}/{max_pokusy}")
    else:
        print("Příliš mnoho neplatných pokusů. Návrat do menu.")
        return

    vybrany_ukol = ukoly[cislo_ukolu - 1]
    remove_task(vybrany_ukol["id"], use_test_db=use_test_db)

    print(
        f"\nÚkol '{vybrany_ukol['nazev']}' byl odstraněn.\n"
        )
    