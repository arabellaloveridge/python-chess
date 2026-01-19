# handles move creation/logic
from move import Move

class MoveGenerator:
    @staticmethod
    def generate_legal_moves(game_state, colour):
        moves = []

        board = game_state.board

        for r in range(8):
            for c in range(8):
                piece = board.get_piece(r, c)
                if piece and piece.get_colour() == colour:
                    raw = piece.get_raw_moves(r, c)

                    for (nr, nc) in raw:
                        if 0 <= nr < 8 and 0 <= nc < 8:
                            target = board.get_piece(nr, nc)

                            if target is None or target.get_colour() != colour:
                                moves.append(Move(r, c, nr, nc))

        return moves
