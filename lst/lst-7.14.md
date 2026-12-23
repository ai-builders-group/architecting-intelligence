# Interruptible human approval tool (lst-7.14)

Requests approval once, suspends pending workflows, validates returned decisions, and rejects proposals when the review deadline expires.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-7.13](lst-7.13.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - A storage such as the one in [lst-7.15](lst-7.15.md), and a notifier such as the one in [lst-7.17](lst-7.17.md) or [lst-7.18](lst-7.18.md).
  - Your own address in `_generate_callback_url` if your notifier uses `callback_url`: the one here is made up.
  - Something that takes the answer and resumes the run, such as [lst-7.19](lst-7.19.md).
- **Use it in your code:** `python tools/get_listing.py lst-7.14` writes `lst_7_14.py`. Then `from lst_7_14 import HumanTool, HumanInterruptSignal`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-14).
- **File:** [chapters/ch07/lst-7.14.py](../chapters/ch07/lst-7.14.py) (chapter 7)

## Also good to know

- The deadline is checked only when `execute` runs again. Let a job resume overdue runs, or an unanswered proposal stays open for ever.
