# Chapter 11 Antipatterns and Common Mistakes

This chapter covers three practices that start from sound reasons. Teams compress context to save tokens, add material to avoid missing anything, and use vector search to interpret vague questions. But compression can delete constraints, too much material can hide the evidence, and a similar document may not answer the question. All three errors occur before the model generates anything, so checking only the responses rarely reveals the cause.

## Chapter Map

-   [11.1 Overcompression and Information Loss](11.1_over_compression.md): Why compression drops constraints, and how to preserve and check them
-   [11.2 Context Pollution and Isolation Failures](11.2_context_pollution.md): How outdated, irrelevant, and untrusted content affects responses, and how to filter and isolate it
-   [11.3 Retrieval Failures and Relevance Pitfalls](11.3_retrieval_failures.md): Why vector search handles negation, abbreviations, and identifiers poorly, and what to do about each
-   [Chapter Summary](summary.md)
