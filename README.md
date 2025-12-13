# Console Sudoku

A modern, feature-rich console-based implementation of Sudoku written in Python. Experience the classic puzzle game with a clean interface, intuitive controls, and helpful tools like candidate notes and solution validation.

## Features

*   **Modern Console UI**: Utilizes high-quality box drawing characters, `colorama` for colors, and `bext` for smooth, flicker-free rendering.
*   **Infinite Puzzles**: Generates unique puzzles on the fly for three difficulty levels: Easy, Moderate, and Hard.
*   **Game Timer**: Tracks your solving time in real-time.
*   **Save & Load**: Save your progress at any time and resume later from the main menu.
*   **Candidates Mode**: Toggle "pencil marks" to note down potential numbers for each cell using superscript characters (e.g., ¹²³).
*   **Smart Validation**: Submit your solution to check for errors. Incorrect entries are highlighted in red.
*   **Intuitive Controls**: Navigate with arrow keys and interact using simple keyboard shortcuts.
*   **Visual Feedback**: Distinct colors for fixed numbers, user entries, selected cells, and different modes.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/yourusername/console-sudoku.git
    cd console-sudoku
    ```

2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the game using Python:

```bash
python main.py
```

Follow the on-screen instructions to select a difficulty level and start playing.

## Controls

| Key | Action |
| :--- | :--- |
| **Arrow Keys** | Move the cursor around the board |
| **1-9** | Fill a cell (Normal Mode) or toggle a candidate (Candidates Mode) |
| **c** | Toggle between **Normal** and **Candidates** mode |
| **s** | Submit solution / Check for errors |
| **w** | Save the current game |
| **Backspace / 0 / d** | Clear the current cell |
| **q** | Quit the game |

## Future Improvements

*   **Hint System**: Provide intelligent hints (e.g., "Look for a naked single in row 3").
*   **Mouse Support**: Allow clicking on cells to select them (terminal dependent).
*   **Themes**: Customizable color schemes.
*   **High Scores**: Track best times for each difficulty level.

## License

This project is open source and available under the [MIT License](LICENSE).
