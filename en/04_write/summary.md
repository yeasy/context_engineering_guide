## Chapter Summary

**Good writing to storage depends less on how much you keep than on filtering, updating, and evicting. Every stored item should be traceable to its source and retired promptly when it becomes outdated.**

- **External storage (4.1)**: Choose structured, vector, graph, or file storage according to the content. Keep the original records when consolidating memories, because errors accumulate as a model rewrites them.
- **Memory architecture (4.2)**: Applications mainly control plaintext memory, which can be short-term or long-term, semantic or episodic. Facts change, so a system must maintain current state as well as retrieve.
- **Knowledge bases (4.3)**: Building one takes four steps: collection, processing, indexing, and validation. After launch, keep it in sync with updates, deletions, and permission changes in the source documents.
- **Vector databases (4.4)**: An existing PostgreSQL or search engine is often enough. HNSW offers high recall but uses more memory, and IVF uses less. Test recall separately for queries with filters.

---

**Next chapter**: [Chapter 5 Context Selection and Retrieval](../05_select/README.md)
