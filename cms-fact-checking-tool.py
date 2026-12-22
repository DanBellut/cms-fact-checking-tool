import json
from typing import Literal

import uvicorn
from fastapi import FastAPI, HTTPException
from openai import AsyncOpenAI
from pydantic import BaseModel, Field, ValidationError

MODEL = "gpt-4o"

SYSTEM_PROMPT = """
You are a fact-checking assistant for journalists. Check the statement sent by the user.
If the statement cannot be verified reliably, for example because it concerns recent events, use "Unclear".

Respond only with a JSON object in this format:
{"status": "True" | "False" | "Unclear", "explanation": "Concise justification with the correct facts."}
""".strip()

app = FastAPI(title="CMS AI Fact-Checking Service")

# Reads the API key from the OPENAI_API_KEY environment variable
client = AsyncOpenAI()


class FactCheckRequest(BaseModel):
    """The text a journalist has highlighted in the CMS editor."""
    marked_text: str = Field(min_length=1, max_length=2000)


class FactCheckResponse(BaseModel):
    status: Literal["True", "False", "Unclear"]
    explanation: str


@app.post("/api/fact-check", response_model=FactCheckResponse)
async def fact_check_endpoint(request: FactCheckRequest):
    statement = request.marked_text.strip()
    if not statement:
        raise HTTPException(status_code=400, detail="No text provided.")

    try:
        response = await client.chat.completions.create(
            model=MODEL,
            # The statement is sent as its own message, so it cannot override the instructions
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": statement},
            ],
            response_format={"type": "json_object"},  # Enforces valid JSON
            temperature=0,  # Deterministic, fact-focused answers
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"OpenAI request failed: {e}")

    # Validate the response instead of passing it on blindly
    try:
        return FactCheckResponse(**json.loads(response.choices[0].message.content))
    except (json.JSONDecodeError, TypeError, ValidationError):
        raise HTTPException(status_code=502, detail="The model returned an invalid response.")


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
