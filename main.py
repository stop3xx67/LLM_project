from llm_client import call_llm, classify_text
from prompts import build_prompt
from openai import OpenAIError
from schemas import TextAnalysis
from prompts import PROMPT_V3, ROUTING_PROMPTS
from pydantic import ValidationError


def process_text(text: str, system_prompt: str) -> TextAnalysis | None:
    prompt = build_prompt(text)

    try:
        return call_llm(prompt, system_prompt)

    except ValidationError as e:
        print(f'Ошибка валидации ответа: {e}')
        return None

    except OpenAIError as e:
        print(f'Ошибка OpenAI API: {e}')
        return None


def route_text(text: str) -> TextAnalysis | None:
    classification = classify_text(text)

    if classification is None:
        return 'Не удалось классифицировать сообщение'

    instruction = ROUTING_PROMPTS[classification.category]

    responce = process_text(text, instruction)
    return responce


if __name__ == '__main__':
    texts = [
        'My phone stopped charging. Please help me repair it.',
        'The product arrived broken and I want a refund.',
        'How can I reset my password?',
        'How much does the premium plan cost?',
        'Do you offer discounts for annual subscriptions?',
        'Thank you for solving my problem so quickly.',
        'The delivery was fast and the packaging was excellent.',
        'What is the difference between machine learning and deep learning?',
        'Can you explain how this service works?',
        'I am very disappointed with the quality of the product.'
    ]

    for number, text in enumerate(texts, start=1):
        print(f'\n========== Text {number} ==========\n')
        result = route_text(text)
        print(result)