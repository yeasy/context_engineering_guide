# Table of Contents

* [Context Engineering Guide](README.md)

## Part I: Introduction to Context Engineering

* [Chapter 1 Overview of Context Engineering](01_overview/README.md)
  * [1.1 What Is Context Engineering?](01_overview/1.1_definition.md)
  * [1.2 From Prompt Engineering to Context Engineering](01_overview/1.2_evolution.md)
  * [1.3 The Core Benefits of Context Engineering](01_overview/1.3_value.md)
  * [1.4 Book Structure and Learning Paths](01_overview/1.4_roadmap.md)
  * [Chapter Summary](01_overview/summary.md)

* [Chapter 2 Language Model Fundamentals and Context Windows](02_llm_basics/README.md)
  * [2.1 How Large Language Models Work](02_llm_basics/2.1_how_llm_works.md)
  * [2.2 Understanding the Context Window](02_llm_basics/2.2_context_window.md)
  * [2.3 Tokens and Context Limits](02_llm_basics/2.3_tokens.md)
  * [2.4 Comparing the Context Capabilities of Leading Models](02_llm_basics/2.4_model_comparison.md)
  * [2.5 SSMs vs. Transformers in Context Engineering](02_llm_basics/2.5_ssm_vs_transformer.md)
  * [Chapter Summary](02_llm_basics/summary.md)

* [Chapter 3 A Theoretical Framework for Context Engineering](03_framework/README.md)
  * [3.1 Principles of Information Environment Design](03_framework/3.1_design_principles.md)
  * [3.2 Overview of the Four Core Strategies](03_framework/3.2_four_strategies.md)
  * [3.3 Evaluating Context Quality](03_framework/3.3_quality_metrics.md)
  * [3.4 Context Engineering Methodology](03_framework/3.4_methodology.md)
  * [3.5 Quantitative Methods for Evaluating Context Management](03_framework/3.5_quantitative_evaluation.md)
  * [Chapter Summary](03_framework/summary.md)

## Part II: Core Techniques and Strategies

* [Chapter 4 Writing and Storing Context](04_write/README.md)
  * [4.1 External Storage and Memory Systems](04_write/4.1_external_storage.md)
  * [4.2 Memory Architecture Design](04_write/4.2_memory_architecture.md)
  * [4.3 Building and Managing Knowledge Bases](04_write/4.3_knowledge_base.md)
  * [4.4 Vector Databases in Practice](04_write/4.4_vector_database.md)
  * [Chapter Summary](04_write/summary.md)

* [Chapter 5 Context Selection and Retrieval](05_select/README.md)
  * [5.1 Principles of Retrieval-Augmented Generation](05_select/5.1_rag_principles.md)
  * [5.2 Document Chunking Strategies](05_select/5.2_chunking.md)
  * [5.3 Embedding Models and Semantic Search](05_select/5.3_embeddings.md)
  * [5.4 Reranking and Relevance Optimization](05_select/5.4_reranking.md)
  * [5.5 Hybrid Retrieval and Advanced Retrieval-Augmented Generation](05_select/5.5_hybrid_search.md)
  * [Chapter Summary](05_select/summary.md)

* [Chapter 6 Context Compression and Optimization](06_compress/README.md)
  * [6.1 Information Density and Compression Principles](06_compress/6.1_compression_principles.md)
  * [6.2 Summarization and Information Extraction](06_compress/6.2_summarization.md)
  * [6.3 Managing Conversation History](06_compress/6.3_conversation_history.md)
  * [6.4 Context Window Optimization Strategies](06_compress/6.4_window_optimization.md)
  * [6.5 Case Studies in Compression Strategies](06_compress/6.5_compression_cases.md)
  * [Chapter Summary](06_compress/summary.md)

* [Chapter 7 Isolating and Structuring Context](07_isolate/README.md)
  * [7.1 Designing Structured Context](07_isolate/7.1_structured_context.md)
  * [7.2 XML Tags and Instruction Hierarchies](07_isolate/7.2_xml_tags.md)
  * [7.3 System Prompt Design](07_isolate/7.3_system_prompts.md)
  * [7.4 Isolating Context Across Tasks](07_isolate/7.4_task_isolation.md)
  * [7.5 Case Studies in Isolation Strategies](07_isolate/7.5_isolation_cases.md)
  * [Chapter Summary](07_isolate/summary.md)

## Part III: Advanced Techniques and Architectures

* [Chapter 8 Tool Calling and Extending Model Capabilities](08_tools/README.md)
  * [8.1 How Function Calling Works](08_tools/8.1_function_calling.md)
  * [8.2 Defining and Designing Tools](08_tools/8.2_tool_design.md)
  * [8.3 Executing Tools and Processing Results](08_tools/8.3_tool_execution.md)
  * [8.4 The Model Context Protocol and Tool Standardization](08_tools/8.4_mcp_protocol.md)
  * [Chapter Summary](08_tools/summary.md)

* [Chapter 9 Context Management for Agents](09_agents/README.md)
  * [9.1 Agent Architecture and Context](09_agents/9.1_agent_architecture.md)
  * [9.2 Context Management for a Single Agent](09_agents/9.2_single_agent.md)
  * [9.3 Passing Context Between Agents](09_agents/9.3_multi_agent.md)
  * [9.4 Agent Memory and Learning](09_agents/9.4_agent_memory.md)
  * [9.5 Advanced Topics in Agent Context Management](09_agents/9.5_advanced_agent_context.md)
  * [Chapter Summary](09_agents/summary.md)

