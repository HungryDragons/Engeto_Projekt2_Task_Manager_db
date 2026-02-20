# hlavné menu a voľba užívateľa s definíciou podľa voľby plus koniec programu

from src.ui import pridat_ukol,zobrazit_ukoly,odstranit_ukol,aktualizovat_ukol
from src.db import init_db

def hlavni_menu():
    """Zobrazí hlavné menu a spracuje volbu užívateľa"""
    while True:
        print("\nSprávce úkolů - Hlavní menu")
        print("1. Přidat nový úkol")
        print("2. Zobrazit všechny úkoly")
        print("3. Aktualizovat stav úkolu")
        print("4. Odstranit úkol")
        print("5. Konec programu")

        volba = input("Vyberte možnost (1-5): ")

        if volba == "1":
            pridat_ukol()
        elif volba == "2":
            zobrazit_ukoly()
        elif volba == "3":
            aktualizovat_ukol()
        elif volba == "4":
            odstranit_ukol()
        elif volba == "5":
            print("Konec programu.")
            break
        else:
            print("\nNeplatná volba. Zadejte číslo od 1 do 5.")

if __name__ == "__main__":
    init_db()
    hlavni_menu()
    