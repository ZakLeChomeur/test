#Zakaria Souidaray
#Aglaé Thézénas

#Comment utiliser notre programme:
#Une fois lancé, une fenêtre de jeu s'ouvre 
#Vous devez donc selectionner les pions qui ont au moins au voisinage un pion de la même couleur pour les supprimer et gagner le plus de points possible, des bonus seront accordés selon le nombre de pions qui reste. Vous ne pouvez pas supprimer les pions seul
#Il y a 4 boutons 
#"Quitter", pour fermer la fenêtre
#"Undo", pour défaire tous les coups joués avant la fin de la partie
#"Nouvelle partie", pour avoir un nouveau tableau de jeu
#"Aide", pour avoir les regles du jeu

#On a donc suivi tout le TP pour faire ce programme, on a ajouté les options MultiUndo et le bouton Aide, et on a aussi choisi d'autres couleurs de pions (en utilisant des codes html).



import random
import tkinter


class Grille:
  def __init__(self,hauteur,largeur) :
    self.largeur=largeur
    self.hauteur=hauteur
    self.tableau=[]
    for y in range(self.hauteur):
      ligne=[]
      for x in range(self.largeur):
        ligne.append(0)
      self.tableau.append(ligne)
    
    
  def get(self,x,y):
    try:
      return self.tableau[y][x]
    except IndexError:
      pass

  def set(self,x,y,val):
    try:
      self.tableau[y][x]=val
      return {"x": x+1, "y":y+1, "pion": val}
    except IndexError as detail:
      print("Erreur en",x,y,":",detail)
      return None
  
  def afficher(self):
    largeur = self.largeur
    hauteur = self.hauteur
    for y in range(hauteur):
      for x in range(largeur):
        print(self.get(x,y),end=" ")
      print()



class Blocs:
  def __init__(self,grille):
    self.grille = grille
    self.labels= Grille(12,11)

  def est_dans_grille ( self, x, y) :
    return 0 <= x < self.grille.largeur and 0 <= y < self.grille.hauteur

  def obtenir_case_grille(self, x, y):
    if not self.est_dans_grille(x,y):
      return 0
    return self.grille.get (x, y)

  def marquer_bloc(self,xp,yp,label_bloc):
    coulP = self.obtenir_case_grille(xp, yp)
    if coulP == 0 : return
    self.labels.set (xp, yp, label_bloc)
    pile = [(xp,yp)]
    while len(pile) > 0 :
      xq, yq = pile.pop()
      for xr, yr in [(xq-1, yq), (xq+1, yq), (xq, yq+1), (xq, yq-1)]:
        if self.obtenir_case_grille(xr, yr) == coulP and self.labels.get (xr, yr) == 0:
          self.labels.set ( xr, yr, label_bloc)
          pile.append((xr, yr))

  def compter_taille(self,label_bloc):
      n = 0
      for y in range(self.labels.hauteur):
        for x in range (self.labels.largeur):
          if self.labels.get(x, y) == label_bloc :
            n+=1
      return n

  def marquer_tous(self):
    self.labels= Grille(12,11)
    labels = self.labels
    label_bloc = 10

    for y in range(labels.hauteur):
      for x in range (labels.largeur):
        if self.grille.get (x, y) != 0 and labels.get(x,y) == 0 :
           self.marquer_bloc(x,y,label_bloc)
           label_bloc=label_bloc+1
        elif self.grille.get (x, y) == 0 and labels.get(x,y) == 0 :
          labels.set (x, y,0)
          label_bloc=label_bloc+1
    
          
  def obtenir_label(self,x,y):
    if self.labels.get (x, y) != 0:
      return self.labels.get (x, y)
    else: 
      return 0
    
   


