# TODO - give file docstring

from __init__ import POSSIBLE_ACTIONS_CONSTANT


# TODO - check if this function needs doctests or unit tests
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
        if 'empty' in board[(character['location'])]:
            print(f'You are in space. '
                  f'Your possible actions are the following: {POSSIBLE_ACTIONS_CONSTANT['actions_empty']}.\n'
                  f'To enter Underspace: ensure your speed is 0, then take the \'dive\' action.\n'
                  f'To change your direction: ensure your speed is 0, then enter a new direction.\n'
                  f'To change your speed: enter \'speed\' and when prompted enter your desired speed as an integer.')
        elif 'spaceport' in board[(character['location'])]:
            print(f'You are at a Spaceport. '
                  f'Your possible actions are the following: {POSSIBLE_ACTIONS_CONSTANT['actions_spaceport']}.\n'
                  f'To enter the spaceport menu: ensure your speed is 0, then enter \'dock\'.\n'
                  f'To return to space: enter \'leave\'.')
        elif character['overworld'] is False:
            print(f'You are in Underspace. '
                  f'Your possible actions are the following: {POSSIBLE_ACTIONS_CONSTANT['actions_underspace']}.\n'
                  f'To change your direction: ensure your speed is 0, then enter a new direction.\n'
                  f'To change your speed: enter \'speed\' and when prompted enter your desired speed as an integer.'
                  f'To return to the overworld": ensure your speed is 0, then take the \'surface\' action. '
                  f'Please take care to ensure you do not surface in the same location as another object.')
    elif action_type == 'speed':
        print(f'Your current speed is {character['speed']}. '
              f'The speeds you are able to go are: {POSSIBLE_ACTIONS_CONSTANT[
                  f'actions_speed_{character['ship_level']}']}.\n'
              f'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
              f'If you wish to return to the general action input, enter the speed \'0\'.')
    else:
        print("main else block of action help hit somehow...")  # TODO - Does this block need to stay???
        pass
    # all_actions = []
    # help_term = str(desired_action)[str(desired_action).find('help') + 4:].strip()
    # for action in all_actions if action in help_term:


# TODO - add help call
# TODO - check if this function needs doctests or unit tests
def get_speed(board: dict, character: dict) -> tuple:
    """
    Gets input from the player of their desired speed.

    If the input is an integer, validate_speed() is called.
    If input is 'help', the help documentation is accessed.
    If the speed is valid, True and desired_speed are returned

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
            if validate_speed(character, int(desired_speed)):
                return (True, desired_speed)
            else:
                continue
    return None  # is this necessary??????


# TODO - ask Chris about doctests and printed things creating errors
# TODO - check if this function needs doctests or unit tests
def validate_speed(character: dict, desired_speed: int) -> tuple:
    """
    Validates that desired_speed is an allowed speed for the player.

    Maximum possible speeds are locked behind player levels.
    If desired_speed is not in the available range the player will be informed with information of the available speeds
    and how to access the 'help' documentation.

    :param character: a dictionary that contains the key 'ship_level'
    :param desired_speed: an integer
    :precondition: the value of character['ship_level'] must be of type integer
    :precondition: the value of character['ship_level'] must be between 1 and 4 inclusive
    :precondition: desired_speed must be an integer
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
    possible_speeds = {'actions_speed_1': [0, 1, 2],
                       'actions_speed_2': [0, 1, 2],
                       'actions_speed_3': [0, 1, 2, 3, 4],
                       'actions_speed_4': [0, 1, 2, 3, 4, 5]}
    if character['ship_level'] == 1 and desired_speed in possible_speeds['actions_speed_1']:
        return (True, desired_speed)
    elif character['ship_level'] == 2 and desired_speed in possible_speeds['actions_speed_2']:
        return (True, desired_speed)
    elif character['ship_level'] == 3 and desired_speed in possible_speeds['actions_speed_3']:
        return (True, desired_speed)
    elif character['ship_level'] == 4 and desired_speed in possible_speeds['actions_speed_4']:
        return (True, desired_speed)
    else:
        print(f'Entered speed must be one of the following {possible_speeds[
            f'actions_speed_{character['ship_level']}']}. Enter \'help\' for more information.')
        return False


# TODO - check if this function needs doctests or unit tests
# (north, south, east, west),(dive, surface),(dock, leave), help, speed
def get_desired_action(board: dict, character: dict) -> tuple:
    # TODO - unconfirmed if all info is accurate until all called function's docstrings are completed
    """
    Asks the player for input of a desired action.

    :param board: A dictionary of the board information
    :param character: A dictionary of character information
    :precondition: board must contain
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
    invalid_action = True
    while invalid_action:
        desired_action = input("Input an action.\n").strip().lower()
        if 'help' in desired_action:
            action_help(board, character, action_type="general")
            continue
        elif 'speed' in desired_action:
            validation_result = get_speed(board, character)
        else:
            validation_result = validate_action(board, character, desired_action)

        if validation_result:
            return validation_result
        else:
            print("That is not a valid action you can take. Enter 'help' to see a list of currently possible actions.")
            continue
    return False


# TODO - check if this function needs doctests or unit tests
def validate_action(board: dict, character: dict, desired_action: str) -> tuple:
    possible_actions = {'actions_empty': ['north', 'south', 'east', 'west', 'speed', 'dive', 'help'],
                        'actions_underspace': ['north', 'south', 'east', 'west', 'speed', 'surface', 'help'],
                        'actions_spaceport': ['dock', 'leave', 'help']}
    if character['overworld'] is False and desired_action in possible_actions[f'actions_underspace']:
        return (True, desired_action)
    elif 'empty' in board[(character['location'])] and desired_action in possible_actions[f'actions_empty']:
        return (True, desired_action)
    elif 'spaceport' in board[(character['location'])] and desired_action in possible_actions[f'actions_spaceport']:
        return (True, desired_action)
    else:
        return False


# allowed_actions_all = ['north', 'south', 'east', 'west', 'speed', 'dive', 'surface', 'dock', 'leave', 'help']


outer_test_character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
outer_test_board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}

outer_possible_actions = {'actions_empty': ['north', 'south', 'east', 'west', 'speed', 'dive', 'help'],
                          'actions_underspace': ['north', 'south', 'east', 'west', 'speed', 'surface', 'help'],
                          'actions_spaceport': ['dock', 'leave', 'help'],
                          'actions_speed_1': [0, 1, 2, 'help'],
                          'actions_speed_2': [0, 1, 2, 'help'],
                          'actions_speed_3': [0, 1, 2, 3, 4, 'help'],
                          'actions_speed_4': [0, 1, 2, 3, 4, 5, 'help']}


# help needs to be handled
# what happens after enter speed num
# print list of available actions 
# gatekeep dive behind level

def main():
    print(get_desired_action(outer_test_board, outer_test_character))


if __name__ == '__main__':
    main()
