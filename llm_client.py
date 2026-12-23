from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()
client = OpenAI()


def call_llm(prompt: str) -> str:
    response = client.responses.create(
        model='gpt-6-luna',
        input=prompt,
        max_output_tokens=500
        )

    return response.output_text