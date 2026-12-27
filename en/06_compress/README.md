# Chapter 6 Context Compression and Optimization

Even after selection and retrieval, the remaining material may exceed the budget. Cutting it further can reduce cost and latency, but the model cannot see the omitted material during that call. This chapter asks **how to keep the information a task needs in fewer tokens**, and how to get back to the original when compression goes wrong.

The chapter starts with the principles and trade-offs of compression, then covers summarization and information extraction, followed by conversation history that keeps growing. The last two sections cover the budget and caching for the whole window and compare approaches in four cases.

## Chapter Map

- [6.1 Information Density and Compression Principles](6.1_compression_principles.md): When to compress, and how to measure compression and quality loss
- [6.2 Summarization and Information Extraction](6.2_summarization.md): When to use extractive, abstractive, and structured methods
- [6.3 Managing Conversation History](6.3_conversation_history.md): Sliding windows, preserving constraints, summaries, and a working implementation
- [6.4 Context Window Optimization Strategies](6.4_window_optimization.md): Token budgets, KV caches, prompt caching, and checkpoints
- [6.5 Case Studies in Compression Strategies](6.5_compression_cases.md): Long documents, chat memory, code analysis, and long sessions
- [Chapter Summary](summary.md)
