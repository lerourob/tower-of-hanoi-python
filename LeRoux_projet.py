

import turtle
import time
turtle.speed(0)


# Partie A : plateau de jeu et listes

def init(n):
    """Voir énoncé Q1"""
    i=n
    s=[[],[],[]]
    while 1<=i :
        s[0].append(i)
        i-=1
    return s

def nbDisques(plateau,numtour):
    """Voir énoncé Q2"""
    return len(plateau[numtour])

def disqueSup(plateau,numtour):
    """Voir énoncé Q3"""
    s=0
    for i in plateau[numtour]:
        s=i
    if s>=1:
        return s
    else:
        return -1

def posDisque(plateau,numdisque):
    """Voir énoncé Q4"""
    for i in range(3):
        if numdisque in plateau[i]:
            return i

def veriDepl(plateau, nt1, nt2):
    """Voir énoncé Q5"""
    if nbDisques(plateau,nt1)>0 and nbDisques(plateau,nt2)>0:
        if disqueSup(plateau,nt1)>disqueSup(plateau,nt2):
            return False
        else:
            return True
    else:
        return True

def verifVictoire(plateau,n):
    """Voir énoncé Q6"""
    p=[]
    for i in range(n,0,-1):
        p.append(i)
    if plateau[0]==[] and plateau[1]==[] and plateau[2]==p:
        return True
    else:
        return False
"""----------------------------------------------------------------------------"""
 
# Partie B: graphisme avec Turtle


"""couleur :
   pink
   oldlace
   saddlebrown
"""

turtle.hideturtle()                 #permet d'enlever la 'tete' de la tortue
turtle.setup(1000,1000)             #Dimensions et positionnement de l'image
turtle.title("Les Tours de Hanoi")  #Change le titre
turtle.bgcolor("oldlace")           #change la couleur du fond

"""----------------------------------------------------------------------------"""
#Fonctions annexes servant à dessinePlateau

def dessineTrait(n):
    """allège le programme principal et fait le plateau avec n>=1,
    """
    turtle.fillcolor("saddlebrown")
    turtle.begin_fill()
    turtle.forward(6/2)
    turtle.right(90)
    turtle.forward(20+n*20)
    turtle.left(90)
    turtle.forward((40+n*30-30)/2)
    
    turtle.forward(40)
    
    turtle.forward((40+n*30-30)/2)
    turtle.left(90)
    turtle.forward(20+n*20)
    turtle.right(90)
    turtle.forward(6)
    turtle.right(90)
    turtle.forward(20+n*20)
    turtle.left(90)
    turtle.forward((40+n*30-30)/2)
    
    turtle.forward(30)

    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(30+(40+n*30-30)+6+40+(40+n*30-30)+6+40+(40+n*30-30)+6+30)
    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)

    turtle.forward(30)
    
    turtle.forward((40+n*30-30)/2)
    turtle.left(90)
    turtle.forward(20+n*20)
    turtle.right(90)
    turtle.forward(6)
    turtle.right(90)
    turtle.forward(20+n*20)
    turtle.left(90)
    turtle.forward((40+n*30-30)/2)
    
    turtle.forward(40)

    turtle.forward((40+n*30-30)/2)
    turtle.left(90)
    turtle.forward(20+n*20)
    turtle.right(90)
    turtle.forward(6/2)
    
    
    
    turtle.end_fill()
    



def GestionDu0 (n) :
    """fait la gestion de n=0 et allège la fonction principale"""
    turtle.fillcolor("saddlebrown")
    turtle.begin_fill()
    turtle.forward(6/2)
    turtle.right(90)
    turtle.forward(20)
    turtle.left(90)
    turtle.forward((40)/2)
    
    turtle.forward(40)
    
    turtle.forward((40)/2)
    turtle.left(90)
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(6)
    turtle.right(90)
    turtle.forward(20)
    turtle.left(90)
    turtle.forward((40)/2)
    
    turtle.forward(30)

    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(30+(40)+6+40+(40)+6+40+(40)+6+30)
    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)

    turtle.forward(30)
    
    turtle.forward((40)/2)
    turtle.left(90)
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(6)
    turtle.right(90)
    turtle.forward(20)
    turtle.left(90)
    turtle.forward((40)/2)
    
    turtle.forward(40)

    turtle.forward((40)/2)
    turtle.left(90)
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(6/2)
    


    
    turtle.end_fill()
