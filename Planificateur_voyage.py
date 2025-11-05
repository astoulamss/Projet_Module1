print("Bienvenue sur le planificateur de budget carburant !")

# Phase 1: Détails du voyage
while True:
    distance_km_str = input("Entrez la distance totale (aller-retour) en km : ")
    try:
        distance_km = float(distance_km_str)
        if distance_km > 0:
            break
        else:
            print("La distance doit être un nombre positif. Réessayez.")
    except ValueError:
        print("Entrée invalide. Veuillez entrer un nombre (ex: 500.5).")

while True:
    consommation_str = input("Entrez la consommation de la voiture (litres pour 100 km) : ")
    try:
        consommation_litres_au_100 = float(consommation_str)
        if consommation_litres_au_100 > 0:
            break
        else:
            print("La consommation doit être un nombre positif. Réessayez.")
    except ValueError:
        print("Entrée invalide. Veuillez entrer un nombre .")

while True:
    prix_litre_str = input("Entrez le prix actuel d'un litre de carburant en (€)  : ")
    try:
        prix_litre = float(prix_litre_str)
        if prix_litre > 0:
            break  #
        else:
            print("Le prix doit être un nombre positif. Réessayez.")
    except ValueError:
        print("Entrée invalide. Veuillez entrer un nombre.")


# Phase 2 : Calcul de la consommation et du coût

litres_necessaires = (distance_km / 100) * consommation_litres_au_100
litres_necessaires_arrondi = round(litres_necessaires, 2)
cout_total = litres_necessaires * prix_litre
cout_total_arrondi = round(cout_total, 2)

# --- Phase 3 : Présentation du rapport de budget carburant ---
print("\n\n--- BUDGET CARBURANT ESTIMÉ ---")

print(f"Distance totale du voyage : {distance_km:.1f} km")
print(f"Le coût estimé du carburant pour ce voyage sera de {cout_total_arrondi:.2f} €")
print(f"Litres de carburant nécessaires : {litres_necessaires_arrondi:.2f} L")