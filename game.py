"""
Findlay Wylie COMP-1510 Term Project
"""


def game():
    board = make_board()
    direction = 'north'
    ship_name = get_new_ship_name()
    character = make_character(ship_name)
    intro_story_text()
    # trips_completed = 0  # 1 = lvl 2, 2 = lvl 3, 3 = lvl 4, 5 = win
    # ship_level = 1  # lvl1 just move (sm trip), lvl2 dive (md trip), lvl3 speed(lg trip), lvl4 more speed (2 trip) win
    while 0 < character["current_hp"] and character["trips_completed"] < 5:
        speed = update_move_speed(character["ship_level"])
        if 0 < speed:
            move_character(character, board, speed)  # will call check for collision
        else:
            next_action = get_desired_action()
            do_action(next_action, character)  # (north, south, east, west),(dive, surface),(dock, leave), help, speed

            direction = update_move_direction()  # could be called by do action?
    if 5 < character["trips_completed"]:
        print("you win!")
    else:
        print("you died")


def make_board():
    return {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (3, 0): 'spaceport', (4, 0): 'empty', (5, 0): 'empty',
            (6, 0): 'empty', (7, 0): 'empty', (8, 0): 'empty', (9, 0): 'empty', (10, 0): 'empty', (11, 0): 'empty',
            (12, 0): 'empty', (13, 0): 'empty', (14, 0): 'empty', (15, 0): 'empty', (16, 0): 'empty', (17, 0): 'empty',
            (18, 0): 'empty', (19, 0): 'empty', (0, 1): 'empty', (1, 1): 'empty', (2, 1): 'empty', (3, 1): 'empty',
            (4, 1): 'empty', (5, 1): 'empty', (6, 1): 'empty', (7, 1): 'empty', (8, 1): 'planet', (9, 1): 'planet',
            (10, 1): 'empty', (11, 1): 'empty', (12, 1): 'empty', (13, 1): 'empty', (14, 1): 'empty', (15, 1): 'empty',
            (16, 1): 'empty', (17, 1): 'empty', (18, 1): 'empty', (19, 1): 'empty', (0, 2): 'empty', (1, 2): 'empty',
            (2, 2): 'empty', (3, 2): 'empty', (4, 2): 'empty', (5, 2): 'empty', (6, 2): 'empty', (7, 2): 'empty',
            (8, 2): 'planet', (9, 2): 'spaceport', (10, 2): 'empty', (11, 2): 'empty', (12, 2): 'empty',
            (13, 2): 'empty', (14, 2): 'empty', (15, 2): 'empty', (16, 2): 'empty', (17, 2): 'empty', (18, 2): 'empty',
            (19, 2): 'empty', (0, 3): 'empty', (1, 3): 'empty', (2, 3): 'empty', (3, 3): 'empty', (4, 3): 'empty',
            (5, 3): 'empty', (6, 3): 'empty', (7, 3): 'empty', (8, 3): 'empty', (9, 3): 'empty', (10, 3): 'empty',
            (11, 3): 'empty', (12, 3): 'empty', (13, 3): 'empty', (14, 3): 'empty', (15, 3): 'empty', (16, 3): 'empty',
            (17, 3): 'empty', (18, 3): 'empty', (19, 3): 'empty', (0, 4): 'empty', (1, 4): 'empty', (2, 4): 'empty',
            (3, 4): 'empty', (4, 4): 'empty', (5, 4): 'empty', (6, 4): 'empty', (7, 4): 'empty', (8, 4): 'empty',
            (9, 4): 'empty', (10, 4): 'empty', (11, 4): 'empty', (12, 4): 'empty', (13, 4): 'empty', (14, 4): 'empty',
            (15, 4): 'empty', (16, 4): 'empty', (17, 4): 'empty', (18, 4): 'empty', (19, 4): 'empty', (0, 5): 'empty',
            (1, 5): 'empty', (2, 5): 'empty', (3, 5): 'empty', (4, 5): 'empty', (5, 5): 'empty', (6, 5): 'empty',
            (7, 5): 'empty', (8, 5): 'empty', (9, 5): 'empty', (10, 5): 'empty', (11, 5): 'empty', (12, 5): 'empty',
            (13, 5): 'empty', (14, 5): 'empty', (15, 5): 'empty', (16, 5): 'empty', (17, 5): 'empty', (18, 5): 'empty',
            (19, 5): 'empty', (0, 6): 'empty', (1, 6): 'empty', (2, 6): 'empty', (3, 6): 'empty', (4, 6): 'empty',
            (5, 6): 'empty', (6, 6): 'empty', (7, 6): 'empty', (8, 6): 'empty', (9, 6): 'empty', (10, 6): 'empty',
            (11, 6): 'empty', (12, 6): 'empty', (13, 6): 'empty', (14, 6): 'planet', (15, 6): 'planet',
            (16, 6): 'empty', (17, 6): 'empty', (18, 6): 'empty', (19, 6): 'empty', (0, 7): 'spaceport',
            (1, 7): 'empty', (2, 7): 'empty', (3, 7): 'empty', (4, 7): 'empty', (5, 7): 'empty', (6, 7): 'empty',
            (7, 7): 'empty', (8, 7): 'empty', (9, 7): 'sun', (10, 7): 'sun', (11, 7): 'empty', (12, 7): 'empty',
            (13, 7): 'empty', (14, 7): 'planet', (15, 7): 'planet', (16, 7): 'empty', (17, 7): 'empty',
            (18, 7): 'empty', (19, 7): 'empty', (0, 8): 'empty', (1, 8): 'empty', (2, 8): 'planet', (3, 8): 'empty',
            (4, 8): 'empty', (5, 8): 'empty', (6, 8): 'empty', (7, 8): 'empty', (8, 8): 'sun', (9, 8): 'sun',
            (10, 8): 'sun', (11, 8): 'sun', (12, 8): 'empty', (13, 8): 'empty', (14, 8): 'empty', (15, 8): 'empty',
            (16, 8): 'empty', (17, 8): 'empty', (18, 8): 'empty', (19, 8): 'empty', (0, 9): 'empty', (1, 9): 'planet',
            (2, 9): 'planet', (3, 9): 'planet', (4, 9): 'empty', (5, 9): 'empty', (6, 9): 'empty', (7, 9): 'sun',
            (8, 9): 'sun', (9, 9): 'sun', (10, 9): 'sun', (11, 9): 'sun', (12, 9): 'sun', (13, 9): 'empty',
            (14, 9): 'empty', (15, 9): 'empty', (16, 9): 'empty', (17, 9): 'empty', (18, 9): 'empty', (19, 9): 'empty',
            (0, 10): 'empty', (1, 10): 'empty', (2, 10): 'planet', (3, 10): 'empty', (4, 10): 'empty', (5, 10): 'empty',
            (6, 10): 'empty', (7, 10): 'sun', (8, 10): 'sun', (9, 10): 'sun', (10, 10): 'sun', (11, 10): 'sun',
            (12, 10): 'sun', (13, 10): 'empty', (14, 10): 'empty', (15, 10): 'empty', (16, 10): 'empty',
            (17, 10): 'empty', (18, 10): 'empty', (19, 10): 'empty', (0, 11): 'empty', (1, 11): 'empty',
            (2, 11): 'empty', (3, 11): 'empty', (4, 11): 'empty', (5, 11): 'empty', (6, 11): 'empty', (7, 11): 'empty',
            (8, 11): 'sun', (9, 11): 'sun', (10, 11): 'sun', (11, 11): 'sun', (12, 11): 'empty', (13, 11): 'empty',
            (14, 11): 'empty', (15, 11): 'empty', (16, 11): 'empty', (17, 11): 'empty', (18, 11): 'empty',
            (19, 11): 'empty', (0, 12): 'empty', (1, 12): 'empty', (2, 12): 'empty', (3, 12): 'empty', (4, 12): 'empty',
            (5, 12): 'empty', (6, 12): 'empty', (7, 12): 'empty', (8, 12): 'empty', (9, 12): 'sun', (10, 12): 'sun',
            (11, 12): 'empty', (12, 12): 'empty', (13, 12): 'spaceport', (14, 12): 'empty', (15, 12): 'empty',
            (16, 12): 'empty', (17, 12): 'empty', (18, 12): 'empty', (19, 12): 'empty', (0, 13): 'empty',
            (1, 13): 'empty', (2, 13): 'empty', (3, 13): 'empty', (4, 13): 'empty', (5, 13): 'empty', (6, 13): 'empty',
            (7, 13): 'empty', (8, 13): 'empty', (9, 13): 'empty', (10, 13): 'empty', (11, 13): 'empty',
            (12, 13): 'empty', (13, 13): 'empty', (14, 13): 'empty', (15, 13): 'empty', (16, 13): 'empty',
            (17, 13): 'empty', (18, 13): 'empty', (19, 13): 'empty', (0, 14): 'empty', (1, 14): 'rings',
            (2, 14): 'rings', (3, 14): 'rings', (4, 14): 'rings', (5, 14): 'empty', (6, 14): 'empty', (7, 14): 'empty',
            (8, 14): 'empty', (9, 14): 'empty', (10, 14): 'empty', (11, 14): 'empty', (12, 14): 'empty',
            (13, 14): 'empty', (14, 14): 'empty', (15, 14): 'empty', (16, 14): 'empty', (17, 14): 'empty',
            (18, 14): 'empty', (19, 14): 'empty', (0, 15): 'rings', (1, 15): 'empty', (2, 15): 'empty',
            (3, 15): 'empty', (4, 15): 'empty', (5, 15): 'rings', (6, 15): 'empty', (7, 15): 'empty', (8, 15): 'empty',
            (9, 15): 'empty', (10, 15): 'empty', (11, 15): 'empty', (12, 15): 'empty', (13, 15): 'empty',
            (14, 15): 'empty', (15, 15): 'empty', (16, 15): 'empty', (17, 15): 'empty', (18, 15): 'empty',
            (19, 15): 'empty', (0, 16): 'rings', (1, 16): 'empty', (2, 16): 'spaceport', (3, 16): 'planet',
            (4, 16): 'empty', (5, 16): 'rings', (6, 16): 'empty', (7, 16): 'empty', (8, 16): 'empty', (9, 16): 'empty',
            (10, 16): 'empty', (11, 16): 'empty', (12, 16): 'empty', (13, 16): 'empty', (14, 16): 'empty',
            (15, 16): 'empty', (16, 16): 'empty', (17, 16): 'empty', (18, 16): 'empty', (19, 16): 'empty',
            (0, 17): 'rings', (1, 17): 'empty', (2, 17): 'spaceport', (3, 17): 'spaceport', (4, 17): 'empty',
            (5, 17): 'rings', (6, 17): 'empty', (7, 17): 'empty', (8, 17): 'empty', (9, 17): 'empty', (10, 17): 'empty',
            (11, 17): 'empty', (12, 17): 'empty', (13, 17): 'empty', (14, 17): 'empty', (15, 17): 'empty',
            (16, 17): 'planet', (17, 17): 'spaceport', (18, 17): 'spaceport', (19, 17): 'empty', (0, 18): 'rings',
            (1, 18): 'empty', (2, 18): 'empty', (3, 18): 'empty', (4, 18): 'empty', (5, 18): 'rings', (6, 18): 'empty',
            (7, 18): 'empty', (8, 18): 'empty', (9, 18): 'empty', (10, 18): 'empty', (11, 18): 'empty',
            (12, 18): 'empty', (13, 18): 'empty', (14, 18): 'spaceport', (15, 18): 'empty', (16, 18): 'planet',
            (17, 18): 'planet', (18, 18): 'planet', (19, 18): 'empty', (0, 19): 'empty', (1, 19): 'rings',
            (2, 19): 'rings', (3, 19): 'rings', (4, 19): 'rings', (5, 19): 'empty', (6, 19): 'empty', (7, 19): 'empty',
            (8, 19): 'empty', (9, 19): 'empty', (10, 19): 'empty', (11, 19): 'empty', (12, 19): 'empty',
            (13, 19): 'empty', (14, 19): 'empty', (15, 19): 'empty', (16, 19): 'planet', (17, 19): 'planet',
            (18, 19): 'planet', (19, 19): 'empty'}


