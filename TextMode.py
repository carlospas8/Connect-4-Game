from GameState import *

class Text:
    """
    Affiche le jeu dans un terminal.

    Atributs:
    
    -----------
    game : objet GameState
    
    Méthodes:

    displayGrid(self)
       Affiche dans le terminal la grille à jour 
    askPlay(self)
        Demande au joueur dans quelle colonne il va jouer par un input dans le terminal,
        et récupère la valeur
    playText(self)
        Méthode chargée de l'évolution de l'état du jeu grâce à  une boucle
    displayResult(self,winner)
        Affiche le gagnant dans le terminal

    ----------

    """

    def __init__(self,game):
        self.game = game

    def displayGrid(self):
        """
        Affiche dans le terminal la grille à jour.
        """
        grid = self.game.grid
        print("|| PUISSANCE 4 ||")
        print("")
        print(" ",end="")
        for i in range(1,self.game.columns+1):
            print(" ",i,"",end="")
        print("")
        for line in range(self.game.lines):
            for column in grid:
                if column[line] == None:
                    print(" |  ",end="")
                else:
                    print(" |",column[line],end="")
            print(" |")

    def askPlay(self):
        """
        Demande au joueur dans quelle colonne il va jouer par un input dans le terminal,
        Récupère la valeur de la colonne et active la méthode "play" de GameState.
        """
        question = "\nAu tour du " + self.game.playerNumber() + " dans quelle colonne vas-tu jouer ? : "
        try:
            chosenColumn = int(input(question))
        except:
            print("Format attendu : uniquement un chiffre entre 1 et 7 !")
            chosenColumn = int(input(question))
        if chosenColumn < 1 or chosenColumn > self.game.columns  :
            print("Colonne non valide, veuillez donner un numéro de colonne entre 1 et 7")
            chosenColumn = int(input(question))
        return chosenColumn #renvoi la colonne choisi par le joueur
       
        
    
    def playText(self):
        """
            Fonction chargée du déroulement de la partie. Elle s'exécute tant qu'il n'y a pas de gagnant.
        """
        g = 1
        print("Player 1 = X")
        print("Player 2 = O")
        print("")
        self.displayGrid()
        while g != 0:       
            play = self.askPlay()
            winner = self.game.play(play-1)
            self.displayGrid()
            if winner == False:
                print("Colonne pleine, veuillez en choisir une autre")
            if winner== "X" or winner == "O" or self.game.isTie == True:
                g = 0
        if winner!= None:
            self.displayResult(winner)
        if self.game.isTie == True:
            print("Égalité, tous les coups ont été joués!")

    def displayResult(self,winner):
        """
        A la fin de la partie, annonce le gagnant.
        """
        print("Victoire de:",winner,"!!!!!")



testgame = GameState(6,7)
gameText = Text(testgame)
gameText.playText()
