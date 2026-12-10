MINI PROJET : REALISER UN GESTIONNAIRE DE DEPENSE SANS INTERFACE GRAPHIQUE

## Ce que le programme doit faire :
- Afficher un menu, ajouter une dépense, lister les dépenses, voir le total, quitter
- Une dépense à un libellé, un montant et une catégorie (ex :  course)
- Afficher le total général et le total par catégorie
- Ne pas planter en fonction de si l'utilisateur tape un string plutôt qu'un int 
- Bonus : Sauvegarder les dépenses dans un fichier pour les retrouver au prochain lancement

## Structure de données : 
- Un dictionnaire :
    - Clé : un identitifiant unique, calculé avec la taille du dictionnaire + 1
    - Valeur : un tuple (libellé, montant, catégorie), car une dépense n'est pas modifée

## Étapes : 
1) Choisir la structure de données et créer 2 dépenses 'en dur' pour tester.
    - Normalement ce sera un dictionnaire pour permettre d'associer un libellé avec une dépense 
2) Afficher un menu dans lequel on peut avoir une vu global ce que l'ont peut faire :
    - Ajouter une dépense
    - Demander le total des dépenses
    - Rechercher une dépense
    - Voir l'historique des dépense
    - Quitter le géstionnaires

3) Créer chacun de ces sous menu :
    - 2.1) Ajouter une dépense devra créer un libellé, permettre de saisir un montant et de choisir une catégorie
    - 2.2) Demander le total devra donner accès à un sous menu permettant de demander si on souhaite le total général ou par catégorie
    - 2.3) Rechercher une dépense devra permettre grace soit au montant soit au libellé soit à une catégorie de retrouver une dépense
    - 2.4) Voir l'historique doit renvoyer la liste contenant toute les dépenses avec leurs catégorie, montant et libellé
    - 2.5) En appuyant sur la touche échap on devra pouvoir quitter notre géstionnaires