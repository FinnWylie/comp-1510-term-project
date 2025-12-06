"""
This file contains a board generator that takes a string and using the characters' meaning makes a dictionary
representing the game board.
"""


def board_generator():
    """
    Takes a basic ascii drawing in string form and creates a dictionary out of it.

    Each room must be a single character wide and comprised of a valid symbol.
    The board will be 20x20, with spaces labeled 0-19.
    The keys of the created dictionary are the room coordinates in the format (X-coordinate, Y-coordinate)
    The values will be the type of room it is.
    Possible rooms:
    ≈ - empty_pirate
    = - empty_neutral
    - - empty_empire
    @ - spaceport
    # - planet
    § - sun
    : - rings

    :postcondition: a dictionary representation of the ascii art game board will be returned.
    :return: a dictionary containing keys of room coordinates as tuples, and values as room types as strings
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
    return game_board


def main():
    """
    Drive the program.
    """
    board_generator()
    # print(board_generator())


if __name__ == '__main__':
    main()
