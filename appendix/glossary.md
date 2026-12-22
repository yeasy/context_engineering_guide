# 附录 A：术语表

本附录收录正文使用的核心术语，按英文字母排序。

## 术语列表

### A

**Agentic RAG（自主检索增强生成）**
由智能体自主决定何时检索、检索什么、检索几次的 RAG 模式，见 [10.1](../10_advanced/10.1_agentic_rag.md)。

**ANN（近似最近邻）**
Approximate Nearest Neighbor，向量搜索中的一类算法，以少量召回率损失换取远快于逐一比较的检索速度。

### B

**BM25**
一种关键词检索算法，根据查询词在文档中出现的次数、词的稀有程度和文档长度计算相关性得分，常与语义检索结合，见 [5.5](../05_select/5.5_hybrid_search.md)。

### C

**Chain of Thought（CoT，思维链）**
一种提示策略，引导模型在给出最终答案前生成推理步骤。

**Checkpoint（检查点）**
任务执行中保存的状态，中断后可以从这里继续，不必从头开始，见 [6.4](../06_compress/6.4_window_optimization.md) 和 [9.2](../09_agents/9.2_single_agent.md)。

**Chunking（分块）**
将长文档切分为适合检索的片段。

**Compaction（压缩）**
在上下文接近窗口上限时，将已有内容摘要，再以摘要开始新的上下文窗口。它是[第六章](../06_compress/README.md)压缩（Compress）策略中的一种具体机制，正文写作“压缩（Compaction）”以示区分。

**Context Engineering（上下文工程）**
设计、组织、优化和管理大语言模型所需信息环境的工程学科。

**Context Isolation（上下文隔离）**
让不同任务或智能体使用各自的上下文，彼此只传递必要的信息，以减少干扰并分别控制权限，见 [7.4](../07_isolate/7.4_task_isolation.md)。

