from openai import OpenAI
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT


load_dotenv()
client = OpenAI()


def call_llm(prompt: str, system_prompt: str) -> str:
    response = client.responses.create(
        model='gpt-6-luna',
        input=prompt,
        max_output_tokens=500,
        instructions=system_prompt
        )

    return response.output_text