# Temporal activities for external calls (lst-6.4)

Defines Temporal activities for model invocation and risk lookup, adding a retry-stable idempotency header to the model request.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI), a Temporal server and an HTTP API endpoint.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `httpx`, `openai` and `temporalio`).
- **Service:** an LLM API key (OpenAI), a Temporal server and an HTTP API endpoint ([setup notes](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment. The address of your own risk service: the one here is made up.
- **Import it:** save the code in your project as `lst_6_4.py`, then `from lst_6_4 import invoke_llm, call_risk_api`.
- **File:** [chapters/ch06/lst-6.4.py](../chapters/ch06/lst-6.4.py) (chapter 6)
