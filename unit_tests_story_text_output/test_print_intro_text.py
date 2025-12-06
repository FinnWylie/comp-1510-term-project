import io
import pathlib
from unittest import TestCase
from unittest.mock import patch

from story_text_output import print_intro_text


class Test(TestCase):
    def test_print_intro_text_file_exists(self):
        path = pathlib.Path(__file__).parent
        intro_path = (path / '../text_files/intro.txt').resolve()
        self.assertTrue(intro_path.is_file())

    @patch('builtins.input', side_effect=['a', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_intro_text_skip(self, mock_output, _):
        print_intro_text()
        the_game_printed_this = mock_output.getvalue()
        expected_output = (
            'Intro skipped.\n-----------------------------------------------------'
            '----------------------------------------------- \n\n')
        self.assertEqual(expected_output, the_game_printed_this)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_intro_text_no_skip(self, mock_output, _):
        print_intro_text()
        the_game_printed_this = mock_output.getvalue()
        expected_output = ('\nYou jog down a long metal cat-walk close to the celling. Looking down you see dozens of '
                           'spacecraft, over 100 meters below you. Some are so massive that it seems like you could '
                           'jump down on top them from up here without injuring yourself. There are other ships too, '
                           'some almost completely hidden in shadow below the largest ones. Most of these are smaller, '
                           'ranging from the size of a small room, to the size of a large house. There is also a few '
                           '"subs", the weird little ships that could dive into underspace to travel undetected at the '
                           'cost of no instruments.Close to the other side of the hangar, the catwalk splits in two '
                           'directions, turning right, you head towards the wall housing the airlock that lets the '
                           'ships in and out. Realizing that they are currently filling the airlock with ships that '
                           'wish to exit, you being to run faster. If you don\'t get your ship in there, you may end '
                           'up waiting a better part of a day for the next cycle, especially if one of the big '
                           'freighters want to leave. It\'s not that this moon is a bad place, but its definitely not '
                           'a nice one either. The biggest problem is that your choices of company are sorely limited'
                           ' to the kind that no one wants to be around. Reaching the wall, you begin to descend a '
                           'very longladder at a pace that is definitely not recommended by the empire\'s workplace '
                           'safetydepartment. Not that their rules apply to you or anyone here. Mercenary or not,'
                           ' you are stilla pilot, and a pilot has to eat. Your "new" ship is definitely a downgrade '
                           'from what youwere flying before, but at least you actually get to own it. Upon reaching '
                           'the floor,you sprint between the grounded ships, trying to remember where you left yours. '
                           'As youstart to question if you even have the right hangar, you spot it. She looks a lot '
                           'nicerthan you remember, the service men did a good job giving her a fresh coat of paint.'
                           'Reaching the pilot\'s chair, you feel very grateful to have a small ship at a time like '
                           'this. Sure it nice to have all the big fancy equipment, but being able to go from cold '
                           'engines to moving in under a minute is also great, especially in a situation like this. '
                           'Thankfully you were one of the last ships to make it into the airlock. Now, in under ten '
                           'minutes, you\'ll be back in space in your new ship, free to do whatever you want. Well not '
                           'really, but after delivering the cargo you are carrying, then maybe you will be.The '
                           'airlock doors open and the ships begin to silently slip out into the star-filled '
                           'expanse.-------------------------------------------------------------------------'
                           '--------------------------- \n\n')  # My file keeps reformatting itself to remove the spaces
        self.assertEqual(expected_output, the_game_printed_this)
