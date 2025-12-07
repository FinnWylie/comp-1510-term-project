"""
This module handles all the spaceport logic.
"""


def assign_quest(character):
    pass


def create_quest_goals():
    """
    Creates a dictionary containing all quest end locations.

    :postcondition: a dictionary of end locations for 6 quests wil be returned
    :return: dictionary containing tuples of coordiantes as integers in tuples

    >>> create_quest_goals() == {'quest_1': ((12, 13), None), 'quest_2': ((0, 7), None), \
    'quest_3': ((2, 16), (2, 17), (3, 17)), 'quest_4': ((17, 17), (18, 17)), \
    'quest_5': ((3, 0), None), 'quest_6': ((18, 1), None)}
    True
    """
    return {'quest_1': ((12, 13), None), 'quest_2': ((0, 7), None), 'quest_3': ((2, 16), (2, 17), (3, 17)),
            'quest_4': ((17, 17), (18, 17)), 'quest_5': ((3, 0), None), 'quest_6': ((18, 1), None)}


outer_test_character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
outer_test_board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}


def main():
    pass


if __name__ == '__main__':
    main()
