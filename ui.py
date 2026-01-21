# represents what the player sees
import pygame

# constants
TILE_SIZE = 100
BOARD_SIZE = 8
WINDOW_SIZE = TILE_SIZE * BOARD_SIZE

class UI:
    def __init__(self, game_state):
        self.game_state = game_state

        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
        pygame.display.set_caption("Chess")

        # load images
        self.board_img = pygame.image.load("images/board.png")

        # scale to 800x800 pixels
        self.board_img = pygame.transform.scale(self.board_img, (WINDOW_SIZE, WINDOW_SIZE))

        # dictionary to store piece images
        self.piece_images = {}
        self.load_piece_images()

        # storing selection data
        self.selected_square = None
        self.legal_moves = []
        self.safe_moves = []
        self.unsafe_moves = []

    def load_piece_images(self):
        names = ["pawn", "rook", "knight", "bishop", "queen", "king"]
        # use a for loop to run through different names, scale them, and add them
        for colour in ["w", "b"]:
            for name in names:
                path = f"images/{colour}_{name}.png"
                img = pygame.image.load(path)
                img = pygame.transform.scale(img, (TILE_SIZE, TILE_SIZE))
                self.piece_images[f"{colour}_{name}"] = img

    def draw(self):
        # draw board first
        self.screen.blit(self.board_img, (0,0))

        # draw pieces ON TOP
        board = self.game_state.board

        for r in range(8):
            for c in range(8):
                piece = board.get_piece(r,c)
                if piece:
                    key = f"{piece.colour}_{piece.get_type()}"
                    img = self.piece_images[key]

                    # convert board coords to pixel coords
                    x = c * TILE_SIZE
                    y = r * TILE_SIZE

                    self.screen.blit(img, (x,y))
        
        # draw move highlights
        # safe moves (green)
        for (r, c) in self.safe_moves:
            overlay = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            overlay.fill((0, 255, 0, 120))
            self.screen.blit(overlay, (c * TILE_SIZE, r * TILE_SIZE))

        # unsafe moves (red)
        for (r, c) in self.unsafe_moves:
            overlay = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            overlay.fill((255, 0, 0, 120))
            self.screen.blit(overlay, (c * TILE_SIZE, r * TILE_SIZE))

        pygame.display.flip()

    def check_mouse_click(self, event_list):
        board = self.game_state.board
        for e in event_list:
            if e.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                # determining which row/col the mouse click occured
                r = y // TILE_SIZE
                c = x // TILE_SIZE
                self.check_selection(r, c)
    
    def check_selection(self, r, c):
        board = self.game_state.board
        piece = board.get_piece(r, c)

        if self.selected_square is None:
            if piece and piece.colour == self.game_state.turn:
                self.selected_square = (r, c)
                self.safe_moves, self.unsafe_moves = \
                    self.game_state.get_safe_and_unsafe_moves(r, c)
            return
        
        r1, c1 = self.selected_square
        r2, c2 = r, c
        success = self.game_state.attempt_move(r1, c1, r2, c2)

        if success:
            print("Move made:", (r1, c1), "→", (r2, c2))
        else:
            print("Illegal move")
        
        self.selected_square = None
        self.legal_moves = []
        self.safe_moves = []
        self.unsafe_moves = []
