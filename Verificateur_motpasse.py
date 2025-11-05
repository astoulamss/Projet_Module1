def has_digit_in_string(s):
    for ch in s:
        if ch.isdigit():
            return True
    return False

def main():
    # Phase 1 : Saisie et analyse du mot de passe
    password = input("Veuillez saisir un mot de passe : ").strip()
    password_length = len(password)
    has_digit = has_digit_in_string(password)

    #  Phase 2 : Application des règles de validation
    is_long_enough = password_length >= 8
    is_strong = is_long_enough and has_digit

    # Phase 3 : Affichage du rapport de sécurité
    print("\n--- RAPPORT DE FORCE DU MOT DE PASSE ---")
    print(f"Longueur du mot de passe : {password_length} caractères")
    print("Longueur d'au moins 8 caractères : " + ("✅" if is_long_enough else "❌"))
    print("Contient au moins un chiffre       : " + ("✅" if has_digit else "❌"))

    # Verdict final
    if is_strong:
        print("\nConclusion : Votre mot de passe est considéré comme fort !")
    else:
        print("\nConclusion : Votre mot de passe peut être amélioré.")

if __name__ == "__main__":
    main()