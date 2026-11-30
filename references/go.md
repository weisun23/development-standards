# Go 开发规约

先读目标模块的 `go.mod`，按需确认 `go.work`、CI、部署 Go 版本和构建标签。改动使用该模块和部署环境支持的语言特性与标准库 API。标准格式使用 `gofmt`，其余格式与静态检查按仓库配置。 [Go 模块参考](https://go.dev/ref/mod) · [Effective Go](https://go.dev/doc/effective_go) · [Go 代码评审指南](https://go.dev/wiki/CodeReviewComments)

## 命名、接口与错误

- 命名按 Go 惯例区分导出与未导出标识符，使用驼峰并保持常见缩写风格一致。公共声明的注释说明职责和调用边界。 [Go 代码评审指南](https://go.dev/wiki/CodeReviewComments) · [Google Go 风格指南](https://google.github.io/styleguide/go/)
- 沿用目标包的类型和职责边界。需要接口时，从实际使用者的依赖出发定义最小接口，构造函数返回类型按现有调用约定。接口或实现调整同时核对已有调用方。 [Go 接口评审指南](https://go.dev/wiki/CodeReviewComments#interfaces)
- 明确处理和返回错误，保留调用者依赖的错误语义。支持的 Go 版本中，调用者需要检查包装后的原因时使用 `%w`，用 `errors.Is` 或 `errors.As` 检查契约。用户可见错误沿用现有映射。 [Go 错误处理](https://pkg.go.dev/errors)

## 上下文与验证

- 需要超时或取消的调用沿现有接口传递 `context.Context`，通常作为第一个参数。确认 goroutine 的退出条件，核对取消、关闭及重复执行。 [context 文档](https://pkg.go.dev/context)
- 涉及通道时，确认阻塞的发送和接收如何响应取消，沿用已有的通道关闭约定。回归覆盖下游提前停止消费这类路径，确认相关 goroutine 能结束。 [Go 并发流水线和取消](https://go.dev/blog/pipelines#stopping-short)
- 按项目命令运行受影响包测试，汇总变化影响的调用方。多个相同形态的边界输入可以按仓库惯例用表驱动用例覆盖。
- 社区例子可参考 [ECC Golang Patterns](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/golang-patterns/SKILL.md#avoiding-goroutine-leaks)。采用新写法时核对支持版本和现有仓库约定。
