# Appendix B: Tools and Technologies

This appendix lists common tools, benchmarks, and datasets for context engineering. Features and versions change quickly, so rely on each project’s official documentation.

## Development Frameworks

| Tool | Purpose |
|------|------|
| [LangChain](https://docs.langchain.com/oss/python/langchain/overview) | A general framework for LLM applications and agents with many integrations for models, tools, and retrieval |
| [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) | A framework for orchestrating stateful agents as graphs, with persistence and human intervention |
| [LlamaIndex](https://developers.llamaindex.ai/python/framework/) | A data framework focused on document parsing, indexing, and retrieval |
| [Haystack](https://docs.haystack.deepset.ai/docs/intro) | An open-source framework for building search, RAG, and agent applications from components and pipelines |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Microsoft’s framework for single-agent and multi-agent systems, which succeeds AutoGen, now [archived](https://github.com/microsoft/autogen) |
| [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) | A lightweight agent framework with built-in handoffs, guardrails, and tracing |
| [CrewAI](https://docs.crewai.com/) | A framework for orchestrating multiple agents with assigned roles |
| [DSPy](https://dspy.ai/current/) | A framework in which code defines a task’s inputs and outputs and optimizers adjust instructions and examples against a metric |

## Vector Databases

See [4.4.2](../04_write/4.4_vector_database.md) for a comparison of features and use cases. The table below links to the official documentation.

| Type | Products |
|------|------|
| Fully managed service | [Pinecone](https://docs.pinecone.io/) |
| Dedicated vector database | [Weaviate](https://docs.weaviate.io/weaviate), [Milvus](https://milvus.io/docs), [Qdrant](https://qdrant.tech/documentation/) |
| Can run in process | [Chroma](https://docs.trychroma.com/), [LanceDB](https://docs.lancedb.com/) |
| Relational database | [pgvector](https://github.com/pgvector/pgvector) (a PostgreSQL extension), [Oracle AI Database 26ai](https://docs.oracle.com/en/database/oracle/oracle-database/26/vecse/), [MySQL](https://dev.mysql.com/doc/refman/en/vector.html) (`VECTOR` type available since 9.0) |
| Search engine | [Elasticsearch](https://www.elastic.co/docs/solutions/search/vector), [OpenSearch](https://docs.opensearch.org/latest/vector-search/) |
| In-memory database | [Redis](https://redis.io/docs/latest/develop/ai/search-and-query/vectors/) |

## Embedding Models

See [5.3.4](../05_select/5.3_embeddings.md) for selection criteria.

- **Hosted services**: [OpenAI](https://developers.openai.com/api/docs/guides/embeddings), [Gemini](https://aistudio.google.com/docs/embeddings), [Cohere](https://docs.cohere.com/docs/embeddings), [Voyage AI](https://docs.voyageai.com/docs/embeddings)
- **Open models**: [BGE](https://github.com/FlagOpen/FlagEmbedding), [Qwen3-Embedding](https://github.com/QwenLM/Qwen3-Embedding), [E5](https://huggingface.co/intfloat/multilingual-e5-large)
- **Loading and training**: [Sentence Transformers](https://www.sbert.net/), a Python library for running and fine-tuning embedding and reranking models

## Evaluation and Observability

| Tool | Purpose |
|------|------|
| [Ragas](https://docs.ragas.io/) | Evaluates RAG systems and agents with metrics such as faithfulness, response relevancy, context precision, and context recall |
| [TruLens](https://www.trulens.org/) | Traces and evaluates applications, using the “RAG triad” to check context relevance, groundedness, and answer relevance |
| [DeepEval](https://github.com/confident-ai/deepeval) | Lets you write tests for LLM applications in a style similar to Pytest |
| [LangSmith](https://docs.langchain.com/langsmith/home) | LangChain’s platform for tracing, evaluation, and monitoring, which also supports other frameworks |
| [Langfuse](https://langfuse.com/) | An open-source tracing and evaluation platform that you can self-host |
| [Arize Phoenix](https://arize.com/docs/phoenix) | A source-available (Elastic License 2.0) tracing and evaluation tool that you can self-host; Arize AX is the commercial platform |
| [W&B Weave](https://docs.coreweave.com/products/wandb/weave) | A tracing and evaluation tool for LLM applications from Weights & Biases |

See [3.3](../03_framework/3.3_quality_metrics.md) for what the metrics mean and [12.3](../12_production/12.3_observability.md) for production monitoring.

## Benchmarks and Datasets

| Name | What It Tests |
|------|------|
| [MTEB](https://docs.mteb.org/) | Embedding models on tasks such as retrieval, classification, and clustering, with a leaderboard |
| [Needle in a Haystack](https://github.com/gkamradt/needle-in-a-haystack) | Finding a single fact in a long text |
| [RULER](https://github.com/NVIDIA/RULER) | Retrieval, multi-hop tracing, aggregation, and question answering over long contexts |
| [LongBench](https://github.com/THUDM/LongBench) | Long-text understanding in Chinese and English, including question answering, summarization, and code completion; the repository also contains LongBench v2 |
| [MS MARCO](https://microsoft.github.io/msmarco/) | Passage retrieval and question answering based on real Bing queries |
| [HotpotQA](https://hotpotqa.github.io/) | Multi-hop questions that require combining several documents |

Scores on public benchmarks do not replace evaluation on your own data.

## MCP Resources

- [Official SDKs](https://modelcontextprotocol.io/docs/sdk): Implementations in TypeScript, Python, C#, Go, Java, and other languages.
- [MCP Registry](https://registry.modelcontextprotocol.io/): The official registry for finding published MCP servers.
- [Reference servers](https://github.com/modelcontextprotocol/servers): Examples that demonstrate protocol features. The maintainers state that they are not production-ready.

Review the permissions and origin of any third-party server before connecting to it. See [8.4](../08_tools/8.4_mcp_protocol.md).

## Quick Selection Guide

Start with the infrastructure you already have. Add a new component only when you reach a real bottleneck.

| Situation | Recommendation |
|------|------|
| Local prototype | Chroma or LanceDB, with no separate service to deploy |
| Already using PostgreSQL | Start with pgvector, which lets you query business data and vectors together |
| Already using Elasticsearch or OpenSearch | Add vector search to the existing cluster and combine it with full-text search |
| No capacity to run infrastructure | Pinecone, or a managed version of one of the open-source products above |
| Large data volume that must be self-hosted | Milvus, Qdrant, or Weaviate, chosen after load testing on your own data |
| Fixed workflow with simple calls | The model provider’s SDK, without a framework |
| Need to resume from checkpoints or require human approval | An orchestration framework that persists state, such as LangGraph |
