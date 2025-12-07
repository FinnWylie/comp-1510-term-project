from unittest import TestCase

from combat import boss_order


class Test(TestCase):
    def test_boss_order_minimum_cycles(self):
        enemies = boss_order()
        actual = next(enemies)
        expected = 0
        self.assertEqual(expected, actual)

    def test_boss_order_maximum_cycles(self):
        enemies = boss_order()
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        actual = next(enemies)
        expected = 3
        self.assertEqual(expected, actual)

    def test_boss_order_medium_number_of_cycles(self):
        enemies = boss_order()
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        next(enemies)
        actual = next(enemies)
        expected = 2
        self.assertEqual(expected, actual)
