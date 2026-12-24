from chain import main


if __name__ == '__main__':
    texts = [
        'My laptop arrived damaged. I want a full refund.',
        'My phone stopped charging. How can I fix it?',
        'Thank you for the fast delivery!',
        'How much does the premium subscription cost?',
        'What is the difference between machine learning and deep learning?'
    ]

    for i, text in enumerate(texts, start=1):
        print(f'\n========== Text {i} ==========')
        print('Input:', text)

        result = main(text)

        if result is None:
            print('Ошибка обработки текста')
            continue