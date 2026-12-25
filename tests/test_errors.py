import unittest
from unittest.mock import patch

from llm_client import call_llm
from schemas import MeaningResult, TextAnalysis

from openai import APIConnectionError
import httpx


class TestErrors(unittest.TestCase):

    @patch('llm_client.client.responses.parse')
    def test_invalid_json(self, mock_parse):

        def invalid_response(*args, **kwargs):
            return MeaningResult.model_validate_json('{broken')

        mock_parse.side_effect = invalid_response

        result = call_llm(
            'My laptop is broken',
            'Extract meaning',
            MeaningResult
        )

        self.assertIsNone(result)


    @patch('llm_client.client.responses.parse')
    def test_missing_fields(self, mock_parse):

        def missing_fields(*args, **kwargs):
            return MeaningResult.model_validate({})

        mock_parse.side_effect = missing_fields

        result = call_llm(
            'My laptop is broken',
            'Extract meaning',
            MeaningResult
        )

        self.assertIsNone(result)


    @patch('llm_client.client.responses.parse')
    def test_api_error(self, mock_parse):
        mock_parse.side_effect = APIConnectionError(
            request=httpx.Request('POST', 'https://api.openai.com/v1/responses')
        )

        result = call_llm(
            'My laptop is broken',
            'Extract meaning',
            MeaningResult
        )

        self.assertIsNone(result)


    @patch('llm_client.client.responses.parse')
    def test_long_summary(self, mock_parse):

        def invalid_response(*args, **kwargs):
            return TextAnalysis.model_validate({
                'summary': 'word ' * 10000,
                'category': 'support',
                'sentiment': 'neutral',
                'key_points': ['Point 1', 'Point 2', 'Point 3'],
                'final_answer': 'Please provide more details.'
            })

        mock_parse.side_effect = invalid_response

        result = call_llm(
            'My laptop is broken',
            'Analyze the text',
            TextAnalysis
        )

        self.assertIsNone(result)


    @patch('llm_client.client.responses.parse')
    def test_long_final_answer(self, mock_parse):

        def invalid_response(*args, **kwargs):
            return TextAnalysis.model_validate({
                'summary': 'The laptop is broken.',
                'category': 'support',
                'sentiment': 'neutral',
                'key_points': ['Point 1', 'Point 2', 'Point 3'],
                'final_answer': 'Long answer. ' * 10000
            })

        mock_parse.side_effect = invalid_response

        result = call_llm(
            'My laptop is broken',
            'Analyze the text',
            TextAnalysis
        )

        self.assertIsNone(result)


    @patch('llm_client.client.responses.parse')
    def test_validation_error_logged(self, mock_parse):
        def invalid_response(*args, **kwargs):
            return MeaningResult.model_validate_json('{broken')

        mock_parse.side_effect = invalid_response

        with self.assertLogs('llm_client', level='ERROR') as logs:
            result = call_llm(
                'My laptop is broken',
                'Extract meaning',
                MeaningResult
            )

        self.assertIsNone(result)
        self.assertIn('invalid response', logs.output[0])


if __name__ == '__main__':
    unittest.main()