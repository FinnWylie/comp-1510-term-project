

def get_desired_action(board, character):  # (north, south, east, west),(dive, surface),(dock, leave), help, speed
    invalid_action = True
    while invalid_action:
        desired_action = input("Input an action.\n").strip().lower()
        if 'help' in desired_action:
            validation_result = action_help(desired_action)
        elif 'speed' in desired_action:
            validation_result = validate_speed(character, desired_action)
        else:
            validation_result = validate_action(board, character, desired_action)
        if validation_result:
            break
        else:
            continue


def action_help(desired_action):
    pass


def validate_speed(character, desired_action):
    pass


# TODO - check if this function needs doctests or unit tests
def validate_action(board, character, desired_action):



# allowed_actions_all = ['north', 'south', 'east', 'west', 'speed', 'dive', 'surface', 'dock', 'leave', 'help']


test_character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
test_board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}

possible_actions = {'actions_empty': ['north', 'south', 'east', 'west', 'speed', 'dive', 'help'],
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

print(get_desired_action(test_board, test_character))
