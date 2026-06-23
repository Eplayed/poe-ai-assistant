# poe-ai-assistant

《流放AI助手》产品项目。

本项目不是新的数据爬虫项目，也不是单纯的 Agent 学习项目。它的定位是把两个已有资产组合成一个可用产品：

- `agents-cli-learn`：Agent / RAG / MCP 技术底座。
- `p2-database`：Path of Exile 2 数据抓取、清洗和发布资产。

## 当前阶段

当前已完成 M1 初版：本地 `p2-database` release 数据读取层 + Vue Web Demo 骨架。

## 产品目标

先做一个低成本、可演示、可面试讲、后续能接公众号和小程序流量的 PoE2 AI 助手。

0.1 版本优先回答三类问题：

1. 数据类问题：技能使用率、装备使用情况、职业分布、经济行情。
2. 知识类问题：补丁机制、Boss、终局清单、新闻、攻略说明。
3. 组合类问题：基于真实玩家数据和知识库，给出带来源的解释和建议。

## 核心原则

1. 不让大模型凭空猜游戏数据。
2. 结构化数据优先走工具查询，非结构化资料走 RAG。
3. 每个回答都尽量带来源、更新时间和数据范围。
4. 先做 0.1 可用产品，不追求一开始企业级完整架构。
5. `p2-database` 继续只负责数据，`poe-ai-assistant` 只负责 AI 产品和问答体验。

## 推荐阅读顺序

1. [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
2. [docs/ROADMAP.md](docs/ROADMAP.md)
3. [docs/PROJECT-LOG.md](docs/PROJECT-LOG.md)
4. [docs/adr/0001-project-boundary.md](docs/adr/0001-project-boundary.md)
5. [docs/adr/0002-rag-plus-tools.md](docs/adr/0002-rag-plus-tools.md)

## 相关项目

```text
/Users/zhangyajun/Documents/project/agents-cli-learn
/Users/zhangyajun/Documents/project/p2-database
/Users/zhangyajun/Documents/project/poe-ai-assistant
```

## 0.1 已确认方向

2026-06-23 已确认：

1. 0.1 版本先做 Web 问答 Demo，暂不接小程序。
2. 后端复用 `agents-cli-learn` 的 FastAPI + LangGraph 技术结构。
3. Web 页面使用 Vue 框架，采用组件化方式开发。
4. 数据先读取本地 `p2-database/translated-data/release`，暂不接 OSS。
5. 0.1 版本使用云端 LLM，Embedding 和向量库后续本地化。

## 当前已完成

- FastAPI 后端骨架。
- `p2-database` release 只读数据服务。
- 数据摘要接口。
- 天梯摘要接口。
- 技能/装备查 BD 搜索接口。
- 经济摘要接口。
- Vue + TypeScript 组件化前端骨架。

## 本地运行

### 1. 后端

```bash
cd /Users/zhangyajun/Documents/project/poe-ai-assistant/apps/api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

检查：

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/api/v1/data/summary
```

### 2. 前端

```bash
cd /Users/zhangyajun/Documents/project/poe-ai-assistant/apps/web
npm install
npm run dev
```

访问：

```text
http://127.0.0.1:5173
```

### 3. 配置数据目录

默认读取：

```text
/Users/zhangyajun/Documents/project/p2-database/translated-data/release
```

如需修改，复制 `.env.example` 为 `.env` 并调整：

```bash
cp .env.example .env
```

## 当前 API

```text
GET /health
GET /api/v1/data/summary
GET /api/v1/data/ladder
GET /api/v1/data/skills/search?q=能量
GET /api/v1/data/equipment/search?q=戒指
GET /api/v1/data/economy
```
