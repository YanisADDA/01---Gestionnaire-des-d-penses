depenses= {    #Dictionnaire du géstionnaires des dépenses
    1: ("Carrfour Market", 4,"Nourriture"),  #Dépense en dur avec un libellé, un montant et une catégorie
    2: ("Ikea", 60, "Meubles")
}

for depense in depenses.values(): #Ici on utilise la méthode values() qui retourne les valeurs d'un dictionnaire
    print(depense)    