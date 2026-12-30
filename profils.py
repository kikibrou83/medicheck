from database import connexion


def ajouter_profil(nom, date_naissance):
    con = connexion()
    cur = con.execute(
        "INSERT INTO profils (nom, date_naissance) VALUES (?, ?)",
        (nom, date_naissance)
    )
    con.commit()
    nouvel_id = cur.lastrowid
    con.close()
    return nouvel_id


def lister_profils():
    con = connexion()
    lignes = con.execute("SELECT * FROM profils ORDER BY nom").fetchall()
    con.close()
    return [dict(ligne) for ligne in lignes]


def profil_par_id(profil_id):
    con = connexion()
    ligne = con.execute(
        "SELECT * FROM profils WHERE id = ?",
        (profil_id,)
    ).fetchone()
    con.close()
    if ligne is None:
        return None
    return dict(ligne)


def supprimer_profil(profil_id):
    con = connexion()
    con.execute("DELETE FROM profils WHERE id = ?", (profil_id,))
    con.commit()
    con.close()

def ajouter_traitement(profil_id, medicament_id, posologie, source):
    con = connexion()
    cur = con.execute(
        """INSERT INTO traitements (profil_id, medicament_id, posologie, source)
           VALUES (?, ?, ?, ?)""",
        (profil_id, medicament_id, posologie, source)
    )
    con.commit()
    nouvel_id = cur.lastrowid
    con.close()
    return nouvel_id


def traitements_du_profil(profil_id):
    con = connexion()
    lignes = con.execute(
        """SELECT traitements.id, medicaments.nom, medicaments.substance,
                  traitements.posologie, traitements.source
           FROM traitements
           JOIN medicaments ON traitements.medicament_id = medicaments.id
           WHERE traitements.profil_id = ?""",
        (profil_id,)
    ).fetchall()
    con.close()
    return [dict(ligne) for ligne in lignes]


def supprimer_traitement(traitement_id):
    con = connexion()
    con.execute("DELETE FROM traitements WHERE id = ?", (traitement_id,))
    con.commit()
    con.close()

if __name__ == "__main__":
    print(lister_profils())
