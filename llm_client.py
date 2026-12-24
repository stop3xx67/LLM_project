from openai import OpenAI, OpenAIError
from dotenv import load_dotenv
from prompts import CLASSIFICATION_PROMPT
from schemas import TextAnalysis, ClassificationResult


load_dotenv()
client = OpenAI()


def call_llm(prompt: str, system_prompt: str, schema) -> str | TextAnalysis:
    try:
        response = client.responses.parse(
            model='gpt-6-luna',
            input=prompt,
            max_output_tokens=1000,
            instructions=system_prompt,
            text_format=schema
            )

        return response.output_parsed

    except OpenAIError as error:
        return None

    except ValueError:
        raise ValueError('Недостаточно токенов, лимит: 1000')
