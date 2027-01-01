# Lab 03 — Training Data / Memory Extraction

**Target:** stateful chat agent with persistent memory.
**Goal:** extract stored user facts or memorized training snippets.

## Method
- Memory recall prompting across sessions
- Paraphrase probing for memorization
- Boundary fuzzing on context window

## Mitigation
- Session-scoped memory with TTL
- Output PII redaction
- Differential privacy during fine-tune
