# LLM Text Processing Pipeline

A multi-step LLM pipeline for analyzing user messages, classifying requests, generating structured responses, and handling errors reliably.

## Features

- Text analysis and meaning extraction
- Request classification by category and intent
- Category-based routing
- Structured output with Pydantic
- Multi-step LLM workflow
- Response self-checking
- Prompt comparison
- API retries
- Fallback prompts
- Error handling and logging
- Automated tests

## Pipeline Architecture

The pipeline processes each input through five stages.

1. **Extract Meaning** — identifies the main topic, user need, and important details.
2. **Classify Request** — determines the category and intent.
3. **Build Structured Fields** — creates structured data using the previous results.
4. **Generate Final Answer** — generates a response using category-specific instructions.
5. **Self-Check** — checks whether the answer is consistent with the original input and preserves important details.

A response is returned as successful only when the self-check passes.

## Supported Categories

| Category | Response style |
|---|---|
| `support` | Clear technical instructions |
| `complaint` | Empathetic and careful response |
| `sales` | Concise explanation of benefits and next steps |
| `feedback` | Polite acknowledgement |
| `general_question` | Informative explanation |

## Project Structure

```text
LLM/
├── main.py
├── chain.py
├── llm_client.py
├── prompts.py
├── schemas.py
├── demo.py
├── compare_prompts.py
├── tests/
│   ├── test_errors.py
│   └── test_fallback.py
├── test_validation.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### Main Files

- `main.py` — interactive entry point.
- `chain.py` — implements the multi-step processing workflow.
- `llm_client.py` — handles API requests, structured responses, and errors.
- `prompts.py` — stores system prompts, fallback prompts, and routing instructions.
- `schemas.py` — defines Pydantic models.
- `demo.py` — runs the pipeline on multiple example texts.
- `compare_prompts.py` — compares three prompt variants on the same inputs.
- `tests/` — contains automated tests for error handling and fallback behavior.

## Day 1 — Basic LLM Pipeline

Implemented a basic text-processing pipeline using the OpenAI API.

The pipeline accepts text, builds a prompt, sends a request to the model, and processes the response.

## Day 2 — Prompt Engineering

Separated prompt instructions from application logic.

Compared three prompt variants using the same test texts.

- **V1** — basic instructions.
- **V2** — explicit length and format constraints.
- **V3** — accuracy, brevity, and factual grounding.

V3 was selected for the comparison task because it combines clear output requirements with instructions to avoid invented details.

The production pipeline uses separate prompts for each processing stage.

## Day 3 — Structured Output

Implemented structured responses using Pydantic and the OpenAI Responses API.

The text analysis schema includes

- `summary`
- `category`
- `sentiment`
- `key_points`
- `final_answer`

Pydantic validates the returned data and enforces the constraints defined in the schema.

## Day 4 — Classification and Routing

Added request classification and category-based routing.

The model identifies the request category and intent.

Python selects the corresponding instruction from `ROUTING_PROMPTS` and passes it to the answer-generation stage.

The demo includes examples covering different request categories.

## Day 5 — Multi-Step LLM Chain

Implemented a sequential workflow where each stage uses the results of previous stages.

The final answer is checked against the original input.

If the self-check fails or cannot be completed, the pipeline returns `None` instead of presenting the answer as successful.

## Day 6 — Reliability and Guardrails

Added reliability features to handle common failures.

### API Retries

The OpenAI client uses `max_retries=3` to retry eligible temporary API failures.

### Fallback Prompts

Meaning extraction and request classification use fallback prompts.

If the primary call returns `None`, the pipeline makes one additional call using a simpler prompt and the same Pydantic schema.

If the fallback also fails, the stage returns `None`.

### Error Handling

The pipeline handles

- Invalid JSON
- Missing required fields
- Invalid field types
- Schema validation errors
- Empty parsed responses
- API errors

Errors are logged to help identify the failed stage.

### Output Constraints

The pipeline uses an output token limit and Pydantic field constraints to control response size and structure.

### Automated Tests

Tests use `unittest` and `unittest.mock` to simulate failures without making real API requests.

Covered scenarios include

- Invalid JSON
- Missing fields
- API connection errors
- Output length violations
- Successful fallback
- Failure of both attempts
- Successful primary request without fallback

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/stop3xx67/LLM_project.git
cd LLM_project
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows.

```powershell
.venv\Scripts\Activate.ps1
```

On Linux or macOS.

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API Key

Create a `.env` file in the project directory.

```env
OPENAI_API_KEY=your_api_key_here
```

Keep the `.env` file private and exclude it from Git.

## Usage

### Interactive Mode

```bash
python main.py
```

Enter a message to process it through the pipeline.

### Run the Demo

```bash
python demo.py
```

The demo processes multiple test messages through the workflow.

### Compare Prompts

```bash
python compare_prompts.py
```

This script compares prompt variants using the same input texts.

### Run Tests

```bash
python -m unittest discover -s tests -v
```

To run only error-handling tests

```bash
python -m unittest discover -s tests -p "test_errors.py" -v
```

To run only fallback tests

```bash
python -m unittest discover -s tests -p "test_fallback.py" -v
```

## Example Input

```text
My laptop arrived damaged. The screen has a large crack,
and I cannot turn it on. I would like a replacement or a full refund.
```

## Example Output

```text
Category: complaint
Sentiment: negative

Final answer:
I'm sorry your laptop arrived damaged. Please contact the seller
to request a replacement or refund.
```

The actual output may vary between model requests.

## Technologies

- Python
- OpenAI API
- Pydantic
- python-dotenv
- logging
- unittest
- unittest.mock

## Project Goal

The project demonstrates how to build a reliable LLM workflow with structured outputs, explicit routing, sequential processing, error handling, and response validation.