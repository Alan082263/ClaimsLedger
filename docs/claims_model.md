# ClaimsLedger – Claims Model (v1)

## Purpose

ClaimsLedger exists to record, evaluate, and audit analytical claims derived from automated signals.

It explicitly separates:
- Detection (SignalBot)
- Interpretation (ClaimsLedger)
- Resolution (post hoc, evidence-based)

Claims are not predictions. They are testable assertions made at a point in time.

---

## Claim Definition

A Claim is a human-authored assertion that interprets a SignalBot signal.

Each Claim must include:
- A clear summary of what is being asserted
- A hypothesis explaining why the condition may exist
- A counterfactual describing what would prove the claim wrong

Claims without counterfactuals are invalid.

---

## Claim Lifecycle

A Claim progresses through three states:

1. **new**
   - Claim is created
   - No judgment has been rendered

2. **reviewed**
   - Claim has been examined
   - Evidence is being monitored
   - No outcome assigned

3. **resolved**
   - Outcome assigned
   - Resolution notes recorded
   - Claim becomes immutable

Claims may not skip states.

---

## Outcomes

Resolved claims must have exactly one outcome:

- **validated**  
  Evidence emerged that directly supported the hypothesis.

- **invalidated**  
  Counterfactual conditions were met or the hypothesis failed.

- **inconclusive**  
  Neither validation nor invalidation occurred within the defined window.

There is no partial validation.

---

## Analyst Discipline Rules

- Confidence reflects belief at time of claim creation, not hindsight.
- Resolution notes must cite observable events.
- Claims may not be edited after resolution.
- Failed claims are first-class records and must not be deleted.

---

## Design Intent

The ledger is designed to:
- Prevent narrative drift
- Preserve analytical humility
- Enable long-term pattern review
- Make being wrong safe and explicit

This is a governance system, not a performance tool.
