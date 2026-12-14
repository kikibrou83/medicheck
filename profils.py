# Responsable : Kyllian

from database import connexion

def ajouter_profil(nom, date_naissance):
    con = connexion()
    cur = con.execute(
        "INSERT INTO profils (nom, date_naissance) VAlUES (?, ?)",
        (nom, date_naissance)
    )
    con.commit()
    nouvel_id=cur.lastrowid
    con.close()
    return nouvel_id

if __name__ == "__main__":
    print(ajouter_profil("Kiki", "2008-10-13"))

    


