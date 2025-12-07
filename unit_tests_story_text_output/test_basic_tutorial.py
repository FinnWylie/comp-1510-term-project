import io
import pathlib
from unittest import TestCase
from unittest.mock import patch

from story_text_output import print_basic_tutorial


class Test(TestCase):
    # @patch('builtins.input',
    #        side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
    #                     '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
    #                     '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
    #                     '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
    #                     '', '', '', '', '', '', '', '', '', '', '', '', '',
    #                     '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
    #                     '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
    #                     '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', ])
    # @patch('sys.stdout', new_callable=io.StringIO)
    # def test_print_basic_tutorial_no_skip(self, mock_output, _):
    #     print_basic_tutorial()
    #     the_game_printed_this = mock_output.getvalue()
    #     expected_output = (
    #         'Whenever you encounter text like this, it will print line by line. To go to the next line press return.'
    #         'Nice! If you happen to input any text before pressing return, it won\'t break anything.However, sometimes '
    #         'the game will ask if you want to skip a text scene.If you don\'t want to skip it, then make sure to only '
    #         'press return and nothing else.Some text will have paragraph breaks in it like this next line. Just press '
    #         'return twice.You get it.Extended messages will always end with a line of dashes, so you will know when '
    #         'the text is over.When the game mentions an input it will be in quotations.You do not need to type these'
    #         ' quotation marks, just the word contained within.Example: Type \'help\' to get information on actions '
    #         'you can do.Movement:Change your direction by typing \'north\', \'south\', \'east\', or \'west\'Then '
    #         'change your speed by entering \'speed\' and at the next prompt enter an integer from 0 to your max '
    #         'speed (inclusive).Your starting max speed is 2.To change directions, or take ANY action other than '
    #         'changing your speed, your speed MUST be set to 0.Underspace:You will be directed on this later in t'
    #         'he game.Combat:Several enemies/pirates will come at you quickly. You will only have a short amount of '
    #         'time to choose theweapon attack them with.If a boxy ship comes at you, and they\'re shooting a bunch'
    #         ' of bullets, that means that they are probably prettyheavily armored, so your laser won\'t do much.It'
    #         '\'s best to use your guns against them by typing: \'guns\' (without the quotation marks)There are som'
    #         'e ships that are longer, and more rounded. These are ones with shields.Your bullets will never be abl'
    #         'e to pierce them, but your laser will be very effective.Use your laser by typing: \'laser\' (without '
    #         'the quotation marks)In both situations, you won\'t have much time to respond, around two seconds.When'
    #         ' you are in Empire space, you won\'t have to worry much about running into pirates.However, if you dec'
    #         'ide to wander towards the north-west side of the system,it will increase your chances of running into '
    #         'them.Important Info:Type \'help\' (without the quotation marks) at anytime to get a list of possible ac'
    #         'tions.There is some stuff that you might want to write down, feel free to do so.If you die, that\'s ok!'
    #         ''
    #         ' Remember your ship is underspace capable.Your speed MUST be 0 to take actions that are not speed chang'
    #         'es.This information is accessible in README.mdMap icons:---Player icons--- ᐃ moving north ᐁ moving sou'
    #         'th ᐅ moving west ᐊ moving west---Map icons---`  ` Empty space`  ` ## Planet @@ Spaceport §§ Sun :: Plan'
    #         'etary ringsGLHF! (I am so sorry that you had to read this wall of text)-------------------------'
    #         '----------------------------'
    #         '----------------------------------------------- ')
    #     self.assertEqual(expected_output, the_game_printed_this)

    @patch('builtins.input', side_effect=['a', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_basic_tutorial_skip(self, mock_output, _):
        print_basic_tutorial()
        the_game_printed_this = mock_output.getvalue()
        expected_output = (
            'Tutorial skipped.\n\n-----------------------------------------------------'
            '----------------------------------------------- \n\n')
        self.assertEqual(expected_output, the_game_printed_this)

    def test_print_basic_tutorial_file_exists(self):
        path = pathlib.Path('./text_files/basic_tutorial.txt')
        self.assertTrue(path.is_file())
