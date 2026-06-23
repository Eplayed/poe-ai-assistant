# 《流放AI助手》架构设计

最后更新：2026-06-23

## 1. 结论

建议现在开始搭建 `poe-ai-assistant` 产品项目。

不是继续把 `agents-cli-learn` 打磨成完整企业级生产模板后再开始，也不是把 AI 能力直接塞进 `p2-database`。

三个项目的边界如下：

| 项目 | 职责 | 不负责 |
|---|---|---|
| `p2-database` | 抓取、清洗、聚合 PoE2 数据，生成 JSON/Markdown/OSS 产物 | AI 问答、Agent、Prompt、RAG 编排 |
| `agents-cli-learn` | 学习和沉淀通用 Agent 工程能力 | 绑定具体游戏产品形态 |
| `poe-ai-assistant` | 面向用户的 PoE2 AI 助手产品 | 原始数据抓取、通用 Agent 教程沉淀 |

## 2. 为什么不等企业级完整后再做

`agents-cli-learn` 已具备 0.1 产品底座需要的能力：

- FastAPI 服务。
- LangGraph StateGraph + ToolNode Agent 循环。
- MCP 工具协议和配置化工具加载。
- NDJSON 流式输出。
- SQLite 会话持久化。
- AsyncSqliteSaver Checkpoint。
- recursion_limit、max_tokens、timeout。
- Bearer Token 与 ContextVar。
- HITL 危险工具确认。
- Langfuse tracing、Token 统计。
- eval/cases.jsonl 和 pytest 测试。
- Skills 与 RAG 模块。

继续补企业级能力会延迟产品验证。当前更重要的是用真实 PoE2 数据做一个可用 Demo。

## 3. 为什么不能只做 RAG

PoE2 助手的数据分两类。

结构化数据：

- 天梯玩家。
- 职业分布。
- 技能使用率。
- 装备使用人数。
- 经济价格。
- 国服行情样本。
- 技能/装备查 BD 索引。

这类问题应该走工具查询，不应该让大模型自由生成。

非结构化数据：

- 攻略帖子。
- 新闻详情。
- 补丁说明。
- Boss 机制。
- 终局清单。
- 剧情地图说明。

这类内容适合 RAG 检索后生成。

因此 0.1 架构应采用：

```text
RAG + 结构化工具查询 + Agent 路由
```

## 4. 总体架构

```mermaid
flowchart TD
    U["用户问题"] --> UI["Web UI / 小程序入口"]
    UI --> API["poe-ai-assistant API"]
    API --> AG["PoE Agent Router"]

    AG -->|数据类问题| TOOLS["PoE Tools"]
    AG -->|知识类问题| RAG["PoE RAG Retriever"]
    AG -->|组合问题| BOTH["Tools + RAG"]

    TOOLS --> JSON["p2-database release JSON"]
    RAG --> VDB["Local ChromaDB"]
    VDB --> DOCS["p2-database docs/news/patch/guide"]
    BOTH --> JSON
    BOTH --> VDB

    TOOLS --> LLM["LLM Summary"]
    RAG --> LLM
    BOTH --> LLM
    LLM --> ANS["带来源回答"]
    ANS --> UI
```

## 5. 数据源设计

第一阶段只读取本地 release 数据，不直接依赖 OSS。

默认数据根目录：

```text
/Users/zhangyajun/Documents/project/p2-database/translated-data/release
```

优先接入的数据：

| 能力 | 数据文件 |
|---|---|
| 天梯趋势 | `ladder_analysis.json` |
| 技能/装备查 BD | `miniprogram_data/ladder_build_index.json` |
| 技能/装备详情 | `miniprogram_data/ladder_build_details/*.json` |
| 玩家详情 | `players/*.json` |
| 经济摘要 | `miniprogram_data/economy_digest.json` |
| 国服行情 | `miniprogram_data/cn_market_digest.json` |
| 补丁资料 | `patch-0.5/*.json` |
| 新闻 | `news_caimogu.json`、`news_detail/*.json` |
| 剧情地图 | `miniprogram_data/story_guides.json` |

