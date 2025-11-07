
# Programme principal du Système de gestion des notes


from modules.saisie import saisir_tous_etudiants
from modules.calculs import traiter_tous_etudiants
from modules.classement import classer_etudiants
from modules.affichage import (afficher_classement,
                               afficher_details_etudiant,
                               afficher_statistiques)
from modules.fichiers import sauvegarder_json, exporter_csv


def afficher_menu():
    """Affiche le menu principal"""
    print("\n")
    print("MENU PRINCIPAL".center(60))

    print("  1. Saisir les étudiants")
    print("  2. Calculer moyennes et mentions")
    print("  3. Générer le classement")
    print("  4. Afficher le classement")
    print("  5. Afficher détails d'un étudiant")
    print("  6. Afficher statistiques")
    print("  7. Sauvegarder (JSON)")
    print("  8. Exporter (CSV)")
    print("  9. Quitter")



def main():
# Fonction principale

    etudiants = []

    print("\n")
    print("SYSTÈME DE GESTION DES NOTES".center(60))


    while True:
        afficher_menu()
        choix = input("\nChoix : ").strip()

        if choix == '1':
            etudiants = saisir_tous_etudiants()
            print(f"\n {len(etudiants)} étudiant(s) saisi(s)")

        elif choix == '2':
            if not etudiants:
                print("\n✗ Aucun étudiant. Faites l'option 1")
            else:
                etudiants = traiter_tous_etudiants(etudiants)

        elif choix == '3':
            if not etudiants:
                print("\n✗ Aucun étudiant saisi")
            elif 'moyenne' not in etudiants[0]:
                print("\n✗ Calculez d'abord les moyennes (option 2)")
            else:
                etudiants = classer_etudiants(etudiants)

        elif choix == '4':
            if not etudiants:
                print("\n✗ Aucun étudiant")
            elif 'rang' not in etudiants[0]:
                print("\n  Générez le classement (option 3)")
            else:
                afficher_classement(etudiants)

        elif choix == '5':
            if not etudiants or 'rang' not in etudiants[0]:
                print("\n✗ Générez d'abord le classement")
            else:
                try:
                    num = int(input(f"Numéro (1-{len(etudiants)}) : "))
                    if 1 <= num <= len(etudiants):
                        afficher_details_etudiant(etudiants[num - 1])
                    else:
                        print("✗ Numéro invalide")
                except ValueError:
                    print("✗ Entrez un nombre")

        elif choix == '6':
            if not etudiants or 'moyenne' not in etudiants[0]:
                print("\n✗ Calculez d'abord les moyennes")
            else:
                afficher_statistiques(etudiants)

        elif choix == '7':
            if not etudiants:
                print("\n✗ Aucune donnée à sauvegarder")
            else:
                nom = input("Nom du fichier (ex: data/resultats.json) : ")
                if not nom.endswith('.json'):
                    nom += '.json'
                sauvegarder_json(etudiants, nom)

        elif choix == '8':
            if not etudiants or 'rang' not in etudiants[0]:
                print("\n Générez d'abord le classement")
            else:
                nom = input("Nom du fichier (ex: data/classement.csv) : ")
                if not nom.endswith('.csv'):
                    nom += '.csv'
                exporter_csv(etudiants, nom)

        elif choix == '9':
            print("\n")
            print("Au revoir !".center(60))
            print("\n")
            break

        else:
            print("\n Choix invalide (1-9)")


if __name__ == "__main__":
    main()
