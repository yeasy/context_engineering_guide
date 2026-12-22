# 附录 B：工具与技术生态

本附录列出上下文工程常用的工具、评测基准和数据集。功能与版本变化较快，以各项目官方文档为准。

## 开发框架

| 工具 | 定位 |
|------|------|
| [LangChain](https://docs.langchain.com/oss/python/langchain/overview) | 通用的 LLM 应用与智能体框架，模型、工具和检索组件的集成较多 |
| [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) | 以图描述流程的有状态智能体编排框架，支持持久化和人工介入 |
| [LlamaIndex](https://developers.llamaindex.ai/python/framework/) | 侧重文档解析、索引和检索的数据框架 |
| [Haystack](https://docs.haystack.deepset.ai/docs/intro) | 以组件和管道搭建检索、RAG 与智能体应用的开源框架 |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | 微软的智能体与多智能体框架，接替[已归档](https://github.com/microsoft/autogen)的 AutoGen |
| [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) | 轻量的智能体框架，内置交接、护栏和追踪 |
| [CrewAI](https://docs.crewai.com/) | 按角色分工的多智能体编排框架 |
| [DSPy](https://dspy.ai/current/) | 用代码定义任务的输入输出，再由优化器按评估指标调整指令和示例 |

## 向量数据库

各产品的特点和适用场景对比见 [4.4.2](../04_write/4.4_vector_database.md)，这里列出官方文档入口。

| 类型 | 产品 |
|------|------|
| 全托管服务 | [Pinecone](https://docs.pinecone.io/) |
| 专用向量数据库 | [Weaviate](https://docs.weaviate.io/weaviate)、[Milvus](https://milvus.io/docs)、[Qdrant](https://qdrant.tech/documentation/) |
| 可在进程内运行 | [Chroma](https://docs.trychroma.com/)、[LanceDB](https://docs.lancedb.com/) |
| 关系数据库 | [pgvector](https://github.com/pgvector/pgvector)（PostgreSQL 扩展）、[Oracle AI Database 26ai](https://docs.oracle.com/en/database/oracle/oracle-database/26/vecse/)、[MySQL](https://dev.mysql.com/doc/refman/en/vector.html)（9.0 起提供 `VECTOR` 类型） |
| 搜索引擎 | [Elasticsearch](https://www.elastic.co/docs/solutions/search/vector)、[OpenSearch](https://docs.opensearch.org/latest/vector-search/) |
| 内存数据库 | [Redis](https://redis.io/docs/latest/develop/ai/search-and-query/vectors/) |

## 嵌入模型

选择因素见 [5.3.4](../05_select/5.3_embeddings.md)。

- **托管服务**：[OpenAI](https://developers.openai.com/api/docs/guides/embeddings)、[Gemini](https://aistudio.google.com/docs/embeddings)、[Cohere](https://docs.cohere.com/docs/embeddings)、[Voyage AI](https://docs.voyageai.com/docs/embeddings)
- **开源模型**：[BGE](https://github.com/FlagOpen/FlagEmbedding)、[Qwen3-Embedding](https://github.com/QwenLM/Qwen3-Embedding)、[E5](https://huggingface.co/intfloat/multilingual-e5-large)
- **加载与训练**：[Sentence Transformers](https://www.sbert.net/)，用于运行和微调嵌入模型与重排序模型的 Python 库

## 评估与可观测性

| 工具 | 用途 |
|------|------|
| [Ragas](https://docs.ragas.io/) | 评估 RAG 与智能体，指标包括忠实度、回答相关性、上下文精确率和召回率 |
| [TruLens](https://www.trulens.org/) | 追踪并评估应用，以“RAG 三元组”检查上下文相关性、有据性和回答相关性 |
| [DeepEval](https://github.com/confident-ai/deepeval) | 以类似 Pytest 的方式为 LLM 应用编写测试 |
| [LangSmith](https://docs.langchain.com/langsmith/home) | LangChain 公司的追踪、评估和监控平台，也支持其他框架 |
| [Langfuse](https://langfuse.com/) | 开源的追踪与评估平台，可自托管 |
| [Arize Phoenix](https://arize.com/docs/phoenix) | 追踪与评估工具，源码公开（Elastic License 2.0），可自托管；商业平台为 Arize AX |
| [W&B Weave](https://docs.coreweave.com/products/wandb/weave) | Weights & Biases 面向 LLM 应用的追踪与评估工具 |

指标含义见 [3.3](../03_framework/3.3_quality_metrics.md)，生产环境的监控做法见 [12.3](../12_production/12.3_observability.md)。

## 基准与数据集

| 名称 | 考察内容 |
|------|------|
| [MTEB](https://docs.mteb.org/) | 嵌入模型在检索、分类、聚类等任务上的表现，附排行榜 |
| [Needle in a Haystack](https://github.com/gkamradt/needle-in-a-haystack) | 从长文本中找出单条事实 |
| [RULER](https://github.com/NVIDIA/RULER) | 长上下文中的检索、多跳追踪、聚合和问答 |
| [LongBench](https://github.com/THUDM/LongBench) | 中英双语长文本理解，包括问答、摘要和代码补全；同一仓库含第二版 LongBench v2 |
| [MS MARCO](https://microsoft.github.io/msmarco/) | 来自必应真实查询的段落检索与问答 |
| [HotpotQA](https://hotpotqa.github.io/) | 需要综合多篇文档的多跳问答 |

公开基准的得分不能代替在自有数据上的评估。

## MCP 相关

- [官方 SDK](https://modelcontextprotocol.io/docs/sdk)：提供 TypeScript、Python、C#、Go、Java 等语言的实现。
- [MCP Registry](https://registry.modelcontextprotocol.io/)：官方的服务登记处，可查找已发布的 MCP 服务。
- [参考服务器](https://github.com/modelcontextprotocol/servers)：演示协议功能的示例，官方说明不适合直接用于生产。

接入第三方服务前应审查其权限和来源，见 [8.4](../08_tools/8.4_mcp_protocol.md)。

## 快速选型建议

优先利用已有的基础设施，确有瓶颈再引入新组件。

| 情形 | 建议 |
|------|------|
| 本地原型 | Chroma 或 LanceDB，无需单独部署服务 |
| 已使用 PostgreSQL | 先用 pgvector，业务数据与向量可联合查询 |
| 已使用 Elasticsearch 或 OpenSearch | 在原集群上增加向量检索，与全文检索组合 |
| 不想自行运维 | Pinecone，或上述开源产品的托管版 |
| 数据量大且需自托管 | Milvus、Qdrant 或 Weaviate，用自有数据压测后决定 |
| 流程固定、调用简单 | 直接使用模型厂商的 SDK，不引入框架 |
| 需要断点恢复或人工审批 | LangGraph 等支持状态持久化的编排框架 |
