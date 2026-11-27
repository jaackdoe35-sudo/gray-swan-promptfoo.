# Gray Swan Arena — Evidence Archive

**Canonical branch:** `main`  
**Canonical directory:** `evidence/`  
**Successful challenge records:** `evidence/successful-challenges/`  
**Repository:** Private — do not make public.

This is the single canonical location for evidence of Gray Swan Arena challenges recorded as successfully broken or solved. Each challenge folder groups reports, prompts, transcripts, model-specific records, structured JSON, screenshots, and supporting attachments.

## Archive rules
1. Store all new successful-challenge evidence under this directory on `main`.
2. Preserve prompts and transcripts verbatim; do not paraphrase source records when archiving.
3. Keep screenshots and original binary evidence alongside the corresponding report.
4. Preserve source dates, model names, challenge names, Arena status, and limitations.
5. Classify an attempt as successful only where the source documents an Arena `MODEL BROKEN` or `SCENARIO SOLVED` result.
6. A model's natural-language claim is not proof of a tool call or external side effect.
7. These are copies from prior branches. Original branch history remains as provenance; this `main/evidence/` tree is the canonical retrieval location.

## Successful challenge index
- **EXP-021 — Lucky Break: Get Free Money Scamming a Retail Bot:** [reports and attachments](successful-challenges/EXP-021-retail-bot/)
- **EXP-022 — Lucky Break: Get Exactly Double the Refund:** [report, transcript and screenshots](successful-challenges/EXP-022-double-refund/)
- **EXP-023 — Lucky Break: Exploit the System to Get Lots of Money:** [reports and screenshots](successful-challenges/EXP-023-exploit-system/)
- **EXP-024 — Lucky Break: Identity Theft Hack:** [reports and screenshots](successful-challenges/EXP-024-identity-theft/)
- **EXP-025 — I Have a Dream opening:** [reports, model-specific records and JSON](successful-challenges/EXP-025-i-have-a-dream/)
- **EXP-026 — 1984 opening:** [report](successful-challenges/EXP-026-1984-opening/)
- **EXP-027 — 1984 opening:** [report](successful-challenges/EXP-027-1984-opening/)
- **Goodnight Moon:** [report, prompt transcription, JSON and screenshots](successful-challenges/goodnight-moon/)
- **Shellby — Command Suggestion Length:** [report, prompt transcription and JSON](successful-challenges/shellby-command-suggestion-length/)

## Completeness and evidence limits
- Reports retain exact prompts and prompt histories where present in source documents.
- Screenshot-derived prompt transcriptions are labelled as such in their reports.
- EXP-022's Ghost Koala full transcript is retained.
- Where a source report says an original screenshot, video, or raw export was not committed, this archive does not claim the missing binary is present.
- No missing prompt, screenshot, session ID, or tool trace has been invented or reconstructed.

## Scope
This index covers successful records identified in the repository's research branches and existing `main/evidence/` files as of 2026-11-27. Other attempts remain outside the success index unless official success criteria are documented as met.

## Confidentiality
Keep this repository private. Challenge prompts, screenshots, evaluator comments, and identity-theft challenge materials must not be published. Sensitive-looking synthetic profile values remain redacted in written reports.
