from pydantic import BaseModel, Field, ValidationError
from typing import Literal
import json


# 1. Define the JSON Schema
class ModelResponse(BaseModel):
    category: Literal["Positive", "Negative", "Neutral"]
    confidence: float = Field(ge=0, le=1)
    explanation: str


# 2. Sample model output
model_output = {
    "category": "Unknown",
    "confidence": 1.5,
    "explanation": "Testing invalid output."
}


# 3. Validate model output
def validate_output(data):
    try:
        result = ModelResponse.model_validate(data)
        return result
    except ValidationError as error:
        print("Validation failed!")
        print(error)
        return None


# 4. Retry or repair invalid output
def get_valid_output(data, max_retries=3):
    for attempt in range(max_retries):
        result = validate_output(data)

        if result is not None:
            print("Valid output received!")
            return result.model_dump()

        print(f"Retry attempt: {attempt + 1}")

        # Repair example
        data = {
            "category": "Neutral",
            "confidence": 0.5,
            "explanation": "Output repaired after validation failure."
        }

    raise ValueError("Unable to generate valid output")


# 5. Run the program
if __name__ == "__main__":
    final_result = get_valid_output(model_output)

    print("\nFinal JSON Output:")
    print(json.dumps(final_result, indent=4))