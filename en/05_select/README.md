# Chapter 5 Context Selection and Retrieval

Once material is stored in an external system, only the small part that is retrieved reaches the model. The model cannot use what retrieval misses, and the wrong material takes up space and distracts it. This chapter asks **how to pick the few passages the current task needs from a large body of material**.

[Retrieval-augmented generation](5.1_rag_principles.md) (RAG) is the most common approach. The chapter starts with the overall workflow, then covers chunking, embeddings, and reranking. It ends with hybrid search, query transformation, and how to tell a retrieval problem from a generation problem.

## Chapter Map

- [5.1 Principles of Retrieval-Augmented Generation](5.1_rag_principles.md): Workflow, components, limitations, and stages of development
- [5.2 Document Chunking Strategies](5.2_chunking.md): Method comparison, a public benchmark, and how to split three kinds of documents
- [5.3 Embedding Models and Semantic Search](5.3_embeddings.md): Choosing a model, computing similarity, and switching models
- [5.4 Reranking and Relevance Optimization](5.4_reranking.md): Benefits and costs of two-stage retrieval
- [5.5 Hybrid Retrieval and Advanced Retrieval-Augmented Generation](5.5_hybrid_search.md): Result fusion, query transformation, context enrichment, and fault isolation
- [Chapter Summary](summary.md)

---

> **📚 Further Reading**: OpenClaw’s memory search mechanism, which combines BM25 and vector search, illustrates how agents use RAG in practice. See [Section 6.3 of *OpenClaw Guide*](https://baohua.ai/books/openclaw_guide/en/06_context_memory/6.3_memory_mechanism.html).
