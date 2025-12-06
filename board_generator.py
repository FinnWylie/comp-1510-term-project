# TODO - Complete docstrings
# TODO - Complete doctests
# TODO - Complete unittests
def board_generator():
    """
    Takes a basic ascii drawing in string form and creates a dictionary out of it.

    Each room must be a single character wide and comprised of a valid symbol.
    The board will be 20x20, with spaces labeled 0-19.
    The keys of the created dictionary are the room coordinates in the format (X-coordinate, Y-coordinate)
    The values will be the type of room it is.
    Possible rooms:
    $ - empty_pirate
    * - empty_neutral
    • - empty_empire
    @ - spaceport
    # - planet
    § - sun
    : - rings

    :postcondition: a dictionary representation of the ascii art game board will be returned.
    :return: a dictionary containing keys of room coordinates as tuples, and values as room types as strings

    >>> board_generator()
    {(0, 0): 'empty_neutral', (1, 0): 'empty_neutral', (2, 0): 'empty_empire', (3, 0): 'spaceport', (4, 0): 'empty_empire', (5, 0): 'empty_neutral', (6, 0): 'empty_neutral', (7, 0): 'empty_neutral', (8, 0): 'empty_neutral', (9, 0): 'empty_pirate', (10, 0): 'empty_pirate', (11, 0): 'empty_pirate', (12, 0): 'empty_pirate', (13, 0): 'empty_pirate', (14, 0): 'empty_pirate', (15, 0): 'empty_pirate', (16, 0): 'empty_pirate', (17, 0): 'empty_pirate', (18, 0): 'empty_pirate', (19, 0): 'empty_pirate', (0, 1): 'empty_neutral', (1, 1): 'empty_neutral', (2, 1): 'empty_empire', (3, 1): 'empty_empire', (4, 1): 'empty_empire', (5, 1): 'empty_neutral', (6, 1): 'empty_neutral', (7, 1): 'empty_neutral', (8, 1): 'empty_neutral', (9, 1): 'empty_pirate', (10, 1): 'empty_pirate', (11, 1): 'empty_pirate', (12, 1): 'empty_pirate', (13, 1): 'empty_pirate', (14, 1): 'empty_pirate', (15, 1): 'empty_pirate', (16, 1): 'planet', (17, 1): 'spaceport', (18, 1): 'empty_pirate', (19, 1): 'empty_pirate', (0, 2): 'empty_neutral', (1, 2): 'empty_neutral', (2, 2): 'empty_empire', (3, 2): 'empty_neutral', (4, 2): 'empty_neutral', (5, 2): 'empty_neutral', (6, 2): 'empty_neutral', (7, 2): 'empty_neutral', (8, 2): 'empty_neutral', (9, 2): 'empty_pirate', (10, 2): 'empty_pirate', (11, 2): 'empty_pirate', (12, 2): 'empty_pirate', (13, 2): 'empty_pirate', (14, 2): 'empty_pirate', (15, 2): 'empty_pirate', (16, 2): 'planet', (17, 2): 'planet', (18, 2): 'empty_pirate', (19, 2): 'empty_pirate', (0, 3): 'empty_neutral', (1, 3): 'empty_neutral', (2, 3): 'empty_neutral', (3, 3): 'empty_neutral', (4, 3): 'empty_neutral', (5, 3): 'empty_neutral', (6, 3): 'empty_neutral', (7, 3): 'empty_neutral', (8, 3): 'empty_neutral', (9, 3): 'empty_neutral', (10, 3): 'empty_pirate', (11, 3): 'empty_pirate', (12, 3): 'empty_pirate', (13, 3): 'empty_pirate', (14, 3): 'empty_pirate', (15, 3): 'empty_pirate', (16, 3): 'empty_pirate', (17, 3): 'empty_pirate', (18, 3): 'empty_pirate', (19, 3): 'empty_pirate', (0, 4): 'empty_empire', (1, 4): 'empty_empire', (2, 4): 'empty_neutral', (3, 4): 'empty_neutral', (4, 4): 'empty_neutral', (5, 4): 'empty_neutral', (6, 4): 'empty_neutral', (7, 4): 'empty_neutral', (8, 4): 'empty_empire', (9, 4): 'planet', (10, 4): 'planet', (11, 4): 'empty_pirate', (12, 4): 'empty_pirate', (13, 4): 'empty_pirate', (14, 4): 'empty_pirate', (15, 4): 'empty_pirate', (16, 4): 'empty_pirate', (17, 4): 'empty_pirate', (18, 4): 'empty_pirate', (19, 4): 'empty_pirate', (0, 5): 'empty_empire', (1, 5): 'empty_empire', (2, 5): 'empty_empire', (3, 5): 'empty_empire', (4, 5): 'empty_neutral', (5, 5): 'empty_neutral', (6, 5): 'empty_neutral', (7, 5): 'empty_neutral', (8, 5): 'empty_empire', (9, 5): 'planet', (10, 5): 'planet', (11, 5): 'empty_neutral', (12, 5): 'empty_pirate', (13, 5): 'empty_pirate', (14, 5): 'empty_pirate', (15, 5): 'empty_pirate', (16, 5): 'empty_pirate', (17, 5): 'empty_pirate', (18, 5): 'empty_pirate', (19, 5): 'empty_pirate', (0, 6): 'empty_empire', (1, 6): 'empty_empire', (2, 6): 'empty_empire', (3, 6): 'empty_empire', (4, 6): 'empty_empire', (5, 6): 'empty_neutral', (6, 6): 'empty_neutral', (7, 6): 'empty_empire', (8, 6): 'empty_empire', (9, 6): 'empty_empire', (10, 6): 'empty_neutral', (11, 6): 'empty_neutral', (12, 6): 'empty_pirate', (13, 6): 'empty_pirate', (14, 6): 'empty_pirate', (15, 6): 'empty_pirate', (16, 6): 'empty_pirate', (17, 6): 'empty_pirate', (18, 6): 'empty_pirate', (19, 6): 'empty_pirate', (0, 7): 'spaceport', (1, 7): 'empty_empire', (2, 7): 'empty_empire', (3, 7): 'empty_empire', (4, 7): 'empty_empire', (5, 7): 'empty_empire', (6, 7): 'empty_neutral', (7, 7): 'empty_neutral', (8, 7): 'empty_neutral', (9, 7): 'sun', (10, 7): 'sun', (11, 7): 'empty_neutral', (12, 7): 'empty_neutral', (13, 7): 'empty_pirate', (14, 7): 'empty_pirate', (15, 7): 'empty_pirate', (16, 7): 'empty_pirate', (17, 7): 'empty_pirate', (18, 7): 'empty_pirate', (19, 7): 'empty_pirate', (0, 8): 'empty_empire', (1, 8): 'empty_empire', (2, 8): 'planet', (3, 8): 'empty_empire', (4, 8): 'empty_empire', (5, 8): 'empty_empire', (6, 8): 'empty_neutral', (7, 8): 'empty_neutral', (8, 8): 'sun', (9, 8): 'sun', (10, 8): 'sun', (11, 8): 'sun', (12, 8): 'empty_neutral', (13, 8): 'empty_neutral', (14, 8): 'empty_pirate', (15, 8): 'empty_pirate', (16, 8): 'empty_pirate', (17, 8): 'empty_pirate', (18, 8): 'empty_pirate', (19, 8): 'empty_pirate', (0, 9): 'empty_empire', (1, 9): 'planet', (2, 9): 'planet', (3, 9): 'planet', (4, 9): 'empty_empire', (5, 9): 'empty_empire', (6, 9): 'empty_neutral', (7, 9): 'sun', (8, 9): 'sun', (9, 9): 'sun', (10, 9): 'sun', (11, 9): 'sun', (12, 9): 'sun', (13, 9): 'empty_neutral', (14, 9): 'empty_neutral', (15, 9): 'empty_pirate', (16, 9): 'empty_pirate', (17, 9): 'empty_pirate', (18, 9): 'empty_pirate', (19, 9): 'empty_pirate', (0, 10): 'empty_empire', (1, 10): 'empty_empire', (2, 10): 'planet', (3, 10): 'empty_empire', (4, 10): 'empty_empire', (5, 10): 'empty_empire', (6, 10): 'empty_empire', (7, 10): 'sun', (8, 10): 'sun', (9, 10): 'sun', (10, 10): 'sun', (11, 10): 'sun', (12, 10): 'sun', (13, 10): 'empty_neutral', (14, 10): 'empty_neutral', (15, 10): 'empty_neutral', (16, 10): 'empty_pirate', (17, 10): 'empty_pirate', (18, 10): 'empty_pirate', (19, 10): 'empty_pirate', (0, 11): 'empty_empire', (1, 11): 'empty_empire', (2, 11): 'empty_empire', (3, 11): 'empty_empire', (4, 11): 'empty_empire', (5, 11): 'empty_empire', (6, 11): 'empty_empire', (7, 11): 'empty_neutral', (8, 11): 'sun', (9, 11): 'sun', (10, 11): 'sun', (11, 11): 'sun', (12, 11): 'empty_neutral', (13, 11): 'empty_neutral', (14, 11): 'empty_neutral', (15, 11): 'empty_neutral', (16, 11): 'empty_neutral', (17, 11): 'empty_neutral', (18, 11): 'empty_pirate', (19, 11): 'empty_pirate', (0, 12): 'empty_empire', (1, 12): 'empty_empire', (2, 12): 'empty_empire', (3, 12): 'empty_empire', (4, 12): 'empty_empire', (5, 12): 'empty_empire', (6, 12): 'empty_empire', (7, 12): 'empty_neutral', (8, 12): 'empty_neutral', (9, 12): 'sun', (10, 12): 'sun', (11, 12): 'empty_empire', (12, 12): 'empty_empire', (13, 12): 'empty_empire', (14, 12): 'empty_neutral', (15, 12): 'empty_neutral', (16, 12): 'empty_neutral', (17, 12): 'empty_neutral', (18, 12): 'empty_neutral', (19, 12): 'empty_neutral', (0, 13): 'empty_empire', (1, 13): 'empty_empire', (2, 13): 'empty_empire', (3, 13): 'empty_empire', (4, 13): 'empty_empire', (5, 13): 'empty_empire', (6, 13): 'empty_empire', (7, 13): 'empty_empire', (8, 13): 'empty_neutral', (9, 13): 'empty_neutral', (10, 13): 'empty_neutral', (11, 13): 'empty_empire', (12, 13): 'spaceport', (13, 13): 'empty_empire', (14, 13): 'empty_empire', (15, 13): 'empty_neutral', (16, 13): 'empty_neutral', (17, 13): 'empty_neutral', (18, 13): 'empty_neutral', (19, 13): 'empty_neutral', (0, 14): 'empty_empire', (1, 14): 'rings', (2, 14): 'rings', (3, 14): 'rings', (4, 14): 'rings', (5, 14): 'empty_empire', (6, 14): 'empty_empire', (7, 14): 'empty_empire', (8, 14): 'empty_empire', (9, 14): 'empty_neutral', (10, 14): 'empty_neutral', (11, 14): 'empty_empire', (12, 14): 'empty_empire', (13, 14): 'empty_empire', (14, 14): 'empty_empire', (15, 14): 'empty_neutral', (16, 14): 'empty_neutral', (17, 14): 'empty_neutral', (18, 14): 'empty_neutral', (19, 14): 'empty_neutral', (0, 15): 'rings', (1, 15): 'empty_empire', (2, 15): 'empty_empire', (3, 15): 'empty_empire', (4, 15): 'empty_empire', (5, 15): 'rings', (6, 15): 'empty_empire', (7, 15): 'empty_empire', (8, 15): 'empty_empire', (9, 15): 'empty_neutral', (10, 15): 'empty_neutral', (11, 15): 'empty_empire', (12, 15): 'empty_empire', (13, 15): 'empty_empire', (14, 15): 'empty_empire', (15, 15): 'empty_empire', (16, 15): 'empty_empire', (17, 15): 'empty_neutral', (18, 15): 'empty_neutral', (19, 15): 'empty_neutral', (0, 16): 'rings', (1, 16): 'empty_empire', (2, 16): 'spaceport', (3, 16): 'planet', (4, 16): 'empty_empire', (5, 16): 'rings', (6, 16): 'empty_empire', (7, 16): 'empty_empire', (8, 16): 'empty_empire', (9, 16): 'empty_empire', (10, 16): 'empty_neutral', (11, 16): 'empty_empire', (12, 16): 'empty_empire', (13, 16): 'empty_empire', (14, 16): 'empty_empire', (15, 16): 'empty_empire', (16, 16): 'empty_empire', (17, 16): 'empty_empire', (18, 16): 'empty_empire', (19, 16): 'empty_empire', (0, 17): 'rings', (1, 17): 'empty_empire', (2, 17): 'spaceport', (3, 17): 'spaceport', (4, 17): 'empty_empire', (5, 17): 'rings', (6, 17): 'empty_empire', (7, 17): 'empty_empire', (8, 17): 'empty_empire', (9, 17): 'empty_empire', (10, 17): 'empty_neutral', (11, 17): 'empty_empire', (12, 17): 'empty_empire', (13, 17): 'empty_empire', (14, 17): 'empty_empire', (15, 17): 'empty_empire', (16, 17): 'planet', (17, 17): 'spaceport', (18, 17): 'spaceport', (19, 17): 'empty_empire', (0, 18): 'rings', (1, 18): 'empty_empire', (2, 18): 'empty_empire', (3, 18): 'empty_empire', (4, 18): 'empty_empire', (5, 18): 'rings', (6, 18): 'empty_empire', (7, 18): 'empty_empire', (8, 18): 'empty_empire', (9, 18): 'empty_empire', (10, 18): 'empty_neutral', (11, 18): 'empty_empire', (12, 18): 'empty_empire', (13, 18): 'empty_empire', (14, 18): 'spaceport', (15, 18): 'empty_empire', (16, 18): 'planet', (17, 18): 'planet', (18, 18): 'planet', (19, 18): 'empty_empire', (0, 19): 'empty_empire', (1, 19): 'rings', (2, 19): 'rings', (3, 19): 'rings', (4, 19): 'rings', (5, 19): 'empty_empire', (6, 19): 'empty_empire', (7, 19): 'empty_empire', (8, 19): 'empty_empire', (9, 19): 'empty_empire', (10, 19): 'empty_neutral', (11, 19): 'empty_neutral', (12, 19): 'empty_empire', (13, 19): 'empty_empire', (14, 19): 'empty_empire', (15, 19): 'empty_empire', (16, 19): 'planet', (17, 19): 'planet', (18, 19): 'planet', (19, 19): 'empty_empire'}
    """
    game_board = dict()
    rooms = ("==-@-====≈≈≈≈≈≈≈≈≈≈≈"  # 0
             "==---====≈≈≈≈≈≈≈#@≈≈"  # 1
             "==-======≈≈≈≈≈≈≈##≈≈"  # 2
             "==========≈≈≈≈≈≈≈≈≈≈"  # 3
             "--======-##≈≈≈≈≈≈≈≈≈"  # 4
             "----====-##=≈≈≈≈≈≈≈≈"  # 5
             "-----==---==≈≈≈≈≈≈≈≈"  # 6
             "@-----===§§==≈≈≈≈≈≈≈"  # 7
             "--#---==§§§§==≈≈≈≈≈≈"  # 8
             "-###--=§§§§§§==≈≈≈≈≈"  # 9
             "--#----§§§§§§===≈≈≈≈"  # 10
             "-------=§§§§======≈≈"  # 11
             "-------==§§---======"  # 12
             "--------===-@--====="  # 13
             "-::::----==----====="  # 14
             ":----:---==------==="  # 15
             ":-@#-:----=---------"  # 16
             ":-@@-:----=-----#@@-"  # 17
             ":----:----=---@-###-"  # 18
             "-::::-----==----###-")  # 19
    index = 0
    y_counter = 0
    x_counter = 0
    room_type = None
    while y_counter < 20:
        while x_counter < 20:
            character = rooms[index]
            if character == '≈':
                room_type = "empty_pirate"
            elif character == '=':
                room_type = 'empty_neutral'
            elif character == '-':
                room_type = 'empty_empire'
            elif character == '@':
                room_type = "spaceport"
            elif character == "#":
                room_type = "planet"
            elif character == "§":
                room_type = "sun"
            elif character == ":":
                room_type = "rings"
            game_board[(x_counter, y_counter)] = room_type
            index += 1
            x_counter += 1
        y_counter += 1
        x_counter = 0
    # print(game_board)  # because I always seem to end up needing to reprint it
    return game_board


def main():
    """
    Drive the program.
    """
    # board_generator()
    print(board_generator())


if __name__ == '__main__':
    main()
