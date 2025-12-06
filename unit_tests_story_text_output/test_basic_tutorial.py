import io
import pathlib
from unittest import TestCase
from unittest.mock import patch

from story_text_output import print_basic_tutorial


class Test(TestCase):
    @patch('builtins.input', side_effect=['', '', '', '', '', '', '', '', '', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_basic_tutorial_no_skip(self, mock_output, _):
        print_basic_tutorial()
        the_game_printed_this = mock_output.getvalue()
        expected_output = (
            '\nWhenever you encounter text like this, it will print line by line. To go to the next line '
            'press return.'
            'Nice! If you happen to input any text before pressing return, it won\'t break anything.'
            'However, sometimes the game will ask if you want to skip a text scene.'
            'If you don\'t want to skip it, then make sure to only press return and nothing else.'
            'Some text will have paragraph breaks in it like this next line. Just press return twice.'
            'You get it.'
            'The message will always end with a line of dashes, '
            'so you will know when the text is over.'
            'GLHF!'
            '-----------------------------------------------------'
            '----------------------------------------------- \n\n')
        self.assertEqual(expected_output, the_game_printed_this)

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
        path = pathlib.Path('../text_files/basic_tutorial.txt')
        self.assertTrue(path.is_file())
