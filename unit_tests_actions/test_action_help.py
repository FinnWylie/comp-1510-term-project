import io
import unittest
from unittest import TestCase
from unittest.mock import patch

from actions import action_help


class Test(TestCase):
    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_general_underspace(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (1, 1), 'speed': 0, 'overworld': False}
        action_type = 'general'
        action_help(board, character, action_type)
        expected = ('You are in Underspace. Your possible actions are the following: (\'north\', \'south\', \'east\', '
                    '\'west\', \'speed\', \'surface\', \'help\').\n'
                    'To change your direction: ensure your speed is 0, then enter a new direction.\n'
                    'To change your speed: enter \'speed\' and when prompted enter your desired speed as an integer.\n'
                    'To return to the overworld": ensure your speed is 0, then take the \'surface\' action.\nPlease '
                    'take care to ensure you do not surface in the same location as another object.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_general_spaceport(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (1, 1), 'speed': 0, 'overworld': True}
        action_type = 'general'
        action_help(board, character, action_type)
        expected = ('You are at a Spaceport. Your possible actions are the following: (\'north\', \'south\', \'east\','
                    ' \'west\', \'speed\', \'dock\', \'help\').\n'
                    'To enter the spaceport menu: ensure your speed is 0, then enter \'dock\'.\n'
                    'To return to space: enter a direction, then increase your speed.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_general_empty(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        action_type = 'general'
        action_help(board, character, action_type)
        expected = ('You are in space. Your possible actions are the following: '
                    '(\'north\', \'south\', \'east\', \'west\', \'speed\', \'dive\', \'help\').\n'
                    'To enter Underspace: ensure your speed is 0, then take the \'dive\' action.\n'
                    'To change your direction: ensure your speed is 0, then enter a new direction.\n'
                    'To change your speed: enter \'speed\' and when prompted enter your desired speed as an integer.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_1_lower_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 0. The speeds you are able to go are: (0, 1, 2, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_2_lower_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 2, 'location': (0, 0), 'speed': 0, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 0. The speeds you are able to go are: (0, 1, 2, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_3_lower_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 3, 'location': (0, 0), 'speed': 0, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 0. The speeds you are able to go are: (0, 1, 2, 3, 4, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_4_lower_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 4, 'location': (0, 0), 'speed': 0, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 0. The speeds you are able to go are: (0, 1, 2, 3, 4, 5, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_1_upper_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 2, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 2. The speeds you are able to go are: (0, 1, 2, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_2_upper_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 2, 'location': (0, 0), 'speed': 2, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 2. The speeds you are able to go are: (0, 1, 2, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_3_upper_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 3, 'location': (0, 0), 'speed': 4, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 4. The speeds you are able to go are: (0, 1, 2, 3, 4, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_4_upper_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 4, 'location': (0, 0), 'speed': 5, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 5. The speeds you are able to go are: (0, 1, 2, 3, 4, 5, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_1_in_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 1, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 1. The speeds you are able to go are: (0, 1, 2, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_2_in_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 2, 'location': (0, 0), 'speed': 1, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 1. The speeds you are able to go are: (0, 1, 2, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_3_in_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 3, 'location': (0, 0), 'speed': 1, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 1. The speeds you are able to go are: (0, 1, 2, 3, 4, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_action_help_speed_level_4_in_bound(self, mock_output):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 4, 'location': (0, 0), 'speed': 1, 'overworld': True}
        action_type = 'speed'
        action_help(board, character, action_type)
        expected = ('Your current speed is 1. The speeds you are able to go are: (0, 1, 2, 3, 4, 5, \'help\').\n'
                    'To change direction, enter or exit underspace, dock at a spaceport your speed must be 0.\n'
                    'If you wish to return to the general action input, enter the speed \'0\'.\n')
        self.assertEqual(expected, mock_output.getvalue())
