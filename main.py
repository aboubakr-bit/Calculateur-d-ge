Janvier = 31
Février = 28
Mars = 31
Avril = 30
Mai = 31
Juin = 30
Juillet = 31
Août = 31
Septembre = 30
Octobre = 31
Novembre = 30
Décembre = 31
mois = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
Date_du_jour = [7, 7, 2026]
entree_actuelle = input("Veuillez saisir la date du jour (jour, mois, année) séparée par un espace: ")
entree_naiss = input("Entrez la date de naissance (Jour Mois Année) séparée par des espaces (Ex: 26 12 2009): ")
Date_du_jour = [int(x) for x in entree_actuelle.split()]
date_de_naissance = [int(x) for x in entree_naiss.split()]
jour_actuel = Date_du_jour[0]
mois_actuel = Date_du_jour[1]
annee_actuelle = Date_du_jour[2]
jour_naiss = date_de_naissance[0]
mois_naiss = date_de_naissance[1]
annee_naiss = date_de_naissance[2]
if jour_actuel < jour_naiss:
    num_mois_precedent = mois_actuel - 1 if mois_actuel > 1 else 12
    nom_mois_precedent = mois[num_mois_precedent]
    jours_a_ajouter = globals()[nom_mois_precedent]
    jour_actuel = jour_actuel + jours_a_ajouter
    mois_actuel = mois_actuel - 1
if mois_actuel < mois_naiss:
    mois_actuel = mois_actuel + 12
    annee_actuelle = annee_actuelle - 1
jours_finaux = jour_actuel - jour_naiss
mois_finaux = mois_actuel - mois_naiss
annees_finales = annee_actuelle - annee_naiss
print("\n--- Résultat ---")
print(f"L'âge exact est : {annees_finales} ans, {mois_finaux} mois, et {jours_finaux - 1} jours.")
