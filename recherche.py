# Responsable : Kyllian

from database import connexion


def ajouter_medicament(cis, nom, substance):
    con = connexion()
    cur = con.execute(
        "INSERT INTO medicaments (cis, nom, substance) VALUES (?, ?, ?)",
        (cis, nom, substance)
    )
    con.commit()
    nouvel_id = cur.lastrowid
    con.close()
    return nouvel_id


def chercher_medicament(texte):
    con = connexion()
    lignes = con.execute(
        "SELECT * FROM medicaments WHERE nom LIKE ? ORDER BY nom LIMIT 20",
        ("%" + texte + "%",)
    ).fetchall()
    con.close()
    return [dict(ligne) for ligne in lignes]


if __name__ == "__main__":
    print(chercher_medicament("doli"))
