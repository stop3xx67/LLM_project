SYSTEM_PROMPT = """
    Analyze the following text.

    1. Provide a short summary.
    2. Extract 3 key points.
    3. Provide a short helpful response.

    Return ONLY valid JSON in the following format:

    {
        "summary": "Short summary",
        "key_points": ["Point 1", "Point 2", "Point 3"],
        "response": "Short helpful response"
    }
    """


CLASSIFICATION_PROMPT = """
Classify the user message.

Choose exactly one category:
support, feedback, complaint, sales, general_question.

Also identify the user's intent in a short snake_case phrase.

Return only the fields required by the classification schema.
"""

CLASSIFICATION_PROMPT_EXTRA = """
Classify the user's request.

Choose exactly one category:
- support
- feedback
- complaint
- sales
- general_question

Determine the user's intent in a short phrase.

Use only the information provided.
Follow the ClassificationResult schema.
"""


ROUTING_PROMPTS = {
    'complaint': 'Respond with empathy. Acknowledge the problem and suggest a clear next step.',
    'support': 'Give a clear technical answer with practical steps.',
    'sales': 'Give a concise persuasive answer focused on benefits and the next action.',
    'feedback': 'Thank the user and respond positively to their feedback.',
    'general_question': 'Give a clear and informative answer to the question.'
}


EXTRACT_MEANING_PROMPT = """
Read the user's text and extract its meaning.

Identify:
1. What happened or what is being discussed.
2. What the user wants or needs.
3. The important details that must not be lost.

Do not classify the request.
Do not generate a final answer.
Do not invent any facts.

Return only valid JSON in this format:

{
    "main_topic": "What the text is about",
    "user_need": "What the user wants or needs",
    "important_details": [
        "Important detail 1",
        "Important detail 2"
    ]
}
"""


EXTRACT_MEANING_PROMPT_EXTRA = """
Extract the meaning of the user's text.

Return only the required structured fields:
- main_topic: one short sentence
- user_need: one short sentence
- important_details: exactly 3 short details

Use only information explicitly stated in the original text.
Do not add assumptions or invented facts.
"""


BUILD_FIELDS_PROMPT = """
Build structured fields for the final response.

Use only the provided extracted meaning and classification result.

Create:
- a concise summary;
- the detected category;
- the detected intent;
- the sentiment;
- exactly 3 relevant key points.

Do not generate a final answer.
Do not invent facts.
Return the result according to the provided structured schema.
"""


FINAL_ANSWER_PROMPT = """
Write a helpful response to the user using the provided structured fields.

Address the user's intent and preserve important details.
Adapt your tone and response style to the provided category-specific instruction.
Use the sentiment to choose an appropriate tone.

Offer a clear next step or answer the user's question directly.
Do not invent facts, prices, policies, or guarantees.
Do not claim that you have performed actions or can arrange refunds.
If essential information is missing, ask a concise clarifying question.

Return the response according to the provided structured schema.
"""


SELF_CHECK_PROMPT = """
Compare the final answer with the original user text.

Check whether the answer:
- contradicts the original text;
- invents facts or makes unsupported claims;
- omits important details needed to address the user's request.

Set is_valid to true if no issues are found.
Otherwise set it to false and describe the issues.
Return the result according to the provided schema.
"""


def build_prompt(text: str) -> str:
    return f"Text:\n{text}"