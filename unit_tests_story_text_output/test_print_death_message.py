import io
import pathlib
from unittest import TestCase
from unittest.mock import patch

from story_text_output import print_death_message


class Test(TestCase):
    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_death_message_adrift(self, mock_output, _):
        print_death_message((True, 'adrift'))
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

    def test_print_death_message_crash_adrift_exists(self):
        path = pathlib.Path('./text_files/crash_adrift.txt')
        self.assertTrue(path.is_file())

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    def test_print_death_message_crash_adrift_return(self, _):
        expected = True
        actual = print_death_message((True, 'adrift'))
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_death_message_planet(self, mock_output, _):
        print_death_message((True, 'planet'))
        the_game_printed_this = mock_output.getvalue()
        expected_output = ('You gape in wonder at the planet slowly growing in front of you,soon you can\'t even see '
                           'the blackness of space on the peripherals of your vision.After taking a last look, you '
                           'turn your ship away, firing your thrusters before you get too close.After a few minutes, '
                           'a small purple light starts flashing and an alarm goes off.You quickly bring up the rear '
                           'camera\'s view on a screen.As you watch, a slight orange glow begins to blossom on the '
                           'ends of your ship,not blue like the engine, but the pale colour of re-entry flames.As the '
                           'blaring gravity alarm begins to fade into the background,your realize that the planet in '
                           'the screen has been growing in size, ever so slightly.After several more minutes of trying '
                           'anything you can think of, you turn your ship back around to face the planet.If you\'re '
                           'going to die on re-entry, at least you\'ll give yourself a nice view.'
                           '----------------------------------------------------------'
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

    def test_print_death_message_crash_planet_exists(self):
        path = pathlib.Path('./text_files/crash_planet.txt')
        self.assertTrue(path.is_file())

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    def test_print_death_message_crash_planet_return(self, _):
        expected = True
        actual = print_death_message((True, 'planet'))
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_death_message_rings(self, mock_output, _):
        print_death_message((True, 'rings'))
        the_game_printed_this = mock_output.getvalue()
        expected_output = ('You know flying through the rings at speed is dangerous, but you do it anyway.'
                           'As the chunks of rock streak by the cockpit windows, you realize that your skill isn\'t '
                           'the only thing that matters anymore,you\'re gonna need some luck. Actually probably a lot '
                           'of luck.Your thoughts end there, stopped by an asteroid.No one will bother to salvage your '
                           'ship as it\'s too destroyed to be worth anything to them.That means your body will be left '
                           'here too,floating disfigured,in the cold expanse,forever.'
                           '----------------------------------------------------------'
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

    def test_print_death_message_crash_rings_exists(self):
        path = pathlib.Path('./text_files/crash_rings.txt')
        self.assertTrue(path.is_file())

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', ''])
    def test_print_death_message_crash_rings_return(self, _):
        expected = True
        actual = print_death_message((True, 'rings'))
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_death_message_rings_safe(self, mock_output, _):
        print_death_message((True, 'rings_safe'))
        the_game_printed_this = mock_output.getvalue()
        expected_output = ('You know flying through the rings at speed is dangerous, but you do it anyway.As the '
                           'chunks of rock streak by the cockpit windows, you realize that your skill isn\'t the only '
                           'thing that matters anymore,you\'re gonna need some luck. Actually probably a lot of luck.'
                           'Your hands slip on the controls, slick with sweat.You get the urge to wipe them on your '
                           'pants, but you know that that will definitely kill you.Focus.Focus.You have to focus.You '
                           'can make it through.Suddenly the gray streaks around you disappear,replaced by the deep '
                           'blue water and bright white clouds of the ocean planet Sors.You realize that you somehow '
                           'made it through completely unharmed.After that many close calls, you decide that you are '
                           'never doing that again.Well at least not at that high of a speed, maybe if you put your '
                           'throttle as low as it could go...No.You can\'t think about that, you\'re not ready to risk '
                           'dying again,yet.------------------------------------------------------------------'
                           '---------------------------------- \n\n')
        self.assertEqual(expected_output, the_game_printed_this)

    def test_print_death_message_crash_rings_safe_exists(self):
        path = pathlib.Path('./text_files/crash_rings_safe.txt')
        self.assertTrue(path.is_file())

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    def test_print_death_message_crash_rings_safe_return(self, _):
        expected = False
        actual = print_death_message((True, 'rings_safe'))
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_death_message_spaceport(self, mock_output, _):
        print_death_message((True, 'spaceport'))
        the_game_printed_this = mock_output.getvalue()
        expected_output = ('Your spacecraft smashes into the spaceport, destroyed on impact.'
                           'The spaceport is badly damaged, and several thousand people are injured.Your name won\'t '
                           'be remembered, but your recklessness sure will be.'
                           '----------------------------------------------------------'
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

    def test_print_death_message_crash_spaceport_exists(self):
        path = pathlib.Path('./text_files/crash_spaceport.txt')
        self.assertTrue(path.is_file())

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', ''])
    def test_print_death_message_crash_spaceport_return(self, _):
        expected = True
        actual = print_death_message((True, 'spaceport'))
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_death_message_sun(self, mock_output, _):
        print_death_message((True, 'sun'))
        the_game_printed_this = mock_output.getvalue()
        expected_output = ('This is the first time you\'ve flow this ship using only it\'s cameras.A bright pale '
                           'orange light leaks through the cracks of the heavy, metal, sun-shade panels covering the'
                           ' windows.One of the camera feeds freezes for just long enough for you to notice.It\'s not '
                           'the first time that its happened, but it has become more frequent,that and the visual '
                           'artifacting has become more noticeable.You begin to think of the reasons that might be '
                           'causing it.As you come to the realization that it is because of the solar wind,the high '
                           'speed, charged particles coming from the sun, your screens cut off completely.Normally '
                           'that would be bad, but right now it\'s not just bad. It\'s much worse.With the sun-shade '
                           'down, you can\'t see out of your ship at all.You think for a second about putting it '
                           'up,but you know that being this close to the sun with no sun-shade means that it\'s light '
                           'would completely blind you,no matter what direction you face.Turning your ship to where '
                           'you hope the sun isn\'t, you crank your throttle,knowing your only hope of surviving is '
                           'getting out of here.An hour passes, then two, four, close to six now.The pinpricks of pale '
                           'orange light, unchanged in brightness,continue to stream through paneling protecting the '
                           'windows.Wondering what it would look like if that was your only source of light,you flick '
                           'off the overhead and auxiliary lights.As your vision adjusts to the darkness,you realize '
                           'that the metal of the sun shade is starting to take on a dim, deep, orange glow.It seems '
                           'that you pointed your ship in the wrong direction, all those hours ago.Desperately you '
                           'turn your ship to a different direction, once again hoping that it is away from the '
                           'sun.Around an hour and a half later, your ship\'s air conditioning gives up.As it slowly '
                           'begins to get hotter,you think about just how much it had been helping your anxiety to not '
                           'be directly feeling the sun\'s heat.The orange glow coming from the sun-shades, once only '
                           'visible in complete darkness,has become bright enough to see with the lights on now.It\'s '
                           'not long till it or another part of your ship gives out from the heat.You realize dryly, '
                           'that you are quite literally "going into the light".Well, at least you and your spacecraft '
                           'won\'t be floating around forever lost as another piece of space junk.'
                           '----------------------------------------------------------'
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

    def test_print_death_message_crash_sun_exists(self):
        path = pathlib.Path('./text_files/crash_sun.txt')
        self.assertTrue(path.is_file())

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    def test_print_death_message_crash_sun_return(self, _):
        expected = True
        actual = print_death_message((True, 'sun'))
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_death_message_pirate(self, mock_output, _):
        print_death_message((True, 'pirate'))
        the_game_printed_this = mock_output.getvalue()
        expected_output = ('You\'re good, but not good enough.There is just too many.Their ships aren\'t anything '
                           'special by any means, but neither is yours.Against this kind of numbers, skill only gets '
                           'you so far, and it seems like its taken you as far as it can.There were so many of them '
                           'after you that once your shields went down that was it.In their frenzy they did more '
                           'damage than the intended incapacitation, destroying your spacecraft.Well at least they '
                           'won\'t be robbing you. Though that is only because there isn\'t anything left for them to'
                           ' steal.'
                           '----------------------------------------------------------'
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

    def test_print_death_message_crash_pirate_exists(self):
        path = pathlib.Path('./text_files/crash_pirate.txt')
        self.assertTrue(path.is_file())

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', '', '', '', '', ''])
    def test_print_death_message_crash_pirate_return(self, _):
        expected = True
        actual = print_death_message((True, 'pirate'))
        self.assertEqual(expected, actual)
