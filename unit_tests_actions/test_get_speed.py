import io
from unittest import TestCase
from unittest.mock import patch

from actions import get_speed


class Test(TestCase):
    @patch('builtins.input', side_effect=[1])
    def test_get_speed_first_try(self, _):
        board = {(0, 0): 'empty'}
        character = {'ship_level': 1, 'location': (0, 0)}
        expected = (True, 1)
        actual = get_speed(board, character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=[1])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_get_speed_second_try(self, mock_output, _):
        board = {(0, 0): 'empty'}
        character = {'ship_level': 1, 'location': (0, 0)}
        # expected = ((True, 1), "Input a speed to go.\n")
        # actual = (get_speed(board, character), mock_output.getvalue)
        # self.assertEqual(expected, actual)
        get_speed(board, character)
        a = mock_output.getvalue
        b = "hiiiii"
        self.assertEqual(a, b)

    # TODO - fix this mess...

    @patch('builtins.input', side_effect=[1, 10, 5])
    @patch('random.randint', return_value=4)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_get_speed(self, mock_output, _, __):
        board = {(0, 0): 'empty'}
        character = {'ship_level': 1, 'location': (0, 0)}
        get_speed(board, character)
        the_game_printed_this = mock_output.getvalue()
        expected_output = "eeeeefwefwf\n"
        self.assertEqual(expected_output, the_game_printed_this)
