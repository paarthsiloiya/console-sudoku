import os
import sys
from colorama import init, Fore, Back, Style
from .constants import *

init(autoreset=True)

class UI:
    def __init__(self):
        pass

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
        print("\n")
        self.print_centered("Press 1, 2, or 3 to select.", color=Fore.WHITE)

    def draw_board(self, game, mode=MODE_PLAY):
        self.clear_screen()
        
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
        print("\nControls:")
        print("Arrow Keys: Move | 1-9: Fill/Note | c: Toggle Candidates Mode | Backspace: Clear | s: Submit/Check | q: Quit")
        if game.game_over:
            print(COLOR_SUCCESS + "\nCONGRATULATIONS! PUZZLE SOLVED!" + COLOR_RESET)
