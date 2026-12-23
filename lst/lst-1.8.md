# Validated chatbot input and output (lst-1.8)

Defines validated chatbot schemas and a stateless agent that returns an echoed message with mock confidence and token usage.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** The model call: the reply and its confidence are mocked.
- **Check that it loads:** `python chapters/ch01/lst-1.8.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-1.8` writes `lst_1_8.py`. Then `from lst_1_8 import L0Agent, ChatbotInput`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-1-8).
- **File:** [chapters/ch01/lst-1.8.py](../chapters/ch01/lst-1.8.py) (chapter 1)

## Also good to know

- `tokens_used` is fixed at 150. Return your model's own count, or your costs are wrong.
- `context_limit` is checked but never used: apply it in your model call.
