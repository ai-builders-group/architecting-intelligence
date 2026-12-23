# Temporal activities for external calls (lst-6.4)

Defines Temporal activities for model invocation and risk lookup, adding a retry-stable idempotency header to the model request.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI), a Temporal server and an HTTP API endpoint.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `httpx`, `openai` and `temporalio`).
- **Service:** an LLM API key (OpenAI), a Temporal server and an HTTP API endpoint ([all services](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment. The address of your own risk service: the one here is made up.
- **Use it in your code:** `python tools/get_listing.py lst-6.4` writes `lst_6_4.py`. Then `from lst_6_4 import invoke_llm, call_risk_api`.
- **File:** [chapters/ch06/lst-6.4.py](../chapters/ch06/lst-6.4.py) (chapter 6)

## Also good to know

- The reply is `None` if the model refuses or a filter stops it. Check it, or [lst-6.5](lst-6.5.md) gives "None" as the reason.
