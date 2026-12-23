# Reflection-enhanced agent state (lst-5.8)

Defines thought steps and agent state for planning, acting, observing, critique, retry tracking, tool results, and resource accounting.

## Known problems

- **5.8** only stores `available_tools` and `tool_results`. Before each call, your agent has to check the list and look for an earlier result itself. Otherwise any tool can run, and a repeated call runs twice.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch05/lst-5.8.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-5.8` writes `lst_5_8.py`. Then `from lst_5_8 import AgenticState, ThoughtStep`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-5-8).
- **File:** [chapters/ch05/lst-5.8.py](../chapters/ch05/lst-5.8.py) (chapter 5)
