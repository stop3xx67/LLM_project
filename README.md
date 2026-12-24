# LLM Text Processing Pipeline

A Python project that uses the OpenAI API to analyze text and return structured results.

## Features

- Short text summaries
- Extraction of three key points
- Short helpful responses
- JSON parsing
- Invalid JSON handling
- Batch processing of multiple texts

## Project Structure

- `main.py` — runs the text processing pipeline.
- `llm_client.py` — handles requests to the OpenAI API.
- `prompts.py` — builds prompts for the model.
- `requirements.txt` — lists project dependencies.
- `.env.example` — shows required environment variables.
- `.gitignore` — excludes sensitive files from Git.

## Installation

Install dependencies with `python -m pip install -r requirements.txt`.

## API Configuration

Create a `.env` file in the project root and set `OPENAI_API_KEY` to your API key.

Never commit your `.env` file to GitHub.

## How It Works

1. The pipeline receives an input text.
2. A prompt is generated.
3. The OpenAI API processes the prompt.
4. The response is parsed from JSON.
5. The results are displayed in the terminal.

## Run

From the project root, execute `python main.py`.

## Output Format

Each successful result contains three fields.

- **summary** — a short summary of the input.
- **key_points** — a list of three key points.
- **response** — a short helpful response.

Invalid JSON responses are handled and return `None`.

## Demo Examples

The pipeline is tested with three types of input.

- Customer complaint about a damaged laptop.
- Corporate announcement about a cloud service.
- Work email requesting a report review.

## Technologies

- Python
- OpenAI API
- Python-dotenv
- JSON

## Limitations

- API requests may incur costs.
- Model responses may contain inaccuracies.
- Prompt instructions alone do not guarantee valid JSON.

## Prompt Comparison

Three prompt versions were tested on the same three texts:

1. Customer complaint about a damaged laptop.
2. News about a cloud computing service.
3. Internal message about a project deadline.

### Results

| Criterion | V1 | V2 | V3 |
|---|---|---|---|
| Valid JSON | 3/3 | 3/3 | 3/3 |
| Summary under 30 words | 3/3 | 3/3 | 3/3 |
| Exactly 3 key points | 3/3 | 3/3 | 3/3 |
| Response within 2 sentences | 2/3 | 3/3 | 3/3 |

### Observations

- **V1** produced valid JSON but sometimes generated longer responses and assumed the role of the seller.
- **V2** followed the length restrictions consistently but occasionally introduced unsupported assumptions.
- **V3** produced concise responses grounded in the original text and followed the requested format.

### Selected Prompt

**V3 was selected** because it provided the best balance of format consistency, conciseness, and factual accuracy in these tests.

### Limitations

V3 sometimes repeats the original request without providing a useful next step.

The comparison includes only three texts with one response per prompt. Further testing on more diverse inputs would help validate the choice.

## Day 3 — Structured Output and Validation

The LLM returns a structured response with five fields:

- `summary`
- `category`
- `sentiment`
- `key_points`
- `final_answer`

The response is validated with a Pydantic `TextAnalysis` schema.

Validation checks:

- required fields are present;
- all text fields contain strings;
- `sentiment` is one of `positive`, `neutral`, or `negative`;
- `key_points` contains exactly three strings.

The pipeline handles API errors and Pydantic validation errors without crashing.

The pipeline was tested on five text examples. Additional local tests checked missing fields, invalid sentiment values, and an incorrect number of key points.

## Day 4 — Classification and Routing

The pipeline first classifies each incoming text and then selects a response instruction based on the predicted category.

Supported routing categories:

- `support`
- `feedback`
- `complaint`
- `sales`
- `general_question`

The classification result contains:

- `category` — the type of user message;
- `intent` — what the user wants to achieve.

Routing flow:

input text → classification → category and intent → category-specific instruction → final structured response

Different categories use different response styles:

- `support` — clear technical steps;
- `complaint` — empathetic and careful response;
- `sales` — concise response focused on benefits and the next action;
- `feedback` — polite acknowledgement;
- `general_question` — informative explanation.

The pipeline was tested on 10 messages covering all supported categories. The tests showed that the predicted category determines which instruction is selected and changes the style of the final response.

## Day 5 — Multi-step LLM Chain

### Objective

Build a multi-step LLM workflow where each stage uses the results of previous stages.

### Pipeline

1. **Extract Meaning** — identify the main topic, user need, and important details.
2. **Classify Request** — determine the category and intent using the extracted meaning.
3. **Build Structured Fields** — generate a summary, category, intent, sentiment, and key points.
4. **Generate Final Answer** — create a helpful response using the structured fields.
5. **Self-Check** — compare the generated answer with the original text and identify inconsistencies or missing details.

### Project Structure

- `chain.py` — implements the sequential workflow.
- `llm_client.py` — handles OpenAI API requests and structured responses.
- `prompts.py` — contains instructions for each stage.
- `schemas.py` — defines Pydantic schemas.
- `test_validation.py` — tests Pydantic validation.

### Structured Outputs

Each stage uses a Pydantic schema to validate its output.

The self-check returns:

- `is_valid` — whether the answer passed the check.
- `issues` — a list of detected problems.

### Testing

The pipeline was tested on five different messages:

- A complaint about a damaged laptop.
- A technical support request.
- Positive delivery feedback.
- A question about subscription pricing.
- A general question about machine learning.

The console displays intermediate results and the final self-check.

A deliberately incorrect answer was also prepared to test whether the self-check can detect contradictions and unsupported claims.

### Limitations

- The self-check can miss errors because it uses an LLM.
- Each stage requires an API request, increasing cost and execution time.
- Output token limits must be sufficient to complete structured responses.

### Run

Install dependencies:

`pip install -r requirements.txt`

Set `OPENAI_API_KEY` in the `.env` file.

Run the pipeline:

`python chain.py`