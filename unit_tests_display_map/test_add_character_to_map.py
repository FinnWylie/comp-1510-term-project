import pathlib
from unittest import TestCase

from display_map import add_character_to_map


class Test(TestCase):
    def test_add_character_to_map_file_exists_before_function(self):
        path = pathlib.Path('../maps/display_map.txt')
        self.assertTrue(path.is_file())

    def test_add_character_to_map_file_exists_after_function(self):
        add_character_to_map({'direction': 'north', 'location': (0, 0), 'overworld': True})
        path = pathlib.Path('../maps/display_map.txt')
        self.assertTrue(path.is_file())

    def test_add_character_to_map_file_north_icon_test(self):
        add_character_to_map({'direction': 'north', 'location': (0, 0), 'overworld': True})
        with open('../maps/display_map.txt', 'r') as map_file:
            self.assertTrue('ᐃ' in map_file.read())

    def test_add_character_to_map_file_south_icon_test(self):
        add_character_to_map({'direction': 'south', 'location': (0, 0), 'overworld': True})
        with open('../maps/display_map.txt', 'r') as map_file:
            self.assertTrue('ᐁ' in map_file.read())

    def test_add_character_to_map_file_east_icon_test(self):
        add_character_to_map({'direction': 'east', 'location': (0, 0), 'overworld': True})
        with open('../maps/display_map.txt', 'r') as map_file:
            self.assertTrue('ᐅ' in map_file.read())

    def test_add_character_to_map_file_west_icon_test(self):
        add_character_to_map({'direction': 'west', 'location': (0, 0), 'overworld': True})
        with open('../maps/display_map.txt', 'r') as map_file:
            self.assertTrue('ᐊ' in map_file.read())

    def test_add_character_to_map_file_in_underspace(self):
        add_character_to_map({'direction': 'west', 'location': (0, 0), 'overworld': False})
        with open('../maps/display_map.txt', 'r') as map_file:
            self.assertFalse('#' in map_file.read() or '$' in map_file.read() or '§' in map_file.read() or ':' in
                             map_file.read())

    def test_add_character_to_map_file_in_overworld(self):
        add_character_to_map({'direction': 'west', 'location': (0, 0), 'overworld': True})
        with open('../maps/display_map.txt', 'r') as map_file:
            self.assertTrue('#' in map_file.read() or '$' in map_file.read() or '§' in map_file.read() or ':' in
                            map_file.read())

    def test_add_character_to_map_file_length_same_before_and_after(self):
        with open('../maps/display_map.txt', 'r') as map_file:
            before_length = len(map_file.read())
        add_character_to_map({'direction': 'west', 'location': (0, 0), 'overworld': True})
        with open('../maps/display_map.txt', 'r') as map_file:
            after_length = len(map_file.read())
        self.assertEqual(before_length, after_length)
