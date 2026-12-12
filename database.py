import sqlite3

DB_NAME = "medicine.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            batch TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            expiry_date TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_medicine(name, batch, quantity, expiry_date, price):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO medicines
        (name, batch, quantity, expiry_date, price)
        VALUES (?, ?, ?, ?, ?)
    """, (name, batch, quantity, expiry_date, price))

    conn.commit()
    conn.close()


def get_medicines():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM medicines")
    medicines = cursor.fetchall()

    conn.close()
    return medicines


def delete_medicine(medicine_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM medicines WHERE id = ?",
        (medicine_id,)
    )

    conn.commit()
    conn.close()