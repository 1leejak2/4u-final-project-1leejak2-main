import random
import os

class Game:
    def __init__(self, player1_character, player2_character):
        """
        Initializes the game with two character objects and sets basic initial state.
        """
        self.player1 = player1_character # Set to provided player1_character
        self.player2 = player2_character # Set to provided player2_character
        self.current_player_turn = self.player1
        self.game_over = False

    def play(self):
        """
        This is the single point to start and run the whole game loop.
        """
        while not self.game_over:
            self._draw() # Update visual state
            self._update() # Handle turn logic

    def _update(self):
        """
        Coordinates combat logic for a single turn.
        """
        # Handle player action and input
        self._process_player_turn()

        # Check if the game is over
        if self._is_game_over():
            self.game_over = True
        else:
            # Switch turn to the opponent is game is not over
            self._switch_turn()

            # test commit


class Character:
    pass

class Outlaw:
    pass

class Sheriff:
    pass

class Freaka:
    pass

