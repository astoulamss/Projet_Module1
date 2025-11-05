def get_float(prompt):
    while True:
        s = input(prompt).strip()
        s_normalized = s.replace(',', '.')
        try:
            value = float(s_normalized)
            return s, value
        except ValueError:
            print("Entrée invalide. Veuillez entrer un nombre (ex : 250 ou 250,5).")

def get_int(prompt):
    while True:
        s = input(prompt).strip()
        if s == "":
            print("Entrée vide. Veuillez entrer un entier (ex : 4).")
            continue
        try:
            value = int(s)
            return s, value
        except ValueError:
            print("Entrée invalide. Veuillez entrer un entier (ex : 4).")

def main():
    # Phase 1 : Saisie des détails de la recette
    original_amount_str, original_amount = get_float(
        "Quantité originale de l'ingrédient (ex : 250) : "
    )
    unit = input("Unité (ex : g, ml) — laisser vide si aucune : ").strip()
    original_servings_str, original_servings = get_int(
        "Pour combien de personnes la recette originale est-elle prévue ? : "
    )
    desired_servings_str, desired_servings = get_int(
        "Pour combien de personnes souhaitez-vous cuisiner ? : "
    )

    if original_servings <= 0:
        print("Erreur : le nombre de portions original doit être supérieur à 0.")
        return
    if desired_servings <= 0:
        print("Erreur : le nombre de portions désiré doit être supérieur à 0.")
        return
    if original_amount < 0:
        print("Erreur : la quantité originale ne peut pas être négative.")
        return

    # Phase 2 : Calcul de la nouvelle quantité
    scaling_factor = desired_servings / original_servings
    new_amount = original_amount * scaling_factor
    new_amount = round(new_amount, 1)

    # Phase 3 : Affichage de la recette ajustée
    print("\n--- RECETTE AJUSTÉE ---")
    print(f"La recette originale est pour {original_servings} personnes.")
    if unit:
        print(f"Quantité originale : {original_amount:.1f} {unit} (entrée : '{original_amount_str}')")
    else:
        print(f"Quantité originale : {original_amount:.1f} (entrée : '{original_amount_str}')")
    if unit:
        print(f"Pour cuisiner pour {desired_servings} personnes, vous aurez besoin de {new_amount:.1f} {unit}.")
    else:
        print(f"Pour cuisiner pour {desired_servings} personnes, vous aurez besoin de {new_amount:.1f} unités de votre ingrédient.")


    print(f"(Facteur d'ajustement appliqué : {scaling_factor:.3f})")


if __name__ == "__main__":
    main()