import io
from unittest import TestCase
from unittest.mock import patch

from spaceport import redirect_player


class Test(TestCase):
    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_x_coordinate_quest_1(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 0}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'12\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=1)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_y_coordinate_quest_1(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 0}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'13\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_x_coordinate_quest_2(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (0, 7), 'trips_completed': 1}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'0\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=1)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_y_coordinate_quest_2(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (0, 7), 'trips_completed': 1}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'7\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_x_coordinate_quest_3(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (2, 16), 'trips_completed': 2}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'2\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=1)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_y_coordinate_quest_3(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (2, 16), 'trips_completed': 2}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'16\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_x_coordinate_quest_4(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (17, 17), 'trips_completed': 3}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'17\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=1)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_y_coordinate_quest_4(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (17, 17), 'trips_completed': 3}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'17\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_x_coordinate_quest_5(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (3, 0), 'trips_completed': 4}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'3\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=1)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_y_coordinate_quest_5(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (3, 0), 'trips_completed': 4}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'0\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_x_coordinate_quest_6(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (18, 1), 'trips_completed': 5}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'18\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=1)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_y_coordinate_quest_6(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (18, 1), 'trips_completed': 5}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'1\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_x_coordinate_quest_7(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (18, 1), 'trips_completed': 6}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'12\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['', '', ''])
    @patch('random.randint', return_value=1)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_redirect_player_suggest_y_coordinate_quest_7(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (18, 1), 'trips_completed': 6}
        redirect_player(character)
        expected = ('"That cargo isn\'t for us, but I\'ll take a look at it to help you figure out where it\'s '
                    'supposed to go."\n"It\'s hard to read, but it looks like one of the coordinates might '
                    'be a \'13\'."\n"Safe travels."\n')
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)
