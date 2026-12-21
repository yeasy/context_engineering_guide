# Appendix D: References

This appendix lists the academic papers and key technical reports cited in the book for further reading.

## Academic Papers

### Foundational Architectures

- **Attention Is All You Need**: Vaswani, A., et al. (2017). [Attention Is All You Need](https://arxiv.org/abs/1706.03762). NIPS.
  - *Commentary: The paper that introduced the Transformer architecture. Essential reading for understanding self-attention.*

### Retrieval-Augmented Generation

- **RAG**: Lewis, P., et al. (2020). [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401). NeurIPS.
  - *Commentary: Introduced RAG and proposed training the retriever and generator jointly from end to end.*

- **Self-RAG**: Asai, A., et al. (2023). [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511). ICLR 2024.
  - *Commentary: Lets the model decide when to retrieve information and reflect on and evaluate its own output. This work helped lay the foundation for agentic RAG.*

- **CRAG**: Yan, S., et al. (2024). [Corrective Retrieval Augmented Generation](https://arxiv.org/abs/2401.15884).
  - *Commentary: Introduces a retrieval evaluator and a correction mechanism that triggers query rewriting or web searches when retrieval results are unreliable, making RAG more robust.*

- **REPLUG**: Shi, W., et al. (2023). [REPLUG: Retrieval-Augmented Black-Box Language Models](https://arxiv.org/abs/2301.12652).
  - *Commentary: Explores how to optimize a retriever as a plug-in for a black-box model.*

### Long Contexts and Attention

- **Lost in the Middle**: Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2023). [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172). arXiv preprint arXiv:2307.03172.
  - *Commentary: Reveals positional bias in some models when processing long contexts. Modern systems still require task-level evaluations to determine whether the finding applies to a given model.*

- **RULER**: Hsieh, C. P., et al. (2024). [RULER: What's the Real Context Size of Your Long-Context Language Models?](https://arxiv.org/abs/2404.06654).
  - *Commentary: Shows that single-needle needle-in-a-haystack (NIAH) tests cover only basic long-context retrieval. Extends the evaluation to harder tasks involving multiple needles, aggregation, and tracing.*

- **Found in the Middle**: Hsieh, C.-Y., et al. (2024). [Found in the Middle: Calibrating Positional Attention Bias Improves Long Context Utilization](https://research.google/pubs/found-in-the-middle-calibrating-positional-attention-bias-improves-long-context-utilization/).
  - *Commentary: Examines how positional attention bias contributes to inconsistent use of information in the middle of long contexts and shows how to mitigate the problem.*

### Knowledge Graphs and Graph RAG

- **Graph RAG**: Edge, D., et al. (2024). [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130).
  - *Commentary: Microsoft’s Graph RAG approach builds a knowledge graph with a hierarchy of communities to support summarization and question answering across an entire corpus. It addresses limitations of traditional RAG on global queries.*

### Agents and Memory

- **MemGPT**: Packer, C., et al. (2023). [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560).
  - *Commentary: Draws an analogy to operating systems, treating the context window as “main memory” and external storage as “disk.” Uses virtual context management to provide unbounded conversational memory.*

- **MemOS**: Li, Z., et al. (2025). [MemOS: A Memory OS for AI System](https://arxiv.org/abs/2507.03724).
  - *Commentary: Uses the MemCube as the basic unit for encapsulating memory content and metadata. Provides a unified way to represent, schedule, and evolve three types of memory—plaintext, activation, and parametric—across a three-layer architecture comprising the interface, operations, and infrastructure layers.*

- **Generative Agents**: Park, J. S., et al. (2023). [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442). UIST 2023.
  - *Commentary: Stanford researchers show how reflection and memory retrieval can produce agents with believable behavior.*

- **Reflexion**: Shinn, N., et al. (2023). [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366). NeurIPS 2023.
  - *Commentary: Enables agents to learn through verbal self-reflection. Agents store lessons from failures in long-term memory to improve their success rates on subsequent tasks.*

- **ReAct**: Yao, S., et al. (2023). [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629). ICLR 2023.
  - *Commentary: Introduces the “thought–action–observation” loop, a core pattern in modern agent architectures.*

- **Agentic Reasoning**: Wei, T., et al. (2026). [Agentic Reasoning for Large Language Models](https://arxiv.org/abs/2601.12538). arXiv preprint arXiv:2601.12538. DOI: 10.48550/arXiv.2601.12538.
  - *Commentary: Systematically reviews a three-level framework covering foundational agentic reasoning, self-evolving reasoning, and collective multi-agent reasoning. Provides theoretical background for Chapter 9’s discussion of advanced context management for agents.*

- **OpenAI Dreaming**: OpenAI. (2026). [Dreaming: Better memory for a more helpful ChatGPT](https://openai.com/index/chatgpt-memory-dreaming/).
  - *Commentary: Describes how ChatGPT’s memory evolved from explicitly written “saved memories” to automatic background synthesis. Proposes three goals for evaluating memory—carrying context forward, following preferences, and staying current over time—and provides a real-world product example of the “dreaming” mechanism discussed in Chapter 9.*

### Tool Use

- **Toolformer**: Schick, T., et al. (2023). [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761).
  - *Commentary: Shows how language models can teach themselves to call external tools such as calculators and search engines. A key reference for understanding how tool calls work.*

## Technical Reports and Benchmarks

- **LongBench**: Bai, Y., et al. (2023). [LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding](https://arxiv.org/abs/2308.14508).
  - *Commentary: A benchmark designed specifically to evaluate long-context capabilities.*

- **RAGAS**: Es, S., et al. (2023). [RAGAS: Automated Evaluation of Retrieval Augmented Generation](https://arxiv.org/abs/2309.15217).
  - *Commentary: A framework for automated evaluation of RAG systems. Introduces core metrics such as faithfulness, answer relevance, and context precision.*

- **MTEB**: Muennighoff, N., et al. (2023). [MTEB: Massive Text Embedding Benchmark](https://arxiv.org/abs/2210.07316). EACL 2023.
  - *Commentary: A large-scale text embedding benchmark covering 8 task categories and 58 datasets. Its leaderboard is an authoritative resource for selecting embedding models.*

- **ColBERT**: Khattab, O., & Zaharia, M. (2020). [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT](https://arxiv.org/abs/2004.12832).
  - *Commentary: A leading example of late-interaction retrieval. Improves retrieval quality through fine-grained interactions between queries and documents.*

- **Late Chunking**: Günther, M., Mohr, I., Williams, D. J., Wang, B., & Xiao, H. (2024). [Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models](https://arxiv.org/abs/2409.04701).
  - *Commentary: Encodes a document with a long-context embedding model before pooling token representations for each chunk. This reduces the context loss that occurs when documents are split before encoding.*

- **MedAlign**: Fleming, S. L., et al. (2023). [MedAlign: A Clinician-Generated Dataset for Instruction Following with Electronic Medical Records](https://arxiv.org/abs/2308.14089).
  - *Commentary: An evaluation of medical record instructions written and reviewed by clinicians. Supports the healthcare case in Chapter 13.*

- **FinanceBench**: Islam, P., et al. (2023). [FinanceBench: A New Benchmark for Financial Question Answering](https://arxiv.org/abs/2311.11944).
  - *Commentary: An open-book benchmark on public company filings, with answers and evidence excerpts.*

- **CUAD**: Hendrycks, D., et al. (2021). [CUAD: An Expert-Annotated NLP Dataset for Legal Contract Review](https://arxiv.org/abs/2103.06268).
  - *Commentary: A set of 510 contracts annotated by legal experts across 41 clause categories.*

- **Legal RAG Hallucinations**: Magesh, V., et al. (2024). [Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools](https://arxiv.org/abs/2405.20362).
  - *Commentary: A preregistered evaluation of commercial legal research tools showing that retrieval does not eliminate hallucinations.*

- **Generative AI and Learning**: Bastani, H., et al. (2025). [Generative AI without guardrails can harm learning: Evidence from high school mathematics](https://doi.org/10.1073/pnas.2422633122). PNAS.
  - *Commentary: Compares a standard chat interface with a guarded tutor and separates practice grades from unassisted exam results.*

- **Learning Styles**: Pashler, H., et al. (2008). [Learning Styles: Concepts and Evidence](https://doi.org/10.1111/j.1539-6053.2009.01038.x). Psychological Science in the Public Interest.
  - *Commentary: This review finds no adequate evidence for matching instruction to learning styles.*

## Policy and Governance

- **Beijing’s Measures for Agent-Led Development**: Beijing Municipal Commission of Development and Reform and three other agencies. (2026). [Measures to Accelerate Agent-Led Development in Beijing](https://www.beijing.gov.cn/zhengce/zhengcefagui/202607/t20260723_4781085.html). Jing Fa Gai [2026] No. 1185.
  - *Commentary: Article 2 identifies “context engineering optimization” as a priority for strengthening the shared foundations of agents and implementing harness-layer engineering (called “harness engineering” in this book). It provides direct evidence that local development policy explicitly recognizes context engineering.*
