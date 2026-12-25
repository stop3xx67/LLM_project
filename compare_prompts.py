from llm_client import call_llm
from schemas import TextAnalysis


PROMPT_V1 = """
Analyze the user's message.

Provide:
- summary
- category
- sentiment
- key_points
- final_answer

Return the result according to the provided schema.
"""

PROMPT_V2 = """
Analyze the user's message concisely.

Provide:
- summary of at most 30 words
- category describing the message
- sentiment: positive, neutral, or negative
- exactly 3 key_points
- final_answer of at most 2 sentences

Return the result according to the provided schema.
"""

PROMPT_V3 = """
Analyze the user's message accurately and concisely.

Provide:
- summary of at most 30 words
- category describing the user's request
- sentiment: positive, neutral, or negative
- exactly 3 distinct and relevant key_points
- final_answer of at most 2 sentences

Base the analysis on the original text.
Preserve important details.
Avoid repeating key points.
Do not invent facts, prices, policies, or guarantees.
If information is missing, ask a short clarifying question.

Return the result according to the provided schema.
"""

prompts = (PROMPT_V1, PROMPT_V2, PROMPT_V3)

texts = [
    'My laptop arrived damaged. The screen is cracked and I want a full refund.',
    'My phone stopped charging yesterday. How can I fix it without losing my data?',
    'Thank you for the quick delivery! The product works perfectly and I am very happy with it.',
    'How much does the premium subscription cost? Do you offer a discount for annual payments?',
    'What is the difference between machine learning and deep learning?'
]


for version, prompt in enumerate(prompts, start=1):
    for number, text in enumerate(texts, start=1):
        print(f'\n======== V{version} — Text {number} ========')

        result = call_llm(text, prompt, TextAnalysis)

        if result is None:
            print('Ошибка обработки текста')
            continue

        print('Summary:', result.summary)
        print('Category:', result.category)
        print('Sentiment:', result.sentiment)
        print('Key points:', result.key_points)
        print('Final answer:', result.final_answer)

        print('Summary words:', len(result.summary.split()))
        print('Key points count:', len(result.key_points))