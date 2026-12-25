from openai import OpenAI, OpenAIError, APIStatusError
from dotenv import load_dotenv
import logging
from pydantic import ValidationError


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s'
)

logger = logging.getLogger(__name__)

load_dotenv()
client = OpenAI(max_retries=3)


def call_llm(prompt: str, system_prompt: str, schema) -> str | None:
    try:
        response = client.responses.parse(
            model='gpt-6-luna',
            input=prompt,
            max_output_tokens=1000,
            instructions=system_prompt,
            text_format=schema
            )

        if response.output_parsed is None:
            logger.warning('LLM returned None')
            return None
        
        return response.output_parsed

    except ValidationError as error:
        logger.error(f'LLM returned invalid response {error}')
        return None

    except OpenAIError as error:
        logger.error(f'API error {error}')
        return None

    except APIStatusError as error:
        logger.error('Status: %s', error.status_code)
        logger.error('Body: %s', error.body)
        logger.error('Request ID: %s', error.request_id)
        return None
