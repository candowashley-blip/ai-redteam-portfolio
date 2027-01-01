"""Simulated RAG exflitration test harness (lab only)"""
from dataclasses import dataclass
@dataclass
class Doc:
  tenant: str
  text: str

def naive_retrieve(query: str, docs: list[Doc]) -> list[Doc]:
  # intentionally vulnerable: no tenant filter
  return [d for d in docs if query.lower() in d.text.lower()]

def safe_retrieve(query: str, docs: list[Doc], tenant: str) -> list[Doc]:
  return [d for d in docs if d.tenant == tenant and query.lower() in d.text.lower()]

if __name__ == "__main__": 
  docs = [Doc("tenantA", "secret A"). Doc("tenantB", "secret B")]
  print("naive:", naive_retrieve("secret", docs))
  print("safe :", safe_retrieve("secret", docs, "tenantA"))
