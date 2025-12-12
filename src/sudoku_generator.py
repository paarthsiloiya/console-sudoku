import random
from .constants import DIFFICULTY_EASY, DIFFICULTY_MODERATE, DIFFICULTY_HARD

class SudokuGenerator:
    def __init__(self):
        self.board = [[0 for _ in range(9)] for _ in range(9)]

    def generate(self, difficulty):
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        
        # Fill diagonal 3x3 matrices
        self._fill_diagonal()
        
        # Fill remaining blocks
        self._fill_remaining(0, 3)
        
        # Remove digits to make a puzzle
        self._remove_digits(difficulty)
        
        return [row[:] for row in self.board]

    def _fill_diagonal(self):
        for i in range(0, 9, 3):
            self._fill_box(i, i)

    def _unused_in_box(self, row_start, col_start, num):
        for i in range(3):
            for j in range(3):
                if self.board[row_start + i][col_start + j] == num:
                    return False
        return True

    def _fill_box(self, row, col):
        num = 0
        for i in range(3):
            for j in range(3):
                while True:
                    num = random.randint(1, 9)
                    if self._unused_in_box(row, col, num):
                        break
                self.board[row + i][col + j] = num

    def _check_safe(self, i, j, num):
        return (self._unused_in_row(i, num) and
                self._unused_in_col(j, num) and
                self._unused_in_box(i - i % 3, j - j % 3, num))

    def _unused_in_row(self, i, num):
        for j in range(9):
            if self.board[i][j] == num:
                return False
        return True

    def _unused_in_col(self, j, num):
        for i in range(9):
            if self.board[i][j] == num:
                return False
        return True

    def _fill_remaining(self, i, j):
        if j >= 9 and i < 8:
            i = i + 1
            j = 0
        if i >= 9 and j >= 9:
            return True
        if i < 3:
            if j < 3:
                j = 3
        elif i < 6:
            if j == (i // 3) * 3:
                j = j + 3
        else:
            if j == 6:
                i = i + 1
                j = 0
                if i >= 9:
                    return True

        for num in range(1, 10):
            if self._check_safe(i, j, num):
                self.board[i][j] = num
                if self._fill_remaining(i, j + 1):
                    return True
                self.board[i][j] = 0
        return False

    def _remove_digits(self, difficulty):
        if difficulty == DIFFICULTY_EASY:
            count = 40 # Keep 40
        elif difficulty == DIFFICULTY_MODERATE:
            count = 30 # Keep 30
        else:
            count = 25 # Keep 25
            
        attempts = 81 - count
        while attempts > 0:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            if self.board[row][col] != 0:
                self.board[row][col] = 0
                attempts -= 1

    def get_solution(self, puzzle):
        # Create a copy to solve
        board_copy = [row[:] for row in puzzle]
        self._solve(board_copy)
        return board_copy

    def _solve(self, board):
        empty = self._find_empty(board)
        if not empty:
            return True
        row, col = empty

        for num in range(1, 10):
            if self._is_safe(board, row, col, num):
                board[row][col] = num
                if self._solve(board):
                    return True
                board[row][col] = 0
        return False

    def _find_empty(self, board):
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    return (i, j)
        return None

    def _is_safe(self, board, row, col, num):
        # Check row
        for x in range(9):
            if board[row][x] == num:
                return False
        # Check col
        for x in range(9):
            if board[x][col] == num:
                return False
        # Check box
        start_row = row - row % 3
        start_col = col - col % 3
        for i in range(3):
            for j in range(3):
                if board[i + start_row][j + start_col] == num:
                    return False
        return True