class PlateauBubblet:
  def __init__(self):
    self.grille=Grille(12, 11)
    self.initialiser_couleurs()
    self.grille.afficher()
    self.blocs=Blocs(self.grille)
    self.blocs.marquer_tous()
    self.label_bloc_courant=0
    self.scorejeu=0
    self.numero_clic=0
    self.bonuscore0=1000
    self.bonuscore1=500
    self.bonuscore2=200
    self.bonuscore3=100
    self.bonuscore4=50
    self.bonuscore5=20
    self.gainCourant=0
    self.etat_jeu="jeux"
    self.dernierScore=0
    self.listeScore=[0]
    for y in range(self.grille.hauteur):
      for x in range(self.grille.largeur):
        print(self.blocs.labels.get(x,y),end = " ")
      print()
    
  def score(self,nombre):
    if self.etat_jeu == "fin":
      i=0
      for elt in self.grille.tableau:
        for elt in elt:
          if elt !=0:
           i+=1
      if i ==0:
        bonus=self.bonuscore0
      elif i== 1:
        bonus=self.bonuscore1
      elif i== 2:
        bonus=self.bonuscore2
      elif i== 3:
        bonus=self.bonuscore3
      elif i== 4:
        bonus=self.bonuscore4
      elif i== 5:
        bonus=self.bonuscore5
      else:
        bonus=0
      self.scorejeu=bonus+self.scorejeu
      tout_dessiner(zone_dessin)
      zone_dessin.create_text (90,385, text="Partie terminée, bonus "+str(bonus), fill="black")
      return self.scorejeu
    self.dernierScore=self.scorejeu
    self.gainCourant=nombre*(nombre-1)
    self.scorejeu=self.scorejeu+ self.gainCourant
    self.dernierScore=self.scorejeu-self.dernierScore
    self.listeScore.append(self.dernierScore)
    self.gainCourant=0
    return self.scorejeu
    
  def findepartie(self):
    for elt in self.blocs.labels.tableau:
      for elt in elt:
        if self.blocs.compter_taille(elt)>1 and  elt != 0 :
          return
    self.etat_jeu="fin"
    print(self.etat_jeu)  

  def dernier_coup(self):
    self.dernier_coup=self.grille.tableau
    

  def remettre_a_zero(self):
    self.grille=Grille(12, 11)
    self.initialiser_couleurs()
    self.grille.afficher()
    self.blocs=Blocs(self.grille)
    self.blocs.marquer_tous()
    self.label_bloc_courant=0
    self.numero_clic=0
    self.etat_jeu="jeux"
    self.gainCourant=0
    self.dernierScore=0
    self.scorejeu=0
    self.dernier_coup=[]
    self.listeScore=[0]


    
  
  def initialiser_couleurs(self) :
    for y in range(12):
      for elt in range(11):
        self.grille.set(elt,y,random.randint (1, 5))

  def supprimer_bloc(self,label_bloc):
    for x in range(11):
      for y in range(12):
        if self.blocs.labels.get(x,y) == label_bloc:
          self.grille.set(x,y,0)
          self.blocs.labels.set(x,y,0) 

  def tasser_vers_la_gauche(self):
    grille=self.grille.tableau
    for y in range(len(grille)):
      t = 11
      for x in reversed(range(len(grille[11]))):
        if grille[11][x] != 0 :
          grille[y][t-1] = grille[y][x]
          t -= 1
      for x in range(t) :
        grille[y][x] = 0
    self.blocs.marquer_tous()

  def tasser_vers_le_bas(self):
    grille=self.grille.tableau
    for x in range(11) :
  
      t=len(grille)

      for y in reversed(range(len(grille))):

        if grille[y][x] != 0 :
          grille[t-1][x] =grille[y][x] 
          t-=1
      for y in range(t) :
        grille[y][x] = 0
    self.blocs.marquer_tous()

