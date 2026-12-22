# Semantic routing with model fallback (lst-4.10)

Routes queries by embedding similarity to intent anchors, then uses structured model classification and a support fallback for low confidence.

- **Chapter:** 04
- **Class:** Needs service llm-api-key and earlier listing lst-4.9
- **Needs:** Python 3.12+; `numpy`, `openai`, `sentence-transformers` (`pip install -r requirements/all.txt`); an LLM API key (see [SERVICES](../docs/SERVICES.md)); the definitions from [lst-4.9](lst-4.9.md)
- **File:** [chapters/ch04/lst-4.10.py](../chapters/ch04/lst-4.10.py)
