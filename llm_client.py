from openai import OpenAI
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT
from schemas import TextAnalysis


load_dotenv()
client = OpenAI()


def call_llm(prompt: str, system_prompt: str) -> str | TextAnalysis:
    response = client.responses.parse(
        model='gpt-6-luna',
        input=prompt,
        max_output_tokens=500,
        instructions=system_prompt,
        text_format=TextAnalysis
        )

    return response.output_parsed