def tout_dessiner(zone_dessin):
  plateau = zone_dessin.plateau
  r = 30
  n_ligs=plateau.grille.largeur
  n_cols=plateau.grille.hauteur
  zone_dessin.delete(tkinter.ALL)
  zone_dessin.create_rectangle (r/2, r/2, r/2 + r*(n_ligs), r/2 + r*(n_cols), outline="black", fill="#eae6e5")
  e=0
  while e <= n_ligs-1 :
    n=0
    while n <= n_cols-1 :
      zone_dessin.create_rectangle (r/2 + r*e,r/2 + r*n , r/2 + r*(e+1),r/2 + r*(n+1), outline="black")
      n=n+1
    e=e+1
 
  p=0
  for elt in plateau.grille.tableau :  
    o=0
    for elt in elt :
      if elt == 2:
        zone_dessin.create_oval (r/2 + r*o +1 ,r/2 + r*p +1 , r/2 + r*(o+1)-1,r/2 + r*(p+1)-1, outline="#C44C51", width="2", fill="#FFAACC") 
      elif elt == 1:
        zone_dessin.create_oval (r/2 + r*o+1,r/2 + r*p+1 , r/2 + r*(o+1)-1,r/2 + r*(p+1)-1, outline="orange", width="2", fill="#FFDDCC")
      elif elt == 3:
        zone_dessin.create_oval (r/2 + r*o+1,r/2 + r*p+1 , r/2 + r*(o+1)-1,r/2 + r*(p+1)-1, outline="#5EB6DD", width="2", fill="#CCFFFF")
      elif elt == 4:
        zone_dessin.create_oval (r/2 + r*o+1,r/2 + r*p+1 , r/2 + r*(o+1)-1,r/2 + r*(p+1)-1, outline="#FFCB60", width="2", fill="#FFFFCC")
      elif elt == 5:
        zone_dessin.create_oval (r/2 + r*o+1,r/2 + r*p+1 , r/2 + r*(o+1)-1,r/2 + r*(p+1)-1, outline="#8FCF3C", width="2", fill="#CCFFCC")
      o=o+1
    p=p+1
  zone_dessin.create_text (65,8, text="Score actuelle : "+str(plateau.scorejeu), fill="black")
  zone_dessin.create_text (320,8, text= "Gain : "+ str(plateau.gainCourant) , fill="black")


def dessiner_bords_bloc (zone_dessin, label_bloc):
  r=30
  for x in range(plateau.grille.largeur):
    for y in range(plateau.grille.hauteur):
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x-1,y) != plateau.blocs.labels.get(x,y):
         zone_dessin.create_line (r/2 + r*x, r/2 + r*y, r/2 + r*(x) , r/2 + r*(y+1), fill="black", width=3)
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x,y) != plateau.blocs.labels.get(x+1,y):
        
         zone_dessin.create_line (r/2 + r*(x+1), r/2 + r*y, r/2 + r*(x+1) , r/2 + r*(y+1), fill="black", width=3)
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x,y-1) != plateau.blocs.labels.get(x,y):
        
         zone_dessin.create_line (r/2 + r*x, r/2 + r*y, r/2 + r*(x+1) , r/2 + r*(y), fill="black", width=3)
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x,y) != plateau.blocs.labels.get(x,y+1):
         zone_dessin.create_line (r/2 + r*(x), r/2 + r*(y+1), r/2 + r*(x+1) , r/2 + r*(y+1), fill="black", width=3)

def dessiner_bords_bloc_rouge (zone_dessin, label_bloc):
  r=30
  for x in range(plateau.grille.largeur):
    for y in range(plateau.grille.hauteur):
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x-1,y) != plateau.blocs.labels.get(x,y):
         zone_dessin.create_line (r/2 + r*x, r/2 + r*y, r/2 + r*(x) , r/2 + r*(y+1), fill="red", width=3)
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x,y) != plateau.blocs.labels.get(x+1,y):
        
         zone_dessin.create_line (r/2 + r*(x+1), r/2 + r*y, r/2 + r*(x+1) , r/2 + r*(y+1), fill="red", width=3)
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x,y-1) != plateau.blocs.labels.get(x,y):
        
         zone_dessin.create_line (r/2 + r*x, r/2 + r*y, r/2 + r*(x+1) , r/2 + r*(y), fill="red", width=3)
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x,y) != plateau.blocs.labels.get(x,y+1):
         zone_dessin.create_line (r/2 + r*(x), r/2 + r*(y+1), r/2 + r*(x+1) , r/2 + r*(y+1), fill="red", width=3)

def dessiner_bords_bloc_vert (zone_dessin, label_bloc):
  r=30
  for x in range(plateau.grille.largeur):
    for y in range(plateau.grille.hauteur):
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x-1,y) != plateau.blocs.labels.get(x,y):
         zone_dessin.create_line (r/2 + r*x, r/2 + r*y, r/2 + r*(x) , r/2 + r*(y+1), fill="green", width=3)
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x,y) != plateau.blocs.labels.get(x+1,y):
        
         zone_dessin.create_line (r/2 + r*(x+1), r/2 + r*y, r/2 + r*(x+1) , r/2 + r*(y+1), fill="green", width=3)
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x,y-1) != plateau.blocs.labels.get(x,y):
        
         zone_dessin.create_line (r/2 + r*x, r/2 + r*y, r/2 + r*(x+1) , r/2 + r*(y), fill="green", width=3)
      if plateau.blocs.labels.get(x,y) == label_bloc and plateau.blocs.labels.get(x,y) != plateau.blocs.labels.get(x,y+1):
         zone_dessin.create_line (r/2 + r*(x), r/2 + r*(y+1), r/2 + r*(x+1) , r/2 + r*(y+1), fill="green", width=3)



