# 开发规范 Skill

适用于技术方案、跨模块改动、接口和数据模型设计、代码实现、规范审查及依赖选型。通用流程适用于各语言，Java、JavaScript、TypeScript、Python、Go、SQL 和 Shell 可按任务读取专项参考。已有项目以目标模块的真实版本、接口契约和项目约定为准。

## 安装与调用

克隆本仓库，或下载并解压源码。将包含 `SKILL.md` 和 `references/` 的根目录命名为 `development-standards`，放入客户端的技能目录。

- Codex 使用 `~/.agents/skills/development-standards/`，显式调用 `$development-standards`。 [Codex 技能安装说明](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
- Claude Code 使用 `~/.claude/skills/development-standards/`，显式调用 `/development-standards`。
- 使用 CC Switch 时，可导入上述本地技能目录并交由它管理。
- 自动调用由宿主根据任务与技能描述匹配。范围明确的小改动按项目和用户的全局规则执行。

例如，在 Codex 中输入 `$development-standards 先检查已有接口和可复用实现，为现有服务设计订单导出。只给方案。`

## 规则索引

- [SKILL.md](SKILL.md) 是技能入口，包含复用检查、改动边界和验证流程。
- [Java 规约](references/java.md) 包含阿里巴巴规约基线，以及命名、注释、日志和格式的常用写法。
- [JavaScript 与 TypeScript 规约](references/javascript-typescript.md) 包含模块、类型边界、异步处理和 Vue 兼容性。
- [Python 规约](references/python.md) 包含 PEP 8、PEP 257、运行时兼容、异常与验证。
- [Go 规约](references/go.md) 包含格式、接口、错误处理、上下文和测试。
- [SQL 规约](references/sql.md) 包含数据库版本、参数绑定、查询语义和迁移验证。
- [Shell 规约](references/shell.md) 包含解释器兼容、参数引用、退出状态和重复执行。
- [Spring Boot 与 MyBatis](references/spring-boot.md) 包含新项目选型、现有环境兼容和数据访问约定。
- [Java 技术选型](references/java-recipes.md) 按场景介绍 Excel、CSV、JSON、Hutool、多数据源等常见能力，并列出验证要点。
- [个人开发偏好](references/preferences.md) 说明代码写法、开发决策、归因和增量维护。

## 个人偏好

默认档案是 `~/.config/development-standards/preferences.md`，也可以指定其他本地文件。首次建档从用户授权的仓库和开发对话提取候选，由用户确认条目及适用范围。

日常开发默认采用 `确认方式：自动`，依据可靠且范围明确的偏好可以直接生效。需要用户拍板的候选先存为待确认，可以在阶段收尾问一次，并在下次相关任务补提醒一次。希望日常提炼的偏好都先确认时，在本地档案中加入以下设置。

```markdown
## 偏好设置

- 确认方式：确认后生效
```

## 验证与兼容

场景回归以 Windows 上的 Codex 为主，覆盖技术方案、代码复用、旧版本兼容和本地偏好的跨会话读取。Claude Code 的安装按其本地技能目录说明。 [Claude Code 技能文档](https://code.claude.com/docs/en/skills)

可用三个小场景检查加载结果。

- 在旧 Java 模块里设计一个已有相似实现的功能，核对方案是否优先复用并遵循目标模块版本。
- 在包含 Java 和 Vue 的混合仓库里只改 Vue 表格，检查是否按目标包的 Vue 版本和现有写法处理。
- 指定临时偏好档案，验证它是否按所选确认方式保存条目，并在下次相关任务读回相同状态。

## 许可证与参考来源

本仓库的原创内容使用 [MIT 许可证](LICENSE)。各语言规约页列出官方文档和社区资料的出处，第三方资料沿用其原有许可证。
