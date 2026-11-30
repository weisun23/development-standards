# Shell 开发规约

先核对脚本的 shebang 和实际调用方式，例如 CI 里显式使用 `/bin/sh`，或部署任务使用 `bash`。按运行环境选语法和命令参数。`[[ ... ]]`、Bash 数组和 `pipefail` 要等目标解释器确认支持后再用。脚本格式、命名和日志沿用同类文件。 [GNU Bash 手册](https://www.gnu.org/software/bash/manual/bash.html) · [Google Shell 风格指南](https://google.github.io/styleguide/shellguide.html)

## 参数、路径与错误

- 路径或普通值使用 `"$value"`，转发原始参数使用 `"$@"`，保持每个参数的边界。业务确需分词或通配展开时，写清展开位置并验证空格、空值和通配字符。 [ShellCheck 引用规则](https://www.shellcheck.net/wiki/SC2086)
- 文件移动、清理、覆盖和启动前确认输入、目标目录或进程标识，沿用项目已有的目录和环境约束。临时资源使用安全创建方式并在退出时清理本次创建的内容。
- 影响后续状态的命令用显式状态判断处理失败。涉及管道时确认上游和下游怎样返回失败，按解释器和脚本现有约定选择处理方式。调整 `set -e`、`set -u`、`pipefail` 或 `trap` 前，核对真实调用分支和原有退出语义。 [Bash 的 set 选项](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)

## 重复执行和验证

- 部署、打包与初始化脚本核对已存在、上次执行失败或重复调用时的结果。复用已有的状态检查、覆盖策略和清理函数。
- 用目标解释器做语法检查，例如 `sh -n` 或 `bash -n`。项目已有 ShellCheck 或测试脚本时跟随其配置。改变控制流或有副作用时，优先用临时目录和替身命令覆盖带空格路径、外部命令失败和重复执行。语法检查和行为验证分别报告。

临时文件和幂等写法的 Bash 示例见 [Bash Defensive Patterns](https://github.com/wshobson/agents/blob/c96b5f6552dba32e4492307493ee613581430715/plugins/shell-scripting/skills/bash-defensive-patterns/references/details.md)，采用时核对真实解释器和仓库约定。
