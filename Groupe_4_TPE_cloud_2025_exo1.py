# Définition de la fonction qui prend une liste de nombres en paramètre
def nombres_palindromes(liste_nombres):
    
    # Création d'une liste vide pour stocker les nombres palindromes
    palindromes = []
    
    # Parcours de chaque nombre dans la liste donnée
    for nombre in liste_nombres:
        
        # Conversion du nombre en chaîne de caractères
        nombre_str = str(nombre)
        
        # Inversion de la chaîne de caractères
        inverse = nombre_str[::-1]
        
        # Vérification si le nombre est identique à son inverse
        if nombre_str == inverse:
            
            # Ajout du nombre à la liste des palindromes
            palindromes.append(nombre)
            
    
    # Retour de la liste des nombres palindromes
    return palindromes

# Exemple d'utilisation
liste = [121, 345, 44, 12321, 89]
print(nombres_palindromes(liste))


