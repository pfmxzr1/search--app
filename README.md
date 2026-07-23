# 搜题软件（文字识别）+ Agent 加速项目架构说明

## 1. 项目定位

这是一个面向“拍题/传图识别 + 文字搜题 + Agent 辅助讲解”的项目骨架。

项目目标不是一次性把所有能力写满，而是先建立一套清晰、可扩展、可逐步落地的目录架构，便于后续分阶段接入以下能力：

- OCR 文字识别：把图片中的题目内容提取为结构化文本
- 搜题检索：基于题目文本进行召回、匹配、排序与结果返回
- Agent 加速：结合搜题结果生成讲解、步骤拆解、追问建议和学习引导
- 基础设施支撑：提供配置、存储、接口、安全、观测等通用能力

## 2. 总体架构思路

项目采用“业务模块 + 基础设施层 + 共享能力”的组织方式，核心分为四类：

1. `OCR 模块`
   负责图片输入、文字识别、识别结果清洗与标准化。

2. `Search 模块`
   负责搜题相关的核心业务，包括召回、索引、排序、题目匹配和结果聚合。

3. `Agent 模块`
   负责对搜索结果进行智能增强，例如生成题意总结、解题步骤、知识点解释、追问建议等。

4. `Infrastructure / Shared`
   负责底层支撑和跨模块复用能力，例如配置、HTTP、存储、缓存、队列、错误定义和工具函数等。

这种拆分方式的好处：

- 便于按模块逐步建设，不需要一次性写完所有功能
- 业务边界清晰，后续更容易拆人并行开发
- 每个模块既能独立演进，也能通过统一接口协作
- 后续接入数据库、向量检索、LLM、缓存时不会破坏整体结构

## 3. 推荐目录结构

```text
search-app/
├─ README.md
├─ package.json
├─ server.js
├─ docs/
├─ scripts/
├─ src/
│  ├─ bootstrap/
│  ├─ interfaces/
│  │  └─ http/
│  │     ├─ controllers/
│  │     ├─ routes/
│  │     └─ middlewares/
│  ├─ modules/
│  │  ├─ ocr/
│  │  │  ├─ application/
│  │  │  ├─ domain/
│  │  │  │  ├─ entities/
│  │  │  │  └─ services/
│  │  │  ├─ infrastructure/
│  │  │  │  ├─ providers/
│  │  │  │  └─ repositories/
│  │  │  └─ interfaces/
│  │  │     └─ http/
│  │  ├─ search/
│  │  │  ├─ application/
│  │  │  ├─ domain/
│  │  │  │  ├─ entities/
│  │  │  │  └─ services/
│  │  │  ├─ infrastructure/
│  │  │  │  ├─ indexers/
│  │  │  │  └─ repositories/
│  │  │  └─ interfaces/
│  │  │     └─ http/
│  │  ├─ agent/
│  │  │  ├─ application/
│  │  │  │  └─ workflows/
│  │  │  ├─ domain/
│  │  │  │  ├─ entities/
│  │  │  │  └─ services/
│  │  │  ├─ infrastructure/
│  │  │  │  ├─ llm/
│  │  │  │  ├─ memory/
│  │  │  │  └─ tools/
│  │  │  ├─ interfaces/
│  │  │  │  └─ http/
│  │  │  └─ prompts/
│  │  └─ knowledge/
│  │     ├─ application/
│  │     ├─ domain/
│  │     ├─ infrastructure/
│  │     └─ interfaces/
│  ├─ infrastructure/
│  │  ├─ config/
│  │  ├─ http/
│  │  │  ├─ server/
│  │  │  └─ response/
│  │  ├─ storage/
│  │  │  ├─ db/
│  │  │  ├─ cache/
│  │  │  └─ object/
│  │  ├─ queue/
│  │  ├─ observability/
│  │  ├─ security/
│  │  └─ utils/
│  └─ shared/
│     ├─ constants/
│     ├─ types/
│     ├─ errors/
│     └─ utils/
└─ tests/
   ├─ unit/
   ├─ integration/
   └─ e2e/
```