"""----------------------------------------------------------------------------"""    
#1   

def dessinePlateau(n) :
    """Voir énoncé Q1"""
    turtle.up()
    turtle.goto(0,-50)
    turtle.down()
    if n<0 :            #Je gère le cas au cas ou on rentre un nombre de disqiues négatif
        print("Le plateau ne peut pas avoir un nombre de disques négatif !")
    elif n==0 :         #mme chose, avec n=0, le plateau est différent
        GestionDu0(n)
        deplacement_curseur_vers(0,300)
        turtle.write("0 disque saisi, plateau vide",align="center",font=("Times", 20, "bold"))
        
           
    else :              
        dessineTrait(n)


# exemple d'execution
"""
dessinePlateau(3)
        
"""
"""----------------------------------------------------------------------------"""
#Fonctions annexes servant à dessineDisque

def Repasse() :
    """gère les bandes des poteaux,
    enleve les dessous de disques """
    turtle.up()
    turtle.forward(3)
    turtle.right(90)
    turtle.forward(1)
    turtle.pencolor("pink")

    turtle.down()
    turtle.forward(18)
    turtle.up()
    turtle.forward(1)
    
    turtle.right(90)
    turtle.forward(6)
    turtle.right(90)
    turtle.forward(1)
    turtle.down()
    turtle.forward(18)
    turtle.up()
    turtle.forward(1)
    turtle.right(90)
    turtle.forward(3)
    turtle.pencolor("black")
    turtle.down()


def disque_1 (longueur) :
    """creer un disque de longueur donné"""
    
    turtle.down()
    
    turtle.forward(longueur/2)
    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)
    
    turtle.forward(longueur)
    turtle.right(90)
    
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(longueur/2)
    

def disque_n(n) :
    """creer n'importe quel disques de longueur n"""
    turtle.fillcolor("pink")
    turtle.begin_fill()
    
    disque_1 (40 + n*30)
    turtle.end_fill()
"""----------------------------------------------------------------------------"""
    
#2

def dessineDisque(nd, plateau, n) :
    """Voir énoncé Q2"""
    liste=plateau
    if n>= nd :  #Gestion d'erreur
        if nd in liste[0] :
            turtle.up()
            turtle.goto(0-46-40-n*30 ,-50-n*20-20+20*liste[0].index(nd))
            turtle.down()
            disque_n(nd)
            Repasse()
        elif nd in liste[1]:
            turtle.up()
            turtle.goto(0,-50-n*20-20+20*liste[1].index(nd))
            turtle.down()
            disque_n(nd)
            Repasse()
        
        elif nd in liste[2] :
            turtle.up()
            turtle.goto(0+46+40+n*30 ,-50-n*20-20+20*liste[2].index(nd))
            turtle.down()
            disque_n(nd)
            Repasse()
            
    
        else :    #Gestion d'erreur
            print()
    else :
        print()
    turtle.pencolor("black")


"""
#Exemple d'execution 
 

dessinePlateau(4+1)
dessineDisque(1,[[],[2,1],[4,3]],4)
"""


""" Commentaire :
    Decallage entre n plateau et n dessine disque
    n dessine plateau = n+1
    n dessinedisque = n

    Globalement pour avoir un plateau qui marche
    il faut que par exemple dessinedisque(..,..,4)
    et dessinePlateau(5)
"""
"""----------------------------------------------------------------------------"""
#Fonctions annexes servant à effaceDisque 

def disque_Blanc (longueur) :
    """creer un disque blanc de longueur défini
    afin d'éffacer les disques"""
    turtle.down()
    turtle.color("oldlace")
    turtle.forward(longueur/2)
    turtle.right(90)
    turtle.forward(19)
    turtle.up()
    turtle.forward(1)
    turtle.right(90)
    
    turtle.forward(longueur)
    turtle.right(90)
    turtle.forward(1)
    turtle.down()
    turtle.forward(19)
    turtle.right(90)
    turtle.forward(longueur/2)


    

def disque_n_Blanc(n) :
    """creer un disque blanc de longueur n"""
    turtle.fillcolor("black")
    turtle.begin_fill()
    disque_Blanc (40 + n*30)
    turtle.end_fill()



