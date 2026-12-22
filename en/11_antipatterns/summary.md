## Chapter Summary

**Many errors take shape before the model generates a response: compression drops constraints, unsuitable material enters the context, or retrieval returns documents that are merely similar.**

- **Overcompression (11.1)**: Store constraints apart from compressible content, check each one after compression, and set the compression rate from task evaluations.
- **Context pollution (11.2)**: Filter content and label its version, then separate it by trust level. Tags are not a security boundary.
- **Retrieval failures (11.3)**: Handle negation with filters, identifiers with keyword search, and abbreviations with query expansion. Evaluate each query type separately.

**Next chapter**: [Chapter 12 Production Best Practices](../12_production/README.md)