## 4. 各目录作用说明

### 根目录

#### `README.md`

项目总说明文档，用于介绍目标、目录结构、模块职责和开发约定。

#### `package.json`

Node.js 项目的依赖、脚本和元信息入口。

#### `server.js`

服务启动入口。后续建议仅保留最薄的一层启动逻辑，例如加载配置、初始化容器、启动 HTTP 服务。

#### `docs/`

用于存放架构设计、接口文档、数据库设计、流程图、迭代规划等项目文档。

#### `scripts/`

用于存放本地脚本和运维脚本，例如初始化数据、导入题库、构建索引、清理缓存等。

## 5. `src` 目录分层说明

### `src/bootstrap/`

用于放置应用启动和装配逻辑，例如：

- 配置加载
- 依赖注入
- 模块注册
- 服务初始化

这一层主要负责“把系统装起来”，不负责具体业务。

### `src/interfaces/`

用于承接外部输入，是系统对外暴露的入口层。

当前保留了 `http/` 结构，后续也可以扩展为：

- `http/`：REST API 或网页请求
- `rpc/`：内部服务调用
- `cli/`：命令行工具
- `jobs/`：定时任务触发入口

#### `src/interfaces/http/controllers/`

控制器层。负责接收请求、解析参数、调用应用服务、返回响应。

#### `src/interfaces/http/routes/`

HTTP 路由定义。负责把 URL 映射到对应控制器。

#### `src/interfaces/http/middlewares/`

通用中间件层，例如鉴权、日志、异常处理、请求校验、限流等。

## 6. 业务模块说明

### `src/modules/ocr/`

负责“图片转文字”的核心能力，是搜题链路的前置模块。

适合承载的能力包括：

- 上传图片后的 OCR 识别
- 多 OCR 引擎适配
- 识别结果去噪
- 题面文本结构化
- 识别记录存储

#### `application/`

应用层，负责编排 OCR 的业务流程，例如“上传图片 -> 调用 OCR -> 清洗结果 -> 输出标准文本”。

#### `domain/`

领域层，定义 OCR 相关核心对象和规则。

- `entities/`：识别任务、识别结果、图片资源等领域对象
- `services/`：识别规则、文本清洗规则、题面提取规则等领域服务

#### `infrastructure/`

OCR 的技术实现细节。

- `providers/`：对接第三方 OCR 平台或本地 OCR 引擎
- `repositories/`：保存 OCR 记录、任务状态、原图与识别结果

#### `interfaces/http/`

OCR 模块自己的接口定义，例如图片上传、识别结果查询接口。

### `src/modules/search/`

负责“文字搜题”的核心业务，是整个系统的主链路模块。

适合承载的能力包括：

- 题目文本检索
- 关键词匹配
- 题目召回
- 排序与重排
- 检索结果聚合

#### `application/`

负责编排搜题用例，例如“标准化输入 -> 检索题库 -> 排序 -> 输出结果”。

#### `domain/`

定义搜题领域对象和业务规则。

- `entities/`：题目、题集、检索请求、检索结果等
- `services/`：匹配策略、排序策略、过滤规则等

#### `infrastructure/`

放搜题的技术实现细节。

- `indexers/`：倒排索引、分词索引、向量索引等
- `repositories/`：题库数据读取、搜索记录持久化等

#### `interfaces/http/`

用于提供搜题 API，例如文本搜题、历史记录查询、推荐题目接口等。

### `src/modules/agent/`

负责“Agent 加速”能力，不直接替代搜题，而是在搜题结果之上做增强。

适合承载的能力包括：

- 结果总结
- 解题思路拆解
- 知识点解释
- 相似问题追问
- 错题复盘建议
- 多步骤工作流编排

#### `application/`

负责编排 Agent 场景，例如“拿到搜题结果 -> 生成讲解 -> 输出结构化回答”。

##### `workflows/`

用于定义较复杂的多步骤执行流，例如：

