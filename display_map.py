"""
When run, this file prints display_map.txt to the screen every second, clearing the console just before it does so.
This code will NOT execute as expected on a non macOS operating system.
"""

import os
import time


def main():
    """
    Drive the program.
    """
    while True:
        os.system("clear")  # clear the console for the new map
        with open('./maps/display_map.txt', 'r') as display_map:
            print(display_map.read())
        time.sleep(1)


if __name__ == '__main__':
    main()
