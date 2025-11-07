"""
Saisie des données étudiants
"""


def saisir_etudiant():

    print("\n--- Nouvel étudiant ---")

    nom = input("Nom : ").strip().upper()
    prenom = input("Prénom : ").strip().capitalize()

    # Nombre de matières
    while True:
        try:
            nb_matieres = int(input("Nombre de matières : "))
            if nb_matieres > 0:
                break
            print("Doit être supérieur à 0")
        except ValueError:
            print("Entrez un nombre valide")

    # Saisie des notes
    notes = {}
    for i in range(nb_matieres):
        print("\nMatière", i + 1, "/",nb_matieres)
        matiere = input("  Nom : ").strip()

        while True:
            try:
                note = float(input("  Note /20 : "))
                if 0 <= note <= 20:
                    notes[matiere] = note
                    break
                print("  Note entre 0 et 20")
            except ValueError:
                print("  Entrez un nombre")

    return {
        'nom': nom,
        'prenom': prenom,
        'notes': notes
    }


def saisir_tous_etudiants():

    print("\n")
    print("SAISIE DES ÉTUDIANTS".center(60))


    while True:
        try:
            nb = int(input("\nCombien d'étudiants ? "))
            if nb > 0:
                break
            print("Doit être supérieur à 0")
        except ValueError:
            print("Entrez un nombre")

    etudiants = []
    for i in range(nb):
        print("\n>>> ÉTUDIANT",i + 1, "/" ,nb)
        etudiant = saisir_etudiant()
        etudiant['id'] = i + 1
        etudiants.append(etudiant)
        print( etudiant['prenom'], etudiant['nom'], "ajouté")

    return etudiants
