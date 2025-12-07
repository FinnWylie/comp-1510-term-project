"""
Handles the movement functions from game.py
"""
import random
import time

from add_character_to_map import add_character_to_map
from combat import encounter_enemy
from story_text_output import print_death_message


def move_character(character: dict, board: dict) -> bool:
    """
    Moves the character's current location based on their speed.

    If the character is at the same location as somthing else, the function will attempt to print the death message
    and kill the player.
    As they move, the player's new location will be updated to the map

    :param character: a dictionary containing the keys 'direction' and 'location'
    :param board: a dictionary containing coordinates as keys and location types as values
    :precondition: character is a dictionary
    :precondition: character contains the key 'direction'
    :precondition: character contains the key 'location'
    :precondition: board contains tuples as keys containing two integers
    :precondition: board contains a string of one of the following as a value: 'empty_pirate, 'empty_neutral',
                   'empty_empire', 'spaceport', 'planet', 'sun', 'rings'
    :postcondition: the player will be moved according to their speed
    :postcondition: if the player moves into the location of an object they will be attempted to be killed
    :postcondition: the player's new location will be updated to the map each loop
    :return: True if player is alive, False if player dies
    """
    for each_space_moved in range(1, character['speed'] + 1):
        if character['direction'] == 'north':
            character['location'] = (character['location'][0], character['location'][1] - 1)
        elif character['direction'] == 'south':
            character['location'] = (character['location'][0], character['location'][1] + 1)
        elif character['direction'] == 'east':
            character['location'] = (character['location'][0] + 1, character['location'][1])
        else:  # move character 1 space west
            character['location'] = (character['location'][0] - 1, character['location'][1])
        add_character_to_map(character)
        time.sleep(1.9)  # to slow down the movement
        check_for_crash = check_player_location(character, board)  # if check for crash false (player lived)
        if not check_for_crash[0] and encounter_enemy(character, board):  # encounter_enemy returns true if survived
            continue
        else:
            return False if print_death_message(check_for_crash) else True  # True if player lived the rings 50/50
    return True  # player lived on all spaces


def check_player_location(character: dict, board: dict) -> tuple:
    """
    Returns a tuple with True/False indicating a player died (True is they should die).

    If the character is not in the overworld they cannot run into any obstacles.
    If the character moves into a spaceport at speed 1 they will survive.
    If the character moves into rings at speed 1 there is a 50/50 chance they will survive.
    If they survive, the tuple will return as True, indicating they die, this allows lore text to be printed,
    however this false death will be caught and avaoided before ending the game
    A tuple will be returned in the format (True/False, '<location_type>')

    :param character: a dictionary of player information with the keys 'overworld', 'speed', 'location'
    :param board: a dictionary of board information containing coordinates as keys and location types as values
    :precondition: character is a dictionary
    :precondition: character contains the key 'overworld'
    :precondition: character contains the key 'speed'
    :precondition: character contains the key 'location' with a value of a tuple containing two integers
    :precondition: board contains tuples as keys containing two integers
    :precondition: board contains a string of one of the following as a value: 'spaceport', 'planet', 'sun', 'rings'
    :precondition: if character['overworld'] is False, they are unable to die to anything
    :postcondition: if the location of character overlaps with that of an object, True will be returned in a tuple
    :postcondition: if the location of character overlaps with that of an object, and they are going at a low enough
                    speed to survive, True will be returned in a tuple, with the value at index 1 being 'rings_safe'
    :postcondition: if the location of character does not overlap with that of an object, True will be returned in a
                    tuple
    :postcondition: the returned tuple will contain of of the following strings at index 1: 'spaceport', 'planet',
                    'sun', 'rings', 'rings_safe', 'empty'
    :return: a tuple containing a boolean at index 0, and a string representing the death location at index 1

    >>> check_player_location({'overworld': False}, {(0, 0): 'empty'})
    (False, 'empty')
    >>> check_player_location({'location': (0, 0), 'speed': 3, 'overworld': True}, {(0, 0): 'spaceport'})
    (True, 'spaceport')
    >>> check_player_location({'location': (0, 0), 'speed': 1, 'overworld': True}, {(0, 0): 'spaceport'})
    (False, 'spaceport')
    """
    if not character['overworld']:
        return (False, 'empty')
    if character['speed'] == 1 and board[tuple(character['location'])] == 'spaceport':
        return (False, 'spaceport')
    elif character['speed'] == 1 and board[tuple(character['location'])] == 'rings':
        return (True, 'rings_safe') if random.randint(1, 2) == 2 else (True, 'rings')  # 1 == death (50/50 odds)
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
            return (False, 'pirate')


def check_player_on_board(character: dict, board: dict) -> None:
    """
    Checks if the player's coordinates are located on the board, if not it kills them.

    :param character: a dictionary of player information containing the key 'location'
    :param board: a dictionary of board information containing keys that are a tuple of two integers
    :precondition: the key 'location' in character must have a value that is a tuple
    :precondition: the tuple at the value of 'location' must contain two integers that are not negative (0 is ok)
    :precondition: the keys of board must be tuples containing two non-negative integers (0 is ok)
    :postcondition: if the player is not located on the board they will be killed, otherwise nothing will happen.
    """
    try:
        board[character['location']]
    except KeyError:
        print_death_message((True, 'adrift'))


# character = {'ship_level': 1, 'location': (2, 0), 'speed': 1, 'direction': 'south', 'overworld': True}
# board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport', (2, 1): 'rings',
#          (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}


def main():
    # move_character(character, board)
    # check_player_on_board(character, board)
    pass


if __name__ == '__main__':
    main()
