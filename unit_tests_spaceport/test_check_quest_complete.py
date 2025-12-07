import io
from unittest import TestCase
from unittest.mock import patch

from spaceport import check_quest_complete


class Test(TestCase):
    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    def test_check_quest_complete_if_statement_true(self, _, __):
        character = {'ship_level': 1, 'location': (17, 17), 'trips_completed': 3}
        check_quest_complete(character)
        expected = 4
        actual = character['trips_completed']
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    def test_check_quest_complete_if_statement_false(self, _, __):
        character = {'ship_level': 1, 'location': (17, 2), 'trips_completed': 3}
        check_quest_complete(character)
        expected = 3
        actual = character['trips_completed']
        self.assertEqual(expected, actual)
