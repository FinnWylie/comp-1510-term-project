import io
import unittest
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

    @patch('builtins.input', side_effect=[5, 1])
    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_get_speed_second_try(self, mock_output, _):
        board = {(0, 0): 'empty'}
        character = {'ship_level': 1, 'location': (0, 0)}
        expected = ((True, 1), "Entered speed must be one of the following (0, 1, 2, 'help'). "
                               "Enter 'help' for more information.\n")
        actual = (get_speed(board, character), mock_output.getvalue())
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['d', 1])
    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_get_speed_letter_second_try(self, mock_output, _):
        board = {(0, 0): 'empty'}
        character = {'ship_level': 1, 'location': (0, 0)}
        expected = ((True, 1), "Speed must be an integer.\n")
        actual = (get_speed(board, character), mock_output.getvalue())
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['help', 1])
    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_get_speed_help_then_second_try(self, mock_output, _):
        board = {(0, 0): 'empty'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 1}
        expected = ((True, 1), 'Your current speed is 1. The speeds you are able to go are: (0, 1, 2, \'help\').\n'
                               'To change direction, enter or exit underspace, dock at a spaceport your speed '
                               'must be 0.\n'
                               'If you wish to return to the general action input, enter the speed \'0\'.\n')
        actual = (get_speed(board, character), mock_output.getvalue())
        self.assertEqual(expected, actual)
