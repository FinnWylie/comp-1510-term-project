"""
Findlay Wylie COMP-1510 Term Project
"""
import time

from add_character_to_map import add_character_to_map
from board_generator import board_generator
from combat import try_boss_encounter
from story_text_output import print_basic_tutorial, print_intro_text, print_death_message
from movement import move_character
from actions import get_desired_action, do_action, get_speed


# trips_completed = 0  # 1 = lvl 2, 2 = lvl 3, 3 = lvl 4, 5 = win
# ship_level = 1  # lvl1 just move (sm trip), lvl2 dive (md trip), lvl3 speed(lg trip), lvl4 more speed (2 trip) win


# maybe I make a tutorial mission outside the main gameplay loop, could have it as a game mode, same with infinite ver
def game():
    board = board_generator()
    character = make_character()
    print_basic_tutorial()
    print_intro_text()
    add_character_to_map(character)
    game_over = [False, None]
    while character["trips_completed"] < 7 and not game_over[0]:
        if character['speed'] == 0:
            next_action = get_desired_action(board, character)
            do_action(next_action[1], character, board)  # north, south, east, west, dive, surface, dock, help, speed
        else:
            if not move_character(character, board):  # will call check for collision
                break  # move character returns false if the player dies, break exits the game.
            time.sleep(0.5)
            do_action(get_speed(board, character)[1], character, board)
        if character["trips_completed"] == 6 or character['ship_level'] >= 3:
            game_over = [try_boss_encounter(character), 'boss']  # False if not ready for boss or won, True if lost.
        if board[character['location']] in ('sun', 'planet'):
            game_over = [True, 'underspace']
    if game_over[0]:
        print_death_message(game_over[1])


def make_character():
    """
    Returns a dictionary with key-value pairs of all the player information needed over the game.

    Data contained is: player level (as an int), player location (as a tuple), ship hit points (as an int),
    current speed (as an int), current direction (as a string), current dimension (as overworld = True/False).

    :postcondition: returns a dictionary containing important player information with starting values
    :return: a dictionary of important player information
    >>> make_character()
    {'ship_level': 1, 'location': (14, 18), 'speed': 0, 'direction': 'north', 'overworld': True, 'trips_completed': 0}
    """
    return {'ship_level': 1, 'location': (14, 18), 'speed': 0, 'direction': 'north', 'overworld': True,
            'trips_completed': 0}


def main():
    """
    Drive the program.
    """
    game()


if __name__ == '__main__':
    main()
