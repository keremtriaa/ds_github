import json

FICHIER_JSON = "taches.json"
taches = []
compteur_id = 1


def sauvegarder_taches():
    with open(FICHIER_JSON, "w", encoding="utf-8") as f:
        json.dump(
            {
                "compteur_id": compteur_id,
                "taches": taches,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )


def charger_taches():
    global taches, compteur_id
    try:
        with open(FICHIER_JSON, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            taches = data.get("taches", [])
            max_id = max((t.get("id", 0) for t in taches if isinstance(t, dict)), default=0)
            compteur_id = max(data.get("compteur_id", 1), max_id + 1)
        elif isinstance(data, list):
            taches = data
            max_id = max((t.get("id", 0) for t in taches if isinstance(t, dict)), default=0)
            compteur_id = max_id + 1
        else:
            taches = []
            compteur_id = 1
    except (FileNotFoundError, json.JSONDecodeError):
        taches = []
        compteur_id = 1


def saisir_entier(prompt):
    while True:
        try:
            valeur = int(input(prompt))
            return valeur
        except:
            print("Erreur : Veuillez saisir un nombre entier valide.")


def trouver_tache_par_id(id_cible):
    for t in taches:
        if t.get("id") == id_cible:
            return t
    return None


def ajouter_tache():
    global compteur_id
    print("\n--- AJOUT D'UNE TÂCHE ---")

    titre = input("Titre de la tâche : ").strip()
    while not titre:
        print("Erreur : Le titre ne peut pas être vide.")
        titre = input("Titre de la tâche : ").strip()

    description = input("Description de la tâche : ").strip()

    print("Priorité : 1. Basse | 2. Moyenne | 3. Haute")
    choix_prio = saisir_entier("Choisissez la priorité (1-3) : ")
    priorites = {1: "Basse", 2: "Moyenne", 3: "Haute"}
    priorite = priorites.get(choix_prio, "Moyenne")

    tache = {
        "id": compteur_id,
        "titre": titre,
        "description": description,
        "priorite": priorite,
        "statut": "En cours",
    }

    taches.append(tache)
    compteur_id += 1
    sauvegarder_taches()
    print(f"Succès : Tâche '{titre}' ajoutée (ID : {tache['id']}).")


def rechercher_tache():
    print("\n--- RECHERCHE DE TÂCHE ---")
    if not taches:
        print("La liste des tâches est vide.")
    else:
        mot_cle = input("Entrez le mot-clé à rechercher : ").strip().lower()

        resultats = []
        for t in taches:
            if mot_cle in t['titre'].lower() or mot_cle in t['description'].lower():
                resultats.append(t)

        if resultats:
            print(f"\nRésultats pour '{mot_cle}' :")
            for t in resultats:
                print(
                    f"ID : {t['id']} | Titre : {t['titre']} | "
                    f"Statut : {t['statut']} | Priorité : {t['priorite']}"
                )
        else:
            print("Aucune tâche ne correspond à la recherche.")


def afficher_taches():
    print("\n--- LISTE DES TÂCHES ---")
    if not taches:
        print("Aucune tâche à afficher.")
        return False
    for t in taches:
        print(
            f"ID : {t['id']} | Titre : {t['titre']} | "
            f"Priorité : {t['priorite']} | Statut : {t['statut']}"
        )
        if t['description']:
            print(f"Description : {t['description']}")
        print("-" * 40)
    return True


def modifier_tache():
    print("\n--- MODIFICATION D'UNE TÂCHE ---")
    if not taches:
        print("Aucune tâche à modifier.")
        return

    afficher_taches()
    id_cible = saisir_entier("Entrez l'ID de la tâche à modifier : ")
    tache_trouvee = trouver_tache_par_id(id_cible)

    if tache_trouvee is None:
        print(f"Erreur : Aucune tâche trouvée avec l'ID {id_cible}.")
        return

    nouveau_titre = input(f"Nouveau titre (actuel : '{tache_trouvee['titre']}', Entrée pour garder) : ").strip()
    if nouveau_titre:
        tache_trouvee["titre"] = nouveau_titre

    nouvelle_desc = input(f"Nouvelle description (actuelle : '{tache_trouvee['description']}', Entrée pour garder) : ").strip()
    if nouvelle_desc:
        tache_trouvee["description"] = nouvelle_desc

    changer_prio = input("Voulez-vous modifier la priorité ? (o/n) : ").strip().lower()
    if changer_prio in ("o", "oui"):
        print("Priorité : 1. Basse | 2. Moyenne | 3. Haute")
        choix_prio = saisir_entier("Choisissez la priorité (1-3) : ")
        priorites = {1: "Basse", 2: "Moyenne", 3: "Haute"}
        tache_trouvee["priorite"] = priorites.get(choix_prio, tache_trouvee["priorite"])

    sauvegarder_taches()
    print(f"Succès : Tâche (ID : {tache_trouvee['id']}) mise à jour.")


def supprimer_tache():
    print("\n--- SUPPRESSION D'UNE TÂCHE ---")
    if not afficher_taches():
        return

    id_cible = saisir_entier("Entrez l'ID de la tâche à supprimer : ")
    tache = trouver_tache_par_id(id_cible)
    if tache is None:
        print(f"Erreur : Aucune tâche trouvée avec l'ID {id_cible}.")
        return

    confirmation = input(f"Confirmer la suppression de « {tache['titre']} » (o/n) ? ").strip().lower()
    if confirmation in ("o", "oui"):
        taches.remove(tache)
        sauvegarder_taches()
        print("Succès : Tâche supprimée.")
    else:
        print("Suppression annulée.")


def marquer_terminee():
    print("\n--- MARQUER UNE TÂCHE COMME TERMINÉE ---")
    if not afficher_taches():
        return

    id_cible = saisir_entier("Entrez l'ID de la tâche terminée : ")
    tache = trouver_tache_par_id(id_cible)
    if tache is None:
        print(f"Erreur : Aucune tâche trouvée avec l'ID {id_cible}.")
        return

    if tache.get("statut") == "Terminée":
        print("Information : Cette tâche est déjà marquée comme terminée.")
        return

    tache["statut"] = "Terminée"
    sauvegarder_taches()
    print(f"Succès : Tâche '{tache['titre']}' marquée comme terminée.")


def afficher_menu():
    print("\n==================================")
    print("      GESTIONNAIRE DE TÂCHES      ")
    print("==================================")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("0. Quitter")
    print("==================================")


def main():
    charger_taches()
    choix = -1

    while choix != 0:
        afficher_menu()
        choix = saisir_entier("Choisissez une option : ")

        if choix == 1:
            ajouter_tache()
        elif choix == 2:
            afficher_taches()
        elif choix == 3:
            rechercher_tache()
        elif choix == 4:
            modifier_tache()
        elif choix == 5:
            supprimer_tache()
        elif choix == 6:
            marquer_terminee()
        elif choix == 0:
            sauvegarder_taches()
            print("\nAu revoir !")
        else:
            print("Erreur : Option invalide. Veuillez réessayer.")


if __name__ == "__main__":
    main()