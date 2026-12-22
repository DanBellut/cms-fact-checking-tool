# CMS Fact-Checking Tool

An AI-powered backend service for newsroom CMS integrations. Journalists highlight a sentence in their editor, the CMS sends it to this API, and they get an instant verdict (True, False or Unclear) with a short explanation, instead of cross-checking claims across multiple tabs and search engines.

> **Status:** Early prototype. The backend API works; the CMS editor plugin is planned.

## Features

- **Fact-check API:** A FastAPI endpoint (`POST /api/fact-check`) that receives the highlighted text and returns a verdict.
- **Deterministic LLM verification:** Uses `gpt-4o` in JSON mode with `temperature=0` for consistent answers, and returns "Unclear" when a claim cannot be verified reliably.
- **Validated output:** Pydantic models check both the request and the model's response, so the CMS always receives a clean `{"status", "explanation"}` object.
- **Input limits:** Rejects empty texts and texts over 2,000 characters to keep requests focused and costs under control.
- **Prompt injection protection:** Instructions and the checked statement are sent as separate messages, so the text cannot override the prompt.
- **Async by design:** Uses the asynchronous OpenAI client, so the server stays responsive while waiting for the model.
- **Secure credentials:** The API key is read from an environment variable and never stored in the source code.

## Usage

```bash
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"      # Windows PowerShell: $env:OPENAI_API_KEY="your-key"
python cms-fact-checking-tool.py
```

Example request:

```bash
curl -X POST http://127.0.0.1:8000/api/fact-check \
  -H "Content-Type: application/json" \
  -d '{"marked_text": "Berlin is the capital of Germany."}'
```

Example response:

```json
{"status": "True", "explanation": "Berlin has been the capital of Germany since reunification in 1990."}
```

Interactive API docs are available at `http://127.0.0.1:8000/docs`.

## Important note

The model checks claims against its training data only. It has no access to live sources and can be wrong, especially about recent events. Every verdict should be treated as a hint for the editor, not as a verified fact.

## Roadmap

CMS editor plugin for text selection · live search APIs (Google, Wikipedia) · source citations for each verdict · internal publisher archives

