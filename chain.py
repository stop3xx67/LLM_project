from llm_client import call_llm
from schemas import MeaningResult, ClassificationResult, StructuredFields, FinalAnswer, CheckAnswer
from prompts import (
    EXTRACT_MEANING_PROMPT,
    CLASSIFICATION_PROMPT,
    BUILD_FIELDS_PROMPT,
    FINAL_ANSWER_PROMPT,
    SELF_CHECK_PROMPT,
    ROUTING_PROMPTS,
    EXTRACT_MEANING_PROMPT_EXTRA,
    CLASSIFICATION_PROMPT_EXTRA
    )


def extract_meaning(text: str) -> MeaningResult | None:
    response = call_llm(
        text,
        system_prompt=EXTRACT_MEANING_PROMPT,
        schema=MeaningResult
        )

    if response is None:
        response = call_llm(
            text,
            system_prompt=EXTRACT_MEANING_PROMPT_EXTRA,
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

    if response is None:
        response = call_llm(
            meaning_text,
            CLASSIFICATION_PROMPT_EXTRA,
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


def generate_final_answer(
        fields: StructuredFields,
        classification: ClassificationResult
        ) -> FinalAnswer | None:
    
    fields_text = fields.model_dump_json()

    combined_text = (FINAL_ANSWER_PROMPT + "\n\n" + ROUTING_PROMPTS[classification.category])

    response = call_llm(
        fields_text,
        combined_text,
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

    result = generate_final_answer(fields, classification)
    if result is None:
        print('Ошибка генерации ответа')
        return None
    print('\n[4] Final answer:', result.final_answer)

    check = self_check(text, result)
    if check is None:
        print('Ошибка самопроверки')
        return None

    if not check.is_valid:
        print('Ответ не прошёл проверку')
        print('Issues:', check.issues)
        return None
    
    print('\n[5] Valid:', check.is_valid)
    print('Issues:', check.issues)
    print('\nFinal answer:', result.final_answer)

    return result


def self_check(text: str, answer: FinalAnswer) -> CheckAnswer | None:
    combined = f"""
    Original text:
    {text}

    Generated answer:
    {answer.model_dump_json()}
    """

    result = call_llm(
        combined,
        SELF_CHECK_PROMPT,
        CheckAnswer
        )

    return result