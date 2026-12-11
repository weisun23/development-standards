---
name: development-standards
description: Use when designing software architecture, module boundaries, APIs, data models, or implementation plans, including design-only requests, and when implementing features, fixing bugs, refactoring, reviewing development conventions, starting projects, choosing libraries, or learning coding preferences from user designs and recurring development feedback. 适用于技术方案、架构和模块设计、接口和数据模型设计、代码实现、修复、建项、规范审查、依赖选型及从用户方案和反复纠偏中学习个人开发偏好，含 Java、Spring Boot、MyBatis、JavaScript、TypeScript、Python、Go、SQL、Shell 专项。普通代码解释、仅定位现状和无关写作仅在明确点名时使用。
metadata:
  version: "0.4.0"
license: MIT
---

# 开发规范

先理解改动的真实入口和已有能力，再做满足当前需求的最小完整改动。每个受影响模块以实际语言、版本和契约为依据。

技术方案、架构、模块边界、接口或数据模型设计，在提出方案前先查项目约定、现有契约和可复用能力。实现任务在选择改动落点前使用本流程。按任务读取相关参考。

## 开发流程

1. **定位目标。** 阅读适用的项目说明、构建配置和相邻实现。混合仓库按本次触及的模块分别判断。已有项目里的新模块也继承所在项目已明确的约定。对于独立新项目，只有技术栈选择会影响交付时才进入选型。
2. **动手前查复用。** 从业务入口、调用方和相似功能入手，再查当前模块、共享模块、标准库、平台能力和已有依赖。新增类、工具、依赖、配置或重复业务判断前，先读候选的实现及调用方，按改动需要核对数据语义、空值、异常、事务、权限或副作用。候选能完整覆盖需求就复用。候选行为不匹配时，优先考虑现有入口中可独立验证的小改动，必要时再查技术选型。
3. **按影响决定改动。** 需求明确的小改动直接处理。确认缺陷根因后修复，保留用户原有变更，缩小行为和文件影响面。新增依赖、公共接口、数据库结构或跨模块架构有实质影响且用户尚未决定时，说明为什么需要、给出最小方案并确认。遵循现有权限和任务边界。
4. **验证真实行为。** 查看实际差异，用项目支持的工具运行受影响范围的编译、静态检查或测试。关注正常入口、历史输入和相关回归。识别仓库使用 Git 或 SVN，核实测试任务实际执行，区分构建通过与测试通过。交付说明关键复用点、实际验证结果和仍有影响的限制。

用任何可用的文件列表、内容搜索和读取能力。可以用 `rg`、`grep` 或 PowerShell `Select-String`，也可以用宿主的文件工具。IDE、已建索引的代码图谱可辅助查引用。工具不可用时继续用基础能力。只能访问部分文件时，限定结论的覆盖范围。

## 规则取舍

遵循当前任务的明确要求和适用的上级指令。按目标模块的构建版本、接口契约、格式化器和强制检查实现。仓库明确约定优先用于该仓库。个人偏好和本技能默认项用于填补空白。可能破坏兼容性、权限或数据正确性的冲突，先说明影响。偶然出现的遗留写法仅作为线索，通过项目说明、配置或同类实现确认适用范围。

## 按需读取

- 按实际改动选择语言参考。Java 读 [Java 规约](references/java.md)，JavaScript、TypeScript 和 Vue 前端逻辑读 [JavaScript 与 TypeScript 规约](references/javascript-typescript.md)，Python 读 [Python 规约](references/python.md)，Go 读 [Go 规约](references/go.md)。混合仓库只读本次涉及的语言。其余语言使用通用流程和仓库自身约定。
- 修改查询、DDL、数据迁移或嵌在 Mapper XML、注解和程序中的 SQL 时，读 [SQL 规约](references/sql.md)。涉及 POSIX `sh`、Bash 或 CI／部署命令中的 Shell 逻辑时，读 [Shell 规约](references/shell.md)。
- Spring Boot 建项、版本适配、分层与数据访问，读 [Spring Boot 与 MyBatis](references/spring-boot.md) 的对应小节。
- 需要给 Java 项目选择工具或当前方案有明确缺口，读 [Java 技术选型](references/java-recipes.md) 的对应场景。
- 开发任务开始时，检查用户指定的偏好文件。未指定时使用 `~/.config/development-standards/preferences.md`，`~` 代表用户主目录。文件不存在时直接继续。首次建档、偏好确认和后续写回，读 [个人开发偏好](references/preferences.md)。仅应用已生效且范围匹配的代码写法和开发决策偏好。
- 用户提出有复用价值的开发方案，或多次强调同一写法、规则或判断方式时，按 [日常增量维护](references/preferences.md#日常增量维护) 主动记录并应用确认设置。只有选定为需要用户确认的候选才提醒，未回应的候选可在下次相关任务补提醒。

## 任务边界

仅设计、规范解释和选型咨询按请求交付方案或分析。用户要求首次建立个人偏好时，在用户授权的项目和开发对话中提取候选，提交供确认。工具推荐、项目默认栈和个人偏好均须符合当前任务授权。
