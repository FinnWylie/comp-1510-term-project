"""
Findlay Wylie COMP-1510 Term Project
"""
import time

from add_character_to_map import add_character_to_map
from board_generator import board_generator
from story_text_output import print_basic_tutorial, print_intro_text
from movement import move_character
from actions import get_desired_action, do_action, get_speed


# trips_completed = 0  # 1 = lvl 2, 2 = lvl 3, 3 = lvl 4, 5 = win
# ship_level = 1  # lvl1 just move (sm trip), lvl2 dive (md trip), lvl3 speed(lg trip), lvl4 more speed (2 trip) win


# maybe I make a tutorial mission outside the main gameplay loop, could have it as a game mode, same with infinite ver
def game():
    board = board_generator()
    character = make_character('a')
    ship_name = get_new_ship_name()
    character = make_character(ship_name)
    print_basic_tutorial()
    print_intro_text()
    final_boss = False
    add_character_to_map(character)
    while True:
        if character["trips_completed"] == 5:
            final_boss = True
        if character['speed'] == 0:
            next_action = get_desired_action(board, character)
            do_action(next_action[1], character, board)  # north, south, east, west, dive, surface, dock, help, speed
        else:
            if not move_character(character, board):  # will call check for collision
                break  # move character returns false if the player dies, break exits the game.
            time.sleep(0.5)
            do_action(get_speed(board, character)[1], character, board)
    # direction = update_move_direction()  # could be called by do action?


# TODO - Complete docstrings
# TODO - Complete doctests
# TODO - Complete unittests
def get_new_ship_name():
    """
    Returns an input string from the user as a spacecraft name.

    After asking for input, the function confirms with the player that they still want to name their spacecraft the
    name they inputted.

    :postcondition: Returns a string of exactly what the user inputs after confirmation
    :return: An unformatted string
    """
    unconfirmed_name = True
    while unconfirmed_name:
        spacecraft_name = input("Choose a name for your spacecraft: ")
        if input(f'Enter \'yes\' to name your spacecraft \'{spacecraft_name}\'\n').lower().strip() == "yes":
            return spacecraft_name
        else:
            continue
    return None


# TODO - Complete docstrings
# TODO - Complete doctests
# TODO - Complete unittests
# TODO - check if this function needs doctests or unit tests
# TODO - Ask about issue of doctest not working without going over line length limit
def make_character(ship_name):
    """
    Returns a dictionary with key-value pairs of all the player information needed over the game.

    Data contained is: player level (as an int), player location (as a tuple), ship hit points (as an int),
    current speed (as an int), current direction (as a string), current dimension (as overworld = True/False),
    ship name (as a string).

    :param ship_name: A string that is the name of the player's spacecraft
    :precondition: ship_name must be a string
    :precondition: ship_name must contain at least 1 character
    :postcondition: returns a dictionary containing important player information with starting values
    :return: a dictionary of length 7
    """
    return {'ship_level': 4, 'location': (14, 18), 'speed': 0, 'direction': 'north', 'overworld': True,
            'ship_name': ship_name, 'trips_completed': 0}


def main():
    """
    Drive the program.
    """
    game()


if __name__ == '__main__':
    main()

# timing input window from player for player
