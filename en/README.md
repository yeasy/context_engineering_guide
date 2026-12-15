# Context Engineering Guide

How to manage the information a language model uses, from retrieval and memory to tool calls, evaluation, and production controls.

**[Read online](https://baohua.ai/books/context_engineering_guide/en/)** · [Chinese edition](https://baohua.ai/books/context_engineering_guide/) · [GitBook (Chinese)](https://yeasy.gitbook.io/context_engineering_guide/di-yi-bu-fen-ren-shi-shang-xia-wen-gong-cheng/01_overview)

[Contents on GitHub](https://github.com/yeasy/context_engineering_guide/blob/main/en/SUMMARY.md) · [Download PDF](https://github.com/yeasy/context_engineering_guide/releases/download/preview-pdf/context_engineering_guide-en.pdf)

<a href="https://baohua.ai/"><img src="cover.png" width="210" alt="Context Engineering Guide cover"></a>

## Why This Book?

Prompt engineering is part of context engineering. It deals with the instructions, format, and examples for a single interaction. Context engineering covers everything the model can draw on when it generates a response.

Applications that use large language models (LLMs) need to work reliably in production. **A well-written prompt alone cannot ensure that reliability.**

> How can we give the model the right information at the right time and in the right format?

This book explains how to write, select, compress, and isolate context, and how to govern its use in production.

<details>

<summary>How this book complements resources on prompting, RAG, and agents</summary>

| Resource type | Focus | What this book adds |
|---------|---------|---------|
| Prompt engineering | Instructions, formats, and examples for a single interaction | Manages prompts, retrieval, memory, permissions, budgets, and state across turns as part of a single lifecycle |
| RAG resources | Document retrieval and answer generation | Integrates retrieval with tools, memory, conversation history, observability, and incident response |
| Agent resources | Planning, tool calling, and multistep tasks | Addresses context contamination, compression, source tracking, and state isolation |
| Platform and framework documentation | How to use APIs, parameters, SDKs, and components | Provides cross-platform engineering methods, criteria for weighing trade-offs, and review checklists |

</details>

## Where to Start

- **To move from prompting to context engineering** · Start with [Chapter 1](01_overview/README.md), then read [The Four Core Strategies](03_framework/3.2_four_strategies.md). Analyze an existing multi-turn conversation in terms of writing, selection, compression, and isolation.
- **To build a question-answering system for a knowledge base** · Read [Context Selection and Retrieval](05_select/README.md), then run the [minimal EnterpriseKnow experiment](https://github.com/yeasy/context_engineering_guide/tree/main/examples/enterprise_know). Compare query results across departments to check permission filtering and source citations. Run `python3 examples/enterprise_know/enterprise_know.py --eval` from the repository root. Use the same evaluation set to compare source hit rates and citation precision before and after your changes.
- **To manage agent memory and state** · Start with [Agent Context Management](09_agents/README.md). Determine which state to retain and which state agents can share. For long-running tasks, continue with [Context→Harness→External Loop](10_advanced/10.9_context_harness_external_loop.md).
- **To deploy or troubleshoot an existing application** · Start with [Production Best Practices](12_production/README.md). Use the [Context Architecture Review Checklist](15_future/15.4_becoming_expert.md) to assess information sources, permissions, budgets, failure modes, and regression evaluations.

<details>

<summary>Reading paths by role and prerequisites</summary>

| Reader | Reading order | Key topics |
|---------|---------|---------|
| AI application developer | Chapters 1–3 → Chapters 4–9 → Chapters 12–14 | Retrieval, memory, tool calling, agents, and production deployment |
| Prompt engineer | Chapters 1–3 → Chapters 4–8 → Chapters 11–12 | The context lifecycle, antipatterns, and governance |
| AI product manager | Chapters 1–3 → Chapters 12–13 → Chapter 15 | Product value, industry applications, and future trends |
| AI architect | Read the entire book closely, focusing on Chapters 8–10 and 12–14 | Performance, observability, permissions, and architecture governance |
| Researcher | Chapters 1–3 → Chapter 10 → Chapter 12 → Chapter 15 | Long context, multimodality, evaluation, and emerging research directions |

Basic programming skills and familiarity with large language models are recommended. The coding path requires the ability to read Python, HTTP APIs, and JSON. The production path assumes familiarity with logs, metrics, permissions, caching, and release processes. The research path requires the ability to interpret paper abstracts, evaluation metrics, and benchmark experiments.

For more guidance on study and practice, see [Section 1.4, Book Structure and Learning Paths](01_overview/1.4_roadmap.md). Use the “Chapter Summary” at the end of each chapter for review.

</details>

## Book Structure

- **Introduction to Context Engineering (Chapters 1–3)** · Begin with an introduction to context engineering in [Chapter 1](01_overview/README.md), then explore context windows, design principles, and methods for evaluating quality.
- **Core Techniques and Strategies (Chapters 4–7)** · Start with external storage and memory in [Chapter 4](04_write/README.md), then study chunking, hybrid retrieval, reranking, summarization, and context isolation.
- **Advanced Techniques and Architectures (Chapters 8–11)** · Start with tool calling and MCP in [Chapter 8](08_tools/README.md), then explore agents, long context, multimodality, Graph RAG, and common failures.
- **Engineering Practice and Future Directions (Chapters 12–15)** · Begin with cost, observability, and governance in [Chapter 12](12_production/README.md), then study industry case studies and build a question-answering system for an enterprise knowledge base.
- **Appendices** · Consult the [Glossary](appendix/glossary.md), [Tools and Technology Ecosystem](appendix/tools.md), [Resources](appendix/resources.md), [References](appendix/references.md), and [Verification Checklist for Rapidly Changing Facts](appendix/volatile_facts.md).

## Further Reading

- [Prompt Engineering Guide](https://yeasy.gitbook.io/prompt_engineering_guide) · Practice designing instructions, formats, and examples for individual interactions.
- [The Definitive Guide to Agentic AI](https://yeasy.gitbook.io/agentic_ai_guide) · Explore agent architectures and collaboration in depth.
- [Agent Harness Engineering Guide](https://yeasy.gitbook.io/harness_engineering_guide) · Learn how to implement memory subsystems and assemble context.

<details>

<summary>More books in the series</summary>

- [AI for Beginners](https://yeasy.gitbook.io/ai_beginner_guide) · Review the fundamentals of artificial intelligence.
- [Claude Technical Guide](https://yeasy.gitbook.io/claude_guide) · Learn about MCP and tool use.
- [The Definitive Guide to Language Model Security](https://yeasy.gitbook.io/ai_security_guide) · Consult the sections on prompt injection defenses and RAG security.
- [Mastering OpenClaw](https://yeasy.gitbook.io/openclaw_guide) · Study context engineering practices in an open-source agent framework.
- [Language Model Principles and Architectures](https://yeasy.gitbook.io/llm_internals) · Explore the principles and architectures of large language models in depth.

</details>

## Feedback and Contributions

Report errors or suggest improvements through [GitHub Issues](https://github.com/yeasy/context_engineering_guide/issues), or [submit a pull request](https://github.com/yeasy/context_engineering_guide/pulls).

<details>

<summary>Local development and preview</summary>

On macOS, install [mdPress](https://github.com/yeasy/mdpress), then start a local preview from the repository root.

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve
```

Once the server starts, open the [local preview](http://localhost:9000). The [PDF preview of the default branch](https://github.com/yeasy/context_engineering_guide/releases/download/preview-pdf/context_engineering_guide-en.pdf) tracks changes to the main branch. See the releases page for official editions.

When maintaining the [Glossary](appendix/glossary.md), sort terms alphabetically or by pinyin. Include both English and Chinese terms and concise definitions.

</details>

<details>

<summary>Acknowledgments</summary>

We thank the researchers, engineers, and open-source communities who have advanced language model technology. We also thank [Anthropic](https://www.anthropic.com/) for its contributions to context engineering and MCP, [OpenAI](https://openai.com/), [Google](https://ai.google/), and [Meta](https://ai.meta.com/) for their continued advances in large language models, and [LangChain](https://langchain.com/) and [LlamaIndex](https://llamaindex.ai/) for their contributions to RAG frameworks.

</details>

## License

This book is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

You may share and adapt the material as long as you give appropriate credit, use it for noncommercial purposes, and distribute adaptations under the same license.
