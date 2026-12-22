## Chapter Summary

**When compressing, first decide what the task needs, then free up space with the cheapest method that works, and keep the original so you can check and recover it.**

- **Compression principles (6.1)**: Keep the key information and judge the result by task performance. Removing irrelevant content can improve quality, but too much compression loses the answer. Find the right rate through evaluation.
- **Summarization and extraction (6.2)**: Use extractive methods for exact quotations, abstractive methods for coherent overviews, and information extraction for data that programs will process. Results should be traceable to the source.
- **Conversation history (6.3)**: Keep recent turns verbatim, summarize earlier ones, and keep key user constraints separately. The full history is append-only, and the original is used if summarization fails.
- **Window optimization (6.4)**: Budget tokens for the system prompt, retrieved content, history, and output, and keep the prefix stable to benefit from prompt caching. Before compaction, trim old tool output, then save memory and a checkpoint.
- **Case studies (6.5)**: Extract long documents by section, separate facts from small talk in conversations, read a code outline before the implementation, and handle long sessions from the cheapest tier up.

---

**Next chapter**: [Chapter 7 Isolating and Structuring Context](../07_isolate/README.md)
