# Chapter 10 Advanced Techniques and Architectures

The methods in earlier chapters handle most problems. This chapter covers the cases where they fall short: one search does not find all the evidence, the answer lies in relationships between entities, the material runs to a million tokens, the input includes images, audio, or video, or the task lasts for days.

Each technique has a cost. Agentic retrieval adds rounds of calls, graphs must be built and maintained, long context raises cost and latency, images open new routes for injection, and long runs accumulate errors. Each section therefore explains not only how a technique works but also when it is worth using, how to check that it helps, and when to stop.

## Chapter Map

- [10.1 Agentic Retrieval-Augmented Generation (Agentic RAG)](10.1_agentic_rag.md): The model decides what to retrieve, and the program decides when to stop
- [10.2 Graph RAG and Knowledge Graphs](10.2_graph_rag.md): Using graphs for relationship and global questions, with measured comparisons to ordinary RAG
- [10.3 Adaptive and Intelligent Context Management](10.3_adaptive_context.md): Adjusting content to the task and evaluation results, loading on demand, and removing outdated information
- [10.4 Applications of Long-Context Models](10.4_long_context.md): When to read everything, when to retrieve, and how to organize and evaluate long inputs
- [10.5 Multimodal Context Management](10.5_multimodal_context.md): Estimating and controlling image, audio, and video tokens, and reducing misreadings
- [10.6 Common Graph RAG Failures and Pilot Evaluation](10.6_graph_rag_failures.md): Problems in extraction, disambiguation, querying, and updates, and using a pilot to decide whether to expand
- [10.7 Security Strategies for Multimodal Context](10.7_multimodal_context_security.md): Hidden instructions and sensitive information in images, and how to limit the damage
- [10.8 Context Strategies for Long-Running Tasks](10.8_long_horizon_tasks.md): Splitting work and leaving state so that later sessions can continue
- [10.9 Context, Harness, and External Loop](10.9_context_harness_external_loop.md): What starts the next round, what counts as done, and when to hand over to a person
- [Chapter Summary](summary.md)
