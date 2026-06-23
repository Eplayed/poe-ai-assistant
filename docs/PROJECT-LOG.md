# 项目记录

## 2026-06-23：创建架构设计骨架

背景：

用户已有两个项目：

1. `/Users/zhangyajun/Documents/project/agents-cli-learn`
2. `/Users/zhangyajun/Documents/project/p2-database`

本次讨论的问题：

是否应该继续完善 `agents-cli-learn` 到企业级生产项目，还是基于它和 `p2-database` 开始搭建《流放AI助手》。

判断：

应该创建独立产品项目 `poe-ai-assistant`。

理由：

1. `agents-cli-learn` 已具备 0.1 需要的 Agent/RAG/MCP 工程底座。
2. `p2-database` 已有真实 PoE2 数据资产，包括天梯、BD、经济、新闻、补丁和剧情地图。
3. 当前最重要的是验证产品价值，而不是继续抽象企业级模板。
4. 独立项目可以保持边界清晰，避免污染已有学习项目和数据项目。

已创建：

```text
/Users/zhangyajun/Documents/project/poe-ai-assistant
├── README.md
└── docs/
    ├── ARCHITECTURE.md
    ├── ROADMAP.md
    ├── PROJECT-LOG.md
    └── adr/
        ├── 0001-project-boundary.md
        └── 0002-rag-plus-tools.md
```

当前状态：

只做架构设计和记录，尚未写业务代码。

下一步：

等待用户确认架构。

## 2026-06-23：确认 0.1 技术方向

用户确认：

1. 0.1 版本先做 Web 问答 Demo，暂不接小程序。
2. 后端复用 `agents-cli-learn` 的 FastAPI + LangGraph 技术结构。
3. Web 页面使用 Vue 框架，采用组件化开发。
4. 数据先读取本地 `/Users/zhangyajun/Documents/project/p2-database/translated-data/release`，暂不接 OSS。
5. 0.1 使用云端 LLM。

下一步进入 M1：数据读取层。

## 2026-06-23：完成 M1 初版骨架

已完成：

1. FastAPI 后端骨架。
2. `P2DataService` 只读适配 `p2-database/translated-data/release`。
3. 数据摘要、天梯摘要、技能搜索、装备搜索、经济摘要 API。
4. Vue + TypeScript 前端骨架。
5. 前端拆分为数据概览、工具搜索、问答工作台、来源面板组件。

设计原则：

- 当前阶段只读本地 release JSON。
- 不复制 `p2-database` 数据。
- 不在 M1 做 Agent 编排。
- 后续 M2 将这些数据读取能力封装为 PoE Tools。

验证：

- 后端 `pytest tests -v` 通过，2 个测试。
- 后端 `/health`、`/api/v1/data/summary`、`/api/v1/data/skills/search` 已能返回真实 release 数据。
- 前端 `npm run build` 通过。
- Web 页面已通过浏览器验证，能展示样本玩家、技能索引、装备索引、经济物品等真实数据。
- 验证结束后已停止本地 `8000` / `5173` 服务。