def effacepoint() :
    """efface les imperfections du dessin"""
    turtle.fillcolor("saddlebrown")
    turtle.begin_fill()
    turtle.up()
    turtle.forward(3)
    turtle.right(90)
    turtle.down()
    turtle.forward(20)
    turtle.right(90)
    turtle.up()
    turtle.forward(6)
    turtle.right(90)
    turtle.down()
    turtle.forward(20)
    turtle.right(90)
    turtle.end_fill()

def Trait(longueur) :
    """trace un trait noir en dessous du disque"""
    turtle.up()
    turtle.color("black")
    turtle.forward(longueur/2)
    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)
    turtle.down()
    turtle.forward(longueur)
    turtle.up()
    turtle.right(90)
    
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(longueur/2)
    
def Traitn(n) :
    """dessine un trait noir pour que le dessin soit
       propre est cohérent"""
    Trait(40+ n*30)
"""----------------------------------------------------------------------------"""
#3    
    
def effaceDisque(nd, plateau, n) :
    """Voir énoncé Q3"""
    
    liste=plateau
    if n>= nd :  #Gestion d'erreur
        if nd in liste[0] :
            turtle.up()
            turtle.goto(0-46-40-n*30 ,-50-n*20-20+20*liste[0].index(nd))
            turtle.down()
            disque_n_Blanc(nd)
            turtle.color("black")
            Traitn(nd)
            effacepoint()
            
            
          #  dessinePlateau(n+1)
        elif nd in liste[1]:
            turtle.up()
            turtle.goto(0,-50-n*20-20+20*liste[1].index(nd))
            turtle.down()
            disque_n_Blanc(nd)
            turtle.color("black")
            Traitn(nd)
            effacepoint()
            
            
          #  dessinePlateau(n+1)
        elif nd in liste[2] :
            turtle.up()
            turtle.goto(0+46+40+n*30 ,-50-n*20-20+20*liste[2].index(nd))
            turtle.down()
            disque_n_Blanc(nd)
            turtle.color("black")
            Traitn(nd)
            effacepoint()
            
            
          #  dessinePlateau(n+1)
        else :    #Gestion d'erreur
        
            print()
    else :
        print()
    
    
    

"""
 # Exemple d'execution
dessineDisque(1,[[],[2,1],[4,3]],4)
dessinePlateau(4+1)
effaceDisque(1,[[],[2,1],[4,3]],4)
"""

"""----------------------------------------------------------------------------"""
#4
def dessineConfig(plateau, n) :
    """Voir énoncé Q4"""
    i=1
    while i<=n :
       dessineDisque(i,plateau,n)
       i+=1
       

"""
#Exemple d'execution
dessinePlateau(6+1)
dessineConfig([[6,5,4,3,2,1],[],[]],6)
"""

"""----------------------------------------------------------------------------"""
#5

def effaceTout(plateau,n) :
    """Voir énoné Q5"""
    i=1
    while i<=n :
       effaceDisque(i,plateau,n)
       i+=1
       
"""
#Exemple d'execution
dessinePlateau(6+1)      
dessineConfig([[6,5],[2,1],[4,3]],6)
effaceTout([[6,5],[2,1],[4,3]],6)
"""
"""----------------------------------------------------------------------------"""
# Partie C: interactions avec le joueur
#1

def lireCoords(plateau):
    """Voir énoncé Q1"""
    tour=[0,1,2]
    tr=list(tour)
    tourdep=int(turtle.numinput("Tour de départ","Tour de départ : "))
    t=0
    
    while tourdep not in tr or nbDisques(plateau,tourdep)<1:
        tourdep=int(turtle.numinput("Tour de départ","Tour vide ou inexistante. Tour de départ : "))
    tr.pop(tourdep)
    for i in tr:
        if veriDepl(plateau,tourdep,i)==False:
            t+=1
    if t==2:
        while tourdep not in tr:
            tourdep=int(turtle.numinput("Tour de départ","Invalide. Tour de départ : "))
              
    tourar=int(turtle.numinput("Tour d'arrivée","Tour d'arrivée : "))
    while tourar not in tour : # Vérifie disque tour d'arriver > disque tour de départ
                               # ET que le disque de la tour de départ puisse être déplacé sur une autre tour
        tourar=int(turtle.numinput("Tour d'arrivée","Tour inexistante. Tour d'arrivée : "))      
    if nbDisques(plateau,tourar)!=0:
        flag=False
        while flag==False:
            if disqueSup(plateau,tourar)>disqueSup(plateau,tourdep) or nbDisques(plateau,tourar)==0:
                flag=True
            else:
                tourar=int(turtle.numinput("Tour d'arrivée","Déplacement impossible. Tour d'arrivée : "))
                

    return tourdep, tourar

