import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

DB_NAME = os.getenv("DB_NAME")
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
TEST_DB_NAME = os.getenv("DB_TEST_NAME")

DB_task_manager_jmeno_tabulky = "Ukoly"

DB_stav_ukolu = {
    1: "nezahájeno",
    2: "probíhá",
    3: "hotovo"
}


def get_connection(use_test_db: bool = False):
    selected_db_name = TEST_DB_NAME if use_test_db else DB_NAME

    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASS,
        database=selected_db_name
    )



def init_db(use_test_db: bool = False) -> None:
    selected_db_name = TEST_DB_NAME if use_test_db else DB_NAME

    conn = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASS
    )
    cursor = conn.cursor()

    try:
        vytvor_databazi(cursor, selected_db_name)
        cursor.execute(f"USE {selected_db_name}")
        vytvor_tabulku(conn)
        conn.commit()
    finally:
        cursor.close()
        conn.close()




def vytvor_databazi(cursor, nazev_databaze):
    '''vytvoří databázi, pokud ještě neexistuje'''
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {nazev_databaze};")


def vytvor_tabulku(conn):
    '''vytvoří tabulku na úkoly'''
    try:
        with conn.cursor() as cursor:
           
            enum_hodnoty = ", ".join(f"'{stav}'" for stav in DB_stav_ukolu.values())

            cursor.execute(f"""
                CREATE TABLE IF NOT EXISTS {DB_task_manager_jmeno_tabulky} (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nazev VARCHAR(50) NOT NULL UNIQUE,
                    popis VARCHAR(100) NOT NULL,
                    stav ENUM({enum_hodnoty}) DEFAULT '{DB_stav_ukolu[1]}',
                    datum_vytvoreni TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
        conn.commit()
    except mysql.connector.Error as e:
        print(f"Chyba při vytváření tabulky: {e}")




def insert_task(nazev, popis, use_test_db: bool = False):
    """Vloží úkol do databáze - v prípade testov sa použije testovacia db"""
    conn = get_connection(use_test_db=use_test_db)
    cursor = conn.cursor()

    try:
        cursor.execute(
            f"""
            INSERT INTO {DB_task_manager_jmeno_tabulky} (nazev, popis)
            VALUES (%s, %s)
            """,
            (nazev, popis)
        )
        conn.commit()
    finally:
        cursor.close()
        conn.close()


def show_tasks(use_test_db: bool = False, active_only=False):
    conn = get_connection(use_test_db=use_test_db)
    cursor = conn.cursor(dictionary=True)

    try:
        if active_only:
            query = f"""
                SELECT * FROM {DB_task_manager_jmeno_tabulky}
                WHERE stav IN ('nezahájeno', 'probíhá')
            """
        else:
            query = f"SELECT * FROM {DB_task_manager_jmeno_tabulky}"

        cursor.execute(query)
        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def change_status(task_id: int, new_status: int, use_test_db: bool = False) -> None:
    conn = get_connection(use_test_db=use_test_db)
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            f"""
            UPDATE {DB_task_manager_jmeno_tabulky}
            SET stav = %s
            WHERE id = %s
            """,
            (new_status, task_id)
        )
        conn.commit()
    finally:
        cursor.close()
        conn.close()


def delete_task(task_id: int, use_test_db: bool = False):
    conn = get_connection(use_test_db=use_test_db)
    cursor = conn.cursor()
    try:
        cursor.execute(
            f"""
            DELETE FROM {DB_task_manager_jmeno_tabulky} 
            WHERE id = %s
            """,
            (task_id,)
        )
        conn.commit()
    finally:
        cursor.close()
        conn.close()