def on_button1_press(event):
  if zone_dessin.aide==True:
    return
  
  label=plateau.label_bloc_courant
  zone_dessin.plateau = plateau
  n_ligs = 11
  n_cols = 12
  r=30
  e=0 
  xevent= event.x
  yevent = event.y
  while e <= n_ligs-1 :
    done=False
    n=0
    while n <= n_cols-1 :
      if  r/2 + r*e <= xevent <= r/2 + r*(e+1)  and r/2 + r*n <= yevent <= r/2 + r*(n+1) :
              plateau.label_bloc_courant=plateau.blocs.obtenir_label(e,n)
              
              done = True
              break
      else: 
        plateau.label_bloc_courant=0
      n=n+1 
      
    if done == True:
      break
    e=e+1

  if plateau.label_bloc_courant == 0:
      plateau.numero_clic = 0
      plateau.label_bloc_courant=0

  elif plateau.numero_clic == 0:
       plateau.numero_clic = 1
       dessiner_bords_bloc(zone_dessin,plateau.label_bloc_courant)
       plateau.gainCourant=plateau.blocs.compter_taille(plateau.label_bloc_courant)*(plateau.blocs.compter_taille(plateau.label_bloc_courant)-1)
       
  elif plateau.numero_clic==1:
    plateau.gainCourant=plateau.blocs.compter_taille(plateau.label_bloc_courant)*(plateau.blocs.compter_taille(plateau.label_bloc_courant)-1)
    if label==plateau.label_bloc_courant:
      if plateau.blocs.compter_taille(plateau.label_bloc_courant)==1:
        plateau.gainCourant=0
        dessiner_bords_bloc_rouge(zone_dessin,plateau.label_bloc_courant)
        
        plateau.numero_clic = 1
      elif plateau.blocs.compter_taille(plateau.label_bloc_courant)>1:
          dessiner_bords_bloc_vert(zone_dessin,plateau.label_bloc_courant)
          plateau.numero_clic = 2
          plateau.gainCourant=0
    
    
def on_button_release(event):
  if zone_dessin.aide==True:
    return
  dernierCoup=[]
  
  for elt in plateau.grille.tableau:
    liste=[]
    for elt in elt:
      liste.append(elt)
    dernierCoup.append(liste)
 
  tout_dessiner(zone_dessin)
  
  if plateau.numero_clic == 1:
    dessiner_bords_bloc(zone_dessin,plateau.label_bloc_courant)
    zone_dessin.create_text (120,385, text="Recliquez sur le bloc pour le supprimer", fill="black")
    zone_dessin.create_text (320,8, text= "Gain : "+ str(plateau.gainCourant) , fill="black")
        
  elif plateau.numero_clic == 2 :
    

    dessiner_bords_bloc_vert(zone_dessin,plateau.label_bloc_courant)
    plateau.score(plateau.blocs.compter_taille(plateau.label_bloc_courant))
    plateau.supprimer_bloc(plateau.label_bloc_courant)
    plateau.numero_clic = 0
    plateau.label_bloc_courant=0

    plateau.tasser_vers_le_bas()
    plateau.tasser_vers_la_gauche()

    zone_dessin.MultiDernierCoup.append(dernierCoup)
    tout_dessiner(zone_dessin)
    plateau.grille.afficher()
    zone_dessin.create_text (70,385, text="Cliquez sur une case", fill="black")
    for y in range(plateau.grille.hauteur):
      for x in range(plateau.grille.largeur):
        print(plateau.blocs.labels.get(x,y),end = " ")
      print()
  else:
    zone_dessin.create_text (70,385, text="Cliquez sur une case", fill="black")
  plateau.findepartie()
  if plateau.etat_jeu=="fin":
    print(plateau.score(plateau.blocs.compter_taille(0)))


def boutonrecommencer():
  if zone_dessin.aide==True:
    return
  plateau.remettre_a_zero()
  zone_dessin.MultiDernierCoup=[]
  tout_dessiner(zone_dessin)

