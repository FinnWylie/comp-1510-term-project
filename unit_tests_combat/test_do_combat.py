import io
from unittest import TestCase
from unittest.mock import patch

from combat import do_combat


class Test(TestCase):
    @patch('builtins.input', side_effect=['', 'guns', 'guns'])
    @patch('random.randint', return_value=1)
    def test_do_combat_counter_normal(self, _, __):
        difficulty = 2
        expected = True
        actual = do_combat(difficulty)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'laser', 'guns'])
    @patch('random.randint', return_value=2)
    def test_do_combat_counter_double_increase(self, _, __):
        difficulty = 2
        expected = True
        actual = do_combat(difficulty)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'laser', ''])
    @patch('random.randint', return_value=2)
    def test_do_combat_return_true(self, _, __):
        difficulty = 1
        expected = True
        actual = do_combat(difficulty)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'aaa', ''])
    @patch('random.randint', return_value=2)
    def test_do_combat_return_false(self, _, __):
        difficulty = 1
        expected = False
        actual = do_combat(difficulty)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', 'laser', ''])
    @patch('random.randint', return_value=2)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_do_combat_print_correctly(self, mock_output, _, __):
        difficulty = 1
        do_combat(difficulty)
        actual = mock_output.getvalue()
        with open('./spaceship_ascii_art/laser_1.txt') as ship_art:
            expected = (f'A group of pirate ships appear around you, clearly targeting you.\nYou know you will have to '
                        f'have a quick trigger finger to survive.\nWhen you were in the military there was a saying '
                        f'that was drilled into your head:\n\n'
                        f'"Box-like with bullets, blast \'em with your big \'guns\'.\n'
                        f'Lanky and rounded launching rays, light \'em up with your \'laser\'."\n\n'
                        f'Press return to begin combat.'
                        f'\n{ship_art.read()}\n'
                        f'You still have your skills, but you know it won\'t always be this easy.\n'
                        f'Staying in underspace during these long trips would probably be a smart idea.\n')
            self.assertEqual(expected, actual)
