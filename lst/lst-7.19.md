# Signed human decision webhook (lst-7.19)

Outlines a FastAPI endpoint that checks webhook signatures, run ownership, and the decision itself before storing it and requesting resumption.

- **Chapter:** 07
- **Class:** Sketch
- **Needs:** Python 3.12+; `fastapi`, `pydantic` (`pip install -r requirements/llm.txt`); the tool from [lst-7.14](lst-7.14.md) and its storage ([lst-7.15](lst-7.15.md)); the environment variable `WEBHOOK_SECRET`; your own caller, owner and resume functions
- **File:** [chapters/ch07/lst-7.19.py](../chapters/ch07/lst-7.19.py)