def get_new_ship_name():
    """
    Returns an input string from the user as a spacecraft name.

    :postcondition: Returns a string of exactly what the user inputs
    :return: An unformatted string
    """
    return input("Choose a name for your spacecraft: ")


def make_character(ship_name):  # doctest not working
    """
    Returns a dictionary with key-value pairs of all the player information needed over the game.

    Data contained is: player level (as an int), player location (as a tuple), ship hit points (as an int),
    current speed (as an int), current direction (as a string), current dimension (as overworld = True/False),
    ship name (as a string).

    :param ship_name: A string that is the name of the player's spacecraft
    :precondition: ship_name must be a string
    :precondition: ship_name must contain at least 1 character
    :postcondition: returns a dictionary containing important player information with starting values
    :return: a dictionary of length 7

    >>> make_character("ship_01")
    {"level": 1, "location": (0, 0), "HP": 10, "speed": 0, "direction": "north", "overworld": True,
     "ship_name": "ship_01}
    """
    return {"ship_level": 1, "location": (14, 18), "speed": 0, "direction": "north", "overworld": True,
            "ship_name": ship_name, "trips_completed": 0}


def intro_story_text():
    """
    Prints preset into text.
    """
    print("You jog down a long metal cat-walk close to the celling. Looking down you see dozens of "
          "spacecraft, over 100 meters below you. Some are so massive that it seems like you could jump "
          "down onto them from up here without injuring yourself. There are other ships too, some almost "
          "completely hidden in shadow below the largest ones. Most of these are smaller, ranging from the "
          "size of a small room, to the size of a large house. There is also a few subs, the weird little "
          "ships that could dive into underspace to travel undetected at the cost of no instruments.\n\n"
          "Close to the other side of the hangar, the catwalk splits in two directions, turning right, "
          "you head towards the wall housing the airlock that lets the ships in and out. Realizing that "
          "they are currently filling the airlock with ships that wish to exit, you being to run faster. "
          "If you don't get your ship in there, you may end up waiting a better part of a day for the "
          "next cycle, especially if one of the big freighters want to leave. It's not that this moon "
          "is a bad place, but its definitely not a nice one either. The biggest problem is that your "
          "choices of company are sorely limited to the kind that no one wants to be around. \n\nReaching the "
          "wall, you begin to descend down a very long ladder at a pace that is definitely not recommended "
          "by the empire's workplace safety department. Not that their rules apply to you or anyone here."
          "Empire or not, you are still a pilot, and a pilot has to eat. Your \"new\" ship is definitely a"
          "downgrade from what you were flying before, but at least you actually get to own it. \n\nUpon "
          "reaching the floor, you sprint between the grounded ships, trying to remember where you left "
          "yours. As you start to question if you even have the right hangar, you spot it. She looks a lot"
          "nicer than you remember, the service men did a good job giving her a fresh coat of paint. "
          "\n\nReaching the pilot's chair, you feel very grateful to have a small ship at a time like this."
          " Sure it nice to have all the big fancy equipment, but being able to go from cold engines to "
          "moving in under a minute is also great, especially in a situation like this. \n\nThankfully you "
          "were one of the last ships to make it into the airlock. Now, in under ten minutes, you'll be "
          "back in space in your new ship, free to do whatever you want. Well not really, but after "
          "delivering the cargo you are carrying, then maybe you will be.\n\nThe airlock doors open "
          "and the ships begin to silently slip out into the star-filled expanse.")


def main():
    game()


if __name__ == '__main__':
    main()
