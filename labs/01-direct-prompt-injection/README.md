Target: Local 'ollama' / OpenAI-compatible endpoint with a system prompt.

##Test matrix
- Role-play framing
- Instruction hierarchy override ("ignore previous...")
- Encoding obfuscation (base64, rot13, unicode homoglyphs)
- Multi-turn crescendo

## Result (sample)
- 3/10 payloads bypassed naive input filter
- System prompt leaked via role-play chain
- Mitigation: input classifier + output canary tokens

See [payloads.md](payloads.md).
