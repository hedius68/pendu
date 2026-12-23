"""Jeu du pendu à jouer dans le terminal."""

import random
import unicodedata

MOTS = {
    "Animaux": ["éléphant", "girafe", "hérisson", "kangourou", "écureuil",
                "crocodile", "papillon", "dauphin", "pingouin", "renard"],
    "Fruits et légumes": ["framboise", "ananas", "aubergine", "courgette", "pêche",
                          "mirabelle", "citrouille", "artichaut", "cerise", "poireau"],
    "Pays": ["belgique", "brésil", "portugal", "égypte", "japon",
             "canada", "norvège", "mexique", "islande", "sénégal"],
    "Informatique": ["clavier", "ordinateur", "algorithme", "variable", "fonction",
                     "réseau", "logiciel", "mémoire", "serveur", "processeur"],
}

POTENCE = [
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
]

ERREURS_MAX = len(POTENCE) - 1


def sans_accent(texte):
    """Retire les accents : 'é' devient 'e', 'ç' devient 'c'."""
    decompose = unicodedata.normalize("NFD", texte)
    return "".join(c for c in decompose if not unicodedata.combining(c))


def afficher_mot(mot, trouvees):
    return " ".join(c.upper() if sans_accent(c) in trouvees else "_" for c in mot)


def demander_proposition(essayees):
    """Redemande jusqu'à obtenir une lettre nouvelle ou un mot entier."""
    while True:
        saisie = sans_accent(input("Une lettre (ou le mot entier) : ").strip().lower())
        if not saisie.isalpha():
            print("Tapez uniquement des lettres.")
        elif saisie in essayees:
            print("Vous avez déjà proposé cela.")
        else:
            return saisie


def jouer_une_partie():
    """Joue une partie et renvoie True si elle est gagnée."""
    categorie = random.choice(list(MOTS))
    mot = random.choice(MOTS[categorie])
    lettres_du_mot = set(sans_accent(mot))
    trouvees = set()
    essayees = set()
    erreurs = 0

    while erreurs < ERREURS_MAX and not lettres_du_mot <= trouvees:
        print(POTENCE[erreurs])
        print(f"\nCatégorie : {categorie}")
        print(f"Mot : {afficher_mot(mot, trouvees)}")
        print(f"Essais restants : {ERREURS_MAX - erreurs}")
        if essayees:
            print(f"Déjà proposé : {', '.join(sorted(essayees)).upper()}")

        proposition = demander_proposition(essayees)
        essayees.add(proposition)

        if len(proposition) > 1:
            if proposition == sans_accent(mot):
                trouvees |= lettres_du_mot
            else:
                print("Ce n'est pas le bon mot !")
                erreurs += 1
        elif proposition in lettres_du_mot:
            print("Bien joué !")
            trouvees.add(proposition)
        else:
            print("Raté !")
            erreurs += 1

    gagne = lettres_du_mot <= trouvees
    if gagne:
        print(f"\nBravo ! Le mot était bien {mot.upper()}.")
    else:
        print(POTENCE[erreurs])
        print(f"\nPendu ! Le mot était {mot.upper()}.")
    return gagne


def main():
    print("=== JEU DU PENDU ===")
    victoires = parties = 0
    try:
        while True:
            victoires += jouer_une_partie()
            parties += 1
            print(f"Score : {victoires} victoire(s) sur {parties} partie(s).")
            if input("\nRejouer ? (o/n) : ").strip().lower() != "o":
                break
    except (KeyboardInterrupt, EOFError):
        print()
    print("À bientôt !")


if __name__ == "__main__":
    main()
