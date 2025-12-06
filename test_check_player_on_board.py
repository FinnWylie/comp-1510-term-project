import io
from unittest import TestCase
from unittest.mock import patch

from movement import check_player_on_board


class Test(TestCase):
    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_check_player_on_board_false(self, mock_output, _):
        character = {'ship_level': 1, 'location': (50, 23), 'speed': 1, 'direction': 'south', 'overworld': True}
        board = {(0, 0): 'empty', (1, 0): 'empty', (2, 0): 'empty', (0, 1): 'planet', (1, 1): 'spaceport',
                 (2, 1): 'rings',
                 (0, 2): 'sun', (1, 2): 'empty', (2, 2): 'empty'}
        check_player_on_board(character, board)
        the_game_printed_this = mock_output.getvalue()
        expected_output = ('It\'s always dark in space, but it feels like it is even darker when you are this far from '
                           'the sun. In practice, itdoesn\'t change much about your experience this far away from the '
                           'inner planets. That thought doesn\'t help to ease theslight uncomfortability you have '
                           'being this far from other spacecraft. Especially knowing that your "new" ship isfairly '
                           'old and unreliable.A few days into your journey, after checking the autonav system you '
                           'realise that in fact hasn\'t been working for awhile now. No error lights or alarms were '
                           'triggerd either, that\'s not good. You begin to wonder if there are issueswith other '
                           'systems in your ship that you haven\'t noticed yet. Several hours of comparing the '
                           'measurementsdisplayed on instruments to the real thing, you notice the fuel gauge is off. '
                           'It wouldn\'t be a huge deal usually, butthe autonav system had set your speed so high that '
                           'slowing down took a lot of fuel, a lot more fuel than you shouldhave used it seems.You '
                           'decide to fly in the overworld, straight towards a main trade route. The plan was '
                           'relatively simple, send yourselfin the right direction, cut your engines, then let inertia '
                           'do the work. There was enough food and water on the ship tolast you a few weeks, so that '
                           'wasn\'t a problem. The main worry was pirates. A smallish ship travelling alone in '
                           'theoverworld is practically begging for pirates to raid it. Maybe if you get attacked '
                           'they\'ll let you live, and you caneventually find your way back tp tje inner system. '
                           'You realize there is a glaring issue with that idea, you had workedas an Empire pilot. '
                           'Even if that isn\'t your current job, they won\'t care and will just kill you anyway.In '
                           'the end, all of your worst assumptions came true. It seems like they pirates agreed with '
                           'your assessment of yourship being the ideal target. They also agreed with not letting '
                           'you live.----------------------------------------------------------'
                           '------------------------------------------ '
                           '\n\n'
                           ' ██████╗  █████╗ ███╗   ███╗███████╗     ██████╗ ██╗   ██╗███████╗██████╗\n'
                           '██╔════╝ ██╔══██╗████╗ ████║██╔════╝    ██╔═══██╗██║   ██║██╔════╝██╔══██╗\n'
                           '██║  ███╗███████║██╔████╔██║█████╗      ██║   ██║██║   ██║█████╗  ██████╔╝\n'
                           '██║   ██║██╔══██║██║╚██╔╝██║██╔══╝      ██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗\n'
                           '╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗    ╚██████╔╝ ╚████╔╝ ███████╗██║  ██║\n'
                           ' ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝     ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝\n'
                           '')
        self.assertEqual(expected_output, the_game_printed_this)
