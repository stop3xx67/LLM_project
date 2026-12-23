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
```