import io
import pathlib
from unittest import TestCase
from unittest.mock import patch

from combat import combat_boss


class Test(TestCase):
    @patch('builtins.input', side_effect=[''])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_combat_boss_print_guns_1(self, mock_output, _, __):
        combat_boss(0)
        actual = mock_output.getvalue()
        with open('../spaceship_ascii_art/guns_1.txt') as ship_art:
            expected = f'{ship_art.read()}\n'
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=[''])
    @patch('random.randint', return_value=1)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_combat_boss_print_guns_2(self, mock_output, _, __):
        combat_boss(1)
        actual = mock_output.getvalue()
        with open('../spaceship_ascii_art/guns_2.txt') as ship_art:
            expected = f'{ship_art.read()}\n'
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=[''])
    @patch('random.randint', return_value=2)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_combat_boss_print_laser_1(self, mock_output, _, __):
        combat_boss(2)
        actual = mock_output.getvalue()
        with open('../spaceship_ascii_art/laser_1.txt') as ship_art:
            expected = f'{ship_art.read()}\n'
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=[''])
    @patch('random.randint', return_value=3)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_combat_boss_print_laser_2(self, mock_output, _, __):
        combat_boss(3)
        actual = mock_output.getvalue()
        with open('../spaceship_ascii_art/laser_2.txt') as ship_art:
            expected = f'{ship_art.read()}\n'
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['guns'])
    @patch('random.randint', return_value=0)
    def test_combat_boss_input_correct_guns_1(self, _, __):
        expected = True
        actual = combat_boss(0)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['guns'])
    @patch('random.randint', return_value=1)
    def test_combat_boss_input_correct_guns_2(self, _, __):
        expected = True
        actual = combat_boss(1)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['laser'])
    @patch('random.randint', return_value=2)
    def test_combat_boss_input_correct_laser_1(self, _, __):
        expected = True
        actual = combat_boss(2)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['laser'])
    @patch('random.randint', return_value=3)
    def test_combat_boss_input_correct_laser_2(self, _, __):
        expected = True
        actual = combat_boss(3)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa'])
    @patch('random.randint', return_value=0)
    def test_combat_boss_input_wrong_guns_1(self, _, __):
        expected = False
        actual = combat_boss(0)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa'])
    @patch('random.randint', return_value=1)
    def test_combat_boss_input_wrong_guns_2(self, _, __):
        expected = False
        actual = combat_boss(1)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa'])
    @patch('random.randint', return_value=2)
    def test_combat_boss_input_wrong_laser_1(self, _, __):
        expected = False
        actual = combat_boss(2)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa'])
    @patch('random.randint', return_value=3)
    def test_combat_boss_input_wrong_laser_2(self, _, __):
        expected = False
        actual = combat_boss(3)
        self.assertEqual(expected, actual)

    def test_combat_boss_guns_1_exists(self):
        path = pathlib.Path('../spaceship_ascii_art/guns_1.txt')
        self.assertTrue(path.is_file())

    def test_combat_boss_guns_2_exists(self):
        path = pathlib.Path('../spaceship_ascii_art/guns_2.txt')
        self.assertTrue(path.is_file())

    def test_combat_boss_laser_1_exists(self):
        path = pathlib.Path('../spaceship_ascii_art/laser_1.txt')
        self.assertTrue(path.is_file())

    def test_combat_boss_laser_2_exists(self):
        path = pathlib.Path('../spaceship_ascii_art/laser_2.txt')
        self.assertTrue(path.is_file())
