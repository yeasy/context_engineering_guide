# Chapter 14 Hands-On Project — Building a Q&A System for an Enterprise Knowledge Base

A question-answering system for an enterprise knowledge base must avoid three kinds of failure: missing a policy it should have found, retrieving content the user is not allowed to see, and answering when the available information is insufficient. This chapter uses EnterpriseKnow to show how indexing, retrieval, and context assembly address each one, and how an evaluation set confirms that a change works.

EnterpriseKnow helps employees look up internal policies, technical documentation, and business processes. The chapter covers the design of a production system. The accompanying [Minimal Runnable EnterpriseKnow Experiment](../examples/enterprise_know/README.md) uses only the standard library to implement retrieval, permission filtering, source citation, and regression testing against an evaluation set. Section 14.7.2 contains the code for managing conversation history.

## Chapter Map

- [14.1 Project Requirements and Architecture Design](14.1_requirements.md): Functional and performance targets, and the offline and online pipelines
- [14.2 Building and Vectorizing the Knowledge Base](14.2_knowledge_base_vectorization.md): Parsing, cleaning, chunking, and metadata for permissions and versions
- [14.3 Implementing the Retrieval System](14.3_retrieval_implementation.md): Hybrid retrieval, reranking, and query rewriting
- [14.4 Managing Conversation History](14.4_conversation_history.md): Sliding window, summaries, and prompt structure
- [14.5 Performance Optimization and Deployment](14.5_deployment_optimization.md): Semantic caching, streaming, inference serving, and autoscaling
- [14.6 Continuous Iteration and Improvement](14.6_optimization.md): Evaluation sets, user feedback, and production monitoring
- [14.7 Runnable Code Examples and Implementation Patterns](14.7_runnable_code_examples.md): Sample code for retrieval, history compression, context selection, and memory
- [Minimal Runnable EnterpriseKnow Experiment](../examples/enterprise_know/README.md): A local pipeline with sample documents and an evaluation set
- [Chapter Summary](summary.md)

---

**Next section**: [14.1 Project Requirements and Architecture Design](14.1_requirements.md)
