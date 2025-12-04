# TODO - check if this function needs doctests or unit tests
# (north, south, east, west),(dive, surface),(dock, leave), help, speed
def get_desired_action(board: dict, character: dict) -> tuple:
    invalid_action = True
    while invalid_action:
        desired_action = input("Input an action.\n").strip().lower()
        if 'help' in desired_action:
            validation_result = action_help(desired_action)
        elif 'speed' in desired_action:
            validation_result = get_speed(character)
        else:
            validation_result = validate_action(board, character, desired_action)

        if validation_result:
            return validation_result
        else:
            print("That is not a valid action you can take. Enter 'help' to see a list of currently possible actions.")
            continue
    return False


# TODO - check if this function needs doctests or unit tests
def action_help(action_type):  # general for all, speed for speed, idk if spaceport is one, maybe combat in the future??
    # all_actions = []
    # help_term = str(desired_action)[str(desired_action).find('help') + 4:].strip()
    # for action in all_actions if action in help_term:
    pass


# TODO - add help call
# TODO - check if this function needs doctests or unit tests
def get_speed(character: dict) -> tuple:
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
    :return: either a tuple of (True, desired_speed) or False
    """
    invalid_speed = True
    while invalid_speed:
        desired_speed = input("Input a speed to go.\n")
        try:
            int(desired_speed)
        except ValueError:
            if desired_speed.lower() == 'help':
                # action_help('speed')  # call with origin action name (for sub actions)
                pass
            else:
                print("Speed must be an integer.")
        else:
            if validate_speed(character, int(desired_speed)):
                return (True, desired_speed)
            else:
                continue
    return None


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
