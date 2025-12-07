from unittest import TestCase

from spaceport import create_quest_goals


class Test(TestCase):
    def test_create_quest_goals(self):
        actual = create_quest_goals()
        expected = {'quest_1': ((12, 13), None), 'quest_2': ((0, 7), None), 'quest_3': ((2, 16), (2, 17), (3, 17)),
                    'quest_4': ((17, 17), (18, 17)), 'quest_5': ((3, 0), None), 'quest_6': ((18, 1), None),
                    'quest_7': ((12, 13), (0, 7), (2, 16), (2, 17), (3, 17), (17, 17), (18, 17), (3, 0))}
        self.assertEqual(expected, actual)
