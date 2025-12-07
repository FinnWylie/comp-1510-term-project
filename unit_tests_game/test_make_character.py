from unittest import TestCase

from game import make_character


class Test(TestCase):
    def test_make_character(self):
        expected = {'ship_level': 1, 'location': (14, 18), 'speed': 0, 'direction': 'north', 'overworld': True,
                    'trips_completed': 0}
        actual = make_character()
        self.assertEqual(expected, actual)
