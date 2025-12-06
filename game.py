"""
Findlay Wylie COMP-1510 Term Project
"""
import time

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
    # ship_name = get_new_ship_name()
    # character = make_character(ship_name)
    # print_basic_tutorial()
    # print_intro_text()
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


# # TODO - check if this function needs doctests or unit tests
# def make_board():
#     return {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (3, 0): 'spaceport', (4, 0): 'empty', (5, 0): 'empty',
#             (6, 0): 'empty', (7, 0): 'empty', (8, 0): 'empty', (9, 0): 'empty', (10, 0): 'empty', (11, 0): 'empty',
#             (12, 0): 'empty', (13, 0): 'empty', (14, 0): 'empty', (15, 0): 'empty', (16, 0): 'empty', (17, 0): 'empty',
#             (18, 0): 'empty', (19, 0): 'empty', (0, 1): 'empty', (1, 1): 'empty', (2, 1): 'empty', (3, 1): 'empty',
#             (4, 1): 'empty', (5, 1): 'empty', (6, 1): 'empty', (7, 1): 'empty', (8, 1): 'planet', (9, 1): 'planet',
#             (10, 1): 'empty', (11, 1): 'empty', (12, 1): 'empty', (13, 1): 'empty', (14, 1): 'empty', (15, 1): 'empty',
#             (16, 1): 'empty', (17, 1): 'empty', (18, 1): 'empty', (19, 1): 'empty', (0, 2): 'empty', (1, 2): 'empty',
#             (2, 2): 'empty', (3, 2): 'empty', (4, 2): 'empty', (5, 2): 'empty', (6, 2): 'empty', (7, 2): 'empty',
#             (8, 2): 'planet', (9, 2): 'spaceport', (10, 2): 'empty', (11, 2): 'empty', (12, 2): 'empty',
#             (13, 2): 'empty', (14, 2): 'empty', (15, 2): 'empty', (16, 2): 'empty', (17, 2): 'empty', (18, 2): 'empty',
#             (19, 2): 'empty', (0, 3): 'empty', (1, 3): 'empty', (2, 3): 'empty', (3, 3): 'empty', (4, 3): 'empty',
#             (5, 3): 'empty', (6, 3): 'empty', (7, 3): 'empty', (8, 3): 'empty', (9, 3): 'empty', (10, 3): 'empty',
#             (11, 3): 'empty', (12, 3): 'empty', (13, 3): 'empty', (14, 3): 'empty', (15, 3): 'empty', (16, 3): 'empty',
#             (17, 3): 'empty', (18, 3): 'empty', (19, 3): 'empty', (0, 4): 'empty', (1, 4): 'empty', (2, 4): 'empty',
#             (3, 4): 'empty', (4, 4): 'empty', (5, 4): 'empty', (6, 4): 'empty', (7, 4): 'empty', (8, 4): 'empty',
#             (9, 4): 'empty', (10, 4): 'empty', (11, 4): 'empty', (12, 4): 'empty', (13, 4): 'empty', (14, 4): 'empty',
#             (15, 4): 'empty', (16, 4): 'empty', (17, 4): 'empty', (18, 4): 'empty', (19, 4): 'empty', (0, 5): 'empty',
#             (1, 5): 'empty', (2, 5): 'empty', (3, 5): 'empty', (4, 5): 'empty', (5, 5): 'empty', (6, 5): 'empty',
#             (7, 5): 'empty', (8, 5): 'empty', (9, 5): 'empty', (10, 5): 'empty', (11, 5): 'empty', (12, 5): 'empty',
#             (13, 5): 'empty', (14, 5): 'empty', (15, 5): 'empty', (16, 5): 'empty', (17, 5): 'empty', (18, 5): 'empty',
#             (19, 5): 'empty', (0, 6): 'empty', (1, 6): 'empty', (2, 6): 'empty', (3, 6): 'empty', (4, 6): 'empty',
#             (5, 6): 'empty', (6, 6): 'empty', (7, 6): 'empty', (8, 6): 'empty', (9, 6): 'empty', (10, 6): 'empty',
#             (11, 6): 'empty', (12, 6): 'empty', (13, 6): 'empty', (14, 6): 'planet', (15, 6): 'planet',
#             (16, 6): 'empty', (17, 6): 'empty', (18, 6): 'empty', (19, 6): 'empty', (0, 7): 'spaceport',
#             (1, 7): 'empty', (2, 7): 'empty', (3, 7): 'empty', (4, 7): 'empty', (5, 7): 'empty', (6, 7): 'empty',
#             (7, 7): 'empty', (8, 7): 'empty', (9, 7): 'sun', (10, 7): 'sun', (11, 7): 'empty', (12, 7): 'empty',
#             (13, 7): 'empty', (14, 7): 'planet', (15, 7): 'planet', (16, 7): 'empty', (17, 7): 'empty',
#             (18, 7): 'empty', (19, 7): 'empty', (0, 8): 'empty', (1, 8): 'empty', (2, 8): 'planet', (3, 8): 'empty',
#             (4, 8): 'empty', (5, 8): 'empty', (6, 8): 'empty', (7, 8): 'empty', (8, 8): 'sun', (9, 8): 'sun',
#             (10, 8): 'sun', (11, 8): 'sun', (12, 8): 'empty', (13, 8): 'empty', (14, 8): 'empty', (15, 8): 'empty',
#             (16, 8): 'empty', (17, 8): 'empty', (18, 8): 'empty', (19, 8): 'empty', (0, 9): 'empty', (1, 9): 'planet',
#             (2, 9): 'planet', (3, 9): 'planet', (4, 9): 'empty', (5, 9): 'empty', (6, 9): 'empty', (7, 9): 'sun',
#             (8, 9): 'sun', (9, 9): 'sun', (10, 9): 'sun', (11, 9): 'sun', (12, 9): 'sun', (13, 9): 'empty',
#             (14, 9): 'empty', (15, 9): 'empty', (16, 9): 'empty', (17, 9): 'empty', (18, 9): 'empty', (19, 9): 'empty',
#             (0, 10): 'empty', (1, 10): 'empty', (2, 10): 'planet', (3, 10): 'empty', (4, 10): 'empty', (5, 10): 'empty',
#             (6, 10): 'empty', (7, 10): 'sun', (8, 10): 'sun', (9, 10): 'sun', (10, 10): 'sun', (11, 10): 'sun',
#             (12, 10): 'sun', (13, 10): 'empty', (14, 10): 'empty', (15, 10): 'empty', (16, 10): 'empty',
#             (17, 10): 'empty', (18, 10): 'empty', (19, 10): 'empty', (0, 11): 'empty', (1, 11): 'empty',
#             (2, 11): 'empty', (3, 11): 'empty', (4, 11): 'empty', (5, 11): 'empty', (6, 11): 'empty', (7, 11): 'empty',
#             (8, 11): 'sun', (9, 11): 'sun', (10, 11): 'sun', (11, 11): 'sun', (12, 11): 'empty', (13, 11): 'empty',
#             (14, 11): 'empty', (15, 11): 'empty', (16, 11): 'empty', (17, 11): 'empty', (18, 11): 'empty',
#             (19, 11): 'empty', (0, 12): 'empty', (1, 12): 'empty', (2, 12): 'empty', (3, 12): 'empty', (4, 12): 'empty',
#             (5, 12): 'empty', (6, 12): 'empty', (7, 12): 'empty', (8, 12): 'empty', (9, 12): 'sun', (10, 12): 'sun',
#             (11, 12): 'empty', (12, 12): 'empty', (13, 12): 'spaceport', (14, 12): 'empty', (15, 12): 'empty',
#             (16, 12): 'empty', (17, 12): 'empty', (18, 12): 'empty', (19, 12): 'empty', (0, 13): 'empty',
#             (1, 13): 'empty', (2, 13): 'empty', (3, 13): 'empty', (4, 13): 'empty', (5, 13): 'empty', (6, 13): 'empty',
#             (7, 13): 'empty', (8, 13): 'empty', (9, 13): 'empty', (10, 13): 'empty', (11, 13): 'empty',
#             (12, 13): 'empty', (13, 13): 'empty', (14, 13): 'empty', (15, 13): 'empty', (16, 13): 'empty',
#             (17, 13): 'empty', (18, 13): 'empty', (19, 13): 'empty', (0, 14): 'empty', (1, 14): 'rings',
#             (2, 14): 'rings', (3, 14): 'rings', (4, 14): 'rings', (5, 14): 'empty', (6, 14): 'empty', (7, 14): 'empty',
#             (8, 14): 'empty', (9, 14): 'empty', (10, 14): 'empty', (11, 14): 'empty', (12, 14): 'empty',
#             (13, 14): 'empty', (14, 14): 'empty', (15, 14): 'empty', (16, 14): 'empty', (17, 14): 'empty',
#             (18, 14): 'empty', (19, 14): 'empty', (0, 15): 'rings', (1, 15): 'empty', (2, 15): 'empty',
#             (3, 15): 'empty', (4, 15): 'empty', (5, 15): 'rings', (6, 15): 'empty', (7, 15): 'empty', (8, 15): 'empty',
#             (9, 15): 'empty', (10, 15): 'empty', (11, 15): 'empty', (12, 15): 'empty', (13, 15): 'empty',
#             (14, 15): 'empty', (15, 15): 'empty', (16, 15): 'empty', (17, 15): 'empty', (18, 15): 'empty',
#             (19, 15): 'empty', (0, 16): 'rings', (1, 16): 'empty', (2, 16): 'spaceport', (3, 16): 'planet',
#             (4, 16): 'empty', (5, 16): 'rings', (6, 16): 'empty', (7, 16): 'empty', (8, 16): 'empty', (9, 16): 'empty',
#             (10, 16): 'empty', (11, 16): 'empty', (12, 16): 'empty', (13, 16): 'empty', (14, 16): 'empty',
#             (15, 16): 'empty', (16, 16): 'empty', (17, 16): 'empty', (18, 16): 'empty', (19, 16): 'empty',
#             (0, 17): 'rings', (1, 17): 'empty', (2, 17): 'spaceport', (3, 17): 'spaceport', (4, 17): 'empty',
#             (5, 17): 'rings', (6, 17): 'empty', (7, 17): 'empty', (8, 17): 'empty', (9, 17): 'empty', (10, 17): 'empty',
#             (11, 17): 'empty', (12, 17): 'empty', (13, 17): 'empty', (14, 17): 'empty', (15, 17): 'empty',
#             (16, 17): 'planet', (17, 17): 'spaceport', (18, 17): 'spaceport', (19, 17): 'empty', (0, 18): 'rings',
#             (1, 18): 'empty', (2, 18): 'empty', (3, 18): 'empty', (4, 18): 'empty', (5, 18): 'rings', (6, 18): 'empty',
#             (7, 18): 'empty', (8, 18): 'empty', (9, 18): 'empty', (10, 18): 'empty', (11, 18): 'empty',
#             (12, 18): 'empty', (13, 18): 'empty', (14, 18): 'spaceport', (15, 18): 'empty', (16, 18): 'planet',
#             (17, 18): 'planet', (18, 18): 'planet', (19, 18): 'empty', (0, 19): 'empty', (1, 19): 'rings',
#             (2, 19): 'rings', (3, 19): 'rings', (4, 19): 'rings', (5, 19): 'empty', (6, 19): 'empty', (7, 19): 'empty',
#             (8, 19): 'empty', (9, 19): 'empty', (10, 19): 'empty', (11, 19): 'empty', (12, 19): 'empty',
#             (13, 19): 'empty', (14, 19): 'empty', (15, 19): 'empty', (16, 19): 'planet', (17, 19): 'planet',
#             (18, 19): 'planet', (19, 19): 'empty'}


