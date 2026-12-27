## Chapter Summary

**To select context well, first get the relevant material into the candidate set, then move the most relevant passages to the top, and test each step on your own data.**

- **Retrieval-augmented generation (5.1)**: RAG retrieves material for the model to use in its answer, which can reduce hallucinations. Whether the answer reflects an update to the knowledge base depends on whether the system retrieves the new material and the model uses it correctly.
- **Document chunking (5.2)**: Use recursive chunking as a baseline and tune chunk size first. Split specifications by attribute, contracts by clause, and code by function or class.
- **Embeddings and semantic search (5.3)**: Choose a model by language, input length, dimensions, and cost, and evaluate it on your own data. Switching models means re-embedding every document.
- **Reranking (5.4)**: Recall candidates quickly, then rank them carefully. Reranking cannot recover what the first stage missed, and the number of candidates trades quality against cost and latency.
- **Hybrid search and tuning (5.5)**: Semantic search matches different wordings, and keyword search matches exact strings. Merge the two with RRF or a weighted sum of normalized scores. When an answer is wrong, find where the material stopped before changing anything.

---

**Next chapter**: [Chapter 6 Context Compression and Optimization](../06_compress/README.md)
