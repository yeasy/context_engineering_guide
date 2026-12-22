## Chapter Summary

**Manage production context like software you release: with versions, budgets, and traces, and with permissions enforced by code rather than prompts.**

- **Workflow (12.1)**: Test, gradually release, and roll back prompts, models, tool definitions, retrieval parameters, and indexes as one version. Feed live failures back into the evaluation set.
- **Performance and cost (12.2)**: Reduce tokens first, then put unchanging content at the front so that the cache can match it. Compare the cost per successful task, not per request.
- **Cost estimates (12.2.7 and 12.2.8)**: The hit rate decides whether caching saves money. ROI must include both maintenance costs and business benefits. The same technique can lead to opposite conclusions in different industries.
- **Observability (12.3)**: Use metrics to spot anomalies, traces to locate the stage, and snapshots to reproduce errors. Store original text separately from ordinary logs.
- **Security and governance (12.4 and 12.4.7)**: Assume that an injection can succeed. Limit the damage with least privilege, approvals, permission filters at retrieval, redaction, and audit logs. Check which regulations apply to your business and when they take effect.
- **Troubleshooting (12.5)**: Check whether the correct content reached the context to tell retrieval problems from generation problems. Rule out one kind of cause at each step.

---

**Next chapter**: [Chapter 13 Industry Applications and Architecture Case Studies](../13_cases/README.md)
