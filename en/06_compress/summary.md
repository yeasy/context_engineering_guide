## Chapter Summary

Compression preserves the information a task needs while reducing the number of tokens the model must process. The main choices concern what to summarize, how to retain conversation history, and how to allocate space in the context window.

### Key Concepts

| Concept | Definition |
|------|------|
| Information density | Amount of useful information per token |
| Extractive compression | Selecting key content from the original text |
| Generative compression | Using an LLM to produce a more concise formulation |
| Progressive summarization | Compressing long documents in successive stages |
| Sliding window | A strategy that retains only the most recent N conversation turns |
| Context budget | Token allowances allocated to different components |

### Key Takeaways

1. **Compression is a necessary optimization**:
   - Control token usage and costs.
   - Use context more efficiently.
   - Reduce response latency.

2. **Different compression methods suit different needs**:
   - Extractive compression: Exact quotations
   - Generative compression: Fluent prose
   - Information extraction: Structured data

3. **Conversation history requires dedicated management**:
   - Combine a sliding window with compression.
   - Preserve key information.
   - Manage content in tiers based on its age.

4. **Context optimization is a system-wide effort**:
   - Budget allocation
   - Format optimization
   - Cache reuse
   - Continuous monitoring

### Common Misconceptions

- **Misconception 1**: Compression is just truncation.
  **Correction**: Compression distills content while preserving key information.

- **Misconception 2**: Higher compression ratios are always better.
  **Correction**: Balance the compression ratio against information completeness.

- **Misconception 3**: Compress once and reuse forever.
  **Correction**: Different tasks may require different compressed versions.

### Practical Recommendations

1. **Establish a token budget**: Specify how many tokens each component receives.

2. **Optimize the largest sources of token consumption**: These are usually retrieved content and conversation history.

3. **Combine strategies**: Summarization + extraction + window management.

4. **Monitor optimization results**: Compare task performance and costs before and after compression.

5. **Keep the original information**: You may need to verify compressed results against the source.

### Coming Up

The next chapter examines how XML tags, instruction hierarchies, and task isolation help the model distinguish different parts of its context.

---

> 📝 **Found an error or have a suggestion?** Please open an [Issue](https://github.com/yeasy/context_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/context_engineering_guide/pulls).
