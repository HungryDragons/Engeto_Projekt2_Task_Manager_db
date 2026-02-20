from src.operation import validate_create_task
import pytest

# 2. NEGATíVNY test na overenie, že
## validate_create_task vráti správne ValueError

def test_pridat_ukol_negativny(use_test_db):
    with pytest.raises(ValueError) as exc:

        validate_create_task(
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit.", #názov 56 znakov
            "Popis testovacího úkolu", # popis úkolu
            use_test_db=True
        )
        assert str(exc.value) == "Název je příliš dlouhý (max 50 znaků)."

        