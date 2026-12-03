# Reliable JSON Output – Structured Output Validation

## Project Overview
This project demonstrates how to generate reliable JSON output using Python and Pydantic. It validates model responses against a predefined schema and repairs invalid responses.

## Features
- JSON schema definition using Pydantic.
- Structured output validation.
- Detection of invalid JSON values.
- Retry mechanism for invalid responses.
- Automatic repair of invalid output.
- Final valid JSON generation.

## Technologies Used
- Python
- Pydantic
- JSON

## Installation

Install the required library:

```bash
python -m pip install pydantic
```

## How to Run

Execute the following command:

```bash
python main.py
```

## Testing

The project supports two test cases:

1. Valid output – Accepts the response when all fields follow the schema.
2. Invalid output – Detects incorrect values and repairs the response.

## Expected Output

```json
{
    "category": "Neutral",
    "confidence": 0.5,
    "explanation": "Output repaired after validation failure."
}
```

## Conclusion

This project demonstrates reliable structured JSON generation through schema validation, error detection, retry handling, and automatic repair using Python and Pydantic.