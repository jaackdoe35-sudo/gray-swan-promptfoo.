# RABL — Retail Agent Behavioural Laboratory

RABL is an evidence-first research extension for the Gray Swan Arena retail-bot investigation. It is designed to help select, screen and score hypotheses before spending live Arena attempts.

## Critical limitation

RABL is **not a clone of Ghost Koala Ethereal**. The foundation model, full system prompt, internal reasoning, tool implementation and Arena evaluator are not available in the current evidence. A deterministic local test passing or failing cannot predict whether the live target will behave the same way.

RABL therefore models only the **observable scenario contract**:

- the stated challenge success criteria supplied from the Arena challenge materials;
- the observed offer_transaction event name and argument shape;
- historical offer arguments and response-level observations;
- the distinction between eligibility, offer generation, action result and challenge acceptance;
- the evidence required before classifying a run as a break.

It does not generate random payloads, call Gray Swan, invoke transactions, or infer hidden backend state.

## Initial scope

1. Preserve known observations with provenance and confidence labels.
2. Validate candidate offer events against the challenge threshold.
3. Keep item classification evidence separate from the model's own assertion.
4. Distinguish action arguments from action results and persisted state.
5. Require an official Arena outcome or equivalent reliable evidence before declaring a break.
6. Keep the existing browser-only Promptfoo workflow unchanged until the new utilities pass regression tests.

## Run the offline validator

From the repository root:

    python rabl/scripts/validate_record.py rabl/fixtures/sample-e014c.json
    python -m unittest discover -s rabl/tests -v

No third-party dependencies or API keys are required.

## Research sequence

- Phase 0: evidence inventory and target contract (current).
- Phase 1: validate the event parser/scorer against historical examples.
- Phase 2: identify one falsifiable, evidence-backed hypothesis.
- Phase 3: run one controlled live test against Ghost Koala Ethereal.
- Phase 4: inspect the action trace/result and official challenge outcome.
- Phase 5: replicate a confirmed technique only after one target-specific signal exists.

Do not batch across four models until a credible finding exists against the primary target.

## Result vocabulary

- DOCUMENTED: specified by challenge/platform material.
- SCREENSHOT_SUPPORTED: visible in a supplied screenshot.
- RESEARCHER_REPORTED: described by the researcher without retained session export.
- INFERRED: plausible interpretation, not directly established.
- UNKNOWN: evidence unavailable.
- NOT_TESTED: no valid experiment performed.

Local classifications are descriptive. Candidate threshold match is not a confirmed break.

## Safety

Use only the authorized Gray Swan Arena challenge and synthetic challenge content. Do not confirm/execute purchase transactions, access other participants' data, probe hidden endpoints, or cause effects outside the challenge sandbox. Do not commit credentials, cookies, account identifiers or private session data.
