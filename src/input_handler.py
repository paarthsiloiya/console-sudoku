import msvcrt
from .constants import *

class InputHandler:
    def __init__(self):
        pass

    def get_action(self):
        # Returns (action_type, value)
        # action_type: 'move', 'number', 'clear', 'quit', 'toggle_mode', 'select', 'submit', 'save'
        
        if not msvcrt.kbhit():
            return None

        key = msvcrt.getch()
        
        # Handle special keys (arrows)
        if key == b'\xe0':
            key = msvcrt.getch()
            if ord(key) == KEY_UP:
                return ('move', (-1, 0))
            elif ord(key) == KEY_DOWN:
                return ('move', (1, 0))
            elif ord(key) == KEY_LEFT:
                return ('move', (0, -1))
            elif ord(key) == KEY_RIGHT:
                return ('move', (0, 1))
        
        # Handle regular keys
        try:
            char = key.decode('utf-8').lower()
        except:
            return None

        if char == 'q':
            return ('quit', None)
        elif char in '123456789':
            return ('number', int(char))
        elif char == 'c':
            return ('toggle_mode', None)
        elif char == 's':
            return ('submit', None)
        elif char == 'w':
            return ('save', None)
        elif ord(key) == KEY_BACKSPACE or char == '0' or char == 'd': # d for delete
            return ('clear', None)
        elif ord(key) == KEY_ENTER:
            return ('select', None) # Maybe for menu selection
        
        return None

    def wait_for_key(self):
        return msvcrt.getch()
