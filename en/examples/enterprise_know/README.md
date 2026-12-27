# EnterpriseKnow: A Minimal Runnable Experiment

This experiment implements the enterprise knowledge base question-answering example from Chapter 14 with a few sample documents. It uses only the Python standard library and runs locally. It covers:

- Document ingestion, metadata parsing, and chunking.
- Hybrid retrieval: keyword retrieval with BM25, plus semantic retrieval approximated with term-frequency vectors.
- Access control: restrict access to sensitive knowledge by department. A document that does not declare a `department` at the top is refused at load time.
- Context assembly: limit context size and preserve sources.
- Answers with citations: extract sentences only from passages included in the context, and cite their sources. A retrieval chunk holds at most 360 characters, including any overlap. When a sentence spans chunks, the extractor restores it before packing the context. If no complete evidence fits in 900 characters, including citations, it declines to answer.
- Regression evaluation: cover positive cases, negatively phrased questions, unauthorized access, conflicting sources, missing information, and unrelated questions.

## Quick Start

Run the commands from the [repository root](https://github.com/yeasy/context_engineering_guide). The sample documents are in Chinese, so the queries use the original Chinese wording. The first asks how soon a traveler must submit an expense claim.

```bash
python3 examples/enterprise_know/enterprise_know.py --query "差旅报销需要在多久内提交？"
```

The output should include the `answer`, `behavior`, `context`, and `results` fields. The `answer` field should state that travel expense claims must be submitted within 30 days after the trip ends. `results[0].source` should point to the matching policy document.

To test access control, ask the same question as a member of two different departments. The query asks which approvals are required to access the production database.

```bash
python3 examples/enterprise_know/enterprise_know.py --query "生产数据库访问需要什么审批？" --department hr
python3 examples/enterprise_know/enterprise_know.py --query "生产数据库访问需要什么审批？" --department engineering
```

The first command should decline to answer and return an empty `results` array. The second should retrieve `security_access.md` and explain that production database access requires a bastion host, MFA, and an approved ticket. Comparing the two confirms that both retrieval and answering respect department permissions.

Run the evaluation suite:

```bash
python3 examples/enterprise_know/enterprise_know.py --eval
python3 -m unittest examples/enterprise_know/test_enterprise_know.py
```

When the evaluation passes, the `--eval` output should include `passed: true`, and `source_hit_rate`, `answer_term_hit_rate`, and `source_precision` should all be `1.0`. The command returns a nonzero exit status if any case fails.

Cases that require an answer constrain sources with three fields:

- `expected_sources`: sources that retrieval must find.
- `allowed_sources`: sources that may be retrieved and cited. If omitted, it defaults to `expected_sources`.
- `forbidden_sources`: sources that must not be retrieved or cited.

`actual_sources` lists all retrieved chunks. Citations must match the exact IDs in `included_sources`, the chunks that fit in the context. The evaluator checks numbers together with their units in `required_terms`, so “130 天” cannot satisfy “30 天”.

Every case report has a `failure_reason` that explains the failure: missing key terms, mismatched sources, unauthorized retrieval, a citation of a disallowed source, or the wrong choice between answering and abstaining. Fields such as `missing_terms`, `actual_sources`, and `cited_sources` give the details. The evaluator checks `actual_behavior` (`answer`, `abstain`, or `budget_exceeded`) separately from retrieval. An empty result alone does not count as an abstention.

## Files

| File | Purpose |
|------|------|
| `enterprise_know.py` | Local RAG pipeline, retriever, answer generation, and evaluation entry point |
| `sample_docs/` | Sample knowledge base documents with simple ACL metadata |
| `eval_set.jsonl` | Minimal regression evaluation set |
| `test_enterprise_know.py` | Unit tests covering retrieval, ACLs, citations, and evaluation |

## Gaps to Address Before Production

To stay readable, the experiment leaves out much of what production requires. A real system would need to replace or add the following components:

- Domain-specific embedding models, rerankers, and a persistent vector database.
- A document parsing pipeline, versioned indexes, and rollback procedures.
- Tenant-level access control, audit logs, DLP, and key management.
- Production observability, SLO alerts, and incident response playbooks.
- A larger evaluation set, manual spot checks, and scenario-specific thresholds.
