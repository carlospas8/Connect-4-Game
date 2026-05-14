import tkinter as tk
import tkinter.ttk as ttk
from GameState import GameState
from autoPlayer import autoPlayer
import time


class Application(tk.Tk):
    """
    Cette classe est chargée de toutes la fenêtre graphique et de
    ses interactions avec le joueur.

    Atributs:

    --------
        game :
            Objet GameState
        ia :
            Objet autoPlayer
        canPlayIA:
            Gère le texte à afficher dans le bouton d'activation de l'IA
        ia_turn:
            Vaut True si c'est le tour de l'IA, False sinon
        title :
            Titre de la fenêtre graphique
        margin :
            Espacement minimal
        scores:
            Tableau des scores de Rouge et de Jaune
        height :
            Hauteur du canvas
        width :
            Largeur du canvas
        xspacing :
            Espacement suivant l'axe horizontal des cases
        yspacing :
            Espacement suivant l'axe vertical des cases
        geometry :
            Taille de la fênetre graphique
        minsize : 
            Taille minimale de la fênetre graphique
        canvas :
            Canvas affichant la grille de jeu
        cells :
            Tableau de tableaux contenant les cellules
        listButtons :
            Liste des bouttons intéractifs
        winning:
            Gère la mémoire de la victoire, inforamtion dont on a besoin lors du relancement d'un fichier 
        

    
    Méthodes:
        initFromSaves(self):
            Initialise le jeu lorsqu'une partie a été sauvegardée
        makeAllCells(self)
            Remplie le tableau de tableaux cells avec les cellules
        makeCell(self,i,j)
            Créer une cellule dans cells[i][j]
        xborders(self,i)
            Renvoie un tuple avec l'espacement suivant l'axe horizontal pour un i donné
        yborders(self,i)
            Renvoie un tuple avec l'espacement suivant l'axe vertical pour un j donné
        buttons(self)
            Créer tous les boutons intéractifs (pour le choix de la colonne)
            et y associe la fonction correspondante
        IActivated(self)
            Gère l'affichage du texte du bouton correspondant à l'activation de l'IA
        applyColor(self,x,y)
            Applique la couleur correspondante au joueur dont c'est le tour dans la case (x,y)
        playIA(self):
            Récupère la colonne choisie par l'IA et joue son coup 
        checkButton(self,x)
            Vérifie si le bouton de la colonne x doit être désactivée, celle-ci étant pleine
        buttonPlayed(self,x)
            Fonction de réaction au clic sur un des boutons x
        playGraphic(self,x)
            Prend en charge le déroulement d'une partie après  appui sur un bouton x
        tieScenario(self)
            Gère le cas d'égalité
        closeTie(self)
            Permet de voir la partie lorsqu'il y a eu égalité
        previewEnter(self,event)
            Donne un aperçu du coup à jouer lorsqu'on passe la souris sur un des "boutons colonne"
        previewLeave(self,event)
            Quitte l'aperçu du coup à jouer si la souris n'est plus sur un des "boutons colonne"
        winnerPop_up(self)
            Affiche un pop-up avec le gagnant
        close(self)
            Ferme la fenêtre Graphique et le pop-up
        anotherGame(self)
            Permet d'itérer le jeu de parties 
        applyColor(self,x,y)
            Applique la couleur correspondante au cercle en cells[i][j]
        disableAllButtons(self)
            Désactive tous les boutons lorsque la partie a été gagnée
        enableAllButtons(self)
            Active tous les boutons pour pouvoir faire une nouvelle partie
        getColor(self)
            Retourne la couleur du joueur courant
        textZone(self)
            Fonction chargée de l'affichage de la zone de texte
        newGame(self)
            Réinitialise le jeu
        restart(self)
            Créer un bouton permettant de recommencer la partie
        askSave(self)
            Méthode chargée de demander à l'utilisateur si celui-ci souhaite ou pas sauvegarder sa partie et agit en conséquence
        autoSave(self):
            Sauvegarde la partie avant de quitter le jeu
        undoButton(self)
            Créer le bouton permettant de défaire le dernier coup
        undo(self)
            Fonction chargée de gérer tout ce qui concerne le retour en arrière d'un coup
        allEmpty(self)
            Vérifie si aucune case n'est jouée

    --------
    
    """


    def __init__(self, game: GameState, ia:autoPlayer ):
        tk.Tk.__init__(self)
        self.game=game
        self.ia=ia
        self.canPlayIA = False
        self.ia_turn = False
        self.title("Puissance 4")
        self.margin = 50
        self.height = self.game.lines * 80
        self.width =  self.game.columns * 80
        self.xspacing =  (self.width - self.width%self.game.columns)/self.game.columns
        self.yspacing = (self.height-self.height%self.game.lines)/self.game.lines
        self.geometry(f"{int(self.width * 1.2)}x{int(self.height * 1.2 + 200)}")
        self.minsize(150,100)
        self.canvas = tk.Canvas(self, width = self.width, height = self.height, bg="#1D62E6",bd =2)
        self.configure(bg = "white")
        self.cells = [ [None for j in range(self.game.lines)] for i in range(self.game.columns) ]
        self.makeAllCells()
        self.getColor()
        self.canvas.place(x=self.width*0.1, y=75)
        self.listButtons = []
        self.initFromSaves()  
        self.textZone()
        self.buttons()
        self.restart()
        self.undoButton()
        self.protocol("WM_DELETE_WINDOW",self.askSave)
        self.winning = False

        
    def initFromSaves(self):
        """
            Gère l'initialisation d'une partie sauvegardée.
        """
        for i in range(len(self.game.grid)):
            for j in range(len(self.game.grid[0])):
                if self.game.grid[i][j] == "X":
                    self.canvas.itemconfig(self.cells[i][j],fill = "red")
                if self.game.grid[i][j] == "O":
                    self.canvas.itemconfig(self.cells[i][j],fill = "yellow")


    def makeAllCells(self):
        """
            Crée toutes les cellules du jeu.
        """
        for i in range(self.game.columns):
            for j in range(self.game.lines):
                self.cells[i][j] = self.makeCell(i, j)   

    def makeCell(self,i,j):
        """
            Permet de créer la cellule de (i,j).
        """
        xmin, xmax = self.xborders(i)
        ymin, ymax = self.yborders(j)
        result = self.canvas.create_oval(xmin, ymin, xmax, ymax,fill = "white", width=3 , outline ="#272871" )
        return result


    def xborders(self,x):
        """
            Permet de gérer le déapssement des cellules en x.
        """
        return ( int((x + 0.15)*self.xspacing),
                 int((x + 0.85)*self.xspacing) )
    
    def yborders(self,y):
        """
            Permet de gérer le déapssement des cellules en y.
        """
        return ( int((y + 0.15)*self.yspacing),
                 int((y + 0.85)*self.yspacing) )
    
    
    def buttons(self):
        """
            Permet de créer tous les boutons nécessaires et y associer les fonctions respectives lorsque ces derniers sont cliqués.
        """
        commands = [lambda num=i: self.buttonPlayed(num) for i in range(self.game.columns)]
        for i, command in enumerate(commands):
            button = tk.Button(self, text=i+1, command=command,bg='white',relief="raised",borderwidth= 0.5,font="Lobster")
            self.listButtons.append(button)
            button.place(x=self.width*0.1 + 30 +  (self.xspacing*i),y=25)
            button.bind("<Enter>", self.previewEnter)
            button.bind("<Leave>", self.previewLeave)
        self.IA1btn = tk.Button(self,text = "IA MiniMax",command=lambda: self.IActivated("MiniMax"))
        self.IA1btn.place(x=self.width*0.1 +  (self.xspacing*(i+1)) - 30,y=self.height*1.2+50)
        self.listButtons.append(self.IA1btn)
        self.IA2btn = tk.Button(self,text = "IA Somme",command=lambda: self.IActivated("Sum"))
        self.IA2btn.place(x=self.width*0.1 +  (self.xspacing*(i+1)) - 30,y=self.height*1.2+80)
        self.listButtons.append(self.IA2btn)


    def IActivated(self,choice):
        """
            Change le text du bu bouton d'activation de l'IA.
        """
        self.activeAI = choice
        if self.canPlayIA == False:
            self.canPlayIA = True
            if self.activeAI == "MiniMax":
                self.IA1btn['text'] = "Désactiver l'IA"
            elif self.activeAI == "Sum":
                self.IA2btn['text'] = "Désactiver l'IA"
            self.playIA(self.activeAI)      
        else:
            self.canPlayIA = False
            if self.activeAI == "MiniMax":
                self.IA1btn['text'] = "IA MiniMax"
            elif self.activeAI == "Sum":
                self.IA2btn['text'] = "IA Sum"

    def applyColor(self,x,y):
        """
            Met la coueleur correspondant au jouer dans la case (x,y).
        """
        if self.game.playerSymbol() == "X":
            self.canvas.itemconfig(self.cells[x][y],fill = "red")
        else:
            self.canvas.itemconfig(self.cells[x][y],fill = "yellow")

    def playIA(self,askedAI):
        """
            Joue un coup pour l'IA.
        """
        if askedAI == "MiniMax":             
            x2 = self.ia.SumAI(self.game)
        elif askedAI == "Sum":
            x2 = self.ia.SumAI(self.game)
        y2 = self.game.findY(x2)
        self.applyColor(x2,y2)
        self.playGraphic(x2)
        if self.game.grid[x2][0] != None:
            self.listButtons[x2]['state'] = tk.DISABLED
            return
        
    def checkButton(self,x):
        """
            Vérifie si le bouton de la colonne x peut être utilisé ou pas (ie, si la colonne x est pleine ou pas).
        """
        if self.game.grid[x][0] == None:
            self.listButtons[x]['state'] = tk.NORMAL
            return

    def buttonPlayed(self,x):
        """
            Fonction associée au click du bouton de la colonne x.
        """
        y = self.game.findY(x)
        self.applyColor(x,y)
        self.playGraphic(x)
        if self.game.grid[x][0] != None:
            self.listButtons[x]['state'] = tk.DISABLED 
        if self.game.winner() == None and self.canPlayIA == True :
            self.playIA(self.activeAI)
        

    def playGraphic(self,x):
        """
            Fonction chargée de jouer le coup dans la colonne x dans la version graphique.
        """
        winner = self.game.play(x)
        self.textZone()
        self.undoButton()
        if winner != None:
            self.winnerPop_up()
            self.winning=True
            self.disableAllButtons()
        if winner == "O":
            self.game.score[0] = self.game.score[0]
        if winner == "X":
            self.game.score[1] = self.game.score[1]
        if winner == None and self.game.nbRemainingMoves == 0:
            self.tieScenario()

    def tieScenario(self):
        """
            Si on se retrouve face à une situation d'égalité, cette fonction est appelée et permet de gérer ce cas particulier qui apparaît très rarement
            mais doit être comme même considéré et pris en compte.
        """
        self.popup = tk.Toplevel(self)
        self.popup.title("Tie")
        self.grab_set()
        label = tk.Label(self.popup,text = "Égalité",font=("Lobster",15,"italic"))
        label.grid(row=0,columnspan=2,padx=10,pady=10)
        btn = tk.Button(self.popup, text = "Voir la partie", command =lambda: self.closeTie(),font=("Lobster",13,"italic"))
        btn2 = tk.Button(self.popup, text = "Fermer", command =lambda: self.close(),font=("Lobster",13,"italic"))
        btn.grid(row=1,column=0,padx=10,pady=10)
        btn2.grid(row=1,column=1,padx=10,pady=10)
        print("Égalité, tous les coups ont été joués!")


    def closeTie(self):
        """
            Ferme la partie dans le cas d'une égalité.
        """
        self.popup.destroy()

      
    def previewEnter(self,event):
        """
            Permet d'avoir un apperçu du coup avant de le jouer.
        """
        if self.winning == True:
            return
        num = int(event.widget.cget("text")) - 1
        if self.game.grid[num][0] != None:
            return
        else:
            for idcell in range(1,len(self.game.grid[num])):
                if self.game.grid[num][idcell] != None:
                    self.applyColor(num,idcell-1)
                    self.actualPreview = (num,idcell-1)
                    return
                if idcell == len(self.game.grid[num]) -1 :
                    self.applyColor(num,idcell)
                    self.actualPreview = (num,idcell)

    def previewLeave(self,event):
        """
            Permet de sortir de l'apperçu.
        """
        if self.winning == True:
            return
        num = int(event.widget.cget("text")) - 1
        if self.game.grid[num][0] != None:
            return
        if self.game.grid[self.actualPreview[0]][self.actualPreview[1]] != None:
            self.actualPreview = None
            return
        else:
            self.canvas.itemconfig(self.cells[self.actualPreview[0]][self.actualPreview[1]],fill = "white")
            self.actualPreview = None



    def winnerPop_up(self):
        """
            Gère l'affichage de la fênetre lorsqu'il y a eu un gagnant.
        """
        if not self.ia_turn:
            if hasattr(self, 'popup') and self.popup.winfo_exists():
                self.popup.destroy()
            self.popup = tk.Toplevel(self)
            self.popup.title("VICTOIRE!")
            self.popup.configure(bg="white")
            winner = "Rouge"
            if self.getColor() == "Rouge":
                winner = "Jaune"
            label = tk.Label(self.popup,text = f"Victoire de\n {winner}",bg="white",font=("Lobster",25,"italic"))
            label.grid(row=0,columnspan=2,padx=10,pady=10)
            bouton = tk.Button(self.popup, text = "Fermer", command =lambda: self.close(),bg="white",font=("Lobster",13,"italic"))
            bouton.grid(row=1,column=0,padx=10,pady=10)
            bouton2= tk.Button(self.popup, text = "Nouvelle Partie", command =lambda: self.anotherGame(),bg="white",font=("Lobster",13,"italic"))
            bouton2.grid(row=1,column=1,padx=10,pady=10)
        

    def close(self):
        """
            Ferme toutes les fenêtres après une partie gagnée.
        """
        self.game.clearSaves()
        self.destroy()

    def anotherGame(self):
        """
            Permet de jouer une nouvelle partie après que la précédente soit finie.
        """
        self.winning=False
        self.game.saveScoreDelGrid()
        self.textZone()
        self.game = GameState(self.game.lines, self.game.columns)
        self.makeAllCells()
        self.enableAllButtons()
        self.popup.destroy()
        button = self.listButtons[len(self.listButtons)-1]
        button['state'] = tk.DISABLED
        

    def disableAllButtons(self):
        """
            Désactive tous les boutons présents dans l'interface graphique.
        """
        for btn in self.listButtons:
            btn['state'] = tk.DISABLED

    def enableAllButtons(self):
        """ 
            Active tous les boutons présents dans l'interface graphique.
        """
        for btn in self.listButtons:
            btn['state'] = tk.NORMAL


    def getColor(self):
        """
            Donne la couleur du joueur courant selon la parité des coups.
        """
        if self.game.nbRemainingMoves%2 == 0:
            return "Rouge"
        else:
            return "Jaune "

    def textZone(self):
        """
            Gère l'affichage de la zone texte.
        """
        label = tk.Label(self, text="Scores : ", relief="raised",bg='white',font=("Lobster",13,"italic"))
        label.place(x= self.width*0.1 + self.width//4 -150, y =self.height * 1.2 + 50 )

        labelX = tk.Label(self, text="Rouge: ",relief="raised",bg='white',font=("Lobster",13,"italic"))
        labelX.place(x=self.width*0.1 + self.width//3 -70, y =self.height * 1.2 + 50)

        scoresX = tk.Label(self, text=f"{self.game.score[1]}", relief="raised",bg='white',font=("Lobster",13,"italic"))
        scoresX.place(x= self.width*0.1 + self.width//3 + 30, y =self.height * 1.2 + 50)

        labelO = tk.Label(self, text="Jaune: ", relief="raised",bg='white',font=("Lobster",13,"italic"))
        labelO.place(x= self.width*0.1 + self.width//3 -70, y =self.height * 1.2 + 90)

        scoresO = tk.Label(self, text=f"{self.game.score[0]}", relief="raised",bg='white',font=("Lobster",13,"italic"))
        scoresO.place(x= self.width*0.1 + self.width//3 + 30, y =self.height * 1.2 + 90)

        currentPlayer = tk.Label(self, text=f"Current Player : {self.getColor()}",relief="raised",bg='white',font=("Lobster",13,"italic"))
        currentPlayer.place(x=self.width*0.1 + self.width//4 -150 , y =self.height * 1.2 + 140)

    def newGame(self):
        """
            Permet de recommencer, à tout moment de la partie, un nouveau jeu.
        """
        self.winning = False
        self.game.saveScoreDelGrid()
        self.game = GameState(self.game.lines, self.game.columns)
        self.makeAllCells()
        self.enableAllButtons()
        button = self.listButtons[len(self.listButtons)-1] #bouton undo, inacessible au départ
        button['state'] = tk.DISABLED

    def restart(self):
        """
            Crée le bouton permettant de recommencer une partie.
        """
        button = tk.Button(self, text="Recommencer", command=lambda: self.newGame(),relief="raised",bg='white',font=("Lobster",13,"italic"))
        self.listButtons.append(button)
        button.place(x=self.width*0.8,y=self.height * 1.2 + 120)


    def askSave(self):
        """
            Gèr l'affichage de la fenêtre qui demande à l'utilisateur s'il souhaite sauvegarder ou pas sa partie.
        """
        self.popup = tk.Toplevel(self)
        self.popup.grab_set()
        self.popup.title("Sauvegarde")
        label = tk.Label(self.popup,text = f"Voulez-vous sauvegarder \n la partie?",font=("Lobster",15,"italic"))
        label.grid(row=0,columnspan = 2,padx=10,pady=10)
        oui = tk.Button(self.popup,text= "Oui",command= lambda : self.autoSave(),font=("Lobster",13,"italic"))
        non = tk.Button(self.popup,text= "Non",command= lambda : self.close(),font=("Lobster",13,"italic"))
        oui.grid(row=1,column=0,padx=10,pady=10)
        non.grid(row=1, column=1,padx=10,pady=10)

    def autoSave(self):
        """
            Fonction associée à une réponse positive de l'utilisateur pour sauvegarder la partie.
        """
        self.game.save()
        self.destroy() 

    def undoButton(self):
        """
            Permet de défaire le coup, dans le jeu en soit et dans l'interface graphique.
        """
        button = tk.Button(self, text="Undo",command=lambda: self.undo(), relief="raised",bg='white',font=("Lobster",13,"italic"))
        self.listButtons.append(button)
        if self.allEmpty()== True :
            button['state'] = tk.DISABLED
            button['command'] =lambda: self.undo()
            button.place(x=self.width*0.8 + 43,y=self.height * 1.2 + 50)
            return           
        if len(self.game.undoArray) == 0:
            button['state'] = tk.DISABLED
        if( (self.game.nbRemainingMoves == (self.game.columns * self.game.lines ) -1) and 
           (self.ia_turn == False) and (self.canPlayIA == True) ): # gère le cas où l'IA joue en premier, on ne défait pas son coup
            button['state'] = tk.DISABLED
        else:           
            button['state'] = tk.NORMAL
        button['command'] =lambda: self.undo()
        button.place(x=self.width*0.8 + 43,y=self.height * 1.2 + 50)


    def undo(self):
        """
            Permet de défaire le coup, dans le jeu en soit et dans l'interface graphique. Cette fonction prend en compte le fait que l'IA soit en train de 
            jouer ou pas. Ceci est imnportant. En effet, si l'IA joue, deux coups doivent être défaits car c'est l'utilisateur qui veut défaire son coup; on doit
            revenir donc en arrière de deux coups. Intuitivement, les coups de l'IA ne sont pas défaits, puisque son choix restera toujours le même.
        """
        button = self.listButtons[len(self.listButtons)-1]
        if self.canPlayIA == True and (self.game.nbRemainingMoves != (self.game.columns * self.game.lines ) -1): # pour le premier coup
            double2 = self.game.undoArray[len(self.game.undoArray) - 1]
            self.game.undo(double2)
            self.canvas.itemconfig(self.cells[double2[0]][double2[1]],fill = "white")
            self.checkButton(double2[0])
            self.textZone()
        if self.allEmpty()== True:
            button['state'] = tk.DISABLED
        double = self.game.undoArray[len(self.game.undoArray) - 1]
        self.game.undo(double)
        self.canvas.itemconfig(self.cells[double[0]][double[1]],fill = "white")
        self.checkButton(double[0])
        self.textZone()
        if((self.game.nbRemainingMoves == (self.game.columns * self.game.lines ) -1) and (self.ia_turn == False) and (self.canPlayIA == True) ):
            button['state'] = tk.DISABLED
        if self.allEmpty()== True :
            button['state'] = tk.DISABLED


    def allEmpty(self):
        """
            Vérifie si la totalité des cases sont vides pour activer ou pas le bouton Undo.
        """
        for i in range(self.game.columns):
            for j in range(self.game.lines):
                if self.game.grid[i][j] != None:
                    return False
        return True         



if __name__ == "__main__":
    game = GameState(6,7)
    ia = autoPlayer()
    app = Application(game,ia)
    app.mainloop()