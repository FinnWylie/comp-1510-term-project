from unittest import TestCase
from unittest.mock import patch

from combat import encounter_enemy


class Test(TestCase):
    @patch('builtins.input', side_effect=['', 'guns', 'guns'])
    @patch('random.randint', return_value=1)
    def test_encounter_enemy_underspace(self, _, __):
        character = {'ship_level': 1, 'location': (0, 0), 'overworld': False}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_neutral', (2, 0): 'empty_empire'}
        actual = encounter_enemy(character, board)
        expected = True
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'guns', 'guns'])
    @patch('random.randint', return_value=1)
    def test_encounter_enemy_empty_empire(self, _, __):
        character = {'ship_level': 1, 'location': (2, 0), 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_neutral', (2, 0): 'empty_empire'}
        actual = encounter_enemy(character, board)
        expected = True
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'guns', 'guns'])
    @patch('random.randint', return_value=2)
    def test_encounter_enemy_empty_neutral_no_combat(self, _, __):
        character = {'ship_level': 1, 'location': (1, 0), 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_neutral', (2, 0): 'empty_empire'}
        actual = encounter_enemy(character, board)
        expected = True
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'guns', 'guns'])
    @patch('random.randint', return_value=4)
    def test_encounter_enemy_empty_pirate_no_combat(self, _, __):
        character = {'ship_level': 1, 'location': (0, 0), 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_neutral', (2, 0): 'empty_empire'}
        actual = encounter_enemy(character, board)
        expected = True
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'guns', 'guns'])
    @patch('random.randint', return_value=1)
    def test_encounter_enemy_empty_neutral_combat_win(self, _, __):
        character = {'ship_level': 1, 'location': (1, 0), 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_neutral', (2, 0): 'empty_empire'}
        actual = encounter_enemy(character, board)
        expected = True
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'guns', 'guns'])
    @patch('random.randint', return_value=1)
    def test_encounter_enemy_empty_pirate_combat_win(self, _, __):
        character = {'ship_level': 1, 'location': (0, 0), 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_neutral', (2, 0): 'empty_empire'}
        actual = encounter_enemy(character, board)
        expected = True
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'aaa', 'guns'])
    @patch('random.randint', return_value=1)
    def test_encounter_enemy_empty_neutral_combat_loss(self, _, __):
        character = {'ship_level': 1, 'location': (1, 0), 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_neutral', (2, 0): 'empty_empire'}
        actual = encounter_enemy(character, board)
        expected = False
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'aaa', 'guns'])
    @patch('random.randint', return_value=1)
    def test_encounter_enemy_empty_pirate_combat_loss(self, _, __):
        character = {'ship_level': 1, 'location': (0, 0), 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_neutral', (2, 0): 'empty_empire'}
        actual = encounter_enemy(character, board)
        expected = False
        self.assertEqual(expected, actual)
