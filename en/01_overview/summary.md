## Chapter Summary

**Context engineering decides what the model sees at each inference. However large the window, that information must be selected, organized, and updated for the task.**

- **Definition (1.1)**: Context includes system instructions, user input, conversation history, external knowledge, tool definitions, and examples. The main difficulties are window capacity, information quality, and freshness. Context engineering is the part of harness engineering that manages context.
- **Evolution (1.2)**: Prompt engineering asks how to write instructions. Context engineering also decides where information comes from and when to update it. Multistep tasks and production requirements drove this change, and larger windows have not removed the need to choose.
- **Benefits (1.3)**: Better context can raise output quality, lower costs, and make errors traceable and changes testable.
- **Learning path (1.4)**: Start with the concepts and evaluation methods, learn the four strategies of writing, selection, compression, and isolation, and then apply them to agents and production systems.

---

**Next chapter**: [Chapter 2 Language Model Fundamentals and Context Windows](../02_llm_basics/README.md)
