# keeps track of game events/loop
from board import Board
from move import Move

class GameState:
    def __init__(self):
        self.board = Board()
        self.board.create_starting_position()
        self.turn = "w"
        self.move_history = []

    def attempt_move(self, r1, c1, r2, c2):
        piece = self.board.get_piece(r1, c1)

        # safety checks
        if piece is None:
            return False
        if piece.colour != self.turn:
            return False
        
        # ask the piece what it legally can do
        legal_moves = piece.get_legal_moves(self.board, r1, c1)

        if (r2, c2) in legal_moves:
            move = Move(r1, c1, r2, c2)
            self.apply_move(move)
            return True
        
        return False
    
    def apply_move(self, move):
        piece = self.board.get_piece(move.r1, move.c1) 
        captured = self.board.get_piece(move.r2, move.c2)

        move.moved_piece = piece
        move.captured_piece = captured

        self.board.move_piece(move.r1, move.c1, move.r2, move.c2)
        self.move_history.append(move) # keep track of recent moves - potentially for undo

        # switch turn
        self.turn = "b" if self.turn == "w" else "w"

        if self.is_in_check("w"):
            print("WHITE IS IN CHECK!")

        if self.is_in_check("b"):
            print("BLACK IS IN CHECK!")
    
    def undo_last_move(self):
        if not self.move_history: # don't undo if a piece hasn't moved yet
            return
        
        # recent move is last item in list
        last = self.move_history.pop()

        # reverse the move
        self.board.move_piece(last.r2, last.c2, last.r1, last.c1)
        if last.captured_piece: # if the piece we are undoing gets captured...
            self.board.set_piece(last.r2, last.c2, last.captured_piece) # set to its last pos

        # switch turn back
        self.turn = "b" if self.turn == "w" else "w"
    
    def is_in_check(self, colour):
        king_row = -1
        king_col = -1

        for r in range(8):
            for c in range(8):
                piece = self.board.get_piece(r, c)

                if (piece is not None) and (piece.colour == colour) and (piece.type == "king"):
                    king_row = r
                    king_col = c
                    break
        
        enemy_colour = "b" if colour == "w" else "w"

        for r in range(8):
            for c in range(8):
                piece = self.board.get_piece(r, c)

                if (piece is not None) and (piece.colour == enemy_colour):
                    enemy_moves = piece.get_legal_moves(self.board, r, c)

                    if (king_row, king_col) in enemy_moves:
                        return True
        
        return False
    
    def get_safe_and_unsafe_moves(self, r, c):
        piece = self.board.get_piece(r, c)
        if not piece:
            return [], []

        legal = piece.get_legal_moves(self.board, r, c)

        safe = []
        unsafe = []

        for (r2, c2) in legal:
            move = Move(r, c, r2, c2)
            self.apply_move(move)

            if self.is_in_check(piece.colour):
                unsafe.append((r2, c2))
            else:
                safe.append((r2, c2))

            self.undo_last_move()

        return safe, unsafe

    
    def has_any_safe_move(self, colour):
        for r in range(8):
            for c in range(8):
                piece = self.board.get_piece(r, c)
                if piece and piece.colour == colour:
                    safe, _ = self.get_safe_and_unsafe_moves(r, c)
                    if safe:
                        return True
        return False


    def is_checkmate(self, colour):
        return self.is_in_check(colour) and not self.has_any_safe_move(colour)


    def is_stalemate(self, colour):
        return not self.is_in_check(colour) and not self.has_any_safe_move(colour)

