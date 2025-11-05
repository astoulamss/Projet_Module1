def get_int(prompt):
    while True:
        s = input(prompt).strip()
        if s == "":
            print("Entrée vide. Veuillez entrer un entier (ex : 5).")
            continue
        try:
            value = int(s)
            return s, value
        except ValueError:
            print("Entrée invalide. Veuillez entrer un entier (ex : 3).")

def parse_yes_no(prompt):
    while True:
        s = input(prompt).strip()
        if s == "":
            print("Entrée vide. Répondez par 'oui' ou 'non'.")
            continue
        low = s.lower()
        if low in ("oui", "o", "yes", "y"):
            return s, True
        if low in ("non", "n", "no"):
            return s, False
        print("Réponse non reconnue. Veuillez répondre par 'oui' ou 'non'.")

def main():
    # Phase 1 : Collecte des performances du joueur
    base_score = 1000
    coins_collected_str, coins_collected = get_int("Nombre de pièces collectées : ")
    if coins_collected < 0:
        print("Le nombre de pièces ne peut pas être négatif.")
        return
    no_damage_answer_str, no_damage_bonus = parse_yes_no(
        "Avez-vous terminé le niveau sans subir de dégâts ? (oui/non) : "
    )

    # Phase 2 : Calcul du score final avec bonus
    coin_bonus = coins_collected * 50
    damage_multiplier = 2 if no_damage_bonus else 1
    final_score = (base_score + coin_bonus) * damage_multiplier

    # ---------- Phase 3 : Affichage de l'écran des résultats ----------
    print("\n*** NIVEAU TERMINÉ ! ***\n")
    # Détails du calcul pour la transparence
    print(f"Score de base                : {base_score}")
    print(f"Bonus (pièces x50)           : +{coin_bonus}  (pièces collectées : {coins_collected})")
    print(f"Multiplicateur (sans dégâts) : x{damage_multiplier}  (réponse : '{no_damage_answer_str}')")
    print("\n----------------------------")
    print(f"SCORE FINAL : {final_score}")
    print("----------------------------")

if __name__ == "__main__":
    main()