Titre et nom du projet
Bouncing Balls — Démo Tkinter de balles rebondissantes

Description
Bouncing Balls est une petite application graphique en Python/Tkinter qui anime deux balles se déplaçant et rebondissant dans un canevas. Le script illustre la gestion des coordonnées, des vitesses, des collisions rectangulaires entre objets et le rendu en boucle principale. C’est un prototype pédagogique pour comprendre les bases de l’animation 2D en Tkinter.
Guide d’utilisation
- Le script ouvre une fenêtre contenant un canevas noir (400×300).
- Deux balles sont créées : une bleue et une rouge.
- Les balles se déplacent selon des vitesses initiales (dx, dy pour la bleue ; dc, dv pour la rouge).
- Les rebonds sur les bords du canevas sont gérés par inversion des composantes de vitesse.
- Une fonction collision() détecte la collision rectangle-rectangle entre les deux balles et échange leurs vitesses en cas de contact.

Structure du code et fonctions clés
- Initialisation
- Création de la fenêtre fenetre = Tk() et du Canvas.
- Variables globales pour positions (x0,y0,x1,y1 et x3,y3,x4,y4) et vitesses (dx, dy, dc, dv).
- Création des objets graphiques
- canevas.create_oval(..., tag='ballebleue') et canevas.create_oval(..., tag='ballerouge').
- Fonction collision
- Test AABB (axis-aligned bounding box) :
if not (x1 < x3 or x0 > x4 or y1 < y3 or y0 > y4):
    dx, dv = dv, dx
    dy, dc = dc, dy
- Échange les composantes de vitesse pour simuler un échange d’impulsion simple.
- Boucle principale
- Boucle while True qui :
- déplace chaque balle (canevas.move),
- appelle canevas.after(20) puis canevas.update() pour rafraîchir l’affichage,
- gère les rebonds sur les bords en inversant ou en modifiant les vitesses,
- met à jour les coordonnées logiques (x0 += dx, etc.),
- appelle collision().

Limitations et points à améliorer
- Boucle bloquante : la boucle while True bloque la gestion d’événements Tkinter standard. Il est préférable d’utiliser une fonction animate() rappelée via after pour conserver la réactivité.
- Variables globales : de nombreuses variables globales rendent le code difficile à maintenir ; encapsuler dans une classe Ball et une classe App améliorerait la lisibilité.
- Physique simpliste : l’échange de vitesses est très basique (échange direct des composantes) et ne respecte pas la conservation d’énergie/momentum pour masses différentes.
- Rebonds extrêmes : certaines valeurs de vitesse utilisées pour les rebonds (dx = -22, dy = 33, etc.) sont arbitraires et provoquent des sauts visuels. Utiliser des inversions simples (dx = -dx) produit un comportement plus naturel.
- Détection de collision : la détection AABB est correcte pour des ovals alignés, mais pour une physique plus précise il faudrait utiliser une détection cercle-cercle et résoudre la collision en fonction des vecteurs normaux.
- Pas d’arrêt propre : la boucle infinie empêche une fermeture propre si d’autres événements doivent être gérés.
expérience perso
- première fois que je fais du mouvement dans tkinter programme remplie de bug mais bon début 