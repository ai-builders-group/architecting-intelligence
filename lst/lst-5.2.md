# Graph agent state schemas (lst-5.2)

Defines graph-agent history, scratchpad, tracing, retry and exit fields, plus contract-analysis entities, risk flags, validation, and summary output.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch05/lst-5.2.py`
- **Import it:** save the code in your project as `lst_5_2.py`, then `from lst_5_2 import AgentState, ContractAnalysisState`.
- **File:** [chapters/ch05/lst-5.2.py](../chapters/ch05/lst-5.2.py) (chapter 5)
