# Gestion des fichiers (JSON et CSV)


import json


def sauvegarder_json(etudiants, nom_fichier):

# Sauvegarde les données en JSON

    try:
        with open(nom_fichier, 'w', encoding='utf-8') as f:
            json.dump(etudiants, f, indent=2, ensure_ascii=False)
        print(" Sauvegardé dans", nom_fichier)
    except Exception as e:
        print("Erreur :",e)


def exporter_csv(etudiants, nom_fichier):

# Exporte le classement en CSV


    try:
        with open(nom_fichier, 'w', encoding='utf-8') as f:
            f.write("Rang;Nom;Prénom;Moyenne;Mention\n")

            for e in etudiants:
                f.write(f"{e['rang']};{e['nom']};{e['prenom']};"
                        f"{e['moyenne']};{e['mention']}\n")

        print("Exporté dans", nom_fichier)
    except Exception as e:
        print(f"✗ Erreur :", e)
