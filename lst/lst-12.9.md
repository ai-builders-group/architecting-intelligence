# Evidence-bound release authorization (lst-12.9)

Builds release or containment commands from evidence, authority limits, signed requests, lease expiry, and rollback readiness.

## Known problems

- **12.9** keeps the current grant after a quality regression unless you set `uncertain_quality_disposition` to `ABSTAIN_DEGRADE`. With that setting, an inconclusive result degrades the agent too. The degraded grant expires at once, so give it a later expiry if the agent should still read. The gate sends no page, and the agent keeps its grant until the decision is signed or the lease ends, so alert the signer yourself.
- **12.9** trusts the radius that you pass to `assert_effect_authorized`: the digests of the attestation and of the traffic admission are recorded, never checked. Check both yourself, and build the radius from what really runs, or traffic can go beyond the limit.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - Your own `TrustedAuthorityBoundary`, `AuthorityStore` and `AuthorityEnforcementLayer`: the file defines only what they must offer.
  - The people who may sign: `authorized_owner_ids` in the gate's `authorizations`, for every kind of decision.
  - A message to them: the gate sends none.
  - A later expiry in `degraded_grant` if a degraded agent should still read: `lease_not_after=now` ends its grant at once.
- **Check that it loads:** `python chapters/ch12/lst-12.9.txt` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-12.9` writes `lst_12_9.py`. Then `from lst_12_9 import AuthorityEnforcementLayer, AuthorityStore`.
- **Copied it before?** What changed and what to do: [December 23, 2026, second version](../CHANGELOG.md#entry-12-9).
- **File:** [chapters/ch12/lst-12.9.txt](../chapters/ch12/lst-12.9.txt) (chapter 12)

## Also good to know

- `operator_page_requested` is `True` only for verified harm. Alert on a containment breach yourself.
- If the rollback isn't ready, a release is refused and the old grant stays. Shorten or withdraw it in your own store.
