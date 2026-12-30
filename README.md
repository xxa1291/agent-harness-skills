# Agent Harness Skills

用三个中文 Skill 建立和维护软件项目的知识库。新项目从需求问答开始，已有项目从代码和文档开始。

- [project-init](skills/project-init/SKILL.md) 梳理需求和架构，在 `AGENTS.md` 中明确各模块的技术文档路径，优先复用已有文件。
- [knowledge-orchestrator](skills/knowledge-orchestrator/SKILL.md) 按任务选读文档，追踪跨仓库接口影响，评估知识库健康度。
- [knowledge-maintenance](skills/knowledge-maintenance/SKILL.md) 对照实现和需求检查文档。默认巡检只读，明确要求同步才修改文档。

## DeepSeek Harness（DSH）

在「插件」中选择从 Git 仓库安装，填写仓库根地址：

```text
https://github.com/xxa1291/agent-harness-skills.git
```

若旧任务提示缺少组合包，请新建安装任务，选择最新 main。启用 agent-harness-skills 后，在新会话中查看技能列表，检查上面的三个名称。工作区或个人目录中已有同名技能时，请先核对来源。

根目录 package.json 通过 dsh.bundle.patch 加载 cordis.patch.yml。入口 index.mjs 使用宿主的文件系统技能提供程序，只注册随包分发的 skills/，不改写用户目录。需要提供 skills 服务和 @deepseek-ai/dsh-skill-filesystem 的 DSH 环境。已用 0.2.2-rc.5 和 0.3.0-rc.4 的官方组件验证注册与读取，未覆盖所有桌面端版本。

维护者可在仓库根目录执行 `npm install --ignore-scripts` 和 `npm test` 验证三个技能及引用资源。用户通过 DSH 安装时无需手动执行这些命令。

## Codex 插件市场

在支持本地插件市场的桌面端，打开「插件 → 添加 → 添加插件市场」，填写下面的仓库地址。

```text
https://github.com/xxa1291/agent-harness-skills.git
```

添加后进入「浏览目录」，选择市场 **Agent Harness Skills**，找到 **Agent Harness** 并安装。一个插件包含上述三个技能。已有同名个人技能时，建议只启用一套以免重复。

也可在支持 plugin 命令的 Codex CLI 中执行：

```sh
codex plugin marketplace add xxa1291/agent-harness-skills
codex plugin add agent-harness@agent-harness-skills
```

## 单独安装技能

下载仓库，分别将 `skills/` 下的三个完整子目录放入所用客户端支持的技能目录，保留各自的全部子目录。也可以让支持读取文件的 Agent 直接阅读对应的 SKILL.md 和引用文件，再指定目标项目。不同客户端的调用语法可能不同。

## 开始使用

在目标项目中选择对应技能，再输入任务。例如

> $project-init 我想做一个设备预约系统。每轮问我一个问题，确认方案后再生成文档。

> $knowledge-orchestrator 如果调整附件下载接口，哪些前后端调用会受影响？请只读分析并列出验证场景。

> $knowledge-maintenance 只读检查本次变更，列出过时文档和需要我判断的业务冲突。

参考 [完整示例](examples/usage.md)、[知识库模板](skills/project-init/references/layout.md) 和 [维护判定规则](skills/knowledge-maintenance/references/reconcile.md)。

## 范围

三个技能都从适用的 `AGENTS.md` 读取生效的文档导航，按入口文件所在目录解析相对链接，忽略注释中的历史入口。项目可自定目录和文件名。没有既定布局时，建议使用 `PRD.md`（需求）、`SPEC.md`（设计）、`PLAN.md`（计划）、`ACCEPTANCE.md`（验收）和 `BOUNDARY.md`（边界）。各模块标题下直接展示正文，不生成模块索引。可选用 Superpowers 的 brainstorming 辅助访谈。三个技能也能独立使用，不包含开发执行器、定时调度器或自动发布流程。

## 维护

编辑根目录 `skills/` 中的源文件，执行 `python scripts/sync_skills.py` 更新插件副本。发布前执行 `python scripts/sync_skills.py --check` 验证内容一致，并在插件内容变化时更新 [plugin.json](plugins/agent-harness/plugin.json) 的版本。移除旧文件时需手动检查两处目录，脚本不会自动删除文件。
