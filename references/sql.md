# SQL 开发规约

先从目标项目的部署配置、迁移和数据库文档确认数据库类型与实际版本。JDBC 驱动版本只反映客户端依赖。查询、DDL 和索引使用目标版本支持的语法。例如 MySQL 5.7 项目需要选用兼容的查询形式，CTE 和窗口函数属于 MySQL 8.0 的新增功能。 [MySQL 8.0 新增功能](https://dev.mysql.com/doc/refman/8.0/en/mysql-nutshell.html)

## 参数和查询语义

- 值参数沿用项目现有的绑定方式。MyBatis 用 `#{}` 绑定值，`${}` 会做字符串替换。列名或排序方向需要动态决定时，从现有枚举或固定映射选择允许的标识符。 [MyBatis Mapper XML](https://mybatis.org/mybatis-3/sqlmap-xml.html#string-substitution)
- 修改查询前确认结果的粒度、保留的记录和排序。核对 `NULL`、重复匹配、日期边界、聚合后行数和分页稳定性。调整 `LEFT JOIN` 的右表筛选时，检查移动到 `WHERE` 后是否会过滤掉未匹配行。沿用相邻语句的关键字、别名和分段习惯。 [MySQL 外连接处理](https://dev.mysql.com/doc/refman/8.0/en/outer-join-simplification.html)
- 查询改写先用同一组参数核对结果。性能相关改动在授权环境中比较实际版本支持的执行计划，结合数据量和索引判断。区分仅查看计划的 `EXPLAIN` 和执行语句的 `EXPLAIN ANALYZE`。 [MySQL EXPLAIN 文档](https://dev.mysql.com/doc/refman/8.0/en/explain.html)

## 写入、迁移与验证

- 数据写入或回填前，用等价的只读查询核对目标记录和影响范围。保留调用方已有的租户、分区和状态约束。按项目迁移入口处理首次执行、部分完成和重复执行。
- 变更表结构前核对兼容旧代码的顺序、锁影响及失败恢复方式。MySQL 的部分 DDL 会隐式提交，回滚方案要按目标数据库和实际操作确认。 [MySQL 隐式提交](https://dev.mysql.com/doc/refman/8.0/en/implicit-commit.html)
- 验证用例围绕这次改动挑选，必要时覆盖空值、空结果、多匹配、无匹配及旧调用。项目已有查询、Mapper 或迁移测试时沿用。执行计划或测试环境不可用时，如实说明已核对的范围。

性能分析的扩展阅读见 [Awesome Copilot SQL Optimization](https://github.com/github/awesome-copilot/blob/2824beb742e016ff49afa323849982ffadecbf67/skills/sql-optimization/SKILL.md)，示例语法按目标数据库版本选择。
