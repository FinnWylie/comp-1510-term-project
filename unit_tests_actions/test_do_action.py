from unittest import TestCase
from unittest.mock import patch

from actions import do_action


class Test(TestCase):
    def test_do_action_north(self):
        next_action = 'north'
        character = {'direction': 'west', 'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_direction = 'north'
        actual = character['direction']
        self.assertEqual(expected_direction, actual)

    def test_do_action_south(self):
        next_action = 'south'
        character = {'direction': 'west', 'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_direction = 'south'
        actual = character['direction']
        self.assertEqual(expected_direction, actual)

    def test_do_action_east(self):
        next_action = 'east'
        character = {'direction': 'west', 'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_direction = 'east'
        actual = character['direction']
        self.assertEqual(expected_direction, actual)

    def test_do_action_west(self):
        next_action = 'west'
        character = {'direction': 'north', 'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_direction = 'west'
        actual = character['direction']
        self.assertEqual(expected_direction, actual)

    def test_do_action_dive(self):
        next_action = 'dive'
        character = {'direction': 'north', 'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': True}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_dimension = False
        actual = character['overworld']
        self.assertEqual(expected_dimension, actual)

    def test_do_action_surface(self):
        next_action = 'surface'
        character = {'direction': 'north', 'ship_level': 1, 'location': (0, 0), 'speed': 0, 'overworld': False}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_dimension = True
        actual = character['overworld']
        self.assertEqual(expected_dimension, actual)

    def test_do_action_0(self):
        next_action = '0'
        character = {'direction': 'north', 'ship_level': 4, 'location': (0, 0), 'speed': 4, 'overworld': False}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_speed = 0
        actual = character['speed']
        self.assertEqual(expected_speed, actual)

    def test_do_action_1(self):
        next_action = '1'
        character = {'direction': 'north', 'ship_level': 4, 'location': (0, 0), 'speed': 0, 'overworld': False}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_speed = 1
        actual = character['speed']
        self.assertEqual(expected_speed, actual)

    def test_do_action_2(self):
        next_action = '2'
        character = {'direction': 'north', 'ship_level': 4, 'location': (0, 0), 'speed': 0, 'overworld': False}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_speed = 2
        actual = character['speed']
        self.assertEqual(expected_speed, actual)

    def test_do_action_3(self):
        next_action = '3'
        character = {'direction': 'north', 'ship_level': 4, 'location': (0, 0), 'speed': 0, 'overworld': False}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_speed = 3
        actual = character['speed']
        self.assertEqual(expected_speed, actual)

    def test_do_action_4(self):
        next_action = '4'
        character = {'direction': 'north', 'ship_level': 4, 'location': (0, 0), 'speed': 0, 'overworld': False}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_speed = 4
        actual = character['speed']
        self.assertEqual(expected_speed, actual)

    def test_do_action_5(self):
        next_action = '5'
        character = {'direction': 'north', 'ship_level': 4, 'location': (0, 0), 'speed': 0, 'overworld': False}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_speed = 5
        actual = character['speed']
        self.assertEqual(expected_speed, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    def test_do_action_dock(self, _, __):
        next_action = 'dock'
        character = {'direction': 'north', 'ship_level': 2, 'location': (18, 17), 'speed': 0, 'overworld': False,
                     'trips_completed': 3}
        board = {(0, 0): 'empty_pirate', (1, 0): 'empty_pirate', (0, 1): 'planet', (1, 1): 'spaceport'}
        do_action(next_action, character, board)
        expected_speed = 4
        actual = character['trips_completed']
        self.assertEqual(expected_speed, actual)
