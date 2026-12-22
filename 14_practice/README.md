# 第十四章 综合实战 - 构建企业知识库问答系统

企业知识库问答要同时避免三类失败：该找到的制度没有找到，无权查看的内容被检索出来，资料不足时模型仍给出答案。本章以 EnterpriseKnow 为例，说明怎样在索引、检索和上下文组装中逐一处理，并用评估集确认每次改动有效。

EnterpriseKnow 帮助员工查询规章制度、技术文档和业务流程。正文说明生产系统的设计，配套的 [EnterpriseKnow 可运行最小实验](../examples/enterprise_know/README.md) 只用标准库实现检索、权限过滤、来源引用和评估集回归；对话历史管理的代码见 14.7.2 节。

## 章节地图

- [14.1 项目需求与架构设计](14.1_requirements.md)：功能与性能目标，离线和在线两条链路
- [14.2 知识库构建与向量化](14.2_knowledge_base_vectorization.md)：解析、清洗、分块，以及权限和版本元数据
- [14.3 检索系统实现](14.3_retrieval_implementation.md)：混合检索、重排序和查询改写
- [14.4 对话历史管理](14.4_conversation_history.md)：滑动窗口、摘要和提示词结构
- [14.5 性能优化与部署](14.5_deployment_optimization.md)：语义缓存、流式输出、推理服务与扩缩容
- [14.6 持续迭代与改进](14.6_optimization.md)：评估集、用户反馈和线上监控
- [14.7 可运行的代码示例与实现模式](14.7_runnable_code_examples.md)：检索、历史压缩、上下文选择和记忆的示例代码
- [EnterpriseKnow 可运行最小实验](../examples/enterprise_know/README.md)：带样本文档和评估集的本地管道
- [本章小结](summary.md)

---

**下一节**：[14.1 项目需求与架构设计](14.1_requirements.md)
