from llm_client import call_llm
from prompts import build_prompt
from openai import OpenAIError
from schemas import TextAnalysis
from prompts import PROMPT_V1, PROMPT_V2, PROMPT_V3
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

if __name__ == '__main__':
    texts = [
        'My laptop arrived damaged. The screen has a large crack, and I cannot turn it on. I would like a replacement or a full refund.',
        'Microsoft announced a new cloud computing service for small businesses. The service will launch in January and offer improved data security and lower storage costs.',
        'Hi, we need to finish the project report by Friday. Please review the sales figures and send me your comments before Thursday afternoon.',
        'The company reported a significant increase in revenue this quarter and expects strong growth next year.',
        'The delivery was delayed for two weeks, and the customer is unhappy with the lack of communication.'
        ]   

    for i, text in enumerate(texts, start=1):
        print(f'\n========== Text {i} ==========\n')

        answer = process_text(text, PROMPT_V3)

        if answer is None:
            print('Ответ не получен или не прошёл валидацию')
            continue

        print('Summary:', answer.summary)
        print('Category:', answer.category)
        print('Sentiment:', answer.sentiment)

        print('\nKey points\n')
        for k, point in enumerate(answer.key_points, start=1):
            print(f'{k}. {point}')

        print('\nFinal answer:', answer.final_answer)