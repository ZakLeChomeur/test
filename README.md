# Bubble Game – Python / Tkinter

Zakaria Souidaray - Aglaé Thézénas

Projet de jeu interactif développé en Python avec la bibliothèque Tkinter.  
Le jeu repose sur la suppression de blocs de pions adjacents de même couleur afin de maximiser le score, avec gestion avancée de la grille, des blocs connectés et des règles de fin de partie.

## Objectif du jeu
Le but est de supprimer un maximum de pions en cliquant sur des blocs contenant au moins deux pions de même couleur.  
Des bonus de score sont attribués en fin de partie selon le nombre de pions restants.

## Principes algorithmiques
- Modélisation de la grille via une structure matricielle
- Détection de composantes connexes (blocs de même couleur)
- Calcul dynamique des scores et bonus
- Gestion de l’état du jeu (coups, annulations, fin de partie)

## Fonctionnalités
- Interface graphique interactive (Tkinter)
- Suppression conditionnelle des blocs
- Calcul du score en temps réel
- Bonus de fin de partie
- Fonction **Undo / Multi-Undo**
- Bouton **Aide** avec rappel des règles
- Nouvelle partie et réinitialisation complète
- Choix personnalisé des couleurs (codes HTML)

## Structure du programme
- `Grille` : gestion de la matrice de jeu
- `Blocs` : identification et taille des blocs connectés
- `PlateauBubblet` : logique principale du jeu (scores, règles, état)
- Fonctions graphiques : affichage, interaction souris, boutons
  


