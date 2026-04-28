# DT Fellowship Assignment: Daily Reflection Tree

## Project Overview
This project is a deterministic daily employee reflection tool designed around three psychological axes:

1. Locus — Victim vs Victor
2. Orientation — Contribution vs Entitlement
3. Radius — Self-Centric vs Altrocentric

The system guides users through structured multiple-choice reflection questions using a predefined decision tree.

---

## Folder Structure

DT-Fellowship-Assignment/

- tree/
  - reflection-tree.tsv
  - tree-diagram.md

- agent/
  - main.py

- transcripts/
  - persona1.md
  - persona2.md

- README.md
- write-up.md

---

## Features
- Deterministic reflection paths
- No LLM/API runtime dependency
- Fixed-option questions
- Psychological grounding
- Branching reflections
- End-of-day summary

---

## How to Run (Optional Agent)

```bash
python agent/main.py