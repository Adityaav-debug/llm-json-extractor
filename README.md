# LLM JSON Extractor

## Overview
This project extracts structured JSON data from unstructured product reviews using an LLM (Large Language Model). It sends each review to OpenAI's API, parses the response, validates it against a Pydantic schema, and saves the result as a JSON file.

## Features
- Structured JSON extraction from raw text reviews
- Sentiment detection (positive / negative / neutral)
- Key feature and issue identification
- Schema validation using Pydantic
- Retry logic and robust error handling
- Synthetic data generation for testing

## Tech Stack
- Python 3.8+
- OpenAI API (`gpt-4.1-mini`)
- Pydantic (schema validation)
- Pandas (optional downstream analysis)

## Project Structure

```
llm-json-extractor/
│
├── README.md               # Project documentation
├── schema.md               # Human-readable schema reference
├── requirements.txt        # Python dependencies
│
├── schema.py               # Pydantic model definition
├── extractor.py            # Main extraction engine
├── generate_data.py        # Synthetic review generator
├── sample_reviews.txt      # Input: one review per line
│
└── output_jsons/           # Output: one JSON file per review
```

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set your OpenAI API key

**Linux / macOS:**
```bash
export OPENAI_API_KEY=your_key_here
```

**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY = "your_key_here"
```

## Usage

### Run the extractor
```bash
python extractor.py
```

This reads every line from `sample_reviews.txt`, calls the LLM, validates the JSON, and writes results to `output_jsons/`.

### Generate synthetic reviews (optional)
```bash
python generate_data.py
```

This overwrites `sample_reviews.txt` with 10 randomly generated reviews for testing.

## Output

Each review produces one JSON file in `output_jsons/`, e.g.:

```json
{
  "review_id": "rev_001",
  "product_id": "prod_abc",
  "reviewer_name": null,
  "rating": null,
  "review_title": null,
  "review_text": "Amazing product! Battery lasts forever but setup was tricky.",
  "sentiment": "positive",
  "key_positive_features": ["battery life"],
  "key_negative_issues": ["difficult setup"],
  "recommend_product": true
}
```

## Schema Reference

See [`schema.md`](schema.md) for the full field definitions.

## Error Handling

| Scenario | Behaviour |
|---|---|
| Invalid JSON from LLM | Retries up to 2 times |
| Pydantic validation failure | Retries up to 2 times |
| All retries exhausted | Saves `{"error": "Extraction failed"}` |
