## Chapter Summary

**The model only requests calls. The application validates, authorizes, and executes them, and controls which results enter the context.**

- **Function calling (8.1)**: The application sends tool definitions to the model, executes the calls it requests, and returns each result with its call ID. The process is the same across APIs, but field names and support for forced calls differ.
- **Tool design (8.2)**: Divide tools by permission and side effects. Describe what a tool does, when to call it, and what it returns, and use evaluations to decide how many tools to provide. Strict mode constrains only the format and does not replace business checks.
- **Tool execution (8.3)**: Read-only calls can run in parallel and be retried. After a write times out, its outcome is unknown, so check the status first. Bind each approval to specific arguments, truncate long results but keep a reference, and set a limit on the execution loop.
- **MCP (8.4)**: A common protocol makes tools reusable but does not make them safe. A local server runs with the user's permissions, its tool descriptions and annotations may be untrustworthy, and write operations should be confirmed by the user.

---

**Next chapter**: [Chapter 9 Context Management for Agents](../09_agents/README.md)
