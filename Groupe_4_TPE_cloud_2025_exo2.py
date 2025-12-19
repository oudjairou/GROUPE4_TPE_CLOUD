# D�finition de la fonction qui d�tecte les doublons
def detecter_doublons(liste):
    
    # Liste vide pour stocker les doublons trouv�s
    doublons = []
    
    # Parcours de la liste avec l'indice i
    for i in range(len(liste)):
        
        # Parcours de la liste � partir de l'�l�ment suivant
        for j in range(i + 1, len(liste)):
            
            # V�rification si deux �l�ments sont identiques
            if liste[i] == liste[j]:
                
                # V�rifier que l'�l�ment n'est pas d�j� dans la liste des doublons
                if liste[i] not in doublons:
                    
                    # Ajout de l'�l�ment � la liste des doublons
                    doublons.append(liste[i])
    
    # Retour de la liste des doublons
    return doublons


# Exemple d'utilisation
liste = [1, 2, 3, 2, 4, 5, 1]
print(detecter_doublons(liste))