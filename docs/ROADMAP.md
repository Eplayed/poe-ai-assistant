# 路线图

最后更新：2026-06-23

## M0：架构确认

目标：确认产品边界、技术路线和 0.1 范围。

交付：

- README。
- ARCHITECTURE。
- ADR。
- ROADMAP。
- PROJECT-LOG。

状态：已完成。

## M1：数据读取层

目标：只读方式接入 `p2-database` 本地 release 数据。

任务：

1. 配置 `P2_DATABASE_RELEASE_DIR`。
2. 读取 `ladder_analysis.json`。
3. 读取 `ladder_build_index.json`。
4. 按 `detailPath` 读取 `ladder_build_details/*.json`。
5. 读取 `economy_digest.json` 和 `cn_market_digest.json`。
6. 给每个读取器加最小测试。

验收：

- 能在命令行输出职业分布、热门技能、热门装备、核心汇率。
- 数据文件不存在时给出清晰错误。

状态：已完成（初版）。

## M2：PoE Tools

目标：把结构化数据封装成可被 Agent 调用的工具。

工具：

- `get_ladder_summary`
- `search_skill_builds`
- `search_equipment_builds`
- `get_economy_summary`
- `get_player_build_detail`

验收：

- 用户问技能、装备、经济时不走 RAG，而是走工具。
- 工具结果包含数据来源和更新时间。

## M3：PoE RAG

目标：构建本地 PoE 知识库检索。

任务：

1. 生成 `knowledge/poe/*.md` 快照。
2. 对 patch、news、story、agent_posts 做文本化。
3. 建 ChromaDB collection。
4. 实现重建索引脚本。
5. 实现 RAG 查询接口。

验收：

- 问补丁、Boss、攻略类问题时返回引用片段。
- 回答能标注来源文件。

## M4：Agent 路由

目标：让 Agent 能判断走工具、RAG 或组合。

任务：

1. 定义意图分类 prompt。
2. 接入 LangGraph。
3. 接入工具和 RAG retriever。
4. 输出工具轨迹和引用。
5. 增加循环限制和超时。

验收：

- 数据类问题走工具。
- 知识类问题走 RAG。
- 组合问题能先查工具再解释。

## M5：Web Demo

目标：做一个可演示页面。

界面：

- 问答输入。
- 示例问题。
- 回答正文。
- 来源与更新时间。
- 工具调用轨迹。
- 检索片段。

验收：

- 本地启动后可演示 8 个典型问题。
- 适合录屏和面试展示。

## M6：评测集

目标：避免 AI 助手胡说。

任务：

1. 建 `evals/poe_cases.jsonl`。
2. 先写 20 条问题。
3. 断言工具是否命中。
4. 断言回答是否包含来源。
5. 断言未知问题是否拒答。

验收：

- 每次改动可以跑基础评测。

## M7：用户验证

目标：用公众号/小程序真实流量验证价值。

方式：

- 收集真实问题。
- 人工挑选 30 个高频问题。
- 对比 AI 回答质量。
- 记录用户反馈。

验收：

- 明确哪些问题值得产品化。
- 明确哪些数据源缺失。

## 暂缓项

- 小程序正式接入。
- OSS 在线数据同步。
- 用户系统。
- 付费功能。
- 全本地模型。
- 企业级部署。
