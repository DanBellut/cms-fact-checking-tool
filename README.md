An AI-powered editorial assistant built directly for CMS integrations. 
Instead of manually cross-referencing claims across multiple open tabs and search engines, this tool allows journalists to highlight any sentence in their live text editor and instantly trigger an automated verification window that outputs crisp, immediate "True/False" verdicts and contextual explanations.

Features:
Instant Text Selection: Monitors active cursor highlight events inside the CMS text editor to seamlessly capture target statements for verification.

Automated Fact Verification: Uses OpenAI (gpt-4o) with strict deterministic parameters to evaluate claims against learned knowledge and minimize hallucinations.

Structured JSON Output: Formats the model's response into standardized, machine-readable statuses (True, False, Unclear) paired with concise, factual justifications.

Production-Ready Security: Implements isolated environment-based credential loading (.env) to keep sensitive API keys completely secure and separate from source code.

Built for Scaling: Cleanly structured backend architecture, making it easy to plug in live search APIs (Google, Wikipedia) or internal publisher archives in the future.

Tech StackLanguage:
Python 3.10+
Framework: FastAPI / Uvicorn (Asynchronous API Layer)
AI Processing: OpenAI API (gpt-4o)
Validation: Pydantic v2 (Strict Data Schemes)

