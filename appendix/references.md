# 附录 D：参考文献

本附录列出与正文主题直接相关的主要论文、技术报告和政策文件。其他来源以链接形式附在正文相应位置。

## 学术论文

### 基础架构

- **Attention Is All You Need**: Vaswani, A., et al. (2017). [Attention Is All You Need](https://arxiv.org/abs/1706.03762). NeurIPS 2017.
  - *解读：提出 Transformer 架构，以自注意力机制取代循环结构。*

- **Mamba**: Gu, A., & Dao, T. (2023). [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752). COLM 2024.
  - *解读：让状态空间模型的部分参数随输入变化，由模型逐个 Token 选择保留或遗忘信息，计算量随长度线性增长。*

- **Repeat After Me**: Jelassi, S., et al. (2024). [Repeat After Me: Transformers are Better than State Space Models at Copying](https://arxiv.org/abs/2402.01032). ICML 2024.
  - *解读：从理论上证明固定大小的隐状态限制了状态空间模型复制字符串的能力；实验中，它们复制和检索上下文内容都不如 Transformer。*

### 检索增强生成

- **RAG**: Lewis, P., et al. (2020). [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401). NeurIPS 2020.
  - *解读：提出 RAG，把检索器与生成器联合训练。如今多数 RAG 系统直接使用现成的检索器和模型，不再联合训练。*

- **Self-RAG**: Asai, A., et al. (2023). [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511). ICLR 2024.
  - *解读：训练模型自行决定何时检索，并评估检索内容和生成结果，是由模型控制检索的早期代表。*

- **CRAG**: Yan, S., et al. (2024). [Corrective Retrieval Augmented Generation](https://arxiv.org/abs/2401.15884).
  - *解读：用检索评估器把结果判为正确、错误或不确定。判为错误时，丢弃检索结果，改写查询后搜索网页；不确定时，两种来源结合使用。*

- **REPLUG**: Shi, W., et al. (2023). [REPLUG: Retrieval-Augmented Black-Box Language Models](https://arxiv.org/abs/2301.12652). NAACL 2024.
  - *解读：把语言模型当作黑盒，不改动其参数，只根据它的输出来调整检索器。*

- **HyDE**: Gao, L., et al. (2022). [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496). ACL 2023.
  - *解读：先让模型写一段假设的答案，再用它的嵌入向量检索真实文档。*

- **NevIR**: Weller, O., et al. (2023). [NevIR: Negation in Neural Information Retrieval](https://arxiv.org/abs/2305.07614). EACL 2024.
  - *解读：让检索模型比较两篇只差一处否定的文档，多数模型的结果不优于随机排序。*

### 长上下文与注意力

- **Lost in the Middle**: Liu, N. F., et al. (2023). [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172). TACL 2024.
  - *解读：发现部分模型对长输入中间位置的信息利用较差。结论不能直接套用到所有模型，应在自己的任务上测试。*

- **Context Rot**: Hong, K., Troynikov, A., & Huber, J. (2025). [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://www.trychroma.com/research/context-rot). Chroma.
  - *解读：测试 18 个模型，发现输入变长后，即使任务很简单，表现也会变得不稳定。*

- **RULER**: Hsieh, C.-P., et al. (2024). [RULER: What's the Real Context Size of Your Long-Context Language Models?](https://arxiv.org/abs/2404.06654). COLM 2024.
  - *解读：指出单针 NIAH 只能检验较浅的检索能力，并加入多针、聚合和追踪等更难的任务。*

- **Found in the Middle**: Hsieh, C.-Y., et al. (2024). [Found in the Middle: Calibrating Positional Attention Bias Improves Long Context Utilization](https://arxiv.org/abs/2406.16008). Findings of ACL 2024.
  - *解读：把中段迷失归因于注意力的位置偏置，并提出校准方法。*

- **Self-Route**: Li, Z., et al. (2024). [Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach](https://arxiv.org/abs/2407.16833). EMNLP 2024 Industry Track.
  - *解读：先用检索片段作答，模型认为不足时再读全文，得分与长上下文相当，费用明显降低。*

### 知识图谱与 Graph RAG

- **GraphRAG**: Edge, D., et al. (2024). [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130).
  - *解读：微软提出的方法，从文档中抽取知识图谱，划分层级社区并预先生成摘要，用于回答涉及整个语料库的问题。*

- **RAG vs. GraphRAG**: Han, H., et al. (2025). [RAG vs. GraphRAG: A Systematic Evaluation and Key Insights](https://arxiv.org/abs/2502.11371).
  - *解读：在相同的预处理、检索和生成设置下比较两类方法，结果表明二者适合不同的任务。*

- **GraphRAG-Bench**: Xiang, Z., et al. (2025). [When to use Graphs in RAG: A Comprehensive Analysis for Graph Retrieval-Augmented Generation](https://arxiv.org/abs/2506.05690).
  - *解读：按问题难度比较普通 RAG 与多种 Graph RAG 的准确率和建图开销，用于判断何时值得建图。*

### 智能体与记忆

- **MemGPT**: Packer, C., et al. (2023). [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560).
  - *解读：把上下文窗口比作内存，把外部存储比作磁盘，由模型在两者之间调度信息，使可用的记忆远大于窗口。*

- **MemOS**: Li, Z., et al. (2025). [MemOS: A Memory OS for AI System](https://arxiv.org/abs/2507.03724).
  - *解读：以 MemCube（记忆立方体）封装记忆内容与元数据，统一管理明文、激活、参数三类记忆，系统分为接口层、操作层和基础设施层。*

- **Generative Agents**: Park, J. S., et al. (2023). [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442). UIST 2023.
  - *解读：用记忆流、反思和计划构建行为可信的智能体，检索记忆时综合时近性、重要性和相关性打分。*

- **Reflexion**: Shinn, N., et al. (2023). [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366). NeurIPS 2023.
  - *解读：智能体用文字总结失败原因并写入记忆，在下一次尝试同一任务时使用，不更新模型参数。*

- **ReAct**: Yao, S., et al. (2023). [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629). ICLR 2023.
  - *解读：提出思考、行动、观察交替进行的循环，至今仍是多数智能体的基本结构。*

- **Agentic Reasoning**: Wei, T., et al. (2026). [A Survey of Agentic Reasoning for Large Language Models: Towards Recursively Self-Improving and Collective Agents](https://arxiv.org/abs/2601.12538). TMLR.
  - *解读：综述，按基础智能体推理、自我进化推理和集体多智能体推理三个层次梳理研究，可作为第九章的延伸阅读。*

- **Memory Consolidation**: Zhang, D., et al. (2026). [Useful Memories Become Faulty When Continuously Updated by LLMs](https://arxiv.org/abs/2605.12978).
  - *解读：模型反复改写和归纳经历时，记忆的效用先升后降，甚至不如不用记忆，因此应保留原始记录。*

- **OpenAI Dreaming**: OpenAI. (2026). [Dreaming: Better memory for a more helpful ChatGPT](https://openai.com/index/chatgpt-memory-dreaming/).
  - *解读：介绍 ChatGPT 的记忆如何从显式保存变为后台自动综合，并给出三条评测目标：延续上下文、遵循偏好、随时间保持时效。对应第九章的“做梦”机制。*

- **Chain-of-Agents**: Zhang, Y., et al. (2024). [Chain of Agents: Large Language Models Collaborating on Long-Context Tasks](https://arxiv.org/abs/2406.02818). NeurIPS 2024.
  - *解读：多个工人智能体依次阅读长文本的各段并传递证据，再由经理智能体汇总。*

- **MAST**: Cemri, M., et al. (2025). [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657). NeurIPS 2025.
  - *解读：从 150 条执行轨迹中归纳出 14 种失败模式，分为系统设计、智能体之间不一致和任务验证三类。*

### 推理、工具与指令

- **Chain of Thought**: Wei, J., et al. (2022). [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903). NeurIPS 2022.
  - *解读：在示例中写出中间推理步骤，可提高大模型在算术、常识和符号推理任务上的表现。*

- **Toolformer**: Schick, T., et al. (2023). [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761). NeurIPS 2023.
  - *解读：用模型自行标注的数据训练它调用计算器、搜索引擎等外部工具。*

- **Instruction Hierarchy**: Wallace, E., et al. (2024). [The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions](https://arxiv.org/abs/2404.13208).
  - *解读：规定不同来源的指令发生冲突时的优先级，并训练模型忽略低权限指令，以减少提示词注入。*

### 上下文压缩与缓存

- **ICAE**: Ge, T., et al. (2023). [In-context Autoencoder for Context Compression in a Large Language Model](https://arxiv.org/abs/2307.06945). ICLR 2024.
  - *解读：把长文本压缩为少量记忆槽向量，由模型直接读取。*

- **LongLLMLingua**: Jiang, H., et al. (2023). [LongLLMLingua: Accelerating and Enhancing LLMs in Long Context Scenarios via Prompt Compression](https://arxiv.org/abs/2310.06839). ACL 2024.
  - *解读：按问题保留相关内容并调整文档位置，压缩提示词的同时可以提高长上下文任务的表现。*

- **SGLang**: Zheng, L., et al. (2023). [SGLang: Efficient Execution of Structured Language Model Programs](https://arxiv.org/abs/2312.07104). NeurIPS 2024.
  - *解读：提出 RadixAttention，在多个请求之间复用相同前缀的 KV 缓存。*

- **Sentinel**: Zhang, Y., et al. (2025). [Sentinel: Decoding Context Utilization via Attention Probing for Efficient LLM Context Compression](https://arxiv.org/abs/2505.23277).
  - *解读：用小模型的注意力判断哪些句子与问题有关，只保留得分高的句子。*

- **ConPACT**: Wang, Z., et al. (2026). [Lost in Context Compaction: When LLM Systems Drop Side Constraints](https://arxiv.org/abs/2608.11242).
  - *解读：评测压缩后用户约束的保留和遵守情况，并提出把约束单独提取、压缩后再附上。*

- **压缩与基准测试**: Salle, J., et al. (2026). [Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/abs/2610.31778).
  - *解读：比较编码智能体的压缩策略，发现任务得分变化不大时，约束仍可能在摘要中丢失。*

### 多模态安全

- **FigStep**: Gong, Y., et al. (2023). [FigStep: Jailbreaking Large Vision-Language Models via Typographic Visual Prompts](https://arxiv.org/abs/2311.05608). AAAI 2025.
  - *解读：把违禁请求排版成图片，绕过只针对文本的安全训练。*

- **Image Hijacks**: Bailey, L., et al. (2023). [Image Hijacks: Adversarial Images can Control Generative Models at Runtime](https://arxiv.org/abs/2309.00236). ICML 2024.
  - *解读：对图片像素作微小改动，即可控制视觉语言模型的输出。*

## 技术报告与基准测试

- **LongBench**: Bai, Y., et al. (2023). [LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding](https://arxiv.org/abs/2308.14508). ACL 2024.
  - *解读：中英双语长文本评测，包括 6 类任务、21 个数据集。*

- **Ragas**: Es, S., et al. (2023). [Ragas: Automated Evaluation of Retrieval Augmented Generation](https://arxiv.org/abs/2309.15217). EACL 2024（系统演示）.
  - *解读：无需参考答案的 RAG 评估方法，提出忠实度、答案相关性和上下文相关性三项指标。*

- **MTEB**: Muennighoff, N., et al. (2023). [MTEB: Massive Text Embedding Benchmark](https://arxiv.org/abs/2210.07316). EACL 2023.
  - *解读：嵌入模型评测基准，论文版本包括 8 类任务、58 个数据集，后续版本持续扩充。*

- **ColBERT**: Khattab, O., & Zaharia, M. (2020). [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT](https://arxiv.org/abs/2004.12832). SIGIR 2020.
  - *解读：为每个 Token 保存向量，检索时再逐一匹配（late interaction），兼顾交叉编码器的精度和双编码器的速度。*

- **Late Chunking**: Günther, M., et al. (2024). [Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models](https://arxiv.org/abs/2409.04701).
  - *解读：先用长上下文嵌入模型编码整篇文档，再按片段池化，减少先分块造成的上下文丢失。*

- **MedAlign**: Fleming, S. L., et al. (2023). [MedAlign: A Clinician-Generated Dataset for Instruction Following with Electronic Medical Records](https://arxiv.org/abs/2308.14089). AAAI 2024.
  - *解读：15 名临床医生编写的 983 条病历指令，用于第十三章的医疗案例。*

- **FinanceBench**: Islam, P., et al. (2023). [FinanceBench: A New Benchmark for Financial Question Answering](https://arxiv.org/abs/2311.11944).
  - *解读：针对上市公司披露文件的开卷问答评测，附答案和证据原文。*

- **CUAD**: Hendrycks, D., et al. (2021). [CUAD: An Expert-Annotated NLP Dataset for Legal Contract Review](https://arxiv.org/abs/2103.06268). NeurIPS 2021.
  - *解读：法律专家标注的 510 份合同，覆盖 41 类条款。*

- **Legal RAG Hallucinations**: Magesh, V., et al. (2025). [Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools](https://arxiv.org/abs/2405.20362). Journal of Empirical Legal Studies, 22(2).
  - *解读：对商用法律检索工具的预注册评测，说明检索增强不能消除幻觉。*

- **Generative AI and Learning**: Bastani, H., et al. (2025). [Generative AI without guardrails can harm learning: Evidence from high school mathematics](https://doi.org/10.1073/pnas.2422633122). PNAS, 122.
  - *解读：比较普通聊天界面与带防护的辅导助手，区分练习成绩与独立考试成绩。*

- **Learning Styles**: Pashler, H., et al. (2008). [Learning Styles: Concepts and Evidence](https://doi.org/10.1111/j.1539-6053.2009.01038.x). Psychological Science in the Public Interest, 9.
  - *解读：综述认为，按学习风格匹配教学缺少充分证据。*

## 政策与治理

- **北京智能体引领发展措施**: 北京市发展改革委等四部门. (2026). [北京市关于加快智能体引领发展的若干措施](https://www.beijing.gov.cn/zhengce/zhengcefagui/202607/t20260723_4781085.html). 京发改〔2026〕1185 号.
  - *解读：第二条支持创新主体实施“驾驭层工程（Harness Engineering）”，并把“上下文工程优化”列为其中的方向之一。本书称 Harness 工程。*
