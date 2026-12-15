# EnterpriseKnow: A Minimal Runnable Experiment

This directory implements the enterprise knowledge base question-answering example from Chapter 14 as an experiment you can run locally. It uses only the Python standard library and a small set of sample documents to demonstrate the complete workflow:

- Document ingestion, metadata parsing, and chunking.
- Hybrid retrieval: sparse retrieval with BM25 + a local approximation of vector similarity.
- Access control: restrict access to sensitive knowledge by department.
- Context assembly: limit context size and preserve sources.
- Answers with citations: generate answers using only retrieved passages.
- Regression evaluation: cover positive cases, negatively phrased questions, unauthorized access, conflicting sources, missing information, and unrelated questions.

## Quick Start

Run the commands from the [repository root](https://github.com/yeasy/context_engineering_guide). The sample documents are in Chinese, so the queries use the original Chinese wording. The first asks how soon a traveler must submit an expense claim.

```bash
python3 examples/enterprise_know/enterprise_know.py --query "差旅报销需要在多久内提交？"
```

The output should include the `answer`, `context`, and `results` fields. The `answer` field should state that travel expense claims must be submitted within 30 days after the trip ends. `results[0].source` should point to the matching policy document.

To test access control, ask the same question as a member of two different departments. The query asks which approvals are required to access the production database.

```bash
python3 examples/enterprise_know/enterprise_know.py --query "生产数据库访问需要什么审批？" --department hr
python3 examples/enterprise_know/enterprise_know.py --query "生产数据库访问需要什么审批？" --department engineering
```

The first command should decline to answer and return an empty `results` array. The second should retrieve `security_access.md` and explain that production database access requires a bastion host, MFA, and an approved ticket. This comparison verifies that both retrieval and answer generation enforce departmental access restrictions.

Run the evaluation suite:

```bash
python3 examples/enterprise_know/enterprise_know.py --eval
python3 -m unittest examples/enterprise_know/test_enterprise_know.py
```

When the evaluation passes, the `--eval` output should include `passed: true`, and `source_hit_rate`, `answer_term_hit_rate`, and `source_precision` should all be `1.0`. For cases that require an answer, `expected_sources` lists the sources that retrieval must find. `allowed_sources` lists the sources the system may retrieve and cite in its answer. If omitted, it defaults to `expected_sources`. `forbidden_sources` explicitly lists sources that retrieval must exclude. The command returns a nonzero exit status if any case fails. Each case report includes `missing_terms`, `actual_sources`, `unexpected_sources`, `forbidden_retrieved_sources`, `cited_sources`, fields that identify contamination of the evidence used in the answer, and `failure_reason`. These fields help distinguish missing key terms, source mismatches, unauthorized retrieval, answer contamination, and failures to decline an answer.

## Files

| File | Purpose |
|------|------|
| `enterprise_know.py` | Local RAG pipeline, retriever, answer generation, and evaluation entry point |
| `sample_docs/` | Sample knowledge base documents with simple ACL metadata |
| `eval_set.jsonl` | Minimal regression evaluation set |
| `test_enterprise_know.py` | Unit tests covering retrieval, ACLs, citations, and evaluation |

## Gaps to Address Before Production

This experiment is deliberately small and transparent to illustrate the interface boundaries discussed in Chapter 14. A production system would need to replace or add the following components:

- Domain-specific embedding models, rerankers, and a persistent vector database.
- A document parsing pipeline, versioned indexes, and rollback procedures.
- Tenant-level access control, audit logs, DLP, and key management.
- Production observability, SLO alerts, and incident response playbooks.
- A larger gold-standard evaluation set, manual spot checks, and scenario-specific thresholds.
