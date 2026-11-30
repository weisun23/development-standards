# JavaScript 与 TypeScript 开发规约

从目标包的 `package.json`、锁文件、CI 和 `tsconfig.json` 核对运行环境、语言版本和验证入口。沿用现有模块制式和目录结构。Node.js 模块制式按包的 `type`、文件扩展名及现有构建方式判断。浏览器项目还需核对已配置的构建目标。 [Node.js 模块文档](https://nodejs.org/api/packages.html) · [TSConfig 参考](https://www.typescriptlang.org/tsconfig/)

## 命名、模块与类型

- 项目已有 ESLint、Prettier 或其他格式化器时，沿用目标包的配置。项目无命名约定时，变量和函数通常用 `lowerCamelCase`，类与类型用 `UpperCamelCase`。Google 风格指南可用于补齐空白。 [JavaScript 风格指南](https://google.github.io/styleguide/jsguide.html) · [TypeScript 风格指南](https://google.github.io/styleguide/tsguide.html)
- 沿用现有模块导出、接口请求和响应类型。TypeScript 在外部数据或不确定值的边界用 `unknown`，通过类型收窄取得所需形态。按现有契约区分 `undefined`、`null`、空字符串、`0` 和 `false`，核对默认值是否会吞掉有效输入。 [TypeScript 类型收窄](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)
- 同一对象存在互斥状态且各状态字段不同时，可用 `status` 或 `kind` 建立可判别联合，按相应状态访问字段并核对分支覆盖。保留已有对外数据结构，在必要且已有的转换边界处理兼容。 [TypeScript 可判别联合](https://www.typescriptlang.org/docs/handbook/2/narrowing.html#discriminated-unions)
- 核对异步调用何处等待结果、何处处理失败。交互可能重复发起请求时确认旧响应是否还能覆盖新状态，优先复用项目已有的取消或版本判断方式。调整公共接口时核对所有受影响的调用方和错误返回。

## Vue 项目

- 从目标包确认 Vue 主版本，沿用模块已有的 Options API、Composition API 或组件库。组件是否拆分依据当前需求和仓库样例。
- 使用项目对应版本的 Props、事件和双向绑定约定。复用现成表单校验、请求封装和列表组件。列表渲染选用能稳定标识记录的键，并核对编辑、刷新后的状态。 [Vue 2 组件文档](https://v2.vuejs.org/v2/guide/components.html) · [Vue 3 组件文档](https://vuejs.org/guide/essentials/component-basics.html)

## 验证与扩展阅读

- 用锁文件所对应的包管理器和项目脚本验证改动。按影响范围运行 lint、类型检查、测试或构建。Vue 文件的类型检查沿用项目实际配置。
- 社区模式示例可参考 [ECC TypeScript Patterns](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/typescript-patterns/SKILL.md#discriminated-unions-are-the-default-state-machine)。用法以目标项目版本为准。