def undo():
  if zone_dessin.aide==True:
    return
  if plateau.etat_jeu=="fin":
    zone_dessin.create_text (280,385, text="Faites une nouvelle partie", fill="black")
    return
  if plateau.listeScore == [0]:
    return
  plateau.dernierScore=plateau.listeScore[len(plateau.listeScore)-1]
  print(plateau.listeScore)
  zone_dessin.dernierCoup=zone_dessin.MultiDernierCoup[len(zone_dessin.MultiDernierCoup)-1]
  y=0
  for elt in zone_dessin.dernierCoup:
    x=0
    for elt in elt:
      plateau.grille.set(x,y,elt)
      x=x+1
    y=y+1 
  plateau.blocs.marquer_tous()
  plateau.scorejeu=plateau.scorejeu-plateau.dernierScore
  tout_dessiner(zone_dessin)
  zone_dessin.create_text (70,385, text="Cliquez sur une case", fill="black")
  plateau.grille.afficher()
  for y in range(plateau.grille.hauteur):
    for x in range(plateau.grille.largeur):
      print(plateau.blocs.labels.get(x,y),end = " ")
    print()
  plateau.listeScore.remove(plateau.listeScore[len(plateau.listeScore)-1])
  zone_dessin.MultiDernierCoup.remove(zone_dessin.MultiDernierCoup[len(zone_dessin.MultiDernierCoup)-1])
  print(zone_dessin.MultiDernierCoup)

def aide():
    if zone_dessin.aide == True:
      tout_dessiner(zone_dessin)  
      zone_dessin.create_text (70,385, text="Cliquez sur une case", fill="black")
      zone_dessin.aide=False
      return
    r=30
    zone_dessin.delete(tkinter.ALL)
    zone_dessin.create_rectangle (r/2, r/2, r/2 + r*11, r/2 + r*12, outline="black", fill="#eae6e5")
    zone_dessin.create_text (175, 40, text="Voici les règles.", fill="black", font= ('Helvetica 15 underline'))
    zone_dessin.create_text (182, 160, text="Le  but  du  jeu  est d ' éliminer" + "\n"+ "toutes les billes  du plateau, ou" + "\n" + "d ' essayer. Pour  cela,  cliquez " + "\n" +"sur   des   blocs  contenant   au" + "\n" + "minimum deux pions de même" + "\n" +"couleur pour supprimer ce bloc." + "\n"+ "\n" + "Cliquez sur  Undo  pour annuler  " + "\n" + "votre dernière action" , fill="black", font= ('Helvetica 12'))
    zone_dessin.create_text (120,385, text="Cliquez sur Aide pour retourner au jeu", fill="black")
    zone_dessin.aide=True
    

fen_princ = tkinter.Tk()




xmax = 360 ; ymax = 390
zone_dessin = tkinter.Canvas(fen_princ, bg="white", width=xmax, height=ymax)
zone_dessin.pack(side = tkinter.BOTTOM)

frame_top = tkinter.Frame(fen_princ)
frame_top.pack(anchor=tkinter.NW)
button = tkinter.Button(frame_top, text="Quitter", fg="#C44C51",
    command=fen_princ.quit)
button.pack(side=tkinter.LEFT)
buttonundo = tkinter.Button(frame_top, text="Undo", fg="#C44C51",command=undo)
buttonundo.pack(side=tkinter.LEFT)

bouttonrecommencer = tkinter.Button(frame_top, text="Nouvelle partie", fg="#C44C51",command=boutonrecommencer)
bouttonrecommencer.pack(side=tkinter.LEFT)

bouttonaide = tkinter.Button(frame_top, text="Aide", fg="#C44C51",command=aide)
bouttonaide.pack(side=tkinter.LEFT)

zone_dessin.bind('<Button-1>', on_button1_press)
zone_dessin.bind('<ButtonRelease-1>' , on_button_release)

plateau=PlateauBubblet()
zone_dessin.aide=False
zone_dessin.MultiDernierCoup=[]
zone_dessin.dernierCoup=0
zone_dessin.plateau = plateau
tout_dessiner(zone_dessin)
zone_dessin.create_text (70,385, text="Cliquez sur une case", fill="black")

# Attente fermeture fenêtre principale
fen_princ.mainloop()
fen_princ.destroy()     # ou exit()