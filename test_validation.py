from pydantic import ValidationError
from schemas import TextAnalysis


tests = [
    {
        'category': 'customer complaint',
        'sentiment': 'negative',
        'key_points': ['Point 1', 'Point 2', 'Point 3'],
        'final_answer': 'Please contact support.'
    },
    {
        'summary': 'The customer is happy.',
        'category': 'feedback',
        'sentiment': 'happy',
        'key_points': ['Point 1', 'Point 2', 'Point 3'],
        'final_answer': 'Thank you.'
    },
    {
        'summary': 'The customer is unhappy.',
        'category': 'complaint',
        'sentiment': 'negative',
        'key_points': ['Point 1', 'Point 2'],
        'final_answer': 'Please contact support.'
    }
]


for number, data in enumerate(tests, start=1):
    try:
        result = TextAnalysis.model_validate(data)
        print(f'Test {number}: успешно')

    except ValidationError as error:
        print(f'Test {number}: ошибка валидации')
        print(error)