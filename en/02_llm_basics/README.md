# Chapter 2 Language Model Fundamentals and Context Windows

A context window sets how many tokens a model can process at once. Fitting within that limit does not mean the model uses everything well. Longer inputs take more computation and cost more, and the model becomes more likely to miss important information.

This chapter explains where the limits of the window come from, how to count tokens and test effective length, and what to weigh when choosing a model or an architecture.

## Chapter Map

- [2.1 How Large Language Models Work](2.1_how_llm_works.md): How attention uses context, and how computation grows with length
- [2.2 Understanding the Context Window](2.2_context_window.md): Capacity, technical limits, and the gap between advertised and effective length
- [2.3 Tokens and Context Limits](2.3_tokens.md): Tokenization, counting, budgets, and cost
- [2.4 Comparing the Context Capabilities of Leading Models](2.4_model_comparison.md): Where each model family fits, and what to check and test before choosing
- [2.5 SSMs vs. Transformers in Context Engineering](2.5_ssm_vs_transformer.md): How fixed-size state and attention trade cost against recall

---

**Next section**: [2.1 How Large Language Models Work](2.1_how_llm_works.md)
