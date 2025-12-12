import sys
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
        while not difficulty:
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
                elif type == 'quit':
                    sys.exit()
        
        game.start_new_game(difficulty)
        mode = MODE_PLAY
        
        # Game Loop
        while not game.game_over:
            ui.draw_board(game, mode)
            
            # Print Status Line
            status_color = COLOR_CANDIDATE if mode == MODE_CANDIDATES else COLOR_SUCCESS
            mode_str = "CANDIDATES" if mode == MODE_CANDIDATES else "NORMAL"
            print(f"\nMode: {status_color}{mode_str}{COLOR_RESET} | Difficulty: {difficulty}")
            
            action = input_handler.get_action()
            if not action:
                continue
                
            type, val = action
            
            if type == 'quit':
                sys.exit()
            elif type == 'move':
                game.move_cursor(val)
            elif type == 'toggle_mode':
                mode = MODE_CANDIDATES if mode == MODE_PLAY else MODE_PLAY
            elif type == 'number':
                if mode == MODE_PLAY:
                    game.set_number(val)
                else:
                    game.toggle_candidate(val)
            elif type == 'submit':
                game.validate_board()
            elif type == 'clear':
                # Clear number or candidates?
                # If cell has number, clear number.
                # If cell is empty, maybe clear candidates?
                # For now, set_number(0) clears number.
                # Let's make clear remove number if present, else clear candidates?
                # game.set_number(0) handles clearing number.
                # Let's just use set_number(0) which clears the cell.
                game.set_number(0)
                
        # Game Over
        ui.draw_board(game, mode)
        print("\nPress any key to return to menu...")
        input_handler.wait_for_key()

if __name__ == "__main__":
    main()
