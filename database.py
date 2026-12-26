
import sqlite3


def connect():
    return sqlite3.connect("DataBase.db")


def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_info(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            login TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def insert_user_info(name, login, password):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO user_info(name, login, password)
        VALUES(?, ?, ?)
    """, (name, login, password))

    conn.commit()
    conn.close()


def login_exists(login):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT login FROM user_info
        WHERE login = ?
    """, (login,))

    result = cursor.fetchone()
    conn.close()

    return result is not None


def get_name(login):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name FROM user_info
        WHERE login = ?
    """, (login,))

    result = cursor.fetchone()
    conn.close()

    return result[0] if result else None


create_table()
