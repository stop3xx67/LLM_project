import unittest
from unittest.mock import patch, Mock, sentinel

from chain import classify_request
from schemas import MeaningResult


class TestFallback(unittest.TestCase):

    @patch('chain.call_llm')
    def test_classification_fallback(self, mock_call):
        meaning = Mock(spec=MeaningResult)
        meaning.model_dump_json.return_value = '{"main_topic": "Broken laptop"}'

        mock_call.side_effect = [None, sentinel.valid_result]

        result = classify_request(meaning)

        self.assertEqual(mock_call.call_count, 2)
        self.assertIs(result, sentinel.valid_result)

    @patch('chain.call_llm')
    def test_both_attempts_failed(self, mock_call):
        meaning = Mock(spec=MeaningResult)
        meaning.model_dump_json.return_value = '{"main_topic": "Broken laptop"}'

        mock_call.side_effect = [None, None]

        result = classify_request(meaning)

        self.assertEqual(mock_call.call_count, 2)
        self.assertIsNone(result)

    @patch('chain.call_llm')
    def test_first_attempt_success(self, mock_call):
        meaning = Mock(spec=MeaningResult)
        meaning.model_dump_json.return_value = '{"main_topic": "Broken laptop"}'

        mock_call.return_value = sentinel.valid_result

        result = classify_request(meaning)

        self.assertEqual(mock_call.call_count, 1)
        self.assertIs(result, sentinel.valid_result)


if __name__ == '__main__':
    unittest.main()