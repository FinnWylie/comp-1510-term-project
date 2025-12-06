from unittest import TestCase

from movement import move_character


class Test(TestCase):
    def test_move_character_north_one(self):
        character = {'ship_level': 1, 'location': (0, 2), 'speed': 1, 'direction': 'north', 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'empty', (1, 1): 'empty',
                 (2, 1): 'empty', (0, 2): 'empty', (1, 2): 'empty', (2, 2): 'empty'}
        expected = ((0, 1), move_character(character, board))
        actual = (character['location'], True)
        self.assertEqual(expected, actual)

    def test_move_character_south_one(self):
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 1, 'direction': 'south', 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'empty', (1, 1): 'empty',
                 (2, 1): 'empty', (0, 2): 'empty', (1, 2): 'empty', (2, 2): 'empty'}
        expected = ((0, 1), move_character(character, board))
        actual = (character['location'], True)
        self.assertEqual(expected, actual)

    def test_move_character_east_one(self):
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 1, 'direction': 'east', 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'empty', (1, 1): 'empty',
                 (2, 1): 'empty', (0, 2): 'empty', (1, 2): 'empty', (2, 2): 'empty'}
        expected = ((1, 0), move_character(character, board))
        actual = (character['location'], True)
        self.assertEqual(expected, actual)

    def test_move_character_west_one(self):
        character = {'ship_level': 1, 'location': (2, 2), 'speed': 1, 'direction': 'west', 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'empty', (1, 1): 'empty',
                 (2, 1): 'empty', (0, 2): 'empty', (1, 2): 'empty', (2, 2): 'empty'}
        expected = ((1, 2), move_character(character, board))
        actual = (character['location'], True)
        self.assertEqual(expected, actual)

    def test_move_character_north_multiple(self):
        character = {'ship_level': 1, 'location': (0, 2), 'speed': 2, 'direction': 'north', 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'empty', (1, 1): 'empty',
                 (2, 1): 'empty', (0, 2): 'empty', (1, 2): 'empty', (2, 2): 'empty'}
        expected = ((0, 0), move_character(character, board))
        actual = (character['location'], True)
        self.assertEqual(expected, actual)

    def test_move_character_south_multiple(self):
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 2, 'direction': 'south', 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'empty', (1, 1): 'empty',
                 (2, 1): 'empty', (0, 2): 'empty', (1, 2): 'empty', (2, 2): 'empty'}
        expected = ((0, 2), move_character(character, board))
        actual = (character['location'], True)
        self.assertEqual(expected, actual)

    def test_move_character_east_multiple(self):
        character = {'ship_level': 1, 'location': (0, 0), 'speed': 2, 'direction': 'east', 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'empty', (1, 1): 'empty',
                 (2, 1): 'empty', (0, 2): 'empty', (1, 2): 'empty', (2, 2): 'empty'}
        expected = ((2, 0), move_character(character, board))
        actual = (character['location'], True)
        self.assertEqual(expected, actual)

    def test_move_character_west_multiple(self):
        character = {'ship_level': 1, 'location': (2, 2), 'speed': 2, 'direction': 'west', 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'empty', (1, 1): 'empty',
                 (2, 1): 'empty', (0, 2): 'empty', (1, 2): 'empty', (2, 2): 'empty'}
        expected = ((0, 2), move_character(character, board))
        actual = (character['location'], True)
        self.assertEqual(expected, actual)
