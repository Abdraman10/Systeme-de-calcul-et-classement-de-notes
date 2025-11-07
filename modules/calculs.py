"""
Calcul des moyennes et mentions
"""


def calculer_moyenne(notes):


    total = sum(notes.values())
    moyenne = total / len(notes)
    return round(moyenne, 2)


def determiner_mention(moyenne):

    if moyenne >= 18:
        return "Excellent"
    elif moyenne >= 16:
        return "Très Bien"
    elif moyenne >= 14:
        return "Bien"
    elif moyenne >= 12:
        return "Assez Bien"
    elif moyenne >= 10:
        return "Passable"
    else:
        return "Insuffisant"


def traiter_tous_etudiants(etudiants):

    # Calcule moyenne et mention pour tous les étudiants

    print("\n")
    print("CALCUL DES MOYENNES ET MENTIONS".center(60))


    for etudiant in etudiants:
        etudiant['moyenne'] = calculer_moyenne(etudiant['notes'])
        etudiant['mention'] = determiner_mention(etudiant['moyenne'])

        print(etudiant['prenom'], etudiant['nom'], ":",
              etudiant['moyenne'], "/20 -", etudiant['mention'])

    return etudiants
