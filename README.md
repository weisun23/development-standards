# 开发规范 Skill

适用于技术方案、跨模块改动、接口和数据模型设计、代码实现、规范审查及依赖选型。通用流程适用于各语言，Java、JavaScript、TypeScript、Python、Go、SQL 和 Shell 可按任务读取专项参考。已有项目以目标模块的真实版本、接口契约和项目约定为准。

## 安装与调用

通过有权访问本仓库的账号获取文件，将仓库根目录作为 `development-standards` 技能目录安装。目录内应包含 `SKILL.md` 和 `references/`。使用 CC Switch 时，也可通过本机导入管理已安装的技能。

- Codex 使用 `~/.codex/skills/development-standards/`，显式调用 `$development-standards`。
- Claude Code 使用 `~/.claude/skills/development-standards/`，显式调用 `/development-standards`。
- 自动调用由宿主根据任务与技能描述匹配。范围明确的小改动按项目和用户的全局规则执行。

示例：`$development-standards 先检查已有接口和可复用实现，为现有服务设计订单导出。只给方案。`

## 规则索引

- [SKILL.md](SKILL.md) 是技能入口，包含复用检查、改动边界和验证流程。
- [Java 规约](references/java.md) 包含阿里巴巴规约基线，以及命名、注释、日志和格式的定制默认。
- [JavaScript 与 TypeScript 规约](references/javascript-typescript.md) 包含模块、类型边界、异步处理和 Vue 兼容性。
- [Python 规约](references/python.md) 包含 PEP 8、PEP 257、运行时兼容、异常与验证。
- [Go 规约](references/go.md) 包含格式、接口、错误处理、上下文和测试。
- [SQL 规约](references/sql.md) 包含数据库版本、参数绑定、查询语义和迁移验证。
- [Shell 规约](references/shell.md) 包含解释器兼容、参数引用、退出状态和重复执行。
- [Spring Boot 与 MyBatis](references/spring-boot.md) 包含新项目选型、现有环境兼容和数据访问约定。
- [Java 技术选型](references/java-recipes.md) 按场景介绍 Excel、CSV、JSON、Hutool、多数据源等常见能力，并列出验证要点。
- [个人开发偏好](references/preferences.md) 说明归因、确认和增量维护。默认个人档案在 `~/.config/development-standards/preferences.md`，也可使用指定文件。首次提取候选后，由用户确认要生效的条目和范围。
