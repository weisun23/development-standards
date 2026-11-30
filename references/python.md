# Python 开发规约

从 `pyproject.toml`、项目环境文件、CI 或部署说明确认目标 Python 版本和运行入口。现有 formatter、linter、测试框架和包管理方式由仓库配置决定。核对目标解释器能否支持正在使用的语法、标准库 API 和类型标注。 [PEP 8](https://peps.python.org/pep-0008/) · [PEP 257](https://peps.python.org/pep-0257/)

## 命名、组织与类型

- 项目无命名约定时，函数和变量用 `snake_case`，类用 `CapWords`，常量用 `UPPER_SNAKE_CASE`。导入按项目配置整理，通常分标准库、第三方和本项目代码。格式或行宽遇到项目已配置检查时，使用该配置。 [PEP 8 命名约定](https://peps.python.org/pep-0008/#naming-conventions) · [PEP 8 导入](https://peps.python.org/pep-0008/#imports)
- 公共入口用有实际信息的 docstring 说明用途、输入约束、返回或异常。类型标注沿用仓库约定，特别留意注解使用的写法是否兼容最低支持版本。 [PEP 257](https://peps.python.org/pep-0257/) · [Python typing 文档](https://docs.python.org/3/library/typing.html)
- 沿用已有模块和接口，核对调用方对 `None`、空集合和异常的语义。函数默认参数需要集合时，使用符合项目约定的哨兵值并在函数内创建，保证各次调用的状态独立。

## 异常、资源与验证

- 捕获已知可处理的异常，必要时保留原始异常链。对文件、会话或其他支持上下文管理的资源，复用项目已有的生命周期管理，读写文本时核对编码契约。 [PEP 8 编程建议](https://peps.python.org/pep-0008/#programming-recommendations)
- 大文件或批量输入可单遍处理时，按行或逐条迭代，避免为中间结果一次性构建列表。核对消费数据时资源仍可用，保留既有处理顺序和失败行为。需要多次遍历或随机访问时，按调用契约选择合适的数据结构。 [Python 迭代器与生成器](https://docs.python.org/3/tutorial/classes.html#generators)
- 运行项目现有的相关检查和测试，选择实际使用的 `unittest`、pytest 或项目脚本。对维护脚本，优先验证真实入口和有代表性的旧输入。
- 社区例子可参考 [ECC Python Patterns](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/python-patterns/SKILL.md#generator-functions)。示例的依赖和版本需与目标项目核对。
