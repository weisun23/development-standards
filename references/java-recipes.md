# Java 常用技术选型

先找项目现有实现，再比较能完成同一需求的方案。筛选顺序是能力和 Java、框架兼容性，维护和发布状态，已有采用情况，接入与验证成本。采用情况可参考框架官方集成、公开依赖索引和社区关注。选型以目标场景为单位，比对同等功能和异常处理下的代码、配置、依赖与维护成本。引入新库前检查项目 BOM、依赖树、传递依赖和所选版本的维护状态。

下表是候选和决策入口。依据来自官方文档，项目实践须在目标栈验证后才能称为已验证推荐。选中场景时读取对应行和链接，按需查看官方最小样例。

| 场景 | 选择与适用条件 | 最小验收与资料 |
|---|---|---|
| Excel | 已有工具、EasyExcel 或 Hutool `ExcelUtil` 能覆盖就复用。新项目的 DTO 导入导出、批量读取或模板填充先评估 Apache Fesod。需要控制单元格、样式、旧工作簿或流式模式时评估 Apache POI。只需大量 `.xlsx` 单元格的流式读写，可比较 `org.dhatim` 的 fastexcel。报表模板表达复杂且由业务维护时评估 Jxls。 | 双向校验表头、日期、前导零、坏行、资源关闭和代表性数据量。EasyExcel 原仓库已归档。Fesod 处于 Apache 孵化阶段，`cn.idev` FastExcel 是其前身，与 `org.dhatim` fastexcel 分开识别。核对 Fesod 或 Hutool 的 POI 依赖。POI 5.x 支持 Java 8、6.x 起要求 Java 17，Jxls 3.x 要求 Java 17。 [Fesod](https://fesod.apache.org/docs/quickstart/guide/) · [POI](https://poi.apache.org/components/spreadsheet/) · [POI 兼容性](https://poi.apache.org/help/faq) · [dhatim/fastexcel](https://github.com/dhatim/fastexcel) · [Jxls](https://jxls.sourceforge.net/migration-to-v3-0.html) · [EasyExcel](https://github.com/alibaba/easyexcel) |
| CSV | 常规行列处理评估 Apache Commons CSV。需要直接映射 Java Bean 时评估 OpenCSV。纯文本分割的简单格式和 CSV 分开处理。 | 覆盖引号、字段内换行和分隔符、编码、表头、空值及残缺行。输出面向电子表格时按项目约定处理用户输入的公式前缀。 [Commons CSV](https://commons.apache.org/proper/commons-csv/) · [OpenCSV](https://opencsv.sourceforge.net/) |
| JSON | Spring Boot 复用框架配置的 Jackson。固定结构用 DTO，动态结构可用树模型。已经形成契约的模块沿用现有 Gson、Fastjson2 或 Hutool JSONUtil。 | 验证序列化与反序列化、日期、空值、字段名和未知字段；不同主要版本的包名和 JDK 要求按 BOM 核对。 [Spring Boot 2.7 JSON](https://docs.spring.io/spring-boot/docs/2.7.18/reference/html/features.html#features.json) · [Jackson](https://github.com/FasterXML/jackson-databind) · [Gson](https://github.com/google/gson) · [Fastjson2](https://github.com/alibaba/fastjson2) |
| 日期时间 | 优先 `java.time`。业务日期用 `LocalDate`，时间点用 `Instant`，需要时区计算时显式指定 `ZoneId`。与旧 `Date` 接口整合时可复用项目已有 Hutool 时间工具或转换方法。 | 验证时区、跨日和旧接口格式，时间区间优先 `[开始, 结束)`。 [Java 8 日期时间 API](https://docs.oracle.com/javase/8/docs/api/java/time/package-summary.html) |
| 对象映射 | 先复用项目 Converter。简单场景显式映射。映射项多且已有重复负担时评估 MapStruct，遵循项目对 Lombok 和注解处理器的配置。 | 关键字段、默认值、空值和转换错误有针对性地验证。 [MapStruct](https://mapstruct.org/documentation/stable/reference/html/) |
| 参数校验 | 复用项目的 Bean Validation、输入解析和异常响应。跨字段或依赖外部状态的业务限制放在现有业务边界。 | 验证漏传与边界值、错误体兼容；`javax.validation` 与 `jakarta.validation` 根据框架版本选择。 [Spring Boot 2.7 校验](https://docs.spring.io/spring-boot/docs/2.7.18/reference/html/io.html#io.validation) |
| HTTP 调用 | 先复用现有客户端和服务封装。Boot 2.7 同步调用可用 `RestTemplateBuilder`，已选响应式栈用项目配置的 `WebClient`，支持 `RestClient` 的栈按相应官方文档。 | 校验连接和读取超时、错误返回、连接复用；重试按请求幂等性决定。 [Spring Boot 2.7 REST](https://docs.spring.io/spring-boot/docs/2.7.18/reference/html/io.html#io.rest-client) · [Spring REST 客户端](https://docs.spring.io/spring-framework/reference/integration/rest-clients.html) |
| 数据库访问与分页 | 接着用现有持久层与分页契约。已有 MyBatis 的 SQL 控制和分页优先沿用现有 Mapper、分页对象或 PageHelper。单表和常用 CRUD 只有具备明确收益时再评估额外方案。 | 核对 starter、插件、JDK 和 Boot 的实际版本，验证边界页、稳定排序和总数查询。 [MyBatis Starter](https://mybatis.org/spring-boot-starter/mybatis-spring-boot-autoconfigure/) · [PageHelper](https://github.com/pagehelper-org/pagehelper-spring-boot) |
| 连接池与多数据源 | 新 Spring Boot JDBC 项目优先现有自动配置的 HikariCP。已有 Druid 就沿用配置。固定数据用途优先显式绑定。动态路由或分组再评估 `dynamic-datasource`，Boot 2 与 3 的 starter 分开。 | 用目标数据源验证读写、缺失路由时的行为、事务回滚和跨库一致性。 [Spring Boot 连接池](https://docs.spring.io/spring-boot/docs/2.7.18/reference/html/data.html) · [固定双数据源](https://docs.spring.io/spring-boot/docs/2.7.18/reference/html/howto.html#howto.data-access.configure-two-datasources) · [动态数据源](https://baomidou.com/en/guides/dynamic-datasource/) |
| 缓存与调度 | 本地缓存评估 Caffeine，跨实例共享优先评估项目已有 Redis。单实例简单定时用已有 Spring 调度；确有持久化和集群调度需求再评估 Quartz 或已有调度服务。 | 缓存检查键、上限、失效和一致性。调度检查重入、失败处理和多实例重复执行。Java 8 核对 Caffeine 2.x 兼容系列，3.x 需要 Java 11 或更高版本。 [Caffeine](https://github.com/ben-manes/caffeine) · [Boot 缓存与 Quartz](https://docs.spring.io/spring-boot/docs/2.7.18/reference/html/io.html) |
| Hutool 通用工具 | 项目已有 Hutool 时查 `StrUtil`、`CollUtil`、`FileUtil`、`LocalDateTimeUtil`、`JSONUtil` 或 `ExcelUtil`。新增时先确认标准库和现有依赖的缺口，再按需选 `hutool-core` 等模块。Java 8 可用 Hutool 5.x 的兼容版本。JSON 与 Excel 仍遵循该模块的接口和工作簿约定。 | 核对空值、空白、编码和文件关闭语义。Excel 核对 POI 版本。 [Hutool 仓库](https://github.com/chinabugotech/hutool) · [模块介绍](https://doc.hutool.cn/pages/index/) · [Excel](https://doc.hutool.cn/pages/poi/) · [JSON](https://doc.hutool.cn/pages/JSONUtil/) |

## 常见的最小用法

| 场景 | 从这里开始 |
|---|---|
| Fesod 导出 | `FesodSheet.write(outputStream, OrderRow.class).sheet("订单").doWrite(rows)`，结合现有列映射、行来源与响应流生命周期使用。 [官方示例](https://github.com/apache/fesod#quickstart) |
| CSV 解析 | `CSVFormat.RFC4180.parse(reader)`，用 try-with-resources 管理解析器，按实际业务协议选择是否读取表头。 [官方用法](https://commons.apache.org/proper/commons-csv/apidocs/index.html) |
| JSON 转换 | 在已有 Spring Bean 使用注入的 `objectMapper.readValue(payload, OrderRow.class)`。已有目标类型语义合适时继续复用。 |
| 对象映射与校验 | MapStruct 使用 `@Mapper` 和显式的字段差异映射。Boot 2 的 Web DTO 可用 `javax.validation.constraints.NotBlank`，接口按现有方式启用 `@Valid`。 |
| HTTP 调用 | Boot 2 使用已配置 `RestTemplateBuilder`，目标请求需要专用超时时，使用 `setConnectTimeout` 和 `setReadTimeout` 构建客户端，并沿用项目传输与异常处理。 |
| 分页 | MyBatis 已使用 PageHelper 时，将 `PageHelper.startPage(pageNum, pageSize)` 紧接到目标 Mapper 查询前，沿用现有总数及列表转换。 |
| 固定双数据源 | 两个配置前缀分别构建 `DataSource`，默认库按项目约定指定 `@Primary`。MyBatis 各组 Mapper 则用对应的 `sqlSessionFactoryRef`，事务用相应的 `transactionManager`。 [Spring Boot 双数据源示例](https://docs.spring.io/spring-boot/docs/2.7.18/reference/html/howto.html#howto.data-access.configure-two-datasources) |
| Caffeine 与定时 | 本地缓存至少设置 `maximumSize` 和符合业务的过期策略。现有 Spring 调度器可用 `@Scheduled`，同一任务需要跨实例唯一执行时检查现有协调能力。 |
| Hutool | 已有 `hutool-core` 时可以用 `StrUtil.isBlank(value)` 检查项目定义的文本空白，关键边界用实际输入验证。 |

以下日期样例可以直接编译运行。

业务日期查询使用下一天在业务时区的起点，能覆盖进夏令时当天的完整业务日。

```java
import java.time.Duration;
import java.time.Instant;
import java.time.LocalDate;
import java.time.ZoneId;

/** 验证业务日期到查询时间区间的转换。 */
public class BusinessDateExample {
    /** 用夏令时切换日校验查询区间。 */
    public static void main(String[] args) {
        LocalDate businessDate = LocalDate.of(2026, 3, 8);
        ZoneId businessZone = ZoneId.of("America/New_York");
        Instant start = businessDate.atStartOfDay(businessZone).toInstant();
        Instant end = businessDate.plusDays(1).atStartOfDay(businessZone).toInstant();
        if (!Duration.between(start, end).equals(Duration.ofHours(23))) {
            throw new IllegalStateException("业务日期区间未覆盖夏令时切换");
        }
    }
}
```

## 验证后怎么记录选型

记录需求、库与版本、目标 JDK 和框架版本、实际运行的验证和结果。比较代码量时把同等功能所需的配置、依赖、转换、异常处理和修改文件数一并算入。已有方案能覆盖时记录复用点即可。缺少测试环境时交代已查证的文档、示例或构建范围。
