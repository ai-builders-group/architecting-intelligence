# Validated chatbot input and output (lst-1.8)

Defines validated chatbot schemas and a stateless agent that returns an echoed message with mock confidence and token usage.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** The model call: the reply and its confidence are mocked.
- **Check that it loads:** `python chapters/ch01/lst-1.8.py`
- **Import it:** save the code in your project as `lst_1_8.py`, then `from lst_1_8 import L0Agent, ChatbotInput`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch01/lst-1.8.py](../chapters/ch01/lst-1.8.py) (chapter 1)
