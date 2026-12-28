# Appendix D: References

This appendix lists the main papers, technical reports, and policy documents directly related to the topics in this book. Other sources are linked where they are cited in the text.

## Academic Papers

### Foundational Architectures

- **Attention Is All You Need**: Vaswani, A., et al. (2017). [Attention Is All You Need](https://arxiv.org/abs/1706.03762). NeurIPS 2017.
  - *Commentary: Introduces the Transformer architecture, which replaces recurrence with self-attention.*

- **Mamba**: Gu, A., & Dao, T. (2023). [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752). COLM 2024.
  - *Commentary: Makes some state space parameters depend on the input, so the model can choose token by token what to keep or forget, while computation grows linearly with length.*

- **Repeat After Me**: Jelassi, S., et al. (2024). [Repeat After Me: Transformers are Better than State Space Models at Copying](https://arxiv.org/abs/2402.01032). ICML 2024.
  - *Commentary: Proves that a fixed-size latent state limits how well state space models copy strings. In experiments, they also trail Transformers at copying and retrieving content from the context.*

### Retrieval-Augmented Generation

- **RAG**: Lewis, P., et al. (2020). [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401). NeurIPS 2020.
  - *Commentary: Introduces RAG and trains the retriever and generator jointly. Most RAG systems today use off-the-shelf retrievers and models without joint training.*

- **Self-RAG**: Asai, A., et al. (2023). [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511). ICLR 2024.
  - *Commentary: Trains a model to decide when to retrieve and to evaluate both the retrieved content and its own output. An early example of model-controlled retrieval.*

- **CRAG**: Yan, S., et al. (2024). [Corrective Retrieval Augmented Generation](https://arxiv.org/abs/2401.15884).
  - *Commentary: Uses a retrieval evaluator to judge results as correct, incorrect, or ambiguous. If they are incorrect, the method discards them, rewrites the query, and searches the web. If they are ambiguous, it combines both sources.*

- **REPLUG**: Shi, W., et al. (2023). [REPLUG: Retrieval-Augmented Black-Box Language Models](https://arxiv.org/abs/2301.12652). NAACL 2024.
  - *Commentary: Treats the language model as a black box. Its parameters stay unchanged, and its output is used to tune the retriever.*

- **HyDE**: Gao, L., et al. (2022). [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496). ACL 2023.
  - *Commentary: Has a model write a hypothetical answer, then uses its embedding to retrieve real documents.*

- **NevIR**: Weller, O., et al. (2023). [NevIR: Negation in Neural Information Retrieval](https://arxiv.org/abs/2305.07614). EACL 2024.
  - *Commentary: Asks retrieval models to rank two documents that differ only by a negation; most models do no better than random ranking.*

### Long Contexts and Attention

- **Lost in the Middle**: Liu, N. F., et al. (2023). [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172). TACL 2024.
  - *Commentary: Finds that some models make poor use of information in the middle of a long input. The result does not carry over to every model, so test on your own task.*

- **Context Rot**: Hong, K., Troynikov, A., & Huber, J. (2025). [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://www.trychroma.com/research/context-rot). Chroma.
  - *Commentary: Tests 18 models and finds that performance becomes less reliable as input grows, even on simple tasks.*

- **RULER**: Hsieh, C.-P., et al. (2024). [RULER: What's the Real Context Size of Your Long-Context Language Models?](https://arxiv.org/abs/2404.06654). COLM 2024.
  - *Commentary: Shows that single-needle needle-in-a-haystack (NIAH) tests measure only basic retrieval and adds harder tasks involving multiple needles, aggregation, and tracing.*

- **Found in the Middle**: Hsieh, C.-Y., et al. (2024). [Found in the Middle: Calibrating Positional Attention Bias Improves Long Context Utilization](https://arxiv.org/abs/2406.16008). Findings of ACL 2024.
  - *Commentary: Attributes the lost-in-the-middle problem to positional attention bias and proposes a calibration method.*

- **Self-Route**: Li, Z., et al. (2024). [Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach](https://arxiv.org/abs/2407.16833). EMNLP 2024 Industry Track.
  - *Commentary: Answers from retrieved passages first and reads the full text only when the model finds them insufficient. Scores match long context at a much lower cost.*

### Knowledge Graphs and Graph RAG

- **GraphRAG**: Edge, D., et al. (2024). [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130).
  - *Commentary: Microsoft’s approach extracts a knowledge graph from documents, divides it into a hierarchy of communities, and generates summaries in advance to answer questions about an entire corpus.*

- **RAG vs. GraphRAG**: Han, H., et al. (2025). [RAG vs. GraphRAG: A Systematic Evaluation and Key Insights](https://arxiv.org/abs/2502.11371).
  - *Commentary: Compares the two approaches under the same preprocessing, retrieval, and generation settings and finds that they suit different tasks.*

- **GraphRAG-Bench**: Xiang, Z., et al. (2025). [When to use Graphs in RAG: A Comprehensive Analysis for Graph Retrieval-Augmented Generation](https://arxiv.org/abs/2506.05690).
  - *Commentary: Compares the accuracy and indexing cost of standard RAG and several Graph RAG systems across levels of question difficulty, which helps decide when a graph is worth building.*

### Agents and Memory

- **MemGPT**: Packer, C., et al. (2023). [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560).
  - *Commentary: Compares the context window to main memory and external storage to disk. The model moves information between them, which makes far more memory available than the window can hold.*

- **MemOS**: Li, Z., et al. (2025). [MemOS: A Memory OS for AI System](https://arxiv.org/abs/2507.03724).
  - *Commentary: Packages memory content and metadata in MemCubes and manages plaintext, activation, and parametric memories in a unified way. The system has interface, operation, and infrastructure layers.*

- **Generative Agents**: Park, J. S., et al. (2023). [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442). UIST 2023.
  - *Commentary: Builds agents with believable behavior from a memory stream, reflection, and planning. Memory retrieval combines scores for recency, importance, and relevance.*

- **Reflexion**: Shinn, N., et al. (2023). [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366). NeurIPS 2023.
  - *Commentary: The agent writes down why it failed, stores the note in memory, and uses it on the next attempt at the same task. Model parameters are not updated.*

- **ReAct**: Yao, S., et al. (2023). [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629). ICLR 2023.
  - *Commentary: Introduces a loop that alternates among thought, action, and observation. Most agents still use this basic structure.*

- **Agentic Reasoning**: Wei, T., et al. (2026). [A Survey of Agentic Reasoning for Large Language Models: Towards Recursively Self-Improving and Collective Agents](https://arxiv.org/abs/2601.12538). TMLR.
  - *Commentary: A survey organized into foundational agentic reasoning, self-evolving reasoning, and collective multi-agent reasoning. Further reading for Chapter 9.*

- **Memory Consolidation**: Zhang, D., et al. (2026). [Useful Memories Become Faulty When Continuously Updated by LLMs](https://arxiv.org/abs/2605.12978).
  - *Commentary: Finds that as a model keeps rewriting and consolidating experience, memory becomes more useful at first, then degrades, and can end up worse than no memory; original records should therefore be kept.*

- **OpenAI Dreaming**: OpenAI. (2026). [Dreaming: Better memory for a more helpful ChatGPT](https://openai.com/index/chatgpt-memory-dreaming/).
  - *Commentary: Describes how ChatGPT’s memory moved from explicitly saved memories to automatic background synthesis. It sets three evaluation goals: carrying context forward, following preferences, and staying current over time. Corresponds to the “dreaming” mechanism in Chapter 9.*

- **Chain-of-Agents**: Zhang, Y., et al. (2024). [Chain of Agents: Large Language Models Collaborating on Long-Context Tasks](https://arxiv.org/abs/2406.02818). NeurIPS 2024.
  - *Commentary: Worker agents read a long text segment by segment and pass evidence along; a manager agent then writes the answer.*

- **MAST**: Cemri, M., et al. (2025). [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657). NeurIPS 2025.
  - *Commentary: Derives 14 failure modes from 150 execution traces, grouped into system design issues, inter-agent misalignment, and task verification.*

### Reasoning, Tools, and Instructions

- **Chain of Thought**: Wei, J., et al. (2022). [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903). NeurIPS 2022.
  - *Commentary: Shows that including intermediate reasoning steps in examples improves large models on arithmetic, commonsense, and symbolic reasoning tasks.*

- **Toolformer**: Schick, T., et al. (2023). [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761). NeurIPS 2023.
  - *Commentary: Trains a model on data it annotated itself to call external tools such as calculators and search engines.*

- **Instruction Hierarchy**: Wallace, E., et al. (2024). [The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions](https://arxiv.org/abs/2404.13208).
  - *Commentary: Defines which instructions take priority when sources conflict and trains models to ignore lower-privileged ones, reducing prompt injection.*

### Context Compression and Caching

- **ICAE**: Ge, T., et al. (2023). [In-context Autoencoder for Context Compression in a Large Language Model](https://arxiv.org/abs/2307.06945). ICLR 2024.
  - *Commentary: Compresses long text into a small number of memory slot vectors that the model reads directly.*

- **LongLLMLingua**: Jiang, H., et al. (2023). [LongLLMLingua: Accelerating and Enhancing LLMs in Long Context Scenarios via Prompt Compression](https://arxiv.org/abs/2310.06839). ACL 2024.
  - *Commentary: Keeps content relevant to the question and reorders documents; compressing the prompt this way can also improve results on long-context tasks.*

- **SGLang**: Zheng, L., et al. (2023). [SGLang: Efficient Execution of Structured Language Model Programs](https://arxiv.org/abs/2312.07104). NeurIPS 2024.
  - *Commentary: Introduces RadixAttention, which reuses KV caches across requests that share a prefix.*

- **Sentinel**: Zhang, Y., et al. (2025). [Sentinel: Decoding Context Utilization via Attention Probing for Efficient LLM Context Compression](https://arxiv.org/abs/2505.23277).
  - *Commentary: Uses a small model's attention to judge which sentences matter to the question and keeps only the high-scoring ones.*

- **ConPACT**: Wang, Z., et al. (2026). [Lost in Context Compaction: When LLM Systems Drop Side Constraints](https://arxiv.org/abs/2608.11242).
  - *Commentary: Measures how well user constraints are retained and followed after compaction, and proposes extracting them separately and appending them afterward.*

- **Compaction and benchmarks**: Salle, J., et al. (2026). [Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/abs/2610.31778).
  - *Commentary: Compares compaction strategies for coding agents and finds that summaries can lose constraints even when task scores barely change.*

### Multimodal Security

- **FigStep**: Gong, Y., et al. (2023). [FigStep: Jailbreaking Large Vision-Language Models via Typographic Visual Prompts](https://arxiv.org/abs/2311.05608). AAAI 2025.
  - *Commentary: Typesets prohibited requests as images to get past safety training that covers only text.*

- **Image Hijacks**: Bailey, L., et al. (2023). [Image Hijacks: Adversarial Images can Control Generative Models at Runtime](https://arxiv.org/abs/2309.00236). ICML 2024.
  - *Commentary: Shows that small pixel changes can control the output of a vision-language model.*

## Technical Reports and Benchmarks

- **LongBench**: Bai, Y., et al. (2023). [LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding](https://arxiv.org/abs/2308.14508). ACL 2024.
  - *Commentary: A bilingual Chinese and English long-text benchmark with 21 datasets across 6 task categories.*

- **Ragas**: Es, S., et al. (2023). [Ragas: Automated Evaluation of Retrieval Augmented Generation](https://arxiv.org/abs/2309.15217). EACL 2024 (System Demonstrations).
  - *Commentary: Evaluates RAG without reference answers and introduces three metrics: faithfulness, answer relevance, and context relevance.*

- **MTEB**: Muennighoff, N., et al. (2023). [MTEB: Massive Text Embedding Benchmark](https://arxiv.org/abs/2210.07316). EACL 2023.
  - *Commentary: An embedding model benchmark. The version in the paper covers 8 task categories and 58 datasets, and later versions have added more.*

- **ColBERT**: Khattab, O., & Zaharia, M. (2020). [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT](https://arxiv.org/abs/2004.12832). SIGIR 2020.
  - *Commentary: Stores a vector for each token and matches them at query time (late interaction), combining much of a cross-encoder’s accuracy with the speed of a bi-encoder.*

- **Late Chunking**: Günther, M., et al. (2024). [Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models](https://arxiv.org/abs/2409.04701).
  - *Commentary: Encodes a whole document with a long-context embedding model, then pools by chunk, which reduces the context lost when documents are split first.*

- **MedAlign**: Fleming, S. L., et al. (2023). [MedAlign: A Clinician-Generated Dataset for Instruction Following with Electronic Medical Records](https://arxiv.org/abs/2308.14089). AAAI 2024.
  - *Commentary: 983 medical record instructions written by 15 clinicians, used in the healthcare case in Chapter 13.*

- **FinanceBench**: Islam, P., et al. (2023). [FinanceBench: A New Benchmark for Financial Question Answering](https://arxiv.org/abs/2311.11944).
  - *Commentary: An open-book benchmark on public company filings, with answers and evidence excerpts.*

- **CUAD**: Hendrycks, D., et al. (2021). [CUAD: An Expert-Annotated NLP Dataset for Legal Contract Review](https://arxiv.org/abs/2103.06268). NeurIPS 2021.
  - *Commentary: A set of 510 contracts annotated by legal experts across 41 clause categories.*

- **Legal RAG Hallucinations**: Magesh, V., et al. (2025). [Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools](https://arxiv.org/abs/2405.20362). Journal of Empirical Legal Studies, 22(2).
  - *Commentary: A preregistered evaluation of commercial legal research tools showing that retrieval does not eliminate hallucinations.*

- **Generative AI and Learning**: Bastani, H., et al. (2025). [Generative AI without guardrails can harm learning: Evidence from high school mathematics](https://doi.org/10.1073/pnas.2422633122). PNAS, 122.
  - *Commentary: Compares a standard chat interface with a guarded tutor and separates practice grades from unassisted exam results.*

- **Learning Styles**: Pashler, H., et al. (2008). [Learning Styles: Concepts and Evidence](https://doi.org/10.1111/j.1539-6053.2009.01038.x). Psychological Science in the Public Interest, 9.
  - *Commentary: This review finds no adequate evidence for matching instruction to learning styles.*

## Policy and Governance

- **Beijing’s Measures for Agent-Led Development**: Beijing Municipal Commission of Development and Reform and three other agencies. (2026). [Measures to Accelerate Agent-Led Development in Beijing](https://www.beijing.gov.cn/zhengce/zhengcefagui/202607/t20260723_4781085.html). Jing Fa Gai [2026] No. 1185.
  - *Commentary: In Chinese. Article 2 supports innovators in practicing harness engineering and lists “context engineering optimization” as one of its focus areas.*
