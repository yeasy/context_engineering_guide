## Chapter Summary

**A context window limits how many tokens a model can process. Effective length depends on whether the model can use that information reliably. Test both on your own tasks.**

- **How models work (2.1)**: In a generative model, each token can use only itself and what came before it. Standard self-attention grows with the square of the length, and optimizations reduce either the attention computation or the KV cache.
- **Context windows (2.2)**: Input and output share the same capacity. As inputs grow, the Lost in the Middle effect and distracting information lower accuracy, and effective length may fall far short of the advertised length.
- **Tokens (2.3)**: Use the provider’s endpoint or tokenizer for exact counts, and estimate on the high side when neither is available. Leave room in the budget for output.
- **Model selection (2.4)**: Measure the tokens the task needs, and then compare task performance, cost, and latency. Appendix E records specific models and prices.
- **Architecture (2.5)**: SSMs gain linear overhead from a fixed-size state, which limits their ability to recover details. Hybrids keep a few attention layers to compensate.

---

**Next chapter**: [Chapter 3 A Theoretical Framework for Context Engineering](../03_framework/README.md)
