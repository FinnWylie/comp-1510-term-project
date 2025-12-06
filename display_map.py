import os
import time


# TODO - Complete unittests
def add_character_to_map(character: dict) -> None:
    """
    This function updates the 'display_map.txt' file to show the player's current location.

    The player is represented by a triangle that changes based on the direction they are facing.
    If the player enters underspace, the map will change to display that as well.

    The location of the player icon is calculated using the formula:  3(x+1) + 65y + 66
    x is the player's x coordinate
    It is multiplied by the number of characters per map square (1 is added to prevent multiplying a 0).
    Y is the player's y coordinate
    It is multiplied by the number of characters per row of the map
    66 is the number of characters in the first string of the file (63) combined with the number of starting
    characters in a row (3)
    first_line_length = 63

    :param character: A dictionary containing the keys 'direction', 'overworld' and 'location'
    :precondition: the value of 'direction' in character must be of the following: 'north', 'south', 'east', 'west'
    :precondition: the value of 'overworld' in character must be either True or False
    :precondition: the value of 'location' in character must be a tuple containing two integers between 0 and 19
                   inclusive
    :precondition: './maps/display_map.txt' must exist
    :postcondition: an icon representing the player will be added to 'display_map.txt' in the correct location

    >>> add_character_to_map({'direction': 'north', 'location': (0, 0), 'overworld': True})

    >>> add_character_to_map({'direction': 'north', 'location': (0, 0), 'overworld': False})

    >>> add_character_to_map({'direction': 'east', 'location': (0, 0), 'overworld': False})
    """
    if character['direction'] == 'north':
        ship_icon = 'ᐃ'
    elif character['direction'] == 'south':
        ship_icon = 'ᐁ'
    elif character['direction'] == 'east':
        ship_icon = 'ᐅ'
    else:  # west
        ship_icon = 'ᐊ'
    overworld_map = ("Y\\X 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19\n"
                     "00 `  `  `  `@@`  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "01 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `##`@@`  `\n"
                     "02 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `##`##`  `\n"
                     "03 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "04 `  `  `  `  `  `  `  `  `  `##`##`  `  `  `  `  `  `  `  `  `\n"
                     "05 `  `  `  `  `  `  `  `  `  `##`##`  `  `  `  `  `  `  `  `  `\n"
                     "06 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "07 `@@`  `  `  `  `  `  `  `  `§§`§§`  `  `  `  `  `  `  `  `  `\n"
                     "08 `  `  `##`  `  `  `  `  `§§`§§`§§`§§`  `  `  `  `  `  `  `  `\n"
                     "09 `  `##`##`##`  `  `  `§§`§§`§§`§§`§§`§§`  `  `  `  `  `  `  `\n"
                     "10 `  `  `##`  `  `  `  `§§`§§`§§`§§`§§`§§`  `  `  `  `  `  `  `\n"
                     "11 `  `  `  `  `  `  `  `  `§§`§§`§§`§§`  `  `  `  `  `  `  `  `\n"
                     "12 `  `  `  `  `  `  `  `  `  `§§`§§`  `  `  `  `  `  `  `  `  `\n"
                     "13 `  `  `  `  `  `  `  `  `  `  `  `  `@@`  `  `  `  `  `  `  `\n"
                     "14 `  `::`::`::`::`  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "15 `::`  `  `  `  `::`  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "16 `::`  `@@`##`  `::`  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                     "17 `::`  `@@`@@`  `::`  `  `  `  `  `  `  `  `  `  `##`@@`@@`  `\n"
                     "18 `::`  `  `  `  `::`  `  `  `  `  `  `  `  `@@`  `##`##`##`  `\n"
                     "19 `  `::`::`::`::`  `  `  `  `  `  `  `  `  `  `  `##`##`##`  `\n"
                     "   `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `")
    underspace_map = ("Y\\X 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19\n"
                      "00 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "01 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "02 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "03 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "04 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "05 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "06 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "07 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "08 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "09 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "10 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "11 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "12 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "13 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "14 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "15 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "16 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "17 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "18 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "19 `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `\n"
                      "   `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `  `")
    location = 63 + (character['location'][1] * 65) + 3 + ((character['location'][0] + 1) * 3)
    with open("./maps/display_map.txt", 'w') as map_file:
        if character['overworld']:
            map_file.write(overworld_map[:location] + ship_icon + overworld_map[location + 1:])
        else:
            map_file.write(underspace_map[:location] + ship_icon + underspace_map[location + 1:])


def main():
    """
    Drive the program.
    """
    while True:
        os.system("clear")  # clear the console for the new map
        with open('./maps/display_map.txt', 'r') as display_map:
            print(display_map.read())
        time.sleep(1)


if __name__ == '__main__':
    main()
