"""
Findlay Wylie COMP-1510 Term Project
"""


def game():
    board = make_board()
    ship_name = get_new_ship_name()
    character = make_character(ship_name)
    intro_story_text()
    trips_completed = 0  # 1 = lvl 2, 2 = lvl 3, 3 = lvl 4, 5 = win
    ship_level = 1  # lvl1 just move (sm trip), lvl2 dive (md trip), lvl3 speed(lg trip), lvl4 more speed (2 trip), win

    while 0 < character["Current HP"] and trips_completed < 5:
        speed = update_move_speed(ship_level)
        if 0 < speed:
            move_character()  # will call check for collision
        else:
            next_action = get_desired_action()
            do_action(next_action, character)  # (north, south, east, west),(dive, surface),(dock, leave, repair), help

            direction = update_move_direction()  # could be called by do action?


        direction = get_user_choice()
        valid_move = validate_move(board, character, direction)
        if valid_move:
            move_character(character, direction)
            describe_current_location(board, character)
            there_is_a_challenger = check_for_foes()
            if there_is_a_challenger:
                won_minigame = guessing_game()
                if not won_minigame:
                    character["Current HP"] -= 1
            achieved_goal = check_if_goal_attained(board, character)
        else:
            print(f'{direction} is not a direction you can move in.')
    if achieved_goal:
        print("Congratulations you made it to the end of the dungeon!")
    else:
        print("You died. Soon the dungeon's rooms will shift again, and your body will never be found...")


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
    return {"level": 1, "location": (0, 0), "HP": 10, "speed": 0, "direction": "north", "overworld": True,
            "ship_name": ship_name}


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
          "next cycle, especially if one of the big freighters want to leave. It's not that this asteroid "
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
