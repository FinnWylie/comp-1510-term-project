def get_desired_action(board, character):  # (north, south, east, west),(dive, surface),(dock, leave), help, speed
    """
    Gets input from the player on their desired action and returns it.

    Player can input help at any time to view the help documentation.
    If the input is not in the allowed actions, they will be asked again.

    :param board: Must be dictionary with coordinates as the key and space information as the value.
    :param character: Must be a dictionary that contains the key value pairs: level and an int, overworld and True/False
    :precondition: Player accessible board spaces myst have the values of one of the following: empty or spaceport
    :precondition: Character must contain the key 'ship_level' with a value as an integer from 1 to 4
    :precondition: Character must contain the key 'overworld' with a value of True/False
    :postcondition:
    :return:
    """
    possible_actions = {'actions_empty': ['north', 'south', 'east', 'west', 'speed', 'dive', 'help'],
                        'actions_underspace': ['north', 'south', 'east', 'west', 'speed', 'surface', 'help'],
                        'actions_spaceport': ['dock', 'leave', 'help'],
                        'actions_speed_1': [0, 1, 2, 'help'],
                        'actions_speed_2': [0, 1, 2, 'help'],
                        'actions_speed_3': [0, 1, 2, 3, 4, 'help'],
                        'actions_speed_4': [0, 1, 2, 3, 4, 5, 'help']}
    valid_action = False
    while not valid_action:
        desired_action = str(input("Input an action to take.\n")).strip().lower()
        validation_result = validate_action(board, character, desired_action)
        if validation_result[0] is True and 'help' in validation_result[1]:
            print(f'Actions you can take: {possible_actions[f'actions_{board[(character['location'])]}']}')
        elif validation_result[0] is True and validation_result[1] == 'speed':
            desired_action = str(input("Input a speed to go.\n")).strip().lower()
            validation_result = validate_action(board, character, desired_action)
            if validation_result[0] is True:
                return f'speed_{validation_result[1]}'
        elif validation_result[0] is True:
            return f'{validation_result}'
        else:
            continue

    #     if desired_action == 'speed':  # handle speed actions
    #         desired_speed = str(input("Input a speed to go.\n")).strip().lower()
    #         if desired_speed in possible_actions[f'actions_speed_level_{character["ship_level"]}']:  # check valid speed
    #             return [desired_action, desired_speed]
    #         else:
    #             print(f'Please enter one of the following values: '
    #                   f'{possible_actions[f'actions_speed_level_{character["ship_level"]}']}')
    #         continue
    #     elif desired_action in possible_actions[f'actions_underspace'] and character['overworld'] is False:  # undrspace
    #         return [desired_action]
    #     elif desired_action in possible_actions[f'actions_{board[(character['location'])]}']:  # check for anything else
    #         return [desired_action]
    #     else:
    #         print(f'Please enter one of the following actions: '
    #               f'{possible_actions[f'actions_{board[(character['location'])]}']}')
    #         continue
    # return None


# TODO - check if this function needs doctests or unit tests
def validate_action(board, character, desired_action):  # (north, south, east, west),(dive, surface),(dock, leave), help, speed
    """
    Gets input from the player on their desired action and returns it.

    Player can input help at any time to view the help documentation.
    If the input is not in the allowed actions, they will be asked again.

    :param desired_action:
    :param board: Must be dictionary with coordinates as the key and space information as the value.
    :param character: Must be a dictionary that contains the key value pairs: level and an int, overworld and True/False
    :precondition: Player accessible board spaces myst have the values of one of the following: empty or spaceport
    :precondition: Character must contain the key 'ship_level' with a value as an integer from 1 to 4
    :precondition: Character must contain the key 'overworld' with a value of True/False
    :postcondition:
    :return:
    """
    possible_actions = {'actions_empty': ['north', 'south', 'east', 'west', 'speed', 'dive', 'help'],
                        'actions_underspace': ['north', 'south', 'east', 'west', 'speed', 'surface', 'help'],
                        'actions_spaceport': ['dock', 'leave', 'help'],
                        'actions_speed_1': [0, 1, 2, 'help'],
                        'actions_speed_2': [0, 1, 2, 'help'],
                        'actions_speed_3': [0, 1, 2, 3, 4, 'help'],
                        'actions_speed_4': [0, 1, 2, 3, 4, 5, 'help']}
    if 'help' in desired_action:
        return (True, desired_action)
    elif desired_action == 'speed':  # handle speed
        return (True, desired_action)
    elif desired_action in possible_actions[f'actions_underspace'] and character['overworld'] is False:  # underspace
        return (True, desired_action)
    elif desired_action in possible_actions[f'actions_{board[(character['location'])]}']:  # check for empty/spaceport
        return (True, desired_action)
    elif desired_action in possible_actions[f'actions_speed_{character["ship_level"]}']:  # check valid speed
        return (True, desired_action)
    else:
        return (False, desired_action)
    # allowed_actions_all = ['north', 'south', 'east', 'west', 'speed', 'dive', 'surface', 'dock', 'leave', 'help']


character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}


# help needs to be handled
# what happens after enter speed num
# print list of available actions 
# gatekeep dive behind level

print(get_desired_action(board, character))
