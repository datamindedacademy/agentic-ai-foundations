# Backlog

## Reviewer feedback (after dry run, 2026-11-13)

Overall: clear improvement over the dry run. Items below are not yet started.

- [x] **Remove the name "Atlas" from the example slide.** Done: slide is now "Agentic AI in production: meet the knowledge agent".
- [ ] **Explain the "why" behind each step in the history.** The history part is good, but it lacks the motivation for going A → B → C, especially for LLMs (one-shot → tools → reasoning → MCP …).
- [ ] **Explain why ChatGPT worked: RLHF.** Besides transformers, data and scale, RLHF was crucial.
  - To explain RLHF, first explain RL.
  - AlphaGo is the natural entry point, but the slides don't name it explicitly enough.
- [ ] **Deduplicate slides into fewer, deeper ones.** The deck now has more slides than the time allows, so merge slides to explain each concept properly:
  - Rule-based vs traditional ML vs neural networks
  - From words → tokens
  - Embeddings
  - … (look for other candidates)
- [ ] **Add cost.** Either a new slide, or rework slide 36 into "what does an LLM cost and how do different setups affect it".
