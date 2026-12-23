# PostgreSQL checkpoint table definition (lst-5.18)

Defines a JSONB checkpoint table with execution and trace identifiers, versioning, status fields, and indexes for lookup and human review.

## Use it

- **On its own:** SQL, not Python: run it in your PostgreSQL database, for example with `psql -f`. It creates the table that [lst-5.19](lst-5.19.md) uses.
- **Service:** PostgreSQL ([setup notes](../docs/SERVICES.md)).
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch05/lst-5.18.txt](../chapters/ch05/lst-5.18.txt) (chapter 5)