**Context Rot（上下文腐烂）**
随着上下文窗口中 Token 数量增加，模型提取和回忆关键信息的稳定性下降的现象。这一说法因 Chroma 2025 年的[技术报告](https://www.trychroma.com/research/context-rot)而广为使用，见 [3.1](../03_framework/3.1_design_principles.md)。

**Context Window（上下文窗口）**
大语言模型一次能处理的最大 Token 序列长度。

**Cross-Encoder（交叉编码器）**
把查询和文档一起输入模型、直接输出相关性得分的重排序模型。

### E

**Embedding（嵌入）**
将文本等内容转换为数值向量，使语义相近的内容在向量空间中距离相近；也指得到的向量本身。

**Episodic Memory（情景记忆）**
存储具体事件和经历的记忆类型。

### F

**Few-shot Learning（少样本学习）**
在提示词中提供少量示例，引导模型完成特定任务，不更新模型参数。

**Fine-tuning（微调）**
在预训练模型基础上，用特定任务或领域的数据继续训练，更新模型参数。

**Function Calling（函数调用）**
模型生成结构化函数调用请求的能力，用于与外部工具交互。

### G

**Graph RAG（图检索增强生成）**
利用知识图谱中的实体、关系和社区摘要进行检索的 RAG 变体，见 [10.2](../10_advanced/10.2_graph_rag.md)。

**Grounding（接地）**
让模型的回答以指定的事实来源为依据，并能追溯到该来源，以减少幻觉。

### H

**Hallucination（幻觉）**
模型生成与事实不符或缺乏依据的内容的现象。

**Harness Engineering（Harness 工程）**
构建模型之外的运行环境，包括编排工具与权限、管理上下文、根据反馈纠正错误和执行安全约束。上下文工程负责其中的上下文管理，见 [1.1](../01_overview/1.1_definition.md)。

**HNSW**
Hierarchical Navigable Small World，分层可导航小世界图，一种高效的近似最近邻（ANN）向量索引算法。

**Hybrid Search（混合检索）**
结合语义检索与关键词检索，再融合两路结果的检索方法。

**HyDE（假设文档嵌入）**
Hypothetical Document Embeddings，一种先用 LLM 生成假设答案再用其嵌入向量检索的技术。

### I

**ICAE（上下文自动编码器）**
In-context Autoencoder，将长文本压缩为少量向量（论文称记忆槽），再直接输入模型的技术。

**IVF（倒排文件索引）**
Inverted File Index，一种基于聚类的近似最近邻索引方法，常与 PQ 组合为 IVF-PQ。

### K

**KV Cache**
键值缓存，保存已处理 Token 在注意力计算中的键向量和值向量，避免重复计算。

### L

**LLM（大语言模型）**
Large Language Model，在海量文本上预训练的大规模语言模型，多数基于 Transformer 架构。

**Lost in the Middle（中段迷失）**
部分模型处理长上下文时，对输入中间位置的信息利用不足的现象。

### M

**MCP（Model Context Protocol）**
模型上下文协议，规范 AI 应用与外部工具、资源和提示模板之间交互的开放标准。由 Anthropic 于 2024 年 11 月发布，2025 年 12 月移交 Linux 基金会旗下的 Agentic AI Foundation。

**Memory Architecture（记忆架构）**
AI 系统中记忆的分层组织方式，规定各类信息的存放位置、读写时机和生命周期，见 [4.2](../04_write/4.2_memory_architecture.md)。

**MemOS（记忆操作系统）**
把记忆的存储、调度和治理封装为统一服务的系统。其论文采用接口层、操作层、基础设施层三层架构；本书 [4.2.4](../04_write/4.2_memory_architecture.md) 为便于讲解拆分为五层。

**MMR（最大边际相关性）**
Maximal Marginal Relevance，一种兼顾相关性与多样性的结果选择方法，用于减少检索结果中的重复内容。

**MTEB（大规模文本嵌入基准）**
Massive Text Embedding Benchmark，评测与对比嵌入模型的公开基准，附排行榜。

### N

**Needle in a Haystack（NIAH，大海捞针）**
一种长上下文测试方法，把关键事实放入大量无关文本，检查模型能否找到它。

### P

**PQ（乘积量化）**
Product Quantization，一种有损的向量压缩方法，用于减少内存占用并加速近似距离计算。

**Prompt Caching（提示词缓存）**
缓存提示词中固定前缀（如系统提示词、工具定义）的计算结果，供后续请求复用，以降低延迟和成本。节省比例取决于平台价格、缓存有效期、命中率和请求结构。

**Prompt Engineering（提示词工程）**
设计和优化输入给模型的文本指令，本书视其为上下文工程的一部分。

**Prompt Injection（提示词注入）**
利用用户输入、网页或文档中夹带的指令改变模型行为的攻击，见 [12.4](../12_production/12.4_security.md)。

### R

**RAG（检索增强生成）**
Retrieval-Augmented Generation，先从外部知识库检索相关内容，再交给模型据此生成回答，见 [5.1](../05_select/5.1_rag_principles.md)。

**[ReAct](../09_agents/9.1_agent_architecture.md)**
Reasoning + Acting，推理、行动与观察交替进行的智能体运行模式。

**Reranking（重排序）**
用更精细的模型对初步检索结果重新排序，把最相关的内容排到前面。

**RRF（倒数排名融合）**
Reciprocal Rank Fusion，按各路检索结果的名次倒数求和，得到统一排序的融合算法。

**RULER（长上下文评测基准）**
NVIDIA 研究者提出的长上下文合成基准，在单针查找之外增加多针检索、多跳追踪、聚合和问答等任务。

### S

**Semantic Memory（语义记忆）**
存储抽象事实和概念的记忆类型。

**Semantic Search（语义搜索）**
基于语义相似度而非关键词匹配的信息检索方法。

**SLO（服务等级目标）**
Service Level Objective，为服务指标设定的目标值，如“P95 延迟低于 5 秒”，常用于触发告警和发布门禁。

**SSM（状态空间模型）**
State Space Model，用递推状态方程处理序列的神经网络架构，以固定维度的隐状态概括历史，计算量随序列长度线性增长。代表模型有 S4、Mamba；RWKV 属线性 RNN，复杂度特性相近，但不是状态空间模型。见 [2.5](../02_llm_basics/2.5_ssm_vs_transformer.md)。

**Subagent（子智能体）**
由主智能体委派、在独立上下文中完成子任务的智能体，通常只返回结论，见 [9.3](../09_agents/9.3_multi_agent.md)。

**System Prompt（系统提示词）**
由应用开发者设定、规定模型角色、行为边界和输出要求的指令。

### T

**Token**
大语言模型处理文本的基本单位，可能是一个词、词的一部分或一个字符。

**Tokenizer（分词器）**
将文本转换为 Token 序列的组件。

**Transformer**
基于自注意力机制的神经网络架构，多数大语言模型以它为基础。

**TTFT（首 Token 延迟）**
Time to First Token，从发出请求到收到首个输出 Token 的时间，不含后续生成时间，用于衡量流式输出的响应速度。

### V

**Vector Database（向量数据库）**
为存储和检索高维向量而优化的数据库系统。

### W

**Working Memory（工作记忆）**
保存当前任务即时信息的短期记忆，对应上下文窗口。
