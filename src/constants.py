from colorama import Fore, Back, Style

# Colors
COLOR_BORDER = Fore.CYAN
COLOR_NUMBER_FIXED = Fore.WHITE
COLOR_NUMBER_USER = Fore.GREEN
COLOR_NUMBER_SELECTED = Back.BLUE + Fore.WHITE
COLOR_NUMBER_SELECTED_CANDIDATE = Back.MAGENTA + Fore.WHITE
COLOR_CANDIDATE = Fore.YELLOW
COLOR_ERROR = Fore.RED
COLOR_ERROR_BG = Back.RED + Fore.WHITE
COLOR_SUCCESS = Fore.GREEN
COLOR_RESET = Style.RESET_ALL
COLOR_INTRO = Fore.MAGENTA

# Superscripts for candidates
SUPERSCRIPTS = {
    1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵',
    6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹'
}

# Box Drawing Characters
# Light
BOX_H = '─'
BOX_V = '│'
BOX_TL = '┌'
BOX_TR = '┐'
BOX_BL = '└'
BOX_BR = '┘'
BOX_T = '┬'
BOX_B = '┴'
BOX_L = '├'
BOX_R = '┤'
BOX_C = '┼'

# Heavy (for outer border or 3x3 boxes)
BOX_H_HEAVY = '━'
BOX_V_HEAVY = '┃'
BOX_TL_HEAVY = '┏'
BOX_TR_HEAVY = '┓'
BOX_BL_HEAVY = '┗'
BOX_BR_HEAVY = '┛'
BOX_T_HEAVY = '┳'
BOX_B_HEAVY = '┻'
BOX_L_HEAVY = '┣'
BOX_R_HEAVY = '┫'
BOX_C_HEAVY = '╋'

# Mixed Weights
BOX_L_MIXED = '┠' # Vertical Heavy, Horizontal Light
BOX_R_MIXED = '┨' # Vertical Heavy, Horizontal Light
BOX_T_MIXED = '┯' # Horizontal Heavy, Vertical Light Down
BOX_B_MIXED = '┷' # Horizontal Heavy, Vertical Light Up
BOX_C_MIXED_H = '┿' # Horizontal Heavy, Vertical Light
BOX_C_MIXED_V = '╂' # Vertical Heavy, Horizontal Light

# Difficulty Levels
DIFFICULTY_EASY = 'Easy'
DIFFICULTY_MODERATE = 'Moderate'
DIFFICULTY_HARD = 'Hard'

# Game Modes
MODE_PLAY = 'play'
MODE_CANDIDATES = 'candidates'

# Key Mappings (for Windows msvcrt)
KEY_UP = 72
KEY_DOWN = 80
KEY_LEFT = 75
KEY_RIGHT = 77
KEY_ENTER = 13
KEY_BACKSPACE = 8
KEY_ESCAPE = 27
