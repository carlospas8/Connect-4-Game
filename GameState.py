import pickle as pk
import os

class GameState:


    """ Cette classe contient toutes les informations sur l'état d'une partie.
    Attributs: 
    ----------
    grid :6x7 array 
       la grille de jeu. Chaque position peut être None si aucun joueur n'y a joué, 
       ou le numéro du joueur qui y a joué.
    hasWon : 
       L'identifiant du joueur gagnant s'il existe
    nbRemainingMoves : int
       nombre de coups qu'il reste à jouer
    columns:
        nombre de colonnes désirées
    lines:
        nombres de lignes désirées
    self.undoArray:
        tableau contenant les tuples dont les valeurs sont les coordonnées des cases jouées
    self.score:
        compte de nombre de victoires de chaque joueur

    Méthodes: 

    play(self,player,x)
        Joue un coup pour le joueur <player> en colonne <x>
    isTie(self)
        Renvoie True s'il y a égalité, False sinon
    canBePlayed(self,x,y)
        Renvoie True s'il y a possibilité de jouer en colonne <x>, False sinon  
    getCell(self,x,y)
        Renvoie l'identifiant du joueur qui a joué en position <x, y>
    setCell(self,x,y,v)
        Change l'identifiant du joueur qui a joué en position <x, y>
        en lui affectant la valeur <v>
    winner(self)
        Renvoie l'identifiant du gagnant s'il existe, None sinon.
    playerSymbol(self,player)
        Renvoie le symbole du joueur dont l'identifiant est <player>
    winnerHorizonntally(self)
        Renvoie l'identifiant du gagant, s'il existe, grâce à un alignement horizontal; None sinon
    winnerVertically(self)
        Renvoie l'identifiant du gagant, s'il existe, grâce à un alignement vertical; None sinon
    winnerDiagonally(self)
        Renvoie l'identifiant du gagant, s'il existe, grâce à un alignement diagonal; None sinon
    save(self)
        Permet de sauvegarder les modifications d'une partie en utilisant le module Pickle
    restore(self)
        Permet de récupérer le fichier contenant la sauvegarde de la partie
    clearSaves(self)
        Permet de nettoyer le fichier de sauvegarde
    undo(self,tuple)
        Permet de défaire un coup dans le board. Prend en entrée un couple
        correspondant au mouvement à défaire

    ---------
    """


    def __init__(self,lines,columns):
        self.grid = [ [None]* lines for i in range(columns)]
        self.columns=columns
        self.lines=lines
        self.hasWon = None
        self.nbRemainingMoves = self.columns *  self.lines
        self.undoArray = []
        self.score = [0,0]
        self.restore()
        

    def play(self, x):
        """
        Joue un coup pour <player> dans la colonne x et renvoie l'identifiant du gagnant s'il existe,
        None sinon, False si la colonne choisie est pleine.
        """
        player = self.playerSymbol()
        y = self.findY(x)
        if y != -1:
            self.grid[x][y] = player
            self.nbRemainingMoves -= 1
            self.undoArray.append((x,y))
            return self.winner()
        else:
            return False


    
    def findY(self,x):
        """
        Retourne la coordonnée de la première case libre de la colonne x sous forme d'entier ou -1 si la colonne est pleine.
        """
        if self.grid[x][0] != None:
            return -1
        for y in range(self.lines -1):
            if self.grid[x][y+1] != None:
                return y
        return self.lines - 1

    def isTie(self):
        """
            Vérifie s'il ya égalité.
        """
        if self.winner() == None and self.nbRemainingMoves == 0 :
            return True
        else:
            return False
        

    def playerSymbol(self): 
        """
        Renvoie le symbole du joueur.
        """
        if self.nbRemainingMoves % 2 == 0:
            return "X"
        else:
            return "O"
    
    def anotherSymbol(self):
        symbol = "O"
        if self.playerSymbol() == "O":
            symbol = "X"
        return symbol
    
    def playerNumber(self):
        """
        Renvoie le numéro du joueur.
        """
        if self.nbRemainingMoves%2 == 0:
            return "joueur 1"
        else:
            return "joueur 2"
        
    def getCell(self, x, y):
        """
        Renvoie l'identifiant du joueur qui a joué en position <x, y>, (soit 1 ou 2)
           0 si personne n'y a joué.
        """
        return self.grid[x][y]
        
        
    def winner(self):
        """
        Renvoie l'identifiant du gagnant s'il existe, None sinon. 
        """
        if self.hasWon != None:
            # Si on connait déjà le gagnant, on le renvoie
            return self.hasWon
        # Sinon on vérifie s'il y a un gagnant
        horizontal = self.winnerHorizontally()
        vertical = self.winnerVertically()
        diagonal = self.winnerDiagonally()
        possible_winners = (horizontal,vertical,diagonal)
        for possible_winner in possible_winners:
            if possible_winner != None:
                if self.playerSymbol() == "O": # on met à jour les données avec le gagnant
                    self.hasWon = "O"
                    self.score[1]=self.score[1]+1
                elif self.playerSymbol() == "X": # on met à jour les données avec le gagnant
                    self.hasWon = "X"
                    self.score[0]=self.score[0]+1
                #self.nbRemainingMoves-= 1
                return possible_winner 
        #S'il n'y a aucun gagnant, on renvoie None
        return None
    

    def winnerHorizontally(self):
        """
        Renvoie l'identifiant du gagnant horizontal s'il existe, None sinon. 
        """
        for line in range(self.lines):
            for column in range(self.columns-3):
                players = ("X" , "O")
                for player in players:
                    if all((self.getCell(column + i, line) == player) for i in range(4)):
                        return player
        return None

            
    def winnerVertically(self):
        """
        Renvoie l'identifiant du gagnant vertical s'il existe, None sinon.
        """
        for column in range(self.columns):
            for line in range(self.lines-3):
                players = ("X" , "O")
                for player in players:
                    if all((self.getCell(column, line +i) == player) for i in range(4)):
                        return player
        return None


    def winnerDiagonally(self):
        """
        Renvoie l'identifiant du gagnant diagonal s'il existe, None sinon.
        """
        #vérification de bas en haut vers la droite
        for column in range(self.columns-3):
            for line in range(self.lines-1,2,-1):
                players = ( "X", "O")
                for player in players:
                    if all((self.getCell(column+i, line -i) == player) for i in range(4)):
                        return player
        
        #vérification de haut en bas vers la droite
        for column in range(self.columns-3):
            for line in range(self.lines-3):
                players = ( "X", "O")
                for player in players:
                    if all((self.getCell(column+i, line +i) == player) for i in range(4)):
                        return player
        return None
    
    def save(self):
        """
        Permet de sauvegarder l'état courant du jeu.
        """
        data = open("saves","wb")
        pk.dump([self.grid,self.score,self.undoArray],data)
        data.close()

    def restore(self):
        """
        Permet de restaurer l'état du jeu avant d'avoir fermer la fenêtre.
        """
        if os.path.exists("saves"):
            data = open("saves","rb")
            allDATA = pk.load(data)
            savedGrid = allDATA[0]
            if savedGrid != None:
                self.grid = savedGrid
            self.score = allDATA[1]
            self.undoArray= allDATA[2]

    def saveScoreDelGrid(self):
        """
        Permet de sauvegarder le score du jeu qu'on va quitter.
        """
        data = open("saves","wb")
        pk.dump([None,self.score,[]],data)
        data.close()           

    def clearSaves(self):
        """
        Utile si l'utilisateur ne souhaite pas sauvegarder sa partie.
        """
        if os.path.exists("saves"):
            os.remove("saves")

    def undo(self,tuple):
        """
        Permet de défaire un coup joué.
        """
        self.nbRemainingMoves = self.nbRemainingMoves + 1
        self.grid[tuple[0]][tuple[1]] = None
        self.undoArray.pop()
        self.hasWon = None
            

    