"""----------------------------------------------------------------------------"""
#2

def jouerUnCoup(plateau,n):
    """Voir énoncé Q2"""
    
    tourdep, tourar = lireCoords(plateau)
    d=plateau[tourdep][-1]
    effaceDisque(d,plateau,n)
    
    plateau[tourar].append(plateau[tourdep].pop())
    dessineDisque(d,plateau,n)
    
"""----------------------------------------------------------------------------"""
#3

def boucleJeu(plateau,n):
    """Voir énoncé Q3"""
    coups={}
    coups[0]=plateau
    max_coup=2**n-1+2*n
    i=1
    deplacement_curseur_vers(-250,200)
    turtle.write("Vous avez {} essais ".format(max_coup-i), align="center",font=("Times", 16, "bold"))
    print()
    
    deplacement_curseur_vers(0,200)
        
    turtle.write("Coups restants : "+str(max_coup -i),False, align="right",font=("Times", 16, "normal"))

    while  verifVictoire(plateau,n)!=True and i<max_coup:
        jouerUnCoup(plateau,n)
        deplacement_curseur_vers(0,200)
        turtle.color('oldlace')
        turtle.write("Coups restants : "+str(max_coup -i),False, align="right",font=("Times", 16, "normal"))
        i+=1
        verifVictoire(plateau,n)
        deplacement_curseur_vers(0,200)
        turtle.color('black')
        turtle.write("Coups restants : "+str(max_coup -i),False, align="right",font=("Times", 16, "normal"))
        coups[i]=plateau

    if max_coup!=i :
        deplacement_curseur_vers(50,270)
        turtle.write("Coup joués : "+str(i-1),False, align="right",font=("Times", 16, "normal"))
        deplacement_curseur_vers(50,250)
        turtle.write("Coup minimal possible :"+str(2**n-1),False, align="right",font=("Times", 16, "normal"))
        deplacement_curseur_vers(20,300)
        turtle.write("Gagné",False, align="right",font=("Times", 35, "bold"))
        return i
    else:
        deplacement_curseur_vers(50,270)
        turtle.write("Coup joués : "+str(i-1),False, align="right",font=("Times", 16, "normal"))
        deplacement_curseur_vers(50,250)
        turtle.write("Coup minimal possible :"+str(2**n-1),False, align="right",font=("Times", 16, "normal"))
        deplacement_curseur_vers(20,300)
        turtle.write("Perdu",False, align="right",font=("Times", 35, "bold"))
        return ""

"""----------------------------------------------------------------------------"""
#Fonctions annexes servant au programme principal

def Convertisseur(seconde) :
    """Fonction qui convertie les secondes, en minutes, en heure..."""
    if seconde< 60 :
        deplacement_curseur_vers(200,300) 
        turtle.write("La partie a durée : {} secondes".format(seconde),align="center",font=("Times", 16, "bold"))
        
    else :
        m=seconde//60
        seconde=(seconde%60)
        if m< 60 :
            deplacement_curseur_vers(200,300) 
            turtle.write("La partie a durée : {} minute(s), {} secondes".format(m,seconde),align="center",font=("Times", 16, "bold"))
        else :
            h=m//60
            m=(m%60)
            if h<24 :
                deplacement_curseur_vers(200,300) 
                turtle.write("La partie a durée : {} heures, {} minutes, {} secondes".format(h,m,seconde),align="center",font=("Times", 16, "bold"))
            else :
                j=h//24
                h=(h%24)
                if j<365 :
                    deplacement_curseur_vers(200,300) 
                    turtle.write("La partie a durée :{} jours, {} heures, {} minutes, {} secondes".format(j,h,m,seconde),align="center",font=("Times", 16, "bold"))
                else :
                    a=j//365
                    j=(j%365)
                    deplacement_curseur_vers(200,300) 
                    turtle.write("La partie a durée :{} annés, {} jours, {} heures, {} minutes, {} secondes".format(a,j,h,m,seconde),align="center",font=("Times", 16, "bold"))
    return ""



