taches = []
compteur_id = 1


def saisir_entier(prompt):
    while True:
        try:
            valeur = int(input(prompt))
            return valeur
        except:
            print("Erreur : Veuillez saisir un nombre entier valide.")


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
        "statut": "En cours"
    }

    taches.append(tache)
    compteur_id += 1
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
                print(f"ID : {t['id']} | Titre : {t['titre']} | Statut : {t['statut']} | Priorité : {t['priorite']}")
        else:
            print("Aucune tâche ne correspond à la recherche.")


def afficher_taches():
    print("\n--- LISTE DES TÂCHES ---")
    if not taches:
        print("Aucune tâche à afficher.")
    else:
        for t in taches:
            print(f"ID : {t['id']} | Titre : {t['titre']} | Priorité : {t['priorite']} | Statut : {t['statut']}")
            if t['description']:
                print(f"Description : {t['description']}")
            print("-" * 40)


def modifier_tache():
    print("\n--- MODIFICATION D'UNE TÂCHE ---")
    if not taches:
        print("Aucune tâche à modifier.")
        return

    afficher_taches()
    id_cible = saisir_entier("Entrez l'ID de la tâche à modifier : ")

    tache_trouvee = None
    for t in taches:
        if t["id"] == id_cible:
            tache_trouvee = t
            break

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

    print(f"Succès : Tâche (ID : {tache_trouvee['id']}) mise à jour.")


def afficher_menu():
    print("\n==================================")
    print("      GESTIONNAIRE DE TÂCHES      ")
    print("==================================")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("0. Quitter")
    print("==================================")


def main():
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
        elif choix == 0:
            print("\nAu revoir !")
        else:
            print("Erreur : Option invalide. Veuillez réessayer.")


main()