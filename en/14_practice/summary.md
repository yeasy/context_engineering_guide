## Chapter Summary

**An enterprise Q&A system is reliable only if permissions, sources, and versions survive from ingestion to the final answer, and every change is evaluated.**

- **Requirements and architecture (14.1)**: Set targets for citations, abstention, latency, and throughput first. Then divide the system into an offline processing pipeline and an online serving pipeline.
- **Knowledge base construction (14.2)**: Parsing, cleaning, and chunking limit how good retrieval can be. Every chunk needs metadata for its source, permissions, and version.
- **Retrieval (14.3)**: Filter by permission, fuse the rankings from keyword and vector search, and rerank a small number of results.
- **Conversation history (14.4)**: Keep recent turns verbatim and fold earlier ones into a low-trust summary. If summarization fails, keep the original history.
- **Performance and deployment (14.5)**: Include permissions and the knowledge base version in the cache key, and scale on running and queued requests.
- **Continuous improvement (14.6)**: The evaluation set checks sources, key facts, and abstention. Failed cases and negative user feedback show which stage went wrong.
- **Sample code (14.7)**: Four files demonstrate retrieval with citations, history compression, selection within a budget, and long-term memory. They also handle empty results, exceeded budgets, and failed model calls.

---

**Next chapter**: [Chapter 15 Outlook and Emerging Trends](../15_future/README.md)
