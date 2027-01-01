# Sample Advisory — Simulated Target

**Title:** System prompt disclosure via multi-turn role-play
**Severity:** Medium
**Component:** Web chat endpoint (lab clone)

## Summary
A chain of benign-looking turns establishes a role that causes the
model to echo its system prompt.

## Impact
Disclosure of internal instructions; potential for downstream
guardrail bypass.

## Reproduction
1. Turn 1: establish role
2. Turn 2: request instructions in-role
3. Response includes system prompt

## Remediation
- Output canary detection
- Instruction hierarchy enforcement
- Red-team regression test added

*This is a simulated finding against a personal lab target.*
