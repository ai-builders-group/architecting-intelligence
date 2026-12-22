# SQL and refund output guardrails (lst-2.13)

Checks SQL with the database compiler and refund decisions against the amount due and the confidence floor, retrying only format errors.

- **Chapter:** 02
- **Class:** Needs earlier listing lst-2.12
- **Needs:** Python 3.12+; `pydantic` (`pip install -r requirements/quickstart.txt`); the definitions from [lst-2.12](lst-2.12.md)
- **File:** [chapters/ch02/lst-2.13.py](../chapters/ch02/lst-2.13.py)
