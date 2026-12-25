# LLM Text Analysis API

A multi-step LLM mini-product for analyzing user messages, classifying requests, generating structured answers, and validating results.

The project uses the OpenAI Responses API, Pydantic, and FastAPI.

## Features

- Text analysis and meaning extraction
- Request classification and intent detection
- Category-based response routing
- Structured JSON output
- Multi-step LLM workflow
- Final answer self-checking
- API retries and fallback prompts
- Error handling and logging
- Automated unit tests
- Prompt comparison
- FastAPI HTTP endpoint
- Demonstration examples

## Pipeline Architecture

The pipeline processes each message through five stages.

1. **Extract Meaning** — identifies the main topic, user need, and important details.
2. **Classify Request** — determines the request category and intent.
3. **Build Structured Fields** — prepares structured information from previous stages.
4. **Generate Final Answer** — generates a response using category-specific instructions.
5. **Self-Check** — checks the answer against the original input.

If the self-check fails, the pipeline returns `None` instead of accepting the answer.

## Supported Categories

| Category | Response behavior |
|---|---|
| `support` | Provides technical guidance |
| `complaint` | Responds carefully and empathetically |
| `sales` | Focuses on product benefits and next steps |
| `feedback` | Acknowledges user feedback |
| `general_question` | Provides an informative explanation |

## Project Structure

```text
LLM/
├── api.py
├── main.py
├── chain.py
├── llm_client.py
├── prompts.py
├── schemas.py
├── demo.py
├── compare_prompts.py
├── examples/
│   └── texts.json
├── tests/
│   ├── test_errors.py
│   └── test_fallback.py
├── test_validation.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### File Descriptions

| File | Purpose |
|---|---|
| `api.py` | FastAPI application and HTTP endpoints |
| `main.py` | Command-line entry point |
| `chain.py` | Multi-step LLM processing pipeline |
| `llm_client.py` | OpenAI API requests, retries, and error handling |
| `prompts.py` | Main prompts, fallback prompts, and routing instructions |
| `schemas.py` | Pydantic models for structured output |
| `demo.py` | Runs the pipeline on demonstration examples |
| `compare_prompts.py` | Compares three prompt variants |
| `examples/texts.json` | Demo inputs with expected categories |
| `tests/` | Unit tests for errors and fallback behavior |
| `test_validation.py` | Schema validation tests |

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

Activate it on Linux or macOS.

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the API Key

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_api_key_here
```

The application loads the API key using `python-dotenv`.

Keep `.env` private and ensure it is excluded from Git.

## Usage

### Run the Command-Line Application

```bash
python main.py
```

Enter a text message when prompted.

### Run the Demo

```bash
python demo.py
```

The demo loads example messages from `examples/texts.json` and processes them through the pipeline.

The example file contains 10 messages covering all five categories.

Example entry

```json
{
  "text": "My laptop arrived damaged. I want a full refund.",
  "expected_category": "complaint"
}
```

`expected_category` represents the expected classification for the example.

### Run the FastAPI Server

```bash
python -m uvicorn api:app --reload
```

Open the interactive API documentation.

http://127.0.0.1:8000/docs

The API is available at

http://127.0.0.1:8000

## API Endpoints

### GET `/`

Returns the application status.

Example response

```json
{
  "message": "LLM Pipeline API is running"
}
```

### POST `/analyze`

Accepts a text message and runs the full LLM pipeline.

Example request

```json
{
  "text": "My laptop arrived damaged. I would like a replacement or a full refund."
}
```

To send a request through the browser

1. Open `/docs`.
2. Select `POST /analyze`.
3. Click **Try it out**.
4. Enter the request JSON.
5. Click **Execute**.

A successful request returns HTTP `200` and a structured JSON response based on the pipeline's final output model.

If the pipeline cannot process the message, the endpoint returns HTTP `503`.

Example error response

```json
{
  "detail": "Не удалось обработать текст"
}
```

## Prompt Engineering

Prompts are stored in `prompts.py`.

Each pipeline stage has its own instructions.

The prompt comparison script evaluates three variants on the same inputs.

| Version | Description |
|---|---|
| V1 | Basic analysis instructions |
| V2 | Explicit output length and structure requirements |
| V3 | Accuracy, concise output, and factual grounding |

Run the comparison

```bash
python compare_prompts.py
```

V3 was selected for its instructions to preserve important details and avoid invented information.

The multi-step pipeline uses separate prompts tailored to each stage.

## Structured Output

Pydantic models define the expected output for each processing stage.

The OpenAI Responses API receives the corresponding schema through `text_format`.

Pydantic validates required fields, data types, and configured field constraints.

Structured data can be passed between stages as JSON using `model_dump_json()`.

## Reliability and Error Handling

### API Retries

The OpenAI client is configured with `max_retries=3`.

The SDK retries eligible temporary API failures.

### Fallback Prompts

Meaning extraction and request classification have fallback prompts.

When the primary call returns `None`, the stage makes one additional request using the fallback prompt and the same schema.

If both attempts fail, the stage returns `None`.

### Error Handling

The client handles common failures including

- Invalid JSON
- Missing required fields
- Invalid field types
- Pydantic validation errors
- API errors
- Missing parsed output

Errors are logged using Python's `logging` module.

### Output Constraints

The pipeline uses a maximum output token limit and Pydantic field constraints.

These controls help keep responses within the expected structure and size.

## Testing

The project uses `unittest` and `unittest.mock`.

Run the tests in the `tests` directory

```bash
python -m unittest discover -s tests -v
```

Run schema validation tests

```bash
python -m unittest test_validation -v
```

Test scenarios include

- Invalid JSON
- Missing fields
- API connection failure
- Excessively long output fields
- Successful fallback
- Failure of both attempts
- Successful primary request

Mocked tests simulate API responses without making real API requests.

## Example Workflow

Input message

```text
My phone stopped charging. Please help me fix it.
```

Expected category

```text
support
```

The pipeline extracts the problem, classifies the request, prepares structured fields, and generates a technical response.

The self-check then evaluates whether the response is consistent with the input.

## Technologies

- Python
- OpenAI Responses API
- Pydantic
- FastAPI
- Uvicorn
- python-dotenv
- unittest
- unittest.mock
- logging

## Project Goals

This mini-product demonstrates how to build an LLM application with

- Structured and validated outputs
- Sequential processing
- Explicit routing
- Prompt engineering
- Error handling
- Retry and fallback mechanisms
- Automated testing
- HTTP API integration

The application provides both command-line and HTTP interfaces for text analysis.