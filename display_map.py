import os
import time


def add_character_to_map(character):
    """
    first_line_length = 63
    non_first_line_length = 65
    line_start_length = 3
    space_start_length = 3
    length_per_line = (y * non_first_line_length)
    length_per_space = ((x + 1) * space_start_length)
    location = first_line_length + length_per_line + line_start_length + length_per_space

    :param character:
    :return:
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
