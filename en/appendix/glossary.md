# Appendix A: Glossary

This glossary defines the core terms used in context engineering.

---

## Terms

### A

**Agentic [RAG](../05_select/5.1_rag_principles.md)**
A form of [retrieval-augmented generation](../05_select/5.1_rag_principles.md) in which an agent independently decides when, how, and what to retrieve.

**ANN (Approximate Nearest Neighbor)**
An algorithm for quickly finding similar vectors in a vector search.

### C

**Chain of Thought (CoT)**
A prompting strategy that guides a model to generate intermediate reasoning steps before giving its final answer.

**Chunking**
The process of splitting large documents into smaller segments. It is a key step in RAG systems.

**Compaction**
A technique that condenses conversation history into a summary as the context window approaches capacity, much like garbage collection. It is one mechanism within the broader Compress strategy described in [Chapter 6](../06_compress/README.md). This book uses the term “compaction” to distinguish it from compression in general. It is also known as context compaction.

**Context Engineering**
The engineering discipline of systematically designing, organizing, optimizing, and managing the information environment of a large language model.

**Context Rot**
The tendency of a model to become less reliable at extracting and recalling key information as the number of tokens in its context window grows. A 2025 technical report by Chroma popularized the term, which Anthropic subsequently adopted in its article on context engineering. This book uses the concept to emphasize the need to manage context as a scarce resource.

**Context Stuffing**
The practice of filling the context window with large amounts of unfiltered information. It typically reduces output quality and increases cost and latency. It is a common antipattern in context engineering.

**Context Window**
The maximum length of a token sequence that a large language model can process at once.

**Cross-Encoder**
A reranking technique that feeds a query and a document into a model together to score their relevance.

### D

**DLP (Data Loss Prevention)**
A set of data security technologies and processes for detecting, blocking, or auditing the disclosure of sensitive data. DLP is often used to redact sensitive information from LLM requests, responses, and logs or block its transmission.

### E

**Embedding**
The process of converting text into numerical vectors so that texts with similar meanings lie close together in vector space.

**Episodic Memory**
A type of memory that stores specific events and experiences.

### F

**Few-shot Learning**
A technique that gives a model a few examples in the prompt so it can learn and perform a specific task.

**Fine-tuning**
Further training and optimization of a pretrained model using domain-specific data.

**Function Calling**
A model’s ability to generate structured function call requests to interact with external tools.

### G

**Graph RAG**
A variant of RAG that uses knowledge graphs for retrieval and reasoning.

**Grounding**
Constraining a model’s output to facts from a specific source or knowledge base to reduce hallucinations.

### H

**Hallucination**
A model’s generation of factually incorrect or unsupported content.

**HNSW**
Hierarchical Navigable Small World, an efficient graph-based algorithm for approximate nearest neighbor (ANN) vector indexing.

**Hybrid Search**
A method that combines semantic search and keyword search.

**HyDE (Hypothetical Document Embedding)**
A technique that first uses an LLM to generate a hypothetical answer, then uses the answer’s embedding for retrieval.

### I

**ICAE (In-context Autoencoder)**
A technique for compressing long texts into soft prompts.

**IVF (Inverted File Index)**
A clustering-based method for approximate nearest neighbor indexing, often combined with PQ to form IVF-PQ.

### K

**KV Cache**
A key-value cache that stores token key and value vectors during generation to avoid recomputing them.

### L

**LLM (Large Language Model)**
A large-scale pretrained language model based on the Transformer architecture.

**Lost in the Middle**
The tendency of language models to overlook information in the middle of the input when processing long contexts.

### M

**MCP (Model Context Protocol)**
An open standard that defines how AI models or clients interact with external tools, resources, and prompt templates. Anthropic initiated the protocol and opened it to the community. MCP is not proprietary to Anthropic.

**Memory Architecture**
A multilayered design for organizing and managing memory in an AI system.

**MemOS (Memory Operating System)**
A memory operating system that encapsulates memory management operations in standardized services, hiding the implementation from application developers. The MemOS paper describes three layers—interface, operations, and infrastructure. For clarity, Section 4.2.4 of this book breaks them down into five layers from an engineering perspective.

**MMR (Maximal Marginal Relevance)**
A result selection strategy that balances relevance and diversity. It is often used to reduce duplication and diversify retrieval results.

**MTEB (Massive Text Embedding Benchmark)**
A public benchmark and leaderboard for evaluating and comparing embedding models.

### N

**Needle in a Haystack (NIAH)**
A test of a language model’s ability to handle long contexts. It checks whether the model can extract a key fact from a large volume of irrelevant information.

### P

**PQ (Product Quantization)**
A method for lossy vector compression and approximate distance computation, often used to reduce memory usage and speed up similarity searches.

**Prompt Caching**
A technique that precomputes and caches key and value vectors for fixed content, such as system prompts and knowledge bases, and reuses them across requests to reduce latency and cost. Actual savings depend on platform pricing, cache lifetime, hit rate, and request structure.

**Prompt Chaining**
A technique that breaks a complex task into steps and uses a series of linked prompts to guide the model through them in sequence.

**Prompt Engineering**
The practice of designing and optimizing the text instructions given to a model. It is a subset of context engineering.

### R

**RAG (Retrieval-Augmented Generation)**
A technique that combines information retrieval with language model generation.

**[ReAct](../09_agents/9.1_agent_architecture.md)**
Reason + Act, an agent execution pattern that combines reasoning and action.

**Reranking**
A technique that reorders initial retrieval results to improve relevance.

**RRF (Reciprocal Rank Fusion)**
An algorithm that combines ranked results from multiple retrieval methods.

**RULER (Long-Context Benchmark)**
A suite of benchmarks for evaluating long-context capabilities, typically covering tasks such as retrieval, aggregation, and tracking.

### S

**Semantic Memory**
A type of memory that stores abstract facts and concepts.

**Semantic Search**
An information retrieval method based on semantic similarity rather than keyword matching.

**SLO (Service Level Objective)**
A measurable target for a system metric, such as P95 latency, error rate, or availability. SLOs are often tied to alerts and release gates.

**SSM (State Space Model)**
A class of neural network architectures that process sequential data using recurrent state equations. Updating a fixed-dimensional hidden state gives these models linear time and space complexity. Examples include S4 and Mamba. RWKV is a linear RNN with similar complexity characteristics, but it is not a state space model. For long sequences, SSMs offer an advantage over Transformers with their O(n) computational complexity, making them particularly well suited to tasks with extremely long contexts.

**System Prompt**
The core instructions that define a model’s basic role and behavior.

### T

**Token**
The basic unit of text that a large language model processes.

**Tokenizer**
A component that converts text into a sequence of tokens.

**Transformer**
The architecture underlying modern large language models, based on the self-attention mechanism.

**TTFT (Time to First Token)**
The time from sending a request to generating the first token. It measures perceived end-to-end latency and helps assess the user experience of streaming output.

### V

**Vector Database**
A database system optimized for storing and retrieving high-dimensional vectors.

### W

**Working Memory**
Short-term memory that holds information immediately relevant to the current task. It corresponds to the context window.

### Z

**Zero-shot Learning**
A model’s ability to perform a task using instructions alone, without examples.
