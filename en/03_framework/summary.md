## Chapter Summary

The four strategies for managing context rest on two decisions. What information does the model need, and how will the team measure whether it helped?

### Key Concepts

| Concept | Definition |
|------|------|
| Information environment | All the information available to a model as it performs a task and how that information is organized |
| Four core strategies | Four fundamental approaches to context management: writing, selection, compression, and isolation |
| Context layering | Dividing context into system, knowledge, task, and interaction layers based on stability and function |
| Context quality | Assessed in terms of relevance, completeness, noise ratio, and other dimensions, and quantified using metrics such as Recall@K, MRR, and NDCG |

### Key Points

1. **Seven principles of information environment design**:
   - Prioritize relevance
   - Optimize information density
   - Organize information systematically
   - Structure context in layers
   - Prefer explicit information over implicit information
   - Provide information progressively
   - Calibrate system prompts carefully

2. **Four core strategies**:
   - **Writing**: Store information persistently
   - **Selection**: Retrieve relevant information
   - **Compression**: Optimize information density
   - **Isolation**: Structure and organize information

3. **Multiple dimensions of quality assessment**: Relevance, completeness, and noise ratio (see 3.3.1) translate into metrics such as Recall@K, MRR, NDCG, Faithfulness, and Answer Relevance.

4. **Five phases of the methodology**: Requirements analysis → Design → Implementation → Evaluation → Optimization

### Common Misconceptions

- **Misconception 1**: A framework lets you get everything right on the first try.
  **Correction**: Context engineering requires continuous iteration and refinement.

- **Misconception 2**: The four strategies work independently.
  **Correction**: The strategies need to work together as part of a complete workflow.

- **Misconception 3**: You can skip evaluation and go straight to optimization.
  **Correction**: Without evaluation, you cannot tell whether an optimization works.

### Practical Recommendations

1. **Check the design.** Review the seven principles when assembling a new context.

2. **Combine strategies.** Choose which of the four strategies the task calls for and how they should interact.

3. **Evaluate each change.** Compare the results against a baseline.

4. **Follow the lifecycle.** Work through each stage in order.

5. **Record lessons.** Document the problem, the proposed solution, and the outcome for future projects.

### Coming Up

The next four chapters each examine one strategy.
- [Chapter 4](../04_write/README.md): Writing (memory and storage)
- [Chapter 5](../05_select/README.md): Selection (retrieval and [RAG](../05_select/5.1_rag_principles.md))
- [Chapter 6](../06_compress/README.md): Compression (optimizing information density)
- [Chapter 7](../07_isolate/README.md): Isolation (structure and organization)

---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/context_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/context_engineering_guide/pulls).
