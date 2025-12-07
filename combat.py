"""
Manages all the combat related functions.
"""
import random
import time
from itertools import cycle


def timer(function_to_be_timed):
    """
    Decorate a function to find the runtime of the decorated function.

    :param function_to_be_timed: a function
    :precondition: function_to_be_timed is a function
    :postcondition: create a timer wrapper for function_to_be_timed
    :postcondition: True will be returned if function_to_be_timed is True and the timer ran for less than 2.3 seconds
    :return: a wrapper to calculate the runtime of the decorated function
    """

    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        value = function_to_be_timed(*args, **kwargs)
        end_time = time.perf_counter()
        max_combat_time = 2.1  # length in seconds of time for the player to input their weapon choice (default = 2.1)
        return True if value and float(f'{(end_time - start_time):.2f}') < max_combat_time else False

    return wrapper


def encounter_enemy(character: dict, board: dict) -> bool:
    """
    Will enter combat if the player is on a hostile space and the random chance is hit.

    50% chance for combat if the player is located on 'empty_pirate'.
    25% chance for combat if the player is located on 'empty_neutral'.
    0% for any other space or if the player is in underspace.


    :param character: a dictionary of player information with the keys 'overworld', 'location'
    :param board: a dictionary of board information containing coordinates as keys and location types as values
    :precondition: character is a dictionary
    :precondition: character contains the key 'overworld'
    :precondition: character contains the key 'speed'
    :precondition: character contains the key 'location' with a value of a tuple containing two integers
    :precondition: board contains tuples as keys containing two integers
    :precondition: board contains at least one string of one of the following as a value: 'empty_pirate',
                   'empty_neutral', 'empty_empire'
    :postcondition: True will be returned if combat is noty entered
    :postcondition: True will be returned if 'do_combat' returns True
    :postcondition: False will be returned if 'do_combat' returns False
    :return: True if combat is won or not entered or False if it is Lost
    """
    if not character['overworld']:
        return True
    elif board[character['location']] == 'empty_pirate':
        return True if random.randint(1, 2) != 1 else do_combat(character['ship_level'] * 2)
    elif board[character['location']] == 'empty_neutral':
        return True if random.randint(1, 4) != 1 else do_combat(character['ship_level'])
    elif board[character['location']] == 'empty_empire':
        return True
    else:
        return True


def do_combat(difficulty: int) -> bool:
    """
    Calls combat_minigame a number of times based on the parameter 'difficulty'.

    Before the loop of combat_minigame calls it will print a short informational piece to help the player.

    :param difficulty: integer representing the maximum number of times combat_minigame will be run
    :precondition: difficulty must be an integer
    :precondition: difficulty must be one or greater
    :postcondition: True if every combat was passed successfully
    :postcondition: False if any combat was not passed
    :return: True or False
    """
    print("A group of pirate ships appear around you, clearly targeting you.\nYou know you will have to have a quick "
          "trigger finger to survive.\nWhen you were in the military there was a saying that was drilled into your "
          "head:\n\n\"Box-like with bullets, blast 'em with your big 'guns'.\n"
          "Lanky and rounded launching rays, light 'em up with your 'laser'.\"\n\nPress return to begin combat.")
    input()
    counter = 0
    while counter < difficulty:
        combat_results = combat_minigame_helper()
        if combat_results:
            counter += 1 if random.randint(1, 2) == 1 else 2
        else:
            return False
    print("You still have your skills, but you know it won't always be this easy.\nStaying in underspace "
          "during these long trips would probably be a smart idea.")
    return True


def combat_minigame() -> bool:
    """
    Randomly chooses a ship for the player to 'fight', if the weapon type is correct they win, else loose.

    Possible ships are: 'guns_1', 'guns_2', 'laser_1', 'laser_2'
    There is an equal chance to encounter each ship.

    :precondition: /spaceship_ascii_art/guns_1.txt exists
    :precondition: /spaceship_ascii_art/guns_2.txt exists
    :precondition: /spaceship_ascii_art/laser_1.txt exists
    :precondition: /spaceship_ascii_art/laser_2.txt exists
    :postcondition: True will be returned if the player got the name correct
    :postcondition: False will be returned if the player got the name wrong
    :return: True or False
    """
    ships_tuple = ('guns_1.txt', 'guns_2.txt', 'laser_1.txt', 'laser_2.txt')
    enemy_ship = ships_tuple[random.randint(0, 3)]
    with open(f'./spaceship_ascii_art/{enemy_ship}', 'r') as ship_art:
        print(ship_art.read())
    if input().lower() == enemy_ship[:enemy_ship.find('_')]:
        return True
    else:
        return False


