# 附录 E：快变事实核验表

> `verified_at`: 2026-12-21 · `expires_at`: 2027-01-20 · `ttl_days`: 30

本表是模型名称、可用性、上下文窗口、价格、协议和运行时等高波动事实的单一快照。正文只说明稳定的选型方法；需要具体型号或数值时链接到这里。到期后必须重新打开官方入口核验，不得只改日期。

## E.1 当前模型快照

<!-- volatile-status: id=openai-models status=current -->
<!-- volatile-status: id=anthropic-models status=current -->
<!-- volatile-status: id=google-models status=current -->

| 厂商 | 当前官方状态 | 上下文工程含义 | 官方入口 |
| --- | --- | --- | --- |
| OpenAI | 当前模型目录的旗舰区列出四款：**GPT-6.3 Astra（`gpt-6.3-astra`，2026-12-11 发布）** 是面向复杂编码、视觉设计与研究的旗舰，标准短上下文价为 $8/$40（每百万输入/输出 Token）；**GPT-6.2 Sol（`gpt-6.2-sol`，2026-11-17 发布）** 面向日常编码与大规模智能体，$2/$10；**GPT-6 Luna（`gpt-6-luna`，2026-09-22 发布）** 面向成本敏感的大批量任务，$0.10/$0.50；**GPT-6.1 Terra（`gpt-6.1-terra`，2026-10-26 发布）** 面向视觉推理、精确电脑操作与自然写作，$1/$5。四者上下文窗口均为 1,050,000、最大输出 128K。GPT-6.2 Astra（`gpt-6.2-astra`，2026-11-17 发布）与更早的 GPT-6 Astra（`gpt-6-astra`，2026-09-03 发布，$10/$50）、GPT-6 Sol（`gpt-6-sol`，2026-09-22 发布）与 GPT-6.1 Sol（`gpt-6.1-sol`，2026-09-29 发布，均为 $2/$10）已退出旗舰区，仍在完整目录中。2026-10-06 起 API 用量档位由五档简化为 Build、Launch、Grow 三档。上一代 GPT-5.6 Sol（标准短上下文价 $5/$30）、GPT-5.6 Terra 与 GPT-5.6 Luna 仍在目录中，2026-07-09 的 API changelog 记录三者已发布到 Responses、Chat Completions 和 Batch API。**GPT-5.3-Codex 已于 2026-10-01 宣布弃用**，2027-04-01 从 API 下线，官方推荐替代为 `gpt-6.2-sol`；它的上下文窗口为 400K、最大输出 128K。 | 新项目按 GPT-6.3 Astra、GPT-6.2 Sol、GPT-6.1 Terra、GPT-6 Luna 的能力与成本边界选型，并用具体模型 ID、账号层级和实际区域做上线前回归；仍在用 GPT-5.3-Codex 的编码智能体按弃用计划安排迁移。 | [OpenAI Models](https://developers.openai.com/api/docs/models), [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [GPT-6.2 Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra), [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol), [GPT-6 Astra](https://developers.openai.com/api/docs/models/gpt-6-astra), [GPT-6.1 Sol](https://developers.openai.com/api/docs/models/gpt-6.1-sol), [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra), [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna), [GPT-5.6 Sol](https://developers.openai.com/api/docs/models/gpt-5.6-sol), [GPT-5.6 Terra](https://developers.openai.com/api/docs/models/gpt-5.6-terra), [GPT-5.6 Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna), [API changelog](https://developers.openai.com/api/docs/changelog), [Deprecations](https://developers.openai.com/api/docs/deprecations), [GPT-5.3-Codex](https://developers.openai.com/api/docs/models/gpt-5.3-codex) |
| Anthropic | 官方模型总览的当前阵容是 **Claude Fable 5.2、Claude Opus 5.6、Claude Sonnet 5.6 与 Claude Haiku 5.5**。**Claude Fable 5.2（`claude-fable-5-2`）于 2026-11-09 发布**（$8/$40、1M 上下文、128K 输出，面向高难度推理和长周期智能体任务），接替 Fable 5.1。**Claude Haiku 5.5（`claude-haiku-5-5`）于 2026-10-07 发布**，面向大批量、低延迟任务（1M 上下文、128K 输出；提示不超过 100,000 Token 时 $0.10/$0.50，超过时 $0.50/$2.50）。**Claude Opus 5.6（`claude-opus-5-6`，$4/$20）与 Claude Sonnet 5.6（`claude-sonnet-5-6`，$2/$10）于 2026-12-21 发布**，均为 1M 上下文、128K 输出，官方建议不确定选哪个时从 Opus 5.6 开始；Claude Opus 5.5（`claude-opus-5-5`，2026-09-22 发布）与 Claude Sonnet 5.5（`claude-sonnet-5-5`，2026-09-28 发布）随之移入 Legacy，单价与 5.6 相同；2026-09-01 发布的 Claude Fable 5.1（`claude-fable-5-1`）已随 Fable 5.2 发布移入 Legacy。Claude Mythos 5.2、Mythos 5.1 与 Mythos 5 在定价页标注 limited availability，非普遍可用：三者（Mythos 5.2 即 `claude-mythos-5-2`，与 Fable 5.2 同日发布）现均只向通过 Anthropic 验证计划（如 Cyber Verification Program）的组织开放；Mythos 5.1 与 Mythos 5 发布时仅面向 Project Glasswing 获批客户受限开放。Claude Fable 5 曾恢复全球访问，现已移入 Legacy；2026-07-24 发布的 Claude Opus 5 与面向所有套餐和 API 发布的 Claude Sonnet 5 也已随 5.5 发布移入 Legacy。官方标为 Legacy 的型号现为 **Fable 5.1、Fable 5、Opus 5.5、Sonnet 5.5、Opus 5、Opus 4.8、Opus 4.7、Opus 4.6、Sonnet 5、Sonnet 4.6 与 Haiku 4.5**（仍可用，但建议迁移）；Opus 4.5 已于 2026-11-23 宣布弃用，将于 2027-01-22 在 Claude API 上退役；Sonnet 4.5 已于 2026-09-30 宣布弃用，并于 2026-11-30 在 Claude API 退役。 | 访问状态必须和能力规格同时核验；不得沿用已撤销的暂停公告，也不能把 Mythos 5 写成全面可用；**不要再把 Opus 4.8、Opus 5 或 Opus 5.5 写成当前旗舰或推荐起点**，它们的价格和窗口没变，变的是在官方目录中的位置；**同理不要再把 Fable 5 写成当前最强推理档**，该位置已是 Fable 5.2，Fable 5.1 同样已是 Legacy。Mythos 系列的受限状态在定价页和模型总览的 All models 表中标注，模型总览的 Latest models 区不列，核验时两页都要看。 | [Claude Models](https://platform.claude.com/docs/en/models/overview), [Release notes](https://platform.claude.com/docs/en/release-notes/overview), [Fable 5 access restored](https://www.anthropic.com/news/redeploying-fable-5), [Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5), [Claude context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows), [Claude Pricing](https://platform.claude.com/docs/en/about-claude/pricing) |
| Google | 官方模型页的 Gemini 4 系列中，在用的推理模型有四款，均为 1M 上下文（Live 系列另计）：**Gemini 4 Carbon（`gemini-4-carbon`，2026-11-10 GA）** 是能力最强的推理模型，不提供免费层，付费层为 $4/$20（$2/$10 介绍价已于 2026-11-30 结束）；**Gemini 4 Neon（`gemini-4-neon`，2026-11-18 GA）** 面向需要快速完成的复杂任务，不提供免费层，付费层 $3/$15；**Gemini Helium（`gemini-helium`，2026-12-18 GA，型号 ID 不带 4）** 接替 Hydrogen，面向大批量任务、并行子智能体和日常复杂任务，免费层可用，付费层 $1.50/$7.50；**Gemini 4 Hydrogen（`gemini-4-hydrogen`，2026-11-12 GA）** 仍可用，价格与 Helium 相同，官方提供迁移到 Helium 的指南。**Gemini 4 Argon（`gemini-4-argon`，2026-10-13 GA）** 已于 2026-12-01 宣布弃用，2026-12-15 起，既有项目的请求自动转到 `gemini-4-carbon` 并按其价格计费，新项目不能再调用。**Gemini 3.8 Flash（`gemini-3.8-flash`，2026-09-02 GA）** 现标为上一代 Flash（Stable），输入上限 1,048,576 Token、输出上限 65,536 Token；其下 3.6 Flash（2026-07-21 GA）为 Stable；3.7 Flash 与 `gemini-3.5-flash` 已于 2026-10-08 弃用，不再能在 Google AI Studio 中选择，API 请求分别自动转到 3.8 Flash 与 3.6 Flash（端点不关停）。Preview 的 `gemini-3.1-pro-preview` 仍在目录中，I/O 上预告的 3.5 Pro 至今未进入目录。 | 固定稳定模型 ID，并在迁移时重新检查 Token 上限、弃用状态和区域可用性。 | [Gemini 4 Carbon](https://aistudio.google.com/docs/models/gemini-4-carbon), [Gemini 4 Neon](https://aistudio.google.com/docs/models/gemini-4-neon), [Gemini 4 Argon](https://aistudio.google.com/docs/models/gemini-4-argon), [Gemini Helium](https://aistudio.google.com/docs/models/gemini-helium), [Gemini 4 Hydrogen](https://aistudio.google.com/docs/models/gemini-4-hydrogen), [Gemini 3.8 Flash](https://aistudio.google.com/docs/models/gemini-3.8-flash), [Gemini 3.5 Flash](https://aistudio.google.com/docs/models/gemini-3.5-flash), [Gemini API changelog](https://aistudio.google.com/docs/changelog) |

## E.2 冲突记录

<!-- volatile-status: id=openai-gpt-5-6-availability status=resolved-conflict -->
<!-- volatile-status: id=anthropic-fable-access status=resolved-conflict -->

| 主题 | 旧来源 | 新来源 | 处置 |
| --- | --- | --- | --- |
| GPT-5.6 API 可用性 | OpenAI 在 2026-06-26 的[预览公告](https://openai.com/index/previewing-gpt-5-6-sol/)中说明 Sol、Terra、Luna 仅向少量受信合作方开放，这是发布初期的旧快照。 | 后续的 [2026-07-09 API changelog](https://developers.openai.com/api/docs/changelog)明确记录三者已发布到 Responses、Chat Completions 和 Batch API；当前[模型目录](https://developers.openai.com/api/docs/models)仍收录三款模型，当前[可用性说明](https://help.openai.com/en/articles/20001354)也列出 OpenAI API 可用 Sol、Terra 和 Luna。 | 标记为 `resolved-conflict`；当前 API 状态以后续带日期的 API 发布记录和当前目录为准，取代旧的预览公告，同时保留旧公告说明时序。ChatGPT 的套餐资格和渐进发布仍按当前帮助页与实际账号核验。 |
| Claude Fable 5 / Mythos 5 访问状态 | Anthropic 在 2026-06-12 发布过[暂停访问公告](https://www.anthropic.com/news/fable-mythos-access)。 | 恢复公告说明，一组美国机构对 Mythos 5 的访问先行恢复，Fable 5 自 2026-07-01 起[恢复全球访问](https://www.anthropic.com/news/redeploying-fable-5)；当前模型文档明确 Mythos 5 非普遍可用，只向通过 Anthropic 验证计划的组织受限开放（发布时仅面向 Project Glasswing 获批客户）。 | 标记为 `resolved-conflict`；正文采用当前来源，同时保留当时的恢复范围，避免维护者误把中间状态或旧暂停公告当成当前状态。 |

## E.3 其他快变事实入口

| 类别 | 权威入口 | 编辑要求 |
| --- | --- | --- |
| 模型价格与缓存 | OpenAI、Anthropic、Google 官方 pricing | 成本示例必须标明模型 ID、区域、缓存和批处理假设，不把示例收益写成保证。 |
| MCP 与工具运行时 | [MCP Specification](https://modelcontextprotocol.io/specification), [MCP Roadmap](https://blog.modelcontextprotocol.io/posts/2026-mcp-roadmap/) | 记录实际解析到的规范版本；字段与该版本绑定。 |
| Agent SDK 与编码智能体 | 各厂商官方开发者文档 | 不把某产品的内部实现写成跨平台规律。 |
| Benchmark 与评估 | 官方论文和 benchmark 仓库 | 记录日期、数据集、配置和失败样例；不把单一榜单的名次当作生产效果的保证。 |

## E.4 更新规则

1. E.1 和 E.2 的每个主题都附有状态标记（`current` 或 `resolved-conflict`）。官方来源出现尚未消解的分歧时，先核验，再更新正文。
2. 表头记录整表最近一次全量核验日期与 30 天复核周期；个别条目可能在此期间随官方公告先行更新，最新状态以对应官方入口为准。
3. 有冲突时保留新旧官方来源、时间顺序和处置理由。只有能解释冲突的新证据才可标记为 `resolved-conflict`。
4. 更新本表时同步检查 [2.4 主流模型的上下文能力对比](../02_llm_basics/2.4_model_comparison.md)，避免正文复制过期参数。
