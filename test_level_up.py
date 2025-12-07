from unittest import TestCase

from spaceport import level_up


class Test(TestCase):
    def test_level_up_lower_bound_low_level(self):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 1}
        level_up(character)
        actual = character['ship_level']
        expected = 2
        self.assertEqual(expected, actual)

    def test_level_up_upper_bound_low_level(self):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 3}
        level_up(character)
        actual = character['ship_level']
        expected = 2
        self.assertEqual(expected, actual)

    def test_level_up_below_lower_bound_low_level(self):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 0}
        level_up(character)
        actual = character['ship_level']
        expected = 1
        self.assertEqual(expected, actual)

    def test_level_up_above_upper_bound_low_level(self):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 4}
        level_up(character)
        actual = character['ship_level']
        expected = 1
        self.assertEqual(expected, actual)

    def test_level_up_in_bound_low_level(self):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 2}
        level_up(character)
        actual = character['ship_level']
        expected = 2
        self.assertEqual(expected, actual)

    def test_level_up_lower_bound_high_level(self):
        character = {'ship_level': 3, 'location': (11, 13), 'trips_completed': 1}
        level_up(character)
        actual = character['ship_level']
        expected = 4
        self.assertEqual(expected, actual)

    def test_level_up_upper_bound_high_level(self):
        character = {'ship_level': 3, 'location': (11, 13), 'trips_completed': 3}
        level_up(character)
        actual = character['ship_level']
        expected = 4
        self.assertEqual(expected, actual)

    def test_level_up_below_lower_bound_high_level(self):
        character = {'ship_level': 3, 'location': (11, 13), 'trips_completed': 0}
        level_up(character)
        actual = character['ship_level']
        expected = 3
        self.assertEqual(expected, actual)

    def test_level_up_above_upper_bound_high_level(self):
        character = {'ship_level': 3, 'location': (11, 13), 'trips_completed': 4}
        level_up(character)
        actual = character['ship_level']
        expected = 3
        self.assertEqual(expected, actual)

    def test_level_up_in_bound_high_level(self):
        character = {'ship_level': 3, 'location': (11, 13), 'trips_completed': 2}
        level_up(character)
        actual = character['ship_level']
        expected = 4
        self.assertEqual(expected, actual)

    def test_level_up_lower_bound_above_level_bound(self):
        character = {'ship_level': 4, 'location': (11, 13), 'trips_completed': 1}
        level_up(character)
        actual = character['ship_level']
        expected = 4
        self.assertEqual(expected, actual)

    def test_level_up_upper_bound_above_level_bound(self):
        character = {'ship_level': 4, 'location': (11, 13), 'trips_completed': 3}
        level_up(character)
        actual = character['ship_level']
        expected = 4
        self.assertEqual(expected, actual)

    def test_level_up_below_lower_bound_above_level_bound(self):
        character = {'ship_level': 4, 'location': (11, 13), 'trips_completed': 0}
        level_up(character)
        actual = character['ship_level']
        expected = 4
        self.assertEqual(expected, actual)

    def test_level_up_above_upper_bound_above_level_bound(self):
        character = {'ship_level': 4, 'location': (11, 13), 'trips_completed': 4}
        level_up(character)
        actual = character['ship_level']
        expected = 4
        self.assertEqual(expected, actual)

    def test_level_up_in_bound_above_level_bound(self):
        character = {'ship_level': 4, 'location': (11, 13), 'trips_completed': 2}
        level_up(character)
        actual = character['ship_level']
        expected = 4
        self.assertEqual(expected, actual)
