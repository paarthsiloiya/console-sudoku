from .sudoku_generator import SudokuGenerator

class SudokuGame:
    def __init__(self):
        self.generator = SudokuGenerator()
        self.original_board = []
        self.current_board = []
        self.solution = []
        self.candidates = [[set() for _ in range(9)] for _ in range(9)]
        self.cursor_pos = [0, 0] # row, col
        self.game_over = False
        self.difficulty = None
        self.errors = set()

    def start_new_game(self, difficulty):
        self.difficulty = difficulty
        self.original_board = self.generator.generate(difficulty)
        self.current_board = [row[:] for row in self.original_board]
        self.solution = self.generator.get_solution(self.original_board)
        self.candidates = [[set() for _ in range(9)] for _ in range(9)]
        self.cursor_pos = [0, 0]
        self.game_over = False
        self.errors = set()

    def move_cursor(self, direction):
        dr, dc = direction
        new_r = max(0, min(8, self.cursor_pos[0] + dr))
        new_c = max(0, min(8, self.cursor_pos[1] + dc))
        self.cursor_pos = [new_r, new_c]

    def set_number(self, number):
        r, c = self.cursor_pos
        # Cannot change original numbers
        if self.original_board[r][c] != 0:
            return False
        
        # If setting the same number, clear it
        if self.current_board[r][c] == number:
            self.current_board[r][c] = 0
        else:
            self.current_board[r][c] = number
            # Clear candidates in this cell if a number is placed
            self.candidates[r][c].clear()
            # Clear error if overwriting
            if (r, c) in self.errors:
                self.errors.remove((r, c))
        
        # Only check win if board is full, but we don't auto-win on every move unless full
        # Actually, let's just check if full and correct.
        if self.is_board_full():
             self.check_win()
        return True

    def validate_board(self):
        self.errors.clear()
        is_correct = True
        for r in range(9):
            for c in range(9):
                val = self.current_board[r][c]
                if val != 0 and val != self.solution[r][c]:
                    self.errors.add((r, c))
                    is_correct = False
        
        if is_correct and self.is_board_full():
            self.game_over = True
            return True
        return False

    def is_board_full(self):
        for r in range(9):
            for c in range(9):
                if self.current_board[r][c] == 0:
                    return False
        return True

    def toggle_candidate(self, number):
        r, c = self.cursor_pos
        # Cannot add candidates to filled cells (original or user filled)
        if self.current_board[r][c] != 0:
            return False
        
        if number in self.candidates[r][c]:
            self.candidates[r][c].remove(number)
        else:
            self.candidates[r][c].add(number)
        return True

    def check_win(self):
        for r in range(9):
            for c in range(9):
                if self.current_board[r][c] != self.solution[r][c]:
                    return False
        self.game_over = True
        return True

    def is_fixed(self, r, c):
        return self.original_board[r][c] != 0
