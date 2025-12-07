"""
This module handles action input requests and validating them as per level and location.
This module does not handle what happens if a player decides to move into a space that will kill them.
"""

from __init__ import POSSIBLE_ACTIONS_CONSTANT
from add_character_to_map import add_character_to_map


# maybe combat in the future??
def action_help(board: dict, character: dict, action_type: str):
    """
     Prints helpful information to the player that is relevant to their location.

    :param board: A dictionary of the board information
    :param character: A dictionary of character information
    :param action_type: A well formatted string
    :precondition: board must contain
    :precondition: board be dictionary
    :precondition: board must have coordinates of type tuple, containing two integers as keys
    :precondition: board must have and space information of type string as values
    :precondition: board space values must be one of the following:
                   'empty_pirate', 'empty_neutral', 'empty_empire', 'spaceport', 'planet', 'sun', 'rings'
    :precondition: character must be a dictionary
    :precondition: character must contain the key value pairs: level and an int, overworld and True/False
    :precondition: character must contain the key 'ship_level' with a value as an integer from 1 to 4
    :precondition: character must contain the key 'overworld' with a value of True/False
    :precondition: action_type must be a string
    :precondition: action_type must have the value of: 'general' or 'speed'
    :postcondition: Player will be informed of their possible actions to take.
    """
    if action_type == 'general':
        if character['overworld'] is False:
            print(f'You are in Underspace. '
                  f'Your possible actions are the following: {POSSIBLE_ACTIONS_CONSTANT['actions_underspace']}.\n'
                  f'To change your direction: ensure your speed is 0, then enter a new direction.\n'
                  f'To change your speed: enter \'speed\' and when prompted enter your desired speed as an integer.\n'
                  f'To return to the overworld": ensure your speed is 0, then take the \'surface\' action.\n'
                  f'Please take care to ensure you do not surface in the same location as another object.')
        elif 'spaceport' in board[(character['location'])]:
            print(f'You are at a Spaceport. '
                  f'Your possible actions are the following: {POSSIBLE_ACTIONS_CONSTANT['actions_spaceport']}.\n'
                  f'To enter the spaceport menu: ensure your speed is 0, then enter \'dock\'.\n'
                  f'To return to space: enter a direction, then increase your speed.')
        else:  # if 'empty' in board[(character['location'])]:
            print(f'You are in space. '
                  f'Your possible actions are the following: {POSSIBLE_ACTIONS_CONSTANT['actions_empty']}.\n'
                  f'To enter Underspace: ensure your speed is 0, then take the \'dive\' action.\n'
                  f'To change your direction: ensure your speed is 0, then enter a new direction.\n'
                  f'To change your speed: enter \'speed\' and when prompted enter your desired speed as an integer.')
    elif action_type == 'speed':
        print(f'Your current speed is {character['speed']}. '
              f'The speeds you are able to go are: {POSSIBLE_ACTIONS_CONSTANT[
                  f'actions_speed_{character['ship_level']}']}.\n'
              f'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
              f'If you wish to return to the general action input, enter the speed \'0\'.')
    else:
        print("In order, enter one after each prompt: 'speed', '1', '0'. Then try 'help' again.")


def get_speed(board: dict, character: dict) -> tuple:
    """
    Gets input from the player of their desired speed.

    If the input is an integer, validate_speed() is called.
    If input is 'help', the help documentation is accessed.
    If the speed is valid, True and desired_speed are returned

    :param board: a dictionary of the game board to be passed to action_help()
    :param character: a dictionary that contains the key 'ship_level'
    :precondition: the value of character['ship_level'] must be of type integer
    :postcondition: the player's speed will be returned if valid
    :postcondition: the player will be prompted for another speed if the input is invalid
    :postcondition: the player will be provided with help info if 'help' is entered
    :return: a tuple of (True, desired_speed)
    """
    invalid_speed = True
    while invalid_speed:
        desired_speed = input("Input a speed to go.\n")
        try:
            int(desired_speed)
        except ValueError:
            if desired_speed.lower() == 'help':
                action_help(board, character, action_type="speed")
            else:
                print("Speed must be an integer.")
        else:
            if validate_speed(character, int(desired_speed))[0]:
                return (True, int(desired_speed))
            else:
                continue
    return (None, None)  # This code can never be reached. This is to appease pycharm warnings.


