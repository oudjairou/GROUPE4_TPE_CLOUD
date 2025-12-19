from datetime import datetime  # Importation pour valider la date réelle

def convertir_date(date_texte):
    try:
        # Tente de transformer le texte en objet date selon le format AAAA-MM-JJ
        # Si la date n'est pas valide (ex: 2023-02-30), cela générera une erreur
        date_objet = datetime.strptime(date_texte, "%Y-%m-%d")
        
        # Transforme l'objet date en nouveau texte sous le format JJ/MM/AAAA
        nouvelle_date = date_objet.strftime("%d/%m/%Y")
        
        # Retourne le résultat final
        return nouvelle_date
        
    except ValueError:
        # Si une erreur survient (format incorrect ou date inexistante)
        return "Erreur : La date fournie est invalide."

# --- Test de la fonction ---
entree = "2025-12-18"
resultat = convertir_date(entree)
print(f"Original : {entree} -> Converti : {resultat}") 