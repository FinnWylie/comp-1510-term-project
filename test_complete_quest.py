import io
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