def validate_speed(character: dict, desired_speed: int) -> tuple:
    """
    Validates that desired_speed is an allowed speed for the player.

    Maximum possible speeds are locked behind player levels.
    If desired_speed is not in the available range the player will be informed with information of the available speeds
    and how to access the 'help' documentation.

    If the speed is not in the allowed range, 0 will be returned in the place of desired_speed.

    :param character: a dictionary that contains the key 'ship_level'
    :param desired_speed: an integer
    :precondition: the value of character['ship_level'] must be of type integer
    :precondition: the value of character['ship_level'] must be between 1 and 4 inclusive
    :precondition: desired_speed must be an integer
    :precondition: desired_speed must be equal to or greater than 0
    :postcondition: the player's speed will be returned if valid
    :postcondition: False will be returned if the input is invalid
    :postcondition: the player will be provided with helpful info if an invalid speed is entered
    :return: either a tuple of (True, desired_speed) or False

    >>> validate_speed({'ship_level': 1}, 1)
    (True, 1)
    >>> validate_speed({'ship_level': 1}, 4)
    False
    >>> validate_speed({'ship_level': 4}, 5)
    (True, 5)
    """
    if character['ship_level'] == 1 and desired_speed in POSSIBLE_ACTIONS_CONSTANT['actions_speed_1']:
        return (True, desired_speed)
    elif character['ship_level'] == 2 and desired_speed in POSSIBLE_ACTIONS_CONSTANT['actions_speed_2']:
        return (True, desired_speed)
    elif character['ship_level'] == 3 and desired_speed in POSSIBLE_ACTIONS_CONSTANT['actions_speed_3']:
        return (True, desired_speed)
    elif character['ship_level'] == 4 and desired_speed in POSSIBLE_ACTIONS_CONSTANT['actions_speed_4']:
        return (True, desired_speed)
    else:
        print(f'Entered speed must be one of the following {POSSIBLE_ACTIONS_CONSTANT[
            f'actions_speed_{character['ship_level']}']}. Enter \'help\' for more information.')
        return (False, 0)


def get_desired_action(board: dict, character: dict) -> tuple:
    """
    Asks the player for input of a desired action.

    If 'help' is input, action_help is called.
    If 'speed' is input, get_speed is called.
    If any other string is input, validate_action is called.
    If any function called returns false, the player will be prompted to input a new action.

    :param board: A dictionary of the board information
    :param character: A dictionary of character information
    :precondition: board be dictionary
    :precondition: board must have coordinates of type tuple, containing two integers as keys
    :precondition: board must have and space information of type string as values
    :precondition: board space values must be one of the following:
                   'empty_pirate', 'empty_neutral', 'empty_empire', 'spaceport', 'planet', 'sun', 'rings'
    :precondition: character must be a dictionary
    :precondition: character must contain the key value pairs: level and an int, overworld and True/False
    :precondition: Character must contain the key 'ship_level' with a value as an integer from 1 to 4
    :precondition: Character must contain the key 'overworld' with a value of True/False
    :postcondition: Player will be informed of their possible actions to take.
    :return: a tuple of (True, desired_speed)
    """
    while True:
        desired_action = input("Input an action.\n").strip().lower()
        if 'help' in desired_action:
            action_help(board, character, action_type="general")
            continue
        elif 'speed' in desired_action:
            validation_result = get_speed(board, character)
        else:
            validation_result = validate_action(board, character, desired_action)

        if validation_result[0]:
            return validation_result
        else:
            print("That is not a valid action you can take. Enter 'help' to see a list of currently possible actions.")
            continue
    return (None, None)  # This code can never be reached. This is to appease pycharm warnings.


