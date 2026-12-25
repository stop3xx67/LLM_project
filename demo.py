from chain import main
import json



if __name__ == '__main__':

    with open('examples/texts.json', encoding='utf-8') as file:
        texts = json.load(file)

    for i, item in enumerate(texts, start=1):
        text = item['text']

        print(f'\n========== Text {i} ==========')
        print('Input:', text)

        result = main(text)

        if result is None:
            print('Ошибка обработки текста')
            continue

        print(result.final_answer)