## What the labels H6, H8 to H13 and H16 mean

Each label in the comments of the file names a rule that the code keeps. This listing uses only these eight.

| Label | What the rule guarantees | Where the file enforces it |
| --- | --- | --- |
| H6 | A capability allows one use. It isn't a secret: anyone can compute its ID, so only the store's count stops a second use. | `InMemoryCapabilityStore.consume`, called by `consume_capability`, within one process. Several processes need a store that they share. |
| H8 | The time of a decision comes from the clock that you pass in, never from the request. | `decide_effect` calls `clock()`. Without a usable time, it denies with `TRUSTED_TIME_UNAVAILABLE`. |
| H9 | The state and the required condition count only if their admitted issuer signed them, whatever issuer they name themselves. | `_decide_effect_at` checks both with `_signed_by`, against `state_issuer_id` and the policy's `admitted_condition_issuer_id`. |
| H10 | The three digests of a request must fit its content. This catches an inconsistent request, not a forged one: anyone can compute them again. | `EffectRequest.sealed` computes them. `_decide_effect_at` checks them with `digests_match` and denies with `DIGEST_MISMATCH`. |
| H11 | Two or more conditions of the required kind lead to a denial, never to an escalation. | `_decide_effect_at` denies with `CONDITION_AMBIGUOUS`. |
| H12 | Every digest that the file computes is made in the same way: SHA-256 over compact JSON with sorted keys. | `_digest`, which all of them go through. |
| H13 | The affected subjects are a set of pairs of ID and identity version. Their order never changes a digest, and each ID appears only once. | The type `SubjectIds`, which `EffectRequest` and `AuthorityGrant` use. |
| H16 | Input that doesn't fit the models is denied, with the place of each error. Any other error is raised, not turned into a denial. | `decide_effect_from_json` catches only `ValidationError` and returns `MalformedInput`. |
