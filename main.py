# runs the application
from game_state import GameState
from ui import UI
import pygame

def main():
    game = GameState()
    ui = UI(game)

    running = True
    clock = pygame.time.Clock()

    while running:
        event_list = pygame.event.get()

        for event in event_list:
            if event.type == pygame.QUIT:
                running = False
        
        ui.draw()
        ui.check_mouse_click(event_list)
    
    pygame.quit()

if __name__ == "__main__":
    main()
