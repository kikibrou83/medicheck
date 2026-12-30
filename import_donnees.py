from database import connexion, creer_tables


def lire_fichier(chemin):
    lignes = []
    with open(chemin, encoding="latin-1") as fichier:
        for ligne in fichier:
            colonnes = ligne.rstrip("\r\n").split("\t")
            lignes.append(colonnes)
    return lignes


def lire_substances():
    substances = {}
    for colonnes in lire_fichier("CIS_COMPO_bdpm.txt"):
        cis = colonnes[0]
        nom = colonnes[3].strip().lower()
        nature = colonnes[6]
        numero = colonnes[7]

        if cis not in substances:
            substances[cis] = {}

        if nature == "FT" or numero not in substances[cis]:
            substances[cis][numero] = nom

    return substances


def importer_medicaments():
    substances = lire_substances()
    medicaments = []

    for colonnes in lire_fichier("CIS_bdpm.txt"):
        cis = colonnes[0]
        nom = colonnes[1].strip()
        if cis in substances:
            liste = sorted(set(substances[cis].values()))
            medicaments.append((cis, nom, ", ".join(liste)))

    con = connexion()
    con.executemany(
        "INSERT OR IGNORE INTO medicaments (cis, nom, substance) VALUES (?, ?, ?)",
        medicaments
    )
    con.commit()
    con.close()
    return len(medicaments)


if __name__ == "__main__":
    creer_tables()
    total = importer_medicaments()
    print(total, "médicaments importés")
