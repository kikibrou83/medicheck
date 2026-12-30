import sqlite3

DB = "medicheck.db"

def connexion():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def creer_tables():
    con = connexion()

    con.execute("""
    CREATE TABLE IF NOT EXISTS profils (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT NOT NULL,
        date_naissance TEXT
    )""")

    con.execute("""
    CREATE TABLE IF NOT EXISTS medicaments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cis TEXT UNIQUE,
        nom TEXT NOT NULL,
        substance TEXT NOT NULL
    )""")

    con.execute("""
    CREATE TABLE IF NOT EXISTS traitements (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        profil_id INTEGER NOT NULL,
        medicament_id INTEGER NOT NULL,
        posologie TEXT,
        source TEXT,
        FOREIGN KEY (profil_id) REFERENCES profils(id) ON DELETE CASCADE,
        FOREIGN KEY (medicament_id) REFERENCES medicaments(id)
    )""")

    con.execute("""
    CREATE TABLE IF NOT EXISTS interactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        substance_a TEXT NOT NULL,
        substance_b TEXT NOT NULL,
        niveau TEXT,
        conseil TEXT
    )""")

    con.commit()
    con.close()


if __name__ == "__main__":
    creer_tables()
    print("Tables créées")

    

    