def sauvScore(nom, nbDisques, nbCoups):
    """Fonction qui enregistre le score du joueur """
    scores = {}
    if nom not in scores: # Vérifie si le joueur existe déjà dans le dictionnaire
        scores[nom] = []
    scores[nom].append((nbDisques, nbCoups)) # Ajoute le nouveau score au dictionnaire
    scores[nom].sort(key=lambda score: score[1]) # Trie le score du joueur
    return scores

def deplacement_curseur_vers(x,y):
    """Permet de déplacer la tortue à un point x,y sans dessiner"""
    turtle.up()
    turtle.goto(x,y)
    turtle.down()

"""----------------------------------------------------------------------------"""

#4
#Programme principal :
"""Voir énoncé Q4"""


turtle.hideturtle()                 #permet d'enlever la 'tete' de la tortue
turtle.setup(1000,1000)             #Dimensions et positionnement de l'image
turtle.title("Les Tours de Hanoi")  #Change le titre


deplacement_curseur_vers(0,80)#Deplace le curseur
turtle.write("les Tours de Hanoi",align="center",font=("Times", 32, "bold"))
deplacement_curseur_vers(0,50)
turtle.write("Bon jeu !", align="center",font=("Times", 16, "bold"))

b=True
while b==True :
    
    a=""
    turtle.speed(0)
    print()
    n=int(turtle.numinput("Disques","Combien de disques ? "))
    if n>0 :
        plateau=init(n)
        dessinePlateau(n+1)
        dessineConfig(init(n),n)
        nom = turtle.textinput("Nom", "Veuillez saisir votre nom s'il vous plaît")
        debutPartie = time.time()#permet de mesurer le temps
        sauvScore(nom,n,boucleJeu(plateau,n))
        deplacement_curseur_vers(-100,300)
        turtle.write("{} a".format(nom),False,align="right",font=("Times",35,"bold"))
        finPartie = time.time()
        dureePartieEnSecondes = int(finPartie - debutPartie)#Calcule durée partie (s)
        print(Convertisseur(dureePartieEnSecondes))

        
        
            
    elif n==0 :                     #si le nombre de disuqe est nul
        dessinePlateau(n)
    
    else :                          #si le nombre de disque est inférieur à 0
        deplacement_curseur_vers(0,300)
        turtle.write("Nombres de disques ne peut être négatif",align="center",font=("Times", 32, "bold"))
    a= turtle.textinput("Rejouer ?","Voulez vous rejouer ? (o/n) ")
    
    if a=='o' :  
        
        b==True
        turtle.reset()
        turtle.hideturtle()
        deplacement_curseur_vers(0,80)
        turtle.write("les Tours de Hanoi",align="center",font=("Times", 32, "bold"))
        deplacement_curseur_vers(0,50)
        turtle.write("Bon jeu !", align="center",font=("Times", 16, "bold"))
    else :                          #a=="n" ou réponse incorrecte
        b=False
deplacement_curseur_vers(0,-300)       
turtle.write("Au revoir", align="center",font=("Times", 25, "bold"))
"""----------------------------------------------------------------------------"""

#Partie D : annulation de coups

def dernierCoup(coups):
    """Voir énoncé Q1"""
    for i in range(3):
        a=len(coups[len(coups)-1][i])
        b=len(coups[len(coups)-2][i])
        if a<b:
            tourdep=i
        elif a>b:
            tourar=i
    return tourdep, tourar


"""
Pour mieux comprendre :
Derniercoup({0:[[3,2,1],[],[]],1:[[3,2],[],[1]]})
"""

def annulerDernierCoup(coups):
    """Voir énoncé Q2"""
    plateau=coups[len(coups)-1]
    n=len(coups)
    tourar, tourdep=dernierCoup(coups)
    d=plateau[tourdep][-1]
    effaceDisque(d,plateau,n)
    plateau[tourar].append(plateau[tourdep].pop())
    dessineDisque(d,plateau,n)
    del (coups[len(coups)-1])

"""----------------------------------------------------------------------------"""



