import io
import unittest
from unittest import TestCase
from unittest.mock import patch

from actions import get_desired_action


class Test(TestCase):
    @patch('builtins.input', side_effect=['east'])
    def test_get_desired_action_allowed_empty_underspace(self, _):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': False}
        expected = (True, 'east')
        actual = get_desired_action(board, character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa', 'east'])
    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_get_desired_action_not_allowed_empty_underspace(self, mock_output, _):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': False}
        expected = ((True, 'east'), 'That is not a valid action you can take. Enter \'help\' to see a list of '
                                    'currently possible actions.\n')
        actual = (get_desired_action(board, character), mock_output.getvalue())
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['east'])
    def test_get_desired_action_allowed_empty_overworld(self, _):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        expected = (True, 'east')
        actual = get_desired_action(board, character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa', 'east'])
    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_get_desired_action_not_allowed_empty_overworld(self, mock_output, _):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        expected = ((True, 'east'), 'That is not a valid action you can take. Enter \'help\' to see a list of '
                                    'currently possible actions.\n')
        actual = (get_desired_action(board, character), mock_output.getvalue())
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['dock'])
    def test_get_desired_action_allowed_spaceport(self, _):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (1, 1), 'speed': 0, 'overworld': True}
        expected = (True, 'dock')
        actual = get_desired_action(board, character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa', 'dock'])
    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_get_desired_action_not_allowed_spaceport(self, mock_output, _):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (1, 1), 'speed': 0, 'overworld': True}
        expected = ((True, 'dock'), 'That is not a valid action you can take. Enter \'help\' to see a list of '
                                    'currently possible actions.\n')
        actual = (get_desired_action(board, character), mock_output.getvalue())
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['speed', 1])
    def test_get_desired_action_speed(self, _):
        board = {(0, 0): 'empty'}
        character = {'ship_level': 1, 'location': (0, 0)}
        expected = (True, 1)
        actual = get_desired_action(board, character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['help', 'dock'])
    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_get_desired_action_help(self, mock_output, _):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (1, 1), 'speed': 0, 'overworld': True}
        expected = ((True, 'dock'), 'You are at a Spaceport. Your possible actions are the following: (\'north\', '
                                    '\'south\', \'east\', \'west\', \'speed\', \'dock\', \'help\').\nTo enter the '
                                    'spaceport menu: ensure your speed is 0, then enter \'dock\'.\nTo return to space: '
                                    'enter a direction, then increase your speed.\n')
        actual = (get_desired_action(board, character), mock_output.getvalue())
        self.assertEqual(expected, actual)
