from llm_client import call_llm
from prompts import build_prompt
import json


def process_text(text: str) -> dict | None:
    prompt = build_prompt(text)
    answer = call_llm(prompt)

    try:
        result = json.loads(answer)

    except json.JSONDecodeError:
        print('Something went wrong')
        return None

    return result


if __name__ == '__main__':
    texts = [
        'My laptop arrived damaged. The screen has a large crack, and I cannot turn it on. I would like a replacement or a full refund.',
        'Microsoft announced a new cloud computing service for small businesses. The service will launch in January and offer improved data security and lower storage costs.',
        'Hi, we need to finish the project report by Friday. Please review the sales figures and send me your comments before Thursday afternoon.'
        ]

    responses = [process_text(text) for text in texts]

    for answer in responses:
        print('\n======================\n')
        print('Summary:', answer['summary'])
        print('\n======Key points======\n')
        print(f'1. {answer['key_points'][0]}')
        print(f'2. {answer['key_points'][1]}')
        print(f'3. {answer['key_points'][2]}')
        print('\n======================\n')
        print('Response:', answer['response'])