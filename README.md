# Agent Harness Skills

用两个中文 Skill 建立和维护软件项目的知识库。新项目从需求问答开始，已有项目从代码和文档开始。

- [project-init](skills/project-init/SKILL.md) 梳理需求和架构，补齐项目根目录的 `AGENTS.md` 和 `agent_docs/`。已有文档优先引用。
- [knowledge-maintenance](skills/knowledge-maintenance/SKILL.md) 对照实现和需求检查文档。默认巡检只读，明确要求同步才修改文档。

## 使用

下载仓库，分别将 `skills/` 下的两个完整子目录放入所用客户端支持的技能目录，保留各自的 `references/`。也可以让支持读取文件的 Agent 直接阅读对应的 SKILL.md 和引用文件，再指定目标项目。不同客户端的调用语法可能不同。

在目标项目中任选一条开始：

> $project-init 我想做一个设备预约系统。每轮问我一个问题，确认方案后再生成文档。

> $knowledge-maintenance 只读检查本次变更，列出过时文档和需要我判断的业务冲突。

参考 [完整示例](examples/usage.md)、[知识库模板](skills/project-init/references/layout.md) 和 [维护判定规则](skills/knowledge-maintenance/references/reconcile.md)。

## 范围

功能设计放在 `agent_docs/specs/`，执行计划放在 `agent_docs/plans/`。可选用 Superpowers 的 brainstorming 辅助访谈。两个技能也能独立使用，不包含开发执行器、定时调度器或自动发布流程。
