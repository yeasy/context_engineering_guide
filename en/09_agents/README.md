# Chapter 9 Context Management for Agents

**AI agents** plan and carry out multistep tasks on their own. Every step adds observations, intermediate results, and errors, but the context window stays finite. This chapter asks one question: as a task moves forward, what should stay in context, what should be written to external storage, and what should be handed to another agent?

We begin with how to layer an agent’s context. We then cover retention and recovery in a single agent, handoffs between agents, and memory across sessions. The last section deals with production problems such as concurrent conflicts and goal drift.

## Chapter Map

- [9.1 Agent Architecture and Context](9.1_agent_architecture.md): Why agent context is hard to manage, and how to layer it by update frequency
- [9.2 Context Management for a Single Agent](9.2_single_agent.md): Gathering information, updating state, trimming history, and resuming work within one context window
- [9.3 Passing Context Between Agents](9.3_multi_agent.md): When to split work across agents, what to send when delegating, and what to keep from the result
- [9.4 Agent Memory and Learning](9.4_agent_memory.md): What to save across sessions, and how to retrieve, consolidate, and correct it
- [9.5 Advanced Topics in Agent Context Management](9.5_advanced_agent_context.md): Conflict arbitration, drift detection, tool-result trimming, persistence, and a Claude Code case study
- [Chapter Summary](summary.md)
