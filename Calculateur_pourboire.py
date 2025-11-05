print("--Bienvenue sur le calculateur de pourboire --!")

# --- Phase 1 : Collecte des informations ---
while True:
    facture_total_str = input("Quel est le montant total de la facture ? €")
    try:
        facture_total = float(facture_total_str)
        if facture_total <= 0:
            print("Le montant doit être un nombre positif. Réessayez.")
        else:
            break  # Sortie de boucle si c'est un float positif
    except ValueError:
        print("Entrée invalide. Veuillez entrer un nombre (ex: 75.50).")

while True:
    pourcentage_pourboire_str = input("Quel pourcentage de pourboire souhaitez-vous laisser ? (ex: 15, 18, 20) ")
    try:
        pourcentage_pourboire = int(pourcentage_pourboire_str)
        if pourcentage_pourboire < 0:
            print("Le pourcentage ne peut pas être négatif. Entrez 0 si vous ne souhaitez pas laisser de pourboire.")
        else:
            break  # Sortie de boucle si c'est un int >= 0
    except ValueError:
        print("Entrée invalide. Veuillez entrer un nombre entier (ex: 15).")

while True:
    nb_personnes_str = input("Combien de personnes partagent la note ? ")
    try:
        nb_personnes = int(nb_personnes_str)
        if nb_personnes <= 0:
            print("Il doit y avoir au moins 1 personne. Réessayez.")
        else:
            break  # Sortie de boucle si c'est un int > 0
    except ValueError:
        print("Entrée invalide. Veuillez entrer un nombre entier (ex: 4).")

# Phase 2 : Calcul du total et de la part de chacun
montant_pourboire = facture_total * (pourcentage_pourboire / 100)
total_avec_pourboire = facture_total + montant_pourboire
part_par_personne = total_avec_pourboire / nb_personnes
part_finale_par_personne = round(part_par_personne, 2)

# Phase 3 : Affichage du résumé de paiement
print("\n--- RÉSUMÉ DU PAIEMENT ---")
print(f"Montant total (facture + pourboire) : {total_avec_pourboire:.2f} €")
print(f"Chaque personne doit payer : {part_finale_par_personne:.2f} €")
print(f"\nBasé sur une facture de {facture_total:.2f} € avec un pourboire de {pourcentage_pourboire}% partagé entre {nb_personnes} personnes.")