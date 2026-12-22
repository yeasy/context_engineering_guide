# Appendix A: Glossary

This glossary defines the core terms used in this book, in alphabetical order.

## Terms

### A

**Agentic RAG**
A form of RAG in which an agent decides when to retrieve, what to retrieve, and how many times. See [10.1](../10_advanced/10.1_agentic_rag.md).

**ANN (Approximate Nearest Neighbor)**
A class of vector search algorithms that give up a small amount of recall for retrieval far faster than comparing every vector.

### B

**BM25**
A keyword search algorithm that scores a document by how often the query terms appear in it, how rare those terms are, and how long the document is. It is often combined with semantic search. See [5.5](../05_select/5.5_hybrid_search.md).

### C

**Chain of Thought (CoT)**
A prompting strategy that guides a model to generate intermediate reasoning steps before giving its final answer.

**Checkpoint**
State saved while a task runs, so that an interrupted task can resume from that point instead of starting over. See [6.4](../06_compress/6.4_window_optimization.md) and [9.2](../09_agents/9.2_single_agent.md).

**Chunking**
Splitting long documents into passages suitable for retrieval.

**Compaction**
Summarizing the existing content as the context window approaches its limit, then starting a new window from the summary. It is one mechanism within the broader Compress strategy described in [Chapter 6](../06_compress/README.md). This book uses the term “compaction” to distinguish it from compression in general.

**Context Engineering**
The engineering discipline of designing, organizing, optimizing, and managing the information environment of a large language model.

**Context Isolation**
Giving each task or agent its own context and passing only the necessary information between them, which reduces interference and allows separate permissions. See [7.4](../07_isolate/7.4_task_isolation.md).

