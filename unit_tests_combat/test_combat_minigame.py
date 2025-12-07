import io
import pathlib
from unittest import TestCase
from unittest.mock import patch

from combat import combat_minigame


class Test(TestCase):
    @patch('builtins.input', side_effect=[''])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_combat_minigame_print_guns_1(self, mock_output, _, __):
        combat_minigame()
        actual = mock_output.getvalue()
        with open('./spaceship_ascii_art/guns_1.txt') as ship_art:
            expected = f'{ship_art.read()}\n'
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=[''])
    @patch('random.randint', return_value=1)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_combat_minigame_print_guns_2(self, mock_output, _, __):
        combat_minigame()
        actual = mock_output.getvalue()
        with open('./spaceship_ascii_art/guns_2.txt') as ship_art:
            expected = f'{ship_art.read()}\n'
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=[''])
    @patch('random.randint', return_value=2)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_combat_minigame_print_laser_1(self, mock_output, _, __):
        combat_minigame()
        actual = mock_output.getvalue()
        with open('./spaceship_ascii_art/laser_1.txt') as ship_art:
            expected = f'{ship_art.read()}\n'
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=[''])
    @patch('random.randint', return_value=3)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_combat_minigame_print_laser_2(self, mock_output, _, __):
        combat_minigame()
        actual = mock_output.getvalue()
        with open('./spaceship_ascii_art/laser_2.txt') as ship_art:
            expected = f'{ship_art.read()}\n'
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['guns'])
    @patch('random.randint', return_value=0)
    def test_combat_minigame_input_correct_guns_1(self, _, __):
        expected = True
        actual = combat_minigame()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['guns'])
    @patch('random.randint', return_value=1)
    def test_combat_minigame_input_correct_guns_2(self, _, __):
        expected = True
        actual = combat_minigame()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['laser'])
    @patch('random.randint', return_value=2)
    def test_combat_minigame_input_correct_laser_1(self, _, __):
        expected = True
        actual = combat_minigame()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['laser'])
    @patch('random.randint', return_value=3)
    def test_combat_minigame_input_correct_laser_2(self, _, __):
        expected = True
        actual = combat_minigame()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa'])
    @patch('random.randint', return_value=0)
    def test_combat_minigame_input_wrong_guns_1(self, _, __):
        expected = False
        actual = combat_minigame()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa'])
    @patch('random.randint', return_value=1)
    def test_combat_minigame_input_wrong_guns_2(self, _, __):
        expected = False
        actual = combat_minigame()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa'])
    @patch('random.randint', return_value=2)
    def test_combat_minigame_input_wrong_laser_1(self, _, __):
        expected = False
        actual = combat_minigame()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['aaa'])
    @patch('random.randint', return_value=3)
    def test_combat_minigame_input_wrong_laser_2(self, _, __):
        expected = False
        actual = combat_minigame()
        self.assertEqual(expected, actual)

    def test_combat_minigame_guns_1_exists(self):
        path = pathlib.Path('./spaceship_ascii_art/guns_1.txt')
        self.assertTrue(path.is_file())

    def test_combat_minigame_guns_2_exists(self):
        path = pathlib.Path('./spaceship_ascii_art/guns_2.txt')
        self.assertTrue(path.is_file())

    def test_combat_minigame_laser_1_exists(self):
        path = pathlib.Path('./spaceship_ascii_art/laser_1.txt')
        self.assertTrue(path.is_file())

    def test_combat_minigame_laser_2_exists(self):
        path = pathlib.Path('./spaceship_ascii_art/laser_2.txt')
        self.assertTrue(path.is_file())
