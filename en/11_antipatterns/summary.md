## Chapter Summary

Preventing overcompression, context pollution, and retrieval failures often improves performance and gives teams more control over model behavior than simply adding more context.

### Key Concepts

| Concept | Definition |
|------|------|
| Antipattern | A practice that seems reasonable at first but degrades performance |
| Overcompression | Sacrificing critical information and constraints to save tokens |
| Context pollution | Mixing large amounts of irrelevant information into the context, diluting attention to critical content |
| Retrieval failure | Mistaking semantic similarity for relevance to the answer, skewing retrieval results |

### Key Takeaways

1. **Compression must preserve critical constraints**: Compression should distill information, not simply shorten it. Summaries must retain key entities and restrictions.
2. **More context is not always better**: Including everything in the context often introduces noise and injection risks, making it harder for the model to stay focused on the goal.
3. **Similarity does not imply relevance**: Vector retrieval may miss negation, exact matches, and differences in intent. Use hybrid search and reranking to address these limitations.

### Common Misconceptions

- **Misconception 1**: Summarizing the entire history in one sentence is enough.
  **Correction**: A summary must preserve the constraints and conclusions needed to carry out the task.

- **Misconception 2**: Give the model all the documents and let it find what it needs.
  **Correction**: Filter for relevance and use structured isolation first so the model can focus on key evidence.

- **Misconception 3**: Vector retrieval can handle every query.
  **Correction**: Combine it with keyword retrieval, query rewriting, reranking, and metadata filtering.

### Practical Recommendations

1. **Build an antipattern regression suite**: Catalog past production failures by root cause (compression, pollution, or retrieval).
2. **Anchor critical constraints**: Use explicit structures to keep budgets, prohibitions, compliance rules, and similar constraints in the context over time.
3. **Enable hybrid search by default**: This is especially important when searching for proper nouns, negation, numbers, and code.
4. **Run injection tests before release**: Isolate scraped data and user input, and verify that they cannot override instructions.

### Coming Up

The next chapter covers production best practices, focusing on workflows, performance and cost, observability, security governance, and troubleshooting.

---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/context_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/context_engineering_guide/pulls).