def validate_action(board: dict, character: dict, desired_action: str) -> tuple:
    """
    Validates that desired_action is an allowed action for the player.

    Actions are locked behind player locations or dimensions.
    If desired_action is not in the available action list the player will be informed with information of the available
    actions and how to access the 'help' documentation.
    If the player enters 'speed', they will enter get_speed().

    :param board: A dictionary of the board information
    :param character: A dictionary of character information
    :param desired_action: a string
    :precondition: board be dictionary
    :precondition: board must have coordinates of type tuple, containing two integers as keys
    :precondition: board must have and space information of type string as values
    :precondition: board space values must be one of the following:
                   'empty_pirate', 'empty_neutral', 'empty_empire', 'spaceport', 'planet', 'sun', 'rings'
    :precondition: the value of character['location'] must be a tuple containing two integers representing
                   coordinates on the game board
    :precondition: desired_action must be a string
    :postcondition: True and the player's action will be returned if valid
    :postcondition: False and the player's action will be returned if the input is invalid
    :postcondition: the player will be provided with helpful info if an invalid action is entered
    :return: either a tuple of (True, desired_action) or (False, desired_action)

    >>> validate_action({(0, 0): 'empty'}, {'location': (0, 0), 'overworld': True}, 'east')
    (True, 'east')
    >>> validate_action({(0, 0): 'empty'}, {'location': (0, 0), 'overworld': False}, 'dive')
    (False, 'dive')
    >>> validate_action({(0, 0): 'spaceport'}, {'location': (0, 0), 'overworld': True}, 'east')
    (False, 'east')
    """
    if character['overworld'] is False:
        if desired_action in POSSIBLE_ACTIONS_CONSTANT[f'actions_underspace']:
            return (True, desired_action)
        else:
            return (False, desired_action)
    else:
        if 'empty' in board[(character['location'])] and desired_action in POSSIBLE_ACTIONS_CONSTANT['actions_empty']:
            return (True, desired_action)
        elif 'spaceport' in board[(character['location'
                                             ''])] and desired_action in POSSIBLE_ACTIONS_CONSTANT[(f''
                                                                                                    f'actions_spaceport'
                                                                                                    f'')]:
            return (True, desired_action)
        else:
            return (False, desired_action)


# TODO - Update docstrings with spaceport logic
# TODO - Update doctests with spaceport logic
# TODO - Update unittests with spaceport logic
def do_action(next_action: str, character: dict, board: dict) -> None:
    """
    This function modifies the character dictionary in accordance to next_action.

    'north', 'south', 'east', 'west' will move the player's coordinate one space in that direction.
    'dive', 'surface' will invert the player's dimension.
    'dock' will enter the spaceport menu.
    0, 1, 2, 3, 4, 5 will change the player's speed to that value.
    Finally, the player's location on the map will be updated.

    :param next_action: a string of the action to do
    :param character: a dictionary containing the keys 'direction', 'overworld', 'speed'
    :param board: a dictionary representing the game board
    :precondition: next_action has one of the following values: 'north', 'south', 'east', 'west', 'dive',
                   'surface', 'dock',  0, 1, 2, 3, 4, 5
    :precondition: character['overworld'] must be either True of False
    :postcondition: character will be updated to reflect next_action
    :postcondition: add_character_to_map() will be called to display changes of the character's direction
    """
    if next_action:
        if next_action in ('north', 'south', 'east', 'west'):
            character['direction'] = next_action
        elif next_action in ('dive', 'surface'):
            character['overworld'] = not character['overworld']
        elif next_action == 'dock':
            enter_spaceport(board, character)
        elif next_action in (0, 1, 2, 3, 4, 5):
            character['speed'] = int(next_action)
        else:
            action_help(board, character, action_type='general')
    add_character_to_map(character)


# TODO - Complete docstrings
# TODO - Complete doctests
# TODO - Complete unittests
def enter_spaceport(board: dict, character: dict) -> None:
    # depending on trips completed, assign different end location. (to an end location key in player dict)
    # if at end location, complete trip and level player up.
    pass


# outer_test_character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
# outer_test_board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}


# TODO - gatekeep dive behind level
def main():
    """
    Drive the program.
    """
    pass
    # print(get_desired_action(outer_test_board, outer_test_character))


if __name__ == '__main__':
    main()
