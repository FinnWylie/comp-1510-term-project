import io
import pathlib
from unittest import TestCase
from unittest.mock import patch

from spaceport import complete_quest


class Test(TestCase):
    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_complete_quest_1(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 0}
        complete_quest(character)
        actual = mock_output.getvalue()
        expected = ('"Well its seems like the quality of the ship doesn\'t always dictate the quality of the pilot."'
                    '"Thanks for getting those goods here on time.""If you want to take on another shipment, I have a '
                    'bunch of machinery that needs to go to Maia.""It\'s quite far west of here.""That makes me '
                    'wonder. Why did we decide to keep using the cardinal directions in space?""Kind of strange '
                    'if you ask me.""Anyway, those scientists on the moon of Notus always seem to need more weird '
                    'gear,so you better get it over there quick."You begin to head to the shipyard.That comment at '
                    'the start of that conversation has cemented your plan to get a new ship.It\'s not your fault that '
                    'you ended up with a sub, one of those weird under space capable ships.It\'s just that the empire '
                    'never let you fly one before and the dealer was practically begging you to take it off hishands, '
                    'who could resist.After doing some research, you\'ve learned a few things about under space.When '
                    'you are there, you are essentially in your own dimension. If you dive into underspace, move a '
                    'distance, and thensurface again, you will have moved the same distance in the same direction '
                    'in the overworld.As you are alone in there, there is no possibility to run into Pirates.Or any '
                    'objects in the overworld for that matter. You could quite literally fly through where a planet'
                    ' would be.However, it\'s very important that you don\'t return to the overworld in the same place '
                    'something else.You wil quite literally become one with it.Another important fact is that your'
                    ' sensors cannot see out of underspace, so you won\'t know where you are.This could be challenging,'
                    ' but also fun.--------------------------------------------------------------'
                    '-------------------------------------- \n\n')
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_complete_quest_2(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 1}
        complete_quest(character)
        actual = mock_output.getvalue()
        expected = ('Seems like the scientists were eagerly awaiting that shipment.Good thing you got it there '
                    'relatively quickly.They gave you a bunch of pharmaceuticals to take to Sors the big, beautiful '
                    'ocean planet with rings.You realize that your underspace capable ship might come in very handy '
                    'here.It should make it very easy to get past those treacherous rings.Much better than what you '
                    'are used to doing, simply flying as slow as you can.You also managed to find some rudimentary '
                    'upgrades on this planet.It seems like your ship is going to be able to go twice as fast as it '
                    'used to go.--------------------------------------------------------------'
                    '-------------------------------------- \n\n')
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_complete_quest_3(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 2}
        complete_quest(character)
        actual = mock_output.getvalue()
        expected = ('This time you\'re carrying no cargo, but you\'ve been told that there\'s a big job waiting for '
                    'any capable pilot on Molae.Something about a joint military and mercenary operation into pirate '
                    'territory.Seems like they want to hit Pallas, the only planet in pirate space, hard.But that\'s '
                    'not important right now.All that matters is getting over to Molae to get that job and keep the '
                    'cash flowing.It\'s a familiar planet, far east of here. You haven\'t been there in years, but '
                    'it\'s moon, Theia is where you startedyour journey as a mercenary trader. Your slight engine '
                    'upgrade should allow you to get there a little bit faster.----------------------------------'
                    '----------------------------'
                    '-------------------------------------- \n\n')
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_complete_quest_4(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 3}
        complete_quest(character)
        actual = mock_output.getvalue()
        expected = ('Seems like your intuition was correct. That big job had something to do with this initiative '
                    'against the outlaws.They want you to head to Calypso Station.You\'re still here to make money '
                    'after all, so you\'ll pick up whatever goods you can find with the same destination,and then '
                    'make your way to that old military outpost far north-west of here.-----------------------'
                    '-----------'
                    '----------------------------'
                    '-------------------------------------- \n\n')
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_complete_quest_5(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 4}
        complete_quest(character)
        actual = mock_output.getvalue()
        expected = ('You made it to the station with plenty of time to spare.It seems like they want to spend a few '
                    'days regrowing.Well, no problem for you. You were in the military for a few decades and this is '
                    'a large military outpost,so you\'ve got plenty of friends here to catch up with.After a few days'
                    ' of resting, the order comes.You are all to head out to Palace for a large offensive.That\'s '
                    'deep into pirate space. You know how dangerous getting there could be.Thankfully your ship is '
                    'underspace capable, so you should be able to avoid most of those risks.You just will have to '
                    'make it through the joint attack and make it home.Hopefully you\'ll be able to cash in '
                    'on some of the bounties, and will be able to avoid thespace on the fringe of the empire\'s '
                    'control.-----------------------'
                    '-----------'
                    '----------------------------'
                    '-------------------------------------- \n\n')
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_complete_quest_6(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 5}
        complete_quest(character)
        actual = mock_output.getvalue()
        expected = ('Getting here, you were fine because of your under space capable ship.However, it seems like many'
                    ' others weren\'t. There were a lot of casualties on both sides.But this fight is far from over.'
                    'Hopefully you won\'t die in the chaos and can make it back to whatever spaceport you want.'
                    'There\'s been some important information going around about the defences of Pallas.It seems '
                    'like someone on the inside has leaked it.It\'ll be pretty important to remember it if you want '
                    'to get through this combat alive.~~~Audio Start~~~gunsguns*static*lasergunslaserlasergunsguns'
                    'laser*static*gunslaserlaser*static**static*gunslasergunslaser~~~Audio End~~~---------------'
                    '-----------------------------------------------'
                    '-------------------------------------- \n\n')
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_complete_quest_7(self, mock_output, _, __):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 6}
        complete_quest(character)
        actual = mock_output.getvalue()
        expected = ('Holy shit, that was one hell of a ride.Your buddies joked that you were retiring when you '
                    'left the military, but after that, you feel like it might not bea bad idea to do that.Well, '
                    'at least you plan take a break from risking your life to this extent.---------------'
                    '-----------------------------------------------'
                    '-------------------------------------- \n\n'
                    '██╗   ██╗ ██████╗ ██╗   ██╗    ██╗    ██╗ ██████╗ ███╗   ██╗    ██╗\n'
                    '╚██╗ ██╔╝██╔═══██╗██║   ██║    ██║    ██║██╔═══██╗████╗  ██║    ██║\n'
                    ' ╚████╔╝ ██║   ██║██║   ██║    ██║ █╗ ██║██║   ██║██╔██╗ ██║    ██║\n'
                    '  ╚██╔╝  ██║   ██║██║   ██║    ██║███╗██║██║   ██║██║╚██╗██║    ╚═╝\n'
                    '   ██║   ╚██████╔╝╚██████╔╝    ╚███╔███╔╝╚██████╔╝██║ ╚████║    ██╗\n'
                    '   ╚═╝    ╚═════╝  ╚═════╝      ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═══╝    ╚═╝\n'
                    'Congrats and thank you for playing my game.\n')
        self.assertEqual(expected, actual)

    def test_complete_quest_1_exists(self):
        path = pathlib.Path('../text_files/complete_quest_1.txt')
        self.assertTrue(path.is_file())

    def test_complete_quest_2_exists(self):
        path = pathlib.Path('../text_files/complete_quest_2.txt')
        self.assertTrue(path.is_file())

    def test_complete_quest_3_exists(self):
        path = pathlib.Path('../text_files/complete_quest_3.txt')
        self.assertTrue(path.is_file())

    def test_complete_quest_4_exists(self):
        path = pathlib.Path('../text_files/complete_quest_4.txt')
        self.assertTrue(path.is_file())

    def test_complete_quest_5_exists(self):
        path = pathlib.Path('../text_files/complete_quest_5.txt')
        self.assertTrue(path.is_file())

    def test_complete_quest_6_exists(self):
        path = pathlib.Path('../text_files/complete_quest_6.txt')
        self.assertTrue(path.is_file())

    def test_complete_quest_7_exists(self):
        path = pathlib.Path('../text_files/complete_quest_7.txt')
        self.assertTrue(path.is_file())

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '',
                        '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    def test_complete_quest_1_character_update(self, _, __):
        character = {'ship_level': 1, 'location': (11, 13), 'trips_completed': 0}
        complete_quest(character)
        actual = character['trips_completed']
        expected = 1
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    def test_complete_quest_2_character_update(self, _, __):
        character = {'ship_level': 1, 'location': (0, 7), 'trips_completed': 1}
        complete_quest(character)
        actual = character['trips_completed']
        expected = 2
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    def test_complete_quest_3_character_update(self, _, __):
        character = {'ship_level': 1, 'location': (2, 16), 'trips_completed': 2}
        complete_quest(character)
        actual = character['trips_completed']
        expected = 3
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    def test_complete_quest_4_character_update(self, _, __):
        character = {'ship_level': 1, 'location': (17, 17), 'trips_completed': 3}
        complete_quest(character)
        actual = character['trips_completed']
        expected = 4
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    def test_complete_quest_5_character_update(self, _, __):
        character = {'ship_level': 1, 'location': (3, 0), 'trips_completed': 4}
        complete_quest(character)
        actual = character['trips_completed']
        expected = 5
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    def test_complete_quest_6_character_update(self, _, __):
        character = {'ship_level': 1, 'location': (18, 1), 'trips_completed': 5}
        complete_quest(character)
        actual = character['trips_completed']
        expected = 6
        self.assertEqual(expected, actual)

    @patch('builtins.input',
           side_effect=['', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '',
                        '', '', '', '', '', '', '', '', '', '', '', ])
    @patch('random.randint', return_value=0)
    def test_complete_quest_7_character_update(self, _, __):
        character = {'ship_level': 1, 'location': (5, 3), 'trips_completed': 6}
        complete_quest(character)
        actual = character['trips_completed']
        expected = 7
        self.assertEqual(expected, actual)
