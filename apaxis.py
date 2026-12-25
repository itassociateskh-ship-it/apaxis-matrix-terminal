#!/usr/bin/env python3
"""APAXIS HOSPITALS - Matrix Green Terminal Animation. No third-party packages."""
import os
import random
import shutil
import sys
import time

GREEN = "\033[92m"
BRIGHT = "\033[1;92m"
DIM = "\033[2;32m"
RESET = "\033[0m"
CLEAR = "\033[2J\033[H"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"

LOGO = [
    "    ___    ____   ___   ___  _____  _____ ",
    "   /   |  / __ \\ /   | /   |/ ___/ / ___/ ",
    "  / /| | / /_/ // /| |/ /| |\\__ \\  \\__ \\  ",
    " / ___ |/ ____// ___ / ___ |___/ /____/  ",
    "/_/  |_/_/    /_/  |_/_/  |_/____/       ",
]
CHARS = "アカサタナハマヤラワ012345789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def terminal_size():
    size = shutil.get_terminal_size((80, 24))
    return max(50, size.columns), max(18, size.lines)

def center(text, width):
    return text.center(width)

def matrix_rain(duration=5):
    width, height = terminal_size()
    drops = [random.randint(-height, 0) for _ in range(width)]
    end = time.time() + duration
    sys.stdout.write(HIDE_CURSOR)
    try:
        while time.time() < end:
            frame = [[" " for _ in range(width)] for _ in range(height)]
            for x in range(width):
                y = drops[x]
                for trail in range(5):
                    yy = y - trail
                    if 0 <= yy < height:
                        frame[yy][x] = random.choice(CHARS)
                drops[x] += random.choice((0, 1, 1, 1))
                if drops[x] > height + random.randint(1, 10):
                    drops[x] = random.randint(-height, 0)
            sys.stdout.write(CLEAR)
            for y, line in enumerate(frame):
                color = BRIGHT if y == 0 else DIM
                sys.stdout.write(color + "".join(line) + RESET + "\n")
            sys.stdout.flush()
            time.sleep(0.065)
    finally:
        sys.stdout.write(SHOW_CURSOR + RESET)

def show_logo():
    width, _ = terminal_size()
    sys.stdout.write(CLEAR + HIDE_CURSOR)
    try:
        for i in range(1, len(LOGO) + 1):
            sys.stdout.write(CLEAR + "\n")
            for line in LOGO[:i]:
                print(BRIGHT + center(line, width) + RESET)
            sys.stdout.flush()
            time.sleep(0.18)

        print()
        print(BRIGHT + center("A P A X I S   H O S P I T A L S", width) + RESET)
        print(DIM + center("CARE  •  COMPASSION  •  COMMITMENT", width) + RESET)
        print()
        tagline = "WELCOME TO APAXIS HOSPITALS"
        for n in range(1, len(tagline) + 1):
            sys.stdout.write("\r" + GREEN + center(tagline[:n], width) + RESET)
            sys.stdout.flush()
            time.sleep(0.045)
        print("\n")
        print(DIM + center("SYSTEM ONLINE  |  MATRIX DISPLAY ACTIVE", width) + RESET)
        print(DIM + center("Press Ctrl+C to exit", width) + RESET)
        time.sleep(3)
    finally:
        sys.stdout.write(SHOW_CURSOR + RESET)

def main():
    try:
        os.system("")  # Helps enable ANSI escape support in Windows terminals.
        print(BRIGHT + "INITIALIZING APAXIS TERMINAL..." + RESET)
        time.sleep(0.7)
        matrix_rain(5)
        show_logo()
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write(SHOW_CURSOR + RESET + "\n")
        print(GREEN + "APAXIS HOSPITALS - SESSION ENDED" + RESET)

if __name__ == "__main__":
    main()
