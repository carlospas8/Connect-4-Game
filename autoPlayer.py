from random import *
from GameState import GameState
from math import *
import copy
import numpy as np


class autoPlayer:

    """"
    Cette classe est responsable de l'Intelligence Artificielle. Elle contient les méthodes lui
    permettant de choisir son coup.

    Attributs:

    ---------
        Aucun, le game en question est passé en argument aux fonctions qui en ont besoin.
        Ceci permet d'éviter des changements non désirés dans le jeu.

    Méthodes:
    
    playRandom(self,game:GameState)
        Joue un coup aléatoirement. Si la colonne est pleine, la suivante colonne non pleine sera choisie
    getScoreV(self,game:GameState,player1,player2,depth)
        Récupère le score qui dépend de la victoire ou défaite et de la profondeur dans la recherche.
        PLayer1 et player2 peuvent varier selon que l'appel à getScore se fasse en maximisant ou en minimisant
    bestMoveIA(self,game:GameState)
        Retourne la valeur de la colonne optimale pour gagner
    miniMax(self, game:GameState, depth, isMaximizing)
        Coeur de l'IA, elle teste tous les coups possibles avec un maximun de 4 coups d'avance. 
        Retourne le meilleur d'entre eux. 
        Paramètres: game, l'état du jeu en question,
                    depth, profondeur de l'arbre représentant tous les coups possibles
                    isMaximing, booléen qui vaut True lorsque c'est le tour de l'IA (elle essaye de maximiser son score) et False sinon
     bestMoveIA2(self,game : GameState)
        Deuxième algorithme; il s'agit d'additionner les scores attribués aux différents coups. Plus la victoire
        est proche (ie, atteinte en moins de coup), plus le score est important
    moveScore(self,game : GameState,depth)
        Fonction chargée de faire varier le score d'un coup selon sa profondeur dans l'arbre depth
    ILS(self,game : GameState)
        Instant Lose Security. Détecte une défaite inmimente et la bloque
        
    ---------

    """
    
    def __init__(self):
        pass


    def playRandom(self,game:GameState):
        """
            IA qui joue aléatoirement dans le jeu game.
        """
        x = randint(0, 6)
        if game.grid[x][0]==None:
            return x
        else:
            for u in range(x+1,game.columns):
                if game.grid[u][0]==None:
                    return u
        for u in range(x):
            if game.grid[u][0]==None:
                    return u
        return "Tie!"
    

    def getScoreV(self,game:GameState,player1,player2,depth):
        """
            Attribue un score à un état de jeu de game. Plus la profondeur "depth" est grande, plus le score associé est important car la
            victoire ou défaite arrive avant (depth est décrémenté avec les appels succesifs). Ce score dépend de la victoire ou défaite des joueur player1 
            et player2. Un score positif correspond à une victoire de player 2, une défaite à une victoire de player1. Si aucun de ces deux cas semble avoir lieu,
            un score de 0 est renvoyé.
        """
        winner = game.winner()
        if winner == player1:
            return -depth
        if winner == player2:
            return depth
        return 0
    

         
    def IA_Minimax(self,game:GameState):
        """
            IA qui joue selon l'agorithme minimax la partie de game. Elle joue hypothétiquement dans toutes les colonnes disponibles et attribue un score à ce coup. 
            La colonne du meilleur score est renvoyée. En cas d'égalité entre plusieurs colonnes, un choix aléatoire inspiré de la distribution noramle est fait. 
        """
        bestScore = float("-inf")
        allScores = []
        for i in range(game.columns):
                if game.findY(i) == -1:     # pour s'assurer que le tableau allScores est bien de taille game.columns
                    allScores.append(-100)   # même si la colonne est pleine. La valeur -100 assure que cette case (correspondante à une colonne pleine)
                                            # ne sera jamais choisie car best_score cherche le max (même s'il n'y a que des coups perdants,
                                            # tous les scores possibles auront une valeur de -depth; il suffira donc de prendre -depth - 1
                                            # comme valeur d'erreur pour s'assurer que cette colonne ne sera jamais prise).
                else:
                    y = game.findY(i)
                    new_game = copy.deepcopy(game)
                    new_game.play(i)
                    score = self.miniMax(new_game,4,float("-inf"), float("inf"),False)
                    allScores.append(score)
                    if(score > bestScore): 
                        bestScore = score

        if game.columns == 7 and game.lines == 6:
            max_score = max(allScores)
            candidates = [i for i in range(len(allScores)) if allScores[i] == max_score]

        # Appliquer un biais en faveur des candidats au centre parmi ceux ayant le score maximum
            center_bias = [0.15, 0.25, 0.5, 0.8, 0.5, 0.25, 0.15] 
            biased_candidates = [i for i in candidates if i < len(center_bias)]
            biased_scores = [center_bias[i] for i in biased_candidates]

        # Sélectionner un candidat avec des probabilités ajustées
            chosen_index = np.random.choice(biased_candidates, p=np.array(biased_scores) / sum(biased_scores))

            return chosen_index
    
        else: # gère le cas d'un jeu de taille non originale

            best_Score = max(allScores)
            candidates = [i for i in range(game.columns) if allScores[i] == best_Score]
            return choice(candidates)


    def miniMax(self, game:GameState, depth, alpha, beta, isMaximizing: bool):
        """
            Cette fonction est chargée de parcourir en profondeur l'arbre du jeu avec une profondeur maximale de "depth" (s'il n'est pas arrêté avant par 
            une victoire dans le jeu "game"). Elle renvoie un score à chaque appel récursif qui dépend du joueur dont c'est le tour: si isMaximing vaut True,
            le score le plus grand possible est le plus intéressant et vice-versa pour isMaximising qui vaut False. Les paramêtres "alpha" et "beta" permettent de couper 
            les branches de l'arbre innécesaires, permettant ainsi de ne pas descendre inutilement et de gagner du temps.
        """
        
        if game.winner() != None or depth == 0:
            if isMaximizing:  #selon que le joueur courant soit en train de maximiser ou pas, l'appel à getScore est différent puisque le gagant qui nous intéresse n'est pas le même
                return self.getScoreV(game,game.playerSymbol(),game.anotherSymbol(),depth)
            if not isMaximizing:
                return self.getScoreV(game,game.anotherSymbol(),game.playerSymbol(),depth)
        if isMaximizing:
            bestScore = float("-inf")
            for i in range(game.columns):
                if game.findY(i) != -1: # vérifie qu'on puisse jouer dans cette colonne
                    y = game.findY(i)
                    new_game = copy.deepcopy(game)
                    new_game.play(i)
                    score =  self.miniMax(new_game, depth - 1, alpha , beta,  False)
                    bestScore = max(score, bestScore)
                    alpha = max(alpha, score)
                    if beta <= alpha:
                        break
            return bestScore
        else:
            bestScore = float("inf")
            for i in range(game.columns):
                if game.findY(i) != -1: # vérifie qu'on puisse jouer dans cette colonne
                    y = game.findY(i)
                    new_game = copy.deepcopy(game)
                    new_game.play(i)
                    score = self.miniMax(new_game, depth - 1, alpha, beta, True) 
                    bestScore = min(score, bestScore)
                    beta = min(beta, score)
                    if beta <= alpha:
                        break
            return bestScore



    def SumAI(self,game : GameState):
        """
            IA avec une procédure plus intuitive: on souhaite donner un score aux différents coups possibles pour un état de jeu de la partie "game".
        """
        self.IAplayer = game.playerSymbol()
        bestScore = float(-inf)
        for x in range(game.columns):
            y = game.findY(x)
            if y != -1:
                new_game = copy.deepcopy(game)
                new_game.play(x)
                score = self.moveScore(new_game,1)
                secure = self.ILS(new_game)
                if score == 1:
                    return x
                if score > bestScore and secure == -1:
                    bestScore = score
                    bestMove = x
        if secure != -1:
            return secure
        return bestMove

    def moveScore(self,game : GameState,depth : int):
        """
            Par des appels récursifs, cette fonction permet d'attribuer le score à un certains coups. Plus la profondeur "depth" est importante, moins le coup 
            est intéressant ("depth" est incrémenté avec les appels successifs).
        """
        if game.winner() != None:
            if game.winner() == self.IAplayer:
                return 1*(1/depth)
            else:
                return -1#*(1/(depth-1))
        elif game.isTie() or depth > 4:
            return 0
        else:
            count = 0
            for i in range(game.columns):
                y = game.findY(i)
                if y != -1:
                    new_game = copy.deepcopy(game)
                    new_game.play(i)
                    count += self.moveScore(new_game,depth+1)
            return count
        
    def ILS(self,game : GameState): #pour Instant Lose Security
        """
            Détecte une situation de défaite imminente dans la partie donnée par "game".
        """
        for x in range(game.columns):
            y = game.findY(x)
            if y != -1:
                game.play(x)
                if game.winner() != None:
                    game.undo((x,y))
                    return x
                game.undo((x,y))
        return -1
    