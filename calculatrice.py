# Importation des modules nécessaires
import tkinter as tk  # Pour l'interface graphique
from tkinter import font as tkfont  # Pour la gestion des polices


class Calculatrice(tk.Tk):
    def __init__(self):
        """
        Initialisation de la fenêtre principale et des variables
        """
        super().__init__()  # Initialise la classe parente Tk

        # Configuration de la fenêtre
        self.title("Calculatrice")  # Titre de la fenêtre
        self.geometry("300x400")  # Dimensions (largeur x hauteur)
        self.resizable(False, False)  # Empêche le redimensionnement

        # Configuration de la police par défaut
        default_font = tkfont.nametofont("TkDefaultFont")
        default_font.configure(size=12)  # Taille de police par défaut

        # Variables de classe
        self.expression = ""  # Stocke l'expression en cours de saisie
        self.result_var = tk.StringVar()  # Variable spéciale pour l'affichage

        # Création des widgets (éléments d'interface)
        self._creer_widgets()

    def _creer_widgets(self):
        """
        Méthode qui crée tous les éléments de l'interface utilisateur
        """
        # --- Zone d'affichage (display) ---
        display_frame = tk.Frame(self, height=100)  # Cadre pour l'affichage
        display_frame.pack(fill=tk.X, padx=10, pady=10)  # Placement avec marges

        # Label pour afficher les résultats
        result_label = tk.Label(
            display_frame,
            textvariable=self.result_var,  # Lie au StringVar
            anchor=tk.E,  # Alignement à droite
            bg="#f0f0f0",  # Couleur de fond gris clair
            font=("Arial", 20),  # Police plus grande
            relief=tk.SUNKEN,  # Effet 3D enfoncé
            padx=10  # Marge interne horizontale
        )
        result_label.pack(fill=tk.BOTH, expand=True)  # Remplit tout l'espace

        # --- Zone des boutons ---
        button_frame = tk.Frame(self)  # Cadre pour les boutons
        button_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        # Liste des boutons dans l'ordre d'apparition
        buttons = [
            '7', '8', '9', '/',  # Ligne 1
            '4', '5', '6', '*',  # Ligne 2
            '1', '2', '3', '-',  # Ligne 3
            'C', '0', '=', '+'  # Ligne 4
        ]

        # Création des boutons dans une grille 4x4
        for i, text in enumerate(buttons):
            # Crée un bouton avec le texte correspondant
            btn = tk.Button(
                button_frame,
                text=text,
                font=("Arial", 14),  # Police des boutons
                command=lambda t=text: self._on_button_click(t)  # Action au clic
            )
            # Positionnement dans la grille
            btn.grid(
                row=i // 4,  # Numéro de ligne (division entière)
                column=i % 4,  # Numéro de colonne (reste de division)
                sticky=tk.NSEW,  # Étire le bouton dans toutes les directions
                padx=5, pady=5,  # Marges externes
                ipadx=10, ipady=10  # Marges internes
            )
            # Configure chaque colonne pour qu'elle s'étire également
            button_frame.grid_columnconfigure(i % 4, weight=1)

        # Configure chaque ligne pour qu'elle s'étire également
        for i in range(4):
            button_frame.grid_rowconfigure(i, weight=1)

    def _on_button_click(self, text):
        """
        Gère les clics sur les boutons
        Paramètre: text (str) - le texte du bouton cliqué
        """
        if text == "C":  # Bouton Clear
            self.expression = ""  # Réinitialise l'expression
            self.result_var.set("")  # Efface l'affichage
        elif text == "=":  # Bouton égal
            try:
                # eval() calcule le résultat de l'expression
                result = str(eval(self.expression))
                self.result_var.set(result)  # Affiche le résultat
                self.expression = result  # Stocke le résultat pour continuer
            except:
                # En cas d'erreur (division par 0, etc.)
                self.result_var.set("Erreur")
                self.expression = ""
        else:  # Bouton chiffre ou opérateur
            self.expression += str(text)  # Ajoute à l'expression
            self.result_var.set(self.expression)  # Met à jour l'affichage


if __name__ == "__main__":
    # Point d'entrée du programme
    app = Calculatrice()  # Crée une instance de la calculatrice
    app.mainloop()  # Lance la boucle principale de l'interface