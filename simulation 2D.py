from tkinter import *

# création fenêtre
fenetre = Tk()
fenetre.title("Deux balles en mouvement")

# création canevas
WIDTH, HEIGHT = 400, 300
canevas = Canvas(fenetre, width=WIDTH, height=HEIGHT, bg="black")
canevas.pack()

# positions initiales (x0,y0,x1,y1) pour la balle 1 (bleue)
b1_coords = (10, 50, 60, 100)
# positions initiales pour la balle 2 (rouge)
b2_coords = (210, 250, 260, 300)

# vitesses (vx, vy)
vx1, vy1 = 3, 4    # vitesse balle bleue
vx2, vy2 = -8, -6  # vitesse balle rouge

# création des balles (on récupère les ids)
balle_bleue = canevas.create_oval(*b1_coords, fill="blue", tag='ballebleue')
balle_rouge = canevas.create_oval(*b2_coords, fill="red", tag='ballerouge')

def rebond_et_collision():
    global vx1, vy1, vx2, vy2

    # récupérer positions actuelles
    x0, y0, x1, y1 = canevas.coords(balle_bleue)
    x2, y2, x3, y3 = canevas.coords(balle_rouge)

    # rebonds pour balle bleue
    if x0 <= 0 and vx1 < 0:
        vx1 = -vx1
    if x1 >= WIDTH and vx1 > 0:
        vx1 = -vx1
    if y0 <= 0 and vy1 < 0:
        vy1 = -vy1
    if y1 >= HEIGHT and vy1 > 0:
        vy1 = -vy1

    # rebonds pour balle rouge
    if x2 <= 0 and vx2 < 0:
        vx2 = -vx2
    if x3 >= WIDTH and vx2 > 0:
        vx2 = -vx2
    if y2 <= 0 and vy2 < 0:
        vy2 = -vy2
    if y3 >= HEIGHT and vy2 > 0:
        vy2 = -vy2

    # détection de collision AABB (axis-aligned bounding box)
    # si les rectangles se chevauchent -> collision
    if not (x1 < x2 or x0 > x3 or y1 < y2 or y0 > y3):
        # échange simple des composantes de vitesse (impulsion élastique approximative)
        vx1, vx2 = vx2, vx1
        vy1, vy2 = vy2, vy1

def animate():
    # déplacer les balles selon leurs vitesses
    canevas.move(balle_bleue, vx1, vy1)
    canevas.move(balle_rouge, vx2, vy2)

    # gérer rebonds et collisions
    rebond_et_collision()

    # rappeler animate après 20 ms
    fenetre.after(20, animate)

# démarrer l'animation
animate()
fenetre.mainloop()