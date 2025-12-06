"""
Handles the movement functions from game.py
"""
import random
import time

from display_map import add_character_to_map
from story_text_output import print_death_message


# TODO - Complete docstrings
# TODO - Complete doctests
# TODO - Complete unittests
def move_character(character, board):
    for each_space_moved in range(1, character['speed'] + 1):
        current_location = character['location']
        if character['direction'] == 'north':
            character["location"] = (current_location[0], current_location[1] - 1)
        elif character['direction'] == 'south':
            character["location"] = (current_location[0], current_location[1] + 1)
        elif character['direction'] == 'east':
            character["location"] = (current_location[0] + 1, current_location[1])
        else:  # move character 1 space west
            character["location"] = (current_location[0] - 1, current_location[1])
        add_character_to_map(character)
        time.sleep(1.9)  # to slow down the movement
        check_for_crash = check_player_location(character, board)
        if not check_for_crash[0]:  # if false (player lived)
            continue
        else:  # player crashed
            if print_death_message(check_for_crash):
                return False
            else:
                return True  # True if player survived 50/50 chance in the rings (alive)
    return True


# TODO - Complete docstrings
# TODO - Complete doctests
# TODO - Complete unittests
def check_player_location(character, board):
    if not character['overworld']:
        return (False, 'space')
    if character['speed'] == 1 and board[tuple(character['location'])] == 'spaceport':
        return (False, 'spaceport')
    elif character['speed'] == 1 and board[tuple(character['location'])] == 'rings':
        return (True, 'rings_safe') if random.randint(1, 2) == 1 else (True, 'rings')
        # need to mention ^^^ in docstrings as it is relevant
    else:
        if board[tuple(character['location'])] == 'spaceport':
            return (True, 'spaceport')
        elif board[tuple(character['location'])] == 'planet':
            return (True, 'planet')
        elif board[tuple(character['location'])] == 'sun':
            return (True, 'sun')
        elif board[tuple(character['location'])] == 'rings':
            return (True, 'rings')
        else:  # board empty
            return (False, 'space')


# TODO - Complete docstrings
# TODO - Complete doctests
# TODO - Complete unittests
def check_player_on_board(character: dict, board: dict) -> None:
    try:
        board[character['location']]
    except KeyError:
        print_death_message((True, 'adrift'))


character = {'ship_level': 1, 'location': (2, 0), 'speed': 1, 'direction': 'south', 'overworld': True}
board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport', (2, 1): 'rings',
         (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}


def main():
    # move_character(character, board)
    # check_player_on_board(character, board)
    pass


if __name__ == '__main__':
    main()
