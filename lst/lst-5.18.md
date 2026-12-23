# PostgreSQL checkpoint table definition (lst-5.18)

Defines a JSONB checkpoint table with execution and trace identifiers, versioning, status fields, and indexes for lookup and human review.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** SQL, not Python: run it in your PostgreSQL database with `psql -d your_database -f chapters/ch05/lst-5.18.txt`. It creates the table that [lst-5.19](lst-5.19.md) uses.
- **Service:** PostgreSQL ([all services](../docs/SERVICES.md)).
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-5-18).
- **File:** [chapters/ch05/lst-5.18.txt](../chapters/ch05/lst-5.18.txt) (chapter 5)

## Also good to know

- Give every execution its own `trace_id`: with one that is already there, the first save in [lst-5.19](lst-5.19.md) fails with `OptimisticLockError`, and `load` finds nothing.