- OCR 识别失败后的补救策略
- 搜题结果不足时的扩展问答
- 基于用户上下文生成个性化引导

#### `domain/`

定义 Agent 领域对象和业务规则。

- `entities/`：会话、上下文、任务、建议结果等
- `services/`：提示词规则、推理流程规则、输出结构规范等

#### `infrastructure/`

放 Agent 的技术适配层。

- `llm/`：对接模型服务
- `memory/`：会话上下文和记忆存储
- `tools/`：Agent 可调用的外部工具能力

#### `prompts/`

用于统一管理提示词模板，避免提示词散落在业务代码里。

#### `interfaces/http/`

用于提供 Agent 相关接口，例如讲解生成、知识点问答、学习建议接口等。

### `src/modules/knowledge/`

用于承接题库知识和解释性内容，是 OCR、搜索、Agent 的辅助模块。

可以存放：

- 学科知识点
- 题型分类
- 解题模板
- 教学规则
- 讲解素材

这个模块的价值在于，把“知识内容”和“业务流程”解耦，便于后续做知识积累和复用。

## 7. 基础设施层说明

### `src/infrastructure/config/`

放配置加载与配置管理，例如环境变量、服务地址、开关项、超时设置等。

### `src/infrastructure/http/`

放 HTTP 服务底层实现。

- `server/`：服务实例创建、端口监听、启动逻辑
- `response/`：统一响应格式、错误响应、状态码封装

### `src/infrastructure/storage/`

放存储相关能力。

- `db/`：数据库连接、ORM、查询封装
- `cache/`：Redis 或本地缓存
- `object/`：对象存储，例如图片、原始文件、导出文件

### `src/infrastructure/queue/`

放异步任务队列能力，适合 OCR 异步识别、索引重建、消息通知等场景。

### `src/infrastructure/observability/`

放日志、指标、链路追踪、报警等可观测性能力。

### `src/infrastructure/security/`

放鉴权、签名校验、权限控制、敏感信息处理等安全相关能力。

### `src/infrastructure/utils/`

放基础设施层通用工具，但不建议把业务逻辑塞到这里。

## 8. 共享层说明

### `src/shared/`

用于存放跨模块复用、且不适合归属单一业务模块的公共内容。

- `constants/`：常量定义
- `types/`：共享类型
- `errors/`：统一错误定义
- `utils/`：真正通用的工具函数

共享层要保持克制，避免把它变成“什么都往里放”的杂物间。

## 9. 测试目录说明

### `tests/unit/`

单元测试，验证单个函数、服务或领域规则。

### `tests/integration/`

集成测试，验证 OCR、搜索、Agent、数据库等模块之间的协作。

### `tests/e2e/`

端到端测试，验证从“上传题图/输入文字”到“返回搜索结果/Agent 讲解”的完整链路。

## 10. 推荐业务流程

后续可按以下主链路逐步落地：

1. 用户上传题目图片或输入题目文本
2. `OCR 模块` 负责识别并输出标准文本
3. `Search 模块` 基于标准文本进行题目检索
4. `Knowledge 模块` 提供知识点、题型、讲解素材补充
5. `Agent 模块` 对搜索结果进行解释、总结与延展
6. `Interfaces` 层统一把结果返回给前端或调用方

## 11. 后续落地建议

建议按以下顺序逐步开发：

1. 先打通 `Search` 最小链路
   先支持“输入文字 -> 返回匹配题目”

2. 再接入 `OCR`
   支持“上传图片 -> 识别文字 -> 调用搜索”

3. 最后接入 `Agent`
   在搜索结果稳定后，再做讲解增强、学习建议和问答扩展

4. 补齐基础设施
   逐步接入数据库、缓存、对象存储、日志与监控

## 12. 当前状态说明

当前仓库中的目录主要用于表达架构设计意图，属于“骨架阶段”。

也就是说：

- 目录已经为后续能力预留好了边界
- 具体实现可以按优先级逐步填充
- 不需要一开始就把所有模块写满

这种方式更适合早期项目搭建和后续持续演进。
