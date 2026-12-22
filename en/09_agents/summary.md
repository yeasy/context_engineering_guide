## Chapter Summary

**An agent’s context is working state that changes throughout a task. Keep in full what must be kept, keep only references to what can be fetched again, write to memory only what later tasks will need, and make every handoff and recovery traceable to its evidence.**

- **Architecture and layers (9.1)**: Divide context by update frequency into system, task, history, state, and interaction layers. Give each its own retention rule, and put stable content first.
- **Single agents (9.2)**: When compressing history, keep records of failures and what is needed to retrieve the details again. Checkpoints let an interrupted task continue from its first unfinished step, but operations with side effects must be idempotent.
- **Multiple agents (9.3)**: When delegating, state the objective, output format, sources, and boundaries. When returning, include evidence. If subtasks depend on one another, a single agent is usually more reliable.
- **Memory (9.4)**: State is for resuming a task, and memory is for improving later ones. When consolidating memory, keep the original records and the conditions under which they apply, and isolate data by user.
- **Advanced topics (9.5)**: Resolve information conflicts by authority first and time second. Treat a drift alert only as a reason to check. Fit tool results to a budget, and make sure snapshots can be restored exactly.

Splitting work across agents and adding memory both bring new costs and new sources of error. Start with a single agent, and add a mechanism only when a specific problem calls for it.

**Next chapter**: [Chapter 10 Advanced Techniques and Architectures](../10_advanced/README.md)
