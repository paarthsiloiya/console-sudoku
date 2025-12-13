import sys
import time
from src.ui import UI
from src.game_logic import SudokuGame
from src.input_handler import InputHandler
from src.constants import *

def main():
    ui = UI()
    game = SudokuGame()
    input_handler = InputHandler()
    
    # Intro
    ui.draw_intro()
    input_handler.wait_for_key()
    
    while True:
        # Menu
        ui.draw_menu()
        
        difficulty = None
        loaded = False
        while not difficulty and not loaded:
            action = input_handler.get_action()
            if action:
                type, val = action
                if type == 'number':
                    if val == 1:
                        difficulty = DIFFICULTY_EASY
                    elif val == 2:
                        difficulty = DIFFICULTY_MODERATE
                    elif val == 3:
                        difficulty = DIFFICULTY_HARD
                    elif val == 4:
                        if game.load_game():
                            loaded = True
                elif type == 'quit':
                    sys.exit()
            time.sleep(0.05)
        
        if not loaded:
            game.start_new_game(difficulty)
            
        mode = MODE_PLAY
        
        # Initial Draw
        ui.draw_board(game, mode)
        ui.update_status(game, mode)
        
        last_timer_update = 0
        
        # Game Loop
        while not game.game_over:
            current_time = time.time()
            
            # Update Timer
            if current_time - last_timer_update >= 1.0:
                ui.update_timer(game)
                last_timer_update = current_time
            
            action = input_handler.get_action()
            if action:
                type, val = action
                
                if type == 'quit':
                    ui.show_cursor()
                    sys.exit()
                elif type == 'move':
                    old_r, old_c = game.cursor_pos
                    game.move_cursor(val)
                    new_r, new_c = game.cursor_pos
                    # Update old and new cells
                    ui.update_cell(game, old_r, old_c, mode)
                    ui.update_cell(game, new_r, new_c, mode)
                elif type == 'toggle_mode':
                    mode = MODE_CANDIDATES if mode == MODE_PLAY else MODE_PLAY
                    # Update cursor cell color (it changes based on mode)
                    r, c = game.cursor_pos
                    ui.update_cell(game, r, c, mode)
                    ui.update_status(game, mode)
                elif type == 'number':
                    r, c = game.cursor_pos
                    if mode == MODE_PLAY:
                        if game.set_number(val):
                            ui.update_cell(game, r, c, mode)
                    else:
                        if game.toggle_candidate(val):
                            ui.update_cell(game, r, c, mode)
                elif type == 'submit':
                    game.validate_board()
                    # Full redraw to show errors
                    ui.draw_board(game, mode)
                    ui.update_status(game, mode)
                elif type == 'save':
                    game.save_game()
                    # Maybe show a "Saved" message?
                elif type == 'clear':
                    r, c = game.cursor_pos
                    game.set_number(0)
                    ui.update_cell(game, r, c, mode)
            
            time.sleep(0.05)
                
        # Game Over
        ui.draw_board(game, mode)
        ui.show_cursor()
        print("\nPress any key to return to menu...")
        input_handler.wait_for_key()
        game.is_running = False

if __name__ == "__main__":
    main()
