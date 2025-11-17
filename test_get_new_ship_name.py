import io
from unittest import TestCase
from unittest.mock import patch

from game import get_new_ship_name


class Test(TestCase):
    @patch('builtins.input', side_effect=["ship_01", "yes"])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_get_new_ship_name(self, mock_output, _):
        get_new_ship_name()
        actual = mock_output.getvalue()
        expected = "Are you sure you want to name your spacecraft ship_01? Enter yes or no.\n"
        self.assertEqual(expected, actual)
