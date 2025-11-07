

def afficher_classement(etudiants):

# Affiche le classement dans un tableau

    print("\n")
    print("CLASSEMENT GÉNÉRAL".center(70))

    print(f"{'Rang':<6} {'Nom':<15} {'Prénom':<15} {'Moyenne':<10} {'Mention':<15}")


    for e in etudiants:
        print(f"{e['rang']:<6} {e['nom']:<15} {e['prenom']:<15} "
              f"{e['moyenne']:<10.2f} {e['mention']:<15}")



def afficher_details_etudiant(etudiant):

# Affiche les détails d'un étudiant


    print("\n")
    print(f"DÉTAILS : {etudiant['prenom']} {etudiant['nom']}")
    print("-" * 60)
    print(f"ID       : {etudiant['id']}")
    print(f"Rang     : {etudiant['rang']}")
    print(f"Moyenne  : {etudiant['moyenne']}/20")
    print(f"Mention  : {etudiant['mention']}")
    print("\nNotes :")

    for matiere, note in etudiant['notes'].items():
        print(f"  • {matiere:<20} : {note}/20")

    print("-" * 60)


def afficher_statistiques(etudiants):

# Affiche les statistiques du groupe


    moyennes = [e['moyenne'] for e in etudiants]

    print("\n")
    print("STATISTIQUES DU GROUPE".center(60))
    print("=" * 60)
    print(f"Nombre d'étudiants    : {len(etudiants)}")
    print(f"Moyenne générale      : {sum(moyennes) / len(moyennes):.2f}/20")
    print(f"Meilleure moyenne     : {max(moyennes):.2f}/20")
    print(f"Moins bonne moyenne   : {min(moyennes):.2f}/20")
    print("=" * 60)

