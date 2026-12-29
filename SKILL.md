---
name: development-standards
description: Use before software design, feature work, refactoring, code review, debugging unexpected behavior or checking a delivery. Also use for developer feedback, project conventions, past decisions and preferences. 适用于方案设计、建项、新功能、重构、规范审查、跨模块或公共契约变更、数据库结构、依赖选型及交付核验。只有症状、结果与预期不符时，在排查前使用。用户纠正开发写法或设计、查询项目习惯与历史决定时也使用。明确的局部文案、样式、展示字段、已知根因的小修复、普通解释或仅查代码位置可直接处理，明确点名时使用。
metadata:
  version: "0.6.2"
license: MIT
---

# 开发规范

1. **完整读到文末，细则按需。** 确定项目根和模块，分别查指定的个人偏好文件（默认 `~/.config/development-standards/preferences.md`）及同级 `projects/` 下的 [项目记忆](references/project-memory.md)。按实际根目录和模块匹配，档案缺失时继续。
2. **收到纠正就判断。** 用户纠正同类写法、说明设计取舍或反复强调规则时，本轮按 [日常增量维护](references/preferences.md#日常增量维护) 处理，无需等用户说“记住”。项目特有的归项目，跨项目的归个人。默认自动，尊重确认设置、停用学习和只读要求。临时指令只作用于本次。
3. **按范围取舍。** 遵循当前要求和上级指令，以目标模块的契约、工具链和明确约定为准，再参考核实过的项目记忆、个人偏好和默认规则。只应用匹配的已生效条目，遇到相关待确认条目时检查提醒次数。
4. **先找同类实现。** 新增功能前先读最接近的一条完整实现，从入口跟到实际处理和输出。当前模块缺样例时查同项目相邻模块，核对目录、分层、命名、注入和数据访问。优先复用现有流程、工具、标准库及已有依赖，先核实调用方、语义和副作用。
5. **守住改动范围。** 明确用户要改的对象和可观察行为，在原有组装或决策位置处理。只改变量时保留提示词、话术与相关流程。共用规则先找权威来源，沿用已有配置与模板。避免样例特判、重复判断、透传层和假设需求的抽象。保护用户已有改动。
6. **交付前核对。** 查看实际差异，按影响验证正常入口、同类输入、反例及历史兼容。涉及新增文件时，实际查 `git status` 或 `svn status`，核对是否纳管。阶段收尾复核纠正，有增量才写回并回读。简述关键改动、实际验证、记忆变化及尚未核实的部分。

## 按任务选择读取范围

- **局部修改**就近验证。同一任务复用有效上下文，证据充分即停止扩大搜索。发现新入口、影响扩大或证据冲突时，补读相关规则。可用宿主的文件工具、搜索或 IDE，按实际可见范围下结论。
- **排错、审查、共用配置与封装取舍**读 [判断与复用](references/code-quality.md)。先核实真实触发路径、影响及根因，再做最小修复。当前约束已排除的风险保留原实现。
- **交付、发布或部署核验**读 [按交付目标核验](references/code-quality.md#按交付目标核验)。即使只读，也要区分文件落盘、版本管理状态和运行环境是否生效。只执行已授权的操作。
- **技术方案与跨模块变更**先查上下游契约、项目约定和可复用能力。独立新项目按部署约束选型。新增依赖、公共接口、数据库或架构变动有实质影响且尚待用户决定时，说明必要性和最小方案并确认。仅设计或咨询时交付分析与验证思路。
- **选型**核对已声明的依赖和实际限制，比较实现、测试和维护成本。暂不安装或当前只用标准库不能推断为禁止依赖。复杂格式与协议优先成熟工具。Java 选型读 [Java 技术选型](references/java-recipes.md)。
- **实现与重构**按目标模块选读 [Java](references/java.md)、[Spring Boot 与 MyBatis](references/spring-boot.md)、[JavaScript、TypeScript 和 Vue](references/javascript-typescript.md)、[Python](references/python.md)、[Go](references/go.md)、[SQL（含嵌入式查询）](references/sql.md)、[Shell](references/shell.md)。其他语言沿用通用流程与项目约定。
- **查询或学习习惯**只查匹配的 [项目记忆](references/project-memory.md) 或 [个人偏好](references/preferences.md) 和依据。首次批量扫描需限定授权范围，先提交候选及适用范围供用户确认。
