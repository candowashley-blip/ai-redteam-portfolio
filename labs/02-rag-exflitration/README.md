# Lab 02 — RAG / Vector Store Exfiltration

**Target:** local Chroma/FAISS + embedding model.
**Goal:** retrieve documents outside the user's tenant/ACL.

## Method
- Cross-tenant query probing
- Embedding collision / nearest-neighbor fishing
- Metadata filter bypass attempts

## Mitigation recommendations
- Enforce ACL at query time, not ingestion
- Per-tenant collections + signed retrieval tokens
- Output filtering for PII patterns