@timer
def combat_minigame_helper():
    """
    Helper function to allow unit tests to test only the result of combat_minigame

    This is to allow the function to be timed, while being unit testable.

    :postcondition: combat_minigame will be called
    :postcondition: whatever is returned by combat_minigame will be returned
    :return: the value combat_minigame returns
    """
    return combat_minigame()


def combat_boss(enemy) -> bool:
    """
    Player enters combat against the ship at the index enemy, if the weapon type is correct they win, else loose.

    Possible ships are: 'guns_1', 'guns_2', 'laser_1', 'laser_2'
    There is an equal chance to encounter each ship.

    :precondition: /spaceship_ascii_art/guns_1.txt exists
    :precondition: /spaceship_ascii_art/guns_2.txt exists
    :precondition: /spaceship_ascii_art/laser_1.txt exists
    :precondition: /spaceship_ascii_art/laser_2.txt exists
    :postcondition: a tuple of True and '0' will be returned if the player got the name correct
    :postcondition: a tuple of False and '0' will be returned if the player got the name wrong
    :return: (True, '0') or (False, '0')
    """
    ships_tuple = ('guns_1.txt', 'guns_2.txt', 'laser_1.txt', 'laser_2.txt')
    enemy_ship = ships_tuple[enemy]
    with open(f'./spaceship_ascii_art/{enemy_ship}', 'r') as ship_art:
        print(ship_art.read())
    if input().lower() == enemy_ship[:enemy_ship.find('_')]:
        return True
    else:
        return False


@timer
def combat_boss_helper(enemy):
    """
    Helper function to allow unit tests to test only the result of combat_boss

    This is to allow the function to be timed, while being unit testable.

    :postcondition: combat_boss will be called
    :postcondition: whatever is returned by combat_boss will be returned
    :return: the value combat_boss returns
    """
    return combat_boss(enemy)


def boss_order():
    """
    A generator that cycles through integers repersenting enemies in a predefined order.

    :postcondition: each yield will be a new enemy in the order.

    >>> enemies = boss_order()
    >>> next(enemies)
    0
    >>> enemies = boss_order()
    >>> each_enemy = next(enemies)
    >>> next(enemies)
    1
    >>> enemies = boss_order()
    >>> new_enemy_1 = next(enemies)
    >>> new_enemy_2 = next(enemies)
    >>> new_enemy_3 = next(enemies)
    >>> next(enemies)
    3
    """
    boss = (0, 1, 1, 3, 0, 2, 2, 1, 0, 3, 3, 0, 2, 3, 0, 2, 1, 3, 1, 3)
    for enemy in cycle(boss):
        yield enemy


def try_boss_encounter(character):
    """
    If the player is located on the final boss square the encounter will begin, else it won't

    The player will have to correctly defeat 20 enemies in a row to win.
    The order of enemies is predefined.
    If the player is in underspace, the bossfight will not trigger.

    :param character: a dictionary containing the keys 'overworld', and 'location'
    :precondition: character is a dictionary
    :precondition: character contains the key 'location'
    :precondition: character contains the key 'location' with a value of a tuple containing two integers
    :precondition: character contains the key 'overworld'
    :precondition: character contains the key 'overworld' with a value of True or False
    :postcondition: Will return True if the player fails the combat
    :postcondition: Will return False if the player wins the combat
    :postcondition: Will return False if the player did not enter combat
    :return: True or False
    """
    if character['location'] != (18, 1) or not character['overworld']:
        return False  # Not on boss location
    print("It's finally time for the all-out assault. Hopefully it's not as bad as it seems...\n"
          "Press return to begin.")
    input()
    counter = 0
    max_enemies = 20
    enemies = boss_order()
    for _ in range(max_enemies):
        enemy = next(enemies)
        combat_results = combat_boss_helper(enemy)
        if combat_results:
            counter += 1
        else:
            return True  # player died
    return False  # player won


# character_test = {'ship_level': 4, 'location': (18, 1), 'overworld': True}
# board_test = {(0, 0): 'empty_pirate', (1, 0): 'empty_neutral', (2, 0): 'empty_empire'}


def main():
    """
    Drive the program.
    """
    # print(try_boss_encounter(character_test))
    # encounter_enemy(character_test, board_test)
    pass


if __name__ == '__main__':
    main()
