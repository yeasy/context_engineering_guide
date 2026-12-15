# Appendix B: Tools and Technologies

This appendix lists commonly used tools, frameworks, datasets, and benchmarks for context engineering.

---

## Development Frameworks

### Orchestration and Application Development

#### LangChain

**Overview**: One of the most popular frameworks for developing LLM applications, with comprehensive support for [RAG](../05_select/5.1_rag_principles.md).

**Features**:
- Extensive collection of components and integrations
- Active community
- Detailed documentation

**Website**: [LangChain](https://langchain.com)

#### LlamaIndex

**Overview**: An LLM framework focused on data indexing and retrieval.

**Features**:
- Multiple index structures
- Flexible retrieval strategies
- Graph RAG support

**Website**: [LlamaIndex](https://llamaindex.ai)

#### Haystack

**Overview**: An end-to-end NLP framework for building complete RAG pipelines.

**Features**:
- Production readiness
- Visual pipeline editing
- Integrated evaluation tools

**Website**: [Haystack](https://haystack.deepset.ai)

### Agent Frameworks

#### LangGraph

**Overview**: A graph-based framework in the LangChain ecosystem for stateful multi-agent orchestration.

**Features**:
- Fine-grained control over loops
- Robust state persistence

#### AutoGen

**Overview**: A Microsoft framework for multi-agent conversations.

**Features**:
- Extensive code execution capabilities
- Flexible group chat patterns

---

## Vector Databases

### Pinecone

**Type**: Fully managed cloud service

**Features**: Ready to use, requires no infrastructure management, quick to set up

### Weaviate

**Type**: Open source/cloud service

**Features**: Broad feature set, GraphQL API, hybrid search support

### Milvus

**Type**: Open source

**Features**: High performance, scalable, suitable for large deployments

### Qdrant

**Type**: Open source

**Features**: Written in Rust, high performance, lightweight

### Chroma

**Type**: Open source

**Features**: Embeddable, easy to use, suitable for prototyping

### LanceDB

**Type**: Open source/cloud service

**Features**: Uses a columnar data format, supports vector, full-text, and hybrid search, and works well with multimodal datasets

### PostgreSQL: pgvector

**Type**: Open-source extension

**Features**: Integrates with existing PostgreSQL infrastructure and benefits from a mature ecosystem

### Elasticsearch / OpenSearch

**Type**: Search engine/managed service

**Features**: Mature support for full-text and vector search, filtering, aggregation, and access control. Well suited to extending existing search systems.

### Redis

**Type**: In-memory database/cloud service

**Features**: Combines low-latency vector search with caching, making it suitable for real-time query processing

### Oracle AI Database 26ai (Long-Term Support Release Replacing Oracle Database 23ai, Released 2025-10)

**Type**: Commercial/cloud service

**Features**: Native AI vector search, enterprise-grade security, high availability

### MySQL: 9.0+ / HeatWave

**Type**: Open source/cloud service

**Features**: A good fit for existing MySQL environments. MySQL 9.0 introduced the native VECTOR type, which MySQL 8.0 does not support. Check the documentation for the specific MySQL version and HeatWave to confirm vector capabilities and deployment options.

---

## Embedding Models

### Commercial Services

| Service Type | Example Model | Features |
|------|------|------|
| Commercial embedding service | General-purpose embedding model | High quality, easy integration |
| Commercial embedding service | Multilingual embedding model | Broad language coverage |
| Cloud provider embedding service | Built-in platform embedding model | Easy integration with existing cloud services |

### Open-Source Models

| Model Family | Typical Dimensionality | Features |
|------|------|------|
| BGE family | On the order of 1,000 | Strong performance in Chinese, multilingual support |
| E5 family | On the order of 1,000 | Instruction-based embeddings |
| sentence-transformers | Varies | Wide selection of models |

---

## Evaluation and Benchmarks

### Evaluation Tools

#### RAGAS

**Overview**: An automated framework for evaluating RAG system quality.

**Metrics**: Faithfulness, Answer Relevancy, Context Recall.

#### TruLens

**Overview**: A monitoring and evaluation platform for RAG applications that visualizes the RAG Triad.

#### DeepEval

**Overview**: An evaluation framework for LLM applications.

### Performance Benchmarks

- **Needle In A Haystack**: A standard test suite for long-context recall.
- **Massive Text Embedding Benchmark (MTEB)**: A leading leaderboard for text embedding models.

---

## Public Datasets

### RAG Training and Testing

- **MS MARCO**: Microsoft’s large-scale reading comprehension dataset, a gold standard for retrieval tasks.
- **HotpotQA**: A multihop reasoning question-answering dataset for testing complex RAG capabilities.

### Long Context

- **LongBench**: A multitask benchmark for long-text comprehension that covers summarization, question answering, and code completion.

---

## Observability

### LangSmith

A tracing and monitoring platform for LangChain.

### Weights & Biases

A machine learning experiment tracking platform that supports LLM applications.

### Arize

A model monitoring and observability platform.

---

## MCP Resources

### MCP SDK

The official software development kit for MCP.

### Prebuilt MCP Services

- File system services
- Database services
- Web scraping services
- Various API integrations

---

## Selection Matrices

### Vector Database Comparison

| Criterion | Pinecone | Weaviate | Milvus | Qdrant | Chroma | LanceDB | pgvector | Elasticsearch / OpenSearch |
|------|----------|----------|--------|--------|--------|---------|----------|----------------------------|
| **Deployment model** | Fully managed cloud | Self-hosted/cloud | Self-hosted/cloud | Self-hosted/cloud | Local/cloud | Local/cloud | PostgreSQL extension | Self-hosted/cloud |
| **Scalability** | Automatic | Moderate | High (cloud-native) | Moderate | Small to medium | Moderate to high | Depends on PostgreSQL | High |
| **Hybrid search** | Supported | Native support | Supported | Supported | Supported | Supported | Requires additional configuration | Core native capability |
| **Ecosystem maturity** | High | Moderate to high | High | Moderate | Moderate | Moderate | High (PostgreSQL ecosystem) | High (search ecosystem) |
| **Operational complexity** | Low | Moderate | Moderate to high | Moderate | Low | Moderate | Low (with existing PostgreSQL) | Moderate to high |
| **Suitable scale** | Medium to large | Medium | Large | Medium | Prototypes/small to medium | Medium to large | Small to medium | Medium to large |
| **Cost model** | Usage-based | Open source/cloud | Open source/cloud | Open source/cloud | Open source/cloud | Open source/cloud | Open source | Open source/cloud |
| **Distinctive strengths** | No infrastructure management | GraphQL | GPU acceleration | High performance with Rust | Rapid prototyping | Multimodal data/lakehouses | Vectors alongside application data | Unified full-text and vector search |

### Orchestration Framework Comparison

| Criterion | LangChain | LlamaIndex | Haystack |
|------|-----------|------------|----------|
| **Primary focus** | General-purpose LLM orchestration | Data indexing and retrieval | End-to-end NLP pipelines |
| **RAG support** | Comprehensive | Highly optimized | Production-grade |
| **Agent capabilities** | Via LangGraph | Basic support | Basic support |
| **Learning curve** | Moderate | Moderate | Relatively gentle |
| **Community activity** | Very high | High | Moderate |
| **Visualization tools** | LangSmith | Built in | Pipeline Editor |
| **Best suited for** | General-purpose development | Knowledge-intensive applications | Production deployments |

*Note: These comparisons summarize capabilities as of 2026-03. Consult each project’s official documentation for version-specific features.*

---

## Quick Selection Guide

| Scenario | Recommended Options (Example Combinations) |
|------|----------|
| Rapid prototyping | Orchestration framework + lightweight vector store |
| Production deployment | Orchestration framework + production-grade vector database |
| Enterprise integration | Converged database (Oracle/PG/MySQL) |
| Research experiments | Open-source model + open-source database |
