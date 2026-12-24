from llm_client import call_llm
from schemas import MeaningResult, ClassificationResult, StructuredFields, FinalAnswer, CheckAnswer
from prompts import EXTRACT_MEANING_PROMPT, CLASSIFICATION_PROMPT, BUILD_FIELDS_PROMPT, FINAL_ANSWER_PROMPT, SELF_CHECK_PROMPT


def extract_meaning(text: str) -> MeaningResult | None:
    response = call_llm(
        text,
        system_prompt=EXTRACT_MEANING_PROMPT,
        schema=MeaningResult
        )

    return response


def classify_request(meaning: MeaningResult) -> ClassificationResult | None:
    meaning_text = meaning.model_dump_json()

    response = call_llm(
        meaning_text,
        CLASSIFICATION_PROMPT,
        ClassificationResult
    )

    return response


def build_structured_fields(
        meaning: MeaningResult,
        classification: ClassificationResult
        )-> StructuredFields | None:
    
    combined_text = f"""
    Extracted meaning:
    {meaning.model_dump_json()}

    Classification:
    {classification.model_dump_json()}
    """

    response = call_llm(
        combined_text,
        BUILD_FIELDS_PROMPT,
        StructuredFields
        )

    return response


def generate_final_answer(fields: StructuredFields) -> FinalAnswer | None:
    fields_text = fields.model_dump_json()

    response = call_llm(
        fields_text,
        FINAL_ANSWER_PROMPT,
        FinalAnswer
        )

    return response


def main(text: str) -> FinalAnswer | None:
    meaning = extract_meaning(text)
    if meaning is None:
        print('Ошибка извлечения смысла')
        return None
    print('\n[1] Meaning:', meaning)

    classification = classify_request(meaning)
    if classification is None:
        print('Ошибка классификации')
        return None
    print('\n[2] Classification:', classification)

    fields = build_structured_fields(meaning, classification)
    if fields is None:
        print('Ошибка создания полей')
        return None
    print('\n[3] Structured fields:', fields)

    result = generate_final_answer(fields)
    if result is None:
        print('Ошибка генерации ответа')
        return None
    print('\n[4] Final answer:', result.final_answer)

    check = self_check(text, result)
    if check is None:
        print('Ошибка самопроверки')
        return None

    print('\n[5] Valid:', check.is_valid)
    print('Issues:', check.issues)

    return result


def self_check(text: str, answer: FinalAnswer) -> CheckAnswer | None:
    combined = f"""
    Original text:
    {text}

    Generated answer:
    {answer.model_dump_json()}
    """

    return call_llm(combined, SELF_CHECK_PROMPT, CheckAnswer)


if __name__ == '__main__':
    texts = [
        'My laptop arrived damaged. The screen is cracked and I want a full refund.',
        'My phone stopped charging. How can I fix it?',
        'Thank you for the quick delivery. Everything arrived in perfect condition.',
        'How much does the premium subscription cost? Are there any annual discounts?',
        'What is the difference between machine learning and deep learning?'
    ]

    for i, text in enumerate(texts, start=1):
        print(f'\n========== Text {i} ==========')
        print('Input:', text)

        result = main(text)

        if result is None:
            print('Pipeline failed')
            continue

        print('Final answer:', result.final_answer)