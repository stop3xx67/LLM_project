# LLM Text Processing Pipeline

A Python project for processing user messages with OpenAI LLMs, Pydantic, and a multi-step workflow.

The pipeline extracts meaning, classifies requests, builds structured data, generates a helpful response, and checks the response against the original text.

## Features

- Text analysis using OpenAI API.
- Structured outputs with Pydantic.
- Request classification and intent detection.
- Category-based response routing.
- Multi-step LLM processing.
- Response self-check.
- Interactive text input.
- Demo with five test examples.
- Validation error handling.

## Project Structure

- `main.py` — interactive entry point.
- `demo.py` — runs the pipeline on five example texts.
- `chain.py` — implements the sequential LLM workflow.
- `llm_client.py` — handles OpenAI API calls.
- `prompts.py` — contains instructions for each stage.
- `schemas.py` — defines Pydantic models.
- `test_validation.py` — checks invalid structured data.
- `requirements.txt` — project dependencies.
- `.env.example` — environment variable template.
- `.gitignore` — excludes secrets and temporary files.

## Installation

Create a virtual environment.

    python -m venv .venv

Activate it on Windows PowerShell.

    .venv\Scripts\Activate.ps1

Install dependencies.

    pip install -r requirements.txt

## API Configuration

Create a `.env` file in the project root.

Add your OpenAI API key.

    OPENAI_API_KEY=your_api_key_here

Keep `.env` in `.gitignore` and never commit your API key.

## Interactive Usage

Run the application.

    python main.py

Enter a message and press Enter.

Example input

    My laptop arrived damaged. The screen is cracked, and I want a full refund.

The pipeline analyzes the message and generates a response based on its meaning and category.

## Demo

Run five predefined examples.

    python demo.py

The examples cover complaints, technical support, feedback, sales, and general questions.

## Multi-step Workflow

The pipeline contains five stages.

1. **Extract Meaning**

   Identifies the main topic, user need, and important details.

2. **Classify Request**

   Uses the extracted meaning to determine the category and intent.

3. **Build Structured Fields**

   Combines the meaning and classification into a summary, category, intent, sentiment, and three key points.

4. **Generate Final Answer**

   Uses the structured fields to generate a helpful response. Category-specific instructions can guide the response style.

5. **Self-Check**

   Compares the final answer with the original text to detect contradictions, unsupported claims, and missing details.

Each stage receives information from the previous stages where needed.

## Supported Categories

- `support` — technical assistance.
- `feedback` — user feedback.
- `complaint` — customer complaints.
- `sales` — pricing and product inquiries.
- `general_question` — general explanations.

## Structured Output

Pydantic schemas define the expected output of each stage.

The structured fields include

- `summary` — a concise description of the message.
- `category` — the detected request type.
- `intent` — the user's goal.
- `sentiment` — positive, neutral, or negative.
- `key_points` — three important details.

The final generation stage returns `final_answer`.

## Self-Check

The verification stage returns

- `is_valid` — whether the checker found the answer acceptable.
- `issues` — a list of detected problems.

Example successful check

    is_valid: true
    issues: []

Example detected issue

    is_valid: false
    issues:
    - The answer promises a refund tomorrow without supporting information.

## Validation Tests

Run local validation checks.

    python test_validation.py

These checks cover missing fields, invalid sentiment values, and an incorrect number of key points.

Local validation does not require API calls.

## Error Handling

The pipeline checks for missing results between stages.

API errors and invalid structured responses can interrupt processing of an individual message. The demo should continue with the remaining messages when a stage returns no result.

## Limitations

- LLM classification and self-check results can be incorrect.
- Each message requires multiple API calls, which increases cost and latency.
- Short output limits can truncate JSON responses.
- The system cannot verify real refund policies, prices, or external actions without access to those systems.

## Possible Improvements

- Add automated tests with mocked API responses.
- Save intermediate results to JSON.
- Track API usage and execution time.
- Add a retry policy for temporary API failures.
- Evaluate classification and self-check quality on a larger dataset.