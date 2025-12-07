from unittest import TestCase
from unittest.mock import patch

from movement import check_player_location


class Test(TestCase):
    def test_check_player_location_overworld_empty(self):
        character = {'location': (0, 0), 'speed': 1, 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings', (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        expected = (False, 'pirate')
        actual = check_player_location(character, board)
        self.assertEqual(expected, actual)

    def test_check_player_location_overworld_spaceport_slow(self):
        character = {'location': (1, 1), 'speed': 1, 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings', (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        expected = (False, 'spaceport')
        actual = check_player_location(character, board)
        self.assertEqual(expected, actual)

    def test_check_player_location_overworld_spaceport_fast(self):
        character = {'location': (1, 1), 'speed': 2, 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings', (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        expected = (True, 'spaceport')
        actual = check_player_location(character, board)
        self.assertEqual(expected, actual)

    def test_check_player_location_overworld_sun(self):
        character = {'location': (0, 2), 'speed': 2, 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings', (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        expected = (True, 'sun')
        actual = check_player_location(character, board)
        self.assertEqual(expected, actual)

    def test_check_player_location_overworld_planet(self):
        character = {'location': (0, 1), 'speed': 2, 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings', (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        expected = (True, 'planet')
        actual = check_player_location(character, board)
        self.assertEqual(expected, actual)

    @patch('random.randint', return_value=1)
    def test_check_player_location_overworld_rings_slow_die(self, _):
        character = {'location': (2, 1), 'speed': 1, 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings', (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        expected = (True, 'rings')
        actual = check_player_location(character, board)
        self.assertEqual(expected, actual)

    @patch('random.randint', return_value=2)
    def test_check_player_location_overworld_rings_slow_live(self, _):
        character = {'location': (2, 1), 'speed': 1, 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings', (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        expected = (True, 'rings_safe')
        actual = check_player_location(character, board)
        self.assertEqual(expected, actual)

    def test_check_player_location_overworld_rings_fast(self):
        character = {'location': (2, 1), 'speed': 2, 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings', (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        expected = (True, 'rings')
        actual = check_player_location(character, board)
        self.assertEqual(expected, actual)

    def test_check_player_location_underspace_empty(self):
        character = {'location': (0, 0), 'speed': 2, 'overworld': False}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings', (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        expected = (False, 'empty')
        actual = check_player_location(character, board)
        self.assertEqual(expected, actual)

    def test_check_player_location_underspace_object(self):
        character = {'location': (0, 2), 'speed': 2, 'overworld': False}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings', (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        expected = (False, 'empty')
        actual = check_player_location(character, board)
        self.assertEqual(expected, actual)
