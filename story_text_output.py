"""
This file handles printing intro story text and death text
"""


# TODO - check if this function needs doctests or unit tests
def print_basic_tutorial():
    """
    Prints out a skippable intro tutorial one line at a time on player input.

    :precondition: 'text_files/basic_tutorial.txt' must exist
    :postcondition: The text file will be printed to the screen if the player chose not to skip it
    """
    if len(input("Press enter to play a basic tutorial. "
                 "To skip a basic tutorial, input any character and then press enter.\n")) == 0:
        print()
        with open('text_files/basic_tutorial.txt') as tutorial_text:
            tutorial_lines_list = [_ for _ in tutorial_text.read().split("\n")]
            for line in tutorial_lines_list:
                print(line, end="")
                input().endswith("")
    else:
        print("Tutorial skipped.\n")
    print("-" * 100, "\n")


# TODO - check if this function needs doctests or unit tests
def print_into_text():
    """
    Prints out a skippable intro text one line at a time on player input.

    :precondition: 'text_files/intro.txt' must exist
    :postcondition: The text file will be printed to the screen if the player chose not to skip it
    """
    if len(input("Press enter to play intro text. "
                 "To skip intro text, input any character and then press enter.\n")) == 0:
        print()
        with open('text_files/intro.txt') as into_text:
            into_lines_list = [_ for _ in into_text.read().split("\n")]
            for line in into_lines_list:
                print(line, end="")
                input().endswith("")
    else:
        print("Intro skipped.")
    print("-" * 100, "\n")


# TODO - Complete docstrings
# TODO - Complete doctests
# TODO - Complete unittests
# TODO - check if this function needs doctests or unit tests
def print_death_message(crash_information):
    """
    Prints out a death message one line at a time on player input. Then returns True/False.

    The death message is dependent on the location that the player died at.
    If crash_information[1] is 'rings_safe', False is returned.

    :param crash_information: Tuple in the format (True/False, '<location>')
    :precondition: 'text_files/crash_{crash_information[1]}.txt' must exist
    :postcondition: The text file will be printed to the screen if the player chose not to skip it
    :return: True/False if the player died in the message
    """
    with open(f'text_files/crash_{crash_information[1]}.txt') as death_message:
        message_lines_list = [_ for _ in death_message.read().split("\n")]
        for line in message_lines_list:
            print(line, end="")
            input().endswith("")
    if crash_information[1] == 'rings_safe':
        return False
    else:
        print("-" * 100, "\n")
        with open('text_files/game_over_ascii_art.txt') as game_over_text:
            print(game_over_text.read())
        return True


def main():
    """
    Drive the program.
    """
    pass


if __name__ == '__main__':
    main()
