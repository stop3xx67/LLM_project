from llm_client import call_llm
from prompts import build_prompt
import json
from prompts import PROMPT_V1, PROMPT_V2, PROMPT_V3


def process_text(text: str, system_prompt: str) -> dict | None:
    prompt = build_prompt(text)
    answer = call_llm(prompt, system_prompt)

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

    prompts = [PROMPT_V1, PROMPT_V2, PROMPT_V3]

    responses = [process_text(text, prompt) for prompt in prompts for text in texts]

    for i, prompt in enumerate(prompts, start=1):
        for j, text in enumerate(texts, start=1):
            answer = process_text(text, prompt)

            print(f'\n======== V{i} — Text {j} ========\n')

            if answer is None:
                print('Ошибка обработки ответа')
                continue

            print('Summary:', answer['summary'])

            print('\nKey points\n')
            for k, point in enumerate(answer['key_points'], start=1):
                print(f'{k}. {point}')

            print('\nResponse:', answer['response'])