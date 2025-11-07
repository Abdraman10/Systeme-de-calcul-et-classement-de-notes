"""
Classement des étudiants
"""


def classer_etudiants(etudiants):

    # Trie les étudiants par moyenne et attribue les rangs
    print("\n")
    print("GÉNÉRATION DU CLASSEMENT".center(60))


    # Tri par moyenne décroissante
    etudiants_tries = sorted(etudiants,
                             key=lambda e: e['moyenne'],
                             reverse=False)

    # Attribution des rangs
    for rang, etudiant in enumerate(etudiants_tries, start=1):
        etudiant['rang'] = rang

    print("Classement généré")
    return etudiants_tries
