import os
import sys
import bext
from colorama import init, Fore, Back, Style
from .constants import *

init(autoreset=True)

class UI:
    def __init__(self):
        self.timer_line = 0
        self.board_start_line = 1
        self.status_line = 41
        if os.name == 'nt':
            os.system('mode con: cols=80 lines=50')

    def hide_cursor(self):
        bext.hide_cursor()

    def show_cursor(self):
        bext.show_cursor()

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_centered(self, text, width=80, color=Fore.WHITE):
        print(color + text.center(width))

    def draw_intro(self):
        self.clear_screen()
        print(COLOR_INTRO)
        print(r"""
   _____           __      __          
  / ___/__  ______/ /___  / /____  __  
  \__ \/ / / / __  / __ \/ //_/ / / /  
 ___/ / /_/ / /_/ / /_/ / ,< / /_/ /   
/____/\__,_/\__,_/\____/_/|_|\__,_/    
                                       
        """)
        self.print_centered("Welcome to Console Sudoku!", color=Fore.CYAN)
        self.print_centered("Experience the classic game with a modern touch.", color=Fore.CYAN)
        print("\n")
        self.print_centered("Press any key to start...", color=Fore.YELLOW)

    def draw_menu(self):
        self.clear_screen()
        self.print_centered("SELECT DIFFICULTY", color=Fore.CYAN)
        print("\n")
        self.print_centered(f"1. {DIFFICULTY_EASY}", color=Fore.GREEN)
        self.print_centered(f"2. {DIFFICULTY_MODERATE}", color=Fore.YELLOW)
        self.print_centered(f"3. {DIFFICULTY_HARD}", color=Fore.RED)
        if os.path.exists('savegame.json'):
            self.print_centered("4. Load Game", color=Fore.MAGENTA)
        print("\n")
        self.print_centered("Press 1, 2, 3, or 4 to select.", color=Fore.WHITE)

    def draw_board(self, game, mode=MODE_PLAY):
        self.clear_screen()
        self.hide_cursor()
        
        # Timer
        self.update_timer(game)

        # Top Border
        self._print_border_line(BOX_TL_HEAVY, BOX_H_HEAVY, BOX_T_HEAVY, BOX_T_MIXED, BOX_TR_HEAVY)

        for r in range(9):
            # We need 3 lines per row for candidates/big numbers
            for sub_row in range(3):
                line = ""
                # Left Border
                line += BOX_V_HEAVY
                
                for c in range(9):
                    # Determine cell content
                    cell_content = self._get_cell_content(game, r, c, sub_row)
                    
                    # Determine cell color
                    color = self._get_cell_color(game, r, c, mode)
                    
                    line += color + cell_content + COLOR_RESET
                    
                    # Right Border for cell
                    if (c + 1) % 3 == 0:
                        line += BOX_V_HEAVY
                    else:
                        line += BOX_V
                
                print(line)

            # Bottom Border for row
            if r == 8:
                self._print_border_line(BOX_BL_HEAVY, BOX_H_HEAVY, BOX_B_HEAVY, BOX_B_MIXED, BOX_BR_HEAVY)
            elif (r + 1) % 3 == 0:
                self._print_border_line(BOX_L_HEAVY, BOX_H_HEAVY, BOX_C_HEAVY, BOX_C_MIXED_H, BOX_R_HEAVY)
            else:
                self._print_border_line(BOX_L_MIXED, BOX_H, BOX_C_MIXED_V, BOX_C, BOX_R_MIXED)

        self._print_controls(game)

    def update_timer(self, game):
        bext.goto(0, self.timer_line)
        elapsed = int(game.get_elapsed_time())
        minutes = elapsed // 60
        seconds = elapsed % 60
        timer_str = f"Time: {minutes:02d}:{seconds:02d}"
        print(Fore.YELLOW + timer_str.center(63) + COLOR_RESET, end='\n')
        sys.stdout.flush()

    def update_cell(self, game, r, c, mode=MODE_PLAY):
        # Calculate position
        # Row start line: 1 (timer) + 1 (top border) + r * 4
        start_y = 2 + r * 4
        # Col start x: 1 (left border) + c * 8
        start_x = 1 + c * 8
        
        for sub_row in range(3):
            bext.goto(start_x, start_y + sub_row)
            cell_content = self._get_cell_content(game, r, c, sub_row)
            color = self._get_cell_color(game, r, c, mode)
            print(color + cell_content + COLOR_RESET, end='')
        sys.stdout.flush()

    def update_status(self, game, mode):
        # Status is printed after controls.
        bext.goto(0, self.status_line)
        status_color = COLOR_CANDIDATE if mode == MODE_CANDIDATES else COLOR_SUCCESS
        mode_str = "CANDIDATES" if mode == MODE_CANDIDATES else "NORMAL"
        # Clear line first?
        print(f"Mode: {status_color}{mode_str}{COLOR_RESET} | Difficulty: {game.difficulty}".ljust(60), end='')
        sys.stdout.flush()

    def _print_border_line(self, start, mid, cross_heavy, cross_light, end):
        line = start
        for i in range(9):
            line += mid * 7
            if i == 8:
                line += end
            elif (i + 1) % 3 == 0:
                line += cross_heavy
            else:
                line += cross_light
        print(line)

    def _get_cell_content(self, game, r, c, sub_row):
        val = game.current_board[r][c]
        if val != 0:
            # Draw number
            if sub_row == 1:
                return f"   {val}   "
            else:
                return "       "
        else:
            # Draw candidates
            candidates = game.candidates[r][c]
            row_candidates = []
            start = sub_row * 3 + 1
            for i in range(start, start + 3):
                if i in candidates:
                    row_candidates.append(SUPERSCRIPTS[i])
                else:
                    row_candidates.append(" ")
            return " " + " ".join(row_candidates) + " "

    def _get_cell_color(self, game, r, c, mode=MODE_PLAY):
        if [r, c] == game.cursor_pos:
            if mode == MODE_CANDIDATES:
                return COLOR_NUMBER_SELECTED_CANDIDATE
            return COLOR_NUMBER_SELECTED
        
        if (r, c) in game.errors:
            return COLOR_ERROR_BG
        
        if game.is_fixed(r, c):
            return COLOR_NUMBER_FIXED
        
        if game.current_board[r][c] != 0:
            return COLOR_NUMBER_USER
        
        return COLOR_CANDIDATE

    def _print_controls(self, game):
        print("Controls:")
        print("Arrow Keys: Move | 1-9: Fill/Note | c: Toggle Candidates Mode | Backspace: Clear")
        print("s: Submit/Check | w: Save Game | q: Quit")
        if game.game_over:
            print(COLOR_SUCCESS + "\nCONGRATULATIONS! PUZZLE SOLVED!" + COLOR_RESET)