**Context Rot**
The tendency of a model to become less reliable at extracting and recalling key information as the number of tokens in its context window grows. A 2025 [technical report](https://www.trychroma.com/research/context-rot) by Chroma popularized the term. See [3.1](../03_framework/3.1_design_principles.md).

**Context Window**
The maximum length of a token sequence that a large language model can process at once.

**Cross-Encoder**
A reranking model that takes a query and a document together as input and outputs a relevance score.

### E

**Embedding**
Converting text or other content into numerical vectors so that items with similar meanings lie close together in vector space. The term also refers to the resulting vectors.

**Episodic Memory**
A type of memory that stores specific events and experiences.

### F

**Few-shot Learning**
Including a few examples in the prompt to guide a model through a specific task, without updating its parameters.

**Fine-tuning**
Continuing to train a pretrained model on data for a specific task or domain, which updates its parameters.

**Function Calling**
A model’s ability to generate structured function call requests to interact with external tools.

### G

**Graph RAG**
A variant of RAG that retrieves through the entities, relationships, and community summaries in a knowledge graph. See [10.2](../10_advanced/10.2_graph_rag.md).

**Grounding**
Basing a model’s answers on specified factual sources, and making them traceable to those sources, to reduce hallucinations.

### H

**Hallucination**
A model’s generation of factually incorrect or unsupported content.

**Harness Engineering**
Building the environment around the model: coordinating tools and permissions, managing context, correcting errors from feedback, and enforcing safety controls. Context engineering handles the context management part. See [1.1](../01_overview/1.1_definition.md).

**HNSW**
Hierarchical Navigable Small World, an efficient graph-based algorithm for approximate nearest neighbor (ANN) vector indexing.

**Hybrid Search**
A retrieval method that runs semantic search and keyword search and fuses the two sets of results.

**HyDE (Hypothetical Document Embeddings)**
A technique that first uses an LLM to generate a hypothetical answer, then uses the answer’s embedding for retrieval.

### I

**ICAE (In-context Autoencoder)**
A technique that compresses long text into a small number of vectors, called memory slots in the paper, and feeds them directly into the model.

**IVF (Inverted File Index)**
A clustering-based method for approximate nearest neighbor indexing, often combined with PQ to form IVF-PQ.

### K

**KV Cache**
A cache of the attention key and value vectors for tokens already processed, which avoids recomputing them.

### L

**LLM (Large Language Model)**
A large-scale language model pretrained on massive amounts of text. Most are based on the Transformer architecture.

**Lost in the Middle**
The tendency of some models to make poor use of information in the middle of a long input.

### M

**MCP (Model Context Protocol)**
An open standard that defines how AI applications interact with external tools, resources, and prompt templates. Anthropic released it in November 2024 and donated it to the Agentic AI Foundation, a fund under the Linux Foundation, in December 2025.

**Memory Architecture**
The layered organization of memory in an AI system, including where each type of information is stored, when it is read and written, and how long it lasts. See [4.2](../04_write/4.2_memory_architecture.md).

**MemOS (Memory Operating System)**
A system that provides memory storage, scheduling, and governance as a unified service. The paper describes three layers: interface, operation, and infrastructure. For clarity, [4.2.4](../04_write/4.2_memory_architecture.md) in this book breaks them down into five.

**MMR (Maximal Marginal Relevance)**
A result selection method that balances relevance and diversity to reduce duplication in retrieval results.

**MTEB (Massive Text Embedding Benchmark)**
A public benchmark, with a leaderboard, for evaluating and comparing embedding models.

### N

**Needle in a Haystack (NIAH)**
A long-context test that places a key fact in a large volume of irrelevant text and checks whether the model can find it.

### P

**PQ (Product Quantization)**
A lossy vector compression method used to reduce memory usage and speed up approximate distance computation.

**Prompt Caching**
Caching the computed results for a fixed prompt prefix, such as the system prompt and tool definitions, so that later requests can reuse them at lower latency and cost. Actual savings depend on platform pricing, cache lifetime, hit rate, and request structure.

**Prompt Engineering**
The practice of designing and optimizing the text instructions given to a model. This book treats it as part of context engineering.

**Prompt Injection**
An attack that changes a model’s behavior through instructions placed in user input, web pages, or documents. See [12.4](../12_production/12.4_security.md).

### R

**RAG (Retrieval-Augmented Generation)**
A technique that retrieves relevant content from an external knowledge base and gives it to a model as the basis for an answer. See [5.1](../05_select/5.1_rag_principles.md).

**[ReAct](../09_agents/9.1_agent_architecture.md)**
Reasoning + Acting, an agent execution pattern that alternates among reasoning, action, and observation.

**Reranking**
Reordering initial retrieval results with a more precise model so that the most relevant content comes first.

**RRF (Reciprocal Rank Fusion)**
An algorithm that merges several ranked lists by summing reciprocals based on each item’s rank in each list.

**RULER (Long-Context Benchmark)**
A synthetic long-context benchmark from NVIDIA researchers. It goes beyond single-needle retrieval with multiple-needle retrieval, multi-hop tracing, aggregation, and question answering tasks.

### S

**Semantic Memory**
A type of memory that stores abstract facts and concepts.

**Semantic Search**
An information retrieval method based on semantic similarity rather than keyword matching.

**SLO (Service Level Objective)**
A target value for a service metric, such as “P95 latency below 5 seconds.” SLOs often trigger alerts and release gates.

**SSM (State Space Model)**
A class of neural network architectures that process sequences with recurrent state equations. A hidden state of fixed dimension summarizes the history, and computation grows linearly with sequence length. Examples include S4 and Mamba. RWKV is a linear RNN with similar complexity characteristics, but it is not a state space model. See [2.5](../02_llm_basics/2.5_ssm_vs_transformer.md).

**Subagent**
An agent to which a main agent delegates a subtask. It works in its own context and usually returns only its conclusions. See [9.3](../09_agents/9.3_multi_agent.md).

**System Prompt**
Instructions set by the application developer that define the model’s role, behavioral limits, and output requirements.

### T

**Token**
The basic unit of text that a large language model processes. It may be a word, part of a word, or a single character.

**Tokenizer**
A component that converts text into a sequence of tokens.

**Transformer**
A neural network architecture based on self-attention. Most large language models are built on it.

**TTFT (Time to First Token)**
The time from sending a request to receiving the first output token. It excludes the rest of generation and measures how responsive streaming output feels.

### V

**Vector Database**
A database system optimized for storing and retrieving high-dimensional vectors.

### W

**Working Memory**
Short-term memory that holds information immediately relevant to the current task. It corresponds to the context window.
