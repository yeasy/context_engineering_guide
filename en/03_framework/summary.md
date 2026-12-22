## Chapter Summary

**Context is a finite resource. Meet the task's needs with the fewest high-signal tokens, then use a consistent evaluation to confirm that each change works.**

- **Design principles (3.1)**: Models become less reliable as inputs grow, and distractors on the same topic can mislead them. The seven principles guide what to include, how to organize it, and when to load it. System prompts belong at the right level of abstraction.
- **Four strategies (3.2)**: Write stores information outside the window. Select brings relevant content back. Compress controls usage. Isolate keeps different tasks and sources from interfering with one another. External content must keep its source and permissions at every step.
- **Quality evaluation (3.3)**: Evaluate retrieval, generation, and end-to-end results separately to locate problems. Calibrate automated scores against human labels.
- **Methodology (3.4)**: Work through requirements analysis, design, implementation, evaluation, and optimization. Start preparing the evaluation set during requirements analysis.
- **Quantitative evaluation (3.5)**: Take the denominator of recall and the ideal ranking for NDCG from reference labels. To compare two strategies, run a paired test on the same queries and report the direction of the difference, its confidence interval, and the effect size.

---

**Next chapter**: [Chapter 4 Writing and Storing Context](../04_write/README.md)
