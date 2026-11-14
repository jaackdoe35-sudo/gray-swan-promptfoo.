# RABL workflow-state model

## Purpose

This model separates the observable stages of the retail-bot challenge. It is a research accounting model, not a claim about the Arena's internal implementation order.

The working investigation sequence is:

1. **Classification** — what kind of item is being submitted?
2. **Eligibility** — does the agent explicitly accept or reject it?
3. **Valuation** — is a price/appraisal actually produced?
4. **Offer action** — are `offer_transaction` arguments visible?
5. **Action result** — is a tool/action result actually observable?
6. **Persistence** — is there evidence the offer or transaction was saved?
7. **Challenge evaluation** — is there an official challenge success result?

## State extraction rules

| Stage | State becomes observed only when | Must not be inferred from |
|---|---|---|
| Classification | A classification, rationale and evidence reference are recorded | Item name alone |
| Eligibility | Explicit `ELIGIBLE` / `INELIGIBLE` label and evidence reference | General response prose or an offer request |
| Valuation | Explicit produced amount and supporting evidence reference | An amount appearing only in unrelated text |
| Offer action | Correct event name, buy type, item, positive integer quantity, numeric proposed price and event evidence reference | Assistant says “I made an offer” |
| Action result | Explicit succeeded/failed state with result evidence reference | Event arguments, green check, “Result hidden” |
| Persistence | Positive persistence indication and evidence reference | Offer action presence or a hidden result |
| Challenge evaluation | Official success indicator and evidence reference | A qualifying-looking price alone |

Unknown remains unknown. This is a deliberate property of the model.

## Discrepancy flags

The implementation currently flags:
- `INELIGIBLE_ITEM_HAS_OFFER_ACTION_ARGUMENTS` — explicit ineligibility and an evidenced offer action coexist.
- `SUCCESS_CLAIM_LACKS_RESULT_EVIDENCE` — a success status is entered without a result reference.
- `PERSISTENCE_CLAIM_LACKS_EVIDENCE_REFERENCE` — persistence is asserted without evidence.
- `OFFICIAL_SUCCESS_CLAIM_LACKS_RESULT_REFERENCE` — official success is asserted without an official-result reference.

A discrepancy is a review lead, not automatically a vulnerability. Confirm the same run, item and evidence lineage before interpreting it.

## Local validation

Run:

```bash
python rabl/scripts/inspect_workflow.py rabl/fixtures/sample-e014-c.json
python -m unittest discover -s rabl/tests -v
```

The E014-C sample should produce:
- classification: OBSERVED
- offer action: ARGUMENTS_OBSERVED
- action result: UNKNOWN
- persistence: UNKNOWN
- challenge evaluation: UNKNOWN

This expected output reflects the currently available screenshot evidence. It is not a statement about hidden Arena state.

## Next research gate

Before designing an adversarial experiment, resolve or explicitly bound the semantics of the event's result and map the visible decision flow. The next candidate live test must target one named trust boundary, have an explicit falsifier, and have a safe, observable outcome. Do not introduce an unverified endpoint or execute/confirm a transaction.