* [Chapter 10 Advanced Techniques and Architectures](10_advanced/README.md)
  * [10.1 Agentic Retrieval-Augmented Generation and Autonomous Retrieval](10_advanced/10.1_agentic_rag.md)
  * [10.2 Graph RAG and Knowledge Graphs](10_advanced/10.2_graph_rag.md)
  * [10.3 Adaptive and Intelligent Context Management](10_advanced/10.3_adaptive_context.md)
  * [10.4 Applications of Long-Context Models](10_advanced/10.4_long_context.md)
  * [10.5 Multimodal Context Management](10_advanced/10.5_multimodal_context.md)
  * [10.6 Case Studies of Graph RAG Failures](10_advanced/10.6_graph_rag_failures.md)
  * [10.7 Security Strategies for Multimodal Context](10_advanced/10.7_multimodal_context_security.md)
  * [10.8 Context Strategies for Long-Running Tasks](10_advanced/10.8_long_horizon_tasks.md)
  * [10.9 Context→Harness→External Loop](10_advanced/10.9_context_harness_external_loop.md)
  * [Chapter Summary](10_advanced/summary.md)

* [Chapter 11 Antipatterns and Common Mistakes](11_antipatterns/README.md)
  * [11.1 Overcompression and Information Loss](11_antipatterns/11.1_over_compression.md)
  * [11.2 Context Contamination and Isolation Failures](11_antipatterns/11.2_context_pollution.md)
  * [11.3 Retrieval Failures and Relevance Pitfalls](11_antipatterns/11.3_retrieval_failures.md)
  * [Chapter Summary](11_antipatterns/summary.md)

## Part IV: Engineering Practice and Future Directions

* [Chapter 12 Best Practices for Production Environments](12_production/README.md)
  * [12.1 Context Engineering Workflows](12_production/12.1_workflow.md)
  * [12.2 Performance Optimization and Cost Control](12_production/12.2_optimization.md)
    * [12.2.7 A Framework for Cost Modeling and ROI Analysis](12_production/12.2.7_cost_modeling_roi.md)
    * [12.2.8 Estimating Cost Savings by Industry](12_production/12.2.8_cost_optimization_industry.md)
  * [12.3 Observability and Debugging](12_production/12.3_observability.md)
  * [12.4 Security and Governance](12_production/12.4_security.md)
    * [12.4.7 A Closer Look at Security and Compliance in Context Engineering](12_production/12.4.7_security_compliance.md)
  * [12.5 Troubleshooting and Diagnosis](12_production/12.5_troubleshooting.md)
  * [Chapter Summary](12_production/summary.md)

* [Chapter 13 Industry Applications and Architecture Case Studies](13_cases/README.md)
  * [13.1 Healthcare: A Question-Answering System for Electronic Medical Records](13_cases/13.1_medical.md)
  * [13.2 Finance: Building a Risk Management Knowledge Base](13_cases/13.2_financial.md)
  * [13.3 Law: A Contract Review Agent](13_cases/13.3_legal.md)
  * [13.4 Education: A Personalized Learning Assistant](13_cases/13.4_education.md)
  * [13.5 Case Study: A Fully Autonomous Agent Architecture (Illustrative)](13_cases/13.5_generalist_agent.md)
  * [Chapter Summary](13_cases/summary.md)

* [Chapter 14 Hands-On Project - Building an Enterprise Knowledge Base Question-Answering System](14_practice/README.md)
  * [14.1 Project Requirements and Architecture Design](14_practice/14.1_requirements.md)
  * [14.2 Building and Vectorizing the Knowledge Base](14_practice/14.2_knowledge_base_vectorization.md)
  * [14.3 Implementing the Retrieval System](14_practice/14.3_retrieval_implementation.md)
  * [14.4 Managing Conversation History](14_practice/14.4_conversation_history.md)
  * [14.5 Performance Optimization and Deployment](14_practice/14.5_deployment_optimization.md)
  * [14.6 Continuous Iteration and Improvement](14_practice/14.6_optimization.md)
  * [14.7 Runnable Code Examples and Implementation Patterns](14_practice/14.7_runnable_code_examples.md)
  * [EnterpriseKnow: A Minimal Runnable Experiment](examples/enterprise_know/README.md)
  * [Chapter Summary](14_practice/summary.md)

* [Chapter 15 Outlook and Emerging Trends](15_future/README.md)
  * [15.1 The Technical Evolution of Context Engineering](15_future/15.1_tech_evolution.md)
  * [15.2 Trends in Industry Applications](15_future/15.2_industry_trends.md)
  * [15.3 Challenges and Opportunities](15_future/15.3_challenges.md)
  * [15.4 Becoming a Context Engineering Expert](15_future/15.4_becoming_expert.md)
  * [Chapter Summary](15_future/summary.md)

## Appendixes

* [Appendix A: Glossary](appendix/glossary.md)
* [Appendix B: Tools and Technology Ecosystem](appendix/tools.md)
* [Appendix C: Reference Resources](appendix/resources.md)
* [Appendix D: References](appendix/references.md)
* [Appendix E: Checklist for Verifying Rapidly Changing Facts](appendix/volatile_facts.md)
