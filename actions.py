"""
This file manages all the actions that the player can do.
"""


# trips_completed = 0  # 1 = lvl 2, 2 = lvl 3, 3 = lvl 4, 5 = win
# ship_level = 1  # lvl1 just move (sm trip), lvl2 dive (md trip), lvl3 speed(lg trip), lvl4 more speed (2 trip) win


# TODO - check if this function needs doctests or unit tests
def get_desired_action(board, character):   # (north, south, east, west),(dive, surface),(dock, leave), help, speed
    """
    Gets input from the player on their desired action and returns it.

    Player can input help at any time to view the help documentation.
    If the input is not in the allowed actions, they will be asked again.

    :param board:
    :param character:
    :return:
    """
    possible_actions = {'actions_overworld': ['north', 'south', 'east', 'west', 'speed', 'dive', 'dock', 'help'],
                     'actions_underspace': ['north', 'south', 'east', 'west', 'speed', 'surface', 'help'],
                     'actions_spaceport': ['leave', 'help'],
                     'actions_speed_level_1': [0, 1, 2, 'help'],
                     'actions_speed_level_2': [0, 1, 2, 'help'],
                     'actions_speed_level_3': [0, 1, 2, 3, 4, 'help'],
                     'actions_speed_level_4': [0, 1, 2, 3, 4, 5, 'help']}
    valid_action = False
    while not valid_action:
        desired_action = str(input("Input an action to take.\n")).strip().lower()
        if desired_action == 'speed':
            desired_speed = str(input("Input a speed to go.\n")).strip().lower()
            if desired_speed in possible_actions[f'actions_speed_level_{character["ship_level"]}']:
                return [desired_action, desired_speed]
            else:
                print(f'Please enter one of the following values: '
                      f'{possible_actions[f'actions_speed_level_{character["ship_level"]}']}')
            continue
        else:
            if desired_action in possible_actions[f'actions_{board[(character['location'])]}']:
                return [desired_action]
            else:
                print(f'Please enter one of the following values: '
                      f'{possible_actions[f'actions_{board[(character['location'])]}']}')
                continue
    return None

    # allowed_actions_all = ['north', 'south', 'east', 'west', 'speed', 'dive', 'surface', 'dock', 'leave', 'help']


# TODO - check if this function needs doctests or unit tests
def do_action(next_action, character, board):
    pass


def main():
    pass


if __name__ == '__main__':
    main()
