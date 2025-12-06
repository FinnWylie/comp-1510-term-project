import io
import unittest
from unittest import TestCase
from unittest.mock import patch

from actions import validate_speed


class Test(TestCase):
    def test_validate_speed_speed_lower_bound_low_level(self):
        character = {'ship_level': 1}
        desired_speed = 0
        expected = (True, 0)
        actual = validate_speed(character, desired_speed)
        self.assertEqual(expected, actual)

    def test_validate_speed_speed_in_bound_low_level(self):
        character = {'ship_level': 1}
        desired_speed = 1
        expected = (True, 1)
        actual = validate_speed(character, desired_speed)
        self.assertEqual(expected, actual)

    def test_validate_speed_speed_upper_bound_low_level(self):
        character = {'ship_level': 1}
        desired_speed = 2
        expected = (True, 2)
        actual = validate_speed(character, desired_speed)
        self.assertEqual(expected, actual)

    def test_validate_speed_speed_lower_bound_high_level(self):
        character = {'ship_level': 4}
        desired_speed = 0
        expected = (True, 0)
        actual = validate_speed(character, desired_speed)
        self.assertEqual(expected, actual)

    def test_validate_speed_speed_in_bound_high_level(self):
        character = {'ship_level': 4}
        desired_speed = 3
        expected = (True, 3)
        actual = validate_speed(character, desired_speed)
        self.assertEqual(expected, actual)

    def test_validate_speed_speed_upper_bound_high_level(self):
        character = {'ship_level': 4}
        desired_speed = 5
        expected = (True, 5)
        actual = validate_speed(character, desired_speed)
        self.assertEqual(expected, actual)

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_validate_speed_speed_below_lower_bound_low_level(self, mock_output):
        character = {'ship_level': 1}
        desired_speed = -55
        expected = ((False, 0), 'Entered speed must be one of the following (0, 1, 2, \'help\'). Enter \'help\' for '
                                'more information.\n')
        actual = (validate_speed(character, desired_speed), mock_output.getvalue())
        self.assertEqual(expected, actual)

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_validate_speed_speed_above_upper_bound_low_level(self, mock_output):
        character = {'ship_level': 1}
        desired_speed = 17
        expected = ((False, 0), 'Entered speed must be one of the following (0, 1, 2, \'help\'). Enter \'help\' for '
                                'more information.\n')
        actual = (validate_speed(character, desired_speed), mock_output.getvalue())
        self.assertEqual(expected, actual)

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_validate_speed_speed_below_lower_bound_high_level(self, mock_output):
        character = {'ship_level': 4}
        desired_speed = -55
        expected = ((False, 0), 'Entered speed must be one of the following (0, 1, 2, 3, 4, 5, \'help\'). Enter '
                                '\'help\' for more information.\n')
        actual = (validate_speed(character, desired_speed), mock_output.getvalue())
        self.assertEqual(expected, actual)

    @unittest.mock.patch('sys.stdout', new_callable=io.StringIO)
    def test_validate_speed_speed_above_upper_bound_high_level(self, mock_output):
        character = {'ship_level': 4}
        desired_speed = 17
        expected = ((False, 0), 'Entered speed must be one of the following (0, 1, 2, 3, 4, 5, \'help\'). Enter '
                                '\'help\' for more information.\n')
        actual = (validate_speed(character, desired_speed), mock_output.getvalue())
        self.assertEqual(expected, actual)
