"""
This module handles all the spaceport logic.
"""
import random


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
            'quest_4': ((17, 17), (18, 17)), 'quest_5': ((3, 0), None), 'quest_6': ((18, 1), None),
            'quest_7': ((12, 13), (0, 7), (2, 16), (2, 17), (3, 17), (17, 17), (18, 17), (3, 0), (18, 1))}


# TODO - Complete unittests
def complete_quest(character):
    """
    Prints the quest completion message line by line, and updates the number of quests completed.

    The quest completion message contains information on the next quest as well.
    The value of character['trips_completed'] will be increased by one.
    If 6 quests have been completed a 'You Win!' message will be printed

    :param character: a dictionary containing the key 'trips_completed'
    :precondition: character is a dictionary
    :precondition: character contains the key 'trips_completed'
    :precondition: the key 'trips_completed' in character has an integer as a value with a minimum of 0 and maximum of 7
    :precondition: ./text_files/complete_quest_1.txt must exist
    :precondition: ./text_files/complete_quest_2.txt must exist
    :precondition: ./text_files/complete_quest_3.txt must exist
    :precondition: ./text_files/complete_quest_4.txt must exist
    :precondition: ./text_files/complete_quest_5.txt must exist
    :precondition: ./text_files/complete_quest_6.txt must exist
    :precondition: ./text_files/complete_quest_7.txt must exist
    :postcondition: the value of character['trips_completed'] will be increased by one or the player will be informed
                    of their victory
    """
    with open(f'./text_files/complete_quest_{character['trips_completed'] + 1}.txt') as completion_message_file:
        message_lines_list = [_ for _ in completion_message_file.read().split("\n")]
        for line in message_lines_list:
            print(line, end="")
            input().endswith("")
        print("-" * 100, "\n")
    if character['trips_completed'] == 6:
        print('██╗   ██╗ ██████╗ ██╗   ██╗    ██╗    ██╗ ██████╗ ███╗   ██╗    ██╗\n'
              '╚██╗ ██╔╝██╔═══██╗██║   ██║    ██║    ██║██╔═══██╗████╗  ██║    ██║\n'
              ' ╚████╔╝ ██║   ██║██║   ██║    ██║ █╗ ██║██║   ██║██╔██╗ ██║    ██║\n'
              '  ╚██╔╝  ██║   ██║██║   ██║    ██║███╗██║██║   ██║██║╚██╗██║    ╚═╝\n'
              '   ██║   ╚██████╔╝╚██████╔╝    ╚███╔███╔╝╚██████╔╝██║ ╚████║    ██╗\n'
              '   ╚═╝    ╚═════╝  ╚═════╝      ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═══╝    ╚═╝\n'
              'Congrats and thank you for playing my game.')
        character['trips_completed'] += 1
    else:
        character['trips_completed'] += 1


def redirect_player(character):
    """
    Informs the player that they are at the wrong quest end location, and provides a hint to the real end.

    50% chance of suggesting the X coordinate, 50% for Y.
    Will always suggest a coordinate from the first coordinate set in create_quest_goals()

    :param character: a dictionary containing the key 'trips_completed'
    :precondition: character is a dictionary
    :precondition: character contains the key 'trips_completed'
    :precondition: the key 'trips_completed' in character has an integer as a value with a minimum of 0 and maximum of 7
    :postcondition: a message will be printed to the player helping them to locate the end location of their quest
    """
    random_coordinate = random.randint(0, 1)
    destination_coordinate = create_quest_goals()[f'quest_{character['trips_completed'] + 1}'][0][random_coordinate]
    print('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s supposed to go."')
    input()  # used to advance the text on enter press, while being unit testable
    print(f'"It\'s hard to read, but it looks like one of the coordinates might be a \'{destination_coordinate}\'."')
    input()
    print('"Safe travels."')
    input()


# TODO - Complete unittests
def check_quest_complete(character):
    """
    If the character is at their quest's end location, complete_quest() will be called, else redirect_player().

    :param character: a dictionary containing the key 'trips_completed'
    :precondition: character is a dictionary
    :precondition: character contains the key 'trips_completed'
    :precondition: the key 'trips_completed' in character has an integer as a value with a minimum of 0 and maximum of 7
    :precondition: character contains the key 'location' with a value of a tuple containing two integers
    :precondition: board contains tuples as keys containing two integers
    :postcondition: if the player is on the required location they wil advance to the next quest otherwise they will
                    be provided with a hint for the correct location
    """
    if character['location'] in create_quest_goals()[f'quest_{character['trips_completed'] + 1}']:
        complete_quest(character)
    else:
        redirect_player(character)


# TODO - Complete unittests
def level_up(character):
    """
    When the player has completed 1, 2 or 3 trips they wil gain a level to character['ship_level']

    This function is designed to be run after the character complets a trip and the value is updated.

    :param character: a dictionary containing the keys 'trips_completed' and 'ship_level'
    :precondition: character is a dictionary
    :precondition: character contains the key 'trips_completed'
    :precondition: the key 'trips_completed' in character has an integer as a value with a minimum of 0 and maximum of 7
    :precondition: character contains the key 'ship_level'
    :precondition: the key 'ship_level' in character has an integer as a value with a minimum of 1 and maximum of 4
    :postcondition: character['ship_level'] will be increased by one if the player has completed their first, second or
                    third trip

    >>> doctest_character = {'ship_level': 1, 'trips_completed': 1}
    >>> level_up(doctest_character)
    >>> doctest_character['ship_level'] == 2
    True
    >>> doctest_character = {'ship_level': 3, 'trips_completed': 3}
    >>> level_up(doctest_character)
    >>> doctest_character['ship_level'] == 4
    True
    >>> doctest_character = {'ship_level': 4, 'trips_completed': 1}
    >>> level_up(doctest_character)
    >>> doctest_character['ship_level'] == 4
    True
    """
    if character['trips_completed'] in (1, 2, 3):
        character['ship_level'] += 1 if character['ship_level'] < 4 else 0


outer_test_character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 0}
outer_test_board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}


def main():
    complete_quest(outer_test_character)


if __name__ == '__main__':
    main()
