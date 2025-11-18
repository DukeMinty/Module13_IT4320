import unittest
from unittest import mock
from datetime import datetime, date
from app import enter_symbol, validate_chart_type, validate_time_series, validate_start_date, validate_end_date

##NOTE:
#I used StackOverflow to help me figure out how to do test cases for
#function that require user input, since that is how all of ours were set up.
#Reference: https://stackoverflow.com/questions/47690020/python-3-unit-tests-with-user-input

#I also used StackOverflow to help me figure out how to test for sys.exit calls
#https://stackoverflow.com/questions/15672151/is-it-possible-for-a-unit-test-to-assert-that-a-method-calls-sys-exit

##I used ChatGPT to figure out what to fill in for patches

class TestEnterSymbol(unittest.TestCase):

    @mock.patch('app.input')
    def test_enter_symbol_valid(self, mock_input):
        mock_input.return_value = 'AAPL'
        symbol = enter_symbol()
        self.assertEqual(symbol, 'AAPL')

    @mock.patch('app.input')
    def test_enter_symbol_non_alpha(self, mock_input):
        mock_input.return_value = '$214'
        with self.assertRaises(SystemExit):
            enter_symbol()

    @mock.patch('app.input')
    def test_enter_symbol_too_long(self, mock_input):
        mock_input.return_value = 'FFFFFFFF'
        with self.assertRaises(SystemExit):
            enter_symbol()

    @mock.patch('app.input')
    def test_enter_symbol_non_capitalized(self, mock_input):
        mock_input.return_value = 'ibm'
        with self.assertRaises(SystemExit):
            enter_symbol()

class TestValidateChartType(unittest.TestCase):

    @mock.patch("app.input")
    def test_valid_chart_type_1(self, mock_input):
        mock_input.return_value = "1"
        result = validate_chart_type()
        self.assertEqual(result, "1")

    @mock.patch("app.input")
    def test_valid_chart_type_2(self, mock_input):
        mock_input.return_value="2"
        result = validate_chart_type()
        self.assertEqual(result, "2")

    @mock.patch("app.input")
    def test_valid_chart_type_2_characters(self, mock_input):
        mock_input.side_effect = ["33", "1"]
        result = validate_chart_type()
        self.assertEqual(result, "1")

class TestValidateTimeSeries(unittest.TestCase):
    
    @mock.patch("app.input")
    def test_valid_time_series_1(self, mock_input):
        mock_input.return_value = "1"
        result = validate_time_series()
        self.assertEqual(result, "1")

    @mock.patch("app.input",)
    def test_valid_time_series_2(self, mock_input):
        mock_input.return_value = "2"
        result = validate_time_series()
        self.assertEqual(result, "2")

    @mock.patch("app.input")
    def test_valid_time_series_3(self, mock_input):
        mock_input.return_value = "3"
        result = validate_time_series()
        self.assertEqual(result, "3")

    @mock.patch("app.input")
    def test_valid_time_series_4(self, mock_input):
        mock_input.return_value = "4"
        result = validate_time_series()
        self.assertEqual(result, "4")

    @mock.patch("app.input")
    def test_valid_time_series_2_characters(self, mock_input):
        mock_input.side_effect = ["55", "2"]
        result = validate_time_series()
        self.assertEqual(result, "2")

class TestValidateStartDate(unittest.TestCase):

    @mock.patch("app.input")
    def test_valid_start_date(self, mock_input):
        mock_input.return_value = "2020-05-01"

        start_date_limit = date(2000, 1, 1)

        result = validate_start_date(start_date_limit)
        self.assertEqual(result, date(2020, 5, 1))

    @mock.patch("app.input")
    def test_invalid_start_date(self, mock_input):
        mock_input.side_effect = ["2020-13-01", "2020-05-01"]

        start_date_limit = date(2000, 1, 1)

        result = validate_start_date(start_date_limit)
        self.assertEqual(result, date(2020, 5, 1))
    
    @mock.patch("app.input")
    def test_old_start_date(self, mock_input):
        mock_input.side_effect = ["1990-12-01", "2020-05-01"]

        start_date_limit = date(2000, 1, 1)

        result = validate_start_date(start_date_limit)
        self.assertEqual(result, date(2020, 5, 1))

class TestValidateEndDate(unittest.TestCase):

    @mock.patch("app.input")
    def test_valid_end_date(self, mock_input):
        mock_input.return_value = "2020-06-01"

        start_date = date(2020, 5, 1)

        result = validate_end_date(start_date)
        self.assertEqual(result, date(2020, 6, 1))

    @mock.patch("app.input")
    def test_invalid_end_date(self, mock_input):
        mock_input.side_effect = ["2020-15-01", "2020-06-01"]

        start_date = date(2020, 5, 1)

        result = validate_end_date(start_date)
        self.assertEqual(result, date(2020, 6, 1))
    
    @mock.patch("app.input")
    def test_early_end_date(self, mock_input):
        mock_input.side_effect = ["2020-04-01", "2020-06-01"]

        start_date = date(2020, 5, 1)

        result = validate_end_date(start_date)
        self.assertEqual(result, date(2020, 6, 1))


if __name__ == '__main__':
    unittest.main()


