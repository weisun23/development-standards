# Spring Boot 与 MyBatis

## 既有项目和独立新项目

- **既有项目**以目标模块、父 POM、BOM、Profile、构建入口和相邻实现为准。沿用当前 Java、Spring、数据访问、日志、接口包装和测试习惯。独立新项目可采纳用户指定的参考项目，先确认其部署和集成条件能适用于当前项目。
- **先选部署形态**。一起发布的集中业务优先单体单模块，按业务分包。需要以 Maven 边界约束模块依赖且仍共同部署时用单体多模块。有独立发布、扩缩容、故障隔离或团队维护需求时评估微服务。用户已选定就执行。需求未明确且选择影响建项时，结合已知历史项目给出理由并确认。
- **再选兼容版本**。用户已指定版本或要接入已部署的 Nacos 等组件时，核实实际服务端版本和可用功能，再核对 JDK、Spring Boot、Spring Cloud、Spring Cloud Alibaba 与 Nacos 客户端的兼容组合。依照所用系列的官方文档核对配置方式、命名空间与注册需求。遇到不兼容，选择满足现有环境的版本并说明依据。参考 [Spring Cloud Alibaba 版本说明](https://github.com/alibaba/spring-cloud-alibaba/wiki/版本说明)。
- **独立新项目的版本选择**以用户指定版本和部署约束为先。两者留有选择空间时，采用适用且已生效的个人偏好。用户未指定版本、也没有适用的已确认偏好时，按部署环境和当前官方支持范围选择 JDK 与 Spring Boot 的组合。参考 [Spring Boot 版本与支持信息](https://spring.io/projects/spring-boot#support)。
- **旧环境兼容模板。** 需要保留 Java 8 或已有环境依赖 Boot 2.x 时，可评估 Java 8 + Spring Boot 2.7.18，并核对其他组件的兼容性。2.7.18 是 Boot 2.x 开源支持结束时的版本。参考 [系统要求](https://docs.spring.io/spring-boot/docs/2.7.18/reference/html/getting-started.html) 和 [官方发布说明](https://spring.io/blog/2023/11/23/spring-boot-2-7-18-available-now/)。

## 开发和建项约定

- 新增业务入口前，沿同类 Controller 读到 Service、实际实现、Mapper 及对应 SQL。当前模块刚建立时查同项目相邻模块的完整样例。核对包位置、Bean 注入、SQL 放置和资源加载方式。采用接口与实现分层的模块沿用接口注入和实现类，使用具体 Service 的模块沿用其现有结构。新项目优先应用范围匹配的个人偏好。见 [代码写法调查示例](preferences.md#代码写法调查示例)。
- 新项目用功能分包、构造器注入、必要的注释和参数化日志补齐未约定的写法。注释语言采用项目约定或已确认的个人偏好。Controller 负责 HTTP 边界和入参校验，Service 放业务规则，Mapper 或 Repository 负责持久化。接口、DTO、Converter、统一响应和异常处理按实际需要建立，复用仓库已有契约。
- 需要 Nacos 时确认用于注册、配置还是两者。沿用现有 `bootstrap.properties`、Profiles、配置分组和发布脚本。按实际环境核对外置配置、命名空间、分组、Data ID 和刷新方式。共用业务规则先查维护方及已提供的读取入口。
- 构建依赖按项目已有的 BOM 管理。测试沿用项目选定的 JUnit、Mock 和构建配置，按依赖类型隔离数据库、配置中心或外部服务。记录实际运行范围和未运行的部分。

## MyBatis、连接与事务

- 根据现有持久层选择 Mapper、SQL XML、注解或既有插件。沿用项目对实体、请求对象、分页结构和异常的约定。MyBatis 值参数用 `#{}`，如表列名必须动态选择，从可信的固定映射取值。查询列、结果映射、空条件和分页语义一起核对。参考 [MyBatis SQL 映射](https://mybatis.org/mybatis-3/sqlmap-xml.html)。
- 固定主库与报表库时显式绑定 Mapper 或查询组件、数据源和事务管理器。业务写入和报表读操作按职责走各自的连接。动态切换只在业务确有路由需求时评估。多库事务须依据一致性要求单独确定。
- 修改事务边界时检查真实代理调用、异常传播和写入回滚。对跨模块业务规则，先找现有事件、状态或接口，再决定改动落点。
