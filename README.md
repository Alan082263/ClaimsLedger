# ClaimsLedger

ClaimsLedger is a lightweight governance layer for analytical claims.

It is designed to record, evaluate, and audit **human-authored claims** that are derived from automated signals, while preserving uncertainty, failure, and analyst intent.

This project deliberately separates detection from interpretation.

---

## What this is

ClaimsLedger is:

- A structured ledger for analytical assertions
- Human-in-the-loop by design
- Explicit about uncertainty and failure
- Immutable after resolution
- Auditable months or years later

Claims are **not predictions**.  
They are testable assertions made at a point in time.

---

## What this is not

ClaimsLedger is **not**:

- A prediction engine
- A trading bot
- A data scraper
- An AI analyst
- A performance or P&L tool

It does not attempt to guess outcomes or optimize accuracy.

---

## Core concepts

### Signals vs Claims

- **Signals** are automated detections (external to this project)
- **Claims** are human-authored interpretations of those signals

A single signal may produce multiple claims.
Claims may disagree.
Claims may fail.

Failure is a first-class outcome.

---

## Claim lifecycle

Each claim follows a strict lifecycle:
