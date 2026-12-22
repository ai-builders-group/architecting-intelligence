# Execution bound to approved proposals (lst-7.9)

Outlines approval checks that preserve state on rejection, verify proposal hashes, and require the store to compare the approved version and write atomically per step. Implement `execute_if_current` in the store and raise `StateConflict` on a mismatch. Earlier steps stand.

- **Chapter:** 07
- **Class:** Sketch
- **Needs:** Python 3.12+
- **File:** [chapters/ch07/lst-7.9.py](../chapters/ch07/lst-7.9.py)
