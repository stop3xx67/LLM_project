from chain import main


if __name__ == '__main__':
    texts = [
        # support
        'My phone stopped charging. How can I fix it?',
        'I forgot my password. How can I reset it?',

        # complaint
        'My laptop arrived damaged. I want a full refund.',
        'My order was delayed by two weeks and nobody answered my emails.',

        # feedback
        'Thank you for the quick delivery! Everything was perfect.',
        'I really like the new design of your application.',

        # sales
        'How much does the premium subscription cost?',
        'Do you offer discounts for annual subscriptions?',

        # general_question
        'What is the difference between machine learning and deep learning?',
        'How does cloud computing work?'
    ]

    for i, text in enumerate(texts, start=1):
        print(f'\n========== Text {i} ==========')
        print('Input:', text)

        result = main(text)

        if result is None:
            print('Ошибка обработки текста')
            continue