历史 starter 数据暂不作为主推荐来源，只可作为 RAG 参考资料。

## 6. 0.1 模块设计

```text
poe-ai-assistant/
├── apps/
│   ├── api/                 # 后端服务，后续实现
│   └── web/                 # 前端页面，后续实现
├── docs/
│   ├── ARCHITECTURE.md
│   ├── ROADMAP.md
│   ├── PROJECT-LOG.md
│   └── adr/
├── knowledge/               # 后续生成的 RAG 文档快照
├── evals/                   # 后续 PoE 问答评测集
└── README.md
```

当前只创建文档，不创建运行代码。

## 7. 后端建议

确认后优先使用：

- Python。
- FastAPI。
- LangGraph。
- LangChain Chroma。
- ChromaDB。
- sentence-transformers / BGE 中文 embedding。
- OpenAI-compatible LLM API。

原因：

1. 能最大复用 `agents-cli-learn` 的学习成果。
2. 面试时能讲清 Agent 工程能力。
3. RAG 和 Tool Use 可以统一接到 LangGraph Agent。

## 8. 前端建议

0.1 不做复杂后台，先做一个可演示的工作台：

- 左侧：问题输入和示例问题。
- 中间：AI 回答。
- 右侧：数据来源、工具调用轨迹、引用片段。
- 底部：成本、耗时、检索命中信息。

先服务验证，不做完整小程序接入。

## 9. 工具设计

第一批 PoE tools：

| 工具名 | 输入 | 输出 |
|---|---|---|
| `get_ladder_summary` | 无或 league | 职业分布、热门技能、热门装备 |
| `search_skill_builds` | 技能名 | 使用人数、职业分布、详情路径、代表玩家 |
| `search_equipment_builds` | 装备名 | 使用人数、职业分布、相关技能、代表玩家 |
| `get_economy_summary` | 可选分类/物品名 | 核心汇率、价格、更新时间 |
| `get_patch_info` | 关键词 | 0.5 资料摘要 |

这些工具先直接读取 JSON 文件，不需要数据库。

## 10. RAG 设计

RAG 只处理非结构化文本。

第一批文档来源：

```text
p2-database/docs/*.md
p2-database/base-data/starter/agent_posts/*.md
p2-database/translated-data/release/news_detail/*.json
p2-database/translated-data/release/patch-0.5/*.json
p2-database/translated-data/release/miniprogram_data/story_guides.json
```

Embedding 建议：

1. 0.1：`BAAI/bge-small-zh-v1.5`
2. 后续：`BAAI/bge-m3`

向量库：

1. 0.1：ChromaDB 本地持久化。
2. 后续：Qdrant，用于更大数据和 metadata filter。

## 11. 回答原则

所有回答必须遵守：

1. 先说明数据来源和更新时间。
2. 结构化数据必须来自工具结果。
3. RAG 内容必须标注引用。
4. 不知道就说知识库暂无资料。
5. 不做无来源强推荐。
6. 经济价格必须提醒来源和时效。
7. BD 建议必须强调来自当前样本，不等于唯一最优。

## 12. 0.1 验收标准

0.1 完成时应能回答：

1. 当前热门职业有哪些？
2. 某个技能常见于哪些职业？
3. 某件装备有哪些真实玩家在用？
4. 当前神圣石/崇高石比例是多少？
5. 0.5 版本某个机制是什么？
6. 某个 Boss 机制怎么打？
7. 基于某技能，推荐几个真实玩家 BD 参考。
8. 给出答案来源、更新时间和工具调用轨迹。

## 13. 暂不做

0.1 暂不做：

- 用户登录体系。
- 多租户权限。
- OSS 在线同步。
- 小程序正式接入。
- 全本地 LLM。
- GraphRAG。
- 自动爬虫调度。
- 付费系统。
- 企业级监控大盘。

这些等 0.1 验证用户价值后再补。
