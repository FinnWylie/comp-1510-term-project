import io
from unittest import TestCase
from unittest.mock import patch

from combat import try_boss_encounter


class Test(TestCase):
    def test_try_boss_encounter_in_underspace_on_space(self):
        character = {'ship_level': 4, 'location': (18, 1), 'overworld': False}
        actual = try_boss_encounter(character)
        expected = False
        self.assertEqual(expected, actual)

    def test_try_boss_encounter_in_underspace_off_space(self):
        character = {'ship_level': 4, 'location': (8, 1), 'overworld': False}
        actual = try_boss_encounter(character)
        expected = False
        self.assertEqual(expected, actual)

    def test_try_boss_encounter_wrong_space(self):
        character = {'ship_level': 4, 'location': (8, 1), 'overworld': True}
        actual = try_boss_encounter(character)
        expected = False
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', '', '', '', '', '', '', '', '', '', ''])
    def test_try_boss_encounter_correct_space_die(self, _):
        character = {'ship_level': 4, 'location': (18, 1), 'overworld': True}
        actual = try_boss_encounter(character)
        expected = True
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'guns', 'guns', 'guns', 'laser', 'guns', 'laser', 'laser', 'guns',
                                          'guns', 'laser', 'laser', 'guns', 'laser', 'laser', 'guns',
                                          'laser', 'guns', 'laser', 'guns', 'laser'])
    def test_try_boss_encounter_correct_space_win(self, _):
        character = {'ship_level': 4, 'location': (18, 1), 'overworld': True}
        actual = try_boss_encounter(character)
        expected = False
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'aaa', ''])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_try_boss_encounter_print_guns_1(self, mock_output, _, __):
        character = {'ship_level': 4, 'location': (18, 1), 'overworld': True}
        try_boss_encounter(character)
        actual = mock_output.getvalue()
        with open('./spaceship_ascii_art/guns_1.txt') as ship_art:
            expected = (f'It\'s finally time for the all-out assault. Hopefully it\'s not as bad as it seems...\n'
                        f'Press return to begin.\n{ship_art.read()}\n')
        self.assertEqual(expected, actual)
