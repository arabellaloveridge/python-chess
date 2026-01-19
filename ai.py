# handles opposition ai
from move_gen import MoveGenerator

class AIPlayer:
    def __init__(self, colour="b", depth=1):
        self.colour = colour
        self.depth = depth

    def choose_move(self, game_state):
        legal = MoveGenerator.generate_legal_moves(game_state, self.colour)

        if not legal:
            return None

        # dumb AI for now: just pick first move
        return legal[0]
