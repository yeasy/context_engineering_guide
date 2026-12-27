# EnterpriseKnow 可运行最小实验

本实验用少量样本文档实现第 14 章的企业知识库问答案例，只依赖 Python 标准库，可在本地运行。它包括：

- 文档读取、元数据解析和分块。
- 混合检索：BM25 关键词检索，加上用词频向量近似的语义检索。
- 权限过滤：按部门隔离受限知识；文档开头没有写明 `department` 时拒绝载入。
- 上下文组装：控制上下文大小并保留来源。
- 带引用回答：只从纳入上下文的片段中抽取句子，并标注来源。检索块连同重叠部分最多 360 字。遇到跨块长句，先还原整句再组装上下文。若 900 字内放不下任何完整证据及来源，就拒答。
- 评估集回归：同时覆盖正例、否定提问、越权、冲突来源、信息缺失和无关问题。

## 快速运行

在仓库根目录执行：

```bash
python3 examples/enterprise_know/enterprise_know.py --query "差旅报销需要在多久内提交？"
```

输出应包含 `answer`、`behavior`、`context` 和 `results` 字段。`answer` 应说明差旅报销须在行程结束后 30 天内提交，`results[0].source` 应指向命中的制度文档。

用不同部门的身份问同一个问题，可以检查权限过滤：

```bash
python3 examples/enterprise_know/enterprise_know.py --query "生产数据库访问需要什么审批？" --department hr
python3 examples/enterprise_know/enterprise_know.py --query "生产数据库访问需要什么审批？" --department engineering
```

第一条命令应拒绝回答并返回空 `results`；第二条命令应命中 `security_access.md`，并说明生产数据库访问需要堡垒机、MFA 和已批准工单。两者对比，可以确认检索和回答都遵守部门权限。

运行评估集：

```bash
python3 examples/enterprise_know/enterprise_know.py --eval
python3 -m unittest examples/enterprise_know/test_enterprise_know.py
```

评估通过时，`--eval` 输出应包含 `passed: true`，并且 `source_hit_rate`、`answer_term_hit_rate` 与 `source_precision` 都为 `1.0`。任一用例失败时，命令返回非零状态。

应当回答的用例用三个字段约束来源：

- `expected_sources`：必须检索到的来源。
- `allowed_sources`：允许检索和引用的来源，未填写时等于 `expected_sources`。
- `forbidden_sources`：禁止检索和引用的来源。

检索到的片段列在 `actual_sources` 中，实际纳入上下文的片段列在 `included_sources` 中。回答只能引用后者，片段编号须完全一致。`required_terms` 中的数值连同单位一起核对，例如“130 天”不能匹配“30 天”。

每个用例的报告都有 `failure_reason`，说明失败原因：缺少关键词、来源不符、越权命中、引用了不允许的来源，或作答与拒答不符合预期。`missing_terms`、`actual_sources`、`cited_sources` 等字段给出对应的明细。评测分别检查检索结果和 `actual_behavior`（作答 `answer`、拒答 `abstain` 或预算不足 `budget_exceeded`）。零召回不能证明系统拒答。

## 文件说明

| 文件 | 作用 |
|------|------|
| `enterprise_know.py` | 本地 RAG 管道、检索器、答案生成和评估入口 |
| `sample_docs/` | 示例知识库文档，含简单 ACL 元数据 |
| `eval_set.jsonl` | 最小回归评估集 |
| `test_enterprise_know.py` | 单元测试，覆盖检索、ACL、引用和评估 |

## 生产化差距

为便于阅读，实验省略了许多生产环境必需的部分。真实系统还需要替换或补齐：

- 领域嵌入模型、重排序模型和持久化向量库。
- 文档解析流水线、版本化索引和回滚流程。
- 租户级权限系统、审计日志、DLP 和密钥管理。
- 线上可观测性、SLO 告警和事故响应手册。
- 更大的评估集、人工抽检和分场景阈值。
