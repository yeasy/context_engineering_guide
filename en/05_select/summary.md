## Chapter Summary

In [RAG](5.1_rag_principles.md), selection determines which evidence reaches the language model. Chunking, embeddings, hybrid retrieval, and reranking each affect the quality of that evidence.

### Key Concepts

| Concept | Definition |
|------|------|
| RAG | [Retrieval-augmented generation](5.1_rag_principles.md), which combines information retrieval with language model generation |
| Chunking | Splitting large documents into smaller segments |
| Embedding | Converting text into numerical vectors |
| Semantic search | Retrieving information based on semantic similarity |
| Reranking | Improving the ordering of initial retrieval results in a second ranking pass |
| Hybrid search | Combining semantic search and keyword search |

### Key Takeaways

1. **RAG is a core method for context selection**:
   - Compensates for gaps in the model’s knowledge
   - Provides timely, accurate information
   - Makes information traceable to its sources

2. **Chunking quality determines retrieval effectiveness**:
   - Keep units of meaning intact.
   - Choose an appropriate chunk size (typically 200–1,000 tokens).
   - Select a strategy based on the content type.

3. **Embeddings underpin semantic search**:
   - Choose an embedding model suited to the domain.
   - Enhance queries to improve retrieval.
   - Watch for issues with multilingual and long-tail queries.

4. **Reranking substantially improves relevance**:
   - A two-stage architecture combines candidate retrieval with fine-grained ranking.
   - Cross-encoders yield substantial gains. LLM reranking may yield greater gains at a higher cost.
   - Balance quality and cost.

5. **Hybrid search has become standard practice**:
   - It combines the strengths of semantic and keyword search.
   - RRF is a common fusion method.
   - Query transformation can improve results further.

### Common Misconceptions

- **Misconception 1**: Semantic search can solve every retrieval problem.
  **Correction**: Keyword search works better for proper nouns. Use both methods together.

- **Misconception 2**: Smaller chunks always improve precision.
  **Correction**: Chunks that are too small lose context. Balance precision against context preservation.

- **Misconception 3**: Once the model has the retrieved information, it will use it effectively.
  **Correction**: The model still needs prompts that guide it to use the information correctly.

### Practical Recommendations

1. **Start with basic RAG**. Implement the basic workflow first, then improve it incrementally.

2. **Pay close attention to chunking**. It has one of the largest effects on retrieval quality.

3. **Introduce hybrid search**. It can improve results quickly.

4. **Add reranking** once baseline performance is stable.

5. **Evaluate and iterate continuously**. Collect failure cases and make targeted improvements.

### Key Retrieval System Metrics

| Category | Metric | Typical Target (Illustrative) | Description |
|----------|----------|------------|------|
| **Performance** | End-to-end latency (P99) | Depends on the type of product | Covers the full retrieval, ranking, and generation workflow |
| | Retrieval latency (P99) | Depends on the index and scale | Time spent on retrieval alone |
| | Throughput (QPS) | Depends on the use case | Number of requests the system processes per second |
| **Quality** | Recall@K | Aim to improve on the baseline | Proportion of queries for which the top K results contain the correct answer |
| | MRR (mean reciprocal rank) | Aim to improve on the baseline | How high the correct answer ranks in the result list |
| | Precision | Aim to improve on the baseline | Usefulness of retrieved results (signal-to-noise ratio) |
| **Cost** | Cost per query | Base estimates on bills and load tests | Includes embedding, storage, and LLM generation costs |
| | Index construction cost | Depends on data volume | Cost of initial vectorization and storage |

### Coming Up

Chapter 6 examines how summarization, information extraction, and conversation history management can fit more useful material into a limited context window.

---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/context_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/context_engineering_guide/pulls).
