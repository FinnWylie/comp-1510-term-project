from unittest import TestCase

from actions import validate_action


class Test(TestCase):
    def test_validate_action_allowed_empty_underspace(self):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': False}
        desired_action = 'east'
        expected = (True, 'east')
        actual = validate_action(board, character, desired_action)
        self.assertEqual(expected, actual)

    def test_validate_action_not_allowed_empty_underspace(self):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': False}
        desired_action = 'dive'
        expected = (False, 'dive')
        actual = validate_action(board, character, desired_action)
        self.assertEqual(expected, actual)

    def test_validate_action_allowed_empty_overworld(self):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        desired_action = 'east'
        expected = (True, 'east')
        actual = validate_action(board, character, desired_action)
        self.assertEqual(expected, actual)

    def test_validate_action_not_allowed_empty_overworld(self):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        desired_action = 'surface'
        expected = (False, 'surface')
        actual = validate_action(board, character, desired_action)
        self.assertEqual(expected, actual)

    def test_validate_action_allowed_spaceport(self):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (1, 1), 'speed': 0, 'overworld': True}
        desired_action = 'dock'
        expected = (True, 'dock')
        actual = validate_action(board, character, desired_action)
        self.assertEqual(expected, actual)

    def test_validate_action_not_allowed_spaceport(self):
        board = {(0, 0): 'empty', (1, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport'}
        character = {'ship_level': 1, 'location': (1, 1), 'speed': 0, 'overworld': True}
        desired_action = 'dive'
        expected = (False, 'dive')
        actual = validate_action(board, character, desired_action)
        self.assertEqual(expected, actual)