# TODO - check if this function needs doctests or unit tests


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


def add_character_to_map(character: dict) -> None:
    """
    This function updates the 'display_map.txt' file to show the player's current location.

    The player is represented by a triangle that changes based on the direction they are facing.
    If the player enters underspace, the map will change to display that as well.

    The location of the player icon is calculated using the formula:  3(x+1) + 65y + 66
    x is the player's x coordinate
    It is multiplied by the number of characters per map square (1 is added to prevent multiplying a 0).
    Y is the player's y coordinate
    It is multiplied by the number of characters per row of the map
    66 is the number of characters in the first string of the file (63) combined with the number of starting
    characters in a row (3)
    first_line_length = 63

    :param character: A dictionary containing the keys 'direction', 'overworld' and 'location'
    :precondition: the value of 'direction' in character must be of the following: 'north', 'south', 'east', 'west'
    :precondition: the value of 'overworld' in character must be either True or False
    :precondition: the value of 'location' in character must be a tuple containing two integers between 0 and 19
                   inclusive
    :precondition: './maps/display_map.txt' must exist
    :postcondition: an icon representing the player will be added to 'display_map.txt' in the correct location

    >>> add_character_to_map({'direction': 'north', 'location': (0, 0), 'overworld': True})

    >>> add_character_to_map({'direction': 'north', 'location': (0, 0), 'overworld': False})

    >>> add_character_to_map({'direction': 'east', 'location': (0, 0), 'overworld': False})
    """
    if character['direction'] == 'north':
        ship_icon = 'ᐃ'
    elif character['direction'] == 'south':
        ship_icon = 'ᐁ'
    elif character['direction'] == 'east':
        ship_icon = 'ᐅ'
    else:  # west
        ship_icon = 'ᐊ'
    overworld_map = ("Y\\X 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19\n"
                     "00 `  `  `  `@@`  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "01 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `##`@@`  `\n"
                     "02 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `##`##`  `\n"
                     "03 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "04 `  `  `  `  `  `  `  `  `  `##`##`  `  `  `  `  `  `  `  `  `\n"
                     "05 `  `  `  `  `  `  `  `  `  `##`##`  `  `  `  `  `  `  `  `  `\n"
                     "06 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "07 `@@`  `  `  `  `  `  `  `  `§§`§§`  `  `  `  `  `  `  `  `  `\n"
                     "08 `  `  `##`  `  `  `  `  `§§`§§`§§`§§`  `  `  `  `  `  `  `  `\n"
                     "09 `  `##`##`##`  `  `  `§§`§§`§§`§§`§§`§§`  `  `  `  `  `  `  `\n"
                     "10 `  `  `##`  `  `  `  `§§`§§`§§`§§`§§`§§`  `  `  `  `  `  `  `\n"
                     "11 `  `  `  `  `  `  `  `  `§§`§§`§§`§§`  `  `  `  `  `  `  `  `\n"
                     "12 `  `  `  `  `  `  `  `  `  `§§`§§`  `  `  `  `  `  `  `  `  `\n"
                     "13 `  `  `  `  `  `  `  `  `  `  `  `  `@@`  `  `  `  `  `  `  `\n"
                     "14 `  `::`::`::`::`  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "15 `::`  `  `  `  `::`  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "16 `::`  `@@`##`  `::`  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "17 `::`  `@@`@@`  `::`  `  `  `  `  `  `  `  `  `  `##`@@`@@`  `\n"
                     "18 `::`  `  `  `  `::`  `  `  `  `  `  `  `  `@@`  `##`##`##`  `\n"
                     "19 `  `::`::`::`::`  `  `  `  `  `  `  `  `  `  `  `##`##`##`  `\n"
                     "   `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `")
    underspace_map = ("Y\\X 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19\n"
                      "00 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "01 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "02 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "03 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "04 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "05 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "06 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "07 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "08 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "09 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "10 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "11 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "12 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "13 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "14 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "15 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "16 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "17 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "18 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "19 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "   `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `")
    location = 63 + (character['location'][1] * 65) + 3 + ((character['location'][0] + 1) * 3)
    with open("./maps/display_map.txt", 'w') as map_file:
        if character['overworld']:
            map_file.write(overworld_map[:location] + ship_icon + overworld_map[location + 1:])
        else:
            map_file.write(underspace_map[:location] + ship_icon + underspace_map[location + 1:])


def main():
    """
    Drive the program.
    """
    game()


if __name__ == '__main__':
    main()

# timing input window from player for player
